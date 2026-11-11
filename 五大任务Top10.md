# 五大实际任务 · Top10 模型

> **有效数据基础：最近 3 个月（截止 2026-08-11）**。合成方法：每榜取 Top10 切片，模型综合分 = 在各对口榜名次的平均值；**至少出现在 2 张榜**才入选；并列时依次按「入选榜数↓、模型名字典序」决胜。窗口外的榜不参与合成，任务因此少榜时显式提示（不静默降级）。
> 引用的榜数据日期范围：2026-11-09 ~ 2026-11-11。


## 1）写英文简历（正式英文写作 + 严格遵循格式要求）

**口径**：偏好口径（LMArena 英文切片；无简历类客观榜）　|　**窗口内合成榜**：4/4 张（全部 Top10 切片）

| # | 模型 | 平均名次 | 入选榜数 | 各榜证据（榜#名次） |
|---:|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | 1.5 | 4 | text_english#1 · text_style_control_english#2 · text_factuality_english#2 · text_instruction_following#1 |
| 2 | Gemini 4 Argon (High) | 2.0 | 4 | text_english#2 · text_style_control_english#1 · text_factuality_english#3 · text_instruction_following#2 |
| 3 | Claude Opus 5.5 (High) | 2.8 | 4 | text_english#3 · text_style_control_english#4 · text_factuality_english#1 · text_instruction_following#3 |
| 4 | Muse Wonder (Max) | 4.0 | 3 | text_english#5 · text_style_control_english#3 · text_factuality_english#4 |
| 5 | Claude Opus 4.6 (High) | 4.5 | 4 | text_english#4 · text_style_control_english#5 · text_factuality_english#5 · text_instruction_following#4 |
| 6 | Claude Fable 5.1 (Max) | 6.8 | 4 | text_english#6 · text_style_control_english#10 · text_factuality_english#6 · text_instruction_following#5 |
| 7 | Claude Opus 5 (Max) | 7.7 | 3 | text_english#7 · text_factuality_english#10 · text_instruction_following#6 |
| 8 | Claude Opus 4.6 | 7.8 | 4 | text_english#8 · text_style_control_english#8 · text_factuality_english#7 · text_instruction_following#8 |
| 9 | Claude Fable 5 (High) | 8.0 | 3 | text_style_control_english#6 · text_factuality_english#9 · text_instruction_following#9 |
| 10 | Claude Opus 4.7 (High) | 8.5 | 2 | text_style_control_english#7 · text_instruction_following#10 |

**补充证据（跨命名体系，不作合成）**：
- **英文主切片 前三**：Gemini 4 Carbon (High)（1530.831704478223）；Gemini 4 Argon (High)（1529.0920709801771）；Claude Opus 5.5 (High)（1520.6949926429081）

---

## 2）写中文报告（中文长文写作 + 事实性）

**口径**：偏好口径（LMArena 中文切片 + 长查询；无中文写作客观榜）　|　**窗口内合成榜**：4/4 张（全部 Top10 切片）

| # | 模型 | 平均名次 | 入选榜数 | 各榜证据（榜#名次） |
|---:|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | 1.0 | 3 | text_chinese#1 · text_style_control_chinese#1 · text_longer_query#1 |
| 2 | Gemini 4 Argon (High) | 1.8 | 4 | text_chinese#2 · text_style_control_chinese#2 · text_factuality_chinese#1 · text_longer_query#2 |
| 3 | Claude Opus 5.5 (High) | 3.2 | 4 | text_chinese#4 · text_style_control_chinese#3 · text_factuality_chinese#3 · text_longer_query#3 |
| 4 | Claude Fable 5.1 (Max) | 3.8 | 4 | text_chinese#3 · text_style_control_chinese#4 · text_factuality_chinese#4 · text_longer_query#4 |
| 5 | Claude Opus 5 (Max) | 5.2 | 4 | text_chinese#5 · text_style_control_chinese#8 · text_factuality_chinese#2 · text_longer_query#6 |
| 6 | Claude Opus 4.6 (High) | 6.5 | 4 | text_chinese#9 · text_style_control_chinese#7 · text_factuality_chinese#5 · text_longer_query#5 |
| 7 | Claude Opus 5 (High) | 6.5 | 4 | text_chinese#6 · text_style_control_chinese#6 · text_factuality_chinese#6 · text_longer_query#8 |
| 8 | Claude Fable 5 (High) | 7.3 | 3 | text_style_control_chinese#5 · text_factuality_chinese#8 · text_longer_query#9 |
| 9 | Claude Opus 4.6 | 8.5 | 4 | text_chinese#10 · text_style_control_chinese#10 · text_factuality_chinese#7 · text_longer_query#7 |
| 10 | Gemini 3.7 Flash (High) | 8.5 | 2 | text_chinese#8 · text_style_control_chinese#9 |

**补充证据（跨命名体系，不作合成）**：
- **中文主切片 前三**：Gemini 4 Carbon (High)（1614.0814790836253）；Gemini 4 Argon (High)（1606.0243012583273）；Claude Fable 5.1 (Max)（1580.4362581439757）

---

## 3）全网搜集资料并整理为结构化数据

**口径**：客观为主（抽取/工具编排官方榜）+ 搜索偏好补充　|　**窗口内合成榜**：3/3 张（全部 Top10 切片）

| # | 模型 | 平均名次 | 入选榜数 | 各榜证据（榜#名次） |
|---:|---|---:|---:|---|
| 1 | moonshotai/Kimi-K3 | 4.5 | 2 | llamaindex-extractbench#7 · hkust-nlp-toolathlon#2 |
| 2 | Qwen/Qwen3.8-Flash-Next | 5.0 | 2 | llamaindex-extractbench#2 · hkust-nlp-toolathlon#8 |
| 3 | zai-org/GLM-5.3-Flash | 5.5 | 2 | llamaindex-extractbench#8 · paddlepaddle-real5-omnidocbench#3 |

**⚠️ 单榜突出、但未达「≥2 榜」门槛（可能为同模型不同仓库名被拆开，或该模型只提交了这一个榜）：**
- FINAL-Bench/Darwin-180B-RSI-R3（llamaindex-extractbench#1）
- PaddlePaddle/PaddleOCR-VL-1.6（paddlepaddle-real5-omnidocbench#1）
- XiaomiMiMo/MiMo-V2.6-Pro-RL（hkust-nlp-toolathlon#1）
- PaddlePaddle/PaddleOCR-VL-1.5（paddlepaddle-real5-omnidocbench#2）
- Qwen/Qwen3.8-27B（llamaindex-extractbench#3）
- mindlab-research/Macaron-V1.1（hkust-nlp-toolathlon#3）

**补充证据（跨命名体系，不作合成）**：
- **Search Arena 偏好 前三**：Qwen3.8-Max（1259.7846063797126）；GPT-5.6 Sol (xHigh)（1257.8409818653483）；Claude Opus 4.6 (Search)（1251.67354288363）
- **Search 事实性偏好 前三**：GPT-5.6 Sol (xHigh)（1249.491486193739）；GPT-5.5 (Search)（1246.2946904524906）；Qwen3.8-Max（1242.921628040891）
- **Agent 真实会话 IPS 前三**：Claude Opus 5.5 (Max)（0.1995562589597002）；Gemini 4 Carbon (High)（0.1663061302907077）；Claude Sonnet 5.5 (Max)（0.15994371740491212）

---

## 4）金融数据建模与量化分析

**口径**：客观为主（数学竞赛 + 决策校准 + 代码）+ 金融行业偏好切片补充　|　**窗口内合成榜**：4/4 张（全部 Top10 切片）

| # | 模型 | 平均名次 | 入选榜数 | 各榜证据（榜#名次） |
|---:|---|---:|---:|---|
| 1 | FINAL-Bench/Darwin-180B-RSI | 1.5 | 2 | matharena-aime-2026#2 · matharena-hmmt-feb-2026#1 |
| 2 | zai-org/GLM-5.2 | 3.5 | 2 | matharena-aime-2026#3 · matharena-hmmt-feb-2026#4 |
| 3 | deepseek-ai/DeepSeek-V4-Pro | 4.0 | 2 | matharena-hmmt-feb-2026#2 · swe-bench-swe-bench-verified#6 |
| 4 | reflection/Beam-1.0-501B-A23B | 4.5 | 2 | matharena-aime-2026#4 · swe-bench-swe-bench-verified#5 |
| 5 | moonshotai/Kimi-K2.6 | 6.3 | 3 | matharena-aime-2026#8 · matharena-hmmt-feb-2026#3 · swe-bench-swe-bench-verified#8 |
| 6 | thinkingmachines/Inkling-Small | 7.5 | 2 | matharena-hmmt-feb-2026#6 · swe-bench-swe-bench-verified#9 |
| 7 | moonshotai/Kimi-K2.5 | 9.0 | 2 | matharena-aime-2026#9 · matharena-hmmt-feb-2026#9 |

**⚠️ 单榜突出、但未达「≥2 榜」门槛（可能为同模型不同仓库名被拆开，或该模型只提交了这一个榜）：**
- FINAL-Bench/Darwin-27B-ZTC-v5（localllama-typed-decisions#1）
- deepseek-ai/DeepSeek-V4.1-Flash（matharena-aime-2026#1）
- ornith-ai/Ornith-1.5-397B（swe-bench-swe-bench-verified#1）
- FINAL-Bench/Darwin-27B-RSI-Decision（localllama-typed-decisions#2）
- mindlab-research/Macaron-V1-Venti（swe-bench-swe-bench-verified#2）
- FINAL-Bench/Darwin-27B-ZTC（localllama-typed-decisions#3）
- mindlab-research/Macaron-V1-Coding-Venti（swe-bench-swe-bench-verified#3）

**补充证据（跨命名体系，不作合成）**：
- **行业·商业/金融偏好切片 前三**：Gemini 4 Argon (High)（1520.26516889654）；Gemini 4 Carbon (High)（1519.4439476584816）；Claude Opus 5 (Max)（1498.8545507926867）
- **综合知识 MMLU-Pro 前三**：internlm/Intern-S2-Preview-397B（89.75）；FINAL-Bench/Darwin-180B-RSI（88.12）；MiniMaxAI/MiniMax-M2.1（88）

---

## 5）长程任务的协调编排

**口径**：客观为主（长程/终端/Agent 官方榜族）+ 真实会话 IPS 补充　|　**窗口内合成榜**：6/6 张（全部 Top10 切片）

| # | 模型 | 平均名次 | 入选榜数 | 各榜证据（榜#名次） |
|---:|---|---:|---:|---|
| 1 | moonshotai/Kimi-K3.1-Pro | 1.0 | 2 | mercor-apex-agents#1 · agents-last-exam-agents-last-exam#1 |
| 2 | XiaomiMiMo/MiMo-V2.6-Pro-RL | 2.0 | 3 | agents-last-exam-agents-last-exam#3 · harborframework-terminal-bench-2-1#2 · hkust-nlp-toolathlon#1 |
| 3 | moonshotai/Kimi-K2.7-Code | 3.0 | 2 | intelligencelab-long-horizon-terminal-bench#4 · internlm-wildclawbench#2 |
| 4 | Qwen/Qwen3.8-2.4T-A95B | 3.5 | 2 | harborframework-terminal-bench-2-1#6 · internlm-wildclawbench#1 |
| 5 | moonshotai/Kimi-K3 | 3.8 | 5 | intelligencelab-long-horizon-terminal-bench#1 · mercor-apex-agents#2 · agents-last-exam-agents-last-exam#5 · internlm-wildclawbench#9 · hkust-nlp-toolathlon#2 |
| 6 | MiniMaxAI/MiniMax-M3 | 4.0 | 2 | intelligencelab-long-horizon-terminal-bench#3 · mercor-apex-agents#5 |
| 7 | deepseek-ai/DeepSeek-V4-Pro-0813 | 4.5 | 2 | harborframework-terminal-bench-2-1#4 · hkust-nlp-toolathlon#5 |
| 8 | deepseek-ai/DeepSeek-V4-Pro | 4.7 | 3 | intelligencelab-long-horizon-terminal-bench#2 · agents-last-exam-agents-last-exam#9 · internlm-wildclawbench#3 |
| 9 | tencent/Hy4-preview | 5.7 | 3 | mercor-apex-agents#3 · harborframework-terminal-bench-2-1#8 · hkust-nlp-toolathlon#6 |
| 10 | XiaomiMiMo/MiMo-V2.6-Flash-RL | 6.0 | 3 | agents-last-exam-agents-last-exam#6 · harborframework-terminal-bench-2-1#5 · hkust-nlp-toolathlon#7 |

**⚠️ 单榜突出、但未达「≥2 榜」门槛（可能为同模型不同仓库名被拆开，或该模型只提交了这一个榜）：**
- deepseek-ai/DeepSeek-V4.1-Flash（harborframework-terminal-bench-2-1#1）
- deepseek-ai/DeepSeek-V4.1-Flash-1017（agents-last-exam-agents-last-exam#2）
- mindlab-research/Macaron-V1.1（hkust-nlp-toolathlon#3）

**补充证据（跨命名体系，不作合成）**：
- **Agent 真实会话 IPS 前三**：Claude Opus 5.5 (Max)（0.1995562589597002）；Gemini 4 Carbon (High)（0.1663061302907077）；Claude Sonnet 5.5 (Max)（0.15994371740491212）
- **TB 2.0（上一代）前三**：mindlab-research/Macaron-V1-Venti（87.6）；zai-org/GLM-5.1（69）；INCModel3/GLM-5.1-MXFP4-Mixed-CT-AutoRound（69）

---
