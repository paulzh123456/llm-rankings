#!/usr/bin/env python3
"""W497 / W495-v1.3 独立复算 — 不复用 builder,直接读原始 CSV。
v1.3 = 回归 v1.1 公式(缺项剔除后权重归一)+ 单榜全量 + v1.2 聚类修正。
"""
import csv, json, re, statistics, sys
from pathlib import Path
ROOT = Path(r"D:\Donald\AI-projects\AI-workspace\llm-rankings")
sys.path.insert(0, str(ROOT))
import model_norm as norm
RB = ROOT / "role-board-research"
CSV = ROOT / "csv" / "all-rankings.csv"
MAP = RB / "resource-map.md"
BOARDS = RB / "boards" / "role-boards.json"

ROLE_STD = {
 "A":[("02",0.5),("03",0.3),("05",0.2)],
 "B":[("03",0.5),("06",0.3),("01",0.2)],
 "C":[("01",0.5),("05",0.3),("06",0.2)],
 "D":[("03",0.5),("06",0.3),("01",0.2)],
 "E":[("05",0.5),("03",0.3),("01",0.2)],
 "F":[("02",0.5),("05",0.3),("06",0.2)],
 "G":[("19",0.5),("21",0.3),("06",0.2)],
 "H":[("03",0.5),("17",0.3),("21",0.2)],
 "I":[("06",0.5),("05",0.3),("21",0.2)],
 "J":[("07",0.5),("08",0.3),("05",0.2)],
 "K":[("09",0.5),("18",0.3),("21",0.2)],
 "L":[("02",0.5),("05",0.3),("03",0.2)],
}

def parse_map():
    text = MAP.read_text(encoding="utf-8")
    clusters={}; cur=None; in_z=False; zcats=set()
    for line in text.splitlines():
        if line.startswith("### "):
            code=line[4:].strip().split()[0]
            if code.startswith("Z"): cur=None; in_z=True; continue
            in_z=False
            if len(code)>=2 and code[:2].isdigit(): cur=code[:2]; clusters[cur]=[]
            else: cur=None
        elif line.strip().startswith("`"):
            ids=re.findall(r"`([^`]+)`\s*\(\d+\)",line)
            if in_z: zcats.update(ids)
            elif cur: clusters[cur].extend(ids)
    return clusters,zcats

def main():
    clusters,zcats=parse_map()
    cat2cl={}
    for c,ids in clusters.items():
        for x in ids: cat2cl[x]=c
    for x in zcats: cat2cl.setdefault(x,"Z")
    print("map clusters:",{k:len(v) for k,v in sorted(clusters.items())},"Z:",len(zcats),"total:",len(cat2cl))

    rows_by_cat={}
    with open(CSV,encoding="utf-8",newline="") as fh:
        for r in csv.DictReader(fh): rows_by_cat.setdefault(r["category_id"],[]).append(r)
    csv_cats=set(rows_by_cat)
    style={c for c in csv_cats if "style_control" in c}
    excluded=style|zcats
    kept=[c for c in csv_cats if c not in excluded]
    print("csv cats:",len(csv_cats),"style:",len(style),"kept:",len(kept))

    # class values
    cat_values={}
    for cid in kept:
        valid=[r for r in rows_by_cat[cid] if r.get("rank","").strip() and r.get("score","").strip()]
        n=len(valid)
        if n<2: cat_values[cid]={}; continue
        out={}
        for r in valid:
            rank=int(float(r["rank"]))
            value=round(100.0*(1.0-(rank-1)/(n-1)),4)
            key=norm.norm_model(r["model"])
            prev=out.get(key)
            if prev is None or rank<prev["rank"]: out[key]={"value":value,"rank":rank}
            else: prev["dup"]=prev.get("dup",0)+1
        cat_values[cid]=out
    # cluster median per model
    cs={}
    for cid,vals in cat_values.items():
        c=cat2cl.get(cid)
        if c is None or c=="Z": continue
        for k,v in vals.items(): cs.setdefault(k,{}).setdefault(c,[]).append(v["value"])
    def agg(k,c):
        v=cs.get(k,{}).get(c)
        if not v: return None
        return round(statistics.median(v),4)
    def recompute(key,stds):
        parts=[agg(key,c) for c,w in stds]
        avail=[(w,s) for (c,w),s in zip(stds,parts) if s is not None]
        if not avail: return None,parts,False
        score=round(sum(w*s for w,s in avail)/sum(w for w,_ in avail),4)
        complete=all(s is not None for s in parts)
        return score,parts,complete

    boards=json.load(open(BOARDS,encoding="utf-8"))["roles"]

    print("\n=== ITEM 1: 缺项归一复算 (A/C/G/K x4) ===")
    for rid in ["A","C","G","K"]:
        stds=ROLE_STD[rid]; jb=boards[rid]["board"]
        # pick: first complete, first single-standard (missing=2), two missing-one (missing=1)
        complete=[e for e in jb if not e.get("missing")]
        single=[e for e in jb if len(e.get("missing",[]))==2]
        miss1=[e for e in jb if len(e.get("missing",[]))==1]
        picks=[complete[0],single[0]]+miss1[:2]
        print(f"-- {rid} (n={len(jb)}) --")
        for e in picks:
            rc,parts,comp=recompute(e["norm_key"],stds)
            d=round(abs(rc-e["board_score"]),4) if rc is not None else None
            print(f"  {e['norm_key'][:26]:26s} re={rc} json={e['board_score']} delta={d} missing={e.get('missing')} complete={e.get('complete')}")

    print("\n=== ITEM 2: 全量覆盖集合 A/K ===")
    for rid in ["A","K"]:
        stds=ROLE_STD[rid]
        # my set: models hitting >=1 standard (at least one cluster with values)
        myset=set()
        for key,bycl in cs.items():
            if any(agg(key,c) is not None for c,w in stds): myset.add(key)
        jset=set(e["norm_key"] for e in boards[rid]["board"])
        print(f"  {rid}: my_set={len(myset)} json_board={len(jset)} only_mine={len(myset-jset)} only_json={len(jset-myset)}")
        if myset-jset: print("    only_mine sample:",list(myset-jset)[:5])
        if jset-myset: print("    only_json sample:",list(jset-myset)[:5])

    print("\n=== ITEM 3: 12类 top20 降序 ===")
    allok=True
    for rid,r in boards.items():
        sc=[e["board_score"] for e in r["board"][:20]]
        bad=[i for i in range(len(sc)-1) if sc[i]<sc[i+1]]
        print(f"  {rid}: top20={len(sc)} violations={len(bad)}")
        if bad: allok=False
    print("ALL_DESC:",allok)

    print("\n=== ITEM 4: 聚类/D1 不变量 ===")
    print("  vaani cluster:",cat2cl.get("official_artpark-iisc-vaani-benchmark-v1-0"),"expect 12")
    for rid in ["G","H"]:
        hits=[e for e in boards[rid]["board"] if "kapture31" in e["norm_key"].lower()]
        print(f"  kapture31 in {rid}: {len(hits)} rows")
    five=["asr_en_main","asr_multilingual","tts_en_main","official_hf-audio-open-asr-leaderboard","official_artpark-iisc-vaani-benchmark-v1-0"]
    for cid in five:
        valid=[r for r in rows_by_cat.get(cid,[]) if r.get("rank","").strip() and r.get("score","").strip()]
        n=len(valid); v1=round(100.0*(1.0-(1-1)/(n-1)),4) if n>=2 else None
        print(f"  {cid}: n={n} rank1={v1} cluster={cat2cl.get(cid)}")

if __name__=="__main__": main()
