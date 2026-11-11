# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""一键更新数据管线：重拉选中分组的原始数据 → 重建报告 / 派工表 / 界面数据。

用法：
  uv run refresh_data.py                 # 快速更新（走注册表的 default_groups()）
  uv run refresh_data.py --all           # 全部可自动重拉的分组
  uv run refresh_data.py --groups lmarena,official,llmstats,openrouter
  uv run refresh_data.py --no-fetch      # 只重建派生文件（不联网）

分组清单**不在本文件维护**：唯一真源是 `source_registry.py`（ADR-001 §3.1）。
新增数据源 = 在注册表加一条 SourceSpec + 写一个 fetcher，无需改本文件的任何清单。

时间戳语义（审计 M4 根因修复）：重建产物里的「生成时间」只有**真正拉取过**才推进到
「现在」；`--no-fetch`（以及单独运行任一 build_* 脚本）沿用 `raw/` 里最新的
`generated_at`。因此不拉数据时重复重建是**逐字节幂等**的，工作区不会常态化变脏。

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

if str(HERE) not in sys.path:                   # 允许直接 `uv run refresh_data.py`
    sys.path.insert(0, str(HERE))
from source_registry import default_groups as registry_default_groups  # noqa: E402
from source_registry import fetch_units, parse_window_spec, resolve_fetch_keys  # noqa: E402

# 取数计划来自注册表（唯一真源）：**按取数单元去重**。
# 一个 fetcher 可能产出多个分组（LMArena 出 arena-text + arena-media），
# 若按分组循环就会把同一个脚本跑两遍 —— 这里按单元跑一次。
FETCH_UNITS = fetch_units()
UNIT_BY_KEY = {u.key: u for u in FETCH_UNITS}
DEFAULT_GROUPS = registry_default_groups()

# (step-id, 说明, 脚本, 超时, 支持的参数集)
#   stamp  = 接受 --stamp（只有真正拉取过才推进时间戳，M4）
#   window = 接受 --window-months（ADR-002 有效数据基础窗口）
REBUILD = [
    ("rebuild:report", "重建主报告与 CSV", "build_report.py", 600, {"stamp", "window"}),
    ("rebuild:routing", "重建派工速查表", "build_routing.py", 300, {"stamp", "window"}),
    ("rebuild:task-matrix", "重建五大任务 Top10", "build_task_matrix.py", 300, {"window"}),
    ("rebuild:ui", "重建界面数据 data.js", "build_ui_data.py", 300, {"stamp"}),
]


def now() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def emit(sid: str, status: str, detail: str = "") -> None:
    print(f"[step] {sid} | {status}" + (f" | {detail}" if detail else ""), flush=True)


def uv_exe() -> str:
    return shutil.which("uv") or "uv"


def run_script(rel: str, timeout: int, extra_args: list[str] | None = None) -> tuple[bool, str]:
    """跑一个 PEP 723 脚本；返回 (是否成功, 末段输出)。"""
    script = HERE / rel
    if not script.exists():
        return False, f"脚本不存在：{rel}"
    env = {**__import__("os").environ, "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"}
    argv = [uv_exe(), "run", str(script), *(extra_args or [])]
    try:
        proc = subprocess.run(
            argv,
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


def stamp_now() -> str:
    """重建产物用的「本次真拉取」时间戳（UTC+8，带偏移）。"""
    from datetime import timedelta, timezone
    return datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="llm-rankings 数据一键更新")
    ap.add_argument("--groups", default="",
                    help=f"逗号分隔，取数单元：{','.join(UNIT_BY_KEY)}（也接受分组 id 作别名）")
    ap.add_argument("--all", action="store_true", help="全部可自动重拉的分组")
    ap.add_argument("--no-fetch", action="store_true", help="跳过取数，只重建派生文件")
    ap.add_argument("--window-months", default="3",
                    help="有效数据基础窗口（月，默认 3；0 或 all = 全部）。"
                         "只影响 md 报告/派工表/五大任务表的生成口径，raw/csv/data.js 始终全量")
    args = ap.parse_args(argv)

    try:
        window_months = parse_window_spec(args.window_months)
    except ValueError:
        print(f"错误：--window-months 非法（{args.window_months!r}）", file=sys.stderr)
        return 2

    if args.all:
        groups = [u.key for u in FETCH_UNITS if u.fetcher]
    elif args.groups:
        groups, bad = resolve_fetch_keys([args.groups])
        if bad:
            print(f"错误：未知分组 {bad}（可选：{', '.join(UNIT_BY_KEY)}）", file=sys.stderr)
            return 2
    else:
        groups = list(DEFAULT_GROUPS)

    if not groups:
        print(f"错误：没有可更新的分组（可选：{', '.join(UNIT_BY_KEY)}）", file=sys.stderr)
        return 2

    t0 = time.time()
    print(f"=== llm-rankings 数据更新 {now()} ===")
    print(f"取数分组：{', '.join(groups)}")

    results = {"fetch": {}, "rebuild": {}, "ok": True, "groups": groups}
    fetched_any = False
    if not args.no_fetch:
        for key in groups:
            unit = UNIT_BY_KEY[key]
            sid = f"fetch:{key}"
            if unit.fetcher is None:
                emit(sid, "warn", "该组暂无自动重拉脚本，保留当前快照")
                results["fetch"][key] = {"ok": False, "detail": "无自动脚本"}
                continue
            covers = f"（产出 {', '.join(unit.groups)}）" if len(unit.groups) > 1 else ""
            emit(sid, "running", f"{unit.label}{covers} → {unit.fetcher}")
            ok, detail = run_script(unit.fetcher, unit.timeout)
            emit(sid, "ok" if ok else "warn", detail)
            results["fetch"][key] = {"ok": ok, "detail": detail, "groups": list(unit.groups)}
            fetched_any = fetched_any or ok

    # M4：时间戳只在真正拉取成功后推进；--no-fetch 沿用 raw/ 最新 generated_at（各脚本自行解析）
    stamp_args = ["--stamp", stamp_now()] if fetched_any else []
    window_args = ["--window-months", str(window_months)]
    if fetched_any:
        print(f"本次有取数成功 → 重建时间戳推进到 {stamp_args[1]}")
    else:
        print("本次未取数成功 → 重建沿用 raw/ 最新 generated_at（产物幂等）")

    for sid, label, rel, timeout, supported in REBUILD:
        emit(sid, "running", label)
        extra = (stamp_args if "stamp" in supported else []) + \
                (window_args if "window" in supported else [])
        ok, detail = run_script(rel, timeout, extra or None)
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
