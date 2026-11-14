# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""统一自检（S2）：一条命令跑完构建三件套 + 关键不变量，失败即非零退出。

用法：
    uv run selfcheck.py            # 全部检查
    uv run selfcheck.py --quick    # 跳过耗时的 build_* 子进程（只跑不变量）

设计原则：
- 每项独立报告 PASS/FAIL，最后汇总；任一 FAIL → exit 1。
- 不变量必须能真的失败：断言写死口径，不允许「差不多」。
- 只读：不写 raw/、不重建 data.js（构建类检查用各自脚本的 --check 模式）。
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

import model_norm as mn  # noqa: E402

RESULTS: list[tuple[str, bool, str]] = []


def check(name: str, fn) -> None:
    try:
        detail = fn()
        RESULTS.append((name, True, detail or ""))
    except AssertionError as e:
        RESULTS.append((name, False, str(e)))
    except Exception as e:  # noqa: BLE001
        RESULTS.append((name, False, f"{type(e).__name__}: {e}"))


def run(cmd: list[str]) -> str:
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=900)
    if p.returncode != 0:
        tail = (p.stdout or "")[-400:] + (p.stderr or "")[-400:]
        raise AssertionError(f"{' '.join(cmd)} → exit {p.returncode}\n{tail.strip()}")
    return " ".join(cmd)


def load(name: str) -> dict:
    p = ROOT / "ui" / name
    assert p.is_file(), f"缺少 {p}"
    txt = p.read_text(encoding="utf-8")
    if p.suffix == ".js":
        marker = "window.__LLM_DATA__ = "
        assert marker in txt, "data.js 结构变了：找不到 __LLM_DATA__ 赋值"
        txt = txt.split(marker, 1)[1].rstrip(";\n")
    return json.loads(txt)


def main() -> int:
    quick = "--quick" in sys.argv[1:]

    # ---------- 构建三件套 ----------
    if not quick:
        check("build_report --check", lambda: run([sys.executable, "build_report.py", "--check"]))
        check("task_defs --verify", lambda: run([sys.executable, "task_defs.py", "--verify"]))
        check("build_index --check", lambda: run([sys.executable, "build_index.py", "--check"]))

    D = load("data.json")  # data.json 是全量对账基线（data.js 可能是 split core）
    tables = D.get("tables") or []
    ms = (D.get("meta") or {}).get("model_stats") or {}
    models = ms.get("models") or []
    tasks = D.get("tasks") or []

    # ---------- 1. 模型身份 ----------
    def identity():
        keys = [m["k"] for m in models]
        disp = [m.get("n") or "" for m in models]
        assert models, "model_stats.models 为空"
        dup = len(disp) - len(set(disp))
        assert dup == 0, f"显示名重复 {dup} 条（应 0）"
        bad = [k for k in keys if mn.norm_model(k) != k]
        assert not bad, f"key 非幂等 {len(bad)}/{len(keys)}，样例：{bad[:3]}"
        return f"{len(models)} 身份 / 显示名唯一 / key 幂等"

    check("模型身份不变量", identity)

    # ---------- 2. 行数对账：data.json ↔ raw ----------
    def reconcile():
        raw_rows = 0
        raw_tables = 0
        for p in sorted((ROOT / "raw").glob("*.json")):
            doc = json.loads(p.read_text(encoding="utf-8"))
            for t in doc.get("tables") or []:
                raw_tables += 1
                raw_rows += len(t.get("rows") or [])
        data_rows = sum(len(t.get("rows") or []) for t in tables)
        assert len(tables) == raw_tables, f"表数不一致：data.json {len(tables)} vs raw {raw_tables}"
        assert data_rows == raw_rows, f"行数不一致：data.json {data_rows} vs raw {raw_rows}"
        return f"{raw_tables} 表 / {raw_rows} 行与 raw 一致"

    check("表/行数对账", reconcile)

    # ---------- 3. 任务场景 ----------
    def task_invariants():
        assert tasks, "tasks 为空"
        missing = []
        for t in tasks:
            for b in t.get("boards") or []:
                if not isinstance(b.get("hits"), int):
                    missing.append(f"{t.get('id')}/{b.get('id')}")
        assert not missing, f"boards[].hits 缺失 {len(missing)} 条：{missing[:3]}"
        return f"{len(tasks)} 场景 / top 已移除 / hits 完整"

    check("任务场景不变量", task_invariants)

    # ---------- 4. UI 产物 ----------
    def ui_data():
        p = ROOT / "ui" / "data.js"
        assert p.is_file(), "缺少 ui/data.js"
        size = p.stat().st_size
        txt = p.read_text(encoding="utf-8")
        js = json.loads(txt.split("window.__LLM_DATA__ = ", 1)[1].rstrip(";\n"))
        assert js.get("tables"), "ui/data.js 无 tables"
        # data.json 保留 tasks[].top 作对账源；ui/data.js 必须已移除（体积优化）
        leftover = [t.get("id") for t in (js.get("tasks") or []) if "top" in (t or {})]
        assert not leftover, f"ui/data.js 的 tasks[].top 未移除：{leftover[:3]}"
        # 分片形态（Architect §S4 判据）：
        #   full  : core 必须含 crosssource，且不得有 meta.shards
        #   split : meta.shards 恰有 model_stats/crosssource 两键，两文件存在且非空，
        #           core 不得再含 model_stats.models 或 crosssource
        meta = js.get("meta") or {}
        shards = meta.get("shards") or None
        if shards:
            assert set(shards) == {"model_stats", "crosssource"}, (
                f"split 模式 meta.shards 键不对：{sorted(shards)}（应恰为 model_stats/crosssource）"
            )
            for k, rel in shards.items():
                p = ROOT / "ui" / rel
                assert p.is_file(), f"split 模式缺分片文件：{rel}"
                assert p.stat().st_size > 0, f"分片文件为空：{rel}"
            assert "crosssource" not in js, "split 模式 core 不应内嵌 crosssource"
            assert not (meta.get("model_stats") or {}).get("models"), (
                "split 模式 core 不应内嵌 model_stats.models"
            )
            mode = "split（分片 " + ", ".join(sorted(shards)) + "）"
        else:
            assert js.get("crosssource"), "full 模式缺 crosssource（且无 meta.shards）"
            assert (meta.get("model_stats") or {}).get("models"), "full 模式缺 model_stats.models"
            mode = "full（内嵌 crosssource + model_stats）"
        return f"ui/data.js {size:,} B / {len(js['tables'])} 表 / 无 tasks[].top / {mode}"

    check("UI 产物结构", ui_data)

    # ---------- 5. 裸名别名口径 ----------
    def alias_guard():
        blocked = set(mn.BARE_ALIAS_BLOCKED)
        approved = set(mn.BARE_ALIAS_APPROVED)
        overlap = blocked & approved
        assert not overlap, f"同一家族同时被批准与禁止：{sorted(overlap)}"
        return f"blocked {len(blocked)} / approved {len(approved)} / 无冲突"

    check("裸名别名名单", alias_guard)

    # ---------- 6. Python↔JS 短路判据一致（防漂移） ----------
    def cross_side_parity():
        # 形态完整的 key 必须原样返回（幂等）
        for good in ("qwen35|p=397b_a17b", "nemotron3nano|p=30b_a3b|v=base", "gpt5|d=0813|v=high"):
            assert mn.norm_model(good) == good, f"well-formed key 未原样返回：{good}"
        # 畸形串必须落回解析（不能原样穿透成幽灵身份）
        for bad in ("foo|p=7b extra", "foo|x=1|p=7b"):
            assert mn.norm_model(bad) != bad, f"畸形串被原样放行：{bad}"
        # JS 侧必须是同一判据（严格整串匹配），不是宽松的包含判定
        js = (ROOT / "ui" / "index.html").read_text(encoding="utf-8")
        strict = r"^[a-z0-9]+(?:\|(?:d=\d{3,8}|p=[a-z0-9_.]+|v=[a-z0-9.]+))*$"
        assert strict in js, (
            "ui/index.html 的 normModel 短路判据与 Python 不一致："
            "应使用严格整串匹配 " + strict
        )
        loose = r"/\|(?:d|p|v)=/"
        assert loose not in js, "ui/index.html 仍存在宽松的包含判定 /\\|(?:d|p|v)=/"
        return "两侧判据一致（严格整串匹配）+ 畸形串 fail-safe"

    check("Python↔JS 短路判据", cross_side_parity)

    # ---------- 7. L3 稳定失败门槛（Chief 裁定：连续 ≥2 次才跳过） ----------
    def l3_threshold():
        import os
        import tempfile

        import source_kit

        with tempfile.TemporaryDirectory() as td:
            key = "l3probe::table"

            def fresh() -> object:
                fs = source_kit.FetchState(Path(td) / "s.json", min_interval_days=7)
                fs.records = {}
                return fs

            os.environ.pop("LLM_RANK_L3", None)
            os.environ.pop("LLM_RANK_L3_MIN_FAILURES", None)
            fs = fresh()
            fs.note_failure(key, "boom-1")
            assert fs.failure_active(key) is False, "单次失败不应触发跳过（必须下一轮重试）"
            fs.note_failure(key, "boom-2")
            assert fs.failure_active(key) is True, "连续两次失败应触发跳过（稳定失败）"

            os.environ["LLM_RANK_L3"] = "0"
            fs2 = fresh()
            fs2.note_failure(key, "b1")
            fs2.note_failure(key, "b2")
            assert fs2.failure_active(key) is False, "LLM_RANK_L3=0 时必须永不跳过"
            os.environ.pop("LLM_RANK_L3", None)

            os.environ["LLM_RANK_L3_MIN_FAILURES"] = "3"
            fs3 = fresh()
            for i in range(2):
                fs3.note_failure(key, f"b{i}")
            assert fs3.failure_active(key) is False, "阈值=3 时两次失败不应跳过"
            fs3.note_failure(key, "b3")
            assert fs3.failure_active(key) is True, "阈值=3 时三次失败应跳过"
            os.environ.pop("LLM_RANK_L3_MIN_FAILURES", None)

            # 内容恢复正常后必须清除 failure，避免旧失败把好数据挡在门外
            fs4 = fresh()
            fs4.note_failure(key, "b1")
            fs4.note_failure(key, "b2")
            assert fs4.failure_active(key) is True
            fs4.note_changed(key, {"category_id": "t", "rows": [], "as_of": "2026-01-01"})
            assert fs4.failure_active(key) is False, "成功取数后必须清除 failure"

        return "单次失败不跳过 / 连续 2 次跳过 / 阈值与开关可调 / 成功清除"

    check("L3 稳定失败门槛", l3_threshold)

    # ---------- 汇总 ----------
    width = max(len(n) for n, _, _ in RESULTS)
    print()
    for name, ok, detail in RESULTS:
        print(f"  {'PASS' if ok else 'FAIL'}  {name.ljust(width)}  {detail}")
    failed = [n for n, ok, _ in RESULTS if not ok]
    print()
    if failed:
        print(f"selfcheck: FAIL（{len(failed)}/{len(RESULTS)} 项失败）")
        return 1
    print(f"selfcheck: PASS（{len(RESULTS)} 项全过）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
