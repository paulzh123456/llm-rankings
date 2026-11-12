# 任务场景 · Top30 模型

> **有效数据基础：最近 3 个月（截止 2026-08-11）**。合成方法：每榜取 Top30 切片，模型综合分 = 在各对口榜名次的平均值；**至少出现在 2 张榜**才入选；并列时依次按「入选榜数↓、模型名字典序」决胜。窗口外的榜不参与合成，任务因此少榜时显式提示（不静默降级）。
> 引用的榜数据日期范围：2026-11-09 ~ 2026-11-11。


## 1）写英文简历（正式英文写作 + 严格遵循格式要求）

**口径**：偏好口径（LMArena 英文切片；无简历类客观榜）　|　**窗口内合成榜**：4/4 张（全部 Top30 切片）

| # | 模型 | 平均名次 | 入选榜数 | 各榜证据（榜#名次） |
|---:|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | 1.5 | 4 | text_english#1 · text_style_control_english#2 · text_factuality_english#2 · text_instruction_following#1 |
| 2 | Gemini 4 Argon (High) | 2.0 | 4 | text_english#2 · text_style_control_english#1 · text_factuality_english#3 · text_instruction_following#2 |
| 3 | Claude Opus 5.5 (High) | 2.8 | 4 | text_english#3 · text_style_control_english#4 · text_factuality_english#1 · text_instruction_following#3 |
| 4 | Claude Opus 4.6 (High) | 4.5 | 4 | text_english#4 · text_style_control_english#5 · text_factuality_english#5 · text_instruction_following#4 |
| 5 | Muse Wonder (Max) | 5.8 | 4 | text_english#5 · text_style_control_english#3 · text_factuality_english#4 · text_instruction_following#11 |
| 6 | Claude Fable 5.1 (Max) | 6.8 | 4 | text_english#6 · text_style_control_english#10 · text_factuality_english#6 · text_instruction_following#5 |
| 7 | Claude Opus 4.6 | 7.8 | 4 | text_english#8 · text_style_control_english#8 · text_factuality_english#7 · text_instruction_following#8 |
| 8 | Claude Fable 5 (High) | 9.0 | 4 | text_english#12 · text_style_control_english#6 · text_factuality_english#9 · text_instruction_following#9 |
| 9 | Claude Opus 5 (Max) | 10.2 | 4 | text_english#7 · text_style_control_english#18 · text_factuality_english#10 · text_instruction_following#6 |
| 10 | Claude Opus 4.7 (High) | 11.2 | 4 | text_english#13 · text_style_control_english#7 · text_factuality_english#15 · text_instruction_following#10 |
| 11 | Claude Opus 5 (High) | 11.2 | 4 | text_english#10 · text_style_control_english#14 · text_factuality_english#14 · text_instruction_following#7 |
| 12 | MiMo-V2.6-Pro | 11.5 | 4 | text_english#9 · text_style_control_english#16 · text_factuality_english#8 · text_instruction_following#13 |
| 13 | Gemini 3.8 Flash (High) | 11.7 | 3 | text_english#11 · text_style_control_english#12 · text_instruction_following#12 |
| 14 | Muse Spark 1.3 (Max) | 14.0 | 4 | text_english#14 · text_style_control_english#9 · text_factuality_english#11 · text_instruction_following#22 |
| 15 | Qwen3.8-Max | 15.2 | 4 | text_english#15 · text_style_control_english#15 · text_factuality_english#13 · text_instruction_following#18 |
| 16 | Kimi K3.1 Pro (Max) | 15.5 | 2 | text_style_control_english#19 · text_factuality_english#12 |
| 17 | Claude Opus 4.7 | 15.8 | 4 | text_english#16 · text_style_control_english#11 · text_factuality_english#22 · text_instruction_following#14 |
| 18 | Muse Spark | 17.0 | 2 | text_english#21 · text_style_control_english#13 |
| 19 | Muse Spark 1.2 (xHigh) | 18.7 | 3 | text_english#19 · text_style_control_english#21 · text_factuality_english#16 |
| 20 | Claude Sonnet 5.5 (xHigh) | 19.7 | 3 | text_english#24 · text_factuality_english#20 · text_instruction_following#15 |
| 21 | GPT-5.5 (High) | 20.5 | 2 | text_factuality_english#18 · text_instruction_following#23 |
| 22 | GLM-5.3 (Max) | 20.8 | 4 | text_english#18 · text_style_control_english#20 · text_factuality_english#28 · text_instruction_following#17 |
| 23 | Kimi K3 (Max) | 21.0 | 4 | text_english#23 · text_style_control_english#17 · text_factuality_english#25 · text_instruction_following#19 |
| 24 | Gemini 3.7 Flash (High) | 23.0 | 4 | text_english#17 · text_style_control_english#29 · text_factuality_english#30 · text_instruction_following#16 |
| 25 | Gemini 3.5 Flash (High) | 23.0 | 2 | text_english#22 · text_factuality_english#24 |
| 26 | GPT-5.5 | 23.5 | 2 | text_factuality_english#19 · text_instruction_following#28 |
| 27 | Gemini 3.1 Pro Preview | 24.5 | 2 | text_english#25 · text_style_control_english#24 |
| 28 | Muse Spark 1.1 | 24.5 | 2 | text_english#26 · text_style_control_english#23 |
| 29 | GPT-5.6 Sol (xHigh) | 24.7 | 3 | text_style_control_english#25 · text_factuality_english#29 · text_instruction_following#20 |
| 30 | Claude Opus 4.8 (High) | 25.5 | 2 | text_style_control_english#26 · text_instruction_following#25 |

**补充证据（跨命名体系，不作合成）**：
- **英文主切片 前三**：Gemini 4 Carbon (High)（1530.8）；Gemini 4 Argon (High)（1529.1）；Claude Opus 5.5 (High)（1520.7）

---

## 2）写中文报告（中文长文写作 + 事实性）

**口径**：偏好口径（LMArena 中文切片 + 长查询；无中文写作客观榜）　|　**窗口内合成榜**：4/4 张（全部 Top30 切片）

| # | 模型 | 平均名次 | 入选榜数 | 各榜证据（榜#名次） |
|---:|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | 1.0 | 3 | text_chinese#1 · text_style_control_chinese#1 · text_longer_query#1 |
| 2 | Gemini 4 Argon (High) | 1.8 | 4 | text_chinese#2 · text_style_control_chinese#2 · text_factuality_chinese#1 · text_longer_query#2 |
| 3 | Claude Opus 5.5 (High) | 3.2 | 4 | text_chinese#4 · text_style_control_chinese#3 · text_factuality_chinese#3 · text_longer_query#3 |
| 4 | Claude Fable 5.1 (Max) | 3.8 | 4 | text_chinese#3 · text_style_control_chinese#4 · text_factuality_chinese#4 · text_longer_query#4 |
| 5 | Claude Opus 5 (Max) | 5.2 | 4 | text_chinese#5 · text_style_control_chinese#8 · text_factuality_chinese#2 · text_longer_query#6 |
| 6 | Claude Opus 4.6 (High) | 6.5 | 4 | text_chinese#9 · text_style_control_chinese#7 · text_factuality_chinese#5 · text_longer_query#5 |
| 7 | Claude Opus 5 (High) | 6.5 | 4 | text_chinese#6 · text_style_control_chinese#6 · text_factuality_chinese#6 · text_longer_query#8 |
| 8 | Claude Fable 5 (High) | 8.2 | 4 | text_chinese#11 · text_style_control_chinese#5 · text_factuality_chinese#8 · text_longer_query#9 |
| 9 | Claude Opus 4.6 | 8.5 | 4 | text_chinese#10 · text_style_control_chinese#10 · text_factuality_chinese#7 · text_longer_query#7 |
| 10 | Gemini 3.8 Flash (High) | 9.8 | 4 | text_chinese#7 · text_style_control_chinese#11 · text_factuality_chinese#11 · text_longer_query#10 |
| 11 | Gemini 3.7 Flash (High) | 11.2 | 4 | text_chinese#8 · text_style_control_chinese#9 · text_factuality_chinese#13 · text_longer_query#15 |
| 12 | Qwen3.8-Max | 14.5 | 4 | text_chinese#12 · text_style_control_chinese#12 · text_factuality_chinese#18 · text_longer_query#16 |
| 13 | Claude Sonnet 5.5 (xHigh) | 16.8 | 4 | text_chinese#18 · text_style_control_chinese#13 · text_factuality_chinese#16 · text_longer_query#20 |
| 14 | Muse Wonder (Max) | 16.8 | 4 | text_chinese#13 · text_style_control_chinese#15 · text_factuality_chinese#26 · text_longer_query#13 |
| 15 | Claude Opus 4.7 (High) | 17.0 | 4 | text_chinese#19 · text_style_control_chinese#19 · text_factuality_chinese#19 · text_longer_query#11 |
| 16 | GPT-5.5 | 17.7 | 3 | text_chinese#16 · text_factuality_chinese#12 · text_longer_query#25 |
| 17 | GLM-5.3 (Max) | 17.8 | 4 | text_chinese#15 · text_style_control_chinese#16 · text_factuality_chinese#21 · text_longer_query#19 |
| 18 | MiMo-V2.6-Pro | 18.0 | 2 | text_chinese#24 · text_longer_query#12 |
| 19 | Claude Opus 4.7 | 18.5 | 4 | text_chinese#20 · text_style_control_chinese#20 · text_factuality_chinese#20 · text_longer_query#14 |
| 20 | GPT-5.5 (High) | 19.0 | 2 | text_factuality_chinese#15 · text_longer_query#23 |
| 21 | Muse Spark 1.3 (Max) | 20.0 | 3 | text_chinese#21 · text_style_control_chinese#21 · text_longer_query#18 |
| 22 | GPT-5.6 Sol (xHigh) | 21.2 | 4 | text_chinese#29 · text_style_control_chinese#17 · text_factuality_chinese#10 · text_longer_query#29 |
| 23 | Kimi K3 (Max) | 21.8 | 4 | text_chinese#26 · text_style_control_chinese#14 · text_factuality_chinese#30 · text_longer_query#17 |
| 24 | Gemini 3 Pro | 22.0 | 2 | text_chinese#30 · text_factuality_chinese#14 |
| 25 | Gemini 3.6 Flash (High) | 22.3 | 3 | text_chinese#17 · text_style_control_chinese#22 · text_factuality_chinese#28 |
| 26 | Gemini 3.5 Flash (High) | 24.0 | 3 | text_chinese#27 · text_factuality_chinese#23 · text_longer_query#22 |
| 27 | Claude Opus 4.8 (High) | 24.5 | 2 | text_style_control_chinese#28 · text_longer_query#21 |
| 28 | Gemini 3.1 Pro Preview | 24.8 | 4 | text_chinese#22 · text_style_control_chinese#26 · text_factuality_chinese#27 · text_longer_query#24 |
| 29 | GLM-5.3-Flash | 25.0 | 3 | text_chinese#23 · text_style_control_chinese#25 · text_longer_query#27 |
| 30 | Gemini 3.5 Flash (Medium) | 27.0 | 2 | text_chinese#25 · text_factuality_chinese#29 |

**补充证据（跨命名体系，不作合成）**：
- **中文主切片 前三**：Gemini 4 Carbon (High)（1614.1）；Gemini 4 Argon (High)（1606.0）；Claude Fable 5.1 (Max)（1580.4）

---

## 3）全网搜集资料并整理为结构化数据

**口径**：客观为主（抽取/工具编排官方榜）+ 搜索偏好补充　|　**窗口内合成榜**：3/3 张（全部 Top30 切片）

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
- **Search Arena 偏好 前三**：Qwen3.8-Max（1259.8）；GPT-5.6 Sol (xHigh)（1257.8）；Claude Opus 4.6 (Search)（1251.7）
- **Search 事实性偏好 前三**：GPT-5.6 Sol (xHigh)（1249.5）；GPT-5.5 (Search)（1246.3）；Qwen3.8-Max（1242.9）
- **Agent 真实会话 IPS 前三**：Claude Opus 5.5 (Max)（0.200）；Gemini 4 Carbon (High)（0.166）；Claude Sonnet 5.5 (Max)（0.160）

---

## 4）金融数据建模与量化分析

**口径**：客观为主（数学竞赛 + 决策校准 + 代码）+ 金融行业偏好切片补充　|　**窗口内合成榜**：4/4 张（全部 Top30 切片）

| # | 模型 | 平均名次 | 入选榜数 | 各榜证据（榜#名次） |
|---:|---|---:|---:|---|
| 1 | FINAL-Bench/Darwin-180B-RSI | 1.5 | 2 | matharena-aime-2026#2 · matharena-hmmt-feb-2026#1 |
| 2 | zai-org/GLM-5.2 | 3.5 | 2 | matharena-aime-2026#3 · matharena-hmmt-feb-2026#4 |
| 3 | deepseek-ai/DeepSeek-V4-Pro | 4.0 | 2 | matharena-hmmt-feb-2026#2 · swe-bench-swe-bench-verified#6 |
| 4 | reflection/Beam-1.0-501B-A23B | 4.5 | 2 | matharena-aime-2026#4 · swe-bench-swe-bench-verified#5 |
| 5 | moonshotai/Kimi-K2.6 | 6.3 | 3 | matharena-aime-2026#8 · matharena-hmmt-feb-2026#3 · swe-bench-swe-bench-verified#8 |
| 6 | moonshotai/Kimi-K2.5 | 9.0 | 2 | matharena-aime-2026#9 · matharena-hmmt-feb-2026#9 |
| 7 | thinkingmachines/Inkling-Small | 9.3 | 3 | matharena-aime-2026#13 · matharena-hmmt-feb-2026#6 · swe-bench-swe-bench-verified#9 |
| 8 | thinkingmachines/Inkling | 11.0 | 2 | matharena-aime-2026#5 · swe-bench-swe-bench-verified#17 |
| 9 | zai-org/GLM-5 | 12.3 | 3 | matharena-aime-2026#10 · matharena-hmmt-feb-2026#12 · swe-bench-swe-bench-verified#15 |
| 10 | stepfun-ai/Step-3.5-Flash | 14.7 | 3 | matharena-aime-2026#7 · matharena-hmmt-feb-2026#11 · swe-bench-swe-bench-verified#26 |
| 11 | Qwen/Qwen3.5-397B-A17B | 15.3 | 3 | matharena-aime-2026#20 · matharena-hmmt-feb-2026#7 · swe-bench-swe-bench-verified#19 |
| 12 | zai-org/GLM-5.1 | 15.5 | 2 | matharena-aime-2026#14 · matharena-hmmt-feb-2026#17 |
| 13 | INCModel3/GLM-5.1-MXFP4-Mixed-CT-AutoRound | 16.5 | 2 | matharena-aime-2026#15 · matharena-hmmt-feb-2026#18 |
| 14 | inclusionAI/Ling-3.0-flash | 16.5 | 2 | matharena-aime-2026#23 · matharena-hmmt-feb-2026#10 |
| 15 | Qwen/Qwen3.6-27B | 16.7 | 3 | matharena-aime-2026#18 · matharena-hmmt-feb-2026#14 · swe-bench-swe-bench-verified#18 |
| 16 | paradigma-inc/limite-1b-violetto | 17.0 | 2 | matharena-aime-2026#19 · matharena-hmmt-feb-2026#15 |
| 17 | meta-models/Muse-Glimmer-30B | 18.0 | 2 | matharena-aime-2026#16 · swe-bench-swe-bench-verified#20 |
| 18 | Qwen/Qwen3.6-35B-A3B | 20.0 | 2 | matharena-aime-2026#24 · matharena-hmmt-feb-2026#16 |
| 19 | inclusionAI/Ring-2.6-1T | 20.5 | 2 | matharena-aime-2026#11 · swe-bench-swe-bench-verified#30 |
| 20 | nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 | 20.5 | 2 | matharena-aime-2026#28 · matharena-hmmt-feb-2026#13 |
| 21 | Qwen/Qwen3.5-27B | 23.0 | 2 | matharena-aime-2026#27 · matharena-hmmt-feb-2026#19 |
| 22 | nvidia/Nemotron-Cascade-2-30B-A3B | 23.0 | 2 | matharena-aime-2026#26 · matharena-hmmt-feb-2026#20 |
| 23 | Qwen/Qwen3-30B-A3B-Thinking-2507 | 25.5 | 2 | matharena-aime-2026#30 · matharena-hmmt-feb-2026#21 |

**⚠️ 单榜突出、但未达「≥2 榜」门槛（可能为同模型不同仓库名被拆开，或该模型只提交了这一个榜）：**
- FINAL-Bench/Darwin-27B-ZTC-v5（localllama-typed-decisions#1）
- deepseek-ai/DeepSeek-V4.1-Flash（matharena-aime-2026#1）
- ornith-ai/Ornith-1.5-397B（swe-bench-swe-bench-verified#1）
- FINAL-Bench/Darwin-27B-RSI-Decision（localllama-typed-decisions#2）
- mindlab-research/Macaron-V1-Venti（swe-bench-swe-bench-verified#2）
- FINAL-Bench/Darwin-27B-ZTC（localllama-typed-decisions#3）
- mindlab-research/Macaron-V1-Coding-Venti（swe-bench-swe-bench-verified#3）

**补充证据（跨命名体系，不作合成）**：
- **行业·商业/金融偏好切片 前三**：Gemini 4 Argon (High)（1520.3）；Gemini 4 Carbon (High)（1519.4）；Claude Opus 5 (Max)（1498.9）
- **综合知识 MMLU-Pro 前三**：internlm/Intern-S2-Preview-397B（89.8）；FINAL-Bench/Darwin-180B-RSI（88.1）；MiniMaxAI/MiniMax-M2.1（88.0）

---

## 5）长程任务的协调编排

**口径**：客观为主（长程/终端/Agent 官方榜族）+ 真实会话 IPS 补充　|　**窗口内合成榜**：6/6 张（全部 Top30 切片）

| # | 模型 | 平均名次 | 入选榜数 | 各榜证据（榜#名次） |
|---:|---|---:|---:|---|
| 1 | moonshotai/Kimi-K3.1-Pro | 1.0 | 2 | mercor-apex-agents#1 · agents-last-exam-agents-last-exam#1 |
| 2 | XiaomiMiMo/MiMo-V2.6-Pro-RL | 2.0 | 3 | agents-last-exam-agents-last-exam#3 · harborframework-terminal-bench-2-1#2 · hkust-nlp-toolathlon#1 |
| 3 | moonshotai/Kimi-K2.7-Code | 3.0 | 2 | intelligencelab-long-horizon-terminal-bench#4 · internlm-wildclawbench#2 |
| 4 | moonshotai/Kimi-K3 | 3.8 | 5 | intelligencelab-long-horizon-terminal-bench#1 · mercor-apex-agents#2 · agents-last-exam-agents-last-exam#5 · internlm-wildclawbench#9 · hkust-nlp-toolathlon#2 |
| 5 | MiniMaxAI/MiniMax-M3 | 4.0 | 2 | intelligencelab-long-horizon-terminal-bench#3 · mercor-apex-agents#5 |
| 6 | deepseek-ai/DeepSeek-V4-Pro-0813 | 4.5 | 2 | harborframework-terminal-bench-2-1#4 · hkust-nlp-toolathlon#5 |
| 7 | deepseek-ai/DeepSeek-V4-Pro | 4.7 | 3 | intelligencelab-long-horizon-terminal-bench#2 · agents-last-exam-agents-last-exam#9 · internlm-wildclawbench#3 |
| 8 | tencent/Hy4-preview | 5.7 | 3 | mercor-apex-agents#3 · harborframework-terminal-bench-2-1#8 · hkust-nlp-toolathlon#6 |
| 9 | Qwen/Qwen3.8-2.4T-A95B | 6.0 | 3 | harborframework-terminal-bench-2-1#6 · internlm-wildclawbench#1 · hkust-nlp-toolathlon#11 |
| 10 | XiaomiMiMo/MiMo-V2.6-Flash-RL | 6.0 | 3 | agents-last-exam-agents-last-exam#6 · harborframework-terminal-bench-2-1#5 · hkust-nlp-toolathlon#7 |
| 11 | zai-org/GLM-5.3 | 6.0 | 2 | harborframework-terminal-bench-2-1#3 · hkust-nlp-toolathlon#9 |
| 12 | zai-org/GLM-5.1 | 6.5 | 2 | intelligencelab-long-horizon-terminal-bench#5 · internlm-wildclawbench#8 |
| 13 | Qwen/Qwen3.8-Flash-Next | 7.5 | 2 | agents-last-exam-agents-last-exam#7 · hkust-nlp-toolathlon#8 |
| 14 | deepseek-ai/DeepSeek-V4-Flash-Vision-Exp | 7.5 | 2 | harborframework-terminal-bench-2-1#11 · hkust-nlp-toolathlon#4 |
| 15 | MiniMaxAI/MiniMax-M2.5 | 8.0 | 2 | mercor-apex-agents#11 · internlm-wildclawbench#5 |
| 16 | ornith-ai/Ornith-1.5-397B | 9.5 | 2 | harborframework-terminal-bench-2-1#7 · hkust-nlp-toolathlon#12 |
| 17 | Qwen/Qwen3.5-397B-A17B | 10.0 | 2 | mercor-apex-agents#10 · internlm-wildclawbench#10 |
| 18 | zai-org/GLM-5.2 | 10.3 | 3 | intelligencelab-long-horizon-terminal-bench#7 · harborframework-terminal-bench-2-1#12 · internlm-wildclawbench#12 |
| 19 | zai-org/GLM-5 | 11.5 | 2 | mercor-apex-agents#7 · internlm-wildclawbench#16 |
| 20 | moonshotai/Kimi-K2.5 | 12.0 | 2 | mercor-apex-agents#9 · internlm-wildclawbench#15 |
| 21 | Qwen/Qwen3.8-27B | 12.3 | 3 | agents-last-exam-agents-last-exam#8 · harborframework-terminal-bench-2-1#22 · internlm-wildclawbench#7 |
| 22 | deepseek-ai/DeepSeek-V4-Flash-0731 | 13.0 | 2 | harborframework-terminal-bench-2-1#13 · hkust-nlp-toolathlon#13 |
| 23 | tencent/Hy3 | 13.8 | 4 | intelligencelab-long-horizon-terminal-bench#8 · mercor-apex-agents#6 · harborframework-terminal-bench-2-1#23 · internlm-wildclawbench#18 |
| 24 | nex-agi/Nex-N2.5-Pro | 14.0 | 2 | harborframework-terminal-bench-2-1#14 · hkust-nlp-toolathlon#14 |
| 25 | dots-studio/dots3-note-prev | 14.2 | 4 | mercor-apex-agents#4 · harborframework-terminal-bench-2-1#21 · internlm-wildclawbench#17 · hkust-nlp-toolathlon#15 |
| 26 | meta-models/Muse-Spark-Open-816B-A42B | 15.0 | 2 | harborframework-terminal-bench-2-1#20 · hkust-nlp-toolathlon#10 |
| 27 | internlm/Intern-S2-Preview-397B | 16.0 | 2 | harborframework-terminal-bench-2-1#26 · internlm-wildclawbench#6 |
| 28 | nitrai-research/Moderato-V1-Pro | 18.5 | 2 | harborframework-terminal-bench-2-1#17 · internlm-wildclawbench#20 |
| 29 | poolside/Laguna-S-2.1 | 20.5 | 2 | harborframework-terminal-bench-2-1#25 · hkust-nlp-toolathlon#16 |

**⚠️ 单榜突出、但未达「≥2 榜」门槛（可能为同模型不同仓库名被拆开，或该模型只提交了这一个榜）：**
- deepseek-ai/DeepSeek-V4.1-Flash（harborframework-terminal-bench-2-1#1）
- deepseek-ai/DeepSeek-V4.1-Flash-1017（agents-last-exam-agents-last-exam#2）
- mindlab-research/Macaron-V1.1（hkust-nlp-toolathlon#3）

**补充证据（跨命名体系，不作合成）**：
- **Agent 真实会话 IPS 前三**：Claude Opus 5.5 (Max)（0.200）；Gemini 4 Carbon (High)（0.166）；Claude Sonnet 5.5 (Max)（0.160）
- **TB 2.0（上一代）前三**：mindlab-research/Macaron-V1-Venti（87.6）；zai-org/GLM-5.1（69.0）；INCModel3/GLM-5.1-MXFP4-Mixed-CT-AutoRound（69.0）

---
