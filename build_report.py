# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""把 llm-rankings/raw/*.json 汇总成最终交付物（Markdown 报告 + CSV）。

设计原则：
  * 报告中的每一个数字都必须直接来自 raw JSON，脚本不做任何人工转录/推算。
  * 校验失败（缺字段、rank 不连续、行数不足）只**告警**并原样输出，绝不静默改数。
  * 支持部分数据（teammate 未交付的组直接跳过，并在报告里标注缺失）。

用法：
  uv run llm-rankings/build_report.py            # 生成报告 + CSV
  uv run llm-rankings/build_report.py --check    # 只校验，不写文件
  uv run llm-rankings/build_report.py --stamp 2026-11-11T18:00:00+08:00   # 指定汇总时间戳

分组清单来自 `source_registry.py`（唯一真源，ADR-001 §3.1），本文件不再手写分组。
时间戳（审计 M4）：不给 `--stamp` 时用 `raw/` 里最新的 `generated_at`，因此不拉数据时
重复重建是逐字节幂等的；只有真正拉取过（refresh_data 传 --stamp）才推进到「现在」。
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAW = HERE / "raw"
CSV_DIR = HERE / "csv"
REPORT = HERE / "模型能力排行榜-Top30.md"
# 报告里每张榜展示的行数上限（抓取层已放开成全量 raw，报告保持 Top30 展示口径）
MD_DISPLAY_N = 30

if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
from source_registry import (  # noqa: E402
    WINDOW_DEFAULT_MONTHS, assert_extra_keys_safe, in_window, latest_raw_stamp, months_ago,
    normalize_as_of, parse_stamp, report_group_order, report_title as registry_title,
    source_notes, vendors,
)
# 数值展示精度（三档：价格自适应 / 整表 0–1 用 3 位 / 其余 1 位）
# 真源在 display_fmt.py，与 ui/index.html 的 scoreFormatter 一一对应
from display_fmt import (  # noqa: E402,F401
    fmt_adaptive, fmt_score, fmt_score3, is_price_table, score_formatter, table_all_below_one,
    display_model_name,
)
from model_norm import (  # noqa: E402  （归一化唯一真源）
    BARE_ALIAS_APPROVED, norm_model as _norm_model, register_bare_param_aliases,
    register_date_bases,
)

TZ = timezone(timedelta(hours=8))

# 组的展示顺序与中文标题（来自注册表，禁止在此手写分组）
GROUP_ORDER = report_group_order()

# 跨源对照配对（与 build_ui_data.py 的 CROSS_PAIRS 保持一致）
CROSS_PAIRS = [
    ("official_swe-bench-swe-bench-verified", "llmstats_bench_swe_bench_verified", "SWE-Bench Verified"),
    ("official_scaleai-swe-bench-pro", "llmstats_bench_swe_bench_pro", "SWE-Bench Pro"),
    ("official_swe-bench-swe-bench-multilingual", "llmstats_bench_swe_bench_multilingual", "SWE-Bench Multilingual"),
    ("official_harborframework-terminal-bench-2-1", "llmstats_bench_terminal_bench_2_1", "Terminal-Bench 2.1"),
    ("official_datacurve-deep-swe", "llmstats_bench_deepswe_1_1", "DeepSWE（同族）"),
    ("official_idavidrein-gpqa", "llmstats_bench_gpqa", "GPQA"),
    ("official_tiger-lab-mmlu-pro", "llmstats_bench_mmlu_pro", "MMLU-Pro"),
    ("official_cais-hle", "llmstats_bench_humanity_s_last_exam", "Humanity's Last Exam"),
    ("official_matharena-aime-2026", "llmstats_bench_aime_2026", "AIME 2026"),
    ("official_mmmu-mmmu-pro", "llmstats_bench_mmmu_pro", "MMMU-Pro"),
    ("arena_text_coding", "llmstats_rank_code", "编程能力（偏好 vs 综合，口径不同）"),
    # 2026-11-11 扩充配对的同基准榜
    ("official_hkust-nlp-toolathlon", "llmstats_bench_toolathlon", "Toolathlon（工具编排）"),
    ("official_harborframework-terminal-bench-2-0", "llmstats_bench_terminal_bench_2", "Terminal-Bench 2.0"),
    ("official_likaixin-screenspot-pro", "llmstats_bench_screenspot_pro", "ScreenSpot Pro（GUI 定位）"),
    ("official_openai-gsm8k", "llmstats_bench_gsm8k", "GSM8K"),
]

REQUIRED_TABLE_KEYS = ["category_id", "category_name", "source_name", "source_url", "metric", "rows"]
REQUIRED_ROW_KEYS = ["rank", "model"]


def load_tables() -> tuple[list[dict], list[str], list[dict]]:
    """读 raw/*.json → (tables, warnings, failed_sources)。"""
    tables: list[dict] = []
    warnings: list[str] = []
    failed: list[dict] = []
    short_tables: list[str] = []      # b8：<30 行的小榜聚合用
    alias_records: list[tuple[str, str]] = []

    if not RAW.is_dir():
        return tables, [f"目录不存在: {RAW}"], failed

    for path in sorted(RAW.glob("*.json")):
        try:
            doc = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            warnings.append(f"{path.name}: JSON 解析失败 → {exc}")
            continue
        group = doc.get("group") or path.stem
        if doc.get("degraded"):
            warnings.append(
                f"{path.name}: degraded — {len(doc.get('degraded_tables') or [])} 张表本次未返回，"
                "沿用上次快照（数据可用但非最新）")
        for fs in doc.get("failed_sources") or []:
            failed.append({"group": group, **fs})
        for tbl in doc.get("tables") or []:
            tbl = dict(tbl)
            tbl["_group"] = group
            tbl["_file"] = path.name
            # b7：as_of 统一归一化为 ISO（openvlm `2025/04/16` → `2025-04-16`），
            # 否则斜杠格式永远解析失败、永远进不了任何时间窗口。
            tbl["as_of"] = normalize_as_of(tbl.get("as_of"))
            # 校验
            for k in REQUIRED_TABLE_KEYS:
                if k not in tbl or tbl[k] in (None, ""):
                    warnings.append(f"{path.name}/{tbl.get('category_id')}: 缺字段 {k}")
            rows = tbl.get("rows") or []
            if not rows:
                warnings.append(f"{path.name}/{tbl.get('category_id')}: rows 为空")
            for i, r in enumerate(rows, 1):
                for k in REQUIRED_ROW_KEYS:
                    if r.get(k) in (None, ""):
                        warnings.append(f"{path.name}/{tbl.get('category_id')} 第{i}行: 缺 {k}")
            ranks = [r.get("rank") for r in rows]
            if ranks and ranks != list(range(1, len(ranks) + 1)):
                warnings.append(
                    f"{path.name}/{tbl.get('category_id')}: rank 非 1..N 连续"
                    f"（前5个={ranks[:5]}，共{len(ranks)}行）"
                )
            if len(rows) < 30:
                # b8：不足 30 行是**正常现象**（真实小榜），逐表告警会淹没真问题 → 汇总成一行
                short_tables.append(f"{tbl.get('category_id')}({len(rows)})")
            # 空值分数：排行榜里出现 null 分数说明该行"无名次/无指标"，
            # 若占了相当比例，读者会误以为它被排名 → 必须显式告警。
            # 两种口径（周期#2 定案，build_report:141 处）：
            #  a) 上游结构性缺指标（如 asr_multilingual）：合并榜仅对覆盖全部语言的行给
            #     Average WER，空行保留逐语言真实 WER（extra.wer_by_lang）——非采集丢失、
            #     非解析漏字段，不得静默过滤；
            #  b) 异常缺失：空行且 extra 无逐语言数据，维持「请核对是否应保留」措辞。
            n_null = sum(1 for r in rows if r.get("score") is None)
            if n_null:
                structural = sum(
                    1 for r in rows
                    if r.get("score") is None and (r.get("extra") or {}).get("wer_by_lang")
                )
                if structural and structural == n_null:
                    warnings.append(
                        f"{path.name}/{tbl.get('category_id')}: {n_null}/{len(rows)} 行 score 为空"
                        f"（上游结构性缺指标：合并榜仅对覆盖全部语言的行给 Average WER；"
                        f"空行逐语言真实 WER 见 extra.wer_by_lang，不构成排名，非采集/解析丢失）"
                    )
                elif structural:
                    warnings.append(
                        f"{path.name}/{tbl.get('category_id')}: {n_null}/{len(rows)} 行 score 为空"
                        f"（{structural} 行结构性缺指标，逐语言 WER 见 extra.wer_by_lang，不构成排名；"
                        f"另 {n_null - structural} 行在来源榜单上无指标名次，请核对是否应保留）"
                    )
                else:
                    warnings.append(
                        f"{path.name}/{tbl.get('category_id')}: {n_null}/{len(rows)} 行 score 为空"
                        f"（该行在来源榜单上无指标名次，请核对是否应保留）"
                    )
            tbl["_rows"] = rows
            cid = str(tbl.get("category_id") or "")
            alias_records.extend((str(r.get("model") or "").strip(), cid)
                                 for r in rows if r.get("model"))
            tables.append(tbl)
    if short_tables:
        shown = "、".join(short_tables[:12])
        more = f" 等 {len(short_tables)} 张" if len(short_tables) > 12 else ""
        warnings.append(
            f"共 {len(short_tables)} 张真实小榜不足 30 行（均按全量收录，非截断）：{shown}{more}"
        )
    # 公开面卫生：extra 键名/值命中 secret/DLP 形态即失败（详见 source_registry 的断言）
    assert_extra_keys_safe(tables, "build_report")
    # 归一化：登记「无日期 base」集合，只有 base 存在时日期后缀才算快照可剥
    register_date_bases(r.get("model") for t in tables for r in t["_rows"])
    register_bare_param_aliases(alias_records, approved=BARE_ALIAS_APPROVED)
    return tables, warnings, failed


# ── 数值展示精度：三档规则已抽到 display_fmt.py（build_report / build_routing /
#    build_task_matrix 共用唯一真源，与 ui/index.html 的 scoreFormatter 一一对应）──
#   1. 价格类表 → 自适应；2. 整表分数 ∈ [-1,1] → 3 位小数；3. 其余 → 1 位小数
#   名次/条数/票数/CI/参数/Δ 不走这里；CSV 导出保留 raw 原始精度。

# ── 备注列（extra 的 `k=v`）白名单格式化 ──
# 只处理实测「与 1 位小数主分数并列时明显刺眼」的三个键（QA 实测 4065 行 ≥4 位小数）：
#   variance=23.69068122786196 → 2 位；raw_score=0.7783051 → 3 位；
#   completion_price=0.0784 → 价格自适应档（与价格表主列同口径）。
# 其余键（license / date / url / modalities / verified…）**一律原样**，
# 避免把非数值字段或指标名当数字格式化。
EXTRA_FMT = {
    "variance": lambda v: f"{v:.2f}",
    "raw_score": lambda v: f"{v:.3f}",
    "completion_price": fmt_adaptive,
}


def _extra_val(key: str, val):
    """备注列取值的展示格式：命中白名单的数值键按白名单档，其余原样返回。"""
    f = EXTRA_FMT.get(key)
    if f and isinstance(val, (int, float)) and not isinstance(val, bool):
        return f(val)
    return val


def md_escape(s) -> str:
    return str(s).replace("|", "\\|").replace("\n", " ").strip()


def parse_as_of(v) -> "datetime | None":
    """解析 as_of（各来源格式不一：2026-11-06 / 2025/04/16 / 2026-11-07T… / 2026-11-07）。"""
    if not v:
        return None
    s = str(v).strip().replace("/", "-")
    for fmt in ("%Y-%m-%dT%H:%M:%S", "%Y-%m-%d", "%Y-%m", "%Y"):
        try:
            return datetime.strptime(s[:len(datetime.now().strftime(fmt))], fmt)
        except ValueError:
            continue
    try:
        return datetime.fromisoformat(s)
    except ValueError:
        return None


def freshness_note(as_of, today: "datetime | None" = None) -> str:
    """数据新鲜度：超过 180 天未更新 → 打陈旧标记（机器判定，不靠人工注释）。

    `today` 传构建锚定日（stamp 的日期），保证不拉数据时重复重建逐字节幂等（M4）。
    """
    d = parse_as_of(as_of)
    if d is None:
        return ""
    ref = (today.date() if isinstance(today, datetime) else today) or datetime.now().date()
    age = (ref - d.date()).days
    if age > 180:
        return f"　|　**⚠️ 陈旧**（距今 {age} 天，该榜疑似已停更）"
    return ""


def table_to_markdown(tbl: dict, note_extra_limit: int = 3,
                      today: "datetime | None" = None) -> str:
    rows = tbl["_rows"]
    fmt = score_formatter(tbl)          # 本表的展示精度（价格 / 0–1 表 / 1 位小数）
    out: list[str] = []
    out.append(f"### {tbl.get('category_name') or tbl.get('category_id')}")
    out.append("")
    n_null = sum(1 for r in rows if r.get("score") is None)
    out.append(
        f"- **指标**：{md_escape(tbl.get('metric') or '—')}　|　"
        f"**数据日期**：{md_escape(tbl.get('as_of') or '未标注')}"
        f"{freshness_note(tbl.get('as_of'), today)}　|　"
        f"**来源**：[{md_escape(tbl.get('source_name'))}]({tbl.get('source_url')})"
    )
    if n_null:
        out.append(
            f"- **⚠️ 注意**：本表有 **{n_null}/{len(rows)}** 行在来源榜单上**无指标/无名次**，"
            f"已与有名次的行分开列出（下方第二张表不构成排名）"
        )
    notes = tbl.get("notes")
    if notes:
        out.append(f"- **口径/说明**：{md_escape(notes)}")
    out.append("")

    ranked = [r for r in rows if r.get("score") is not None]
    unranked = [r for r in rows if r.get("score") is None]

    def _extra(r: dict) -> str:
        extra = r.get("extra") or {}
        if isinstance(extra, dict):
            items = list(extra.items())[:note_extra_limit]
            return "；".join(f"{k}={_extra_val(k, v)}" for k, v in items if v not in (None, ""))
        return str(extra)

    out.append("| # | 模型 | 机构 | 分数 | 备注 |")
    out.append("|---:|---|---|---:|---|")
    # 报告只展示前 MD_DISPLAY_N 行（抓取层已放开成全量 raw）；完整数据见 csv/ 与界面
    show = ranked[:MD_DISPLAY_N]
    for r in show:
        out.append(
            f"| {r.get('rank')} | {md_escape(display_model_name(r.get('model'), r.get('organization')))} | "
            f"{md_escape(r.get('organization') or '—')} | {fmt(r.get('score'))} | "
            f"{md_escape(_extra(r) or '—')} |"
        )
    if len(ranked) > len(show):
        out.append(f"| … | *（本榜共 {len(ranked)} 个有名次模型，报告只列前 {MD_DISPLAY_N}；"
                   f"完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |")
    out.append("")

    if unranked:
        out.append(
            f"**以下 {len(unranked)} 行在来源榜单上无均值/无名次**"
            f"（仅按来源的覆盖度等次序列出，**不构成排名**，请勿当作第 {len(ranked)+1} 名之后的名次）："
        )
        out.append("")
        out.append("| 模型 | 机构 | 分数 | 备注 |")
        out.append("|---|---|---|---|")
        for r in unranked:
            out.append(
                f"| {md_escape(display_model_name(r.get('model'), r.get('organization')))} | "
                f"{md_escape(r.get('organization') or '—')} | — | "
                f"{md_escape(_extra(r) or '—')} |"
            )
        out.append("")
    return "\n".join(out)


def build_source_overview(tables: list[dict]) -> str:
    """按来源聚合：来源 → 表数/条数/数据日期范围。数据驱动，不写死。"""
    agg: dict[tuple, dict] = {}
    for t in tables:
        key = (t.get("source_name"), t.get("source_url"))
        d = agg.setdefault(key, {"n_tables": 0, "n_rows": 0, "dates": set()})
        d["n_tables"] += 1
        d["n_rows"] += len(t["_rows"])
        if t.get("as_of"):
            d["dates"].add(str(t["as_of"]))
    out = ["## 数据源总览", "", "| 来源 | 表数 | 条目数 | 数据日期 | 链接 |", "|---|---:|---:|---|---|"]
    for (name, url), d in sorted(agg.items(), key=lambda kv: -kv[1]["n_rows"]):
        dates = sorted(d["dates"])
        span = "—" if not dates else (dates[0] if len(dates) == 1 else f"{dates[0]} ~ {dates[-1]}")
        out.append(f"| {md_escape(name)} | {d['n_tables']} | {d['n_rows']} | {span} | {url} |")
    out.append("")
    return "\n".join(out)


METHODOLOGY = """## 口径与可比性（重要）

不同榜单之间**不能横向比较**，原因如下（均来自各榜单官方说明）：

- **LMArena 系列（text / vision / webdev / search / document / 图像视频生成）**：指标为 Arena Score（投票对战胜率拟合值），
  2024-01-09 起由 Elo 改为 Bradley-Terry 模型；2025-05-16 起 text/vision 默认启用风格控制（style control）；
  2025-07-23 起加入频次重加权；Search 与 Webdev 分榜分别自 2025-08-07、2025-11-12 起有数据。
  因此 **`text` 与 `text_style_control` 是两条口径不同的榜**，本报告分别列出，请勿混看。
- **LMArena Agent Arena（agent 系列）**：改用 **IPS 分数（τ̂）** 而非 Bradley-Terry，并给出 95% 置信区间与观测数，
  与上面的 Arena Score **不同量纲**；Agent Arena 数据自 2026-06-04 起。
- **代码类榜（SWE-rebench / SWE-Arena / terminal-bench / BigCodeBench 等）**：指标为任务解决率、pass@1 或 Elo，
  评测集与运行环境（是否给 agent 脚手架、是否联网）各不相同，分数不可跨榜比较。
- **语音 ASR**：指标为 WER（越低越好）；**语音 TTS** 与 **MTEB 嵌入**、**VBench 视频**、**目标检测** 等各用自身主指标。
- **停更榜单**：HF 上仍有部分 2024–2025 年停更的榜（如旧版 Open LLM Leaderboard 结果集已失效）。
  本报告对每个来源都标注「数据日期」，凡明显滞后的会在对应表下注明，请按需取舍。
- **HF 官方基准榜（第〇组）的口径**：数据来自各模型仓库**自报**的 `.eval_results` 评估文件，
  由 HF 自动聚合，**未经第三方审计**（条目级 `verified` 标志与评估协议摘录见 extra）。
  自报榜覆盖广（含最新模型）但可能有选择性提交；第三方独立实测（如第三组 Red Hat 榜）可信度更高
  但覆盖少。**两者名次可能不一致**（如 SWE-bench Verified：自报榜第一 Ornith-1.5-397B 86%，
  而红帽独立实测第一 Qwen3.8-27B 94%），引用时请注意口径。

"""


# 速览：每个能力维度挑一张代表榜，展示前三名（数值直取该表 rows，不做任何加工）
HEADLINES: list[tuple[str, str]] = [
    ("arena_text_overall", "文本对话 · 综合"),
    ("arena_text_style_control_overall", "文本对话 · 综合（风格控制）"),
    ("arena_text_coding", "文本 · 编程"),
    ("arena_text_math", "文本 · 数学"),
    ("arena_text_chinese", "文本 · 中文"),
    ("arena_text_hard_prompts", "文本 · 难题(Hard Prompts)"),
    ("arena_text_instruction_following", "文本 · 指令遵循"),
    ("arena_text_multi_turn", "文本 · 多轮对话"),
    ("arena_agent", "Agent 能力（IPS 分）"),
    ("arena_search_overall", "搜索/联网"),
    ("arena_document_overall", "文档处理"),
    ("arena_webdev_overall", "网页开发"),
    ("arena_vision_overall", "视觉理解 · 综合"),
    ("arena_vision_ocr", "视觉 · OCR"),
    ("arena_image_edit_overall", "图像编辑"),
    ("arena_text_to_image_overall", "文生图"),
    ("arena_text_to_video_overall", "文生视频"),
    ("arena_image_to_video_overall", "图生视频"),
    ("asr_en_main", "语音识别（英文主榜，WER 越低越好）"),
    ("tts_en_main", "语音合成"),
    ("mteb_eng_mean", "文本嵌入（MTEB 英文均值）"),
    ("mteb_retrieval_mean", "文本检索（MTEB Retrieval）"),
    ("rh_swe_bench_verified", "代码 · SWE-Bench Verified"),
    ("swe_arena_agent", "代码 · SWE-Arena Agent"),
    ("vbench_t2v_total", "视频生成质量（VBench T2V）"),
    ("tabarena_elo", "表格 ML（TabArena）"),
    ("opennli_overall", "自然语言推理（NLI）"),
    # LLM Stats 第二数据源（跨榜综合 / 补 HF 缺口）
    ("llmstats_rank_code", "LLM Stats 综合 · 代码与软件工程"),
    ("llmstats_rank_math", "LLM Stats 综合 · 数学"),
    ("llmstats_rank_reasoning", "LLM Stats 综合 · 推理"),
    ("llmstats_rank_agents", "LLM Stats 综合 · Agent"),
    ("llmstats_bench_bfcl_v4", "LLM Stats · BFCL v4（函数调用，补 HF 缺口）"),
    ("llmstats_bench_tau3_banking", "LLM Stats · tau3-bench 金融工具调用"),
    ("llmstats_bench_finance_agent_v2", "LLM Stats · Finance Agent v2（金融 Agent）"),
    ("llmstats_bench_browsecomp", "LLM Stats · BrowseComp（联网检索客观分）"),
    ("llmstats_bench_ifeval", "LLM Stats · IFEval（指令遵循客观分）"),
    ("llmstats_bench_osworld_verified", "LLM Stats · OSWorld（GUI Agent）"),
    # OpenRouter 第三数据源（第三方口径聚合；价格表是「越低越好」，不适合放速览前三）
    ("openrouter_aa_intelligence", "OpenRouter 聚合 · Artificial Analysis 智能指数"),
]


def build_headlines(tables: list[dict]) -> str:
    by_id = {t.get("category_id"): t for t in tables}
    out = ["## 核心结论速览（各能力维度前三名）", "",
           "> 每行对应一张榜单，**分数口径各不相同，行与行之间不可比较**；完整 Top 30 见下文各章节。", "",
           "| 能力维度 | 第 1 名 | 第 2 名 | 第 3 名 | 数据日期 |", "|---|---|---|---|---|"]
    used = 0
    for cid, label in HEADLINES:
        t = by_id.get(cid)
        if not t or not t["_rows"]:
            out.append(f"| {label} | — | — | — | 未收录 |")
            continue
        used += 1
        fmt = score_formatter(t)
        cells = []
        for r in t["_rows"][:3]:
            cells.append(f"{md_escape(r.get('model'))} ({fmt(r.get('score'))})")
        while len(cells) < 3:
            cells.append("—")
        out.append(f"| {label} | " + " | ".join(cells) + f" | {t.get('as_of') or '—'} |")
    out.append("")
    out.append(f"（速览覆盖 {used}/{len(HEADLINES)} 个维度；未收录的维度见「附录 A」或下文各章节。）")
    out.append("")
    return "\n".join(out)


def _spearman(xs: list[float], ys: list[float]):
    n = len(xs)
    if n < 3:
        return None

    def ranks(vals):
        order = sorted(range(n), key=lambda i: vals[i])
        rk = [0.0] * n
        i = 0
        while i < n:
            j = i
            while j + 1 < n and vals[order[j + 1]] == vals[order[i]]:
                j += 1
            avg = (i + j) / 2 + 1
            for k in range(i, j + 1):
                rk[order[k]] = avg
            i = j + 1
        return rk

    rx, ry = ranks(xs), ranks(ys)
    mx, my = sum(rx) / n, sum(ry) / n
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    dx = sum((a - mx) ** 2 for a in rx) ** 0.5
    dy = sum((b - my) ** 2 for b in ry) ** 0.5
    if dx == 0 or dy == 0:
        return None
    return round(num / (dx * dy), 3)



def _multisource_coverage(tables: list[dict]) -> dict:
    """三源模型覆盖度（归一化口径与 build_ui_data._norm_model 一致）。"""
    fam = lambda cid: ("openrouter" if str(cid).startswith("openrouter_") else  # noqa: E731
                       "llmstats" if str(cid).startswith("llmstats_") else "hf")
    sets: dict[str, set] = {"hf": set(), "llmstats": set(), "openrouter": set()}
    slugs: set[str] = set()
    for t in tables:
        f = fam(t.get("category_id"))
        for r in t["_rows"]:
            m = r.get("model")
            if not m:
                continue
            sets[f].add(_norm_model(m))
            if f == "openrouter":
                slugs.add(str(m))
    hf, ls, orr = sets["hf"], sets["llmstats"], sets["openrouter"]
    return {
        "hf": len(hf), "ls": len(ls), "or": len(orr), "or_slugs": len(slugs),
        "hf_ls": len(hf & ls), "hf_or": len(hf & orr), "ls_or": len(ls & orr),
        "all_three": len(hf & ls & orr),
    }


def build_crosssource(tables: list[dict], all_tables: list[dict] | None = None) -> str:
    """多源对照章节：同一基准下 HF 与 LLM Stats 的模型名次是否一致（B 区同基准配对）。"""
    by_id = {t.get("category_id"): t for t in tables}
    rows_md = []
    detail_md = []
    for hf_id, ls_id, label in CROSS_PAIRS:
        h, l = by_id.get(hf_id), by_id.get(ls_id)
        if not h or not l:
            continue
        hmap = {_norm_model(r.get("model")): r for r in h["_rows"] if r.get("rank")}
        lmap = {_norm_model(r.get("model")): r for r in l["_rows"] if r.get("rank")}
        matched = []
        for k in hmap.keys() & lmap.keys():
            hr, lr = hmap[k], lmap[k]
            matched.append((hr, lr))
        matched.sort(key=lambda x: x[0]["rank"])
        rho = _spearman([a["rank"] for a, _ in matched], [b["rank"] for _, b in matched])
        rows_md.append(
            f"| {label} | {len(hmap)} | {len(lmap)} | {len(matched)} | "
            f"{'—' if rho is None else f'{rho:.3f}'} | {h.get('as_of') or '—'} / {l.get('as_of') or '—'} |"
        )
        if matched:
            hf_fmt, ls_fmt = score_formatter(h), score_formatter(l)
            lines = [f"### {label}", "",
                     f"- HF 榜：{h.get('category_name')}（{len(hmap)} 个模型，{h.get('as_of') or '—'}）",
                     f"- LLM Stats 榜：{l.get('category_name')}（{len(lmap)} 个模型，{l.get('as_of') or '—'}）",
                     f"- 共同模型：{len(matched)} 个；Spearman ρ = "
                     f"{'—' if rho is None else f'{rho:.3f}'}", "",
                     "| 模型 | HF 名次 | HF 分数 | LLM Stats 名次 | LLM Stats 分数 | Δ名次 |",
                     "|---|---:|---:|---:|---:|---:|"]
            for hr, lr in matched:
                lines.append(
                    f"| {md_escape(hr.get('model'))} | {hr['rank']} | {hf_fmt(hr.get('score'))} | "
                    f"{lr['rank']} | {ls_fmt(lr.get('score'))} | {hr['rank'] - lr['rank']:+d} |"
                )
            lines.append("")
            detail_md.append("\n".join(lines))

    if not rows_md:
        return ""
    # 覆盖度用**全量**表（与界面 多源对照 页同口径）；配对表仍受时间窗口约束
    cov = _multisource_coverage(all_tables if all_tables is not None else tables)
    out = ["## 多源对照：Hugging Face × LLM Stats × OpenRouter", "",
           f"> **三源覆盖度（全量口径，不受上方时间窗口约束）**："
           f"HF **{cov['hf']}** 个模型 / LLM Stats **{cov['ls']}** 个 / "
           f"OpenRouter **{cov['or']}** 个模型（{cov['or_slugs']} 条目录条目）。"
           f"两源共有 HF∩LS **{cov['hf_ls']}**、HF∩OR **{cov['hf_or']}**、LS∩OR **{cov['ls_or']}**、"
           f"三源共同 **{cov['all_three']}** 个。",
           ">",
           "> **本章只对「同一基准」的 HF × LLM Stats 配对计算 ρ**（下表 15 组）。"
           "OpenRouter 侧是 Artificial Analysis 三指数 + Design Arena + 价格目录，"
           "与 HF 侧没有同一基准可配对——跨基准算 ρ 属伪结论，故不纳入；"
           "跨源并列属性见界面「多源对照」页（同一模型在三源的表现并列展示，不合成排名）。"
           "**模型名匹配是启发式归一化，未匹配 ≠ 该源没有该模型。**", "",
           "> 两个独立数据源在同一基准上的名次一致性。**ρ 越接近 1 越一致**；"
           "ρ 低通常来自口径不同（人类偏好 vs 跨榜综合）或版本差异，不代表谁错。",
           "> 模型名按「去 owner 前缀 / 去括号 / 忽略大小写与符号」归一化后匹配。", ""]

    out += ["| 对照基准 | HF 模型数 | LLM Stats 模型数 | 共同模型 | Spearman ρ | 数据日期（HF / LS） |",
            "|---|---:|---:|---:|---:|---|"]
    out.extend(rows_md)
    out.append("")
    out.extend(detail_md)
    return "\n".join(out)


def _group_title(gid: str, default: str, tables: list[dict]) -> str:
    """分组章节标题 —— 交给注册表按 raw/ 实况生成（M2 根治法：不再手写「N 张表」）。"""
    return registry_title(gid, tables)


CN_COUNT = {1: "单", 2: "双", 3: "三", 4: "四", 5: "五"}


def build_report(tables: list[dict], failed: list[dict], warnings: list[str],
                 stamp: datetime | None = None, window_months: int = WINDOW_DEFAULT_MONTHS) -> str:
    now = (stamp or latest_raw_stamp() or datetime.now(TZ)).astimezone(TZ)
    today = now.date()

    # ── 时间窗口（ADR-002）：表级 as_of；窗口外的表**不删除**，进附录 ──
    cutoff = months_ago(today, window_months) if window_months else None
    in_win = [t for t in tables if in_window(t.get("as_of"), cutoff)]
    out_win = [t for t in tables if not in_window(t.get("as_of"), cutoff)]
    all_tables, all_rows = len(tables), sum(len(t["_rows"]) for t in tables)

    by_group: dict[str, list[dict]] = {}
    for t in in_win:
        by_group.setdefault(t["_group"], []).append(t)

    total_tables = len(in_win)
    total_rows = sum(len(t["_rows"]) for t in in_win)

    # 数据源名称与数量按 raw/ 实况生成：加源后标题自动从「双数据源」变「三数据源」
    vs = vendors(by_group.keys())
    src_suffix = f"{CN_COUNT.get(len(vs), str(len(vs)))}数据源"
    win_txt = ("全部数据（不过滤）" if cutoff is None
               else f"最近 {window_months} 个月（截止 {cutoff.isoformat()}）")

    out: list[str] = []
    out.append(f"# 大模型能力分类排行榜（Top 30）· {' + '.join(vs)} {src_suffix}")
    out.append("")
    out.append(f"> 汇总生成时间：**{now.strftime('%Y-%m-%d %H:%M')}（UTC+8）**　|　"
               f"共 **{total_tables}** 张榜单、**{total_rows}** 条模型条目")
    out.append(f"> **有效数据基础：{win_txt}**　|　"
               f"全量库 **{all_tables}** 张 / **{all_rows}** 条；窗口外 **{len(out_win)}** 张"
               f"（见附录 C，未删除、可切「全部」找回）")
    out.append("")
    out.append("## 说明（必读）")
    out.append("")
    notes = source_notes(by_group.keys())
    circled = "①②③④⑤⑥⑦⑧⑨"
    src_desc = "".join(f"{circled[i] if i < len(circled) else '(' + str(i + 1) + ')'} {v}：{note}；"
                       for i, (v, note) in enumerate(notes)).rstrip("；")
    out.append(
        f"1. **数据来自 {len(notes)} 个独立数据源**：{src_desc}。"
        "各源口径独立，可互相交叉验证（见「多源对照」章节）。"
    )
    out.append(
        "2. **排名一律采用榜单自身的 rank/行序**，未按分数自行重排；不同榜单之间**不可横向比较**"
        "（指标口径、评测集、时间点都不同）。"
    )
    out.append(
        "3. **分数列统一展示精度**（按表判定，与 UI 完全一致）：默认 **1 位小数**；"
        "**价格类表**用自适应小数（USD/1M 可低到 `0.006`，固定 1 位会把低价截成 `0.0`）；"
        "**整表分数都落在 0–1 的表**用 **3 位小数**（如 Agent IPS 分 `0.191`，用 1 位会压成一片相同数字、看不出差别）。"
        "名次 / 条数 / 票数 / CI / 参数 / 相对 Δ 仍为整数或原语义；"
        "**未做任何单位换算**，完整原始精度见 `csv/` 导出。`—` 表示来源未提供该字段。"
    )
    out.append(
        "4. **以下为已明示的精度例外**（其余一律 1 位）："
        f"① **Spearman ρ** 保留 3 位（统计量，1 位会失真）；"
        "② **备注列**只按白名单格式化三个键 —— `variance` 2 位、`raw_score` 3 位、"
        "`completion_price` 价格自适应档，其余键（license / date / url / modalities 等）**原样不动**，"
        "避免把非数值字段当数字处理。"
    )
    out.append(
        "4. 每类榜单取前 30 名；**原始榜单不足 30 个模型的**，全量收录并在该表「口径/说明」中写明实际数量。"
    )
    out.append(
        "5. 部分榜单已停更（HF 上仍可访问但不再更新），其「数据日期」即为最后更新日，请谨慎引用。"
    )
    out.append(
        f"6. **时间窗口（有效数据基础）**：本报告按**表级 `as_of`** 只呈现{win_txt}内更新过的榜单；"
        f"窗口外的 {len(out_win)} 张表不参与任何统计与排序，但**未被删除**——逐张列在附录 C，"
        "用 `--window-months 0`（或 `all`）可生成全量口径报告。窗口是派生视图，raw/ 与 csv/ 始终全量。"
    )
    out.append("")

    out.append(build_source_overview(in_win))
    out.append(METHODOLOGY)
    out.append(build_headlines(in_win))
    cross = build_crosssource(in_win, all_tables=tables)
    if cross:
        out.append(cross)

    # 目录
    out.append("## 目录")
    out.append("")
    for gid, title in GROUP_ORDER:
        tbls = by_group.get(gid) or []
        if not tbls:
            continue
        title = _group_title(gid, title, tbls)
        anchor = title.replace(" ", "-")
        out.append(f"- **{title}**（{len(tbls)} 张表）")
        for t in tbls:
            name = t.get("category_name") or t.get("category_id")
            out.append(f"  - {name}（{len(t['_rows'])} 条）")
    missing = [gid for gid, _ in GROUP_ORDER if gid not in by_group]
    if missing:
        out.append(f"- ⚠️ 未交付分组：{', '.join(missing)}")
    out.append("")

    for gid, title in GROUP_ORDER:
        tbls = by_group.get(gid)
        if not tbls:
            continue
        title = _group_title(gid, title, tbls)
        out.append(f"## {title}")
        out.append("")
        for t in tbls:
            out.append(table_to_markdown(t, today=now))
            out.append("---")
            out.append("")

    # 未收录来源
    if failed:
        out.append("## 附录 A：未能取数的来源")
        out.append("")
        out.append("| 分组 | 来源 | 链接 | 原因 |")
        out.append("|---|---|---|---|")
        for f in failed:
            out.append(
                f"| {md_escape(f.get('group'))} | {md_escape(f.get('name'))} | "
                f"{f.get('url') or '—'} | {md_escape(f.get('reason'))} |"
            )
        out.append("")

    # 窗口外榜单（ADR-002：不删除、逐张列出）
    if out_win:
        out.append(f"## 附录 C：窗口外榜单（{len(out_win)} 张，未删除）")
        out.append("")
        out.append(f"> 当前窗口：{win_txt}。以下表的 `as_of` 早于窗口起点（或无日期/不可解析），"
                   "已从正文、统计与对照中移出；用 `--window-months 0` 可查看全量。")
        out.append("")
        out.append("| 分组 | category_id | 榜单名 | 数据日期 | 行数 |")
        out.append("|---|---|---|---:|---:|")
        for t in sorted(out_win, key=lambda x: (x["_group"], str(x.get("as_of") or ""))):
            out.append(
                f"| {md_escape(t['_group'])} | `{md_escape(t.get('category_id'))}` | "
                f"{md_escape(t.get('category_name'))} | {t.get('as_of') or '—（无日期）'} | "
                f"{len(t['_rows'])} |"
            )
        out.append("")

    # 数据质量
    if warnings:
        out.append("## 附录 B：数据校验告警（原样保留，未修正）")
        out.append("")
        for w in warnings:
            out.append(f"- {w}")
        out.append("")

    return "\n".join(out)


def write_csvs(tables: list[dict]) -> int:
    CSV_DIR.mkdir(parents=True, exist_ok=True)
    n = 0
    combined = CSV_DIR / "all-rankings.csv"
    with combined.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(
            ["group", "category_id", "category_name", "rank", "model", "organization",
             "score", "metric", "source_name", "source_url", "as_of", "notes"]
        )
        for t in tables:
            for r in t["_rows"]:
                w.writerow([
                    t["_group"], t.get("category_id"), t.get("category_name"), r.get("rank"),
                    r.get("model"), r.get("organization"), r.get("score"), t.get("metric"),
                    t.get("source_name"), t.get("source_url"), t.get("as_of"), t.get("notes"),
                ])
        n += 1
    for t in tables:
        cid = str(t.get("category_id") or "unnamed")
        safe = "".join(c if (c.isalnum() or c in "-_") else "_" for c in cid)
        path = CSV_DIR / f"{t['_group']}__{safe}.csv"
        with path.open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["rank", "model", "organization", "score", "extra"])
            for r in t["_rows"]:
                w.writerow([
                    r.get("rank"), r.get("model"), r.get("organization"), r.get("score"),
                    json.dumps(r.get("extra") or {}, ensure_ascii=False),
                ])
        n += 1
    return n


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="只校验，不写文件")
    ap.add_argument("--stamp", default=None,
                    help="汇总时间戳（ISO）；默认取 raw/ 里最新的 generated_at（M4：不拉数据则不推进）")
    ap.add_argument("--window-months", default=str(WINDOW_DEFAULT_MONTHS),
                    help=f"有效数据基础窗口（月，默认 {WINDOW_DEFAULT_MONTHS}；0 或 all = 全部）")
    a = ap.parse_args(argv)

    ws = str(a.window_months).strip().lower()
    if ws in ("all", "0", ""):
        window_months = 0
    else:
        try:
            window_months = int(ws)
        except ValueError:
            print(f"错误：--window-months 需要整数或 all（收到 {a.window_months!r}）", file=sys.stderr)
            return 2
        if window_months < 0:
            print("错误：--window-months 不能为负", file=sys.stderr)
            return 2

    stamp = parse_stamp(a.stamp) if a.stamp else latest_raw_stamp()
    if a.stamp and stamp is None:
        print(f"错误：--stamp 无法解析（{a.stamp}）", file=sys.stderr)
        return 2

    tables, warnings, failed = load_tables()
    print(f"读到 {len(tables)} 张表 / {sum(len(t['_rows']) for t in tables)} 条记录；"
          f"告警 {len(warnings)} 条；未取数来源 {len(failed)} 个")
    for w in warnings:
        print("  ! " + w)
    if a.check:
        return 0
    REPORT.write_text(build_report(tables, failed, warnings, stamp, window_months),
                      encoding="utf-8")
    n = write_csvs(tables)
    print(f"已写 {REPORT}")
    print(f"已写 {n} 个 CSV（位于 {CSV_DIR}）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
