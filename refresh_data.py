# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""一键更新数据管线：重拉选中分组的原始数据 → 重建报告 / 派工表 / 界面数据。

用法：
  uv run refresh_data.py                 # 快速更新（LMArena + HF 官方基准 + LLM Stats）
  uv run refresh_data.py --all           # 全部可自动重拉的分组
  uv run refresh_data.py --groups lmarena,official,llmstats,code,misc
  uv run refresh_data.py --no-fetch      # 只重建派生文件（不联网）

输出约定（供 ui/serve_ui.py 解析进度）：
  [step] <id> | <pending|running|ok|warn|err> | <detail>
  __RESULT__ {json}

退出码：重建步骤全部成功 → 0；否则 1。取数失败只记 warn（该组保留旧快照）。
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent          # llm-rankings/
TZ_NAME = "UTC+8"

FETCHERS = {
    "lmarena": ("fetchers/fetch_lmarena.py", "LMArena 榜单（22 个 config）", 1800),
    "official": ("fetch_official_bench.py", "HF 官方基准（58 个官方榜）", 900),
    "code": ("fetchers/collect_code_bench.py", "代码与软件工程榜", 900),
    "misc": ("fetchers/build_misc.py", "嵌入/检索与其他专项（MTEB 全量）", 1800),
    "llmstats": ("fetchers/fetch_llmstats.py", "LLM Stats（16 综合榜 + 20 基准榜）", 900),
    "audio": (None, "语音榜（暂无自动重拉脚本）", 0),
}

REBUILD = [
    ("rebuild:report", "重建主报告与 CSV", "build_report.py", 600),
    ("rebuild:routing", "重建派工速查表", "build_routing.py", 300),
    ("rebuild:task-matrix", "重建五大任务 Top10", "build_task_matrix.py", 300),
    ("rebuild:ui", "重建界面数据 data.js", "build_ui_data.py", 300),
]

DEFAULT_GROUPS = ["lmarena", "official", "llmstats"]


def now() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def emit(sid: str, status: str, detail: str = "") -> None:
    print(f"[step] {sid} | {status}" + (f" | {detail}" if detail else ""), flush=True)


def uv_exe() -> str:
    return shutil.which("uv") or "uv"


def run_script(rel: str, timeout: int) -> tuple[bool, str]:
    """跑一个 PEP 723 脚本；返回 (是否成功, 末段输出)。"""
    script = HERE / rel
    if not script.exists():
        return False, f"脚本不存在：{rel}"
    env = {**__import__("os").environ, "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"}
    try:
        proc = subprocess.run(
            [uv_exe(), "run", str(script)],
            cwd=str(HERE),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            env=env,
        )
    except subprocess.TimeoutExpired:
        return False, f"超时（>{timeout}s）"
    except Exception as exc:  # noqa: BLE001
        return False, f"启动失败：{exc}"
    out = (proc.stdout or "").strip()
    err = (proc.stderr or "").strip()
    tail = "\n".join((out + ("\n" + err if err else "")).splitlines()[-12:])
    for line in out.splitlines()[-8:]:
        print(f"    {line}", flush=True)
    if err:
        for line in err.splitlines()[-4:]:
            print(f"    {line}", flush=True)
    ok = proc.returncode == 0
    summary = tail.splitlines()[-1] if tail else ""
    return ok, (summary if ok else f"退出码 {proc.returncode}：{summary}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="llm-rankings 数据一键更新")
    ap.add_argument("--groups", default="", help="逗号分隔：lmarena,official,llmstats,code,misc,audio")
    ap.add_argument("--all", action="store_true", help="全部可自动重拉的分组")
    ap.add_argument("--no-fetch", action="store_true", help="跳过取数，只重建派生文件")
    args = ap.parse_args(argv)

    if args.all:
        groups = [g for g in FETCHERS if FETCHERS[g][0]]
    elif args.groups:
        groups = [g.strip() for g in args.groups.split(",") if g.strip()]
    else:
        groups = list(DEFAULT_GROUPS)

    unknown = [g for g in groups if g not in FETCHERS]
    if unknown:
        print(f"错误：未知分组 {unknown}（可选：{', '.join(FETCHERS)}）", file=sys.stderr)
        return 2

    t0 = time.time()
    print(f"=== llm-rankings 数据更新 {now()} ===")
    print(f"取数分组：{', '.join(groups) if groups else '（跳过）'}")

    results = {"fetch": {}, "rebuild": {}, "ok": True, "groups": groups}
    if not args.no_fetch:
        for g in groups:
            sid = f"fetch:{g}"
            rel, label, timeout = FETCHERS[g]
            if rel is None:
                emit(sid, "warn", "该组暂无自动重拉脚本，保留当前快照")
                results["fetch"][g] = {"ok": False, "detail": "无自动脚本"}
                continue
            emit(sid, "running", f"{label} → {rel}")
            ok, detail = run_script(rel, timeout)
            emit(sid, "ok" if ok else "warn", detail)
            results["fetch"][g] = {"ok": ok, "detail": detail}

    for sid, label, rel, timeout in REBUILD:
        emit(sid, "running", label)
        ok, detail = run_script(rel, timeout)
        emit(sid, "ok" if ok else "err", detail)
        results["rebuild"][sid] = {"ok": ok, "detail": detail}
        if not ok:
            results["ok"] = False

    elapsed = round(time.time() - t0, 1)
    print(f"=== 完成（{elapsed}s）===")
    print("__RESULT__ " + json.dumps({**results, "elapsed": elapsed}, ensure_ascii=False),
          flush=True)
    return 0 if results["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
