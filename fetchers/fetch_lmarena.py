# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas", "pyarrow", "requests"]
# ///
"""重拉 LMArena 全部榜单（22 个 config），生成 raw/arena-text.json 与 raw/arena-media.json。

数据源：Hugging Face 数据集 lmarena-ai/leaderboard-dataset 的 parquet 转换分片
（datasets-server /parquet 清单 → 取各 config 的 latest split）。
每个 category 取 rank 前 30；数值逐字保留，不做插值/推算。

用法：
  uv run fetchers/fetch_lmarena.py
"""

from __future__ import annotations

import io
import json
import re
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pandas as pd
import requests

HERE = Path(__file__).resolve().parent          # llm-rankings/fetchers
ROOT = HERE.parent                              # llm-rankings
RAW = ROOT / "raw"
RAW.mkdir(parents=True, exist_ok=True)

TZ = timezone(timedelta(hours=8))
NOW = datetime.now(TZ).isoformat(timespec="seconds")
DS = "lmarena-ai/leaderboard-dataset"
SRC_NAME = "LMArena Leaderboard"
SRC_URL = f"https://huggingface.co/datasets/{DS}"
METRIC_ARENA = "Arena Score (Elo 风格；rating 字段，越高越好)"
METRIC_AGENT = "Arena agent score (越高越好)"
STALE_CUTOFF = date(2026, 1, 1)
TOP_N = 0          # 0 = 不限（抓全量）；`--top N` 可限制。展示层仍只切 Top30

S = requests.Session()
S.headers.update({"User-Agent": "llm-rankings-fetcher/2.0"})

# ---------------- 文本组（29 个 category，3 套口径） ----------------
TEXT_CATS_CN = {
    "overall": "综合(Overall)",
    "english": "英语(English)",
    "chinese": "中文(Chinese)",
    "coding": "编程(Coding)",
    "math": "数学(Math)",
    "creative_writing": "创意写作(Creative Writing)",
    "instruction_following": "指令遵循(Instruction Following)",
    "multi_turn": "多轮对话(Multi-Turn)",
    "longer_query": "长查询(Longer Query)",
    "hard_prompts": "难题(Hard Prompts)",
    "hard_prompts_english": "难题·英文(Hard Prompts English)",
    "expert": "专家级(Expert)",
    "exclude_ties": "去并列(Exclude Ties)",
    "non_english": "非英语(Non-English)",
    "french": "法语(French)",
    "german": "德语(German)",
    "japanese": "日语(Japanese)",
    "korean": "韩语(Korean)",
    "polish": "波兰语(Polish)",
    "russian": "俄语(Russian)",
    "spanish": "西班牙语(Spanish)",
    "industry_business_and_management_and_financial_operations": "行业·商业/管理/金融运营",
    "industry_entertainment_and_sports_and_media": "行业·娱乐/体育/传媒",
    "industry_legal_and_government": "行业·法律与政府",
    "industry_life_and_physical_and_social_science": "行业·生命/物理/社会科学",
    "industry_mathematical": "行业·数学",
    "industry_medicine_and_healthcare": "行业·医疗健康",
    "industry_software_and_it_services": "行业·软件与 IT 服务",
    "industry_writing_and_literature_and_language": "行业·写作/文学/语言",
}

# (config, category_id 前缀, 名称前缀)
TEXT_FAMILIES = [
    ("text", "arena_text", "文本"),
    ("text_style_control", "arena_text_style_control", "文本·风格控制"),
    ("text_factuality", "arena_text_factuality", "文本·事实性"),
]

# 单 category 的 config（文档 / 搜索 / Agent 族）
SINGLE_TEXT_CONFIGS = [
    ("document", "arena_document_overall", "LMArena 文档处理·综合(Overall)", "arena"),
    ("document_style_control", "arena_document_style_control_overall",
     "LMArena 文档·风格控制·综合(Overall)", "arena"),
    ("search", "arena_search_overall", "LMArena 搜索/联网·综合(Overall)", "arena"),
    ("search_factuality", "arena_search_factuality_overall",
     "LMArena 搜索·事实性·综合(Overall)", "arena"),
    ("search_style_control", "arena_search_style_control_overall",
     "LMArena 搜索·风格控制·综合(Overall)", "arena"),
    ("agent", "arena_agent", "LMArena Agent 综合能力", "agent"),
    ("agent_bash_reliability", "arena_agent_bash_reliability",
     "LMArena Agent·Shell/环境操作可靠性", "agent"),
    ("agent_task_outcome_explicit", "arena_agent_task_outcome_explicit",
     "LMArena Agent·任务结果明确性", "agent"),
    ("agent_steerability", "arena_agent_steerability", "LMArena Agent·可操控性", "agent"),
    ("agent_tool_hallucination", "arena_agent_tool_hallucination",
     "LMArena Agent·工具调用幻觉", "agent"),
    ("agent_praise_complaint", "arena_agent_praise_complaint",
     "LMArena Agent·赞誉/抱怨表达", "agent"),
]

# ---------------- 媒体组（8 个 config） ----------------
MEDIA_CONFIGS = {
    "vision": ["overall", "english", "chinese", "ocr", "diagram", "homework",
               "entity_recognition", "humor", "captioning", "creative_writing_vision",
               "creative_writing"],
    "vision_style_control": ["overall", "english", "chinese", "ocr", "diagram", "homework",
                             "entity_recognition", "humor", "captioning",
                             "creative_writing_vision", "creative_writing"],
    "webdev": ["overall", "webdev", "webdev-html", "webdev-react", "image_to_webdev"],
    "image_edit": ["overall", "multi_image_edit", "agentic", "multi_image_edit_agentic"],
    "text_to_image": ["overall", "art", "photorealistic", "portraits", "cartoon",
                      "3d_modeling", "commercial_design", "text_rendering", "agentic",
                      "english", "chinese", "russian"],
    "text_to_video": ["overall"],
    "image_to_video": ["overall"],
    "video_edit": ["overall"],
}

MEDIA_CONFIG_CN = {
    "vision": "视觉理解",
    "vision_style_control": "视觉理解·风格控制",
    "webdev": "网页开发",
    "image_edit": "图像编辑",
    "text_to_image": "文生图",
    "text_to_video": "文生视频",
    "image_to_video": "图生视频",
    "video_edit": "视频编辑",
}

MEDIA_CAT_CN = {
    "overall": "综合", "english": "英文", "chinese": "中文", "russian": "俄语",
    "ocr": "OCR", "diagram": "图表理解", "homework": "作业题",
    "entity_recognition": "实体识别", "humor": "幽默", "captioning": "图像描述",
    "creative_writing_vision": "视觉创意写作", "creative_writing": "创意写作",
    "webdev": "网页开发", "webdev-html": "网页开发·HTML", "webdev-react": "网页开发·React",
    "image_to_webdev": "图生网页", "multi_image_edit": "多图编辑", "agentic": "智能体式",
    "multi_image_edit_agentic": "多图编辑·智能体式", "art": "艺术",
    "photorealistic": "写实", "portraits": "人像", "cartoon": "卡通",
    "3d_modeling": "3D 建模", "commercial_design": "商业设计", "text_rendering": "文字渲染",
}

failures: list[dict] = []


def slugify(cat: str) -> str:
    return re.sub(r"[^0-9a-zA-Z]+", "_", cat).strip("_")


def get(url: str, retries: int = 3, timeout: int = 180) -> bytes:
    last = None
    for i in range(retries):
        try:
            r = S.get(url, timeout=timeout)
            r.raise_for_status()
            return r.content
        except Exception as exc:  # noqa: BLE001
            last = exc
            import time
            time.sleep(1.5 * (i + 1))
    raise RuntimeError(f"{url} → {last}")


def parquet_urls() -> dict[str, str]:
    """datasets-server 的 parquet 清单 → {config: latest split url}。"""
    meta = json.loads(get(f"https://datasets-server.huggingface.co/parquet?dataset={DS.replace('/', '%2F')}"))
    out: dict[str, str] = {}
    for p in meta.get("parquet_files") or []:
        if p.get("split") != "latest":
            continue
        out[p.get("config")] = p.get("url")
    if not out:
        raise RuntimeError("parquet 清单为空")
    return out


def load_config(cfg: str, url: str) -> pd.DataFrame | None:
    try:
        return pd.read_parquet(io.BytesIO(get(url)))
    except Exception as exc:  # noqa: BLE001
        failures.append({"name": f"LMArena config={cfg}", "url": SRC_URL,
                         "reason": f"parquet 下载/读取失败：{exc}"})
        print(f"  [FAIL] {cfg}: {exc}")
        return None


def cell(row, *names):
    for n in names:
        if n in row and not pd.isna(row[n]):
            return row[n]
    return None


def as_num(v):
    if v is None:
        return None
    try:
        f = float(v)
    except (TypeError, ValueError):
        return None
    return None if pd.isna(f) else f


def as_int(v):
    f = as_num(v)
    return None if f is None else int(f)


def as_text(v):
    if v is None:
        return None
    if isinstance(v, float) and pd.isna(v):
        return None
    s = str(v).strip()
    return s or None


def make_table(df: pd.DataFrame, cfg: str, cat: str, cid: str, name: str,
               kind: str) -> dict | None:
    sub = df[df["category"] == cat] if "category" in df.columns else df
    if sub.empty:
        return None
    sub = sub.copy()
    sub["_rank"] = pd.to_numeric(sub.get("rank"), errors="coerce")
    sub = sub[sub["_rank"].notna()].sort_values("_rank")
    if TOP_N:
        sub = sub.head(TOP_N)

    publish = sorted({str(x)[:10] for x in sub.get("leaderboard_publish_date", pd.Series(dtype=object)).dropna().unique()})
    as_of = publish[-1] if publish else None
    stale = False
    if as_of:
        try:
            stale = date.fromisoformat(as_of) < STALE_CUTOFF
        except ValueError:
            stale = False

    total = int((df["category"] == cat).sum()) if "category" in df.columns else len(df)

    rows = []
    for _, r in sub.iterrows():
        extra: dict = {}
        if kind == "agent":
            extra["license"] = as_text(cell(r, "license"))
            extra["sessions"] = as_int(cell(r, "sessions"))
            extra["observations"] = as_int(cell(r, "observations"))
            lo, hi = as_num(cell(r, "score_lower")), as_num(cell(r, "score_upper"))
            extra["score_ci"] = [lo, hi] if lo is not None and hi is not None else None
            extra["cost_per_task_p50_usd"] = as_num(cell(r, "cost_per_task_p50_usd"))
            extra["output_tokens_per_task_p50"] = as_num(cell(r, "output_tokens_per_task_p50"))
            score = as_num(cell(r, "score"))
        else:
            extra["votes"] = as_int(cell(r, "vote_count"))
            extra["license"] = as_text(cell(r, "license"))
            extra["variance"] = as_num(cell(r, "variance"))
            lo, hi = as_num(cell(r, "rating_lower")), as_num(cell(r, "rating_upper"))
            extra["score_ci"] = [lo, hi] if lo is not None and hi is not None else None
            score = as_num(cell(r, "rating"))
        rows.append({
            "rank": as_int(cell(r, "rank")),
            "model": as_text(cell(r, "model_name")),
            "organization": as_text(cell(r, "organization")),
            "score": score,
            "extra": extra,
        })

    notes = [
        f"config={cfg}, category={cat}, split=latest",
        f"来源 {SRC_NAME} @ {SRC_URL}",
        ("分数列为 score（Arena 原始打分尺度，可正可负，越高越好），rank 为榜单自身排名"
         if kind == "agent" else "分数列为 rating（Arena Score / Elo 风格，越高越好）"),
        f"该 category 共有 {total} 个模型，本表取 rank 最小的 {len(rows)} 个",
    ]
    if TOP_N and len(rows) < TOP_N:
        notes.append(f"该榜仅 {total} 行，已全量收录（不足 30）")
    if stale:
        notes.append(f"注意：该 category 数据日期停留在 {as_of}，疑似停止更新，非当前最新榜单")

    return {
        "category_id": cid,
        "category_name": name,
        "source_name": SRC_NAME,
        "source_url": SRC_URL,
        "metric": METRIC_AGENT if kind == "agent" else METRIC_ARENA,
        "as_of": as_of,
        "notes": "; ".join(notes),
        "rows": rows,
    }


def preserve_openvlm(media_tables: list[dict]) -> None:
    """OpenVLM 非 LMArena 数据、且榜已停更：优先沿用上一次抓到的快照。"""
    prev = RAW / "arena-media.json"
    if prev.exists():
        try:
            doc = json.loads(prev.read_text(encoding="utf-8"))
            for t in doc.get("tables") or []:
                if t.get("category_id") == "openvlm_leaderboard_main" and t.get("rows"):
                    media_tables.append(t)
                    print("  [KEEP] OpenVLM Leaderboard（沿用上次快照）")
                    return
        except Exception:  # noqa: BLE001
            pass
    vlm = ROOT / "archive" / "_work" / "vlm_result.json"
    if vlm.exists():
        try:
            obj = json.loads(vlm.read_text(encoding="utf-8"))
            dfobj = obj[0].get("value", {}) if isinstance(obj, list) else {}
            headers, data = dfobj.get("headers", []), dfobj.get("data", [])
            idx = {h: i for i, h in enumerate(headers)}

            def strip_html(v):
                return re.sub(r"<[^>]+>", "", str(v)).strip() or None if v is not None else None

            rows = []
            for row in (data[:TOP_N] if TOP_N else data):
                rk = row[idx["Rank"]] if "Rank" in idx else None
                if rk is None:
                    continue
                extra = {}
                for h in ("Param (B)", "Language Model", "Vision Model", "Eval Date"):
                    if h in idx:
                        extra[h] = strip_html(row[idx[h]])
                rows.append({
                    "rank": as_int(rk),
                    "model": strip_html(row[idx["Method"]]) if "Method" in idx else None,
                    "organization": None,
                    "score": as_num(row[idx["Avg Score"]]) if "Avg Score" in idx else None,
                    "extra": extra,
                })
            eval_dates = sorted({str(x["extra"].get("Eval Date")) for x in rows
                                 if x["extra"].get("Eval Date")})
            media_tables.append({
                "category_id": "openvlm_leaderboard_main",
                "category_name": "OpenVLM Leaderboard（OpenCompass）·综合榜",
                "source_name": "OpenVLM Leaderboard (OpenCompass / VLMEvalKit)",
                "source_url": "https://huggingface.co/spaces/opencompass/open_vlm_leaderboard",
                "metric": "Avg Score（19 个多模态基准的平均分，越高越好）",
                "as_of": eval_dates[-1] if eval_dates else None,
                "notes": ("交叉参考（非 LMArena），由 archive/_work/vlm_result.json 还原；"
                          "该榜为静态评测榜，更新频率低于 LMArena。"),
                "rows": rows,
            })
            print("  [KEEP] OpenVLM Leaderboard（从归档快照还原）")
            return
        except Exception as exc:  # noqa: BLE001
            failures.append({"name": "OpenVLM Leaderboard",
                             "url": "https://huggingface.co/spaces/opencompass/open_vlm_leaderboard",
                             "reason": f"归档快照解析失败：{exc}"})
    failures.append({"name": "OpenVLM Leaderboard",
                     "url": "https://huggingface.co/spaces/opencompass/open_vlm_leaderboard",
                     "reason": "无历史快照可沿用（该 Space 为静态评测榜，本次未重新抓取）"})


def preserve_missing(path: Path, tables: list[dict]) -> tuple[list[dict], list[str]]:
    """本次没返回的表（config 消失 / category 缺失 / 抓取失败）→ 沿用上次快照。

    粒度 = **per-table（category_id）**，不是整源级：单个 config 或 category 缺失只补
    对应表，其余表照常更新，避免「部分失败把整份 raw 缩表」。
    返回 (合并后的表, 被沿用的 category_id 列表)，调用方据此写 `degraded` 标记。
    """
    if not path.exists():
        return tables, []
    try:
        old = json.loads(path.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return tables, []
    have = {t.get("category_id") for t in tables}
    kept: list[dict] = []
    kept_ids: list[str] = []
    for t in old.get("tables") or []:
        cid = t.get("category_id")
        if cid in have:
            continue
        t = dict(t)
        t["notes"] = (t.get("notes") or "").rstrip("。") + \
            "｜本次抓取未返回该表，沿用上次快照（degraded）"
        kept.append(t)
        kept_ids.append(str(cid))
    if kept:
        preview = ", ".join(kept_ids[:5]) + (" …" if len(kept_ids) > 5 else "")
        print(f"  [DEGRADED] {path.name}: {len(kept)} 张表沿用上次快照"
              f"（degraded；本次未返回：{preview}）")
    return tables + kept, kept_ids


def main() -> int:
    global TOP_N
    import argparse
    ap = argparse.ArgumentParser(description="LMArena 榜单抓取")
    ap.add_argument("--top", type=int, default=0, help="每榜最多保留行数；0=不限（默认全量）")
    args = ap.parse_args()
    TOP_N = max(0, args.top)
    print(f"LMArena 数据源：{SRC_URL}")
    try:
        urls = parquet_urls()
    except Exception as exc:  # noqa: BLE001
        print(f"错误：无法获取 parquet 清单：{exc}", file=sys.stderr)
        return 1
    print(f"可用 config：{len(urls)} 个")

    text_tables: list[dict] = []
    media_tables: list[dict] = []

    # ---- 文本组 ----
    for cfg, cid_prefix, name_prefix in TEXT_FAMILIES:
        if cfg not in urls:
            failures.append({"name": f"LMArena config={cfg}", "url": SRC_URL,
                             "reason": "parquet 清单中不存在该 config"})
            continue
        df = load_config(cfg, urls[cfg])
        if df is None:
            continue
        cats = [c for c in TEXT_CATS_CN if c in set(df["category"].dropna().unique())]
        for cat in cats:
            cn = TEXT_CATS_CN[cat]
            cid = f"{cid_prefix}_{slugify(cat)}"
            if cfg == "text":
                name = f"LMArena 文本·{cn}" if cat == "overall" else f"LMArena 文本·主榜·{cn}"
            else:
                name = f"LMArena {name_prefix}·{cn}"
            t = make_table(df, cfg, cat, cid, name, "arena")
            if t:
                text_tables.append(t)
            else:
                failures.append({"name": f"LMArena config={cfg} category={cat}",
                                 "url": SRC_URL, "reason": "该 category 无有效 rank 数据"})
        print(f"  [OK] config={cfg}: {len(cats)} 个 category")

    for cfg, cid, name, kind in SINGLE_TEXT_CONFIGS:
        if cfg not in urls:
            failures.append({"name": f"LMArena config={cfg}", "url": SRC_URL,
                             "reason": "parquet 清单中不存在该 config"})
            continue
        df = load_config(cfg, urls[cfg])
        if df is None:
            continue
        t = make_table(df, cfg, "overall", cid, name, kind)
        if t:
            text_tables.append(t)
            print(f"  [OK] config={cfg}: {len(t['rows'])} 行")
        else:
            failures.append({"name": f"LMArena config={cfg}", "url": SRC_URL,
                             "reason": "overall category 无数据"})

    # ---- 媒体组 ----
    for cfg, cats in MEDIA_CONFIGS.items():
        if cfg not in urls:
            failures.append({"name": f"LMArena config={cfg}", "url": SRC_URL,
                             "reason": "parquet 清单中不存在该 config"})
            continue
        df = load_config(cfg, urls[cfg])
        if df is None:
            continue
        present = set(df["category"].dropna().unique()) if "category" in df.columns else set()
        for cat in cats:
            if cat not in present:
                failures.append({"name": f"LMArena config={cfg} category={cat}",
                                 "url": SRC_URL, "reason": "该 category 在数据中不存在"})
                continue
            cid = f"arena_{cfg}_overall" if cat == "overall" else f"arena_{cfg}_{slugify(cat)}"
            name = f"LMArena {MEDIA_CONFIG_CN.get(cfg, cfg)}·{MEDIA_CAT_CN.get(cat, cat)}"
            t = make_table(df, cfg, cat, cid, name, "arena")
            if t:
                media_tables.append(t)
        print(f"  [OK] config={cfg}: {len(cats)} 个 category")

    preserve_openvlm(media_tables)

    text_tables, text_kept = preserve_missing(RAW / "arena-text.json", text_tables)
    media_tables, media_kept = preserve_missing(RAW / "arena-media.json", media_tables)

    text_doc = {"group": "arena-text", "generated_at": NOW,
                "degraded": bool(text_kept), "degraded_tables": text_kept,
                "tables": text_tables, "failed_sources": failures}
    media_failures = [f for f in failures if "openvlm" in (f.get("name") or "").lower()
                      or f.get("name", "").startswith("LMArena config=") and
                      f.get("name", "").split("=")[-1].split(" ")[0] in MEDIA_CONFIGS]
    media_doc = {"group": "arena-media", "generated_at": NOW,
                 "degraded": bool(media_kept), "degraded_tables": media_kept,
                 "tables": media_tables, "failed_sources": media_failures}
    (RAW / "arena-text.json").write_text(json.dumps(text_doc, ensure_ascii=False, indent=2),
                                         encoding="utf-8")
    (RAW / "arena-media.json").write_text(json.dumps(media_doc, ensure_ascii=False, indent=2),
                                          encoding="utf-8")
    n_rows = sum(len(t["rows"]) for t in text_tables + media_tables)
    print(f"已写 raw/arena-text.json（{len(text_tables)} 表）与 raw/arena-media.json"
          f"（{len(media_tables)} 表），共 {n_rows} 条；失败 {len(failures)} 项")
    if text_kept or media_kept:
        print(f"[DEGRADED] 本次共 {len(text_kept) + len(media_kept)} 张表沿用旧快照，"
              "raw 表数未缩减，产物可用但已标记降级")
    if failures:
        for f in failures:
            print(f"  FAIL {f['name']}: {f['reason']}")
    return 0 if text_tables and media_tables else 1


if __name__ == "__main__":
    sys.exit(main())
