# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""数据层英文标签（EN 模式零中文的单一真源）。

为什么在构建层做
----------------
`ui/index.html` 若手写 300+ 条映射，会与 318 张表脱钩、无法断言、随数据漂移；
这里统一产出 `*_en` 字段，`build_ui_data.py` 在写 data.js 前**断言「非空 + 无 CJK」**，
漏译直接构建失败（QA 的 EN 页 CJK 扫描因此可复现）。

覆盖范围（与 Frontend 契约一致）
--------------------------------
1. `group_title_en(id)` / `group_short_en(id)`  —— 9 个分组
2. `metric_en(metric)`                          —— 全部 37 个不同 metric 串
3. `name_en(cid, name)`                         —— 当前 328 个表名（片段词典 + 逐表覆盖）
4. `SIGNAL_EN`                                  —— 14 个组合 signal + 4 个基类
5. `tasks[]` 的 `title_en` / `caliber_en` / `boards[].label_en` —— 由 task_defs 提供

命名原则
--------
* 保留专有名词原样：模型名、机构名、榜单英文原名（Arena / VBench / MTEB / LLM Stats…）。
* 中文片段按 `SEG_EN` 逐段替换，其余（ASCII、数字、括号）原样保留。
* 合成结果为空或仍含 CJK 时先查 `NAME_OVERRIDES`，再报错——**不允许静默回退中文**。
"""

from __future__ import annotations

import re

CJK_RX = re.compile(r"[\u4e00-\u9fff]")
CJK_RUN = re.compile(r"[\u4e00-\u9fff]+")
# 相邻重复词（大小写不敏感，保留首词的写法）：
# 中文名里「英语」+ 括号里的英文原词会拼出 `Main Board English English`，
# 中文「综合」+ 括号「Overall」会拼出 `Text Overall Overall`——统一折叠。
DUP_WORD_RX = re.compile(r"\b([A-Za-z][A-Za-z0-9]*)((?:\s+\1)+)\b", re.IGNORECASE)


def _collapse_dup_words(text: str) -> str:
    return DUP_WORD_RX.sub(r"\1", text)
# 表名切段分隔符（与 dump 统计一致：·—（）()、,，/| 与 2+ 空格）
SPLIT_RX = re.compile(r"([·—（）()、,，/|]+|\s{2,})")

# ── 1. 分组（8）────────────────────────────────────────────────────────────
GROUP_EN: dict[str, tuple[str, str]] = {
    "official-bench": ("0. HF Official Benchmarks", "Official"),
    "arena-text": ("1. Text Chat & Knowledge Reasoning", "Text"),
    "arena-media": ("2. Multimodal Understanding & Generation", "Multimodal"),
    "code-bench": ("3. Code & Software Engineering", "Code"),
    "audio-bench": ("4. Speech Recognition & Synthesis", "Speech"),
    "misc-bench": ("5. Embedding, Retrieval & Other Specialized", "Specialized"),
    "llm-stats": ("6. LLM Stats (Second Source)", "LLM Stats"),
    "openrouter": ("7. OpenRouter (Third Source)", "OpenRouter"),
    "artificialanalysis": ("8. Artificial Analysis (Fourth Source)", "Artificial Analysis"),
}


def group_title_en(gid: str) -> str:
    return GROUP_EN.get(gid, (gid, gid))[0]


def group_short_en(gid: str) -> str:
    return GROUP_EN.get(gid, (gid, gid))[1]


# ── 2. metric（28 个不同串，全量手写）──────────────────────────────────────
METRIC_EN: dict[str, str] = {
    "Arena Score (Elo 风格；rating 字段，越高越好)":
        "Arena Score (Elo-style; `rating` field, higher is better)",
    "Arena agent score (越高越好)": "Arena agent score (higher is better)",
    "Artificial Analysis Agent 指数（越高越好）":
        "Artificial Analysis Agent Index (higher is better)",
    "Artificial Analysis 智能指数（越高越好）":
        "Artificial Analysis Intelligence Index (higher is better)",
    "Artificial Analysis 编码指数（越高越好）":
        "Artificial Analysis Coding Index (higher is better)",
    "Average WER (%)，越低越好": "Average WER (%), lower is better",
    "Average WER (%)，越低越好（仅覆盖 9/9 语言的模型有均值）":
        "Average WER (%), lower is better (mean only for models covering 9/9 languages)",
    "Average WER (%)，越低越好（附 UTMOS ↑）":
        "Average WER (%), lower is better (UTMOS shown for reference)",
    "Avg Score（19 个多模态基准的平均分，越高越好）":
        "Avg Score (mean of 19 multimodal benchmarks, higher is better)",
    "Design Arena Elo（第三方竞技场评分，越高越好）":
        "Design Arena Elo (third-party arena rating, higher is better)",
    "Elo (pairwise rating)": "Elo (pairwise rating)",
    "Elo Score（Bradley-Terry 竞技场评分，无量纲）":
        "Elo Score (Bradley-Terry arena rating, unitless)",
    "Elo rating（Bradley-Terry 拟合评分；含 95% 置信区间）":
        "Elo rating (Bradley-Terry fitted rating; 95% CI included)",
    "Mean retrieval score (0-100)": "Mean retrieval score (0-100)",
    "Mean task score (0-100)": "Mean task score (0-100)",
    "Skill score (calibrated, 0-100)": "Skill score (calibrated, 0-100)",
    "Total Score (%)": "Total Score (%)",
    "TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）":
        "TrueSkill conservative rating (`conservative_rating`, higher is better; cross-board)",
    "Win Rate (%) — 相对基线模型的胜率，越高越好":
        "Win Rate (%) — win rate vs. baseline model, higher is better",
    "pass@1 (%) — 单次尝试修复率（pass@4 见 extra）":
        "pass@1 (%) — single-attempt fix rate (see `pass@4` in extra)",
    "score (0-1) — SWE-Bench Pro (Ansible, 96 tasks) 解决率":
        "score (0-1) — SWE-Bench Pro (Ansible, 96 tasks) solve rate",
    "score (0-1) — SWE-Bench Verified 解决率（500 个任务）":
        "score (0-1) — SWE-Bench Verified solve rate (500 tasks)",
    "score (0-1) — Terminal-Bench 2.0 任务解决率（89 个任务）":
        "score (0-1) — Terminal-Bench 2.0 solve rate (89 tasks)",
    "solve rate (%) — 任务通过率，越高越好":
        "solve rate (%) — task pass rate, higher is better",
    "分数（越低越好）": "Score (lower is better)",
    "分数（越高越好）": "Score (higher is better)",
    "得分（%，满分 100，越高越好）": "Score (%, out of 100, higher is better)",
    "输入价 USD/1M tokens（**越低越好**；免费模型为 0）；排序键=本目录按输入价升序，同价按模型 id 字典序":
        "Input price USD/1M tokens (**lower is better**; free models are 0); "
        "sort key = input price ascending, ties by model id",
    # Artificial Analysis 免费档（v3.1 §7.3）
    "综合智能指数（Artificial Analysis Index v5，越高越好）":
        "Overall Intelligence Index (Artificial Analysis Index v5, higher is better)",
    "金融与会计（Artificial Analysis Index v5，越高越好）":
        "Finance & Accounting Index (Artificial Analysis Index v5, higher is better)",
    "战略与运营（Artificial Analysis Index v5，越高越好）":
        "Strategy & Operations Index (Artificial Analysis Index v5, higher is better)",
    "法律（Artificial Analysis Index v5，越高越好）":
        "Legal Index (Artificial Analysis Index v5, higher is better)",
    "医疗健康（Artificial Analysis Index v5，越高越好）":
        "Healthcare & Medical Index (Artificial Analysis Index v5, higher is better)",
    "工程（Artificial Analysis Index v5，越高越好）":
        "Engineering Index (Artificial Analysis Index v5, higher is better)",
    "经济（Artificial Analysis Index v5，越高越好）":
        "Economics Index (Artificial Analysis Index v5, higher is better)",
    "输出价 USD/1M tokens（越低越好；rank 为本脚本按输出价升序声明的排序键，非 AA 官方名次；无价为 null 排末尾）":
        "Output price USD/1M tokens (lower is better; rank is this script's declared output-price-ascending key, "
        "not an AA official rank; unpriced rows are null and sorted last)",
    "平均输出速度 mean_output_tokens_per_second（tokens/s，越高越好；performance_v3 mean 口径）":
        "Mean output speed mean_output_tokens_per_second (tokens/s, higher is better; performance_v3 mean caliber)",
}


def metric_en(metric: str | None) -> str:
    """metric 的英文串；未登记则用 NAME/片段兜底替换（仍含 CJK 时由断言拦下）。"""
    m = (metric or "").strip()
    if not m:
        return ""
    if m in METRIC_EN:
        return METRIC_EN[m]
    return _replace_segments(m)


# ── 3. signal（14 个组合 + 4 个基类）──────────────────────────────────────
SIGNAL_EN: dict[str, str] = {
    # 基类
    "客观": "objective",
    "半客观": "semi-objective",
    "偏好": "preference",
    "综合": "combined",
    # 组合串（现网 14 种）
    "客观·官方基准实测": "objective · official benchmark",
    "客观·自报 eval_results": "objective · self-reported eval_results",
    "客观·LLM Stats 基准（自报）": "objective · LLM Stats benchmark (self-reported)",
    "客观·VBench 总分": "objective · VBench total score",
    "客观·MTEB 均值": "objective · MTEB mean",
    "客观·MTEB Retrieval 均值": "objective · MTEB Retrieval mean",
    "客观·WER 越低越好": "objective · WER, lower is better",
    "客观·WER/UTMOS": "objective · WER / UTMOS",
    "客观·Elo": "objective · Elo",
    "客观·Skill score": "objective · Skill score",
    "半客观·IPS 分": "semi-objective · IPS score",
    "半客观·渲染对比": "semi-objective · rendered-output comparison",
    "偏好·Arena Score": "preference · Arena Score",
    "综合·TrueSkill 跨榜": "combined · TrueSkill across boards",
}


def signal_en(signal: str | None) -> str:
    s = (signal or "").strip()
    if not s:
        return ""
    if s in SIGNAL_EN:
        return SIGNAL_EN[s]
    return " · ".join(SIGNAL_EN.get(p, _replace_segments(p)) for p in s.split("·"))


# ── 4. 表名片段词典（按实测 165 个不同中文片段）─────────────────────────────
SEG_EN: dict[str, str] = {
    # 高频片段
    "文本": "Text",
    "风格控制": "Style Control",
    "基准榜": "Benchmark Leaderboard",
    "综合榜": "Overall",
    "事实性": "Factuality",
    "主榜": "Main Board",
    "个模型": "models",
    "行业": "Industry",
    "视觉理解": "Vision Understanding",
    "综合": "Overall",
    "文生图": "Text-to-Image",
    "数学": "Math",
    "网页开发": "Web Development",
    "代码与软件工程": "Code & Software Engineering",
    "视觉与视频": "Vision & Video",
    "终端与技能": "Terminal & Skills",
    "英文": "English",
    "中文": "Chinese",
    "难题": "Hard Prompts",
    "文档与": "Documents &",
    "创意写作": "Creative Writing",
    "指令遵循": "Instruction Following",
    "长程": "Long-Horizon",
    # 能力域补全：fetch_official_bench.py 的 FIELDS 会产出这两个中文域，
    # 之前词典缺失 → 残留中文被 build_ui_data 的构建期断言拦下（断言正确，缺口在词典）。
    "蛋白质折叠": "Protein Folding",
    "机器人": "Robotics",
    "图像编辑": "Image Editing",
    "俄语": "Russian",
    "医疗健康": "Health & Medicine",
    "写作": "Writing",
    "法律": "Legal",
    "决策与安全": "Decisions & Safety",
    "科学与知识": "Science & Knowledge",
    "智能体式": "Agentic",
    "英语": "English",
    "编程": "Coding",
    "多轮对话": "Multi-Turn",
    "长查询": "Long Query",
    "专家级": "Expert-Level",
    "非英语": "Non-English",
    "法语": "French",
    "德语": "German",
    "日语": "Japanese",
    "韩语": "Korean",
    "波兰语": "Polish",
    "西班牙语": "Spanish",
    "商业": "Business",
    "管理": "Management",
    "金融运营": "Financial Operations",
    "娱乐": "Entertainment",
    "体育": "Sports",
    "传媒": "Media",
    "法律与政府": "Law & Government",
    "生命": "Life",
    "物理": "Physics",
    "社会科学": "Social Science",
    "软件与": "Software &",
    "服务": "Services",
    "文学": "Literature",
    "语言": "Language",
    "搜索": "Search",
    "语音识别": "Speech Recognition",
    "检索": "Retrieval",
    "其他": "Other",
    "目录聚合": "Catalog Aggregation",
    "图表理解": "Chart Understanding",
    "作业题": "Homework Problems",
    "实体识别": "Entity Recognition",
    "幽默": "Humor",
    "图像描述": "Image Captioning",
    "视觉创意写作": "Visual Creative Writing",
    "多图编辑": "Multi-Image Editing",
    "英文主榜": "English Main Board",
    "平均": "Average",
    "代码生成": "Code Generation",
    "金融": "Finance",
    "推理型": "Reasoning",
    "图生网页": "Image-to-Web",
    "艺术": "Art",
    "写实": "Photorealistic",
    "人像": "Portrait",
    "卡通": "Cartoon",
    "建模": "Modeling",
    "商业设计": "Commercial Design",
    "文字渲染": "Text Rendering",
    "文生视频": "Text-to-Video",
    "图生视频": "Image-to-Video",
    "视频编辑": "Video Editing",
    "文档处理": "Document Processing",
    "文档": "Documents",
    "联网": "Web",
    "综合能力": "Overall Capability",
    "环境操作可靠性": "Environment Reliability",
    "任务结果明确性": "Task Outcome Clarity",
    "可操控性": "Steerability",
    "工具调用幻觉": "Tool-Use Hallucination",
    "赞誉": "Praise",
    "抱怨表达": "Complaints",
    "多语言榜": "Multilingual Board",
    "语音合成": "Speech Synthesis",
    "编码": "Coding",
    "竞技场": "Arena",
    "代码模型竞技场": "Code Model Arena",
    "代码补全": "Code Completion",
    "指令式": "Instruct",
    "模型": "Models",
    "总分榜": "Overall Score",
    "模型榜": "Model Leaderboard",
    "多语言": "Multilingual",
    "终端": "Terminal",
    "任务解决率": "Task Solve Rate",
    "真实": "Real-World",
    "修复": "Fixing",
    "第三方": "Third-Party",
    "实测": "Measured",
    "子集": "Subset",
    "长上下文真实工程任务": "Long-Context Real Engineering",
    "安全漏洞修复": "Security Vulnerability Fixing",
    "公开": "Public",
    "题": "Problems",
    "推理": "Reasoning",
    "通用能力": "General Capability",
    "对话": "Chat",
    "长上下文": "Long Context",
    "工具调用": "Tool Calling",
    "多模态": "Multimodal",
    "语音": "Speech",
    "科学": "Science",
    "知识": "Knowledge",
    "安全与对齐": "Safety & Alignment",
    "检索与联网": "Retrieval & Web",
    "空间推理": "Spatial Reasoning",
    "视频理解": "Video Understanding",
    "生物学": "Biology",
    "物理学": "Physics",
    "结构化输出": "Structured Output",
    "创造力": "Creativity",
    "经济学": "Economics",
    "图像转文字": "Image-to-Text",
    "视觉定位": "Visual Grounding",
    "前端开发": "Frontend Development",
    "函数调用": "Function Calling",
    "工具编排": "Tool Orchestration",
    "定位": "Grounding",
    "联网检索": "Web Retrieval",
    "工具生态": "Tool Ecosystem",
    "科学计算代码": "Scientific Computing Code",
    "多语言代码编辑": "Multilingual Code Editing",
    "跨学科专家题": "Cross-Discipline Expert Problems",
    "动态更新": "Dynamic Update",
    "图表推理": "Chart Reasoning",
    "长上下文推理": "Long-Context Reasoning",
    "文本嵌入": "Text Embedding",
    "英文任务均值": "English Task Mean",
    "文本检索": "Text Retrieval",
    "任务均值": "Task Mean",
    "表格机器学习": "Tabular ML",
    "自然语言推理": "Natural Language Inference",
    "分": "Score",
    "视频生成": "Video Generation",
    "文生视频总分": "Text-to-Video Overall",
    "价格目录": "Price Catalog",
    "输入价升序": "Input Price Ascending",
    "智能指数": "Intelligence Index",
    "编码指数": "Coding Index",
    "指数": "Index",
    # Artificial Analysis 免费档（metric 版本号变化时的兜底）
    "综合智能指数": "Overall Intelligence Index",
    "金融与会计": "Finance & Accounting",
    "战略与运营": "Strategy & Operations",
    "工程": "Engineering",
    "经济": "Economics",
    "平均输出速度": "Mean Output Speed",
    "输出价": "Output Price",
    "越高越好": "higher is better",
    "越低越好": "lower is better",
    "免费档": "Free Tier",
    # 短语级（含 ASCII 的整段，避免单字全局替换误伤）
    "经 OpenRouter 目录聚合": "via OpenRouter Catalog Aggregation",
    # 括号里已有 `(Exclude Ties)`，中文「去并列」直接略去，避免重复
    "去并列": "",
}

# 合成后仍不理想的整名覆盖（cid → 完整英文名），由断言反查补齐
NAME_OVERRIDES: dict[str, str] = {
    "aa_intelligence": "Artificial Analysis Overall Intelligence (Free Tier)",
    "aa_finance_and_accounting": "Artificial Analysis Finance & Accounting (Free Tier)",
    "aa_strategy_and_ops": "Artificial Analysis Strategy & Operations (Free Tier)",
    "aa_legal": "Artificial Analysis Legal (Free Tier)",
    "aa_healthcare_and_medical": "Artificial Analysis Healthcare & Medical (Free Tier)",
    "aa_engineering": "Artificial Analysis Engineering (Free Tier)",
    "aa_economics": "Artificial Analysis Economics (Free Tier)",
    "aa_price_catalog": "Artificial Analysis Price Catalog (Output Price Ascending)",
    "aa_performance": "Artificial Analysis Performance (Mean Speed / TTFT)",
}


def _replace_segments(text: str) -> str:
    """把 CJK 连续段按 SEG_EN 替换（长片段优先），非 CJK 原样保留。

    残留的中文**不删除** —— 让调用方的断言把它拦下来（删掉会掩盖漏译、还会留下怪空格）。
    """
    if not text:
        return text
    for seg in sorted(SEG_EN, key=len, reverse=True):
        if seg in text:
            text = text.replace(seg, SEG_EN[seg])
    return text.strip()


def name_en(cid: str, name: str | None) -> str:
    """表名英文：先查整名覆盖，再按分隔符逐段替换。"""
    if cid in NAME_OVERRIDES:
        return NAME_OVERRIDES[cid]
    n = (name or "").strip()
    if not n:
        return cid
    if not CJK_RX.search(n):
        return n                      # 本来就是英文/编号，原样
    parts = SPLIT_RX.split(n)
    out: list[str] = []
    for i, part in enumerate(parts):
        if i % 2:                      # 分隔符本身
            out.append(" " if part.strip() else part)
        else:
            out.append(_replace_segments(part))
    text = re.sub(r"\s{2,}", " ", "".join(out)).strip(" ·—-")
    return _collapse_dup_words(text)


def has_cjk(text: str | None) -> bool:
    return bool(CJK_RX.search(text or ""))


# ── 5. 数据源名（20 个里 4 个含中文，其余原文即英文）────────────────────────
SOURCE_EN: dict[str, str] = {
    "HF 官方基准排行榜（eval_results 自动聚合）":
        "HF Official Benchmarks (auto-aggregated eval_results)",
    "LLM Stats（TrueSkill 跨基准综合）": "LLM Stats (TrueSkill cross-benchmark)",
    "LLM Stats（单基准实测）": "LLM Stats (single-benchmark measured)",
    "OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）":
        "OpenRouter model catalog (incl. aggregated Artificial Analysis / Design Arena)",
    "Artificial Analysis（Data API 免费档）":
        "Artificial Analysis (Data API free tier)",
}


def source_en(source: str | None) -> str:
    """数据源英文名：已登记用登记值；本身无中文则原样返回。"""
    s = (source or "").strip()
    if not s:
        return ""
    if s in SOURCE_EN:
        return SOURCE_EN[s]
    return s if not CJK_RX.search(s) else _replace_segments(s)


# ── 6. 多源对照 B 区（同基准配对）的配对标签（15 组里 4 个含中文）────────────
PAIR_LABEL_EN: dict[str, str] = {
    'SWE-Bench Verified（同基准 · HF × LLM Stats）': 'SWE-Bench Verified (same benchmark; HF × LLM Stats)',
    'SWE-Bench Pro（同基准）': 'SWE-Bench Pro (same benchmark)',
    'SWE-Bench Multilingual（同基准）': 'SWE-Bench Multilingual (same benchmark)',
    'Terminal-Bench 2.1（同基准）': 'Terminal-Bench 2.1 (same benchmark)',
    'DeepSWE 同族（版本略有差异）': 'DeepSWE (same family; slightly different versions)',
    'GPQA（同基准）': 'GPQA (same benchmark)',
    'MMLU-Pro（同基准）': 'MMLU-Pro (same benchmark)',
    "Humanity's Last Exam（同基准）": "Humanity's Last Exam (same benchmark)",
    'AIME 2026（同赛事）': 'AIME 2026 (same contest)',
    'MMMU-Pro（同基准）': 'MMMU-Pro (same benchmark)',
    '编程能力：HF 人类偏好 vs LLM Stats 跨榜综合（口径不同，看方向一致性）': 'Coding: HF human preference vs LLM Stats cross-board combined (different calibers; compare direction only)',
    'Toolathlon（工具编排，同基准）': 'Toolathlon (tool orchestration; same benchmark)',
    'Terminal-Bench 2.0（同基准）': 'Terminal-Bench 2.0 (same benchmark)',
    'ScreenSpot Pro（GUI 定位，同基准）': 'ScreenSpot Pro (GUI grounding; same benchmark)',
    'GSM8K（同基准）': 'GSM8K (same benchmark)',
}


def pair_label_en(label: str | None) -> str:
    lab = (label or "").strip()
    if not lab:
        return ""
    if lab in PAIR_LABEL_EN:
        return PAIR_LABEL_EN[lab]
    return lab if not CJK_RX.search(lab) else _replace_segments(lab)


# ── 7. 派工速查表的 40 个场景名 ────────────────────────────────────────────
TASK_ROUTE_EN: dict[str, str] = {
    "GUI 屏幕定位（电脑操作 Agent）": "GUI grounding (computer-use agent)",
    "OCR / 图表理解": "OCR / chart understanding",
    "SWE-bench Pro（复杂工程）": "SWE-bench Pro (complex engineering)",
    "中文任务": "Chinese-language tasks",
    "人类终极考试（HLE 前沿知识）": "Humanity's Last Exam (HLE, frontier knowledge)",
    "修真实 GitHub issue / 改现有代码库": "Fix real GitHub issues / edit existing repos",
    "函数调用 / 工具使用（BFCL v4）": "Function calling / tool use (BFCL v4)",
    "图像编辑": "Image editing",
    "图片/图表/文档的视觉理解": "Visual understanding of images / charts / documents",
    "基础数学应用题（GSM8K）": "Elementary math word problems (GSM8K)",
    "多步 Agent：工具调用与任务完成": "Multi-step agent: tool use & task completion",
    "多语言代码库修复": "Multilingual repo repair",
    "多语言文档解析": "Multilingual document parsing",
    "安全漏洞修复": "Security vulnerability fixing",
    "数学竞赛（AIME 2026）": "Math competition (AIME 2026)",
    "数学竞赛（HMMT Feb 2026）": "Math competition (HMMT Feb 2026)",
    "文本嵌入（聚类/分类/语义相似）":
        "Text embeddings (clustering / classification / similarity)",
    "文本检索（RAG 召回）": "Text retrieval (RAG recall)",
    "文档解析（PDF→Markdown）": "Document parsing (PDF → Markdown)",
    "文生图": "Text-to-image",
    "文生视频（质量）": "Text-to-video (quality)",
    "日常对话 / 写作 / 头脑风暴（要『好用』）":
        "Everyday chat / writing / brainstorming (helpfulness)",
    "终端 Agent（Terminal-Bench 2.1）": "Terminal agent (Terminal-Bench 2.1)",
    "综合学科知识（MMLU-Pro）": "General academic knowledge (MMLU-Pro)",
    "编程能力（跨榜综合，看整体实力）": "Coding (cross-board combined, overall strength)",
    "网页开发（可运行网页）": "Web development (runnable pages)",
    "联网搜索问答": "Web-search question answering",
    "自然语言推理/判断": "Natural language inference / judgment",
    "行业文本：医疗健康": "Industry text: healthcare",
    "行业文本：商业/金融": "Industry text: business / finance",
    "行业文本：法律与政府": "Industry text: law & government",
    "行业文本：软件/IT": "Industry text: software / IT",
    "表格数据建模": "Tabular data modeling",
    "视频理解": "Video understanding",
    "语音合成（英文）": "Text-to-speech (English)",
    "语音转文字（英文）": "Speech-to-text (English)",
    "金融域工具调用 Agent（tau3-banking）": "Finance tool-use agent (tau3-banking)",
    "长文档问答 / 处理": "Long-document Q&A / processing",
    "长程软件工程（DeepSWE）": "Long-horizon software engineering (DeepSWE)",
    "高难科学问答（GPQA Diamond）": "Hard science Q&A (GPQA Diamond)",
}


def route_task_en(task: str | None) -> str:
    t = (task or "").strip()
    if not t:
        return ""
    if t in TASK_ROUTE_EN:
        return TASK_ROUTE_EN[t]
    return t if not CJK_RX.search(t) else _replace_segments(t)

# ── 8. 未取数来源的展示名（18 个里 6 个含中文标注）────────────────────────
FAILED_SOURCE_EN: dict[str, str] = {
    "VBench Leaderboard (T2V Quality 子榜)": "VBench Leaderboard (T2V Quality sub-board)",
    "Berkeley Function Calling Leaderboard (BFCL) 排行榜数据":
        "Berkeley Function Calling Leaderboard (BFCL) data",
    "galileo-ai/agent-leaderboard (Agent 能力)": "galileo-ai/agent-leaderboard (agent ability)",
    "hf-vision/object_detection_leaderboard（目标检测）":
        "hf-vision/object_detection_leaderboard (object detection)",
    "Real-TSF/TIME-leaderboard（时序预测）":
        "Real-TSF/TIME-leaderboard (time-series forecasting)",
    "vbench_leaderboard_submission (VBench 原始 CSV 数据)":
        "vbench_leaderboard_submission (VBench raw CSV data)",
}


def failed_source_en(name: str | None) -> str:
    """未取数来源的英文名：已登记用登记值；本身无中文则原样返回。"""
    n = (name or "").strip()
    if not n:
        return ""
    if n in FAILED_SOURCE_EN:
        return FAILED_SOURCE_EN[n]
    return n if not CJK_RX.search(n) else _replace_segments(n)

