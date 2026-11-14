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

退出码：重建步骤全部成功 → 0；否则 1。取数失败只记 warn（该组保留旧快照）；
部分表未返回时自动从抓取前快照补回，raw 标 `degraded` 且 step 升为 warn（不静默通过）。
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent          # llm-rankings/
TZ_NAME = "UTC+8"

if str(HERE) not in sys.path:                   # 允许直接 `uv run refresh_data.py`
    sys.path.insert(0, str(HERE))
from source_registry import default_groups as registry_default_groups  # noqa: E402
from source_registry import fetch_units, min_interval_days, parse_window_spec, resolve_fetch_keys  # noqa: E402
from source_kit import FetchState

# ── S2：并发取数（只并发 fetch 单元；REBUILD 仍串行）与源级条件跳过 ──
STATE_PATH = HERE / "index" / "fetch-state.json"
FETCH_PARALLEL = max(1, int(os.environ.get("LLM_RANK_FETCH_PARALLEL", "3")))
MIN_INTERVAL_DAYS = float(os.environ.get("LLM_RANK_MIN_INTERVAL_DAYS", "1"))
_STATE_LOCK = threading.Lock()          # fetch 单元并发时保护 fetch-state.json
L3_PREFIX = "fail::"                    # L3 表级失败键前缀


def _sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _unit_raw_files(unit) -> list[Path]:
    return [HERE / "raw" / f"{g}.json" for g in unit.groups]


def _read_state() -> dict:
    try:
        return json.loads(STATE_PATH.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return {}


def _write_state(doc: dict) -> None:
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    STATE_PATH.write_text(json.dumps(doc, ensure_ascii=False, indent=1, sort_keys=True),
                          encoding="utf-8")


def _source_skip(key: str, unit, state: dict) -> str | None:
    rec = (state.get("sources") or {}).get(key) or {}
    if os.environ.get("LLM_RANK_FORCE_FETCH") == "1":
        return None
    last = rec.get("last_run")
    if not last or rec.get("result") not in ("changed", "unchanged"):
        return None
    try:
        last_t = datetime.fromisoformat(last)
    except ValueError:
        return None
    if datetime.fromisoformat(last).tzinfo is None:
        last_t = last_t.astimezone()
    days = min_interval_days(key, default=MIN_INTERVAL_DAYS)
    if days is None:          # 不按时钟跳过（如 audio 快照组）
        return None
    if datetime.now().astimezone() - last_t.astimezone() < timedelta(days=days):
        files = _unit_raw_files(unit)
        if files and all(f.is_file() for f in files):
            return f"skipped: unchanged within min_interval（{days:g}d，0 请求）"
    return None


def _l3_unit_interval(key: str) -> float | None:
    """取数单元的实际调度间隔（天）；None = 不做时间跳过（audio 快照组）。"""
    return min_interval_days(key, default=MIN_INTERVAL_DAYS)


def _l3_table_keys(unit) -> list[str]:
    """本单元 raw 里已知的表级 L3 键（`fail::<group>::<category_id>`）。"""
    keys: list[str] = []
    for f in _unit_raw_files(unit):
        if not f.is_file():
            continue
        try:
            doc = json.loads(f.read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001, S112
            continue
        group = str(doc.get("group") or f.stem)
        for t in doc.get("tables") or []:
            cid = str(t.get("category_id") or "")
            if cid:
                keys.append(f"{L3_PREFIX}{group}::{cid}")
    return keys


def _l3_skip(unit, key: str) -> str | None:
    """取数前查 L3：本单元**所有已知表**都达到稳定失败门槛且在间隔内 → 跳过。

    修订口径（Chief 2026-11-15）：`count >= 2`（`LLM_RANK_L3_MIN_FAILURES`）才算稳定；
    `LLM_RANK_L3=0` 整体关闭（只记录不跳过）；`--force` / `LLM_RANK_FORCE_FETCH=1` 绕过。
    单张表失败不跳过整个单元，避免一个新表/空榜把整组挡在门外。
    """
    if os.environ.get("LLM_RANK_FORCE_FETCH") == "1":
        return None
    days = _l3_unit_interval(key)
    if days is None:
        return None
    with _STATE_LOCK:
        fs = FetchState(STATE_PATH, min_interval_days=days)
        keys = _l3_table_keys(unit)
        if keys and all(fs.failure_active(k) for k in keys):
            return f"skipped: cached_failure within min_interval（{days:g}d，稳定失败，0 请求）"
    return None


def _l3_update(unit, key: str, ok: bool, detail: str) -> None:
    """L3 写状态：失败给**表级 key** 记 failure；成功清 failure（并刷新 last_checked）。"""
    days = _l3_unit_interval(key) or MIN_INTERVAL_DAYS
    with _STATE_LOCK:
        state = _read_state()
        fs = FetchState(STATE_PATH, min_interval_days=days)
        fs.records = state.get("tables") or {}
        keys = _l3_table_keys(unit)
        if not ok:
            for k in keys or [f"{L3_PREFIX}unit::{key}"]:
                fs.note_failure(k, detail)
        else:
            for k in keys:
                fs.note_changed(k, {"category_id": k.split("::")[-1], "rows": [], "as_of": ""})
        state["tables"] = fs.records
        _write_state(state)


def _data_fingerprint(unit) -> str:
    """按「表内容」而不是文件字节算指纹——generated_at 每次都变，不能作为变更判据。"""
    h = hashlib.sha256()
    for f in _unit_raw_files(unit):
        if not f.is_file():
            continue
        try:
            doc = json.loads(f.read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001
            continue
        for tb in sorted(doc.get("tables") or [], key=lambda x: str(x.get("category_id"))):
            h.update(str(tb.get("category_id")).encode())
            h.update(json.dumps(tb.get("rows") or [], sort_keys=True, ensure_ascii=False).encode())
    return h.hexdigest()


def _unit_degraded(unit) -> list[str]:
    """本单元产出的 raw 里被 fetcher 标为 degraded 的表 id（本次未返回、沿用旧快照）。"""
    ids: list[str] = []
    for f in _unit_raw_files(unit):
        if not f.is_file():
            continue
        try:
            doc = json.loads(f.read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001, S112
            continue
        if doc.get("degraded"):
            ids.extend(str(x) for x in doc.get("degraded_tables") or [])
    return ids


def _snapshot_unit_raw(unit) -> dict[str, dict]:
    """取数前快照本单元的 raw 文档（内存），用于部分失败时 per-table 补回。"""
    snap: dict[str, dict] = {}
    for f in _unit_raw_files(unit):
        if not f.is_file():
            continue
        try:
            snap[f.name] = json.loads(f.read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001, S112
            continue
    return snap


def _restore_missing_tables(unit, snapshot: dict[str, dict]) -> list[str]:
    """通用护栏（per-table）：fetcher 写回后若少了抓取前存在的表，从快照补回并标 degraded。

    不依赖各 fetcher 自己实现保旧逻辑——单源部分失败（429 / config 消失 / 解析异常）
    即使脚本退出 0，也不会缩表。补回的表 notes 标 degraded，raw 顶层写
    `degraded=true` + `degraded_tables`；下轮 `result=degraded` 会重探。
    """
    kept: list[str] = []
    for f in _unit_raw_files(unit):
        old = snapshot.get(f.name)
        if not old or not f.is_file():
            continue
        try:
            new = json.loads(f.read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001, S112
            continue
        new_tables = list(new.get("tables") or [])
        have = {t.get("category_id") for t in new_tables}
        missing = [t for t in old.get("tables") or [] if t.get("category_id") not in have]
        if not missing:
            continue
        ids: list[str] = []
        for t in missing:
            t = dict(t)
            t["notes"] = (t.get("notes") or "").rstrip("。") + \
                "｜本次抓取未返回该表，沿用上次快照（degraded）"
            new_tables.append(t)
            ids.append(str(t.get("category_id")))
        new["tables"] = new_tables
        new["degraded"] = True
        new["degraded_tables"] = sorted(set(list(new.get("degraded_tables") or []) + ids))
        f.write_text(json.dumps(new, ensure_ascii=False, indent=2), encoding="utf-8")
        kept.extend(ids)
    return kept


def _record_source(key: str, unit, before: dict, ok: bool,
                   degraded: list[str] | None = None) -> str:
    after = {f.name: _sha256_file(f) if f.is_file() else "" for f in _unit_raw_files(unit)}
    fingerprint = _data_fingerprint(unit)
    if not ok:
        result = "failed"
    elif degraded:
        result = "degraded"          # 部分表沿用旧快照：下一轮必须重探，不进入 min_interval 跳过
    else:
        result = "unchanged" if fingerprint == before.get("data_sha") else "changed"
    with _STATE_LOCK:
        state = _read_state()
        last_run = datetime.now().astimezone().isoformat(timespec="seconds")
        old = (state.get("sources") or {}).get(key) or {}
        history = list(old.get("history") or [])
        history.append({"at": last_run, "result": result, "data_sha": fingerprint,
                        "degraded": list(degraded or [])})
        history = history[-120:]
        state.setdefault("sources", {})[key] = {
            "last_run": last_run,
            "result": result,
            "raw": after,
            "data_sha": fingerprint,
            "min_interval_days": min_interval_days(key, default=MIN_INTERVAL_DAYS),
            "degraded_tables": degraded or [],
            # 真实更新节奏报表用：保留最近 120 次取数结果（很小；不包含数据本体）
            "history": history,
        }
        _write_state(state)
    return result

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
    ("rebuild:task-matrix", "重建任务场景 Top30", "build_task_matrix.py", 300, {"window"}),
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
                         "只影响 md 报告/派工表/任务场景表的生成口径，raw/csv/data.js 始终全量")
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
    fetch_elapsed = 0.0
    if not args.no_fetch:
        state = _read_state()

        def _do_fetch(key: str) -> tuple[str, dict, str]:
            unit = UNIT_BY_KEY[key]
            sid = f"fetch:{key}"
            if unit.fetcher is None:
                return key, {"ok": False, "detail": "无自动脚本"}, ""
            covers = f"（产出 {', '.join(unit.groups)}）" if len(unit.groups) > 1 else ""
            skip = _source_skip(key, unit, state)
            if skip:
                return key, {"ok": True, "detail": skip, "groups": list(unit.groups),
                             "skipped": True}, skip
            l3_skip = _l3_skip(unit, key)
            if l3_skip:
                return key, {"ok": True, "detail": l3_skip, "groups": list(unit.groups),
                             "skipped": True, "cached_failure": True}, l3_skip
            before = {"data_sha": _data_fingerprint(unit)}
            snapshot = _snapshot_unit_raw(unit)
            emit(sid, "running", f"{unit.label}{covers} → {unit.fetcher}")
            ok, detail = run_script(unit.fetcher, unit.timeout)
            restored = _restore_missing_tables(unit, snapshot)
            degraded = _unit_degraded(unit)
            result = _record_source(key, unit, before, ok, degraded)
            _l3_update(unit, key, ok, detail)
            detail = f"{detail}｜条件判定: {result}"
            if restored:
                detail += f"｜自动补回 {len(restored)} 张表"
            if degraded:
                detail += f"｜degraded: {len(degraded)} 张表沿用旧快照"
            return key, {"ok": ok, "detail": detail, "groups": list(unit.groups),
                         "result": result, "degraded": bool(degraded),
                         "degraded_tables": degraded}, detail

        t_fetch = time.time()
        with ThreadPoolExecutor(max_workers=FETCH_PARALLEL) as pool:
            futs = {pool.submit(_do_fetch, k): k for k in groups}
            for fut in as_completed(futs):
                key, rec, detail = fut.result()
                sid = f"fetch:{key}"
                if rec.get("skipped"):
                    emit(sid, "ok", rec["detail"])
                elif UNIT_BY_KEY[key].fetcher is None:
                    emit(sid, "warn", "该组暂无自动重拉脚本，保留当前快照")
                else:
                    emit(sid, "ok" if rec["ok"] and not rec.get("degraded") else "warn", detail)
                results["fetch"][key] = rec
                fetched_any = fetched_any or (rec["ok"] and not rec.get("skipped"))
        fetch_elapsed = round(time.time() - t_fetch, 1)
        print(f"取数阶段墙钟：{fetch_elapsed}s（并发度 {FETCH_PARALLEL}）")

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
    results["fetch_elapsed"] = fetch_elapsed
    results["rebuild_elapsed"] = round(elapsed - fetch_elapsed, 1)
    print(f"=== 完成（{elapsed}s，取数 {fetch_elapsed}s / 重建 {results['rebuild_elapsed']}s）===")
    print("__RESULT__ " + json.dumps({**results, "elapsed": elapsed}, ensure_ascii=False),
          flush=True)
    return 0 if results["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
