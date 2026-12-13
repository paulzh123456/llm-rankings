#!/usr/bin/env python3
"""W494/W491-v1.2 独立复算 — 不复用 builder/migrate,直接读原始 CSV。"""
import csv, json, re, statistics, sys
from pathlib import Path
ROOT = Path(r"D:\Donald\AI-projects\AI-workspace\llm-rankings")
sys.path.insert(0, str(ROOT))
import model_norm as norm
RB = ROOT / "role-board-research"
CSV = ROOT / "csv" / "all-rankings.csv"
MAP = RB / "resource-map.md"
BOARDS = RB / "boards" / "role-boards.json"
DETAIL = RB / "boards" / "role-boards-detail.json"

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
    clusters = {}; heads = {}; cur = None; in_z = False; zcats = set()
    for line in text.splitlines():
        if line.startswith("### "):
            head = line[4:].strip()
            code = head.split()[0] if head else ""
            # count of listed ids from header "N 类"
            m = re.search(r"(\d+)\s*类", head)
            if code.startswith("Z"):
                cur=None; in_z=True; continue
            in_z=False
            if len(code)>=2 and code[:2].isdigit():
                cur=code[:2]; clusters[cur]=[]; heads[cur]=int(m.group(1)) if m else None
            else:
                cur=None
        elif line.strip().startswith("`"):
            ids = re.findall(r"`([^`]+)`\s*\(\d+\)", line)
            if in_z: zcats.update(ids)
            elif cur: clusters[cur].extend(ids)
    return clusters, heads, zcats

def main():
    clusters, heads, zcats = parse_map()
    print("=== ITEM 5: map coverage ===")
    print("clusters listed:", {k:len(v) for k,v in sorted(clusters.items())})
    print("Z0/Z1:", len(zcats), sorted(zcats))
    # map category -> cluster ; detect duplicates
    cat2cl = {}; dups=[]
    for c, ids in clusters.items():
        for x in ids:
            if x in cat2cl: dups.append((x, cat2cl[x], c))
            cat2cl[x]=c
    for x in zcats: cat2cl.setdefault(x,"Z")
    print("total mapped:", len(cat2cl), "dups:", len(dups), dups[:5])
    # head count consistency
    bad_heads=[(c,heads[c],len(v)) for c,v in clusters.items() if heads.get(c)!=len(v)]
    print("head-count mismatches:", bad_heads)

    # A1/B1/B2
    print("\n=== ITEM 3/4: A1/B1/B2 ===")
    checks={
      "official_artpark-iisc-vaani-benchmark-v1-0":"12",
      "official_vlabench-vlabench-primitive-ft-lerobot-video":"20",
      "official_swe-bench-swe-bench-multimodal":"01",
    }
    for cid, exp in checks.items():
        print(f"  {cid}: cluster={cat2cl.get(cid)} expect={exp} match={cat2cl.get(cid)==exp}")

    # load CSV rows
    rows_by_cat={}
    with open(CSV,encoding="utf-8",newline="") as fh:
        for r in csv.DictReader(fh):
            rows_by_cat.setdefault(r["category_id"],[]).append(r)
    csv_cats=set(rows_by_cat)
    print("\nCSV categories:", len(csv_cats))
    unmapped=sorted(csv_cats - set(cat2cl))
    print("CSV cats not in map:", len(unmapped), unmapped[:10])
    # items 1/2: style_control exclusions
    style={c for c in csv_cats if "style_control" in c}
    excluded=style|zcats
    kept=[c for c in csv_cats if c not in excluded]
    print("style_control:",len(style)," kept:",len(kept))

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
            if prev is None or rank<prev["rank"]:
                out[key]={"value":value,"rank":rank,"display":r["model"]}
            else: prev["dup"]=prev.get("dup",0)+1
        cat_values[cid]=out
    # cluster median
    cs={}
    for cid, vals in cat_values.items():
        c=cat2cl.get(cid)
        if c is None or c=="Z": continue
        for k,v in vals.items():
            cs.setdefault(k,{}).setdefault(c,[]).append(v["value"])
    def agg(k,c):
        v=cs.get(k,{}).get(c)
        if not v: return None
        return round(statistics.median(v),4)

    boards=json.load(open(BOARDS,encoding="utf-8"))["roles"]

    def recompute(entry, stds):
        parts=[agg(entry["norm_key"],c) for c,w in stds]
        avail=[(w,s) for (c,w),s in zip(stds,parts) if s is not None]
        if not avail: return None
        complete=all(s is not None for s in parts)
        # primary uses fixed weights; reference uses normalized partial
        if complete:
            score=round(sum(w*s for (c,w),s in zip(stds,parts)),4)
        else:
            score=round(sum(w*s for w,s in avail)/sum(w for w,_ in avail),4)
        return score, complete, parts

    print("\n=== ITEM 1: primary recompute (A/C/G/K x5) ===")
    for rid in ["A","C","G","K"]:
        stds=ROLE_STD[rid]
        jb=boards[rid]["board"]
        print(f"-- {rid} primary (n={len(jb)}) --")
        for e in [jb[i] for i in [0,4,9,19,49] if i<len(jb)]:
            rc,c,parts=recompute(e,stds)
            print(f"  {e['norm_key'][:24]:24s} re={rc} json={e['board_score']} delta={round(abs(rc-e['board_score']),4) if rc is not None else 'NA'} complete_json={e.get('complete')} missing={e.get('missing')}")

    print("\n=== ITEM 2: reference recompute (2 roles x3) ===")
    for rid in ["C","H"]:
        stds=ROLE_STD[rid]
        jr=boards[rid]["reference"]
        print(f"-- {rid} reference (n={len(jr)}) --")
        for e in jr[:3]:
            rc,c,parts=recompute(e,stds)
            print(f"  {e['norm_key'][:24]:24s} re={rc} json={e['board_score']} delta={round(abs(rc-e['board_score']),4) if rc is not None else 'NA'} missing={e.get('missing')}")

    print("\n=== ITEM 6: sort + counts ===")
    tot_p=tot_r=0; all_ok=True
    for rid,r in boards.items():
        pb=r["board"]; rb=r["reference"]
        tp=len(pb); tr=len(rb); tot_p+=tp; tot_r+=tr
        scores=[e["board_score"] for e in pb[:20]]
        bad=[(i,scores[i],scores[i+1]) for i in range(len(scores)-1) if scores[i]<scores[i+1]]
        pmiss=sum(1 for e in pb if e.get("missing"))
        rmiss=sum(1 for e in rb if not e.get("missing"))
        print(f"  {rid}: primary={tp} reference={tr} top20_bad={len(bad)} primary_with_missing={pmiss} reference_without_missing={rmiss}")
        if bad or pmiss or rmiss: all_ok=False
    print("total primary:",tot_p,"reference:",tot_r,"all_ok:",all_ok)

    print("\n=== ITEM 7: D1 five low-is-strong rank1 ===")
    five=["asr_en_main","asr_multilingual","tts_en_main","official_hf-audio-open-asr-leaderboard","official_artpark-iisc-vaani-benchmark-v1-0"]
    for cid in five:
        valid=[r for r in rows_by_cat.get(cid,[]) if r.get("rank","").strip() and r.get("score","").strip()]
        n=len(valid)
        v1=round(100.0*(1.0-(1-1)/(n-1)),4) if n>=2 else None
        print(f"  {cid}: n={n} rank1_value={v1} cluster={cat2cl.get(cid)}")

    print("\n=== ITEM 3b: kapture/akshara/gnani in G/H/I/K ===")
    pats=["kapture","akshara","gnani"]
    for rid in ["G","H","I","K"]:
        hits=[e for e in boards[rid]["board"]+boards[rid]["reference"] if any(p in e["norm_key"].lower() for p in pats)]
        print(f"  {rid}: hits={len(hits)} {[e['norm_key'] for e in hits[:5]]}")

if __name__=="__main__": main()
