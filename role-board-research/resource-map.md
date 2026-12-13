# llm-rankings 榜单资源地图(一页版)

> **as_of 2026-12-09**(数据 = 2026-12-08 13:55 刷新批次)｜**只读研究**,未改任何 raw/csv/代码。
> 数据来源: `csv/all-rankings.csv`(42,564 行 / 335 类 / 9 组)、`raw/*.json`(9 源)、`build_report.py`、`model_norm.py`、`ui/data.js`。
> 复现命令: `uv run` 脚本内联见 §6;所有数字均为对上述文件实测。

## 0. 一页速览

- **总行数 42,564**(模型×榜单×名次/分数行),**类别 335**,**组 9**(arena-text/arena-media/llm-stats/official-bench/code-bench/audio-bench/misc-bench/openrouter/artificialanalysis)。
- **方向**:除 **5 个「越低越好」类**(3 个 ASR/TTS WER + `official_artpark-iisc-vaani-benchmark-v1-0` + `official_hf-audio-open-asr-leaderboard`)+ **2 个价格目录**外,**其余 328 类都是「高=强」**;`rank` 一律「1=该榜最强」。
- **度量**:327 类给**分数**,2 个价格目录给**排序名次**(按价格升序,非能力);无「纯名次」能力榜。
- **最大结构特征**:`arena_text_style_control_*`(29 类)是 `arena_text_*` 主榜的**风格控制副本**,`arena_vision_style_control_*`(11 类)同理 —— **做加权时必须去重,否则文本权重被放大一倍**。

## 1. 类别前缀全景表

| 前缀族 | 类别数 | 行数 | 覆盖模型数 | 测什么能力 | 方向 | 度量 |
|---|---:|---:|---:|---|---|---|
| `arena_text_style_control_` | 29 | 11,320 | 427 | LMArena 文本·风格控制(与主榜同能力的风格控制副本) | 高=强 | 分数 |
| `arena_text_to_image_` | 12 | 761 | 96 | LMArena 文生图(图像生成) | 高=强 | 分数 |
| `arena_text_to_video_` | 1 | 51 | 51 | LMArena 文生视频 | 高=强 | 分数 |
| `arena_text_factuality_` | 29 | 4,187 | 196 | LMArena 文本·事实性(含分行业/分语种) | 高=强 | 分数 |
| `arena_text_industry_` | 8 | 3,324 | 427 | LMArena 文本·分行业 | 高=强 | 分数 |
| `arena_text_hard_prompts` | 2 | 852 | 427 | LMArena 文本·难题 | 高=强 | 分数 |
| `arena_text_` | 19 | 7,144 | 427 | LMArena 文本主榜(综合/语种/主题) | 高=强 | 分数 |
| `arena_vision_style_control_` | 11 | 1,176 | 204 | LMArena 视觉理解·风格控制副本 | 高=强 | 分数 |
| `arena_vision_` | 11 | 1,176 | 204 | LMArena 视觉理解(多模态) | 高=强 | 分数 |
| `arena_webdev_` | 5 | 714 | 166 | LMArena 网页开发(UI 生成) | 高=强 | 分数 |
| `arena_image_edit_` | 4 | 166 | 65 | LMArena 图像编辑 | 高=强 | 分数 |
| `arena_image_to_video_` | 1 | 51 | 51 | LMArena 图生视频 | 高=强 | 分数 |
| `arena_video_edit_` | 1 | 12 | 12 | LMArena 视频编辑 | 高=强 | 分数 |
| `arena_agent_` | 5 | 381 | 81 | LMArena Agent(工具/终端行为) | 高=强 | 分数 |
| `arena_agent` | 1 | 78 | 78 | LMArena Agent 综合(无下划线 id) | 高=强 | 分数 |
| `arena_document_` | 2 | 96 | 48 | LMArena 文档处理 | 高=强 | 分数 |
| `arena_search_` | 3 | 133 | 45 | LMArena 检索/联网 | 高=强 | 分数 |
| `llmstats_bench_` | 40 | 2,410 | 389 | LLM Stats 单基准实测 | 高=强 | 分数 |
| `llmstats_rank_` | 30 | 1,403 | 291 | LLM Stats 跨榜综合(TrueSkill) | 高=强 | 分数 |
| `official_` | 63 | 1,555 | 632 | HF 官方/社区 benchmark 榜(单榜) | 高=强(混) | 分数 |
| `openrouter_design_arena_agents_` | 17 | 524 | 75 | Design Arena · Agent 产线 | 高=强 | 分数 |
| `openrouter_design_arena_models_` | 11 | 869 | 125 | Design Arena · 模型产线 | 高=强 | 分数 |
| `openrouter_aa_` | 1 | 79 | 79 | AA 指数(经 OpenRouter 转存) | 高=强 | 分数 |
| `openrouter_` | 1 | 471 | 471 | OpenRouter 目录/价格 | 低=强 | 名次(价格序) |
| `mteb_` | 2 | 636 | 381 | MTEB 文本嵌入/检索 | 高=强 | 分数 |
| `bigcodebench_` | 3 | 391 | 158 | BigCodeBench 代码生成 | 高=强 | 分数 |
| `bigcode_` | 1 | 60 | 60 | BigCode(HumanEval/MultiPL-E) | 高=强 | 分数 |
| `rh_` | 3 | 62 | 11 | Red Hat SWE/Terminal bench | 高=强 | 分数 |
| `swe_arena_` | 2 | 31 | 31 | SWE-Arena 竞技场 | 高=强 | 分数 |
| `cwe_` | 1 | 13 | 13 | CWE-Bench(安全编码) | 高=强 | 分数 |
| `asr_` | 2 | 60 | 49 | 语音识别(ASR, WER) | 低=强 | 分数 |
| `tts_` | 1 | 30 | 30 | 语音合成(TTS, WER) | 低=强 | 分数 |
| `opennli_` | 1 | 56 | 56 | OpenNLI 自然语言推理 | 高=强 | 分数 |
| `tabarena_` | 1 | 114 | 114 | TabArena 表格 ML | 高=强 | 分数 |
| `vbench_` | 1 | 75 | 75 | VBench 视频生成 | 高=强 | 分数 |
| `openvlm_` | 1 | 30 | 30 | OpenVLM 视觉模型榜 | 高=强 | 分数 |
| `aa_` | 9 | 2,073 | 491 | Artificial Analysis(指数/价格/性能) | 高=强(混) | 分数(混) |

**代表类别**(每族给 2–3 个真实 category_id):

- `arena_text_style_control_` → `arena_text_style_control_overall`, `arena_text_style_control_english`, `arena_text_style_control_instruction_following`
- `arena_text_to_image_` → `arena_text_to_image_overall`, `arena_text_to_image_art`, `arena_text_to_image_photorealistic`
- `arena_text_to_video_` → `arena_text_to_video_overall`
- `arena_text_factuality_` → `arena_text_factuality_overall`, `arena_text_factuality_exclude_ties`, `arena_text_factuality_hard_prompts`
- `arena_text_industry_` → `arena_text_industry_software_and_it_services`, `arena_text_industry_writing_and_literature_and_language`, `arena_text_industry_entertainment_and_sports_and_media`
- `arena_text_hard_prompts` → `arena_text_hard_prompts`, `arena_text_hard_prompts_english`
- `arena_text_` → `arena_text_overall`, `arena_text_english`, `arena_text_instruction_following`
- `arena_vision_style_control_` → `arena_vision_style_control_overall`, `arena_vision_style_control_english`, `arena_vision_style_control_chinese`
- `arena_vision_` → `arena_vision_overall`, `arena_vision_english`, `arena_vision_chinese`
- `arena_webdev_` → `arena_webdev_overall`, `arena_webdev_webdev`, `arena_webdev_webdev_html`
- `arena_image_edit_` → `arena_image_edit_overall`, `arena_image_edit_multi_image_edit`, `arena_image_edit_agentic`
- `arena_image_to_video_` → `arena_image_to_video_overall`
- `arena_video_edit_` → `arena_video_edit_overall`
- `arena_agent_` → `arena_agent_bash_reliability`, `arena_agent_task_outcome_explicit`, `arena_agent_steerability`
- `arena_agent` → `arena_agent`
- `arena_document_` → `arena_document_overall`, `arena_document_style_control_overall`
- `arena_search_` → `arena_search_overall`, `arena_search_style_control_overall`, `arena_search_factuality_overall`
- `llmstats_bench_` → `llmstats_bench_gpqa`, `llmstats_bench_mmlu_pro`, `llmstats_bench_swe_bench_verified`
- `llmstats_rank_` → `llmstats_rank_math`, `llmstats_rank_reasoning`, `llmstats_rank_chat`
- `official_` → `official_tiger-lab-mmlu-pro`, `official_idavidrein-gpqa`, `official_swe-bench-swe-bench-verified`
- `openrouter_design_arena_agents_` → `openrouter_design_arena_agents_mobileapps`, `openrouter_design_arena_agents_webapps`, `openrouter_design_arena_agents_fullstack`
- `openrouter_design_arena_models_` → `openrouter_design_arena_models_website`, `openrouter_design_arena_models_codecategories`, `openrouter_design_arena_models_gamedev`
- `openrouter_aa_` → `openrouter_aa_intelligence`
- `openrouter_` → `openrouter_price_catalog`
- `mteb_` → `mteb_retrieval_mean`, `mteb_eng_mean`
- `bigcodebench_` → `bigcodebench_complete`, `bigcodebench_instruct`, `bigcodebench_elo`
- `bigcode_` → `bigcode_models_multipl_e`
- `rh_` → `rh_swe_bench_verified`, `rh_swe_bench_pro_ansible`, `rh_terminal_bench_2`
- `swe_arena_` → `swe_arena_model`, `swe_arena_agent`
- `cwe_` → `cwe_bench_v2`
- `asr_` → `asr_en_main`, `asr_multilingual`
- `tts_` → `tts_en_main`
- `opennli_` → `opennli_overall`
- `tabarena_` → `tabarena_elo`
- `vbench_` → `vbench_t2v_total`
- `openvlm_` → `openvlm_leaderboard_main`
- `aa_` → `aa_price_catalog`, `aa_performance`, `aa_strategy_and_ops`

## 2. 九个 raw 源清单

所有源共用行结构 `{model, organization, rank, score, extra}`;表结构 `{category_id, category_name, metric, source_name, source_url, as_of, rows[]}`。

| 文件 | group | 抓的是什么 | 表数 | 行数 | generated_at | 失败源 | degraded |
|---|---|---|---:|---:|---|---:|---|
| `arena-media.json` | arena-media | LMArena 多模态(视觉理解/文生图/图像编辑/视频/webdev/文档/检索, 47 表) | 47 | 4,137 | 2026-12-08T13:52:59+08:00 | 0 | 否 |
| `arena-text.json` | arena-text | LMArena 文本竞技场(主榜+风格控制+事实性+分行业+分语种, 98 表) | 98 | 27,515 | 2026-12-08T13:52:59+08:00 | 0 | 否 |
| `artificialanalysis.json` | artificialanalysis | Artificial Analysis 免费档(智能/工程/金融/法律/医疗/经济/战略 7 指数 + 价格 + 性能, 9 表) | 9 | 2,073 | 2026-12-08T13:53:59+08:00 | 0 | 否 |
| `audio-bench.json` | audio-bench | 语音(ASR 英/多语、TTS 英, 3 表) | 3 | 90 | 2026-11-07T16:35:13+08:00 | 0 | 否 |
| `code-bench.json` | code-bench | 代码专项(BigCodeBench/BigCode/SWE-Arena/RedHat/CWE, 10 表) | 10 | 557 | 2026-11-13T22:59:56+08:00 | 2 | 否 |
| `llm-stats.json` | llm-stats | LLM Stats(30 张跨榜综合 TrueSkill + 40 张单基准实测, 70 表) | 70 | 3,813 | 2026-12-08T13:55:30+08:00 | 0 | 否 |
| `misc-bench.json` | misc-bench | 专项(MTEB 检索/嵌入、OpenNLI、TabArena、VBench, 5 表) | 5 | 881 | 2026-12-08T13:54:15+08:00 | 7 | 否 |
| `official-bench.json` | official-bench | HF Hub 官方/社区 benchmark(HLE/GPQA/SWE/terminal/toolathlon/OCR 等, 63 表) | 63 | 1,555 | 2026-12-08T13:53:56+08:00 | 5 | 否 |
| `openrouter.json` | openrouter | OpenRouter 价格目录(471 模型) + AA 3 指数 + Design Arena 25 表 | 32 | 1,943 | 2026-12-08T13:53:57+08:00 | 4 | 是 |

## 3. 模型 id 归一化规则(唯一真源 `model_norm.py`)

**入口函数**:`norm_model(name) -> key`(五段式,只有五段全同才合并);`norm_parts(name)` 返回 base/date/params/variant;`display_name(name)` 给人看。`build_report.py:51-52` 从 `model_norm` 导入,`build_ui_data.py`/`build_index.py` 共用同一份。

| 段 | 规则(原文摘要) |
|---|---|
| base | 去 `owner/` 前缀与 `nvidia`/`redhatai` 厂商前缀;大小写、连字符、空格视为同义;括号内 `instruct/chat/vision/vl/coder/it` 可补入 base |
| date | 6/8 位发布日保留并归一(`20261017` 与 `1017` 同为 `d=1017`);**不同日期不合并**;`June '24` 经月份提示归到 `20240620` 一类 |
| params | `550B A55B` / `550B-A55B` / `A55B` 统一成 `p=550b_a55b`;**不同参数量/上下文不合并** |
| variant | `(High)`=` High`;`Thinking`/`Non-reasoning`/`Base`/`Codex Harness`/`Max`/`Low`/`Medium` 统一成 `v=…`;**不同档位不合并** |
| packaging | `:free`/`:batch`、`BF16`/`FP8`/`NVFP4`/`AWQ`/`GPTQ`/`GGUF`/`int4` 视为**打包差异,合并** |

**已知不一致写法与人工裁决**:

- 裸名 vs 参数变体:**只有 `BARE_ALIAS_APPROVED`(10 个家族)才允许并入** —— `beam10, codestral, gemini3proimage, mistral35|v=medium, mistralsmall4, museglimmer, musesparkopen, nemotron35lightning, nemotron35supervl, nemotron3ultra`。
- **明确不并**(`BARE_ALIAS_BLOCKED`,15 例,实质不同或同榜共存): `gemini15flash`(≠8B)、`glm4`(≠GLM-4-9B)、`gpt35turbo`(≠16k)、`e5|v=base`、`ltx2`、`hunyuanstandard`、`rekaflash`、`seedream40`、`mistralsmallinstruct`、`minimaxm1`、`vchitect20`、`nori`、`interns2preview`、`infretrieverv1`。
- 常见坑:**同一模型不同 `(High)/(Max)` 档位是不同 key**(真·不同配置),不是重复;`:free`/`:batch` 后缀才是同 key。**日期后缀不同 = 不同快照,也不合并**。
- `build_report.py` 的跨源对齐只发生在两处:`build_crosssource()`(用 `_norm_model` 配 HF×LS 同基准、算 Spearman)与 `_multisource_coverage()`;**它本身不做跨榜聚合**,每张榜各自成表/成行,聚合语义在下游消费方(UI `model_stats` / 基建管线)实现。

## 4. 建议的能力大类锚点(21 个能力大类 + 2 个非能力池)

> 聚类规则 = 按 category_id 前缀 + 中文类别名关键词(脚本见 §6);**每类附全部 category_id 与行数**,供「角色→能力标准→具体榜」映射。

### 01 编码与软件工程 — 29 类 / 2,350 行

`arena_text_coding`(422), `arena_text_style_control_coding`(422), `arena_text_factuality_coding`(175), `bigcodebench_complete`(154), `bigcodebench_instruct`(126), `llmstats_bench_swe_bench_verified`(124), `bigcodebench_elo`(111), `official_swe-bench-swe-bench-verified`(74), `llmstats_bench_livecodebench_v6`(69), `llmstats_bench_humaneval`(65), `llmstats_bench_swe_bench_pro`(64), `bigcode_models_multipl_e`(60), `llmstats_bench_deepswe_1_1`(58), `official_scaleai-swe-bench-pro`(58), `llmstats_bench_swe_bench_multilingual`(52), `llmstats_rank_code`(48), `official_datacurve-deep-swe`(40), `official_swe-bench-swe-bench-multilingual`(39), `llmstats_bench_scicode`(37), `rh_swe_bench_verified`(30), `rh_swe_bench_pro_ansible`(30), `swe_arena_model`(23), `llmstats_bench_aider_polyglot`(22), `official_mercor-apex-agents`(15), `cwe_bench_v2`(13), `swe_arena_agent`(8), `official_collinear-ai-cwe-bench`(7), `official_mercor-apex-v1-extended`(2), `official_swe-bench-swe-bench-multimodal`(2)

### 02 Agent/工具调用/终端 — 32 类 / 1,162 行

`arena_agent`(78), `arena_agent_bash_reliability`(78), `arena_agent_task_outcome_explicit`(78), `arena_agent_steerability`(78), `arena_agent_praise_complaint`(78), `arena_agent_tool_hallucination`(69), `llmstats_bench_terminal_bench_2_1`(57), `llmstats_bench_terminal_bench_2`(52), `llmstats_rank_tool_calling`(50), `llmstats_rank_agents`(48), `official_harborframework-terminal-bench-2-1`(46), `llmstats_bench_mcp_atlas`(44), `official_harborframework-terminal-bench-2-0`(42), `llmstats_bench_toolathlon`(41), `llmstats_bench_tau2_telecom`(37), `llmstats_bench_finance_agent_v2`(29), `llmstats_bench_tau2_retail`(28), `llmstats_bench_osworld_verified`(28), `llmstats_bench_bfcl_v4`(24), `official_harness-hub-safeagents-judge-bench`(23), `llmstats_bench_tau3_banking`(21), `official_claw-eval-claw-eval`(21), `official_harborframework-terminal-bench`(19), `official_hkust-nlp-toolathlon`(18), `official_vals-ai-finance-agent`(16), `official_benchflow-skillsbench`(14), `official_harborframework-terminal-bench-science`(11), `official_agents-last-exam-agents-last-exam`(10), `official_collinear-ai-yc-bench`(10), `official_intelligencelab-long-horizon-terminal-bench`(9), `official_actava-chi-bench`(3), `rh_terminal_bench_2`(2)

### 03 推理(含GPQA/HLE) — 12 类 / 844 行

`llmstats_bench_gpqa`(261), `official_idavidrein-gpqa`(114), `official_cais-hle`(73), `llmstats_bench_charxiv_r`(64), `llmstats_rank_reasoning`(50), `llmstats_rank_spatial_reasoning`(50), `llmstats_rank_biology`(50), `llmstats_rank_physics`(50), `llmstats_rank_science`(43), `llmstats_bench_supergpqa`(37), `llmstats_bench_aa_lcr`(32), `llmstats_bench_arc_agi_v2`(20)

### 04 数学 — 15 类 / 2,345 行

`arena_text_math`(410), `arena_text_style_control_math`(410), `arena_text_industry_mathematical`(407), `arena_text_style_control_industry_mathematical`(407), `arena_text_factuality_math`(124), `llmstats_bench_aime_2025`(120), `arena_text_factuality_industry_mathematical`(118), `llmstats_bench_math`(68), `llmstats_bench_aime_2024`(52), `llmstats_rank_math`(50), `llmstats_bench_gsm8k`(48), `official_matharena-aime-2026`(42), `official_openai-gsm8k`(32), `official_matharena-hmmt-feb-2026`(29), `llmstats_bench_aime_2026`(28)

### 05 指令遵循 — 7 类 / 1,234 行

`arena_text_instruction_following`(427), `arena_text_style_control_instruction_following`(427), `arena_text_factuality_instruction_following`(181), `llmstats_bench_ifeval`(72), `llmstats_rank_instruction_following`(50), `llmstats_rank_structured_output`(50), `official_allenai-ifbench-test`(27)

### 06 长上下文 — 5 类 / 1,108 行

`arena_text_longer_query`(405), `arena_text_style_control_longer_query`(405), `arena_text_factuality_longer_query`(181), `official_mbzuai-longshot-bench`(67), `llmstats_rank_long_context`(50)

### 07 创作写作 — 4 类 / 948 行

`arena_text_creative_writing`(425), `arena_text_style_control_creative_writing`(425), `llmstats_rank_writing`(49), `llmstats_rank_creativity`(49)

### 08 多语言/语言 — 21 类 / 6,806 行

`arena_text_non_english`(427), `arena_text_style_control_non_english`(427), `arena_text_industry_writing_and_literature_and_language`(426), `arena_text_style_control_industry_writing_and_literature_and_language`(426), `arena_text_chinese`(399), `arena_text_style_control_chinese`(399), `arena_text_russian`(391), `arena_text_style_control_russian`(391), `arena_text_german`(321), `arena_text_style_control_german`(321), `arena_text_spanish`(309), `arena_text_style_control_spanish`(309), `arena_text_french`(306), `arena_text_style_control_french`(306), `arena_text_korean`(289), `arena_text_style_control_korean`(289), `arena_text_japanese`(288), `arena_text_style_control_japanese`(288), `arena_text_polish`(243), `arena_text_style_control_polish`(243), `official_facebook-multiloko`(8)

### 09 视觉与多模态理解 — 32 类 / 2,768 行

`arena_vision_overall`(170), `arena_vision_english`(170), `arena_vision_style_control_overall`(170), `arena_vision_style_control_english`(170), `arena_vision_chinese`(136), `arena_vision_style_control_chinese`(136), `arena_vision_ocr`(126), `arena_vision_diagram`(126), `arena_vision_style_control_ocr`(126), `arena_vision_style_control_diagram`(126), `arena_vision_homework`(121), `arena_vision_style_control_homework`(121), `arena_vision_creative_writing_vision`(106), `arena_vision_style_control_creative_writing_vision`(106), `arena_vision_humor`(103), `arena_vision_style_control_humor`(103), `llmstats_bench_mmmu_pro`(78), `llmstats_bench_mmmu`(66), `arena_vision_entity_recognition`(51), `arena_vision_style_control_entity_recognition`(51), `llmstats_rank_image_to_text`(50), `llmstats_rank_vision`(49), `llmstats_rank_multimodal`(49), `llmstats_rank_grounding`(48), `arena_vision_creative_writing`(34), `arena_vision_style_control_creative_writing`(34), `arena_vision_captioning`(33), `arena_vision_style_control_captioning`(33), `openvlm_leaderboard_main`(30), `llmstats_bench_screenspot_pro`(28), `official_hongzhuyi-vdebench`(16), `official_multimodalart-decision-index-leaderboard`(2)

### 10 图像生成与编辑 — 19 类 / 942 行

`arena_text_to_image_overall`(88), `arena_text_to_image_art`(88), `arena_text_to_image_photorealistic`(88), `arena_text_to_image_portraits`(88), `arena_text_to_image_cartoon`(88), `arena_text_to_image_3d_modeling`(88), `arena_text_to_image_commercial_design`(88), `arena_text_to_image_text_rendering`(88), `arena_image_edit_overall`(65), `arena_image_edit_multi_image_edit`(50), `arena_text_to_image_agentic`(33), `arena_image_edit_agentic`(28), `arena_image_edit_multi_image_edit_agentic`(23), `arena_text_to_image_english`(8), `arena_text_to_image_chinese`(8), `arena_text_to_image_russian`(8), `openrouter_design_arena_models_graphicdesign`(5), `openrouter_design_arena_models_image`(5), `openrouter_design_arena_models_logo`(5)

### 11 视频生成与理解 — 13 类 / 353 行

`vbench_t2v_total`(75), `arena_text_to_video_overall`(51), `arena_image_to_video_overall`(51), `official_likaixin-screenspot-pro`(36), `llmstats_rank_video`(35), `official_vclab-polyu-omnicompass`(26), `official_internlm-wildclawbench`(23), `official_mmmu-mmmu-pro`(14), `arena_video_edit_overall`(12), `official_facebook-mmi`(10), `official_meituan-longcat-wbench`(8), `official_internscience-researchclawbench`(7), `official_mme-benchmarks-video-mme-v2`(5)

### 12 语音/音频 — 7 类 / 194 行

`official_hf-audio-open-asr-leaderboard`(65), `asr_en_main`(30), `asr_multilingual`(30), `tts_en_main`(30), `official_liquidai-audio-fc`(16)（音频基础能力）, `llmstats_rank_audio`(8), `official_artpark-iisc-vaani-benchmark-v1-0`(15)

### 13 网页/UI/设计生成 — 31 类 / 2,142 行

`arena_webdev_overall`(165), `arena_webdev_webdev`(165), `arena_webdev_webdev_html`(164), `arena_webdev_webdev_react`(149), `openrouter_design_arena_models_website`(120), `openrouter_design_arena_models_codecategories`(118), `openrouter_design_arena_models_gamedev`(118), `openrouter_design_arena_models_uicomponent`(115), `openrouter_design_arena_models_dataviz`(113), `openrouter_design_arena_models_3d`(112), `openrouter_design_arena_models_svg`(87), `arena_webdev_image_to_webdev`(71), `openrouter_design_arena_models_asciiart`(71), `openrouter_design_arena_agents_mobileapps`(54), `openrouter_design_arena_agents_webapps`(52), `openrouter_design_arena_agents_fullstack`(51), `llmstats_rank_frontend_development`(50), `openrouter_design_arena_agents_pdf`(49), `openrouter_design_arena_agents_androidnative`(44), `openrouter_design_arena_agents_spreadsheet`(41), `openrouter_design_arena_agents_codetovideo`(37), `openrouter_design_arena_agents_godotgamedev`(36), `openrouter_design_arena_agents_python_pptxslides`(31), `openrouter_design_arena_agents_agenticgamedev`(27), `openrouter_design_arena_agents_htmlslides`(27), `openrouter_design_arena_agents_blender3d`(26), `openrouter_design_arena_agents_agentichtmlslides`(10), `openrouter_design_arena_agents_agenticslides`(10), `openrouter_design_arena_agents_agenticslides_html`(10), `openrouter_design_arena_agents_agenticslides_python_pptx`(10), `openrouter_design_arena_agents_pptxslides`(9)

### 14 检索与向量(MTEB) — 7 类 / 824 行

`mteb_retrieval_mean`(379), `mteb_eng_mean`(257), `llmstats_bench_browsecomp`(76), `opennli_overall`(56), `llmstats_rank_search`(50), `official_mteb-arguana`(4), `official_mteb-bright`(2)

### 15 表格/结构化数据 — 2 类 / 125 行

`tabarena_elo`(114), `official_x-lance-synthdcb`(11)

### 16 安全与内容审核 — 3 类 / 65 行

`llmstats_rank_safety`(50), `official_localllama-typed-decisions`(10), `official_futurema-evasionbench`(5)

### 17 垂域知识(金融/法律/医疗等) — 18 类 / 3,519 行

`arena_text_industry_business_and_management_and_financial_operations`(420), `arena_text_style_control_industry_business_and_management_and_financial_operations`(420), `arena_text_industry_legal_and_government`(398), `arena_text_style_control_industry_legal_and_government`(398), `arena_text_industry_medicine_and_healthcare`(396), `arena_text_style_control_industry_medicine_and_healthcare`(396), `aa_strategy_and_ops`(185), `aa_finance_and_accounting`(180), `aa_legal`(180), `aa_economics`(180), `aa_healthcare_and_medical`(130), `llmstats_rank_finance`(50), `llmstats_rank_healthcare`(50), `llmstats_rank_legal`(49), `llmstats_rank_economics`(40), `official_crosbylegal-redlinebench`(20), `official_lexam-benchmark-lexam`(14), `official_joelniklaus-lexam-hard`(13)

### 18 文档解析与OCR — 9 类 / 252 行

`arena_document_overall`(48), `arena_document_style_control_overall`(48), `official_llamaindex-parsebench`(48), `official_allenai-olmocr-bench`(25), `official_llamaindex-parsebench-2`(24), `official_delores-lin-mdpbench`(19), `official_paddlepaddle-real5-omnidocbench`(19), `official_llamaindex-extractbench`(12), `official_liquidai-ifstruct-v1-0`(9)

### 19 搜索与事实性 — 29 类 / 3,591 行

`arena_text_factuality_overall`(196), `arena_text_factuality_exclude_ties`(195), `arena_text_factuality_hard_prompts`(194), `arena_text_factuality_non_english`(194), `arena_text_factuality_english`(191), `arena_text_factuality_industry_software_and_it_services`(184), `arena_text_factuality_hard_prompts_english`(178), `arena_text_factuality_industry_writing_and_literature_and_language`(176), `arena_text_factuality_industry_entertainment_and_sports_and_media`(171), `arena_text_factuality_industry_business_and_management_and_financial_operations`(166), `arena_text_factuality_creative_writing`(161), `arena_text_factuality_multi_turn`(161), `arena_text_factuality_industry_life_and_physical_and_social_science`(158), `arena_text_factuality_russian`(148), `arena_text_factuality_industry_legal_and_government`(132), `arena_text_factuality_expert`(130), `arena_text_factuality_industry_medicine_and_healthcare`(128), `arena_text_factuality_chinese`(123), `arena_text_factuality_spanish`(99), `arena_text_factuality_french`(95), `arena_text_factuality_polish`(70), `arena_text_factuality_german`(55), `arena_text_factuality_japanese`(52), `arena_text_factuality_korean`(51), `arena_search_overall`(45), `arena_search_style_control_overall`(45), `llmstats_bench_simpleqa`(44), `arena_search_factuality_overall`(43), `official_allspark-research-gameatlas`(6)

### 20 机器人/具身 — 4 类 / 33 行

`official_google-physical-engineerings-last-exam`(16), `official_keepaceai-movebench`(13), `official_menlo-asimov-locomotion-bench`(3), `official_vlabench-vlabench-primitive-ft-lerobot-video`(1)

### 21 通用知识与QA — 33 类 / 9,608 行

`arena_text_overall`(427), `arena_text_english`(427), `arena_text_hard_prompts`(427), `arena_text_exclude_ties`(427), `arena_text_industry_software_and_it_services`(427), `arena_text_style_control_overall`(427), `arena_text_style_control_english`(427), `arena_text_style_control_hard_prompts`(427), `arena_text_style_control_exclude_ties`(427), `arena_text_style_control_industry_software_and_it_services`(427), `arena_text_multi_turn`(425), `arena_text_hard_prompts_english`(425), `arena_text_industry_entertainment_and_sports_and_media`(425), `arena_text_industry_life_and_physical_and_social_science`(425), `arena_text_style_control_multi_turn`(425), `arena_text_style_control_hard_prompts_english`(425), `arena_text_style_control_industry_entertainment_and_sports_and_media`(425), `arena_text_style_control_industry_life_and_physical_and_social_science`(425), `arena_text_expert`(376), `arena_text_style_control_expert`(376), `aa_intelligence`(169), `aa_engineering`(169), `official_tiger-lab-mmlu-pro`(167), `llmstats_bench_mmlu_pro`(140), `llmstats_bench_humanity_s_last_exam`(118), `llmstats_bench_mmlu`(101), `openrouter_aa_intelligence`(79), `llmstats_rank_chat`(50), `llmstats_rank_general`(48), `llmstats_bench_mmlu_redux`(48), `llmstats_rank_knowledge`(40), `llmstats_bench_livebench`(38), `llmstats_bench_arena_hard_v2`(19)

### Z0 价格目录(非能力) — 2 类 / 942 行

`aa_price_catalog`(471), `openrouter_price_catalog`(471)

### Z1 性能/速度(非能力) — 1 类 / 409 行

`aa_performance`(409)

合计校验:21 能力大类 + 2 非能力池 = 23 组,覆盖 **335 类**(=335)。

**角色 → 能力标准 → 榜单 的映射示例(建议锚点,非最终口径):**

| 角色/用途 | 首选能力大类 | 次要参考 | 慎用/剔除 |
|---|---|---|---|
| 通用对话/助理 | 21 通用知识与QA、05 指令遵循 | 08 多语言、07 创作写作 | 价格目录 |
| 编码 Agent | 01 编码与软件工程、02 Agent/工具调用/终端 | 06 长上下文 | 视觉/图像生成榜 |
| 推理/数学助手 | 03 推理、04 数学 | 21 通用知识 | 图像/视频榜 |
| 文档/OCR 处理 | 18 文档解析与OCR、09 视觉与多模态理解 | 14 检索与向量 | 视频生成 |
| RAG/检索 | 14 检索与向量(MTEB)、19 搜索与事实性 | 06 长上下文 | 价格目录 |
| 多语言/本地化 | 08 多语言/语言 | 07 创作写作 | — |
| 多模态/视觉产品 | 09 视觉与多模态理解、10 图像生成与编辑 | 11 视频生成与理解 | 价格目录 |
| 语音产品 | 12 语音/音频 | — | 其余文本榜 |
| 垂域(金融/法律/医疗) | 17 垂域知识、21 通用知识 | 03 推理 | — |
| 安全/合规 | 16 安全与内容审核、05 指令遵循 | — | — |

> ⚠ 上表只是**映射建议**:同一角色应同时看「主能力大类里的多张榜」,**不要单榜定角色**;且 `21 通用知识与QA` 含大量 `style_control` 副本,权重前需去重(见 §5.1)。

## 5. 数据缺口与注意事项

1. **风格控制副本重复**:`arena_text_style_control_*` 29 类(11,320 行)是主榜的镜像,`arena_vision_style_control_*` 11 类(1,176 行)同理。**加权/统计前必须按 `style_control` 标记剔除或降权**,否则同一能力被计两次。
2. **价格目录不是能力**:`openrouter_price_catalog`(471)、`aa_price_catalog`(471)的 `rank` 是**价格升序序号**,**不得计入任何能力统计**。
3. **行数极小的榜**(<10 行,统计意义弱):`official_vlabench-...`(1)、`rh_terminal_bench_2`(2)、`official_swe-bench-multimodal`(2)、`official_mercor-apex-v1-extended`(2)、`official_mteb-bright`(2)、`official_multimodalart-decision-index-leaderboard`(2)、`official_menlo-asimov-locomotion-bench`(3)、`official_actava-chi-bench`(3)、`official_mteb-arguana`(4)、`official_futurema-evasionbench`(5)、`openrouter_design_arena_models_{graphicdesign,image,logo}`(5, 且本轮 degraded 沿用旧快照)。
4. **方向需人工确认的少数类**:`asr_multilingual`(23/30 行 score 为空 —— 上游只对覆盖全 9 语言的行给 Average WER,逐语言 WER 在 `extra.wer_by_lang`)、`openrouter_price_catalog`(9/471 空分)。**空分不代表 0 分**,不能当最强/最弱。
5. **窗口是视图不是删除**:默认 3 个月(表级 `as_of`),`raw/csv` 始终全量;`openrouter` 组 `as_of` = 目录抓取日(源方无逐榜日期),该组「刷新即新鲜」是已知口径限制。
6. **时效不均**:`audio-bench`(2026-11-07)、`code-bench`(2026-11-13)本轮未重抓(间隔保护),其余为 2026-12-08 批次;跨源对比时注意 as_of 不同。
7. **degraded/failed 源**:`openrouter` 3 表沿用旧快照;`official-bench` 5 个失败源(空榜/题目集/需鉴权)、`misc-bench` 7 个失败源(VBench 子榜/BFCL/GAIA 等无公开得分)、`code-bench` 2 个失败源 —— 详见各 `raw/*.json` 的 `failed_sources`。
8. **§4 聚类是启发式**:按 id 前缀 + 中文名关键词机械归类,少数边缘榜可能需人工复核(本轮已手工校正 `llmstats_bench_humaneval`→编码、`llmstats_rank_image_to_text`→视觉、`llmstats_rank_frontend_development`→网页、`official_liquidai-audio-fc`→语音、`official_keepaceai-movebench`→机器人、`llmstats_rank_{biology,physics,science}`→推理)。**下游若要严格口径,应把 §4 的 id 清单当基线再人工签字。**
9. **同一模型跨榜覆盖差异极大**:`arena_*` 主榜覆盖 427 个模型,`official_*` 单榜常仅 2–30 个模型;跨榜做平均/中位数时,**小榜会显著改变结果**,必须记录每榜模型数(`cats.json` 可复算)。

## 6. 复核方法(可重跑)

```powershell
cd D:\Donald\AI-projects\AI-workspace\llm-rankings
# 类别/前缀/行数统计: 读 csv/all-rankings.csv 分组计数
# 能力大类聚类: 按 category_id 前缀 + 中文名关键词规则(本文件 §4 即产物)
# 归一化规则: 读 model_norm.py 与 build_report.py:51-52,85-146
```

**校验数字来源**: `csv/all-rankings.csv` 头部 12 列(`group,category_id,category_name,rank,model,organization,score,metric,source_name,source_url,as_of,notes`);`raw/*.json` 的 `tables[].rows[]` 五字段(`model/organization/rank/score/extra`)。