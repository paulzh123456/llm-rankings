# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""任务场景定义的**单一真源**（50 场景） + Top30 合成算法。

真源形态
--------
`CATALOG_TSV`（本文件内嵌）= `docs/TASK-CATALOG-v2.md` §3 的 TSV（Architect 设计定稿）。
不在别处再手抄第二份清单：`build_task_matrix.py` 与 `build_ui_data.py` 都从这里 import。
`--verify-catalog` 会在 docs/ 存在时比对「文档 TSV ↔ 内嵌 TSV」，防两处漂移
（镜像里 docs/ 被 .dockerignore 排除，因此运行时只依赖内嵌版本）。

目录列（TSV）：`id | zh | en | domain | caliber | strength | boards | extras`
  * `id`        kebab-case 稳定标识，深链 `#tab=task&id=<id>`
  * `zh`/`en`   场景短名（≤20 字），EN 页直接用 `en`，不再翻译
  * `domain`    writing/language/research/code/math/data/industry/office/agent/multimodal/audio
  * `caliber`   preference / objective / mixed（口径码，展示文案见 *_LABELS）
  * `strength`  strong / medium / weak（证据强度码）
  * `boards`    逗号分隔的 category_id（**全部必须存在**；展示名从 tables[cid].name 取，禁止手抄标签）
  * `extras`    `-` 或逗号分隔 cid（首期全 `-`，字段保留）

算法
----
1. 每榜取 **全量行**（`SLICE=0` 表示不切片；`slice_n>0` 时只取前 N 行）；
2. 模型综合分 = 在出现的各榜名次的算术平均（**精确值**，不先四舍五入）；
3. 至少出现在 **2 张榜**（窗口内）才入选（`MIN_BOARDS`）；单榜第一 ≠ 场景最优；
4. 排序键 = (平均名次升序, 入选榜数降序, **模型名字典序**)；
5. 窗口过滤（ADR-002）由 `allowed_cids` 传入：不在窗口内的榜不参与合成，<2 榜即「证据不足」。

自检
----
    uv run task_defs.py --verify            # 任务场景Top30.md ↔ ui/data.json ↔ 重算 三方一致
    uv run task_defs.py --verify-catalog    # 文档 TSV ↔ 内嵌 TSV 一致（docs/ 缺失时跳过）
    uv run task_defs.py --dump              # 打印 50 场景摘要
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from display_fmt import display_model_name
from model_norm import (
    BARE_ALIAS_APPROVED,
    register_bare_param_aliases,
    register_date_bases,
)

HERE = Path(__file__).resolve().parent
RAW = HERE / "raw"
MD = HERE / "任务场景Top30.md"
DATA_JSON = HERE / "ui" / "data.json"
CATALOG_DOC = HERE / "docs" / "TASK-CATALOG-v2.md"

TOP = 30            # 报告展示行数（md 仍只写 Top30）
SLICE = 0           # 每榜参与合成的行数；0 = 全量（2026-11-14 Chief：不再切片）
DETAIL_N = TOP      # data.js 中保留 ev 明细的行数；第 31 名起只留 model/org/avg/n/rank
MIN_BOARDS = 2      # 入选门槛：至少出现在 2 张（窗口内）榜

# ─────────────────────────────────────────────────────────── 展示文案（码 → 中/英）
CALIBER_LABELS: dict[str, tuple[str, str]] = {
    "preference": ("偏好口径", "preference"),
    "objective": ("客观实测", "objective"),
    "mixed": ("混合口径", "mixed"),
}
STRENGTH_LABELS: dict[str, tuple[str, str]] = {
    # 只给强度本身，前缀由展示层加（md 写「证据强度：中」，UI 同理），
    # 避免「证据中」被误读成「证据在…中」
    "strong": ("强", "strong"),
    "medium": ("中", "medium"),
    "weak": ("弱", "weak"),
}
DOMAIN_LABELS: dict[str, tuple[str, str]] = {
    "writing": ("写作", "Writing"),
    "language": ("语言", "Language"),
    "research": ("研究检索", "Research"),
    "code": ("编程", "Code"),
    "math": ("数学推理", "Math & Reasoning"),
    "data": ("数据", "Data"),
    "industry": ("行业", "Industry"),
    "office": ("办公", "Office"),
    "agent": ("智能体", "Agent"),
    "multimodal": ("多模态", "Multimodal"),
    "audio": ("语音", "Audio"),
}

# ────────────────────────────────────────────── 唯一真源：50 场景 TSV（Architect 定稿）
CATALOG_TSV = """\
id	zh	en	domain	caliber	strength	boards	extras
writing-en	英文写作	English Writing	writing	preference	strong	arena_text_english,arena_text_style_control_english,arena_text_factuality_english,arena_text_instruction_following	-
writing-zh	中文写作	Chinese Writing	writing	preference	strong	arena_text_chinese,arena_text_style_control_chinese,arena_text_factuality_chinese,arena_text_longer_query	-
creative-writing	创意写作	Creative Writing	writing	preference	medium	arena_text_creative_writing,arena_text_style_control_creative_writing,arena_text_factuality_creative_writing	-
long-form	长文写作与长查询	Long-form Writing & Long Queries	writing	preference	strong	arena_text_longer_query,arena_text_style_control_longer_query,arena_text_factuality_longer_query,llmstats_bench_aa_lcr,llmstats_rank_long_context	-
instruction-following	指令遵循	Instruction Following	writing	mixed	strong	arena_text_instruction_following,arena_text_style_control_instruction_following,arena_text_factuality_instruction_following,llmstats_bench_ifeval,llmstats_rank_instruction_following	-
factuality	事实性与纠错	Factuality & Error Correction	writing	mixed	strong	arena_text_factuality_overall,arena_text_factuality_english,arena_search_factuality_overall,llmstats_bench_simpleqa,arena_text_factuality_hard_prompts_english	-
multilingual-writing	多语言写作	Multilingual Writing	language	preference	strong	arena_text_non_english,arena_text_english,arena_text_chinese,arena_text_french,arena_text_german,arena_text_spanish,arena_text_japanese,arena_text_korean	-
multilingual-qa	多语言问答	Multilingual Q&A	language	mixed	strong	arena_text_factuality_non_english,arena_text_factuality_french,arena_text_factuality_german,arena_text_factuality_japanese,arena_text_factuality_korean,arena_text_factuality_spanish,arena_text_factuality_russian	-
east-asian-langs	日韩语言任务	Japanese & Korean Language Tasks	language	preference	strong	arena_text_japanese,arena_text_korean,arena_text_style_control_japanese,arena_text_style_control_korean,arena_text_factuality_japanese,arena_text_factuality_korean	-
european-langs	欧洲语言任务	European Language Tasks	language	preference	strong	arena_text_french,arena_text_german,arena_text_spanish,arena_text_russian,arena_text_polish,arena_text_style_control_french,arena_text_style_control_german,arena_text_style_control_spanish	-
web-search	联网检索与研究	Web Search & Research	research	mixed	strong	arena_search_overall,arena_search_style_control_overall,arena_search_factuality_overall,llmstats_rank_search,llmstats_bench_browsecomp	-
deep-research	复杂浏览与深度研究	Complex Browsing & Deep Research	research	mixed	strong	llmstats_bench_browsecomp,arena_search_factuality_overall,official_hkust-nlp-toolathlon,llmstats_rank_search,official_agents-last-exam-agents-last-exam	-
document-qa	文档问答与信息抽取	Document Q&A & Extraction	research	objective	strong	official_llamaindex-extractbench,official_llamaindex-parsebench,official_allenai-olmocr-bench,official_paddlepaddle-real5-omnidocbench	-
knowledge-qa	百科知识问答	General Knowledge Q&A	research	objective	strong	official_tiger-lab-mmlu-pro,llmstats_bench_mmlu_pro,official_cais-hle,llmstats_bench_humanity_s_last_exam,llmstats_rank_knowledge,llmstats_bench_mmlu	-
code-generation	通用代码生成	General Code Generation	code	mixed	medium	llmstats_rank_code,arena_text_coding,arena_text_style_control_coding	-
code-fix	代码修复与缺陷解决	Bug Fixing & Issue Resolution	code	objective	strong	official_swe-bench-swe-bench-verified,llmstats_bench_swe_bench_verified,official_swe-bench-swe-bench-multilingual,llmstats_bench_swe_bench_multilingual,official_scaleai-swe-bench-pro,llmstats_bench_swe_bench_pro	-
code-agent	编程与终端 Agent	Coding & Terminal Agents	code	objective	strong	official_datacurve-deep-swe,llmstats_bench_deepswe_1_1,official_harborframework-terminal-bench-2-1,llmstats_bench_terminal_bench_2_1,llmstats_rank_agents	-
polyglot-code	多语言代码编辑	Polyglot Code Editing	code	objective	strong	llmstats_bench_aider_polyglot,llmstats_bench_swe_bench_multilingual,cwe_bench_v2,llmstats_rank_code,llmstats_bench_humaneval	-
code-security	安全编码与漏洞修复	Secure Coding & Vulnerability Fixing	code	objective	medium	cwe_bench_v2,llmstats_rank_safety,llmstats_rank_code	-
frontend-web	前端与网页开发	Frontend & Web Development	code	mixed	strong	arena_webdev_overall,arena_webdev_webdev_react,arena_webdev_webdev_html,llmstats_rank_frontend_development	-
scientific-code	科研与科学计算代码	Scientific & Research Code	code	objective	strong	llmstats_bench_scicode,official_google-physical-engineerings-last-exam,llmstats_rank_science,llmstats_rank_physics,official_internscience-researchclawbench	-
math-competition	竞赛数学	Competition Math	math	objective	strong	official_matharena-aime-2026,official_matharena-hmmt-feb-2026,llmstats_bench_aime_2026,llmstats_bench_math,llmstats_rank_math,llmstats_bench_aime_2025	-
math-basic	基础数学应用	Elementary Math Applications	math	mixed	medium	llmstats_bench_gsm8k,arena_text_math,arena_text_factuality_math	-
science-reasoning	科学推理	Scientific Reasoning	math	objective	strong	official_idavidrein-gpqa,llmstats_bench_gpqa,llmstats_bench_supergpqa,official_cais-hle,llmstats_rank_reasoning,official_google-physical-engineerings-last-exam	-
abstract-reasoning	抽象与空间推理	Abstract & Spatial Reasoning	math	objective	medium	llmstats_bench_arc_agi_v2,llmstats_bench_livebench,llmstats_rank_spatial_reasoning	-
general-reasoning	通用推理	General Reasoning	math	mixed	strong	llmstats_rank_reasoning,llmstats_rank_general,llmstats_bench_livebench,arena_text_hard_prompts,arena_text_expert	-
tabular-analysis	表格数据分析	Tabular Data Analysis	data	mixed	medium	llmstats_rank_structured_output,llmstats_rank_reasoning,llmstats_rank_general	-
data-viz	数据可视化	Data Visualization	data	mixed	strong	openrouter_design_arena_models_dataviz,openrouter_design_arena_models_svg,arena_vision_diagram,arena_webdev_webdev	-
retrieval-rag	检索增强与语义召回	Retrieval & Semantic Search	data	objective	strong	mteb_eng_mean,mteb_retrieval_mean,official_mteb-bright,official_mteb-arguana,llmstats_rank_search,llmstats_bench_browsecomp	-
finance-quant	金融建模与量化分析	Financial Modeling & Quant Analysis	industry	mixed	strong	llmstats_bench_finance_agent_v2,llmstats_rank_finance,arena_text_industry_business_and_management_and_financial_operations,llmstats_bench_tau3_banking,llmstats_rank_math,llmstats_bench_math,llmstats_rank_economics,llmstats_bench_gsm8k	-
legal	法律文书与合规	Legal Drafting & Compliance	industry	mixed	strong	arena_text_industry_legal_and_government,arena_text_factuality_industry_legal_and_government,official_joelniklaus-lexam-hard,official_lexam-benchmark-lexam,official_crosbylegal-redlinebench	-
healthcare	医疗健康咨询	Healthcare & Medical Q&A	industry	mixed	strong	arena_text_industry_medicine_and_healthcare,arena_text_factuality_industry_medicine_and_healthcare,llmstats_rank_healthcare,llmstats_rank_biology	-
education	教学与作业辅导	Tutoring & Homework Help	industry	mixed	strong	arena_vision_homework,arena_vision_style_control_homework,llmstats_bench_mmlu_pro,arena_vision_diagram	-
science-research	科研辅助	Research Assistance	industry	objective	strong	official_internscience-researchclawbench,official_google-physical-engineerings-last-exam,llmstats_rank_science,llmstats_rank_physics,llmstats_bench_scicode	-
business-ops	商业分析与运营	Business Analysis & Operations	industry	preference	medium	arena_text_industry_business_and_management_and_financial_operations,arena_text_factuality_industry_business_and_management_and_financial_operations,arena_text_style_control_industry_business_and_management_and_financial_operations	-
meeting-notes	会议纪要与摘要	Meeting Notes & Summarization	office	mixed	medium	arena_document_overall,arena_document_style_control_overall,arena_search_factuality_overall	-
slides	演示文稿生成	Presentation Generation	office	preference	strong	openrouter_design_arena_agents_pptxslides,openrouter_design_arena_agents_htmlslides,openrouter_design_arena_agents_agenticslides,openrouter_design_arena_agents_python_pptxslides,openrouter_design_arena_agents_agentichtmlslides	-
spreadsheets	电子表格与办公自动化	Spreadsheets & Office Automation	office	preference	strong	openrouter_design_arena_agents_spreadsheet,openrouter_design_arena_agents_pdf,openrouter_design_arena_agents_pptxslides,openrouter_design_arena_agents_webapps	-
pdf-workflow	PDF 与表单处理	PDF & Form Processing	office	objective	medium	official_allenai-olmocr-bench,official_paddlepaddle-real5-omnidocbench,official_delores-lin-mdpbench	-
tool-calling	函数调用与工具使用	Function Calling & Tool Use	agent	objective	strong	llmstats_bench_bfcl_v4,llmstats_rank_tool_calling,llmstats_bench_mcp_atlas,llmstats_bench_toolathlon	-
computer-use	GUI 与计算机操作 Agent	GUI & Computer-use Agents	agent	objective	strong	llmstats_bench_osworld_verified,llmstats_bench_screenspot_pro,arena_webdev_overall,llmstats_rank_agents	-
terminal-agent	终端与系统操作	Terminal & System Operations	agent	objective	strong	official_harborframework-terminal-bench-2-1,official_harborframework-terminal-bench-2-0,official_harborframework-terminal-bench,official_harborframework-terminal-bench-science,llmstats_bench_terminal_bench_2_1,llmstats_bench_terminal_bench_2,official_intelligencelab-long-horizon-terminal-bench,llmstats_rank_agents	-
long-horizon	长程任务协调编排	Long-horizon Orchestration	agent	mixed	strong	official_intelligencelab-long-horizon-terminal-bench,official_mercor-apex-agents,official_agents-last-exam-agents-last-exam,official_harborframework-terminal-bench-2-1,official_internlm-wildclawbench,official_hkust-nlp-toolathlon	-
customer-service	客服与对话 Agent	Customer Service Agents	agent	mixed	strong	llmstats_bench_tau2_retail,llmstats_bench_tau2_telecom,llmstats_bench_tau3_banking,arena_agent_steerability,arena_agent_praise_complaint	-
vision-understanding	图像理解与 VQA	Image Understanding & VQA	multimodal	mixed	strong	arena_vision_overall,arena_vision_style_control_overall,llmstats_rank_vision,llmstats_bench_mmmu_pro	-
ocr-doc	OCR 与图表解析	OCR & Diagram Parsing	multimodal	mixed	strong	arena_vision_ocr,arena_vision_style_control_ocr,llmstats_bench_charxiv_r,arena_vision_diagram	-
image-generation	文生图	Text-to-Image Generation	multimodal	preference	strong	arena_text_to_image_overall,arena_text_to_image_photorealistic,arena_text_to_image_art,arena_text_to_image_commercial_design,arena_text_to_image_cartoon	-
image-edit	图像编辑	Image Editing	multimodal	preference	strong	arena_image_edit_overall,arena_image_edit_agentic,arena_image_edit_multi_image_edit,arena_image_edit_multi_image_edit_agentic	-
video	视频生成与理解	Video Generation & Understanding	multimodal	mixed	strong	arena_text_to_video_overall,arena_image_to_video_overall,arena_video_edit_overall,vbench_t2v_total	-
speech	语音识别与理解	Speech Recognition & Understanding	audio	objective	strong	asr_en_main,asr_multilingual,official_hf-audio-open-asr-leaderboard,official_artpark-iisc-vaani-benchmark-v1-0,tts_en_main	-
"""


def parse_catalog(tsv: str = CATALOG_TSV) -> list[dict]:
    """TSV → TASKS（唯一真源解析；字段与目录 §2 契约一一对应）。"""
    tasks: list[dict] = []
    for line in tsv.strip().splitlines():
        line = line.rstrip("\n")
        if not line.strip() or line.startswith("id\t"):
            continue
        cols = line.split("\t")
        if len(cols) != 8:
            raise SystemExit(f"目录 TSV 列数不对（{len(cols)}≠8）：{line[:60]}")
        tid, zh, en, domain, caliber, strength, boards, extras = (c.strip() for c in cols)
        def _ids(cell: str) -> list[str]:
            return [] if cell in ("-", "") else [x.strip() for x in cell.split(",") if x.strip()]
        tasks.append({
            "id": tid, "title": zh, "title_en": en,
            "domain": domain, "caliber": caliber, "strength": strength,
            "boards": _ids(boards), "extras": _ids(extras),
        })
    ids = [t["id"] for t in tasks]
    if len(ids) != len(set(ids)):
        dup = sorted({i for i in ids if ids.count(i) > 1})
        raise SystemExit(f"目录 id 重复：{dup}")
    return tasks


TASKS: list[dict] = parse_catalog()


def derive_strength(n_effective: int) -> str:
    """按**实际参与**的榜数派生证据强度（Architect 定稿口径 A，2026-11-12）。

    ≥4 张 → strong；3 张 → medium；≤2 张 → weak。
    口径（客观 / 偏好 / 混合）由 `caliber` 字段独立承载，不再参与强度判定
    —— 早期版本把「含客观实测」塞进 strong 条件，会让纯偏好场景被系统性低估。

    `n_effective` 必须是「真有模型进入合成结果」的榜数，否则会重演
    「在册不参与 → 强度虚高」。
    """
    if n_effective >= 4:
        return "strong"
    if n_effective == 3:
        return "medium"
    return "weak"

def sync_catalog_from_doc() -> int:
    """把 docs/TASK-CATALOG-v2.md 的 ```tsv 块写回内嵌 CATALOG_TSV（唯一真源迁移用）。"""
    if not CATALOG_DOC.is_file():
        print(f"错误：找不到 {CATALOG_DOC}")
        return 1
    text = CATALOG_DOC.read_text(encoding="utf-8")
    m = re.search(r"```tsv\n(.*?)```", text, flags=re.S)
    if not m:
        print("错误：文档里没找到 ```tsv 代码块")
        return 1
    rows = [ln for ln in m.group(1).strip("\n").splitlines() if ln.strip()]
    if len(rows) < 2:
        print("错误：TSV 为空")
        return 1
    new_block = 'CATALOG_TSV = """\\\n' + "\n".join(rows) + '\n"""'
    src = Path(__file__).read_text(encoding="utf-8")
    pat = re.compile(r'CATALOG_TSV = """\\\n.*?\n"""', re.S)
    if not pat.search(src):
        print("错误：源码里没找到 CATALOG_TSV 块")
        return 1
    Path(__file__).write_text(pat.sub(new_block, src, count=1), encoding="utf-8")
    print(f"已同步：{len(rows) - 1} 个场景（来自 {CATALOG_DOC.name}）")
    print("请重新运行 build_task_matrix.py 与 build_ui_data.py（或 refresh_data.py --no-fetch）")
    return 0


def numbered_title(index: int, task: dict) -> str:
    """md 侧标题：`1）英文写作`（序号从 1 起）。"""
    return f"{index}）{task['title']}"


def _label(table: dict[str, tuple[str, str]], code: str, lang: int = 0) -> str:
    return table.get(code, (code, code))[lang]


def caliber_zh(code: str) -> str:
    return _label(CALIBER_LABELS, code, 0)


def strength_zh(code: str) -> str:
    return _label(STRENGTH_LABELS, code, 0)


def domain_zh(code: str) -> str:
    return _label(DOMAIN_LABELS, code, 0)


def compute_task(tables_by_id: dict[str, dict], task: dict,
                 allowed_cids: set[str] | None = None, top: int = DETAIL_N,
                 slice_n: int = SLICE) -> dict:
    """单场景合成榜（全量达标模型）。`allowed_cids=None` 表示不过滤（UI 全量预算）。

    `slice_n=0` 表示每榜取全量行；`top` 是**明细阈值**：第 1..top 名保留 `ev` 证据，
    第 top+1 名起压缩为 `model/org/avg/n/rank`（data.js 体积控制）。
    """
    agg: dict[str, dict] = {}
    used: list[str] = []
    board_dupes: dict[str, int] = {}
    for cid in task["boards"]:
        if allowed_cids is not None and cid not in allowed_cids:
            continue
        t = tables_by_id.get(cid)
        if not t:
            continue
        used.append(cid)
        # ── 榜内去重（QA 2026-11-12 Major；Chief 定）──
        # 同一张榜的 top 切片里同名模型可能出现多行（如 rh_swe_bench_verified：
        # 30 行仅 11 个模型）。先按模型只保留**最佳名次**一行，再进入合成，
        # 这样 `n = len(ev)` 就是「不同榜数」，MIN_BOARDS 门槛才真实。
        best: dict[str, dict] = {}
        board_rows = t.get("rows") or []
        if slice_n:
            board_rows = board_rows[:slice_n]
        for r in board_rows:
            # 兼容 raw 层 (rank/model/organization) 与 data.js 层 (r/m/o)；UI 层优先 raw 原名，
            # 避免 display 名再做一次归一化造成任务合成与 md 真源不一致。
            rank = r.get("rank", r.get("r"))
            raw_model = r.get("model", r.get("raw") or r.get("m"))
            if rank is None or raw_model in (None, ""):
                continue
            # 与 JS windowTaskView 同口径：按**展示名**聚合（不同 org/raw 的同一展示名先合并），
            # 同一榜内只保留最佳名次；这样 Python 与浏览器逐行一致。
            model = display_model_name(raw_model, r.get("organization", r.get("o")))
            prev = best.get(model)
            if prev is None or rank < prev.get("rank", 10 ** 9):
                if prev is not None:
                    board_dupes[cid] = board_dupes.get(cid, 0) + 1
                best[model] = {"rank": rank, "org": r.get("organization", r.get("o"))}
            else:
                board_dupes[cid] = board_dupes.get(cid, 0) + 1
        for model, info in best.items():
            item = agg.setdefault(model, {"model": model,
                                          "org": info["org"],
                                          "ranks": [], "ev": []})
            item["ranks"].append(info["rank"])
            # ev 只留 (榜 cid, 该榜名次)：榜名由前端按 cid 查 tasks[].boards[]，
            # 50 场景 × Top30 下重复的榜名字符串会白占百 KB
            item["ev"].append({"b": cid, "rank": info["rank"]})

    # 每个窗口内主榜对**合成结果**贡献了多少条证据（识别「同族不匹配」的死榜）
    multi = [v for v in agg.values() if len(v["ev"]) >= MIN_BOARDS]
    hits: dict[str, int] = {cid: 0 for cid in used}
    for v in multi:
        for e in v["ev"]:
            hits[e["b"]] = hits.get(e["b"], 0) + 1

    for v in multi:
        v["avg_exact"] = sum(v["ranks"]) / len(v["ranks"])
        v["avg"] = round(v["avg_exact"], 2)
        v["n"] = len(v["ev"])
    # 第三决胜键 = 模型名字典序：显式声明，md 与 UI 共用，杜绝「并列时各选各的」
    multi.sort(key=lambda v: (v["avg_exact"], -v["n"], str(v["model"])))
    for i, v in enumerate(multi, 1):
        v["rank"] = i
    # data.js：全部达标模型都发；第 top+1 名起去掉 ev 明细（体积控制），名次仍然是全量的。
    top_out = []
    for v in multi:
        if v["rank"] <= top:
            top_out.append(v)
        else:
            top_out.append({"model": v["model"], "org": v.get("org"),
                            "avg": v["avg"], "n": v["n"], "rank": v["rank"]})

    singles = [v for v in agg.values() if len(v["ev"]) == 1 and (v["ev"][0]["rank"] or 99) <= 3]
    singles.sort(key=lambda v: (v["ev"][0]["rank"], str(v["model"])))
    for v in singles[:5]:                     # 附注限 5 条（Chief 定：只作附注、不凑数）
        v["avg"] = None
        v["n"] = 1

    return {
        "id": task["id"],
        "title": task["title"],
        "title_en": task["title_en"],
        "caliber": task["caliber"],
        "caliber_zh": caliber_zh(task["caliber"]),
        "caliber_en": _label(CALIBER_LABELS, task["caliber"], 1),
        "strength": task["strength"],
        "strength_zh": strength_zh(task["strength"]),
        "strength_en": _label(STRENGTH_LABELS, task["strength"], 1),
        # 按「实参与榜数」派生的强度：与目录声明值不一致即为数据质量问题（见 md 附录）
        "strength_derived": derive_strength(
            len(used) - len([c for c, n in hits.items() if n == 0])),
        "strength_basis": len(used) - len([c for c, n in hits.items() if n == 0]),
        "domain": task["domain"],
        "domain_zh": domain_zh(task["domain"]),
        "domain_en": _label(DOMAIN_LABELS, task["domain"], 1),
        "boards": [{"id": cid} for cid in task["boards"]],
        "used_cids": used,
        "board_hits": hits,
        "board_dupes": {k: v for k, v in board_dupes.items() if v},
        "dead_boards": [c for c, n in hits.items() if n == 0],
        "n_boards": len(used),
        "top": top_out,
        "top_total": len(multi),
        "single": singles[:5],
        "extras": [{"board": cid} for cid in task["extras"]],
    }


def compute_all(tables_by_id: dict[str, dict],
                allowed_cids: set[str] | None = None) -> list[dict]:
    return [compute_task(tables_by_id, t, allowed_cids) for t in TASKS]


# ────────────────────────────────────────────────────────────── 构建期断言
def assert_ui_tasks_consistent(tasks_json: list[dict],
                               tables_by_id: dict[str, dict]) -> None:
    """构建期断言：data.js 的 tasks 必须与「同一真源重算结果」逐项一致，否则失败。

    覆盖：场景清单（id/顺序）、每场景**全量**合成榜的成员与顺序、平均名次、榜数、名次；
    前 `DETAIL_N` 名逐字段（含 ev 证据）比对，其余为紧凑行（只比 model/org/avg/n/rank）。
    """
    expected = compute_all(tables_by_id)
    if len(tasks_json) != len(expected):
        raise SystemExit(f"场景清单不一致：data.js {len(tasks_json)} 个 vs 真源 {len(expected)} 个")
    for got, exp in zip(tasks_json, expected):
        if got.get("id") != exp["id"]:
            raise SystemExit(f"场景顺序不一致：{got.get('id')} vs {exp['id']}")
        gt, et = got.get("top") or [], exp["top"]
        if len(gt) != len(et):
            raise SystemExit(f"[{exp['id']}] 合成榜长度不一致：{len(gt)} vs {len(et)}")
        for a, b in zip(gt, et):
            if (a.get("model") != b["model"] or a.get("rank") != b["rank"]
                    or a.get("n") != b["n"] or abs(float(a.get("avg") or 0) - b["avg"]) > 1e-9):
                raise SystemExit(
                    f"[{exp['id']}] 第 {b['rank']} 名不一致："
                    f"data.js={a.get('model')}/{a.get('avg')}/{a.get('n')} vs "
                    f"真源={b['model']}/{b['avg']}/{b['n']}")
            if b["rank"] <= DETAIL_N:
                if (a.get("ev") or []) != (b.get("ev") or []):
                    raise SystemExit(f"[{exp['id']}] 第 {b['rank']} 名 ev 证据不一致")
                if a.get("org") != b.get("org"):
                    raise SystemExit(f"[{exp['id']}] 第 {b['rank']} 名 org 不一致")
            elif a.get("ev"):
                raise SystemExit(f"[{exp['id']}] 第 {b['rank']} 名不应带 ev 明细（体积契约）")
        if got.get("top_total") not in (None, exp.get("top_total")):
            raise SystemExit(f"[{exp['id']}] top_total 不一致："
                             f"{got.get('top_total')} vs {exp.get('top_total')}")
        if [x.get("id") for x in (got.get("boards") or [])] != [x["id"] for x in exp["boards"]]:
            raise SystemExit(f"[{exp['id']}] 榜单清单与真源不一致")
    print(f"  ✓ 场景定义一致性断言通过：{len(expected)} 个场景全量合成榜与真源逐项一致"
          f"（前 {DETAIL_N} 名含证据 / 其余紧凑）")



def assert_n_equals_boards(tasks_json: list[dict]) -> None:
    """构建期断言：带证据行的 `n` 必须等于其证据里**不同榜**的个数。

    这只是不变量（去重后应当恒成立），真正的价值是防止未来有人把 `n` 改回「行数」。
    第 31 名起的紧凑行没有 ev，只能校验 `n >= MIN_BOARDS`（入选门槛）。
    """
    bad = []
    checked = compact = 0
    for t in tasks_json:
        for v in t.get("top") or []:
            ev = v.get("ev") or []
            if not ev:
                compact += 1
                if (v.get("n") or 0) < MIN_BOARDS:
                    bad.append(f"{t.get('id')}/{v.get('model')}: 紧凑行 n={v.get('n')} "
                               f"低于门槛 {MIN_BOARDS}")
                continue
            checked += 1
            if v.get("n") != len({e.get("b") for e in ev}):
                bad.append(f"{t.get('id')}/{v.get('model')}: n={v.get('n')} "
                           f"distinct={len({e.get('b') for e in ev})}")
    if bad:
        raise SystemExit("[n≠不同榜数] " + f"{len(bad)} 处：\n  " + "\n  ".join(bad[:10]))
    print(f"  ✓ n == 不同榜数 断言通过（{checked} 条带证据 / {compact} 条紧凑行按门槛校验）")


def report_dupe_board_rows(tables_by_id: dict[str, dict],
                           allowed_cids: set[str] | None = None) -> list[tuple[str, int, int]]:
    """榜内重复模型行**只告警不阻断**（Chief 决定：3 张 rh 表客观存在，硬断会误伤全站）。

    返回 [(cid, 切片内不同模型数, 重复行数)]，由 md 附录与构建日志展示。
    真正防复发的是 `assert_n_equals_boards()`：即使数据有重复行，
    `n` 也只按不同榜数计，数值不会虚高。
    """
    cited = sorted(tables_by_id)      # 全局扫描：数据问题一次性暴露全部 3 张 rh 表
    if allowed_cids is not None:
        cited = [c for c in cited if c in allowed_cids]
    out = []
    for cid in sorted(cited):
        t = tables_by_id.get(cid)
        if not t:
            continue
        rows = (t.get("rows") or [])
        if SLICE:
            rows = rows[:SLICE]
        names = [r.get("model", r.get("m")) for r in rows]
        names = [n for n in names if n]
        distinct = len(set(names))
        dupe = len(names) - distinct
        if dupe > 0:
            # 重复行多为「同一模型 × 不同 harness」的合法证据（Claude Code / OpenCode / Pi…），
            # 把 harness 个数一并报出来，Reviewer 才能判断影响面。
            # 兼容 raw 层（extra）与 data.js 层（x）两种行结构
            harness = {((r.get("extra") or r.get("x") or {}).get("harness")) for r in rows}
            harness = {h for h in harness if h}
            out.append((cid, distinct, dupe, len(harness) or None))
    if out:
        shown = "、".join(f"{c}({d}模型/{r}重复"
                          + (f"/{h}harness" if h else "") + ")" for c, d, r, h in out[:8])
        more = f" 等 {len(out)} 张" if len(out) > 8 else ""
        print(f"  ! 榜内重复模型行（只告警，合成层已按模型取最佳名次去重）：{len(out)} 张榜，"
              + shown + more)
    return out


# ────────────────────────────────────────────────────────────── 产物级自检
def _load_tables() -> dict[str, dict]:
    out = {}
    docs = []
    names = []
    alias_records = []
    for p in sorted(RAW.glob("*.json")):
        doc = json.loads(p.read_text(encoding="utf-8"))
        docs.append(doc)
        for t in doc.get("tables") or []:
            cid = str(t.get("category_id") or "")
            for r in t.get("rows") or []:
                n = str(r.get("model") or "").strip()
                if n:
                    names.append(n)
                    alias_records.append((n, cid))
    register_date_bases(names)
    register_bare_param_aliases(alias_records, approved=BARE_ALIAS_APPROVED)
    for doc in docs:
        for t in doc.get("tables") or []:
            out[t.get("category_id")] = t
    return out


def _parse_md() -> dict[str, list[str]]:
    """从《任务场景Top30.md》解析每个场景的 Top30 模型顺序。"""
    if not MD.is_file():
        raise SystemExit(f"找不到 {MD}")
    text = MD.read_text(encoding="utf-8")
    blocks = re.split(r"^## ", text, flags=re.M)[1:]
    out: dict[str, list[str]] = {}
    for b in blocks:
        head = b.splitlines()[0].strip()
        m = re.match(r"^\d+）(.+)$", head)
        if not m:
            continue
        title = m.group(1).strip()
        models: list[str] = []
        for line in b.splitlines():
            mm = re.match(r"^\|\s*\d+\s*\|\s*([^|]+?)\s*\|\s*[\d.]+\s*\|\s*\d+\s*\|", line)
            if mm:
                models.append(mm.group(1).strip())
        out[title] = models
    return out


def _md_window_cutoff() -> str | None:
    """从 md 头部读取窗口截止日（build_task_matrix 会写「窗口 …（截止 YYYY-MM-DD）」）。"""
    try:
        head = MD.read_text(encoding="utf-8")[:400]
    except OSError:
        return None
    m = re.search(r"截止\s*(\d{4}-\d{2}-\d{2})", head)
    return m.group(1) if m else None


def verify(verbose: bool = False) -> int:
    tables = _load_tables()
    # md 是**窗口口径**（build_task_matrix 按 --window-months 过滤），ui/data.json 的 tasks 是
    # **全量口径**（前端切窗口时自己重算）。两者各自与对应口径的重算比对，而不是互相比。
    expected_full = compute_all(tables)
    cutoff = _md_window_cutoff()
    if cutoff:
        allowed = {cid for cid, tb in tables.items()
                   if str((tb or {}).get("as_of") or "")[:10] >= cutoff}
    else:
        allowed = set(tables)
    expected_window = compute_all(tables, allowed_cids=allowed)
    md = _parse_md()

    data = json.loads(DATA_JSON.read_text(encoding="utf-8")) if DATA_JSON.is_file() else {}
    ui_tasks = {t.get("title"): t for t in (data.get("tasks") or [])}

    bad = 0
    for exp, expw in zip(expected_full, expected_window):
        title = exp["title"]
        exp_top = exp["top"]
        expw_top = expw["top"]
        exp_models = [v["model"] for v in exp_top]
        expw_models = [v["model"] for v in expw_top]
        md_models = md.get(title)
        ui = ui_tasks.get(title)
        ui_top = (ui or {}).get("top") or []
        ui_models = [v["model"] for v in ui_top]
        ok = True
        # md 是窗口口径的 Top30 报告（报告口径未变）
        if md_models != expw_models[:TOP]:
            ok = False
        # data.json 是**全量口径**：逐项比对全部达标模型（前 DETAIL_N 名含 ev）
        if len(ui_top) != len(exp_top) or ui_models != exp_models:
            ok = False
        else:
            for a, b in zip(ui_top, exp_top):
                if (a.get("rank") != b["rank"] or a.get("n") != b["n"]
                        or abs(float(a.get("avg") or 0) - b["avg"]) > 1e-9):
                    ok = False
                    break
                if b["rank"] <= DETAIL_N:
                    if (a.get("ev") or []) != (b.get("ev") or []):
                        ok = False
                        break
                elif a.get("ev"):
                    ok = False
                    break
        bad += 0 if ok else 1
        if verbose or not ok:
            print(f"{'✓' if ok else '✗'} {title}")
            print(f"    真源·全量({len(exp_models)}): {exp_models[:6]}…")
            print(f"    真源·窗口 Top{TOP}({len(expw_models)}): {expw_models[:6]}…")
            print(f"    md  ({len(md_models or [])}): {(md_models or [])[:6]}…")
            print(f"    ui  ({len(ui_models)}): {ui_models[:6]}…")
    print(f"\n任务场景合成榜一致性：{len(expected_full) - bad}/{len(expected_full)} 通过"
          + ("" if bad == 0 else f"，{bad} 个不一致"))
    return 0 if bad == 0 else 1


def verify_catalog() -> int:
    """文档 §3 TSV ↔ 内嵌 CATALOG_TSV 一致（docs/ 缺失时跳过，镜像里不跑）。"""
    if not CATALOG_DOC.is_file():
        print(f"跳过：{CATALOG_DOC.name} 不存在（镜像内 docs/ 已排除）")
        return 0
    text = CATALOG_DOC.read_text(encoding="utf-8")
    m = re.search(r"```tsv\n(.*?)```", text, flags=re.S)
    if not m:
        print("✗ 文档里没找到 ```tsv 代码块")
        return 1
    doc_rows = [ln for ln in m.group(1).strip().splitlines() if ln.strip()]
    code_rows = [ln for ln in CATALOG_TSV.strip().splitlines() if ln.strip()]
    if doc_rows == code_rows:
        print(f"✓ 目录一致：文档 {len(doc_rows) - 1} 行 = 内嵌 {len(code_rows) - 1} 行")
        return 0
    only_doc = [r for r in doc_rows if r not in code_rows]
    only_code = [r for r in code_rows if r not in doc_rows]
    print(f"✗ 目录不一致：仅文档 {len(only_doc)} 行 / 仅内嵌 {len(only_code)} 行")
    for r in (only_doc + only_code)[:6]:
        print(f"    {r.split(chr(9))[0]}")
    return 1


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="任务场景定义自检（md ↔ data.json ↔ 重算）")
    ap.add_argument("--verify", action="store_true", help="对比三个来源的 Top30 是否逐项一致")
    ap.add_argument("--verify-catalog", action="store_true", help="文档 TSV ↔ 内嵌 TSV 一致性")
    ap.add_argument("--sync-catalog", action="store_true", help="从文档 TSV 重建内嵌 CATALOG_TSV")
    ap.add_argument("--dump", action="store_true", help="打印场景摘要")
    ap.add_argument("--verbose", action="store_true", help="打印每个场景的完整列表")
    a = ap.parse_args(argv)
    if a.verify:
        return verify(a.verbose)
    if a.verify_catalog:
        return verify_catalog()
    if a.sync_catalog:
        return sync_catalog_from_doc()

    slice_txt = f"切片 Top{SLICE}" if SLICE else "全量行"
    print(f"任务场景真源：{len(TASKS)} 个场景（每榜{slice_txt}，报告展示 Top{TOP}，"
          f"门槛 ≥{MIN_BOARDS} 榜）")
    by_dom: dict[str, int] = {}
    for i, t in enumerate(TASKS, 1):
        by_dom[t["domain"]] = by_dom.get(t["domain"], 0) + 1
        print(f"  {numbered_title(i, t)}　|　{t['title_en']}　|　{domain_zh(t['domain'])}"
              f"　|　{caliber_zh(t['caliber'])}　|　{len(t['boards'])} 榜")
    print("  域分布：" + "、".join(f"{domain_zh(k)} {v}" for k, v in by_dom.items()))
    return 0


if __name__ == "__main__":
    sys.exit(main())

