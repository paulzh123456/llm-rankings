# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas", "pyarrow", "requests"]
# ///
"""LMArena arena-text 自愈：探测 config=text → 必要时补抓 → 复核 degraded 清除。

用法：
  uv run fetchers/lmarena_selfheal.py --probe-only   # 只探测，不抓取
  uv run fetchers/lmarena_selfheal.py                # 探测 + 需要时补抓 + 复核
  uv run fetchers/lmarena_selfheal.py --all          # 即使未降级也探测并（如可用）补抓

退出码：0 = 健康/无需处理；1 = 补抓后仍 degraded；2 = 探测失败。
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent          # llm-rankings/fetchers
ROOT = HERE.parent
RAW = ROOT / "raw"
FETCHER = HERE / "fetch_lmarena.py"


def read_degraded() -> tuple[bool, list[str], int]:
    path = RAW / "arena-text.json"
    if not path.is_file():
        print(f"错误：找不到 {path}", file=sys.stderr)
        return False, [], 0
    doc = json.loads(path.read_text(encoding="utf-8"))
    return bool(doc.get("degraded")), list(doc.get("degraded_tables") or []), len(doc.get("tables") or [])


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="LMArena arena-text 自愈")
    ap.add_argument("--probe-only", action="store_true", help="只探测 config=text，不抓取")
    ap.add_argument("--all", action="store_true", help="即使 raw 未标 degraded 也执行探测")
    args = ap.parse_args(argv)

    degraded, degraded_tables, table_count = read_degraded()
    print(f"arena-text: tables={table_count} degraded={degraded} "
          f"degraded_tables={len(degraded_tables)}")
    if not degraded and not args.all:
        print("状态健康（未标记 degraded），无需自愈")
        return 0

    # 探测上游 parquet 清单（只读、不下载数据）
    sys.path.insert(0, str(HERE))
    try:
        import fetch_lmarena as lm
        urls = lm.parquet_urls()
    except Exception as exc:  # noqa: BLE001
        print(f"探测失败：{type(exc).__name__}: {exc}", file=sys.stderr)
        return 2
    present = "text" in urls
    print(f"probe: config=text present={int(present)} available_configs={len(urls)}")
    if args.probe_only:
        print("PROBE_ONLY " + ("OK" if present else "MISSING"))
        return 0
    if not present:
        print("DEGRADED_REMAINS：上游 config=text 仍未恢复，本轮保持旧快照（下轮继续探测）")
        return 0

    # 上游已恢复：补抓
    print(f"补抓：{FETCHER.name}（uv run 子进程）")
    proc = subprocess.run([sys.executable, str(FETCHER)], cwd=str(ROOT), check=False,
                          text=True, capture_output=True, encoding="utf-8", errors="replace")
    if proc.returncode != 0:
        print(f"补抓失败（退出码 {proc.returncode}）：{proc.stderr[-800:]}", file=sys.stderr)
        return 1
    print((proc.stdout or "").strip()[-800:])

    # 复核：重新读 raw，确认 degraded 清掉
    degraded2, tables2, table_count2 = read_degraded()
    print(f"复核：tables={table_count2} degraded={degraded2} degraded_tables={len(tables2)}")
    if degraded2:
        print("HEAL_FAILED：补抓后仍为 degraded")
        return 1
    print("HEALED：degraded 标记已清除")
    return 0


if __name__ == "__main__":
    sys.exit(main())
