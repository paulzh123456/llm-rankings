#!/usr/bin/env python3
"""W490 剩余验收:归一5组 / 排除项 / D1方向 / top20降序"""
import csv, json, re, sys
from pathlib import Path
ROOT = Path(r"D:\Donald\AI-projects\AI-workspace\llm-rankings")
sys.path.insert(0, str(ROOT))
import model_norm as norm
CSV = ROOT / "csv" / "all-rankings.csv"
BOARDS = ROOT / "role-board-research" / "boards" / "role-boards.json"
DETAIL = ROOT / "role-board-research" / "boards" / "role-boards-detail.json"

boards = json.load(open(BOARDS, encoding="utf-8"))["roles"]

print("=== ITEM 2: 归一5组抽查 ===")
# gather all display_names from all roles, find groups with >1 variant
seen = {}
for rid, r in boards.items():
    for e in r["board"]:
        seen.setdefault(e["norm_key"], set()).update(e.get("display_names", []))
multi = [(k, v) for k, v in seen.items() if len(v) >= 2]
print("total norm_keys with >1 display_name:", len(multi))
# pick 5 interesting groups
targets = ["claudefable52", "glm53flash", "deepseekv41flash", "kimi", "gemini"]
picked = []
for t in targets:
    hit = [x for x in multi if t in x[0]]
    if hit: picked.append(hit[0])
# ensure 5 distinct
for k,v in multi:
    if len(picked)>=5: break
    if (k,v) not in picked: picked.append((k,v))
for key, names in picked[:5]:
    print(f"  {key}: {sorted(names)}")
    for n in sorted(names):
        actual = norm.norm_model(n)
        flag = "OK" if actual == key else "DIFF->"+actual
        print(f"     {n!r} -> {flag}")

print("\n=== ITEM 3: 排除项 ===")
meta = json.load(open(BOARDS, encoding="utf-8"))
exc = meta["excluded_categories"]
print("excluded_categories count:", len(exc))
style_keys = [k for k in exc if "style_control" in k]
print("style_control in excluded:", len(style_keys))
# check detail.json for any style_control usage
det = json.load(open(DETAIL, encoding="utf-8"))
bad = 0
for key, clusters in det["models"].items():
    for c, slot in clusters.items():
        for cl in slot.get("classes", []):
            if "style_control" in cl.get("category",""): bad += 1
            if cl.get("category") in ("aa_price_catalog","openrouter_price_catalog","aa_performance"): bad += 1
print("style_control/price/perf class references in detail:", bad)
print("spec: kept=290, JSON excluded=", len(exc), " => 335-", len(exc), "=", 335-len(exc))

print("\n=== ITEM 4: D1 方向抽查 (5 low-is-strong classes rank1=100) ===")
five = ["asr_en_main","asr_multilingual","tts_en_main","official_hf-audio-open-asr-leaderboard","official_artpark-iisc-vaani-benchmark-v1-0"]
# from CSV compute rank1 value for these
rows_by_cat = {}
with open(CSV, encoding="utf-8", newline="") as fh:
    for r in csv.DictReader(fh):
        if r["category_id"] in five:
            rows_by_cat.setdefault(r["category_id"], []).append(r)
for cid in five:
    rows = rows_by_cat.get(cid, [])
    valid = [r for r in rows if r.get("rank","").strip() and r.get("score","").strip()]
    if not valid:
        print(f"  {cid}: NO VALID ROWS ({len(rows)} rows)"); continue
    n = len(valid)
    rank1 = [r for r in valid if int(float(r['rank']))==1]
    v1 = round(100.0*(1.0-(1-1)/(n-1)),4) if n>=2 else None
    # last rank
    maxr = max(int(float(r['rank'])) for r in valid)
    vlast = round(100.0*(1.0-(maxr-1)/(n-1)),4) if n>=2 else None
    print(f"  {cid}: n_valid={n} rank1_rows={len(rank1)} value(rank1)={v1} value(rank{maxr})={vlast}")

print("\n=== ITEM 5: 12角色 top20 降序 ===")
all_ok = True
for rid, r in boards.items():
    b = r["board"][:20]
    scores = [e["board_score"] for e in b]
    violations = [(i,scores[i],scores[i+1]) for i in range(len(scores)-1) if scores[i] < scores[i+1]]
    print(f"  {rid}: top20={len(b)} desc_violations={len(violations)}" + (f" first_violation={violations[0]}" if violations else ""))
    if violations: all_ok=False
print("ALL_12_DESC_OK:", all_ok)
