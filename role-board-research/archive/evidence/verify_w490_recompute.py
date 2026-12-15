#!/usr/bin/env python3
"""W490 独立复算 — 不复用 builder 函数,直接读 all-rankings.csv 重算 board_score。
口径来自 role-standards-spec.md v1.1 (只读取本脚本自己实现的逻辑)。
"""
import csv
import json
import statistics
import sys
from pathlib import Path

ROOT = Path(r"D:\Donald\AI-projects\AI-workspace\llm-rankings")
sys.path.insert(0, str(ROOT))
import model_norm as norm

CSV = ROOT / "csv" / "all-rankings.csv"
DETAIL = ROOT / "role-board-research" / "boards" / "role-boards-detail.json"
BOARDS = ROOT / "role-board-research" / "boards" / "role-boards.json"
MAP = ROOT / "role-board-research" / "resource-map.md"

# 大类 -> category_id 集合(从 resource-map.md §4 手工抄录,仅用于独立复算,不读 builder)
CLUSTERS = {
"01": "arena_text_coding arena_text_style_control_coding arena_text_factuality_coding bigcodebench_complete bigcodebench_instruct llmstats_bench_swe_bench_verified bigcodebench_elo official_swe-bench-swe-bench-verified llmstats_bench_livecodebench_v6 llmstats_bench_humaneval llmstats_bench_swe_bench_pro bigcode_models_multipl_e llmstats_bench_deepswe_1_1 official_scaleai-swe-bench-pro llmstats_bench_swe_bench_multilingual llmstats_rank_code official_datacurve-deep-swe official_swe-bench-swe-bench-multilingual llmstats_bench_scicode rh_swe_bench_verified rh_swe_bench_pro_ansible swe_arena_model llmstats_bench_aider_polyglot official_mercor-apex-agents cwe_bench_v2 swe_arena_agent official_collinear-ai-cwe-bench official_mercor-apex-v1-extended",
"03": "llmstats_bench_gpqa official_idavidrein-gpqa official_cais-hle llmstats_bench_charxiv_r llmstats_rank_reasoning llmstats_rank_spatial_reasoning llmstats_rank_biology llmstats_rank_physics llmstats_rank_science llmstats_bench_supergpqa llmstats_bench_aa_lcr llmstats_bench_arc_agi_v2",
"05": "arena_text_instruction_following arena_text_style_control_instruction_following arena_text_factuality_instruction_following llmstats_bench_ifeval llmstats_rank_instruction_following llmstats_rank_structured_output official_allenai-ifbench-test",
"06": "arena_text_longer_query arena_text_style_control_longer_query arena_text_factuality_longer_query official_mbzuai-longshot-bench llmstats_rank_long_context",
"17": "arena_text_industry_business_and_management_and_financial_operations arena_text_style_control_industry_business_and_management_and_financial_operations arena_text_industry_legal_and_government arena_text_style_control_industry_legal_and_government arena_text_industry_medicine_and_healthcare arena_text_style_control_industry_medicine_and_healthcare aa_strategy_and_ops aa_finance_and_accounting aa_legal aa_economics aa_healthcare_and_medical llmstats_rank_finance llmstats_rank_healthcare llmstats_rank_legal llmstats_rank_economics official_crosbylegal-redlinebench official_lexam-benchmark-lexam official_joelniklaus-lexam-hard",
"21": "",  # will parse from map
}
# 我需要的标准类只用 01/03/05/06/17/21/09/18/19/02/07/08;先从 map 全量解析以保证准确
def parse_map_clusters():
    text = MAP.read_text(encoding="utf-8")
    out = {}
    cur = None
    for line in text.splitlines():
        if line.startswith("### "):
            head = line[4:].strip()
            code = head.split()[0] if head else ""
            if code[:2].isdigit():
                cur = code[:2]
                out[cur] = []
            elif code.startswith("Z"):
                cur = None
            else:
                cur = None
        elif cur and line.strip().startswith("`"):
            for tok in line.replace("`", " ").split():
                tok = tok.strip(",")
                if tok and "(" in tok:
                    cid = tok[:tok.rfind("(")]
                    out[cur].append(cid)
                elif tok.endswith(","):
                    out[cur].append(tok.rstrip(","))
    return out

def main():
    cmap = parse_map_clusters()
    print("parsed clusters:", {k: len(v) for k, v in sorted(cmap.items())})
    # build category -> cluster (a category belongs to exactly one cluster)
    cluster_of = {}
    for cid, cats in cmap.items():
        for c in cats:
            cluster_of[c] = cid
    print("total mapped categories:", len(cluster_of))

    # non-ability exclusion: Z0/Z1 + style_control
    excluded = set()
    for line in MAP.read_text(encoding="utf-8").splitlines():
        if line.startswith("### Z"):
            pass
    # Z0/Z1 categories from map section
    for line in MAP.read_text(encoding="utf-8").splitlines():
        if line.strip().startswith("`openrouter_"):
            pass
    # style_control: any category containing style_control
    # read csv categories list
    all_cats = set()
    rows_by_cat = {}
    with open(CSV, encoding="utf-8", newline="") as fh:
        rdr = csv.DictReader(fh)
        for r in rdr:
            cid = r["category_id"]
            all_cats.add(cid)
            rows_by_cat.setdefault(cid, []).append(r)
    print("csv categories:", len(all_cats))
    style = {c for c in all_cats if "style_control" in c}
    print("style_control categories:", len(style))
    # Z0 price 2 + Z1 perf 1: identify from map §Z0/Z1
    zcats = set()
    in_z = False
    for line in MAP.read_text(encoding="utf-8").splitlines():
        if line.startswith("### Z"):
            in_z = True
            continue
        if line.startswith("### ") and in_z:
            in_z = False
        if in_z and line.strip().startswith("`"):
            for tok in line.replace("`", " ").split():
                tok = tok.strip().rstrip(",")
                if "(" in tok:
                    zcats.add(tok[:tok.rfind("(")])
    print("Z0/Z1 categories:", len(zcats), sorted(zcats))
    excluded = style | zcats
    kept = [c for c in all_cats if c not in excluded]
    print("kept categories:", len(kept))

    # compute per-category values: {cid: {normkey: {value, rank, display, dup}}}
    cat_values = {}
    for cid in kept:
        rows = rows_by_cat.get(cid, [])
        valid = [r for r in rows if r.get("rank", "").strip() and r.get("score", "").strip()]
        n = len(valid)
        if n < 2:
            cat_values[cid] = {}
            continue
        out = {}
        for r in valid:
            rank = int(float(r["rank"]))
            pct = (rank - 1) / (n - 1)
            value = round(100.0 * (1.0 - pct), 4)
            key = norm.norm_model(r["model"])
            prev = out.get(key)
            if prev is None or rank < prev["rank"]:
                out[key] = {"value": value, "rank": rank, "display": r["model"],
                            "dup": (prev["dup"] + 1) if prev else 0}
            else:
                prev["dup"] += 1
        cat_values[cid] = out

    # per (normkey, cluster) median
    cluster_scores = {}
    for cid, vals in cat_values.items():
        c = cluster_of.get(cid)
        if c is None:
            continue
        for key, v in vals.items():
            cluster_scores.setdefault(key, {}).setdefault(c, []).append(v)

    def agg(key, c):
        slots = cluster_scores.get(key, {}).get(c)
        if not slots:
            return None
        return {"score": round(statistics.median([s["value"] for s in slots]), 4),
                "classes_hit": len(slots)}

    # role definitions from spec §二
    ROLES = {
    "C": [("01",0.5),("05",0.3),("06",0.2)],
    "H": [("03",0.5),("17",0.3),("21",0.2)],
    "K": [("09",0.5),("18",0.3),("21",0.2)],
    }

    boards = json.load(open(BOARDS, encoding="utf-8"))["roles"]
    print("\n=== recompute vs JSON (role C/H/K, 5 models each) ===")
    for rid, stds in ROLES.items():
        # JSON board entries
        jboard = boards[rid]["board"]
        # choose 5: rank1, rank2, rank5, rank10, rank20 (positions 0,1,4,9,19)
        picks = [jboard[i] for i in [0,1,4,9,19] if i < len(jboard)]
        print(f"\n-- role {rid} --")
        for e in picks:
            key = e["norm_key"]
            parts = []
            available = []
            for c, w in stds:
                a = agg(key, c)
                if a:
                    parts.append(f"{c}={a['score']}(n={a['classes_hit']})")
                    available.append((w, a["score"]))
                else:
                    parts.append(f"{c}=None")
            if available:
                wsum = sum(w for w, _ in available)
                score = round(sum(w*s for w,s in available)/wsum, 4)
            else:
                score = None
            print(f"  {key:24s} recompute={score} json={e['board_score']} delta={round(abs(score-e['board_score']),4) if score is not None else 'NA'} | {'; '.join(parts)} | missing={e.get('missing')}")

if __name__ == "__main__":
    main()
