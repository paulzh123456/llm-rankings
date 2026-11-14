# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""更新节奏报告：从 `index/fetch-state.json` 的 history 与 `index/llm-rankings.db` 的 runs 生成。

说明：
- 每个取数单元的真实探针/更新间隔来自 fetch-state 的 `history`（最近 120 次）；
- `runs` 是全站重建历史（raw 指纹变化 / 数据量），用于观察整体更新节奏；
- 样本 < 2 时输出「样本不足」，等两周数据够了再下结论。

用法：
  uv run report_update_cadence.py
  uv run report_update_cadence.py --json       # 机器可读
  uv run report_update_cadence.py --min-samples 3
"""
from __future__ import annotations

import argparse
import itertools
import json
import sqlite3
import statistics
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from source_registry import fetch_units

STATE = ROOT / "index" / "fetch-state.json"
DB = ROOT / "index" / "llm-rankings.db"


def _parse(ts: str) -> datetime | None:
    try:
        return datetime.fromisoformat(str(ts).replace("Z", "+00:00"))
    except ValueError:
        return None


def _intervals(points: list[datetime]) -> list[float]:
    out = []
    for a, b in itertools.pairwise(points):
        delta = (b - a).total_seconds() / 86400
        if delta >= 0:
            out.append(round(delta, 2))
    return out


def build_report(min_samples: int = 2) -> dict:
    state = json.loads(STATE.read_text(encoding="utf-8")) if STATE.is_file() else {}
    sources_state = state.get("sources") or {}
    units = {u.key: u for u in fetch_units()}
    rows = []
    for key, unit in units.items():
        rec = sources_state.get(key) or {}
        hist = rec.get("history") or []
        times = [_parse(x.get("at")) for x in hist if x.get("at")]
        times = [t for t in times if t is not None]
        if not times and rec.get("last_run"):
            t = _parse(rec["last_run"])
            if t:
                times = [t]
        intervals = _intervals(times)
        rows.append({
            "fetch_unit": key,
            "groups": list(unit.groups),
            "fetcher": unit.fetcher,
            "min_interval_days": rec.get("min_interval_days", state.get("min_interval_days")),
            "last_run": rec.get("last_run"),
            "last_result": rec.get("result"),
            "degraded_tables": len(rec.get("degraded_tables") or []),
            "history_samples": len(times),
            "interval_days": intervals,
            "median_interval_days": round(statistics.median(intervals), 2) if intervals else None,
            "min_interval_observed": min(intervals) if intervals else None,
            "max_interval_observed": max(intervals) if intervals else None,
            "conclusion": f"样本不足（需 ≥{min_samples} 次）" if len(times) < min_samples else "可评估",
        })

    runs = []
    if DB.is_file():
        con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
        try:
            runs = [
                dict(zip(("run_id", "run_at", "raw_fingerprint", "raw_files", "table_count",
                          "row_count", "model_count", "duration_ms", "builder_version"), row))
                for row in con.execute(
                    "SELECT run_id, run_at, raw_fingerprint, raw_files, table_count, row_count, "
                    "model_count, duration_ms, builder_version FROM runs ORDER BY run_id")
            ]
        finally:
            con.close()
    run_times = [_parse(r["run_at"]) for r in runs]
    run_times = [t for t in run_times if t]
    run_intervals = _intervals(run_times)
    return {
        "state_file": str(STATE),
        "db_file": str(DB),
        "sources": rows,
        "runs": {
            "count": len(runs),
            "first_run": runs[0]["run_at"] if runs else None,
            "last_run": runs[-1]["run_at"] if runs else None,
            "interval_days": run_intervals,
            "median_interval_days": round(statistics.median(run_intervals), 2) if run_intervals else None,
        },
        "min_samples": min_samples,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="各源更新节奏报表")
    ap.add_argument("--json", action="store_true", help="输出 JSON（默认人类可读）")
    ap.add_argument("--min-samples", type=int, default=2, help="判定可评估所需的历史样本数")
    args = ap.parse_args(argv)
    report = build_report(args.min_samples)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=1))
        return 0
    print("更新时间节奏报表（fetch-state history + index/runs）")
    print(f"state={report['state_file']}  db={report['db_file']}")
    print(f"{'fetch_unit':<18} {'groups':<30} {'min':>4} {'last_result':<10} {'samples':>7} "
          f"{'median_d':>9} {'range_d':>14} conclusion")
    for r in report["sources"]:
        groups = ",".join(r["groups"])
        rng = (f"{r['min_interval_observed']}~{r['max_interval_observed']}"
               if r["interval_days"] else "—")
        print(f"{r['fetch_unit']:<18} {groups[:30]:<30} {r['min_interval_days']!s:>4} "
              f"{r['last_result']!s:<10} {r['history_samples']:>7} "
              f"{r['median_interval_days']!s:>9} {rng:>14} {r['conclusion']}")
    rr = report["runs"]
    print(f"\n全站重建 runs：{rr['count']} 次"
          f"（{rr['first_run']} ~ {rr['last_run']}，中位间隔 {rr['median_interval_days']} 天）")
    print("提示：samples<2 表示该源尚无足够历史；等真实运行两周后复跑本工具即可得出结论。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
