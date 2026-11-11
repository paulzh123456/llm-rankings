# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""打印 raw/*.json 的表清单（category_id / 行数 / 来源 / as_of / notes），供 Lead 盘点与核对。

用法：uv run llm-rankings/inventory.py [group ...]
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAW = HERE / "raw"


def main(argv: list[str]) -> int:
    groups = argv or [p.stem for p in sorted(RAW.glob("*.json"))]
    for g in groups:
        p = RAW / f"{g}.json"
        if not p.is_file():
            print(f"## {g}: 未交付")
            continue
        doc = json.loads(p.read_text(encoding="utf-8"))
        tbls = doc.get("tables") or []
        print(f"## {g}  —— {len(tbls)} 张表 / {sum(len(t.get('rows') or []) for t in tbls)} 行 "
              f"| generated_at={doc.get('generated_at')}")
        for t in tbls:
            rows = t.get("rows") or []
            top = rows[0] if rows else {}
            print(f"  - {t.get('category_id')} | {len(rows):>3} 行 | as_of={t.get('as_of')} | "
                  f"{t.get('source_name')} | {t.get('metric')}")
            print(f"      name={t.get('category_name')}")
            print(f"      notes={t.get('notes')}")
            print(f"      top1={top.get('model')} / {top.get('score')}")
        fs = doc.get("failed_sources") or []
        if fs:
            print("  failed_sources:")
            for f in fs:
                print(f"    ! {f.get('name')} | {f.get('url')} | {f.get('reason')}")
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
