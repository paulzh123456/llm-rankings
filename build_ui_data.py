# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""把 raw/*.json 汇总成可视化界面用的 ui/data.js（+ ui/data.json）。

数据源（2026-11-11 起为三源，分组清单见 `source_registry.py`，此处不再手写）：
  * Hugging Face（6 组：official-bench / arena-text / arena-media / code-bench /
    audio-bench / misc-bench）
  * LLM Stats（llm-stats 组：跨榜 TrueSkill 综合榜 + 单基准实测榜）
  * OpenRouter（openrouter 组：价格目录 + Artificial Analysis 三指数 + Design Arena 各榜）
  * `crosssource` 块给出前两源在同一基准上的模型名次对照与秩相关（Spearman）；
    OpenRouter 首期不进对照（ADR-001 §4），其覆盖面单列在 coverage.or_models。

设计原则：
  * 界面上的每个数字都直接来自 raw/*.json，脚本不做人工转录。
  * 五大任务 Top10 与 37 场景派工表由本脚本**程序化重算**（方法见 TASK_DEFS），
    因此数据更新后这两份榜单自动跟着变，不需要手工维护 Markdown。
  * 输出为 window.__LLM_DATA__ = {...}，供 ui/index.html 以 <script> 方式加载，
    这样 file:// 直接双击打开也能用（不受 fetch 的 CORS 限制）。

时间戳（审计 M4）：不给 `--stamp` 时用 raw/ 里最新的 generated_at，因此不拉数据时
重复重建 data.js 是逐字节幂等的。

用法：
  uv run build_ui_data.py
  uv run build_ui_data.py --stamp 2026-11-11T18:00:00+08:00
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAW = HERE / "raw"
UI = HERE / "ui"
OUT_JS = UI / "data.js"
OUT_JSON = UI / "data.json"

if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
from source_registry import (  # noqa: E402
    extra_keep as registry_extra_keep, latest_raw_stamp, parse_stamp,
    ui_group_order,
)

TZ = timezone(timedelta(hours=8))

# 分组顺序/标题/短名与 extra 白名单来自注册表（唯一真源，ADR-001 §3.1）
GROUP_ORDER = ui_group_order()

# 各组 extra 白名单（其余字段不进 UI，减小 data.js 体积）
EXTRA_KEEP = registry_extra_keep()

# ── 跨源对照配对：HF 榜 ↔ LLM Stats 榜（同基准/同能力域）────────────────────
# (HF board id, LLM Stats table id, 对照说明)
CROSS_PAIRS = [
    ("official_swe-bench-swe-bench-verified", "llmstats_bench_swe_bench_verified",
     "SWE-Bench Verified（同基准，双源口径对比）"),
    ("official_scaleai-swe-bench-pro", "llmstats_bench_swe_bench_pro",
     "SWE-Bench Pro（同基准）"),
    ("official_swe-bench-swe-bench-multilingual", "llmstats_bench_swe_bench_multilingual",
     "SWE-Bench Multilingual（同基准）"),
    ("official_harborframework-terminal-bench-2-1", "llmstats_bench_terminal_bench_2_1",
     "Terminal-Bench 2.1（同基准）"),
    ("official_datacurve-deep-swe", "llmstats_bench_deepswe_1_1",
     "DeepSWE 同族（版本略有差异）"),
    ("official_idavidrein-gpqa", "llmstats_bench_gpqa",
     "GPQA（同基准）"),
    ("official_tiger-lab-mmlu-pro", "llmstats_bench_mmlu_pro",
     "MMLU-Pro（同基准）"),
    ("official_cais-hle", "llmstats_bench_humanity_s_last_exam",
     "Humanity's Last Exam（同基准）"),
    ("official_matharena-aime-2026", "llmstats_bench_aime_2026",
     "AIME 2026（同赛事）"),
    ("official_mmmu-mmmu-pro", "llmstats_bench_mmmu_pro",
     "MMMU-Pro（同基准）"),
    ("arena_text_coding", "llmstats_rank_code",
     "编程能力：HF 人类偏好 vs LLM Stats 跨榜综合（口径不同，看方向一致性）"),
    # 2026-11-11 扩充：同基准可交叉验证的 4 组
    ("official_hkust-nlp-toolathlon", "llmstats_bench_toolathlon",
     "Toolathlon（工具编排，同基准）"),
    ("official_harborframework-terminal-bench-2-0", "llmstats_bench_terminal_bench_2",
     "Terminal-Bench 2.0（同基准）"),
    ("official_likaixin-screenspot-pro", "llmstats_bench_screenspot_pro",
     "ScreenSpot Pro（GUI 定位，同基准）"),
    ("official_openai-gsm8k", "llmstats_bench_gsm8k",
     "GSM8K（同基准）"),
]


def _norm_model(name) -> str:
    """模型名归一化：去 owner 前缀 / 括号 / 非字母数字，用于跨源匹配。"""
    import re as _re
    s = str(name or "").strip().lower()
    if "/" in s:
        s = s.rsplit("/", 1)[-1]
    s = _re.sub(r"\(.*?\)", "", s)
    return _re.sub(r"[^a-z0-9]+", "", s)


def _spearman(xs: list[float], ys: list[float]) -> float | None:
    """秩相关系数（同序比较用；样本 <3 或方差为 0 时返回 None）。"""
    n = len(xs)
    if n < 3:
        return None

    def ranks(vals: list[float]) -> list[float]:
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


def build_crosssource(by_id: dict[str, dict]) -> dict:
    """双源对照：同基准/同能力域下，同一模型在两个数据源的名次差与秩相关。"""
    pairs = []
    all_models: dict[str, dict] = {}
    for hf_id, ls_id, label in CROSS_PAIRS:
        h, l = by_id.get(hf_id), by_id.get(ls_id)
        if not h or not l:
            pairs.append({"label": label, "hf": hf_id, "ls": ls_id, "ok": False,
                          "n_matched": 0, "matched": []})
            continue
        hmap = {_norm_model(r["m"]): r for r in h["rows"] if r.get("m")}
        lmap = {_norm_model(r["m"]): r for r in l["rows"] if r.get("m")}
        matched = []
        for k in hmap.keys() & lmap.keys():
            hr, lr = hmap[k], lmap[k]
            if hr.get("r") is None or lr.get("r") is None:
                continue
            matched.append({
                "model": hr["m"],
                "org": hr.get("o") or lr.get("o"),
                "hf_rank": hr["r"], "hf_score": hr.get("s"),
                "ls_rank": lr["r"], "ls_score": lr.get("s"),
                "delta": hr["r"] - lr["r"],
            })
            for key in (k,):
                m = all_models.setdefault(key, {"model": hr["m"], "org": hr.get("o"),
                                                "hf_boards": 0, "ls_tables": 0})
                m["hf_boards"] += 1
        matched.sort(key=lambda x: (abs(x["delta"]), x["model"]))
        rho = _spearman([m["hf_rank"] for m in matched], [m["ls_rank"] for m in matched])
        pairs.append({
            "label": label, "hf": hf_id, "ls": ls_id, "ok": True,
            "hf_name": h["name"], "ls_name": l["name"],
            "hf_as_of": h["as_of"], "ls_as_of": l["as_of"],
            "n_hf": len(hmap), "n_ls": len(lmap), "n_matched": len(matched),
            "spearman": rho, "matched": matched,
        })
    # 覆盖度：两个数据源各自有多少模型（openrouter 首期不进对照，单列不混入 HF 桶）
    def _is_openrouter(tid) -> bool:
        return str(tid).startswith("openrouter_")

    hf_models = {_norm_model(r["m"]) for t in by_id.values()
                 if not str(t["id"]).startswith("llmstats_") and not _is_openrouter(t["id"])
                 for r in t["rows"]}
    ls_models = {_norm_model(r["m"]) for t in by_id.values()
                 if str(t["id"]).startswith("llmstats_") for r in t["rows"]}
    or_models = {_norm_model(r["m"]) for t in by_id.values()
                 if _is_openrouter(t["id"]) for r in t["rows"]}
    return {
        "pairs": pairs,
        "note": ("OpenRouter 第三数据源首期不纳入本对照（ADR-001 §4）：其 Artificial "
                 "Analysis / Design Arena 属另一套第三方口径，与 HF 侧无「同一基准」可配对；"
                 "其覆盖率见 coverage.or_models。"),
        "coverage": {
            "hf_models": len(hf_models),
            "ls_models": len(ls_models),
            "both": len(hf_models & ls_models),
            "hf_only": len(hf_models - ls_models),
            "ls_only": len(ls_models - hf_models),
            "or_models": len(or_models),
        },
    }

# 五大任务定义（板块 category_id 与原始《五大任务Top10.md》完全一致）
TASK_DEFS = [
    {
        "id": "resume-en",
        "title": "写英文简历（正式英文写作 + 严格遵循格式要求）",
        "caliber": "偏好口径（LMArena 英文切片；无简历类客观榜）",
        "boards": [
            ("arena_text_english", "text_english"),
            ("arena_text_style_control_english", "text_style_control_english"),
            ("arena_text_factuality_english", "text_factuality_english"),
            ("arena_text_instruction_following", "text_instruction_following"),
        ],
        "extras": [
            ("英文主切片 前三", "arena_text_english"),
        ],
    },
    {
        "id": "report-zh",
        "title": "写中文报告（中文长文写作 + 事实性）",
        "caliber": "偏好口径（LMArena 中文切片 + 长查询；无中文写作客观榜）",
        "boards": [
            ("arena_text_chinese", "text_chinese"),
            ("arena_text_style_control_chinese", "text_style_control_chinese"),
            ("arena_text_factuality_chinese", "text_factuality_chinese"),
            ("arena_text_longer_query", "text_longer_query"),
        ],
        "extras": [
            ("中文主切片 前三", "arena_text_chinese"),
        ],
    },
    {
        "id": "research-collect",
        "title": "全网搜集资料并整理为结构化数据",
        "caliber": "客观为主（抽取/工具编排官方榜）+ 搜索偏好补充",
        "boards": [
            ("official_llamaindex-extractbench", "llamaindex-extractbench"),
            ("official_hkust-nlp-toolathlon", "hkust-nlp-toolathlon"),
            ("official_paddlepaddle-real5-omnidocbench", "paddlepaddle-real5-omnidocbench"),
        ],
        "extras": [
            ("Search Arena 偏好 前三", "arena_search_overall"),
            ("Search 事实性偏好 前三", "arena_search_factuality_overall"),
            ("Agent 真实会话 IPS 前三", "arena_agent"),
        ],
    },
    {
        "id": "quant-finance",
        "title": "金融数据建模与量化分析",
        "caliber": "客观为主（数学竞赛 + 决策校准 + 代码）+ 金融行业偏好切片补充",
        "boards": [
            ("official_matharena-aime-2026", "matharena-aime-2026"),
            ("official_matharena-hmmt-feb-2026", "matharena-hmmt-feb-2026"),
            ("official_localllama-typed-decisions", "localllama-typed-decisions"),
            ("official_swe-bench-swe-bench-verified", "swe-bench-swe-bench-verified"),
        ],
        "extras": [
            ("行业·商业/金融偏好切片 前三",
             "arena_text_industry_business_and_management_and_financial_operations"),
            ("综合知识 MMLU-Pro 前三", "official_tiger-lab-mmlu-pro"),
        ],
    },
    {
        "id": "long-horizon",
        "title": "长程任务的协调编排",
        "caliber": "客观为主（长程/终端/Agent 官方榜族）+ 真实会话 IPS 补充",
        "boards": [
            ("official_intelligencelab-long-horizon-terminal-bench",
             "intelligencelab-long-horizon-terminal-bench"),
            ("official_mercor-apex-agents", "mercor-apex-agents"),
            ("official_agents-last-exam-agents-last-exam", "agents-last-exam-agents-last-exam"),
            ("official_harborframework-terminal-bench-2-1", "harborframework-terminal-bench-2-1"),
            ("official_internlm-wildclawbench", "internlm-wildclawbench"),
            ("official_hkust-nlp-toolathlon", "hkust-nlp-toolathlon"),
        ],
        "extras": [
            ("Agent 真实会话 IPS 前三", "arena_agent"),
            ("TB 2.0（上一代）前三", "official_harborframework-terminal-bench-2-0"),
        ],
    },
]

# 37 场景派工（与 build_routing.py 的 ROUTES 同源；aliases 见 resolve_alias）
ROUTES = [
    ("数学竞赛（AIME 2026）", "official_matharena-aime-2026", "客观·官方基准实测", "MathArena 评测；DeepSeek-V4.1-Flash 满分第一"),
    ("数学竞赛（HMMT Feb 2026）", "official_matharena-hmmt-feb-2026", "客观·官方基准实测", "MathArena 评测"),
    ("基础数学应用题（GSM8K）", "official_openai-gsm8k", "客观·官方基准实测", "已接近饱和（榜首 99.6），区分度低"),
    ("高难科学问答（GPQA Diamond）", "official_idavidrein-gpqa", "客观·官方基准实测", "105 模型参战；DeepSeek-V4.1-Flash 第 11（90.9）"),
    ("综合学科知识（MMLU-Pro）", "official_tiger-lab-mmlu-pro", "客观·官方基准实测", "163 模型参战，竞争最激烈的官方榜"),
    ("人类终极考试（HLE 前沿知识）", "official_cais-hle", "客观·官方基准实测", "70 模型参战；分数仍低（榜首 70），最难得分的榜"),
    ("修真实 GitHub issue / 改现有代码库", "official_swe-bench-swe-bench-verified", "客观·自报 eval_results", "68 模型；⚠️ 自报未审计，与红帽独立实测（30 模型，第一 Qwen3.8-27B 94%）名次不一致——独立实测更可信，自报榜覆盖更新"),
    ("多语言代码库修复", "official_swe-bench-swe-bench-multilingual", "客观·自报 eval_results", "SWE-bench Multilingual，34 模型"),
    ("长程软件工程（DeepSWE）", "official_datacurve-deep-swe", "客观·官方基准实测", "113 个长程任务，5 种语言"),
    ("SWE-bench Pro（复杂工程）", "official_scaleai-swe-bench-pro", "客观·官方基准实测", "ScaleAI 出品，55 模型"),
    ("终端 Agent（Terminal-Bench 2.1）", "official_harborframework-terminal-bench-2-1", "客观·官方基准实测", "38 模型；⚠️ 官方审计榜在 tbench.ai，此处为自报聚合"),
    ("安全漏洞修复", "official_collinear-ai-cwe-bench", "客观·官方基准实测", "官方榜仅 4 个模型；11 模型版见第三组 cwe_bench_v2"),
    ("多步 Agent：工具调用与任务完成", "arena_agent", "半客观·IPS 分", "真实会话的任务结果（非投票偏好）；另看 agent_bash_reliability / agent_tool_hallucination"),
    ("日常对话 / 写作 / 头脑风暴（要『好用』）", "arena_text_overall", "偏好·Arena Score", "人类盲测投票；写作类可另看 creative_writing 子榜"),
    ("中文任务", "arena_text_chinese", "偏好·Arena Score", "中文切片；非英文语种还有日/韩/法/德/西/俄/波兰子榜"),
    ("行业文本：商业/金融", "arena_ind_biz", "偏好·Arena Score", "config=text, category=industry_business…"),
    ("行业文本：法律与政府", "arena_ind_legal", "偏好·Arena Score", "客观交叉：LEXam 法律榜（官方）第一 Darwin-180B-RSI 68.94"),
    ("行业文本：医疗健康", "arena_ind_med", "偏好·Arena Score", ""),
    ("行业文本：软件/IT", "arena_ind_it", "偏好·Arena Score", ""),
    ("长文档问答 / 处理", "arena_document_overall", "偏好·Arena Score", ""),
    ("联网搜索问答", "arena_search_overall", "偏好·Arena Score", "Search Arena"),
    ("图片/图表/文档的视觉理解", "arena_vision_overall", "偏好·Arena Score", "客观交叉：MMMU-Pro（官方，第一 Kimi-K3.1-Pro 90）"),
    ("OCR / 图表理解", "arena_vision_ocr", "偏好·Arena Score", "客观 OCR：olmOCR-bench（官方，第一 OXR-1.0 87.84）"),
    ("文档解析（PDF→Markdown）", "official_llamaindex-parsebench", "客观·官方基准实测", "另有 olmOCR-bench、MDPBench（多语言）、OmniDocBench"),
    ("多语言文档解析", "official_delores-lin-mdpbench", "客观·官方基准实测", "16 模型"),
    ("GUI 屏幕定位（电脑操作 Agent）", "official_likaixin-screenspot-pro", "客观·官方基准实测", "31 模型"),
    ("视频理解", "official_mme-benchmarks-video-mme-v2", "客观·官方基准实测", "仅 5 模型提交；偏好口径见 arena 榜"),
    ("网页开发（可运行网页）", "arena_webdev_overall", "半客观·渲染对比", "Code Arena：两个模型各生成网页、渲染后投票，含功能性成分"),
    ("文生图", "arena_text_to_image_overall", "偏好·Arena Score", "该领域无客观榜，人类偏好是唯一大规模信号"),
    ("图像编辑", "arena_image_edit_overall", "偏好·Arena Score", ""),
    ("文生视频（质量）", "vbench_t2v_total", "客观·VBench 总分", "16 维度自动评测；偏好口径对照 arena_text_to_video（榜首 Gemini Omni 1.2 Flash）"),
    ("文本嵌入（聚类/分类/语义相似）", "mteb_eng_mean", "客观·MTEB 均值", "选型建议：嵌入模型看榜即可，成本低可多试"),
    ("文本检索（RAG 召回）", "mteb_retrieval_mean", "客观·MTEB Retrieval 均值", "RAG 基建选型首选此榜；推理型检索另见 BRIGHT（官方，仅 2 条）"),
    ("语音转文字（英文）", "asr_en_main", "客观·WER 越低越好", "官方聚合榜（自报）榜首 Edge0/ARK-ASR-3B 4.76；Space 精评榜第一 zoom/scribe 4.28——两口径并存"),
    ("语音合成（英文）", "tts_en_main", "客观·WER/UTMOS", ""),
    ("表格数据建模", "tabarena_elo", "客观·Elo", "TabArena 对战评测"),
    ("自然语言推理/判断", "opennli_overall", "客观·Skill score", ""),
]

ALIASES = {
    "arena_ind_biz": "arena_text_industry_business_and_management_and_financial_operations",
    "arena_ind_legal": "arena_text_industry_legal_and_government",
    "arena_ind_med": "arena_text_industry_medicine_and_healthcare",
    "arena_ind_it": "arena_text_industry_software_and_it_services",
    "arena_bash": "arena_agent_bash_reliability",
    "arena_tool_hall": "arena_agent_tool_hallucination",
}

# 首页/数据总览的「各维度冠军速览」（与 build_report.py 的 HEADLINES 一致）
HEADLINES = [
    ("arena_text_overall", "文本对话 · 综合"),
    ("arena_text_style_control_overall", "文本对话 · 综合（风格控制）"),
    ("arena_text_coding", "文本 · 编程"),
    ("arena_text_math", "文本 · 数学"),
    ("arena_text_chinese", "文本 · 中文"),
    ("arena_text_hard_prompts", "文本 · 难题"),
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
    ("asr_en_main", "语音识别（英文，WER 越低越好）"),
    ("tts_en_main", "语音合成"),
    ("mteb_eng_mean", "文本嵌入（MTEB 英文均值）"),
    ("mteb_retrieval_mean", "文本检索（MTEB Retrieval）"),
    ("rh_swe_bench_verified", "代码 · SWE-Bench Verified（独立实测）"),
    ("swe_arena_agent", "代码 · SWE-Arena Agent"),
    ("vbench_t2v_total", "视频生成质量（VBench T2V）"),
    ("tabarena_elo", "表格 ML（TabArena）"),
    ("opennli_overall", "自然语言推理（NLI）"),
    # ── LLM Stats 第二数据源（跨榜综合榜 / 补 HF 缺口）──
    ("llmstats_rank_code", "LLM Stats 综合 · 代码与软件工程"),
    ("llmstats_rank_math", "LLM Stats 综合 · 数学"),
    ("llmstats_rank_reasoning", "LLM Stats 综合 · 推理"),
    ("llmstats_rank_agents", "LLM Stats 综合 · Agent"),
    ("llmstats_rank_tool_calling", "LLM Stats 综合 · 工具调用"),
    ("llmstats_bench_bfcl_v4", "LLM Stats · BFCL v4（函数调用，补 HF 缺口）"),
    ("llmstats_bench_tau3_banking", "LLM Stats · tau3-bench 金融工具调用"),
    ("llmstats_bench_finance_agent_v2", "LLM Stats · Finance Agent v2（金融 Agent）"),
    ("llmstats_bench_browsecomp", "LLM Stats · BrowseComp（联网检索客观分）"),
    ("llmstats_bench_ifeval", "LLM Stats · IFEval（指令遵循客观分）"),
    ("llmstats_bench_osworld_verified", "LLM Stats · OSWorld（GUI Agent）"),
    # ── OpenRouter 第三数据源（第三方口径聚合；价格表「越低越好」不适合放进速览前三）──
    ("openrouter_aa_intelligence", "OpenRouter 聚合 · Artificial Analysis 智能指数"),
]


def parse_date(v) -> date | None:
    if not v:
        return None
    s = str(v).strip().replace("/", "-")[:10]
    try:
        return datetime.strptime(s, "%Y-%m-%d").date()
    except ValueError:
        return None


def is_lower(metric: str | None) -> bool:
    return bool(metric) and "越低越好" in str(metric)


def round_num(v, nd=6):
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return v
    if v == int(v):
        return int(v)
    return round(v, nd)


def trim_extra(extra, keep: set[str], group: str) -> dict:
    if not isinstance(extra, dict):
        return {}
    out = {}
    for k, v in extra.items():
        if k in keep or (group == "misc-bench" and k in EXTRA_KEEP["mteb"]):
            if isinstance(v, float):
                v = round_num(v)
            elif isinstance(v, list):
                v = [round_num(x) if isinstance(x, float) else x for x in v]
            out[k] = v
    return out


def load_tables() -> tuple[list[dict], dict[str, str], list[dict]]:
    tables: list[dict] = []
    group_meta: dict[str, str] = {}
    failed: list[dict] = []
    for path in sorted(RAW.glob("*.json")):
        try:
            doc = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            print(f"  ! 跳过 {path.name}: {exc}", file=sys.stderr)
            continue
        gid = doc.get("group") or path.stem
        group_meta[gid] = doc.get("generated_at") or ""
        for fs in doc.get("failed_sources") or []:
            failed.append({
                "group": gid,
                "name": fs.get("name"),
                "url": fs.get("url"),
                "reason": fs.get("reason"),
            })
        keep = EXTRA_KEEP.get(gid, set())
        for t in doc.get("tables") or []:
            rows = []
            for r in t.get("rows") or []:
                rows.append({
                    "r": r.get("rank"),
                    "m": r.get("model"),
                    "o": r.get("organization"),
                    "s": round_num(r.get("score")),
                    "x": trim_extra(r.get("extra"), keep, gid),
                })
            as_of = t.get("as_of")
            d = parse_date(as_of)
            stale_days = (datetime.now(TZ).date() - d).days if d else None
            tables.append({
                "id": t.get("category_id"),
                "group": gid,
                "name": t.get("category_name") or t.get("category_id"),
                "metric": t.get("metric") or "",
                "source": t.get("source_name") or "",
                "url": t.get("source_url") or "",
                "as_of": as_of,
                "notes": t.get("notes") or "",
                "lower": is_lower(t.get("metric")),
                "stale": bool(stale_days is not None and stale_days > 180),
                "stale_days": stale_days,
                "n": len(rows),
                "rows": rows,
            })
    # 组内排序：官方基准按能力域名称、其余按 category_id，便于下拉浏览
    order = {gid: i for i, (gid, _, _) in enumerate(GROUP_ORDER)}
    tables.sort(key=lambda t: (order.get(t["group"], 99), t["id"] or ""))
    return tables, group_meta, failed


def table_index(tables: list[dict]) -> dict[str, dict]:
    idx = {}
    for t in tables:
        idx[t["id"]] = t
        if t["id"].startswith("official_"):
            idx.setdefault(t["id"][len("official_"):], t)
        if t["id"].startswith("arena_"):
            idx.setdefault(t["id"][len("arena_"):], t)
    for alias, target in ALIASES.items():
        if target in idx:
            idx[alias] = idx[target]
    return idx


def board_label(cid: str) -> str:
    for pre in ("official_", "arena_"):
        if cid.startswith(pre):
            return cid[len(pre):]
    return cid


def fmt_score(v) -> str:
    if v is None:
        return "—"
    if isinstance(v, (int, float)):
        s = f"{v:.4f}".rstrip("0").rstrip(".")
        return s if s else "0"
    return str(v)


def ci_state(rows: list[dict]) -> str:
    """榜首与第 2 名的 95% CI 是否重叠：overlap / separate / ''（无 CI 数据）。"""
    if len(rows) < 2:
        return ""
    ca = (rows[0].get("x") or {}).get("score_ci")
    cb = (rows[1].get("x") or {}).get("score_ci")
    if not (isinstance(ca, list) and isinstance(cb, list) and len(ca) == 2 and len(cb) == 2):
        return ""
    if None in ca or None in cb:
        return ""
    return "overlap" if not (ca[1] < cb[0] or cb[1] < ca[0]) else "separate"


def build_tasks(tables_by_id: dict[str, dict]) -> list[dict]:
    out = []
    for d in TASK_DEFS:
        boards = []
        for cid, label in d["boards"]:
            t = tables_by_id.get(cid)
            boards.append({"id": cid, "label": label, "ok": bool(t),
                           "name": t["name"] if t else cid,
                           "as_of": t["as_of"] if t else None})
        # 每榜取 Top10 切片
        agg: dict[str, dict] = {}
        for cid, label in d["boards"]:
            t = tables_by_id.get(cid)
            if not t:
                continue
            for row in [r for r in t["rows"] if r.get("s") is not None][:10]:
                key = row["m"]
                item = agg.setdefault(key, {"model": key, "org": row.get("o"),
                                            "ranks": [], "ev": []})
                item["ranks"].append(row["r"])
                item["ev"].append({"b": cid, "label": label, "rank": row["r"]})
        multi = [v for v in agg.values() if len(v["ev"]) >= 2]
        for v in multi:
            v["avg"] = round(sum(v["ranks"]) / len(v["ranks"]), 2)
            v["n"] = len(v["ev"])
        multi.sort(key=lambda v: (v["avg"], -v["n"], str(v["model"])))
        # 「单榜突出」：只在 1 张榜出现、且该榜名次 <= 3（与 build_task_matrix.py 口径一致）
        single = [v for v in agg.values() if len(v["ev"]) == 1 and (v["ev"][0]["rank"] or 99) <= 3]
        single.sort(key=lambda v: (v["ev"][0]["rank"], str(v["model"])))
        for i, v in enumerate(multi[:10], 1):
            v["rank"] = i
        for v in single:
            v["avg"] = None
            v["n"] = 1
        extras = []
        for label, cid in d["extras"]:
            t = tables_by_id.get(cid)
            if not t:
                continue
            extras.append({
                "label": label,
                "board": cid,
                "as_of": t["as_of"],
                "lower": t["lower"],
                "top": [{"model": r["m"], "org": r.get("o"), "score": r.get("s")}
                        for r in [x for x in t["rows"] if x.get("s") is not None][:3]],
            })
        out.append({
            "id": d["id"],
            "title": d["title"],
            "caliber": d["caliber"],
            "boards": boards,
            "top": multi[:10],
            "single": single[:8],
            "extras": extras,
            "n_boards": len([b for b in boards if b["ok"]]),
        })
    return out


def build_routes(tables_by_id: dict[str, dict]) -> list[dict]:
    out = []
    for task, cid, signal, note in ROUTES:
        t = tables_by_id.get(cid)
        if not t:
            out.append({"task": task, "board_id": cid, "signal": signal, "note": note,
                        "ok": False})
            continue
        ranked = [r for r in t["rows"] if r.get("s") is not None]
        out.append({
            "task": task,
            "board_id": t["id"],
            "board_label": board_label(t["id"]),
            "board_name": t["name"],
            "signal": signal,
            "note": note,
            "ok": True,
            "as_of": t["as_of"],
            "stale": t["stale"],
            "lower": t["lower"],
            "metric": t["metric"],
            "ci": ci_state(ranked),
            "top": [{"model": r["m"], "org": r.get("o"), "score": r.get("s")}
                    for r in ranked[:3]],
        })
    return out


def build_headlines(tables_by_id: dict[str, dict]) -> list[dict]:
    out = []
    for cid, label in HEADLINES:
        t = tables_by_id.get(cid)
        if not t:
            out.append({"label": label, "board": cid, "ok": False})
            continue
        ranked = [r for r in t["rows"] if r.get("s") is not None]
        out.append({
            "label": label,
            "board": t["id"],
            "board_name": t["name"],
            "as_of": t["as_of"],
            "stale": t["stale"],
            "lower": t["lower"],
            "ok": bool(ranked),
            "top": [{"model": r["m"], "org": r.get("o"), "score": r.get("s")}
                    for r in ranked[:3]],
        })
    return out


def build_stats(tables: list[dict], failed: list[dict]) -> dict:
    by_group = []
    for gid, title, short in GROUP_ORDER:
        ts = [t for t in tables if t["group"] == gid]
        by_group.append({
            "id": gid, "title": title, "short": short,
            "n_tables": len(ts), "n_rows": sum(t["n"] for t in ts),
            "n_models": len({r["m"] for t in ts for r in t["rows"]}),
        })
    models = {r["m"] for t in tables for r in t["rows"]}
    sources = {(t["source"], t["url"]) for t in tables}
    dates = sorted({t["as_of"] for t in tables if t["as_of"]})
    orgs: dict[str, int] = {}
    for t in tables:
        for r in t["rows"]:
            o = r.get("o")
            if o:
                orgs[str(o)] = orgs.get(str(o), 0) + 1
    top_orgs = sorted(orgs.items(), key=lambda kv: -kv[1])[:12]
    return {
        "n_tables": len(tables),
        "n_rows": sum(t["n"] for t in tables),
        "n_models": len(models),
        "n_sources": len(sources),
        "n_failed": len(failed),
        "date_min": dates[0] if dates else None,
        "date_max": dates[-1] if dates else None,
        "stale_tables": sum(1 for t in tables if t["stale"]),
        "by_group": by_group,
        "top_orgs": [{"org": k, "n": v} for k, v in top_orgs],
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="重建 ui/data.js")
    ap.add_argument("--stamp", default=None,
                    help="meta.generated_at（ISO）；默认取 raw/ 最新 generated_at（M4：不拉数据则不推进）")
    a = ap.parse_args(argv)
    stamp = parse_stamp(a.stamp) if a.stamp else latest_raw_stamp()
    if a.stamp and stamp is None:
        print(f"错误：--stamp 无法解析（{a.stamp}）", file=sys.stderr)
        return 2
    if stamp is None:
        stamp = datetime.now(TZ)

    UI.mkdir(parents=True, exist_ok=True)
    tables, group_meta, failed = load_tables()
    if not tables:
        print("错误：raw/ 下没有可用的榜单数据", file=sys.stderr)
        return 1
    by_id = table_index(tables)
    data = {
        "meta": {
            "generated_at": stamp.astimezone(TZ).isoformat(timespec="seconds"),
            "groups": [{"id": gid, "title": title, "short": short,
                        "generated_at": group_meta.get(gid, "")}
                       for gid, title, short in GROUP_ORDER],
            "stats": build_stats(tables, failed),
            "failed_sources": failed,
        },
        "tables": tables,
        "tasks": build_tasks(by_id),
        "routes": build_routes(by_id),
        "headlines": build_headlines(by_id),
        "crosssource": build_crosssource(by_id),
    }
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    OUT_JS.write_text(
        "/* 自动生成：uv run build_ui_data.py —— 请勿手工编辑 */\n"
        f"window.__LLM_DATA__ = {payload};\n",
        encoding="utf-8",
    )
    OUT_JSON.write_text(payload, encoding="utf-8")
    st = data["meta"]["stats"]
    print(f"已写 {OUT_JS}（{OUT_JS.stat().st_size / 1024:.0f} KB）")
    print(f"已写 {OUT_JSON}")
    print(f"  榜单 {st['n_tables']} 张 / 条目 {st['n_rows']} 条 / 模型 {st['n_models']} 个 / "
          f"来源 {st['n_sources']} 个 / 陈旧榜 {st['stale_tables']} 张 / 失败来源 {st['n_failed']} 个")
    for g in st["by_group"]:
        print(f"    {g['id']:14s} 表 {g['n_tables']:>3}  条 {g['n_rows']:>5}  模型 {g['n_models']:>4}")
    for t in data["tasks"]:
        print(f"  任务「{t['title'][:18]}」Top{t['n_boards']} 榜 → {len(t['top'])} 个模型达标")
    return 0


if __name__ == "__main__":
    sys.exit(main())
