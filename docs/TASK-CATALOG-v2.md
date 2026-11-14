# TASK-CATALOG-v2 · 任务执行场景目录（50 场景 / Top30）

- 状态：设计定稿（2026-11-12，Architect）；**Backend 实现 `task_defs.py` 的唯一真源输入**
- 探测依据：`archive/probe-top30-2026-11-12.py`、`archive/probe-catalog-validate-2026-11-12.py`（实测输出见 §6）
- 范围：仅「任务执行 Top30」合成榜；**派工速查表（task_routes.py，40 场景）不动**，两者是独立功能

## 1. 设计原则

1. **通用化命名**：去掉具体物件（「写英文简历」→「英文写作」），场景名是「能力 × 用途」的动宾短语，不含特定产品/文件格式/人群；中英文名一一对应，EN 页无中文界面残留。
2. **榜单必须来自现有 318 张表**：本目录所有 cid 已实测存在于 `ui/data.json`（零引用不存在的表，见 §6 校验）。
3. **每场景 ≥3 张主榜**（最低 2 张），且主榜优先「同口径组合」：偏好配偏好、客观实测配客观实测；混合时口径标 `mixed` 并在 UI 明示。
4. **口径码而非自由文案**：`preference`（人类偏好/主观）、`objective`（官方基准/客观实测）、`mixed`。短串由 Frontend 字典翻译（zh/en），不把中文长句塞进数据层——配合本轮 EN 去中文化。
5. **证据强度只由实参与榜数决定**（v2 修订，2026-11-12）：`strong` = ≥4 张实际参与榜；`medium` = 3 张；`weak` = ≤2 张。客观/偏好/混合由 `caliber` 列独立承载，不二次编码进强度——纯偏好场景 8 张实参与榜按本规则为 `strong`（偏好口径内的强证据），caliber=preference 已明示其为偏好类。窗口内 <2 榜 → **证据不足态**（ADR-002 规则不变，与强度码独立）。
6. **跨源互证**：优先 HF 官方榜 + LLM Stats 同基准 + OpenRouter 指数/Arena 组合；不同量纲分数**只合成名次、不合成分数**（沿用现算法）。
7. **不手工维护榜标签**：`boards` 只给 cid；展示名从 `tables[cid].name` 取，禁止再手抄一份标签（审计 b1 教训）。
8. **停更榜不入主榜**：BigCodeBench / Big Code Models / OpenVLM / 三语种子榜等 10 张窗口外表（PROBE §2）一律不引用，避免默认 3 个月窗口下出现「证据不足」。
9. **模型命名空间必须能相交**（实测教训）：合成算法按**模型名精确匹配**统计「≥2 榜」，而 HF 官方榜用 `org/model`、LLM Stats 用裸名、OpenRouter 用小写 `org/model` slug——初版 3 个场景混搭后**零模型满足门槛**（探测见 §6）。规则：每个场景至少 2 张主榜属于同一命名族；OR 榜只与 OR 榜组官方场景（slides / spreadsheets / data-viz）。后续若启用跨源归一化匹配（QA backlog），可放宽此约束并重算。

## 2. 数据契约（Backend / Frontend 必须遵守）

**目录 TSV（§3）列**：`id | zh | en | domain | caliber | strength | boards | extras`

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | kebab-case 唯一 | 深链 `#tab=task&id=<id>` 稳定标识；旧 5 场景中 `resume-en`→`writing-en`、`report-zh`→`writing-zh`、`research-collect`→`document-qa`/`web-search`、`quant-finance`→`finance-quant`、`long-horizon`→`long-horizon` 泛化迁移，旧 id 不保留兼容（本轮用户要求命名普适化） |
| `zh` / `en` | 短名 | 场景名，≤20 字；Frontend 直接展示，不再自行翻译 |
| `domain` | 枚举 | `writing/language/research/code/math/data/industry/office/agent/multimodal/audio`——UI 分组与搜索用 |
| `caliber` | 枚举 | `preference/objective/mixed`；UI 口径 pill 由字典翻译 |
| `strength` | 枚举 | `strong/medium/weak`；UI 证据强度标记 |
| `boards` | 逗号分隔 cid | **主榜**，参与合成；全部必须存在 |
| `extras` | `-` 或 cid 列表 | 首期全部 `-`（补充证据榜不做）；字段保留供后续扩展 |

**算法参数（2026-11-14 更新：每榜不再切片）**：

```
SLICE = 0           # 0 = 每榜取全量行参与合成（历史：曾为 30）
DISPLAY_TOP = 30    # md 报告展示 Top30；data.js 存全部达标模型
MIN_BOARDS = 2      # 至少出现在 2 张榜（窗口内）才入选；<2 榜 → 证据不足态
排序键 = (平均名次升序, 入选榜数降序, 模型名字典序)   # 第三决胜键不变
```

- 每榜取全量行后，各榜第 31 名起的模型也能进入合成榜：口径说明写「基于各榜全量行的平均名次」，避免与旧 Top10/Top30 切片报告混淆。
- data.js 里 `tasks[].top` 存全部达标模型；前 30 名带 `ev` 证据，第 31 名起只留 `model/org/avg/n/rank`（体积控制）。
- 输出不足 30 名时按实际数量展示并标注「N 个模型达到 ≥2 榜门槛」，**不补零、不虚构名次**。
- `task_defs --verify` 三方一致性校验：md 为窗口口径 Top30，data.json 为全量口径全部达标模型。
- md 报告文件名：《任务场景Top30.md》（报告仍只展示前 30 名；完整名次见界面「显示条数」）。

## 3. 场景目录（50 行 TSV，唯一真源）

```tsv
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
```

域分布：writing 6 / language 4 / research 4 / code 7 / math 5 / data 3 / industry 6 / office 4 / agent 5 / multimodal 5 / audio 1 = **50**。

## 4. 与既有功能的边界

- **派工速查表**（`task_routes.py` / `build_routing.py`，40 场景 + 首选/第2/第3）保持不动；任务执行 Top30 是「多榜平均名次」合成，两者口径不同，不共享场景清单。
- `task_defs.py` 仍是唯一真源：Backend 把 §3 TSV 转成 `TASKS`（或运行时解析 TSV，二选一，但**不得再手抄第二份清单**）；`build_task_matrix.py` / `build_ui_data.py` 继续 import，`--verify` 扩展到 50×Top30。
- 窗口：`allowed_cids` 语义不变（ADR-002）；窗口内主榜 <2 → 该场景显示「证据不足」并列出被过滤的榜，切「全部」恢复。
- EN 模式：`en` 字段与 `caliber/strength/domain` 码由 Frontend 字典翻译；TSV 的 zh 列在 EN 页**不渲染**；表格内模型名/来源名等数据本体保持原文（专有名词豁免）。

## 5. 验收标准（QA/Reviewer）

1. 目录 TSV 50 行、id 唯一、所有 cid 存在于 318 张表（校验脚本 0 错误）；
2. 每场景 ≥2 张窗口内主榜；默认 3 个月窗口下零「证据不足」（或明确列出有意为之的场景）；
3. `task_defs --verify` → 50/50 场景 × Top30 三方一致（含并列决胜：平均名次、入选榜数、模型名字典序）；
4. md 报告 50 场景、每场景最多 30 名；不足 30 名标注实际数量与门槛；
5. UI 场景选择器支持 domain 分组 + 搜索；深链 `#tab=task&id=<id>` 可直达；窗口切换后 Top30 重算；
6. EN 模式：CJK 正则全页扫描，任务名/口径 pill/强度/域名零中文残留（数据本体与专有名词豁免）；
7. 本地回归：旧 5 场景的 md/UI 由新目录替代，README 数字同步，不破坏 `--no-fetch` 幂等。

## 6. 探测依据（实测输出）

`uv run archive/probe-top30-2026-11-12.py`（代表性场景，board 切片 → 满足 ≥2 榜的模型数）：

```
writing-en             榜 5 | 缺失 [] | 窗口外 [] | 行数 [30,30,30,30,30]
    切片 10 → 12    切片 20 → 22    切片 30 → 34
code-fix               榜 6 | 缺失 [] | 窗口外 [] | 行数 [30,30,30,30,30,30]
    切片 10 → 16    切片 20 → 34    切片 30 → 49
instruction-following  榜 5 | 缺失 [] | 窗口外 [] | 行数 [30×5]
    切片 10 → 15    切片 20 → 27    切片 30 → 42
web-search             榜 5 | 缺失 [] | 窗口外 [] | 行数 [30×5]
    切片 10 → 18    切片 20 → 39    切片 30 → 54
slides                 榜 4 | 缺失 [] | 窗口外 [] | 行数 [8,25,9,29]
    切片 10 → 12    切片 20 → 18    切片 30 → 24
speech                 榜 6 | 缺失 [] | 窗口外 [] | 行数 [30,30,30,11,30,8]
    切片 10 → 4     切片 20 → 15    切片 30 → 18
```

→ **结论：保持切片 10 时 Top30 几乎填不满；SLICE=30 后大部分场景可达 30，slides/speech 等按实际数量展示并标注。**

`uv run archive/probe-catalog-validate-2026-11-12.py`（对 §3 TSV 全量校验，**最终版输出**）：

```
TSV 列: ['id','zh','en','domain','caliber','strength','boards','extras']
场景数: 50
id 唯一: True | 重复: []
不存在的 cid: 无
窗口内 <2 榜的场景: 无
切片30 后满足≥2榜模型数 <2 的场景: 无
domain 分布: writing 6 / language 4 / research 4 / code 7 / math 5 / data 3 / industry 6 / office 4 / agent 5 / multimodal 5 / audio 1
caliber 分布: preference 12 / mixed 21 / objective 17
strength 分布: strong 22 / medium 28
Top30 产出: min=13 max=54（达 30 名的场景 23/50，其余按实际数量展示并标注门槛）
产出最少: pdf-workflow 13 / computer-use 13 / knowledge-qa 15 / abstract-reasoning 16 / speech 18 / code-security 19
```

`uv run archive/probe-catalog-alts-2026-11-12.py`（零/低产出场景替代组合探测，被采用值加 ★）：

```
code-security/A        6 榜 → 19 ★        零产出根因抽样：
tabular-analysis/A     5 榜 → 24 ★        official 榜 m = 'ornith-ai/Ornith-1.5-397B'
spreadsheets/OR-only   4 榜 → 27 ★        llmstats 榜 m = 'Claude Fable 5'
retrieval-rag/A        6 榜 → 28 ★        openrouter 榜 m = 'anthropic/claude-opus-5.5'
terminal-agent/A       8 榜 → 33 ★        → 三族模型名互不相交，混搭必然零合成
computer-use/A         6 榜 → 13 ★
scientific-code/A      6 榜 → 22 ★
polyglot-code/A        7 榜 → 22 ★
finance-quant/mid     10 榜 → 45 ★
```


## 7. 修订记录（a+b，2026-11-12）
按 Chief 决策：剔除零贡献主榜、强度按实参与榜数重定级。
- **strength 规则（唯一口径）**：`strong` = 实参与 ≥4 榜；`medium` = 3 榜；`weak` = ≤2 榜。客观/偏好由 `caliber` 列独立承载，不在 strength 里二次编码（回答 Backend 的纯偏好场景规则问题：`multilingual-writing` / `european-langs` 8 张纯偏好实参与榜按本规则为 `strong`，口径差异由 caliber=preference 明示）。
- 剔除死榜 33 条（模型命名空间与同场景其余主榜不相交，精确匹配下永远无法贡献）：
  - `writing-en`: `llmstats_rank_writing`
  - `creative-writing`: `llmstats_rank_creativity`
  - `instruction-following`: `official_liquidai-ifstruct-v1-0`
  - `document-qa`: `arena_document_overall`
  - `code-generation`: `llmstats_bench_humaneval`
  - `code-generation`: `llmstats_bench_livecodebench_v6`
  - `polyglot-code`: `official_swe-bench-swe-bench-multilingual`
  - `code-security`: `official_collinear-ai-cwe-bench`
  - `code-security`: `official_futurema-evasionbench`
  - `code-security`: `official_harness-hub-safeagents-judge-bench`
  - `frontend-web`: `openrouter_design_arena_models_website`
  - `scientific-code`: `official_harborframework-terminal-bench-science`
  - `math-basic`: `official_openai-gsm8k`
  - `abstract-reasoning`: `official_mbzuai-longshot-bench`
  - `tabular-analysis`: `tabarena_elo`
  - `tabular-analysis`: `official_localllama-typed-decisions`
  - `finance-quant`: `official_matharena-aime-2026`
  - `finance-quant`: `official_localllama-typed-decisions`
  - `legal`: `llmstats_rank_legal`
  - `education`: `official_tiger-lab-mmlu-pro`
  - `business-ops`: `llmstats_rank_economics`
  - `business-ops`: `official_multimodalart-decision-index-leaderboard`
  - `meeting-notes`: `official_llamaindex-parsebench`
  - `pdf-workflow`: `openrouter_design_arena_agents_pdf`
  - `tool-calling`: `official_hkust-nlp-toolathlon`
  - `computer-use`: `official_likaixin-screenspot-pro`
  - `computer-use`: `official_meituan-longcat-wbench`
  - `long-horizon`: `llmstats_rank_agents`
  - `vision-understanding`: `official_mmmu-mmmu-pro`
  - `ocr-doc`: `official_allenai-olmocr-bench`
  - `video`: `official_mme-benchmarks-video-mme-v2`
  - `video`: `llmstats_rank_video`
  - `speech`: `llmstats_rank_audio`
- 被剔除榜不再计入「窗口内 N 张」徽标、合成与强度；原始清单保留于此，待将来启用跨源模型名归一化（QA backlog）后可重新评估纳入。

### 7.1 修订 2：重复行缺陷（QA Major，2026-11-12）

QA 实测发现 `task_defs.py` 旧合成按**证据行数**计数（`len(ev)`），同榜内重复模型行会虚增「入选榜数 n」、甚至让单榜重复行骗过 `MIN_BOARDS≥2`。实测全库 3 张榜在 top30 切片内含重复模型行：

| 榜 | 行数 / 不同模型 | 当前场景引用 |
|---|---|---|
| `rh_swe_bench_verified` | 30 / 11 | polyglot-code（已剔除） |
| `rh_swe_bench_pro_ansible` | 30 / 11 | 无（仅记录） |
| `rh_terminal_bench_2` | 2 / 1 | 无（仅记录） |

`rh_swe_bench_verified` 是 Red Hat Coding Agent 榜，同一模型在多个 harness（Claude Code / OpenCode / Codex…）下各有一行——**原始行是合法证据，不是脏数据**，因此不在 fetcher 层删行（保留溯源）。问题在合成层的计数口径。

**处置（Chief 决策）**：Backend 在 `task_defs.py` 先「每榜同模型只保留最佳名次」，再按不同榜数计 `n`/门槛/平均；构建期断言 `n == 不同榜数`，榜内重复只记告警附清单不判构建失败。本目录相应从 `polyglot-code` 剔除 `rh_swe_bench_verified`：它与该场景其余 5 张榜的模型名交集实测为 **0**，去重口径下贡献为零，属 §1 原则 9 的死榜。

**剔除后实测**（`archive/probe-dup-rows-2026-11-12.py`）：polyglot-code 主榜 5 张、5 张全部实参与、Top **13** 行（原 22 行中 9 行靠同榜重复入选）、强度按 A 规则仍为 `strong`，无需重定级。另两张 rh 表当前未被任何场景引用，记录备查即可。
