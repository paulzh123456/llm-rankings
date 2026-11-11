# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""任务派工映射（ROUTES）的**单一真源** —— 修审计 b1 / 新 Major「双份漂移」。

背景
----
`build_routing.py`（生成《任务派工速查表.md》）与 `build_ui_data.py`（生成 UI 的
`routes`）原先各自手抄一份场景清单：前者 40 条、后者 37 条且注释还声称「同源」，
实为副本 —— UI 派工页因此**长期缺 3 条 LLM Stats 行**（BFCL v4 / tau3-banking /
编程跨榜综合）。这是审计 M1「注册点分散」在派生层的复发。

现在两个构建脚本都从这里 import，**禁止再在任何地方手抄场景清单**；
新增/调整派工场景只改本文件。

字段
----
(task, category_id, signal, note)
  * task       任务场景（展示文案）
  * category_id 主榜 id（引用 raw 里的表；窗口过滤按该表的 as_of 判定）
  * signal     信号性质（客观 / 偏好 / 综合…）
  * note       备注（补充榜、口径提醒）

窗口语义（ADR-002 §2.3）
------------------------
派工行按其引用榜的 `as_of` 过滤：窗口外的行不删除，进「窗口外」附录小节。
无 as_of 的榜一律视为窗口外（保守），并在附录标注「无日期」。
"""

from __future__ import annotations

from datetime import date, datetime

from source_registry import in_window, months_ago, parse_iso_date  # noqa: F401  （构建层公共日期工具）

ROUTES: list[tuple[str, str, str, str]] = [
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
    ("安全漏洞修复", "official_collinear-ai-cwe-bench", "客观·官方基准实测", "官方榜仅 4 个模型；11 模型版见主报告第三组 cwe_bench_v2"),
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
    # ── LLM Stats 第二数据源：补 HF 缺口 + 跨榜综合 ──
    ("函数调用 / 工具使用（BFCL v4）", "llmstats_bench_bfcl_v4", "客观·LLM Stats 基准（自报）",
     "★补 HF 缺口：HF 侧无含分数的函数调用官方榜；同族还有 tau2-retail / tau2-airline / tau2-telecom"),
    ("金融域工具调用 Agent（tau3-banking）", "llmstats_bench_tau3_banking", "客观·LLM Stats 基准（自报）",
     "★补 HF 缺口：真实银行场景工具调用；对照 tau3-bench 总榜"),
    ("编程能力（跨榜综合，看整体实力）", "llmstats_rank_code", "综合·TrueSkill 跨榜",
     "LLM Stats 跨基准聚合；与 HF 偏好口径对照 ρ≈0.24（口径差异大），见主报告「双源对照」"),
]


def route_board_ids() -> list[str]:
    """ROUTES 引用的全部 category_id（去重保序）—— 供构建期校验「引用的榜是否存在」。"""
    out: list[str] = []
    for _task, cid, _signal, _note in ROUTES:
        if cid not in out:
            out.append(cid)
    return out


def split_routes(by_id: dict[str, dict], cutoff: date | None):
    """按引用榜的 as_of 把 ROUTES 分成 (窗口内, 窗口外)。

    窗口外条目附上原因（数据日期 / 无日期 / 榜不存在），供报告附录逐条列出。
    """
    inside, outside = [], []
    for task, cid, signal, note in ROUTES:
        t = by_id.get(cid)
        if t is None:
            outside.append({"task": task, "cid": cid, "signal": signal, "note": note,
                            "as_of": None, "reason": "引用的榜不存在"})
            continue
        as_of = t.get("as_of")
        if in_window(as_of, cutoff):
            inside.append({"task": task, "cid": cid, "signal": signal, "note": note,
                           "as_of": as_of, "board": t})
        else:
            outside.append({"task": task, "cid": cid, "signal": signal, "note": note,
                            "as_of": as_of,
                            "reason": "无日期" if not as_of else f"数据日期 {as_of}"})
    return inside, outside
