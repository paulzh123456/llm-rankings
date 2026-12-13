# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""migrate_v12.py — W491-v1.2 的 resource-map.md §4 迁移（一次性）

  A1 `official_artpark-iisc-vaani-benchmark-v1-0`               : 21 → 12
  B1 `official_vlabench-vlabench-primitive-ft-lerobot-video`    : 02 → 20
  B2 `official_swe-bench-swe-bench-multimodal`                  : 09 → 01
  B3 cluster 21 补列 3 个漏列 id(style_control 三兄弟;下游仍按模式排除)
  B4 cluster 12 的 `official_liquidai-audio-fc` 加备注「音频基础能力」

并把 §4 各 cluster 头部「N 类 / N 行」按 **CSV 实际**重算(头计数 = 列出 id 数 = CSV 行数)。
只改 §4 内的标题行与紧随其后的反引号清单;其余正文一字不动。
"""
from __future__ import annotations

import csv
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]     # boards -> role-board-research -> llm-rankings
MAP = ROOT / "role-board-research" / "resource-map.md"
CSV = ROOT / "csv" / "all-rankings.csv"

MOVES = [
    ("official_artpark-iisc-vaani-benchmark-v1-0", "21", "12"),
    ("official_vlabench-vlabench-primitive-ft-lerobot-video", "02", "20"),
    ("official_swe-bench-swe-bench-multimodal", "09", "01"),
]
ADD_TO_21 = [
    "arena_text_style_control_industry_software_and_it_services",
    "arena_text_style_control_industry_entertainment_and_sports_and_media",
    "arena_text_style_control_industry_life_and_physical_and_social_science",
]
CLUSTER_RX = re.compile(r"^###\s+(\d{2})\s+(.+?)\s+—\s+([\d,]+)\s*类\s*/\s*([\d,]+)\s*行\s*$")
CAT_RX = re.compile(r"`([a-z0-9][a-z0-9_.\-]*)`(?:\([^)]*\))?")


def csv_rows() -> Counter:
    c: Counter = Counter()
    with CSV.open(encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh):
            c[r["category_id"]] += 1
    return c


def main() -> int:
    rows = csv_rows()
    lines = MAP.read_text(encoding="utf-8").splitlines()
    head: list[str] = []          # §4 之前 + §4 标题
    blocks: list[tuple[str, str, list[str]]] = []   # (cid, name, cats)
    tail: list[str] = []          # Z0 起
    i = 0
    while i < len(lines):
        m = CLUSTER_RX.match(lines[i].strip())
        if not m:
            if lines[i].startswith("### Z0"):
                tail = lines[i:]
                break
            (head if not blocks else tail).append(lines[i])
            i += 1
            continue
        cid, name = m.group(1), m.group(2)
        j = i + 1
        while j < len(lines) and not lines[j].strip():
            j += 1
        cats = [c for c in CAT_RX.findall(lines[j])] if j < len(lines) and lines[j].lstrip().startswith("`") else []
        blocks.append((cid, name, cats))
        i = j + 1

    if len(blocks) != 21:
        print(f"ERROR: 解析到 {len(blocks)} 个 cluster, 期望 21", file=sys.stderr)
        return 2

    by_id = {cid: cats for cid, _n, cats in blocks}
    for cat, src, dst in MOVES:
        if cat not in by_id.get(src, []):
            print(f"ERROR: {cat} 不在 {src}", file=sys.stderr)
            return 2
        by_id[src].remove(cat)
        if cat not in by_id[dst]:
            by_id[dst].append(cat)
        print(f"  move {cat}: {src} → {dst}")
    for cat in ADD_TO_21:
        if cat not in by_id["21"]:
            by_id["21"].append(cat)
            print(f"  add  {cat} → 21")

    out: list[str] = list(head)
    for cid, name, _cats in blocks:
        cats = by_id[cid]
        n_rows = sum(rows.get(c, 0) for c in cats)
        out.append(f"### {cid} {name} — {len(cats)} 类 / {n_rows:,} 行")
        out.append("")
        body = ", ".join(f"`{c}`({rows.get(c, 0)})" for c in cats)
        if cid == "12":
            # B4 备注写在括号**外**,保证 `` `id`(N) `` 模式仍可被下游正则解析
            body = body.replace("`official_liquidai-audio-fc`(16)",
                                "`official_liquidai-audio-fc`(16)（音频基础能力）")
        out.append(body)
        out.append("")
    # 去掉最后一个多余空行(与原文风格一致:块间一个空行)
    if out and out[-1] == "" and tail and tail[0].startswith("### Z0"):
        pass
    out.extend(tail)
    MAP.write_text("\n".join(out).rstrip("\n") + "\n", encoding="utf-8")
    print(f"OK: 写回 {MAP}")
    for cid, name, _ in blocks:
        cats = by_id[cid]
        print(f"  {cid} {name[:20]:22s} {len(cats):>3} 类 / {sum(rows.get(c,0) for c in cats):>6,} 行")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())