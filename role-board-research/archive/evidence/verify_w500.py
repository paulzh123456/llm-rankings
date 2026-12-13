#!/usr/bin/env python3
"""W500 / v1.4 独立复算 — 不复用 builder,直接读原始 CSV。"""
import csv, json, re, statistics, sys
from pathlib import Path
ROOT=Path(r"D:\Donald\AI-projects\AI-workspace\llm-rankings"); sys.path.insert(0,str(ROOT))
import model_norm as norm
RB=ROOT/"role-board-research"
CSV=ROOT/"csv"/"all-rankings.csv"; MAP=RB/"resource-map.md"
BOARDS=RB/"boards"/"role-boards.json"

STD={"A":[("02",.5),("03",.3),("05",.2)],"B":[("03",.5),("06",.3),("01",.2)],
"C":[("01",.5),("05",.3),("06",.2)],"D":[("03",.5),("06",.3),("01",.2)],
"E":[("05",.5),("03",.3),("01",.2)],"F":[("02",.5),("05",.3),("06",.2)],
"G":[("19",.5),("21",.3),("06",.2)],"H":[("03",.5),("17",.3),("21",.2)],
"I":[("06",.5),("05",.3),("21",.2)],"J":[("07",.5),("08",.3),("05",.2)],
"K":[("09",.5),("18",.3),("21",.2)],"L":[("02",.5),("05",.3),("03",.2)]}
# v1.3 counts (for item2)
V13={"A":816,"B":983,"C":919,"D":983,"E":952,"F":728,"G":949,"H":969,"I":932,"J":521,"K":1041,"L":816}

def parse_map():
    text=MAP.read_text(encoding="utf-8"); cl={}; cur=None; inz=False; z=set()
    for line in text.splitlines():
        if line.startswith("### "):
            code=line[4:].strip().split()[0]
            if code.startswith("Z"): cur=None; inz=True; continue
            inz=False
            if len(code)>=2 and code[:2].isdigit(): cur=code[:2]; cl[cur]=[]
            else: cur=None
        elif line.strip().startswith("`"):
            ids=re.findall(r"`([^`]+)`\s*\(\d+\)",line)
            if inz: z.update(ids)
            elif cur: cl[cur].extend(ids)
    return cl,z

def score_v14(parts,stds,missing_policy):
    """parts=[s1,s2,s3] aligned with stds weights .5/.3/.2"""
    s1,s2,s3=parts
    p=missing_policy
    if p=="all_hit": return round(.5*s1+.3*s2+.2*s3,4)
    if p=="renorm_miss_s2": return round((.5*s1+.2*s3)/.7,4)
    if p=="renorm_miss_s3": return round((.5*s1+.3*s2)/.8,4)
    if p=="default_miss_s1": return round(.5*.6+.3*s2+.2*s3,4)
    if p=="default_only_s1": return round(.5*s1+.3*.6+.2*.6,4)
    if p=="default_only_s2": return round(.5*.6+.3*s2+.2*.6,4)
    if p=="default_only_s3": return round(.5*.6+.3*.6+.2*s3,4)
    return None

def main():
    cl,z=parse_map(); c2c={}
    for c,ids in cl.items():
        for x in ids: c2c[x]=c
    for x in z: c2c.setdefault(x,"Z")
    rows={}
    with open(CSV,encoding="utf-8",newline="") as fh:
        for r in csv.DictReader(fh): rows.setdefault(r["category_id"],[]).append(r)
    excl={c for c in rows if "style_control" in c}|z
    vals={}
    for cid in [c for c in rows if c not in excl]:
        vd=[r for r in rows[cid] if r.get("rank","").strip() and r.get("score","").strip()]
        n=len(vd)
        if n<2: continue
        d={}
        for r in vd:
            rk=int(float(r["rank"])); val=round(100*(1-(rk-1)/(n-1)),4)
            k=norm.norm_model(r["model"]); pr=d.get(k)
            if pr is None or rk<pr["rank"]: d[k]={"rank":rk,"value":val}
        vals[cid]=d
    cs={}
    for cid,d in vals.items():
        c=c2c.get(cid)
        if c in (None,"Z"): continue
        for k,v in d.items(): cs.setdefault(k,{}).setdefault(c,[]).append(v["value"])
    def agg(k,c):
        v=cs.get(k,{}).get(c)
        return round(statistics.median(v),4) if v else None

    D=json.load(open(BOARDS,encoding="utf-8"))["roles"]

    print("=== ITEM1: six-combo recompute (3 complete + 2 each combo) ===")
    # group samples by missing_policy across all roles
    bypol={}
    for rid,r in D.items():
        for e in r["board"]:
            bypol.setdefault(e.get("missing_policy"),[]).append((rid,e))
    targets=["all_hit","renorm_miss_s2","renorm_miss_s3","default_miss_s1",
             "default_only_s1","default_only_s2","default_only_s3"]
    for p in targets:
        samples=bypol.get(p,[])
        n=3 if p=="all_hit" else 2
        print(f"-- {p} (total {len(samples)}) --")
        for rid,e in samples[:n]:
            stds=STD[rid]
            parts=[agg(e["norm_key"],c) for c,w in stds]
            # verify policy matches combo
            sc=score_v14(parts,stds,p)
            d=round(abs(sc-e["board_score"]),4) if sc is not None else None
            print(f"  {rid} {e['norm_key'][:24]:24s} re={sc} json={e['board_score']} delta={d} missing={e.get('missing')} parts={parts}")

    print("\n=== ITEM2: counts + set diff A ===")
    for rid,r in D.items():
        print(f"  {rid}: v1.4={len(r['board'])} v1.3={V13[rid]} match={len(r['board'])==V13[rid]}")
    # A full set diff: my set hitting >=1 std vs json
    rid="A"; stds=STD[rid]
    myset={k for k in cs if any(agg(k,c) is not None for c,w in stds)}
    jset={e["norm_key"] for e in D[rid]["board"]}
    print(f"  A set: mine={len(myset)} json={len(jset)} only_mine={len(myset-jset)} only_json={len(jset-myset)}")

    print("\n=== ITEM3: single-standard <100 full scan ===")
    viol=[]; single_n=0
    for rid,r in D.items():
        for e in r["board"]:
            if e.get("missing_policy","").startswith("default_only_"):
                single_n+=1
                if e["board_score"]>=100: viol.append((rid,e["norm_key"],e["board_score"]))
    print(f"  single-standard rows={single_n} with score>=100: {len(viol)}")
    if viol: print("  samples:",viol[:5])

    print("\n=== ITEM4: sort + D1 + vaani + perfect100 ===")
    allok=True
    for rid,r in D.items():
        sc=[e["board_score"] for e in r["board"][:20]]
        bad=[i for i in range(len(sc)-1) if sc[i]<sc[i+1]]
        if bad: allok=False; print(f"  {rid} SORT VIOLATION {bad}")
    print("  top20 desc all ok:",allok)
    # perfect 100 count
    p100=[(rid,e["norm_key"],e.get("missing_policy")) for rid,r in D.items() for e in r["board"] if e["board_score"]==100.0]
    print(f"  perfect100 count={len(p100)}:",p100[:10])
    # D1
    five=["asr_en_main","asr_multilingual","tts_en_main","official_hf-audio-open-asr-leaderboard","official_artpark-iisc-vaani-benchmark-v1-0"]
    for cid in five:
        vd=[r for r in rows.get(cid,[]) if r.get("rank","").strip() and r.get("score","").strip()]
        n=len(vd); v1=round(100*(1-(1-1)/(n-1)),4) if n>=2 else None
        print(f"  {cid}: n={n} rank1={v1} cluster={c2c.get(cid)}")

if __name__=="__main__": main()
