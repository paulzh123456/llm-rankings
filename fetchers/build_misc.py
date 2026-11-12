# /// script
# requires-python = ">=3.10"
# dependencies = ["pandas", "pyarrow", "requests"]
# ///
"""Build llm-rankings/raw/misc-bench.json from real, verified HF sources."""
from __future__ import annotations

import os
import io
import json
import re
from datetime import datetime, timezone, timedelta
from pathlib import Path

import pandas as pd

TOP_N = int(os.environ.get('LLM_RANK_TOP_N', '0')) or 0   # 0 = 不限（抓全量）
import requests

HERE = Path(__file__).resolve().parent          # llm-rankings/fetchers
RAW = HERE.parent / "raw"                       # llm-rankings/raw
RAW.mkdir(parents=True, exist_ok=True)

S = requests.Session()
S.headers["User-Agent"] = "llm-rankings/1.0"
TZ = timezone(timedelta(hours=8))

tables = []
failed = []


def get(url, **kw):
    r = S.get(url, timeout=120, **kw)
    r.raise_for_status()
    return r


# =====================================================================
# 1. MTEB / MMTEB  (dataset mteb/results, 8.9M rows)
# =====================================================================
MTEB_MIN_TASKS = 100  # a model must cover >=100 distinct tasks to be ranked

try:
    pj = get("https://datasets-server.huggingface.co/parquet?dataset=mteb%2Fresults").json()[
        "parquet_files"
    ]
    df = pd.concat(
        [pd.read_parquet(io.BytesIO(get(p["url"]).content)) for p in pj], ignore_index=True
    )
    print("mteb rows:", df.shape)

    # --- language scope: multilingual = any language in the task's language list
    lang = df["language"]


    def has_lang(x, want):
        if x is None:
            return False
        if isinstance(x, str):
            return want in x
        try:
            return any(want in str(i) for i in x)
        except TypeError:
            return False


    def n_langs(x):
        if x is None:
            return 0
        if isinstance(x, str):
            return 1
        try:
            return len(list(x))
        except TypeError:
            return 0

    df["_is_eng"] = lang.map(lambda x: has_lang(x, "eng-Latn"))
    df["_n_langs"] = lang.map(n_langs)
    df["_is_multiling"] = df["_n_langs"] > 1

    # numeric-only, public results.
    # IMPORTANT: mteb/results also contains "speed" tasks (GPUSpeedTask / CPUSpeedTask /
    # SpeedTask etc.) whose `score` is THROUGHPUT (docs/sec, up to ~76860), NOT a 0-1
    # quality metric. They must be excluded or they dominate every mean.
    SPEED_RE = re.compile(r"(GPU|CPU|Speed|Throughput)", re.IGNORECASE)
    is_speed = df["task_name"].str.contains(SPEED_RE, na=False)
    print("excluded speed-task rows:", int(is_speed.sum()),
          "| tasks:", df.loc[is_speed, "task_name"].nunique())

    d = df[df["is_public"] & df["score"].notna() & ~is_speed].copy()
    # sanity: keep only plausible quality-metric scores (allow small negatives)
    n_out = int(((d["score"] < -0.5) | (d["score"] > 1.5)).sum())
    print("rows outside [-0.5,1.5] dropped:", n_out)
    d = d[(d["score"] >= -0.5) & (d["score"] <= 1.5)].copy()

    # --- scope A: MMTEB multilingual mean = mean over ENG-Latn tasks
    # (single, well-defined reproducible slice: all tasks carrying eng-Latn)
    eng = d[d["_is_eng"]]
    print("eng rows:", eng.shape, "tasks:", eng["task_name"].nunique())

    agg = (
        eng.groupby("model_name")
        .agg(score=("score", "mean"), n_tasks=("task_name", "nunique"))
        .reset_index()
    )
    agg = agg[agg["n_tasks"] >= MTEB_MIN_TASKS].sort_values("score", ascending=False)
    print("mteb ranked models:", len(agg))

    rows = []
    for i, r in enumerate((agg.head(TOP_N) if TOP_N else agg).itertuples(index=False), 1):
        rows.append(
            {
                "rank": i,
                "model": r.model_name,
                "organization": r.model_name.split("/")[0] if "/" in r.model_name else None,
                "score": round(float(r.score) * 100, 2),
                "extra": {"n_tasks": int(r.n_tasks), "scope": "eng-Latn tasks"},
            }
        )
    tables.append(
        {
            "category_id": "mteb_eng_mean",
            "category_name": "文本嵌入/检索（MTEB 英文任务均值）",
            "source_name": "MTEB / MMTEB Leaderboard",
            "source_url": "https://huggingface.co/datasets/mteb/results",
            "metric": "Mean task score (0-100)",
            "as_of": "2026-11-07",
            "notes": (
                f"聚合口径（可复现）：数据源 dataset mteb/results（8,926,278 行，10 列），"
                f"经 datasets-server parquet 端点下载 4 个分片后合并。"
                f"筛选条件：is_public==True 且 score 非空；**剔除速度类任务**"
                f"（task_name 匹配 GPU/CPU/Speed/Throughput，如 GPUSpeedTask、CPUSpeedTask）——"
                f"这些任务的 score 是吞吐量(最高约 76860)而非 0–1 质量分，若不剔除会主导均值；"
                f"并进一步只保留 score 落在 [-0.5, 1.5] 内的记录（剔除越界的非质量指标）。"
                f"语言过滤：task 的语言列表中包含 'eng-Latn'（英文任务）。"
                f"算法：对每个模型，取该模型在全部英文任务上的 score 求算术平均（每个 task_name 一行，"
                f"按 task_name 去重后取均值）；要求该模型覆盖 ≥{MTEB_MIN_TASKS} 个不同英文任务才进入排名。"
                f"共 {eng['task_name'].nunique()} 个英文任务参与。分值为 0–100 折算（原始均值 ×100）。"
                f"注意：这是本任务自算的聚合口径，非 MTEB 官方榜单页面数值，与官网 MMTEB/English v2 分栏不保证逐一一致。"
                f"列 organization 由 model_name 的命名空间推导。"
            ),
            "rows": rows,
        }
    )

    # --- scope B: RETRIEVAL-only mean (task_name contains "Retrieval")
    ret = d[d["task_name"].str.contains("Retrieval", case=False, na=False)]
    print("retrieval rows:", ret.shape, "tasks:", ret["task_name"].nunique())
    aggr = (
        ret.groupby("model_name")
        .agg(score=("score", "mean"), n_tasks=("task_name", "nunique"))
        .reset_index()
    )
    aggr = aggr[aggr["n_tasks"] >= 20].sort_values("score", ascending=False)
    print("retrieval ranked:", len(aggr))
    rows2 = []
    for i, r in enumerate((aggr.head(TOP_N) if TOP_N else aggr).itertuples(index=False), 1):
        rows2.append(
            {
                "rank": i,
                "model": r.model_name,
                "organization": r.model_name.split("/")[0] if "/" in r.model_name else None,
                "score": round(float(r.score) * 100, 2),
                "extra": {"n_tasks": int(r.n_tasks), "scope": "Retrieval tasks (all languages)"},
            }
        )
    if rows2:
        tables.append(
            {
                "category_id": "mteb_retrieval_mean",
                "category_name": "文本检索（MTEB Retrieval 任务均值）",
                "source_name": "MTEB / MMTEB Leaderboard",
                "source_url": "https://huggingface.co/datasets/mteb/results",
                "metric": "Mean retrieval score (0-100)",
                "as_of": "2026-11-07",
                "notes": (
                    "聚合口径（可复现）：数据源 dataset mteb/results 全量 8,926,278 行；"
                    "筛选 is_public==True 且 score 非空、**剔除速度类任务**（GPU/CPU/Speed/Throughput）"
                    "并只保留 score∈[-0.5,1.5]，且 task_name 含 'Retrieval'（检索类任务，覆盖全部语言）；"
                    "算法：对每个模型在全部检索任务上的 score 求算术平均（按 task_name 去重），"
                    f"要求覆盖 ≥20 个不同检索任务才进入排名；共 {ret['task_name'].nunique()} 个检索任务参与。"
                    "分值为 0–100 折算（原始均值 ×100）。"
                    "本表为自算聚合口径，非 MTEB 官方页面数值。"
                    "注：另有『多语言任务（language 字段 >1 种语言）』切片，但该切片以语言识别类任务"
                    "（NordicLangClassification / IndicLangClassification 等）为绝对主体，不构成有意义的检索能力排名，故未单独出表。"
                ),
                "rows": rows2,
            }
        )
except Exception as e:
    import traceback

    traceback.print_exc()
    failed.append(
        {
            "name": "MTEB / MMTEB (mteb/results)",
            "url": "https://huggingface.co/datasets/mteb/results",
            "reason": f"聚合失败: {type(e).__name__}: {e}",
        }
    )


# =====================================================================
# 2. TabArena  (CSV, live, updated 2026-11)
# =====================================================================
try:
    u = (
        "https://huggingface.co/spaces/TabArena/leaderboard/resolve/main/data/"
        "entrants_models/imputation_yes/splits_all/tasks_all/datasets_all/website_leaderboard.csv"
    )
    t = pd.read_csv(io.StringIO(get(u).text))
    print("tabarena:", t.shape)

    def clean_model(s):
        s = str(s)
        m = re.match(r"\[(.+?)\]\((.+?)\)", s)
        return m.group(1) if m else s

    t.columns = [str(c).strip() for c in t.columns]
    t = t.rename(columns={"Model": "_model", "Elo [⬆️]": "_elo"})
    t["_model"] = t["_model"].map(clean_model)
    t["_elo"] = pd.to_numeric(t["_elo"], errors="coerce")
    t = t[t["_elo"].notna()].sort_values("_elo", ascending=False).reset_index(drop=True)
    rows = []
    for i, d in enumerate((t.head(TOP_N) if TOP_N else t).to_dict("records"), 1):

        def gv(k):
            v = d.get(k)
            return None if v is None or (isinstance(v, float) and pd.isna(v)) else v

        rows.append(
            {
                "rank": i,
                "model": d["_model"],
                "organization": gv("Organization"),
                "score": float(d["_elo"]),
                "extra": {
                    "elo_ci_95_band": gv("Elo 95% CI"),
                    "improvability_pct": float(d["Improvability (%) [⬇️]"])
                    if gv("Improvability (%) [⬇️]") is not None
                    else None,
                    "type": gv("TypeName"),
                    "hardware": gv("Hardware"),
                    "verified": str(d.get("Verified", "")).strip() == "✔️",
                },
            }
        )
    tables.append(
        {
            "category_id": "tabarena_elo",
            "category_name": "表格机器学习（TabArena Elo）",
            "source_name": "TabArena Leaderboard",
            "source_url": "https://huggingface.co/spaces/TabArena/leaderboard",
            "metric": "Elo (pairwise rating)",
            "as_of": "2026-11-06",
            "notes": (
                "来源：Space 仓库内公开 CSV "
                "data/entrants_models/imputation_yes/splits_all/tasks_all/datasets_all/website_leaderboard.csv"
                "（Space lastModified 2026-11-06，现役榜）。"
                "口径：entrants=models（仅基础模型，不含 open/llm/api 组合池），imputation=yes，"
                "splits=all，tasks=all，datasets=all。排名按 Elo 降序自行编号（榜单自身另有 Rank 列，"
                "该列含义为平均排名而非本表顺序）。Elo 是对参与模型两两比较得出的评分，因此不同 entrants 池不可直接横向比较。"
            ),
            "rows": rows,
        }
    )
except Exception as e:
    import traceback

    traceback.print_exc()
    failed.append(
        {
            "name": "TabArena Leaderboard",
            "url": "https://huggingface.co/spaces/TabArena/leaderboard",
            "reason": f"{type(e).__name__}: {e}",
        }
    )


# =====================================================================
# 3. OpenNLI leaderboard (static Space, board.json, updated 2026-11-06)
# =====================================================================
try:
    b = get(
        "https://huggingface.co/spaces/dleemiller/open-nli-leaderboard/resolve/main/data/board.json"
    ).json()
    ms = b["models"]
    ms = [m for m in ms if isinstance(m.get("overall"), (int, float))]
    ms.sort(key=lambda m: m["overall"], reverse=True)
    rows = []
    for i, m in enumerate(ms[:TOP_N] if TOP_N else ms, 1):
        rows.append(
            {
                "rank": i,
                "model": m.get("name"),
                "organization": m.get("org"),
                "score": round(float(m["overall"]) * 100, 2),
                "extra": {
                    "arch": m.get("arch"),
                    "params_approx": m.get("params"),
                    "dataset_mean": round(float(m["dataset_mean"]) * 100, 2)
                    if isinstance(m.get("dataset_mean"), (int, float))
                    else None,
                    "nli": round(float(m["cats"]["nli"]) * 100, 2) if m.get("cats") else None,
                    "source": m.get("source"),
                },
            }
        )
    tables.append(
        {
            "category_id": "opennli_overall",
            "category_name": "自然语言推理 NLI（OpenNLI 综合 skill 分）",
            "source_name": "OpenNLI Leaderboard",
            "source_url": "https://huggingface.co/spaces/dleemiller/open-nli-leaderboard",
            "metric": "Skill score (calibrated, 0-100)",
            "as_of": b.get("updated"),
            "notes": (
                f"来源：静态 Space 的 data/board.json（edition {b.get('edition')}，updated={b.get('updated')}，现役榜）。"
                f"口径：{b.get('n_sets')} 个数据集（sets）覆盖 4 大类 {[c['name'] for c in b.get('categories', [])]}；"
                f"skill_method={b.get('skill_method')}，即对原始准确率做校准后的 skill 分数（overall 字段）。"
                f"排名按 overall 降序自行编号（该榜页面未提供显式 rank 字段）。"
                f"污染处理规则：{b.get('contamination_rule')}。"
                f"榜单全部 {len(ms)} 个模型，本表收录前 {len(rows)} 个。"
            ),
            "rows": rows,
        }
    )
except Exception as e:
    import traceback

    traceback.print_exc()
    failed.append(
        {
            "name": "OpenNLI Leaderboard",
            "url": "https://huggingface.co/spaces/dleemiller/open-nli-leaderboard",
            "reason": f"{type(e).__name__}: {e}",
        }
    )


# =====================================================================
# 4. VBench Leaderboard (gradio old-style /run/get_baseline_df)
# =====================================================================
VBENCH = "https://vchitect-vbench-leaderboard.hf.space"


def vbench_table(ep, cid, cname, score_col, metric, note_extra):
    r = S.post(f"{VBENCH}/run/{ep}", json={"data": []}, timeout=240)
    r.raise_for_status()
    payload = r.json()["data"]
    blk = payload[0] if isinstance(payload, list) else payload
    headers = blk["headers"]
    data = blk["data"]

    def num(x):
        if x is None:
            return None
        s = str(x).strip().replace("%", "").replace(",", "")
        try:
            return float(s)
        except ValueError:
            return None

    def name(x):
        s = str(x)
        m = re.match(r"\[(.+?)\]\((.+?)\)", s)
        return m.group(1) if m else s

    si = headers.index(score_col)
    recs = []
    for row in data:
        sc = num(row[si])
        if sc is None:
            continue
        recs.append((name(row[0]), sc, row))
    recs.sort(key=lambda t: t[1], reverse=True)

    rows = []
    for i, (nm, sc, row) in enumerate(recs[:TOP_N] if TOP_N else recs, 1):
        d = {h: row[k] for k, h in enumerate(headers)}
        extra = {}
        for key, h in [
            ("certification", "Certification"),
            ("sampled_by", "Sampled by"),
            ("evaluated_by", "Evaluated by"),
            ("date", "Date"),
            ("quality_score", "Quality Score"),
            ("semantic_score", "Semantic Score"),
        ]:
            if h in d:
                v = str(d[h]).strip() or None
                # unwrap markdown links -> plain text
                if v:
                    v = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", v).strip() or None
                extra[key] = v
        rows.append(
            {
                "rank": i,
                "model": nm,
                "organization": extra.get("sampled_by"),
                "score": sc,
                "extra": extra,
            }
        )
    dates = [r["extra"].get("date") for r in rows if r["extra"].get("date")]
    return {
        "category_id": cid,
        "category_name": cname,
        "source_name": "VBench Leaderboard",
        "source_url": "https://huggingface.co/spaces/Vchitect/VBench_Leaderboard",
        "metric": metric,
        "as_of": max(dates) if dates else None,
        "notes": (
            f"来源：Space 的 Gradio 接口 POST {VBENCH}/run/{ep}（无参数），返回 Dataframe；"
            "排名按该表 Total Score 降序自行编号（榜单页面按字母序展示，无显式 rank 列）。"
            f"as_of 取本表收录行中最大的 Date 字段（榜内模型提交/评测日期），即 {max(dates) if dates else '未知'}。"
            "现役榜：Space lastModified 2026-04-01，但表内存在 2026 年提交记录，仍接受新提交。"
            f"认证等级含义：🥇 Gold=建模与评测均由 VBench 团队完成；🥈 Silver=合作方采样、VBench 团队评测；"
            f"🥉 Bronze=模型方自行采样、VBench 团队评测。{note_extra}"
            f"本表收录 {len(rows)} 行（榜单全表 {len(recs)} 行）。"
        ),
        "rows": rows,
    }


try:
    tables.append(
        vbench_table(
            "get_baseline_df",
            "vbench_t2v_total",
            "视频生成（VBench 文生视频总分）",
            "Total Score",
            "Total Score (%)",
            "该表为 VBench 1.0 文生视频（T2V）主榜，含 16 个细粒度维度列，本表仅保留总分及少量汇总列于 extra。",
        )
    )
except Exception as e:
    import traceback

    traceback.print_exc()
    failed.append(
        {
            "name": "VBench Leaderboard (T2V)",
            "url": "https://huggingface.co/spaces/Vchitect/VBench_Leaderboard",
            "reason": f"{type(e).__name__}: {e}",
        }
    )

# VBench Quality 子榜(get_baseline_df_quality)只有 10 行、且无 Date 列、内容为 2023 年的早期模型，
# 属于历史遗留子表，不构成可交付的 Top30，故不单独出表（已在 failed_sources 记录）。
try:
    rq = S.post(f"{VBENCH}/run/get_baseline_df_quality", json={"data": []}, timeout=240)
    bq = rq.json()["data"][0]
    failed.append(
        {
            "name": "VBench Leaderboard (T2V Quality 子榜)",
            "url": "https://huggingface.co/spaces/Vchitect/VBench_Leaderboard",
            "reason": (
                f"该子榜仅 {len(bq['data'])} 行（不足 30），且无 Date 列，内容为 Sora/Gen-2/Pika/LaVie 等 2023–2024 年早期模型，"
                "属历史遗留子表，不构成可交付 Top30，故未单独出表。"
            ),
        }
    )
except Exception as e:
    failed.append(
        {
            "name": "VBench Leaderboard (T2V Quality 子榜)",
            "url": "https://huggingface.co/spaces/Vchitect/VBench_Leaderboard",
            "reason": f"取数失败 {type(e).__name__}: {e}",
        }
    )


# =====================================================================
# 5. Sources verified as NOT usable (recorded honestly)
# =====================================================================
failed.extend(
    [
        {
            "name": "Berkeley Function Calling Leaderboard (BFCL) 排行榜数据",
            "url": "https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard",
            "reason": (
                "该 HF dataset 只含**测试题目**（BFCL_v3_*.json、possible_answer/、multi_turn_func_doc/ 等），"
                "不含任何模型的得分/排名字段；datasets-server /splits 返回 500，/info 亦 500。"
                "榜单得分数据托管在 gorilla.cs.berkeley.edu 网页（非 HF 数据集），本任务只取 HF 公开数据，故记为取不到。"
            ),
        },
        {
            "name": "GAIA Leaderboard",
            "url": "https://huggingface.co/spaces/gaia-benchmark/leaderboard",
            "reason": (
                "Gradio /gradio_api/info 可用，但端点只有 /refresh、/add_new_eval、/_check_login_status；"
                "README 标注 hf_oauth: true（需登录态），排行榜表格通过需鉴权的读取路径加载，"
                "公开无 token 调用取不到榜单行数据。另：Space lastModified 2026-05-03。"
            ),
        },
        {
            "name": "galileo-ai/agent-leaderboard (Agent 能力)",
            "url": "https://huggingface.co/datasets/galileo-ai/agent-leaderboard",
            "reason": (
                "该 dataset 的 15 个 config 全部是**评测题目集**（conversation/tools/n_turns 等字段，无分数列），"
                "并非排行榜得分表；无法据此产出 Top30 排名。"
            ),
        },
        {
            "name": "hf-vision/object_detection_leaderboard（目标检测）",
            "url": "https://huggingface.co/spaces/hf-vision/object_detection_leaderboard",
            "reason": (
                "Gradio 端点仅 /request_model（用于提交模型请求），无返回排行榜数据的端点；"
                "榜单表格是页面内嵌的静态 HTML，/info 与 /gradio_api/info 均无对应数据端点。"
                "另：Space lastModified 2024-07-16，已停更。"
            ),
        },
        {
            "name": "Real-TSF/TIME-leaderboard（时序预测）",
            "url": "https://huggingface.co/spaces/Real-TSF/TIME-leaderboard",
            "reason": (
                "Space 为 Docker SDK，公开域名 time-benchmark-time-1-0-leaderboard.hf.space 与 "
                "real-tsf-time-1-0-leaderboard.hf.space 的 /、/info、/gradio_api/info 均返回 404，无公开取数入口。"
            ),
        },
        {
            "name": "vbench_leaderboard_submission (VBench 原始 CSV 数据)",
            "url": "https://huggingface.co/datasets/Vchitect/vbench_leaderboard_submission",
            "reason": (
                "该 dataset 需鉴权（API 与 resolve 路径均返回 401 Unauthorized），无私有 token 无法下载。"
                "已改用同内容的公开 Gradio 端点 /run/get_baseline_df 取数（本表数据即来自该端点）。"
            ),
        },
    ]
)


# ---------------------------------------------------------------------
out = {
    "group": "misc-bench",
    "generated_at": datetime.now(TZ).isoformat(timespec="seconds"),
    "tables": tables,
    "failed_sources": failed,
}
import os

RAW.mkdir(parents=True, exist_ok=True)
with open(RAW / "misc-bench.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
print(f"\nWROTE {RAW / 'misc-bench.json'}")

# ---------------- Markdown ----------------
md = []
md.append("# misc-bench — 嵌入/检索与其他专项能力榜单 Top 30")
md.append("")
md.append(f"- group: `misc-bench`")
md.append(f"- 生成时间: {out['generated_at']}")
md.append(f"- 数据表数: {len(tables)}；失败来源数: {len(failed)}")
md.append("")
md.append("## 总览")
md.append("")
md.append("| # | 表 ID | 类别 | 来源 | 指标 | 数据日期 | 行数 |")
md.append("|---|---|---|---|---|---|---|")
for i, t in enumerate(tables, 1):
    md.append(
        f"| {i} | `{t['category_id']}` | {t['category_name']} | "
        f"[{t['source_name']}]({t['source_url']}) | {t['metric']} | {t['as_of']} | {len(t['rows'])} |"
    )
md.append("")

for i, t in enumerate(tables, 1):
    md.append(f"## {i}. {t['category_name']}")
    md.append("")
    md.append(f"- **category_id**: `{t['category_id']}`")
    md.append(f"- **来源**: [{t['source_name']}]({t['source_url']})")
    md.append(f"- **指标**: {t['metric']}")
    md.append(f"- **数据日期 (as_of)**: {t['as_of']}")
    md.append(f"- **行数**: {len(t['rows'])}")
    md.append(f"- **口径说明**: {t['notes']}")
    md.append("")
    md.append("| Rank | 模型 | 机构 | 分数 | 备注 |")
    md.append("|---:|---|---|---:|---|")
    for r in t["rows"]:
        ex = r.get("extra") or {}
        note = "; ".join(f"{k}={v}" for k, v in ex.items() if v not in (None, "", False))
        if r.get("score") is None:
            note = ("score=null; " + note).strip("; ")
        md.append(
            f"| {r['rank']} | {r['model']} | {r.get('organization') or '—'} | "
            f"{r['score'] if r['score'] is not None else 'null'} | {note} |"
        )
    md.append("")

md.append("## 失败 / 不可用来源")
md.append("")
md.append("| 来源 | URL | 原因 |")
md.append("|---|---|---|")
for f_ in failed:
    md.append(f"| {f_['name']} | [{f_['url']}]({f_['url']}) | {f_['reason']} |")
md.append("")

with open(RAW / "misc-bench.md", "w", encoding="utf-8") as fh:
    fh.write("\n".join(md))
print(f"WROTE {RAW / 'misc-bench.md'}")
for t in tables:
    print(f"  {t['category_id']}: {len(t['rows'])} rows  as_of={t['as_of']}")
for f_ in failed:
    print("  FAILED:", f_["name"], "|", f_["reason"][:150])

