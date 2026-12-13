#!/usr/bin/env python3
"""W490 独立复算 — 不复用 builder 函数,直接读 all-rankings.csv 重算 board_score。"""
import csv, json, statistics, sys, re
from pathlib import Path
ROOT = Path(r"D:\Donald\AI-projects\AI-workspace\llm-rankings")
sys.path.insert(0, str(ROOT))
import model_norm as norm
CSV = ROOT / "csv" / "all-rankings.csv"
BOARDS = ROOT / "role-board-research" / "boards" / "role-boards.json"
MAP = ROOT / "role-board-research" / "resource-map.md"

def parse_map_clusters():
    text = MAP.read_text(encoding="utf-8")
    out = {}
    cur = None
    for line in text.splitlines():
        if line.startswith("### "):
            head = line[4:].strip()
            code = head.split()[0] if head else ""
            if code[:2].isdigit():
                cur = code[:2]; out[cur] = []
            else:
                cur = None
        elif cur and line.strip().startswith("`"):
            for cid in re.findall(r"`([^`]+)`\(\d+\)", line):
                out[cur].append(cid)
    return out

def main():
    cmap = parse_map_clusters()
    print("parsed clusters:", {k: len(v) for k,v in sorted(cmap.items())})
    cluster_of = {}
    for c, cats in cmap.items():
        for cat in cats: cluster_of[cat] = c
    print("total mapped categories:", len(cluster_of))

    rows_by_cat = {}
    with open(CSV, encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh):
            rows_by_cat.setdefault(r["category_id"], []).append(r)
    all_cats = set(rows_by_cat)
    style = {c for c in all_cats if "style_control" in c}
    # Z0/Z1 from map lines starting ### Z
    zcats = set(); in_z = False
    for line in MAP.read_text(encoding="utf-8").splitlines():
        if line.startswith("### Z"):
            in_z = True; continue
        if line.startswith("### ") and in_z:
            in_z = False
        if in_z and line.strip().startswith("`"):
            for cid in re.findall(r"`([^`]+)`\(\d+\)", line):
                zcats.add(cid)
    print("csv categories:", len(all_cats), "style_control:", len(style), "Z0/Z1:", len(zcats), sorted(zcats))
    excluded = style | zcats
    kept = [c for c in all_cats if c not in excluded]
    print("kept categories:", len(kept))

    cat_values = {}
    for cid in kept:
        rows = rows_by_cat.get(cid, [])
        valid = [r for r in rows if r.get("rank","").strip() and r.get("score","").strip()]
        n = len(valid)
        if n < 2:
            cat_values[cid] = {}; continue
        out = {}
        for r in valid:
            rank = int(float(r["rank"]))
            value = round(100.0*(1.0-(rank-1)/(n-1)), 4)
            key = norm.norm_model(r["model"])
            prev = out.get(key)
            if prev is None or rank < prev["rank"]:
                out[key] = {"value": value, "rank": rank, "display": r["model"],
                            "dup": (prev["dup"]+1) if prev else 0}
            else:
                prev["dup"] += 1
        cat_values[cid] = out

    cluster_scores = {}
    for cid, vals in cat_values.items():
        c = cluster_of.get(cid)
        if c is None: continue
        for key, v in vals.items():
            cluster_scores.setdefault(key, {}).setdefault(c, []).append(v)
    def agg(key, c):
        slots = cluster_scores.get(key, {}).get(c)
        if not slots: return None
        return {"score": round(statistics.median([s["value"] for s in slots]),4),
                "classes_hit": len(slots)}

    ROLES = {"C":[("01",0.5),("05",0.3),("06",0.2)],
             "H":[("03",0.5),("17",0.3),("21",0.2)],
             "K":[("09",0.5),("18",0.3),("21",0.2)]}
    boards = json.load(open(BOARDS, encoding="utf-8"))["roles"]
    print("\n=== recompute vs JSON ===")
    for rid, stds in ROLES.items():
        jb = boards[rid]["board"]
        picks = [jb[i] for i in [0,1,4,9,19] if i < len(jb)]
        print(f"\n-- role {rid} --")
        for e in picks:
            key = e["norm_key"]; available = []; parts=[]
            for c,w in stds:
                a = agg(key,c)
                if a: parts.append(f"{c}={a['score']}(n={a['classes_hit']})"); available.append((w,a["score"]))
                else: parts.append(f"{c}=None")
            score = round(sum(w*s for w,s in available)/sum(w for w,_ in available),4) if available else None
            delta = round(abs(score-e["board_score"]),4) if score is not None else None
            print(f"  {key:22s} recompute={score} json={e['board_score']} delta={delta} | {'; '.join(parts)} | missing={e.get('missing')}")

if __name__ == "__main__": main()
