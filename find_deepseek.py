# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""在已验证的 raw 数据里查 DeepSeek 系模型的当前排名（回答『V4.1-1027 上线了，榜里怎么没有』）。"""

from __future__ import annotations

import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent

for p in sorted((HERE / "raw").glob("*.json")):
    doc = json.loads(p.read_text(encoding="utf-8"))
    hits = []
    for t in doc.get("tables") or []:
        for r in t.get("rows") or []:
            m = str(r.get("model") or "")
            if re.search(r"deepseek", m, re.I):
                hits.append((t.get("category_id"), r.get("rank"), m, r.get("score"),
                             t.get("as_of")))
    if hits:
        print(f"## {doc.get('group')}")
        for cid, rank, m, score, as_of in sorted(hits, key=lambda x: (x[0], x[1] or 999))[:60]:
            print(f"  {cid:<42} rank={rank:<4} {m:<38} score={score}  as_of={as_of}")
