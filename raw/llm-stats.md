# LLM Stats 数据源快照（自动生成，勿手改）

- 生成时间：2026-11-11 22:27:42 +0800
- 主传输：rest；请求数：71
- 表数：70；失败来源：0

## LLM Stats 综合榜 · 代码与软件工程
- id: `llmstats_rank_code`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=code，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 28 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 code-bench。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Claude Fable 5.2 | anthropic | 50.74 |
| 2 | Claude Opus 5.5 | anthropic | 48.8 |
| 3 | Claude Sonnet 5.5 | anthropic | 47.07 |
| 4 | Gemini 4 Carbon | google | 46.43 |
| 5 | Claude Mythos 5.2 | anthropic | 45.14 |
| 6 | GPT-6 Astra | openai | 45.11 |
| 7 | Claude Mythos Preview | anthropic | 43.23 |
| 8 | Claude Fable 5 | anthropic | 43.02 |
| 9 | Muse Wonder Full | meta | 42.98 |
| 10 | Gemini 4 Argon | google | 42.26 |
| 11 | Kimi K3.1 Pro | moonshotai | 41.73 |
| 12 | GPT-5.6 Sol | openai | 41.63 |
| 13 | Muse Wonder | meta | 40.43 |
| 14 | DeepSeek-V4.1-Flash | deepseek | 40.08 |
| 15 | Kimi K3 | moonshotai | 39.97 |
| 16 | DeepSeek-V4.1-Flash-1017 | deepseek | 39.78 |
| 17 | GLM-5.3 | zai-org | 39.11 |
| 18 | Muse Spark 1.3 | meta | 38.98 |
| 19 | GPT-6.1 Sol | openai | 38.81 |
| 20 | Claude Opus 5 | anthropic | 38.78 |
| 21 | Claude Opus 4.8 | anthropic | 38.43 |
| 22 | Claude Haiku 5.5 | anthropic | 38.4 |
| 23 | MiMo-V2.6-Pro | xiaomi | 38.34 |
| 24 | GPT-5.6 Terra | openai | 38.29 |
| 25 | DeepSeek-V4-Pro-0813 | deepseek | 38.13 |
| 26 | MiniMax M3.1 Flash | minimax | 38.03 |
| 27 | LongCat-2.5 | meituan | 38.03 |
| 28 | SWE-2 | cognition | 37.99 |

## LLM Stats 综合榜 · 数学
- id: `llmstats_rank_math`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=math，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Claude Mythos Preview | anthropic | 47.31 |
| 2 | Claude Fable 5.2 | anthropic | 46.8 |
| 3 | Claude Fable 5.1 | anthropic | 43.84 |
| 4 | Claude Opus 5 | anthropic | 42.99 |
| 5 | Qwen3.7 Max | qwen | 42.68 |
| 6 | Gemini 3.1 Pro | google | 42.56 |
| 7 | Claude Opus 5.5 | anthropic | 42.15 |
| 8 | Kimi K3 | moonshotai | 41.95 |
| 9 | Claude Fable 5 | anthropic | 41.82 |
| 10 | GLM-5.3 | zai-org | 41.7 |
| 11 | Grok-4 Heavy | xai | 41.65 |
| 12 | GLM-5.2 | zai-org | 41.38 |
| 13 | Muse Spark 1.1 | meta | 41.13 |
| 14 | Claude Opus 4.6 | anthropic | 40.47 |
| 15 | DeepSeek-V4-Pro-Max | deepseek | 40.16 |
| 16 | Muse Spark | meta | 40.08 |
| 17 | Claude Opus 4.8 | anthropic | 39.8 |
| 18 | Seed 2.1 Pro | bytedance | 39.64 |
| 19 | Claude Opus 4.7 | anthropic | 39.43 |
| 20 | Qwen3.7-Plus | qwen | 39.37 |
| 21 | DeepSeek-V4-Flash-Max | deepseek | 39.15 |
| 22 | Seed 2.1 Turbo | bytedance | 38.9 |
| 23 | Qwen3.6 Plus | qwen | 38.83 |
| 24 | GPT-5.2 Pro | openai | 38.5 |
| 25 | Kimi K3.1 Pro | moonshotai | 38.46 |
| 26 | GPT-5.5 | openai | 38.44 |
| 27 | Hy4 preview | tencent | 38.29 |
| 28 | DeepSeek-V4-Pro-0813 | deepseek | 38.27 |
| 29 | Claude Sonnet 5.5 | anthropic | 37.96 |
| 30 | Sakana Namazu | sakana | 37.78 |

## LLM Stats 综合榜 · 推理
- id: `llmstats_rank_reasoning`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=reasoning，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Claude Fable 5.2 | anthropic | 60.25 |
| 2 | Claude Opus 5.5 | anthropic | 57.6 |
| 3 | Claude Sonnet 5.5 | anthropic | 55.63 |
| 4 | GPT-6 Astra | openai | 55.39 |
| 5 | Claude Mythos Preview | anthropic | 54.67 |
| 6 | Kimi K3.1 Pro | moonshotai | 53.91 |
| 7 | Gemini 4 Carbon | google | 53.48 |
| 8 | Claude Mythos 5.2 | anthropic | 53.32 |
| 9 | Claude Opus 5 | anthropic | 52.59 |
| 10 | Gemini 4 Argon | google | 51.32 |
| 11 | GPT-5.6 Sol | openai | 51.16 |
| 12 | GPT-6.1 Sol | openai | 50.29 |
| 13 | Kimi K3 | moonshotai | 50.24 |
| 14 | Muse Spark 1.3 | meta | 50.09 |
| 15 | Claude Fable 5 | anthropic | 50.04 |
| 16 | GLM-5.3 | zai-org | 49.79 |
| 17 | Claude Fable 5.1 | anthropic | 49.56 |
| 18 | Claude Opus 4.8 | anthropic | 49.22 |
| 19 | Qwen3.8 Max | qwen | 49.13 |
| 20 | Hy4 preview | tencent | 48.87 |
| 21 | Muse Spark 1.1 | meta | 48.64 |
| 22 | GPT-6.1 Terra | openai | 48.34 |
| 23 | LongCat-2.5 | meituan | 48.04 |
| 24 | Qwen3.8-Flash-Next | qwen | 48.01 |
| 25 | Qwen3.8 Flash | qwen | 47.93 |
| 26 | Inkling 2 Small | thinking-machines | 47.84 |
| 27 | DeepSeek-V4.1-Flash-1017 | deepseek | 47.74 |
| 28 | DeepSeek-V4-Pro-0813 | deepseek | 47.2 |
| 29 | GLM-5.3-Flash | zai-org | 47.12 |
| 30 | DeepSeek-V4.1-Flash | deepseek | 46.95 |

## LLM Stats 综合榜 · 通用能力
- id: `llmstats_rank_general`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=general，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 28 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-text。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Claude Fable 5.2 | anthropic | 61.25 |
| 2 | Claude Mythos 5.2 | anthropic | 59.62 |
| 3 | Claude Opus 5.5 | anthropic | 58.9 |
| 4 | Gemini 4 Carbon | google | 57.48 |
| 5 | Claude Sonnet 5.5 | anthropic | 57.16 |
| 6 | GPT-6 Astra | openai | 56.84 |
| 7 | Kimi K3.1 Pro | moonshotai | 55.15 |
| 8 | Claude Mythos Preview | anthropic | 53.85 |
| 9 | Gemini 4 Argon | google | 53.81 |
| 10 | GPT-6.1 Sol | openai | 53.07 |
| 11 | Claude Opus 5 | anthropic | 52.99 |
| 12 | Muse Wonder Full | meta | 52.75 |
| 13 | Claude Fable 5 | anthropic | 52.42 |
| 14 | GPT-5.6 Sol | openai | 52.36 |
| 15 | Claude Fable 5.1 | anthropic | 52.16 |
| 16 | Muse Spark 1.3 | meta | 51.93 |
| 17 | Kimi K3 | moonshotai | 51.17 |
| 18 | DeepSeek-V4.1-Flash-1017 | deepseek | 50.67 |
| 19 | Qwen3.8 Max | qwen | 50.3 |
| 20 | GLM-5.3 | zai-org | 50.23 |
| 21 | LongCat-2.5 | meituan | 49.74 |
| 22 | Muse Wonder | meta | 49.62 |
| 23 | Claude Opus 4.8 | anthropic | 49.3 |
| 24 | DeepSeek-V4-Pro-0813 | deepseek | 49.27 |
| 25 | DeepSeek-V4.1-Flash | deepseek | 49.18 |
| 26 | Claude Haiku 5.5 | anthropic | 49.13 |
| 27 | Hy4 preview | tencent | 48.86 |
| 28 | GPT-5.6 Terra | openai | 48.68 |

## LLM Stats 综合榜 · 对话
- id: `llmstats_rank_chat`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=chat，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-text。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | LFM3-1.7B | liquid | 34.07 |
| 2 | Nova 2 Omni | amazon | 31.67 |
| 3 | Nova 2 Pro | amazon | 29.89 |
| 4 | Qwen3.5-397B-A17B | qwen | 29.31 |
| 5 | Nova 2 Lite | amazon | 28.92 |
| 6 | Muse Glimmer-30B | meta | 28.63 |
| 7 | Qwen3.5-27B | qwen | 28.63 |
| 8 | Qwen3 Max Thinking | qwen | 28.55 |
| 9 | Qwen3.7-Plus | qwen | 27.77 |
| 10 | Claude 3.7 Sonnet | anthropic | 27.71 |
| 11 | Qwen3.5-122B-A10B | qwen | 27.68 |
| 12 | LongCat-Flash-Thinking-2601 | meituan | 27.21 |
| 13 | Qwen3.7 Max | qwen | 26.76 |
| 14 | Qwen3.6 Plus | qwen | 26.72 |
| 15 | Claude Sonnet 4.5 | anthropic | 26.7 |
| 16 | GPT-5 | openai | 26.66 |
| 17 | Claude Opus 4.1 | anthropic | 25.2 |
| 18 | Seed 1.8 | bytedance | 25.15 |
| 19 | LongCat-Flash-Thinking | meituan | 24.57 |
| 20 | Nemotron 3 Ultra (550B A55B) | nvidia | 24.33 |
| 21 | o3 | openai | 24.15 |
| 22 | Qwen3.5-35B-A3B | qwen | 24.08 |
| 23 | Ling 3.0 Flash | inclusionai | 23.95 |
| 24 | Claude Opus 4 | anthropic | 23.81 |
| 25 | GPT-5.1 Thinking | openai | 23.5 |
| 26 | GPT-5.1 Instant | openai | 23.46 |
| 27 | GPT-5.1 | openai | 23.42 |
| 28 | Nova Pro | amazon | 23.17 |
| 29 | Llama 3.3 70B Instruct | meta | 23.09 |
| 30 | Qwen3.5-9B | qwen | 22.88 |

## LLM Stats 综合榜 · 长上下文
- id: `llmstats_rank_long_context`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=long_context，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-text。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Muse Spark 1.3 | meta | 31.67 |
| 2 | GPT-5.6 Sol | openai | 30.81 |
| 3 | Gemini 3.7 Flash | google | 29.65 |
| 4 | Beam 1.0 | reflection | 29.25 |
| 5 | Gemini 4 Argon | google | 28.63 |
| 6 | Qwen3.8 Max | qwen | 27.78 |
| 7 | Seed 2.1 Pro | bytedance | 27.58 |
| 8 | Seed 2.1 Turbo | bytedance | 27.4 |
| 9 | Solar Mini 4 | upstage | 26.52 |
| 10 | Qwen3.7-Plus | qwen | 25.87 |
| 11 | Gemini 4 Carbon | google | 25.81 |
| 12 | GPT-5.6 Terra | openai | 25.34 |
| 13 | Muse Glimmer-30B | meta | 24.97 |
| 14 | Gemini 3.8 Flash | google | 24.73 |
| 15 | Claude Opus 4.6 | anthropic | 23.87 |
| 16 | Qwen3.6 Plus | qwen | 23.48 |
| 17 | Mercury 3 | inceptionlabs | 22.94 |
| 18 | Kimi K2.5 | moonshotai | 22.88 |
| 19 | Qwen3.5-397B-A17B | qwen | 22.55 |
| 20 | MiniMax M1 40K | minimax | 21.85 |
| 21 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 21.38 |
| 22 | K2 Horizon 375B-A23B | ifm | 21.18 |
| 23 | Qwen3.5-122B-A10B | qwen | 21.12 |
| 24 | GPT-5.6 Luna | openai | 20.44 |
| 25 | GPT-5.5 | openai | 20.3 |
| 26 | Qwen3.5-27B | qwen | 20.21 |
| 27 | Hy3 | tencent | 20.14 |
| 28 | Claude Opus 4.8 | anthropic | 19.83 |
| 29 | MiniCPM-SALA | openbmb | 19.75 |
| 30 | MiniMax M1 80K | minimax | 19.5 |

## LLM Stats 综合榜 · 指令遵循
- id: `llmstats_rank_instruction_following`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=instruction_following，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-text。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Qwen3.8 Max | qwen | 32.32 |
| 2 | Inkling-Small | thinking-machines | 31.05 |
| 3 | Qwen3.7-Plus | qwen | 30.36 |
| 4 | LFM3-1.7B | liquid | 29.9 |
| 5 | Nemotron 3 Ultra (550B A55B) | nvidia | 29.89 |
| 6 | Qwen3.7 Max | qwen | 29.77 |
| 7 | Qwen3.5-27B | qwen | 29.08 |
| 8 | Qwen3.8-Flash-Next | qwen | 28.95 |
| 9 | Qwen3.8 Flash | qwen | 28.9 |
| 10 | Hermes 3 70B | nous-research | 28.13 |
| 11 | Nova 2 Pro | amazon | 27.38 |
| 12 | Qwen3.5-122B-A10B | qwen | 26.93 |
| 13 | Inkling | thinking-machines | 26.67 |
| 14 | Qwen3.5-397B-A17B | qwen | 26.53 |
| 15 | o3-mini | openai | 26.4 |
| 16 | Qwen3.6 Plus | qwen | 26.34 |
| 17 | Beam 1.0 | reflection | 26.0 |
| 18 | Qwen3.8-27B | qwen | 25.36 |
| 19 | Ling 3.0 Flash | inclusionai | 25.25 |
| 20 | IBM Granite 4.2 8B | ibm | 24.74 |
| 21 | Claude 3.7 Sonnet | anthropic | 24.44 |
| 22 | Nemotron Labs Dory 1.0 (4B) | nvidia | 23.62 |
| 23 | Qwen3 Max Thinking | qwen | 23.35 |
| 24 | Nova Pro | amazon | 23.17 |
| 25 | Llama 3.3 70B Instruct | meta | 23.09 |
| 26 | IBM Granite 4.2 30B | ibm | 23.02 |
| 27 | Muse Glimmer-30B | meta | 22.44 |
| 28 | Qwen3-235B-A22B-Thinking-2507 | qwen | 22.02 |
| 29 | Mercury 3 | inceptionlabs | 21.87 |
| 30 | Gemma 3 27B | google | 21.36 |

## LLM Stats 综合榜 · 写作
- id: `llmstats_rank_writing`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=writing，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-text。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Qwen3-235B-A22B-Thinking-2507 | qwen | 27.75 |
| 2 | Qwen3 235B A22B | qwen | 26.07 |
| 3 | Qwen3-235B-A22B-Instruct-2507 | qwen | 24.67 |
| 4 | Qwen3 32B | qwen | 24.48 |
| 5 | MiMo-V2-Flash | xiaomi | 24.22 |
| 6 | Qwen3 VL 235B A22B Instruct | qwen | 23.98 |
| 7 | Qwen3-Next-80B-A3B-Instruct | qwen | 23.62 |
| 8 | Qwen3 30B A3B | qwen | 21.73 |
| 9 | Qwen3 VL 235B A22B Thinking | qwen | 21.46 |
| 10 | GPT-5 | openai | 21.05 |
| 11 | Llama-3.3 Nemotron Super 49B v1 | nvidia | 20.56 |
| 12 | Qwen2.5 72B Instruct | qwen | 19.56 |
| 13 | Mistral Small 3 24B Instruct | mistral | 19.48 |
| 14 | o3-mini | openai | 18.98 |
| 15 | Grok-4.1 Thinking | xai | 18.88 |
| 16 | Phi 4 Reasoning Plus | microsoft | 17.48 |
| 17 | Qwen3 14B | qwen | 17.32 |
| 18 | o3 | openai | 17.03 |
| 19 | Nemotron 3 Super (120B A12B) | nvidia | 16.89 |
| 20 | Qwen3 VL 32B Instruct | qwen | 16.73 |
| 21 | Qwen3 VL 32B Thinking | qwen | 16.7 |
| 22 | DeepSeek-V2.5 | deepseek | 16.02 |
| 23 | Sarvam-105B | sarvamai | 15.7 |
| 24 | Phi 4 | microsoft | 15.6 |
| 25 | Mistral Medium 3.5 | mistral | 15.23 |
| 26 | Grok-4.1 | xai | 15.04 |
| 27 | Granite 3.3 8B Instruct | ibm | 14.77 |
| 28 | Granite 3.3 8B Base | ibm | 14.74 |
| 29 | Phi 4 Reasoning | microsoft | 14.69 |
| 30 | IBM Granite 4.2 30B | ibm | 14.54 |

## LLM Stats 综合榜 · Agent
- id: `llmstats_rank_agents`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=agents，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 28 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Claude Fable 5.2 | anthropic | 47.12 |
| 2 | Claude Mythos 5.2 | anthropic | 44.62 |
| 3 | Claude Opus 5.5 | anthropic | 44.49 |
| 4 | Gemini 4 Carbon | google | 44.41 |
| 5 | GPT-6 Astra | openai | 43.33 |
| 6 | Claude Sonnet 5.5 | anthropic | 42.7 |
| 7 | Kimi K3.1 Pro | moonshotai | 40.88 |
| 8 | Muse Wonder Full | meta | 40.86 |
| 9 | Gemini 4 Argon | google | 40.53 |
| 10 | DeepSeek-V4.1-Flash-1017 | deepseek | 38.66 |
| 11 | GPT-5.6 Sol | openai | 38.23 |
| 12 | Claude Fable 5 | anthropic | 38.05 |
| 13 | Muse Wonder | meta | 37.81 |
| 14 | GPT-6.1 Terra | openai | 37.74 |
| 15 | DeepSeek-V4.1-Flash | deepseek | 37.72 |
| 16 | Claude Opus 5 | anthropic | 37.66 |
| 17 | Claude Fable 5.1 | anthropic | 37.65 |
| 18 | Muse Spark 1.3 | meta | 37.64 |
| 19 | GPT-6.1 Sol | openai | 37.56 |
| 20 | Kimi K3 | moonshotai | 36.89 |
| 21 | GLM-5.3 | zai-org | 36.4 |
| 22 | LongCat-2.5 | meituan | 35.79 |
| 23 | Claude Mythos Preview | anthropic | 35.77 |
| 24 | MiMo-V2.6-Pro | xiaomi | 35.69 |
| 25 | MiniMax M3.1 Flash | minimax | 35.42 |
| 26 | Qwen3.8 Max | qwen | 35.42 |
| 27 | SWE-2 | cognition | 35.09 |
| 28 | GPT-5.6 Terra | openai | 35.03 |

## LLM Stats 综合榜 · 工具调用
- id: `llmstats_rank_tool_calling`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=tool_calling，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Claude Mythos 5.2 | anthropic | 38.01 |
| 2 | Claude Fable 5.2 | anthropic | 37.12 |
| 3 | Claude Sonnet 5.5 | anthropic | 35.11 |
| 4 | GPT-6 Astra | openai | 34.87 |
| 5 | Gemini 4 Carbon | google | 34.31 |
| 6 | Claude Opus 5.5 | anthropic | 33.36 |
| 7 | GPT-6.1 Terra | openai | 32.36 |
| 8 | DeepSeek-V4.1-Flash | deepseek | 31.88 |
| 9 | Gemini 4 Argon | google | 31.38 |
| 10 | DeepSeek-V4.1-Flash-1017 | deepseek | 31.04 |
| 11 | Llama 3.1 405B Instruct | meta | 30.82 |
| 12 | Muse Spark 1.3 | meta | 30.63 |
| 13 | Kimi K3 | moonshotai | 30.62 |
| 14 | Mistral Large 4 | mistral | 30.62 |
| 15 | GLM-5.3 | zai-org | 30.34 |
| 16 | Qwen3.8-Flash-Next | qwen | 29.97 |
| 17 | Qwen3.8 Flash | qwen | 29.9 |
| 18 | LongCat-2.5 | meituan | 29.89 |
| 19 | Claude Mythos Preview | anthropic | 29.72 |
| 20 | Gemini 3.5 Flash | google | 29.64 |
| 21 | Kimi K3.1 Pro | moonshotai | 29.61 |
| 22 | Muse Spark 1.1 | meta | 29.57 |
| 23 | MiMo-V2.6-Pro | xiaomi | 29.54 |
| 24 | GLM-5.3-Flash | zai-org | 29.14 |
| 25 | Qwen3.8 Max | qwen | 29.13 |
| 26 | GPT-5.6 Sol | openai | 28.85 |
| 27 | Hy4 preview | tencent | 28.66 |
| 28 | Inkling 2 Small | thinking-machines | 28.31 |
| 29 | Claude Mythos 5.1 | anthropic | 28.11 |
| 30 | Claude Opus 4.8 | anthropic | 27.82 |

## LLM Stats 综合榜 · 视觉理解
- id: `llmstats_rank_vision`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=vision，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-media。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Claude Fable 5.2 | anthropic | 48.07 |
| 2 | Claude Opus 5.5 | anthropic | 41.53 |
| 3 | Claude Fable 5.1 | anthropic | 41.14 |
| 4 | GPT-6 Astra | openai | 40.99 |
| 5 | Kimi K3.1 Pro | moonshotai | 40.18 |
| 6 | Claude Mythos Preview | anthropic | 39.54 |
| 7 | Claude Opus 5 | anthropic | 37.96 |
| 8 | Claude Sonnet 5.5 | anthropic | 37.73 |
| 9 | Qwen3.8 Max | qwen | 37.46 |
| 10 | Claude Opus 4.8 | anthropic | 36.97 |
| 11 | Kimi K3 | moonshotai | 35.87 |
| 12 | GPT-6.1 Sol | openai | 35.78 |
| 13 | Gemini 4 Argon | google | 35.75 |
| 14 | Claude Fable 5 | anthropic | 35.68 |
| 15 | GPT-5.5 | openai | 35.34 |
| 16 | Gemini 4 Carbon | google | 35.19 |
| 17 | Muse Spark 1.1 | meta | 34.64 |
| 18 | GLM-5.3 | zai-org | 34.51 |
| 19 | Seed 2.1 Pro | bytedance | 34.11 |
| 20 | Qwen3.8-Flash-Next | qwen | 33.71 |
| 21 | Qwen3.8 Flash | qwen | 33.68 |
| 22 | GPT-5.6 Sol | openai | 33.64 |
| 23 | Gemini 3.8 Flash | google | 33.57 |
| 24 | Claude Opus 4.7 | anthropic | 33.51 |
| 25 | Claude Sonnet 5 | anthropic | 33.51 |
| 26 | DeepSeek-V4-Pro-0813 | deepseek | 33.26 |
| 27 | Qwen3.8-27B | qwen | 32.76 |
| 28 | Gemini 3.6 Flash | google | 32.49 |
| 29 | LongCat-2.5 | meituan | 32.37 |
| 30 | DeepSeek-V4.1-Flash-1017 | deepseek | 32.19 |

## LLM Stats 综合榜 · 多模态
- id: `llmstats_rank_multimodal`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=multimodal，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-media。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Claude Fable 5.2 | anthropic | 44.49 |
| 2 | Claude Opus 5.5 | anthropic | 40.95 |
| 3 | Kimi K3.1 Pro | moonshotai | 40.41 |
| 4 | GPT-6 Astra | openai | 38.5 |
| 5 | Qwen3.8 Max | qwen | 38.1 |
| 6 | Claude Sonnet 5.5 | anthropic | 37.39 |
| 7 | Seed 2.1 Pro | bytedance | 36.73 |
| 8 | Claude Mythos Preview | anthropic | 36.56 |
| 9 | Kimi K3 | moonshotai | 36.54 |
| 10 | Gemini 4 Carbon | google | 36.42 |
| 11 | Claude Opus 4.8 | anthropic | 35.91 |
| 12 | Qwen3.8-27B | qwen | 35.86 |
| 13 | Gemini 4 Argon | google | 35.61 |
| 14 | GPT-6.1 Sol | openai | 35.36 |
| 15 | LongCat-2.5 | meituan | 34.76 |
| 16 | Qwen3.8-Flash-Next | qwen | 34.73 |
| 17 | Qwen3.8 Flash | qwen | 34.71 |
| 18 | DeepSeek-V4.1-Flash-1017 | deepseek | 34.54 |
| 19 | Qwen3.7-Plus | qwen | 34.4 |
| 20 | Gemini 3.8 Flash | google | 34.38 |
| 21 | GPT-5.6 Sol | openai | 33.79 |
| 22 | Gemini 3.6 Flash | google | 33.33 |
| 23 | Gemini 3.7 Flash | google | 32.82 |
| 24 | Muse Spark Open | meta | 32.75 |
| 25 | Seed 2.1 Turbo | bytedance | 32.41 |
| 26 | Muse Spark 1.1 | meta | 32.13 |
| 27 | Claude Fable 5.1 | anthropic | 32.01 |
| 28 | DeepSeek-V4.1-Flash | deepseek | 31.97 |
| 29 | Claude Mythos 5.2 | anthropic | 31.71 |
| 30 | Muse Spark | meta | 31.67 |

## LLM Stats 综合榜 · 语音
- id: `llmstats_rank_audio`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=audio，方法=trueskill，经 REST 获取）。原始返回 8 条，按模型名去重后 8 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 audio-bench。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Qwen3.8 Omni Flash | qwen | 15.49 |
| 2 | Nova 2 Omni | amazon | 12.77 |
| 3 | Inkling | thinking-machines | 12.19 |
| 4 | Gemini 2.0 Flash | google | 8.79 |
| 5 | Inkling-Small | thinking-machines | 8.68 |
| 6 | Gemma 4 12B | google | 4.52 |
| 7 | Gemini 2.0 Flash-Lite | google | -2.5 |
| 8 | Qwen2.5-Omni-7B | qwen | -2.54 |

## LLM Stats 综合榜 · 金融
- id: `llmstats_rank_finance`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=finance，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Qwen3.7 Max | qwen | 40.92 |
| 2 | Qwen3.5-397B-A17B | qwen | 38.87 |
| 3 | Qwen3.6 Plus | qwen | 37.1 |
| 4 | Qwen3.7-Plus | qwen | 37.04 |
| 5 | Ling 3.0 Flash Fin | inclusionai | 36.72 |
| 6 | Sakana Namazu | sakana | 36.34 |
| 7 | Seed 2.1 Pro | bytedance | 35.69 |
| 8 | Qwen3.5-122B-A10B | qwen | 35.12 |
| 9 | Qwen3.5-27B | qwen | 33.81 |
| 10 | MiniMax M2.1 | minimax | 33.38 |
| 11 | Qwen3-235B-A22B-Thinking-2507 | qwen | 33.19 |
| 12 | Seed 1.8 | bytedance | 32.77 |
| 13 | Qwen3 Max Thinking | qwen | 32.73 |
| 14 | Qwen3.6-27B | qwen | 32.35 |
| 15 | Qwen3 VL 235B A22B Thinking | qwen | 32.03 |
| 16 | DeepSeek-V4-Pro-Max | deepseek | 31.99 |
| 17 | Claude Opus 4.7 | anthropic | 31.59 |
| 18 | Kimi K2.5 | moonshotai | 31.36 |
| 19 | GLM-4.5 | zai-org | 31.33 |
| 20 | Qwen3.5-35B-A3B | qwen | 31.21 |
| 21 | ERNIE 5.0 | baidu | 30.76 |
| 22 | Seed 2.1 Turbo | bytedance | 30.74 |
| 23 | Gemini 3.5 Flash | google | 30.24 |
| 24 | Claude Sonnet 4.6 | anthropic | 29.97 |
| 25 | Muse Spark 1.1 | meta | 29.57 |
| 26 | GPT-5.5 | openai | 29.47 |
| 27 | GPT-5 | openai | 29.36 |
| 28 | Qwen3.6-35B-A3B | qwen | 29.32 |
| 29 | MAI-Thinking-1 | microsoft | 29.18 |
| 30 | DeepSeek-V4-Flash-0423 | deepseek | 29.11 |

## LLM Stats 综合榜 · 法律
- id: `llmstats_rank_legal`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=legal，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Qwen3.7 Max | qwen | 44.51 |
| 2 | Qwen3.7-Plus | qwen | 41.32 |
| 3 | Qwen3.6 Plus | qwen | 40.95 |
| 4 | Qwen3.5-397B-A17B | qwen | 38.87 |
| 5 | Sakana Namazu | sakana | 36.34 |
| 6 | Seed 2.1 Pro | bytedance | 35.53 |
| 7 | Qwen3.5-122B-A10B | qwen | 35.12 |
| 8 | Qwen3.5-27B | qwen | 33.81 |
| 9 | Nemotron 3 Ultra (550B A55B) | nvidia | 33.57 |
| 10 | MiniMax M2.1 | minimax | 33.38 |
| 11 | Qwen3-235B-A22B-Thinking-2507 | qwen | 33.31 |
| 12 | Seed 1.8 | bytedance | 32.77 |
| 13 | Qwen3 Max Thinking | qwen | 32.73 |
| 14 | Seed 2.1 Turbo | bytedance | 32.38 |
| 15 | Qwen3.6-27B | qwen | 32.35 |
| 16 | DeepSeek-V4-Pro-Max | deepseek | 31.99 |
| 17 | Qwen3 VL 235B A22B Thinking | qwen | 31.84 |
| 18 | Kimi K2.5 | moonshotai | 31.36 |
| 19 | Qwen3.5-35B-A3B | qwen | 31.21 |
| 20 | ERNIE 5.0 | baidu | 30.76 |
| 21 | GPT-5 | openai | 29.36 |
| 22 | Qwen3.6-35B-A3B | qwen | 29.32 |
| 23 | DeepSeek-V4-Flash-0423 | deepseek | 29.11 |
| 24 | Solar Pro 4 | upstage | 28.59 |
| 25 | DeepSeek-V4-Flash-Max | deepseek | 28.08 |
| 26 | Qwen3-235B-A22B-Instruct-2507 | qwen | 27.75 |
| 27 | Nemotron 3 Super (120B A12B) | nvidia | 27.14 |
| 28 | Qwen3 VL 32B Thinking | qwen | 27.06 |
| 29 | Qwen3 VL 235B A22B Instruct | qwen | 26.9 |
| 30 | o1 | openai | 26.83 |

## LLM Stats 综合榜 · 医疗健康
- id: `llmstats_rank_healthcare`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=healthcare，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Qwen3.7 Max | qwen | 44.84 |
| 2 | Qwen3.7-Plus | qwen | 42.13 |
| 3 | Qwen3.6 Plus | qwen | 42.03 |
| 4 | Qwen3.5-397B-A17B | qwen | 39.21 |
| 5 | Claude Sonnet 5.5 | anthropic | 38.28 |
| 6 | Qwen3.5-122B-A10B | qwen | 38.19 |
| 7 | Muse Spark | meta | 36.9 |
| 8 | Sakana Namazu | sakana | 36.34 |
| 9 | Claude Fable 5.2 | anthropic | 36.24 |
| 10 | Qwen3.6-27B | qwen | 36.13 |
| 11 | Kimi K2.5 | moonshotai | 35.78 |
| 12 | Gemini 3 Pro | google | 35.27 |
| 13 | Qwen3.5-27B | qwen | 35.26 |
| 14 | Seed 1.8 | bytedance | 35.07 |
| 15 | Nemotron 3 Ultra (550B A55B) | nvidia | 34.56 |
| 16 | GPT-6.1 Sol | openai | 34.33 |
| 17 | Qwen3.6-35B-A3B | qwen | 33.39 |
| 18 | MiniMax M2.1 | minimax | 33.38 |
| 19 | Qwen3 Max Thinking | qwen | 32.98 |
| 20 | GPT-5 | openai | 32.41 |
| 21 | GPT-5.6 Sol | openai | 32.28 |
| 22 | Seed 2.1 Pro | bytedance | 32.28 |
| 23 | Qwen3-235B-A22B-Thinking-2507 | qwen | 32.16 |
| 24 | Claude Opus 5.5 | anthropic | 32.06 |
| 25 | Qwen3.5-35B-A3B | qwen | 32.04 |
| 26 | DeepSeek-V4-Pro-Max | deepseek | 31.99 |
| 27 | GPT-5.2 | openai | 31.96 |
| 28 | Qwen3 VL 235B A22B Thinking | qwen | 31.89 |
| 29 | Gemini 3 Flash | google | 31.5 |
| 30 | Claude Haiku 5.5 | anthropic | 31.46 |

## LLM Stats 综合榜 · 科学
- id: `llmstats_rank_science`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=science，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Claude Mythos 5.2 | anthropic | 26.89 |
| 2 | GPT-6 Astra | openai | 20.61 |
| 3 | Nemotron 3 Ultra (550B A55B) | nvidia | 20.2 |
| 4 | Claude Sonnet 5.5 | anthropic | 18.92 |
| 5 | Claude Opus 5 | anthropic | 18.75 |
| 6 | Claude Opus 5.5 | anthropic | 18.35 |
| 7 | Grok 4.5 | xai | 18.2 |
| 8 | K2 Horizon 375B-A23B | ifm | 18.18 |
| 9 | GPT-5.6 Sol | openai | 17.93 |
| 10 | Seed 2.1 Turbo | bytedance | 17.34 |
| 11 | Mercury 3 | inceptionlabs | 15.87 |
| 12 | Muse Spark | meta | 15.49 |
| 13 | Muse Spark Open | meta | 14.77 |
| 14 | K2 Horizon 32B | ifm | 14.41 |
| 15 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 13.89 |
| 16 | K2 Horizon MoVA 36B-A4B | ifm | 13.74 |
| 17 | Seed 2.1 Pro | bytedance | 12.41 |
| 18 | Kimi K3.1 Pro | moonshotai | 11.53 |
| 19 | Beam 1.0 | reflection | 11.45 |
| 20 | GPT-5.5 Pro | openai | 10.98 |
| 21 | GPT-5.6 Terra | openai | 10.82 |
| 22 | Hy3 | tencent | 9.77 |
| 23 | Gemini 4 Argon | google | 9.29 |
| 24 | Claude Haiku 5.5 | anthropic | 9.28 |
| 25 | Hy4 preview | tencent | 9.07 |
| 26 | Inkling | thinking-machines | 8.08 |
| 27 | Gemini 3.8 Flash | google | 7.73 |
| 28 | GPT-5.5 | openai | 6.11 |
| 29 | Nemotron 3.5 Lightning (30B A3B) | nvidia | 5.21 |
| 30 | GPT-Rosalind | openai | 4.4 |

## LLM Stats 综合榜 · 知识
- id: `llmstats_rank_knowledge`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=knowledge，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 28 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Nemotron 3 Ultra (550B A55B) | nvidia | 23.69 |
| 2 | Muse Wonder Full | meta | 21.26 |
| 3 | Gemini 4 Argon | google | 20.53 |
| 4 | Gemini 3.8 Flash | google | 18.22 |
| 5 | Grok 4.5 | xai | 18.2 |
| 6 | K2 Horizon 375B-A23B | ifm | 18.18 |
| 7 | Kimi K3.1 Pro | moonshotai | 18.18 |
| 8 | Seed 2.1 Pro | bytedance | 17.54 |
| 9 | Gemini 3.7 Flash | google | 16.2 |
| 10 | Grok 4.7 | xai | 15.95 |
| 11 | Mercury 3 | inceptionlabs | 15.87 |
| 12 | Muse Wonder | meta | 15.56 |
| 13 | Hy4 preview | tencent | 15.49 |
| 14 | Muse Spark Open | meta | 14.77 |
| 15 | K2 Horizon 32B | ifm | 14.41 |
| 16 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 13.89 |
| 17 | K2 Horizon MoVA 36B-A4B | ifm | 13.74 |
| 18 | Seed 2.1 Turbo | bytedance | 12.58 |
| 19 | Mistral Large 4 | mistral | 11.58 |
| 20 | IBM Granite 4.2 30B | ibm | 11.54 |
| 21 | Beam 1.0 | reflection | 11.45 |
| 22 | LongCat-2.5 | meituan | 8.46 |
| 23 | Inkling | thinking-machines | 8.08 |
| 24 | IBM Granite 4.2 8B | ibm | 6.19 |
| 25 | Nemotron 3.5 Lightning (30B A3B) | nvidia | 5.21 |
| 26 | Seed 1.8 | bytedance | 4.51 |
| 27 | Hy3 | tencent | 4.45 |
| 28 | MiMo-V2.6-Pro | xiaomi | 4.25 |

## LLM Stats 综合榜 · 安全与对齐
- id: `llmstats_rank_safety`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=safety，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Gemini 4 Carbon | google | 32.65 |
| 2 | GPT-6 Astra | openai | 30.54 |
| 3 | GPT-5.6 Sol | openai | 27.28 |
| 4 | MiMo-V2.6-Pro | xiaomi | 24.33 |
| 5 | Kimi K3.1 Pro | moonshotai | 23.53 |
| 6 | GPT-6 Cyber | openai | 23.38 |
| 7 | DeepSeek-V4.1-Flash | deepseek | 22.98 |
| 8 | Claude Fable 5 | anthropic | 22.37 |
| 9 | GLM-5.3 | zai-org | 21.95 |
| 10 | GPT-5.6 Terra | openai | 21.85 |
| 11 | Claude Mythos Preview | anthropic | 19.79 |
| 12 | Gemini 3.8 Flash Cyber | google | 18.66 |
| 13 | DeepSeek-V4-Pro-0813 | deepseek | 17.79 |
| 14 | Gemini 3.5 Flash Cyber | google | 16.66 |
| 15 | GPT-5.6 Luna | openai | 15.23 |
| 16 | Gemini 4 Argon | google | 15.09 |
| 17 | Mistral Large 4 | mistral | 14.59 |
| 18 | MiniMax M3.1 Flash | minimax | 14.51 |
| 19 | MiMo-V2.6-Flash | xiaomi | 14.27 |
| 20 | Qwen3.8 Omni Flash | qwen | 13.8 |
| 21 | Gemini 1.5 Pro | google | 13.8 |
| 22 | GPT-5.5 | openai | 12.39 |
| 23 | LFM3-VL-2B | liquid | 12.05 |
| 24 | LFM2.5-VL-3B | liquid | 12.05 |
| 25 | GPT-5.3 Codex | openai | 11.46 |
| 26 | Grok 4.7 | xai | 11.32 |
| 27 | Claude Opus 4.8 | anthropic | 10.22 |
| 28 | Inkling | thinking-machines | 9.89 |
| 29 | Gemini 1.5 Flash | google | 9.89 |
| 30 | Granite 3.3 8B Base | ibm | 9.56 |

## LLM Stats 综合榜 · 检索与联网
- id: `llmstats_rank_search`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=search，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-text。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Kimi K3.1 Pro | moonshotai | 33.95 |
| 2 | Kimi K3 | moonshotai | 33.77 |
| 3 | LongCat-2.5 | meituan | 32.69 |
| 4 | GPT-6 Astra | openai | 31.56 |
| 5 | Claude Opus 5 | anthropic | 29.75 |
| 6 | GPT-5.6 Sol | openai | 28.97 |
| 7 | Inkling 2 Small | thinking-machines | 28.25 |
| 8 | GPT-5.5 Pro | openai | 27.57 |
| 9 | Claude Opus 4.8 | anthropic | 27.18 |
| 10 | GPT-5.6 Terra | openai | 26.92 |
| 11 | Hy4 preview | tencent | 26.87 |
| 12 | Claude Mythos Preview | anthropic | 26.3 |
| 13 | Kimi K2.6 | moonshotai | 26.28 |
| 14 | Claude Opus 4.6 | anthropic | 25.47 |
| 15 | Hy3 | tencent | 25.44 |
| 16 | Seed 2.1 Pro | bytedance | 25.12 |
| 17 | Gemini 3.1 Pro | google | 24.56 |
| 18 | Seed 2.1 Turbo | bytedance | 24.0 |
| 19 | Claude Sonnet 5 | anthropic | 23.46 |
| 20 | Mistral Large 4 | mistral | 22.94 |
| 21 | Qwen3.8 Max | qwen | 22.45 |
| 22 | GPT-5.5 | openai | 22.41 |
| 23 | MiniMax M3 | minimax | 21.55 |
| 24 | Kimi K2.5 | moonshotai | 21.43 |
| 25 | DeepSeek-V4-Pro-Max | deepseek | 19.91 |
| 26 | GPT-5.6 Luna | openai | 19.42 |
| 27 | GPT-5.4 | openai | 18.93 |
| 28 | Muse Spark 1.3 | meta | 18.82 |
| 29 | GLM-5.1 | zai-org | 18.59 |
| 30 | Claude Opus 4.7 | anthropic | 18.45 |

## LLM Stats 综合榜 · 空间推理
- id: `llmstats_rank_spatial_reasoning`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=spatial_reasoning，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-media。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | GPT-6 Astra | openai | 36.55 |
| 2 | Qwen3.8 Max | qwen | 32.99 |
| 3 | Qwen3.8-Flash-Next | qwen | 31.69 |
| 4 | Qwen3.8 Flash | qwen | 31.67 |
| 5 | Qwen3.7-Plus | qwen | 30.67 |
| 6 | Seed 2.1 Pro | bytedance | 28.8 |
| 7 | GPT-5.6 Sol | openai | 28.62 |
| 8 | Claude Opus 4.8 | anthropic | 28.16 |
| 9 | GPT-5.5 | openai | 28.15 |
| 10 | Gemini 4 Argon | google | 27.97 |
| 11 | Qwen3.6-27B | qwen | 27.93 |
| 12 | Qwen3.6 Plus | qwen | 27.79 |
| 13 | Claude Opus 4.6 | anthropic | 27.04 |
| 14 | Gemini 4 Carbon | google | 26.95 |
| 15 | Qwen3.5-122B-A10B | qwen | 26.48 |
| 16 | GPT-5.2 | openai | 26.37 |
| 17 | Qwen3.5-27B | qwen | 26.11 |
| 18 | Seed 2.1 Turbo | bytedance | 26.08 |
| 19 | Seed 1.8 | bytedance | 25.86 |
| 20 | Muse Spark | meta | 25.72 |
| 21 | GPT-5.4 | openai | 25.52 |
| 22 | Qwen3.7 Max | qwen | 25.22 |
| 23 | Gemini 3.1 Pro | google | 25.12 |
| 24 | Qwen3.8-27B | qwen | 24.66 |
| 25 | Qwen3.5-35B-A3B | qwen | 24.29 |
| 26 | GPT-5.2 Pro | openai | 23.94 |
| 27 | Qwen3.6-35B-A3B | qwen | 23.67 |
| 28 | GPT-5.6 Terra | openai | 22.97 |
| 29 | Gemini 3.5 Flash | google | 22.63 |
| 30 | Qwen3 VL 235B A22B Thinking | qwen | 22.05 |

## LLM Stats 综合榜 · 视频理解
- id: `llmstats_rank_video`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=video，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-media。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Seed 2.1 Pro | bytedance | 34.29 |
| 2 | Qwen3.5-122B-A10B | qwen | 30.63 |
| 3 | GLM-5.3-Flash | zai-org | 30.47 |
| 4 | Seed 2.1 Turbo | bytedance | 27.62 |
| 5 | Qwen3.6-27B | qwen | 26.72 |
| 6 | Seed 1.8 | bytedance | 26.27 |
| 7 | Qwen3.5-27B | qwen | 26.03 |
| 8 | Qwen3.7-Plus | qwen | 25.26 |
| 9 | Qwen3.8 Max | qwen | 24.44 |
| 10 | Qwen3.6-35B-A3B | qwen | 23.88 |
| 11 | Qwen3.5-35B-A3B | qwen | 22.88 |
| 12 | Qwen3.6 Plus | qwen | 21.89 |
| 13 | Kimi K2.5 | moonshotai | 21.82 |
| 14 | Qwen3 VL 235B A22B Instruct | qwen | 20.4 |
| 15 | Qwen3 VL 32B Thinking | qwen | 18.5 |
| 16 | Qwen3 VL 30B A3B Instruct | qwen | 18.17 |
| 17 | Qwen3 VL 235B A22B Thinking | qwen | 17.77 |
| 18 | GPT-5 | openai | 16.22 |
| 19 | Qwen2-VL-72B-Instruct | qwen | 16.11 |
| 20 | Qwen3 VL 30B A3B Thinking | qwen | 15.12 |
| 21 | Qwen3 VL 32B Instruct | qwen | 15.09 |
| 22 | Qwen2.5 VL 72B Instruct | qwen | 13.91 |
| 23 | Seed 2.0 Mini | bytedance | 12.76 |
| 24 | Qwen2.5-Omni-7B | qwen | 10.69 |
| 25 | MiMo-V2.5 | xiaomi | 9.8 |
| 26 | Qwen2.5 VL 32B Instruct | qwen | 9.77 |
| 27 | Nova 2 Lite | amazon | 9.72 |
| 28 | Qwen3 VL 8B Thinking | qwen | 8.27 |
| 29 | Qwen3 VL 4B Thinking | qwen | 7.98 |
| 30 | Qwen2.5 VL 7B Instruct | qwen | 6.33 |

## LLM Stats 综合榜 · 生物学
- id: `llmstats_rank_biology`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=biology，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Gemini 3.1 Pro | google | 41.51 |
| 2 | GPT-6 Astra | openai | 40.81 |
| 3 | GPT-5.6 Sol | openai | 39.77 |
| 4 | Claude Mythos Preview | anthropic | 39.74 |
| 5 | Claude Opus 4.7 | anthropic | 38.24 |
| 6 | GPT-5.5 | openai | 37.81 |
| 7 | Claude Opus 4.8 | anthropic | 37.71 |
| 8 | Qwen3.7 Max | qwen | 37.4 |
| 9 | Kimi K3 | moonshotai | 37.27 |
| 10 | GPT-5.2 Pro | openai | 36.75 |
| 11 | Inkling 2 Small | thinking-machines | 36.38 |
| 12 | Grok 4.5 | xai | 36.25 |
| 13 | GPT-5.6 Terra | openai | 35.91 |
| 14 | Kimi K3.1 Pro | moonshotai | 35.64 |
| 15 | Muse Spark Open | meta | 35.54 |
| 16 | GPT-5.4 | openai | 35.45 |
| 17 | Mistral Large 4 | mistral | 35.42 |
| 18 | Kimi K2.6 | moonshotai | 35.32 |
| 19 | Qwen3.8 Max | qwen | 35.0 |
| 20 | Qwen3.7-Plus | qwen | 34.75 |
| 21 | GPT-5.2 | openai | 34.56 |
| 22 | Beam 1.0 | reflection | 34.55 |
| 23 | GPT-5.6 Luna | openai | 34.3 |
| 24 | Seed 2.1 Pro | bytedance | 34.16 |
| 25 | Gemini 3 Pro | google | 34.06 |
| 26 | Qwen3.8-Flash-Next | qwen | 33.84 |
| 27 | Qwen3.8 Flash | qwen | 33.65 |
| 28 | Claude Opus 4.6 | anthropic | 33.44 |
| 29 | Claude Mythos 5.2 | anthropic | 33.27 |
| 30 | GLM-5.2 | zai-org | 33.04 |

## LLM Stats 综合榜 · 物理学
- id: `llmstats_rank_physics`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=physics，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Gemini 3.1 Pro | google | 41.51 |
| 2 | Qwen3.7 Max | qwen | 41.33 |
| 3 | GPT-6 Astra | openai | 40.81 |
| 4 | GPT-5.6 Sol | openai | 39.77 |
| 5 | Claude Mythos Preview | anthropic | 39.74 |
| 6 | Gemini 3 Pro | google | 39.37 |
| 7 | Qwen3.7-Plus | qwen | 38.34 |
| 8 | Kimi K3.1 Pro | moonshotai | 38.32 |
| 9 | Claude Opus 4.7 | anthropic | 38.24 |
| 10 | GPT-5.5 | openai | 37.81 |
| 11 | Claude Opus 4.8 | anthropic | 37.71 |
| 12 | Qwen3.6 Plus | qwen | 37.58 |
| 13 | Kimi K3 | moonshotai | 37.27 |
| 14 | Seed 2.1 Pro | bytedance | 37.26 |
| 15 | Gemini 3 Flash | google | 36.76 |
| 16 | GPT-5.2 Pro | openai | 36.75 |
| 17 | Inkling 2 Small | thinking-machines | 36.38 |
| 18 | Grok 4.5 | xai | 36.25 |
| 19 | GPT-5.6 Terra | openai | 35.91 |
| 20 | Muse Spark Open | meta | 35.54 |
| 21 | GPT-5.4 | openai | 35.45 |
| 22 | Mistral Large 4 | mistral | 35.42 |
| 23 | Kimi K2.6 | moonshotai | 35.32 |
| 24 | Qwen3.8 Max | qwen | 35.0 |
| 25 | Qwen3.5-397B-A17B | qwen | 34.97 |
| 26 | GPT-5.2 | openai | 34.56 |
| 27 | Beam 1.0 | reflection | 34.55 |
| 28 | Hy4 preview | tencent | 34.48 |
| 29 | GPT-5.6 Luna | openai | 34.3 |
| 30 | Seed 2.1 Turbo | bytedance | 34.04 |

## LLM Stats 综合榜 · 结构化输出
- id: `llmstats_rank_structured_output`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=structured_output，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | LFM3-1.7B | liquid | 34.35 |
| 2 | Qwen3.6 Plus | qwen | 33.17 |
| 3 | Qwen3.7-Plus | qwen | 32.41 |
| 4 | Qwen3.5-397B-A17B | qwen | 28.71 |
| 5 | MiniMax M3 | minimax | 28.7 |
| 6 | Qwen3.5-122B-A10B | qwen | 27.78 |
| 7 | Beam 1.0 | reflection | 27.65 |
| 8 | Qwen3.7 Max | qwen | 26.76 |
| 9 | Qwen3.5-27B | qwen | 26.45 |
| 10 | Qwen3.8 Max | qwen | 26.23 |
| 11 | Qwen3.6-35B-A3B | qwen | 25.99 |
| 12 | Qwen3 Max Thinking | qwen | 25.94 |
| 13 | Ling 3.0 Flash | inclusionai | 24.51 |
| 14 | Qwen3.5-35B-A3B | qwen | 24.46 |
| 15 | Claude 3.7 Sonnet | anthropic | 24.44 |
| 16 | Qwen3-235B-A22B-Thinking-2507 | qwen | 24.36 |
| 17 | Qwen3 VL 235B A22B Thinking | qwen | 24.36 |
| 18 | Qwen3.8-27B | qwen | 24.02 |
| 19 | GLM-4.5 | zai-org | 23.71 |
| 20 | MAI-Thinking-1 | microsoft | 23.54 |
| 21 | Qwen3-Next-80B-A3B-Thinking | qwen | 23.27 |
| 22 | Nova Pro | amazon | 23.17 |
| 23 | Llama 3.3 70B Instruct | meta | 23.09 |
| 24 | Qwen3 VL 32B Thinking | qwen | 22.45 |
| 25 | o3-mini | openai | 22.43 |
| 26 | Nemotron 3 Ultra (550B A55B) | nvidia | 22.25 |
| 27 | GLM-4.5-Air | zai-org | 22.16 |
| 28 | Kimi K2.5 | moonshotai | 22.01 |
| 29 | Qwen3.5-9B | qwen | 21.84 |
| 30 | Qwen3 VL 235B A22B Instruct | qwen | 21.67 |

## LLM Stats 综合榜 · 创造力
- id: `llmstats_rank_creativity`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=creativity，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-text。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Qwen3-235B-A22B-Thinking-2507 | qwen | 27.75 |
| 2 | Qwen3 235B A22B | qwen | 26.07 |
| 3 | Qwen3-235B-A22B-Instruct-2507 | qwen | 24.67 |
| 4 | Qwen3 32B | qwen | 24.48 |
| 5 | MiMo-V2-Flash | xiaomi | 24.22 |
| 6 | Qwen3 VL 235B A22B Instruct | qwen | 23.98 |
| 7 | Qwen3-Next-80B-A3B-Instruct | qwen | 23.62 |
| 8 | Qwen2.5 72B Instruct | qwen | 23.58 |
| 9 | Llama-3.3 Nemotron Super 49B v1 | nvidia | 23.32 |
| 10 | Hermes 3 70B | nous-research | 23.27 |
| 11 | Qwen3 30B A3B | qwen | 21.73 |
| 12 | Hermes 3 405B | nous-research | 21.61 |
| 13 | Qwen3 VL 235B A22B Thinking | qwen | 21.46 |
| 14 | DeepSeek-V2.5 | deepseek | 19.6 |
| 15 | Grok-4.1 Thinking | xai | 18.88 |
| 16 | Mistral Small 3 24B Instruct | mistral | 18.14 |
| 17 | Qwen3 14B | qwen | 17.9 |
| 18 | Phi 4 Reasoning Plus | microsoft | 17.48 |
| 19 | Nemotron 3 Super (120B A12B) | nvidia | 16.89 |
| 20 | Qwen3 VL 32B Instruct | qwen | 16.73 |
| 21 | Qwen3 VL 32B Thinking | qwen | 16.7 |
| 22 | Qwen2.5 7B Instruct | qwen | 16.15 |
| 23 | Sarvam-105B | sarvamai | 15.7 |
| 24 | Phi 4 | microsoft | 15.6 |
| 25 | Granite 3.3 8B Instruct | ibm | 15.2 |
| 26 | Granite 3.3 8B Base | ibm | 15.17 |
| 27 | Grok-4.1 | xai | 15.04 |
| 28 | Phi 4 Reasoning | microsoft | 14.69 |
| 29 | IBM Granite 4.2 30B | ibm | 14.54 |
| 30 | Qwen3 VL 30B A3B Thinking | qwen | 14.15 |

## LLM Stats 综合榜 · 经济学
- id: `llmstats_rank_economics`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=economics，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Qwen3.7 Max | qwen | 28.47 |
| 2 | Qwen3.6 Plus | qwen | 27.02 |
| 3 | Qwen3.7-Plus | qwen | 25.69 |
| 4 | Seed 2.1 Pro | bytedance | 24.54 |
| 5 | Qwen3.5-397B-A17B | qwen | 23.5 |
| 6 | Seed 2.1 Turbo | bytedance | 22.55 |
| 7 | Qwen3 Max Thinking | qwen | 21.66 |
| 8 | Qwen3.5-122B-A10B | qwen | 20.81 |
| 9 | Qwen3.6-27B | qwen | 20.0 |
| 10 | Qwen3.5-27B | qwen | 19.22 |
| 11 | Qwen3 Max | qwen | 18.46 |
| 12 | Qwen3-235B-A22B-Thinking-2507 | qwen | 17.72 |
| 13 | Seed 1.8 | bytedance | 17.0 |
| 14 | Nova Pro | amazon | 16.53 |
| 15 | Qwen3.6-35B-A3B | qwen | 16.28 |
| 16 | Qwen3 VL 235B A22B Thinking | qwen | 15.57 |
| 17 | Qwen3.5-35B-A3B | qwen | 14.86 |
| 18 | Qwen3-235B-A22B-Instruct-2507 | qwen | 14.16 |
| 19 | Seed 2.0 Mini | bytedance | 13.46 |
| 20 | Qwen3-Next-80B-A3B-Thinking | qwen | 12.76 |
| 21 | Qwen3 VL 235B A22B Instruct | qwen | 12.06 |
| 22 | Qwen3 VL 32B Thinking | qwen | 11.35 |
| 23 | Qwen3-Next-80B-A3B-Instruct | qwen | 10.64 |
| 24 | Qwen3.5-9B | qwen | 9.91 |
| 25 | Nova Lite | amazon | 9.37 |
| 26 | Kimi K2-Instruct-0905 | moonshotai | 9.23 |
| 27 | Kimi K2 Instruct | moonshotai | 9.17 |
| 28 | Qwen3 VL 30B A3B Thinking | qwen | 8.46 |
| 29 | Qwen3 VL 32B Instruct | qwen | 7.66 |
| 30 | Qwen3 VL 30B A3B Instruct | qwen | 6.84 |

## LLM Stats 综合榜 · 图像转文字（OCR/VQA）
- id: `llmstats_rank_image_to_text`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=image_to_text，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-media。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Qwen3.7-Plus | qwen | 31.58 |
| 2 | Kimi K2.5 | moonshotai | 28.44 |
| 3 | Seed 1.8 | bytedance | 28.42 |
| 4 | Qwen3 VL 235B A22B Instruct | qwen | 27.99 |
| 5 | Qwen3.5-122B-A10B | qwen | 27.17 |
| 6 | Seed 2.1 Pro | bytedance | 26.91 |
| 7 | Qwen3 VL 32B Thinking | qwen | 26.58 |
| 8 | Qwen3 VL 235B A22B Thinking | qwen | 26.32 |
| 9 | GLM-5V-Turbo | zai-org | 25.62 |
| 10 | Qwen3 VL 8B Instruct | qwen | 25.24 |
| 11 | Qwen3 VL 32B Instruct | qwen | 24.97 |
| 12 | Qwen2.5 VL 7B Instruct | qwen | 23.79 |
| 13 | LFM3-VL-2B | liquid | 23.78 |
| 14 | Seed 2.1 Turbo | bytedance | 23.51 |
| 15 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 23.49 |
| 16 | Muse Spark Open | meta | 23.4 |
| 17 | Nova 2 Pro | amazon | 22.95 |
| 18 | Muse Spark | meta | 22.44 |
| 19 | Qwen2-VL-72B-Instruct | qwen | 22.34 |
| 20 | Qwen2.5 VL 72B Instruct | qwen | 22.12 |
| 21 | Qwen3.5-35B-A3B | qwen | 21.92 |
| 22 | Seed 2.0 Mini | bytedance | 21.6 |
| 23 | Qwen3.5-27B | qwen | 21.2 |
| 24 | Qwen3 VL 30B A3B Instruct | qwen | 21.16 |
| 25 | Qwen2.5-Omni-7B | qwen | 20.78 |
| 26 | Claude 3.5 Sonnet | anthropic | 20.62 |
| 27 | Qwen3.6-27B | qwen | 19.93 |
| 28 | Qwen3 VL 4B Instruct | qwen | 19.57 |
| 29 | Mistral Small 3.2 24B Instruct | mistral | 19.52 |
| 30 | Qwen3 VL 8B Thinking | qwen | 18.99 |

## LLM Stats 综合榜 · 视觉定位
- id: `llmstats_rank_grounding`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=grounding，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-media。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | GPT-6 Astra | openai | 26.47 |
| 2 | Claude Opus 4.8 | anthropic | 24.9 |
| 3 | GPT-5.2 | openai | 23.46 |
| 4 | Qwen3.6-27B | qwen | 22.38 |
| 5 | Qwen3.8 Max | qwen | 22.19 |
| 6 | Gemini 2.5 Pro Preview 06-05 | google | 22.16 |
| 7 | Muse Spark | meta | 21.05 |
| 8 | Qwen3 VL 235B A22B Thinking | qwen | 20.68 |
| 9 | Qwen3.6 Plus | qwen | 20.64 |
| 10 | Seed 1.8 | bytedance | 20.48 |
| 11 | Gemini 2.5 Flash | google | 20.29 |
| 12 | Qwen3.5-122B-A10B | qwen | 20.05 |
| 13 | Qwen3.7-Plus | qwen | 19.99 |
| 14 | Muse Glimmer-30B | meta | 18.99 |
| 15 | Gemini 2.5 Flash-Lite | google | 18.55 |
| 16 | Gemini 3 Pro | google | 18.5 |
| 17 | Qwen3.5-27B | qwen | 18.28 |
| 18 | Gemini 2.0 Flash-Lite | google | 17.01 |
| 19 | Gemini 2.0 Flash | google | 16.99 |
| 20 | Qwen3 VL 32B Instruct | qwen | 15.96 |
| 21 | Qwen3.6-35B-A3B | qwen | 15.95 |
| 22 | Qwen3 VL 235B A22B Instruct | qwen | 15.69 |
| 23 | Gemma 3 12B | google | 15.56 |
| 24 | Gemini 3 Flash | google | 14.97 |
| 25 | Qwen3.5-35B-A3B | qwen | 14.17 |
| 26 | Gemma 3 27B | google | 14.16 |
| 27 | Qwen3 VL 30B A3B Instruct | qwen | 13.86 |
| 28 | Qwen3 VL 32B Thinking | qwen | 13.81 |
| 29 | Qwen3 VL 30B A3B Thinking | qwen | 12.46 |
| 30 | Qwen3 VL 4B Instruct | qwen | 11.64 |

## LLM Stats 综合榜 · 前端开发
- id: `llmstats_rank_frontend_development`；日期：2026-11-11；指标：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）
- 说明：LLM Stats TrueSkill 综合榜（category=frontend_development，方法=trueskill，经 REST 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 code-bench。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Claude Fable 5 | anthropic | 36.37 |
| 2 | Claude Mythos Preview | anthropic | 35.16 |
| 3 | Ember-1 | fireworks | 34.11 |
| 4 | Claude Opus 4.8 | anthropic | 33.2 |
| 5 | Claude Opus 4.7 | anthropic | 32.4 |
| 6 | Claude Sonnet 5 | anthropic | 31.68 |
| 7 | Inkling 2 Small | thinking-machines | 31.0 |
| 8 | Beam 1.0 | reflection | 30.36 |
| 9 | Claude Opus 4.5 | anthropic | 29.76 |
| 10 | Claude Opus 4.6 | anthropic | 29.18 |
| 11 | Gemini 3.1 Pro | google | 28.73 |
| 12 | DeepSeek-V4-Pro-Max | deepseek | 28.62 |
| 13 | MiniMax M3 | minimax | 28.2 |
| 14 | Qwen3.7 Max | qwen | 27.69 |
| 15 | MiniMax M2.5 | minimax | 27.45 |
| 16 | Kimi K2.6 | moonshotai | 27.32 |
| 17 | Inkling-Small | thinking-machines | 27.19 |
| 18 | GPT-5.2 | openai | 26.97 |
| 19 | Claude Sonnet 4.6 | anthropic | 26.51 |
| 20 | DeepSeek-V4-Flash-Max | deepseek | 26.05 |
| 21 | MiMo-V2.5-Pro | xiaomi | 25.59 |
| 22 | Qwen3.6 Plus | qwen | 25.14 |
| 23 | DeepSeek-V4-Flash-0423 | deepseek | 24.69 |
| 24 | MiMo-V2-Pro | xiaomi | 24.58 |
| 25 | Hy3 | tencent | 24.42 |
| 26 | Gemini 3 Flash | google | 24.25 |
| 27 | GLM-5 | zai-org | 24.15 |
| 28 | Qwen3.7-Plus | qwen | 23.72 |
| 29 | Mistral Medium 3.5 | mistral | 23.47 |
| 30 | Inkling | thinking-machines | 23.3 |

## LLM Stats 基准榜 · SWE-Bench Verified
- id: `llmstats_bench_swe_bench_verified`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=swe-bench-verified，全站 372 条，本次取回 200 条，按模型名去重后 66 个模型，本表取前 30）。与 HF 官方榜 official_swe-bench-swe-bench-verified 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Claude Fable 5 | anthropic | 95.0 |
| 2 | Claude Mythos Preview | anthropic | 93.9 |
| 3 | Ember-1 | fireworks | 92.2 |
| 4 | Claude Opus 4.8 | anthropic | 88.6 |
| 5 | Claude Opus 4.7 | anthropic | 87.6 |
| 6 | Claude Sonnet 5 | anthropic | 85.2 |
| 7 | Inkling 2 Small | thinking-machines | 82.2 |
| 8 | Beam 1.0 | reflection | 81.6 |
| 9 | Claude Opus 4.5 | anthropic | 80.9 |
| 10 | Claude Opus 4.6 | anthropic | 80.8 |
| 11 | Gemini 3.1 Pro | google | 80.6 |
| 12 | DeepSeek-V4-Pro-Max | deepseek | 80.6 |
| 13 | MiniMax M3 | minimax | 80.5 |
| 14 | Qwen3.7 Max | qwen | 80.4 |
| 15 | Inkling-Small | thinking-machines | 80.2 |
| 16 | Kimi K2.6 | moonshotai | 80.2 |
| 17 | MiniMax M2.5 | minimax | 80.2 |
| 18 | GPT-5.2 | openai | 80.0 |
| 19 | Claude Sonnet 4.6 | anthropic | 79.6 |
| 20 | DeepSeek-V4-Flash-Max | deepseek | 79.0 |
| 21 | MiMo-V2.5-Pro | xiaomi | 78.9 |
| 22 | Qwen3.6 Plus | qwen | 78.8 |
| 23 | DeepSeek-V4-Flash-0423 | deepseek | 78.6 |
| 24 | Hy3 | tencent | 78.0 |
| 25 | MiMo-V2-Pro | xiaomi | 78.0 |
| 26 | Gemini 3 Flash | google | 78.0 |
| 27 | GLM-5 | zai-org | 77.8 |
| 28 | Qwen3.7-Plus | qwen | 77.7 |
| 29 | Inkling | thinking-machines | 77.6 |
| 30 | Mistral Medium 3.5 | mistral | 77.6 |

## LLM Stats 基准榜 · SWE-Bench Pro
- id: `llmstats_bench_swe_bench_pro`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=swe-bench-pro，全站 192 条，本次取回 192 条，按模型名去重后 64 个模型，本表取前 30）。与 HF 官方榜 scaleai-swe-bench-pro 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Claude Fable 5.2 | anthropic | 93.0 |
| 2 | Claude Opus 5.5 | anthropic | 89.9 |
| 3 | Claude Sonnet 5.5 | anthropic | 81.3 |
| 4 | Claude Fable 5 | anthropic | 80.0 |
| 5 | Claude Mythos Preview | anthropic | 77.8 |
| 6 | Claude Opus 4.8 | anthropic | 69.2 |
| 7 | Qwen3.8 Max | qwen | 67.7 |
| 8 | Beam 1.0 | reflection | 66.1 |
| 9 | Hy4 preview | tencent | 65.7 |
| 10 | Claude Haiku 5.5 | anthropic | 64.8 |
| 11 | Grok 4.5 | xai | 64.7 |
| 12 | GPT-5.6 Sol | openai | 64.6 |
| 13 | Claude Opus 4.7 | anthropic | 64.3 |
| 14 | GPT-5.6 Terra | openai | 63.4 |
| 15 | Claude Sonnet 5 | anthropic | 63.2 |
| 16 | GPT-5.6 Luna | openai | 62.7 |
| 17 | Qwen3.8 Flash | qwen | 62.5 |
| 18 | Qwen3.8-Flash-Next | qwen | 62.5 |
| 19 | GLM-5.2 | zai-org | 62.1 |
| 20 | Qwen3.8-27B | qwen | 61.7 |
| 21 | Muse Spark 1.1 | meta | 61.5 |
| 22 | Qwen3.7 Max | qwen | 60.6 |
| 23 | Laguna S 2.1 | poolside | 59.4 |
| 24 | MiniMax M3 | minimax | 59.0 |
| 25 | Gemini 3.6 Flash | google | 58.7 |
| 26 | GPT-5.5 | openai | 58.6 |
| 27 | Kimi K2.6 | moonshotai | 58.6 |
| 28 | GLM-5.1 | zai-org | 58.4 |
| 29 | Hy3 | tencent | 57.9 |
| 30 | GPT-5.4 | openai | 57.7 |

## LLM Stats 基准榜 · SWE-Bench Multilingual
- id: `llmstats_bench_swe_bench_multilingual`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=swe-bench-multilingual，全站 104 条，本次取回 104 条，按模型名去重后 51 个模型，本表取前 30）。与 HF 官方榜 swe-bench-multilingual 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Claude Fable 5.2 | anthropic | 96.6 |
| 2 | Claude Opus 5.5 | anthropic | 93.9 |
| 3 | Claude Sonnet 5.5 | anthropic | 90.3 |
| 4 | Claude Mythos Preview | anthropic | 87.3 |
| 5 | Claude Opus 4.8 | anthropic | 84.4 |
| 6 | Claude Haiku 5.5 | anthropic | 83.7 |
| 7 | Hy4 preview | tencent | 82.9 |
| 8 | Qwen3.8 Flash | qwen | 81.0 |
| 9 | Qwen3.8-Flash-Next | qwen | 81.0 |
| 10 | Laguna S 2.1 | poolside | 78.5 |
| 11 | Beam 1.0 | reflection | 78.3 |
| 12 | Claude Sonnet 5 | anthropic | 78.3 |
| 13 | Qwen3.7 Max | qwen | 78.3 |
| 14 | Claude Opus 4.6 | anthropic | 77.83 |
| 15 | Kimi K2.6 | moonshotai | 76.7 |
| 16 | MiniMax M2.7 | minimax | 76.5 |
| 17 | DeepSeek-V4-Pro-Max | deepseek | 76.2 |
| 18 | Hy3 | tencent | 75.8 |
| 19 | Qwen3.7-Plus | qwen | 75.8 |
| 20 | Qwen3.6 Plus | qwen | 73.8 |
| 21 | DeepSeek-V4-Flash-Max | deepseek | 73.3 |
| 22 | Kimi K2.5 | moonshotai | 73.0 |
| 23 | MiniMax M2.1 | minimax | 72.5 |
| 24 | Ling 3.0 Flash | inclusionai | 72.4 |
| 25 | MiMo-V2-Pro | xiaomi | 71.7 |
| 26 | MiMo-V2-Flash | xiaomi | 71.7 |
| 27 | Qwen3.6-27B | qwen | 71.3 |
| 28 | DeepSeek-V4-Flash-0423 | deepseek | 70.2 |
| 29 | DeepSeek-V3.2 | deepseek | 70.2 |
| 30 | Qwen3.5-397B-A17B | qwen | 69.3 |

## LLM Stats 基准榜 · Terminal-Bench 2.1
- id: `llmstats_bench_terminal_bench_2_1`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=terminal-bench-2.1，全站 220 条，本次取回 200 条，按模型名去重后 50 个模型，本表取前 30）。与 HF 官方榜 harborframework-terminal-bench-2-1 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | SWE-2 | cognition | 92.8 |
| 2 | DeepSeek-V4.1-Flash | deepseek | 90.6 |
| 3 | MiMo-V2.6-Pro | xiaomi | 89.9 |
| 4 | Gemini 3.8 Flash | google | 89.4 |
| 5 | Muse Spark 1.3 | meta | 88.8 |
| 6 | GPT-5.6 Sol | openai | 88.8 |
| 7 | LongCat-2.5 | meituan | 88.4 |
| 8 | Kimi K3 | moonshotai | 88.3 |
| 9 | GLM-5.3 | zai-org | 88.2 |
| 10 | DeepSeek-V4-Pro-0813 | deepseek | 87.9 |
| 11 | MiMo-V2.6-Flash | xiaomi | 87.6 |
| 12 | GPT-5.6 Terra | openai | 87.4 |
| 13 | Qwen3.8 Max | qwen | 86.6 |
| 14 | Gemini 3.7 Flash | google | 85.8 |
| 15 | Hy4 preview | tencent | 85.4 |
| 16 | GPT-5.6 Luna | openai | 84.7 |
| 17 | GLM-5.3-Flash | zai-org | 84.3 |
| 18 | Claude Fable 5 | anthropic | 84.3 |
| 19 | DeepSeek-V4-Flash-Vision-Exp | deepseek | 83.9 |
| 20 | Grok 4.5 | xai | 83.3 |
| 21 | Muse Spark 1.2 | meta | 82.9 |
| 22 | DeepSeek-V4-Flash-0731 | deepseek | 82.7 |
| 23 | GLM-5.2 | zai-org | 82.7 |
| 24 | Ember-1 | fireworks | 82.0 |
| 25 | Beam 1.0 | reflection | 80.1 |
| 26 | Muse Spark 1.1 | meta | 80.0 |
| 27 | Gemini 3.6 Flash | google | 78.0 |
| 28 | Muse Spark Open | meta | 76.4 |
| 29 | Qwen3.8-27B | qwen | 73.0 |
| 30 | Hy3 | tencent | 71.7 |

## LLM Stats 基准榜 · DeepSWE 1.1
- id: `llmstats_bench_deepswe_1_1`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=deepswe-1.1，全站 108 条，本次取回 108 条，按模型名去重后 52 个模型，本表取前 30）。与 HF 官方榜 datacurve-deep-swe 同族。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Muse Wonder Full | meta | 79.0 |
| 2 | Muse Wonder | meta | 78.8 |
| 3 | Gemini 4 Argon | google | 77.9 |
| 4 | DeepSeek-V4.1-Flash-1017 | deepseek | 77.0 |
| 5 | Muse Spark 1.3 | meta | 75.4 |
| 6 | GPT-6.1 Sol | openai | 75.22 |
| 7 | Ember-1 | fireworks | 75.2 |
| 8 | Claude Fable 5.2 | anthropic | 74.3 |
| 9 | Claude Opus 5.5 | anthropic | 74.2 |
| 10 | DeepSeek-V4.1-Flash | deepseek | 74.2 |
| 11 | GPT-6 Astra | openai | 74.1 |
| 12 | MiniMax M3.1 Flash | minimax | 73.7 |
| 13 | Gemini 3.8 Flash | google | 73.7 |
| 14 | SWE-2 | cognition | 73.0 |
| 15 | GPT-5.6 Sol | openai | 73.0 |
| 16 | MiMo-V2.6-Pro | xiaomi | 71.9 |
| 17 | Claude Sonnet 5.5 | anthropic | 71.0 |
| 18 | Grok 4.7 | xai | 71.0 |
| 19 | GPT-5.6 Terra | openai | 70.0 |
| 20 | Claude Fable 5 | anthropic | 70.0 |
| 21 | Kimi K3 | moonshotai | 69.0 |
| 22 | GPT-6 Sol | openai | 68.8 |
| 23 | Claude Opus 5 | anthropic | 68.8 |
| 24 | MiMo-V2.6-Flash | xiaomi | 67.9 |
| 25 | GPT-5.6 Luna | openai | 67.0 |
| 26 | GPT-5.5 | openai | 67.0 |
| 27 | GLM-5.3 | zai-org | 66.9 |
| 28 | GPT-6 Luna | openai | 66.6 |
| 29 | Grok 4.6 | xai | 65.9 |
| 30 | Gemini 3.7 Flash | google | 65.3 |

## LLM Stats 基准榜 · LiveCodeBench v6
- id: `llmstats_bench_livecodebench_v6`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=livecodebench-v6，全站 138 条，本次取回 138 条，按模型名去重后 69 个模型，本表取前 30）。HF 侧无同基准榜（补充）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Qwen3.8 Flash | qwen | 91.9 |
| 2 | Qwen3.8-Flash-Next | qwen | 91.9 |
| 3 | Qwen3.7 Max | qwen | 91.6 |
| 4 | Sakana Namazu | sakana | 90.33 |
| 5 | Qwen3.8-27B | qwen | 90.3 |
| 6 | Qwen3.7-Plus | qwen | 89.6 |
| 7 | Kimi K2.6 | moonshotai | 89.6 |
| 8 | Nemotron 3 Ultra (550B A55B) | nvidia | 89.0 |
| 9 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 88.22 |
| 10 | Seed 2.0 Pro | bytedance | 87.8 |
| 11 | MAI-Thinking-1 | microsoft | 87.7 |
| 12 | Qwen3.6 Plus | qwen | 87.1 |
| 13 | Step-3.5-Flash | stepfun | 86.4 |
| 14 | Qwen3 Max Thinking | qwen | 85.9 |
| 15 | Kimi K2.5 | moonshotai | 85.0 |
| 16 | GLM-4.7 | zai-org | 84.9 |
| 17 | Qwen3.6-27B | qwen | 83.9 |
| 18 | Qwen3.5-397B-A17B | qwen | 83.6 |
| 19 | Kimi K2-Thinking-0905 | moonshotai | 83.1 |
| 20 | Ling 3.0 Flash | inclusionai | 82.8 |
| 21 | GLM-4.6 | zai-org | 82.8 |
| 22 | GPT OSS 120B High | openai | 81.9 |
| 23 | Seed 2.0 Lite | bytedance | 81.7 |
| 24 | EXAONE 4.5 33B | lg | 81.4 |
| 25 | Qwen3.5-27B | qwen | 80.7 |
| 26 | K-EXAONE-236B-A23B | lg | 80.7 |
| 27 | MiMo-V2-Flash | xiaomi | 80.6 |
| 28 | Qwen3.6-35B-A3B | qwen | 80.4 |
| 29 | Gemma 4 31B | google | 80.0 |
| 30 | Seed 1.8 | bytedance | 79.5 |

## LLM Stats 基准榜 · HumanEval
- id: `llmstats_bench_humaneval`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=humaneval，全站 132 条，本次取回 132 条，按模型名去重后 65 个模型，本表取前 30）。HF 侧无同基准榜（补充）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | MiniCPM-SALA | openbmb | 95.12 |
| 2 | Kimi K2 0905 | moonshotai | 94.5 |
| 3 | Claude 3.5 Sonnet | anthropic | 93.7 |
| 4 | GPT-5 | openai | 93.4 |
| 5 | Kimi K2 Instruct | moonshotai | 93.3 |
| 6 | Qwen2.5-Coder 32B Instruct | qwen | 92.7 |
| 7 | o1-mini | openai | 92.4 |
| 8 | Sarvam-30B | sarvamai | 92.1 |
| 9 | Mistral Large 2 | mistral | 92.0 |
| 10 | Qwen2.5 VL 32B Instruct | qwen | 91.5 |
| 11 | GPT-4o | openai | 90.2 |
| 12 | Granite 3.3 8B Instruct | ibm | 89.73 |
| 13 | Granite 3.3 8B Base | ibm | 89.73 |
| 14 | Gemini Diffusion | google | 89.6 |
| 15 | Llama 3.1 405B Instruct | meta | 89.0 |
| 16 | DeepSeek-V2.5 | deepseek | 89.0 |
| 17 | Nova Pro | amazon | 89.0 |
| 18 | Mistral Small 3.1 24B Instruct | mistral | 88.41 |
| 19 | LongCat-Flash-Chat | meituan | 88.41 |
| 20 | Qwen2.5-Coder 7B Instruct | qwen | 88.4 |
| 21 | Grok-2 | xai | 88.4 |
| 22 | Qwen2.5 32B Instruct | qwen | 88.4 |
| 23 | Llama 3.3 70B Instruct | meta | 88.4 |
| 24 | o1 | openai | 88.1 |
| 25 | Claude 3.5 Haiku | anthropic | 88.1 |
| 26 | GPT-4.5 | openai | 88.0 |
| 27 | Gemma 3 27B | google | 87.8 |
| 28 | GPT-4o mini | openai | 87.2 |
| 29 | GPT-4 Turbo | openai | 87.1 |
| 30 | Qwen2.5 72B Instruct | qwen | 86.6 |

## LLM Stats 基准榜 · GPQA
- id: `llmstats_bench_gpqa`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=gpqa，全站 1325 条，本次取回 200 条，按模型名去重后 40 个模型，本表取前 30）。与 HF 官方榜 idavidrein-gpqa 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | GPT-6 Astra | openai | 96.0 |
| 2 | GPT-5.6 Sol | openai | 94.6 |
| 3 | Claude Mythos Preview | anthropic | 94.6 |
| 4 | Gemini 3.1 Pro | google | 94.3 |
| 5 | Kimi K3.1 Pro | moonshotai | 94.2 |
| 6 | Claude Opus 4.7 | anthropic | 94.2 |
| 7 | Claude Opus 4.8 | anthropic | 93.6 |
| 8 | GPT-5.5 | openai | 93.6 |
| 9 | Kimi K3 | moonshotai | 93.5 |
| 10 | GPT-5.2 Pro | openai | 93.2 |
| 11 | Inkling 2 Small | thinking-machines | 93.0 |
| 12 | Grok 4.5 | xai | 93.0 |
| 13 | GPT-5.6 Terra | openai | 92.9 |
| 14 | GPT-5.4 | openai | 92.8 |
| 15 | Qwen3.8 Max | qwen | 92.6 |
| 16 | Qwen3.7 Max | qwen | 92.4 |
| 17 | GPT-5.2 | openai | 92.4 |
| 18 | Hy4 preview | tencent | 92.3 |
| 19 | GPT-5.6 Luna | openai | 92.3 |
| 20 | Gemini 3 Pro | google | 91.9 |
| 21 | Qwen3.8 Flash | qwen | 91.7 |
| 22 | Qwen3.8-Flash-Next | qwen | 91.7 |
| 23 | Claude Opus 4.6 | anthropic | 91.3 |
| 24 | GLM-5.2 | zai-org | 91.2 |
| 25 | DeepSeek-V4.1-Flash | deepseek | 90.9 |
| 26 | Beam 1.0 | reflection | 90.6 |
| 27 | Kimi K2.6 | moonshotai | 90.5 |
| 28 | Particle-1 | particle-ai | 90.4 |
| 29 | Hy3 | tencent | 90.4 |
| 30 | Qwen3.6 Plus | qwen | 90.4 |

## LLM Stats 基准榜 · MMLU-Pro
- id: `llmstats_bench_mmlu_pro`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=mmlu-pro，全站 994 条，本次取回 200 条，按模型名去重后 28 个模型，本表取前 28）。与 HF 官方榜 tiger-lab-mmlu-pro 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Sakana Namazu | sakana | 90.33 |
| 2 | Qwen3.7 Max | qwen | 89.6 |
| 3 | Qwen3.7-Plus | qwen | 88.5 |
| 4 | Qwen3.6 Plus | qwen | 88.5 |
| 5 | MiniMax M2.1 | minimax | 88.0 |
| 6 | Qwen3.5-397B-A17B | qwen | 87.8 |
| 7 | DeepSeek-V4-Pro-Max | deepseek | 87.5 |
| 8 | Kimi K2.5 | moonshotai | 87.1 |
| 9 | ERNIE 5.0 | baidu | 87.0 |
| 10 | Nemotron 3 Ultra (550B A55B) | nvidia | 86.8 |
| 11 | Qwen3.5-122B-A10B | qwen | 86.7 |
| 12 | DeepSeek-V4-Flash-0423 | deepseek | 86.4 |
| 13 | Solar Pro 4 | upstage | 86.3 |
| 14 | Qwen3.6-27B | qwen | 86.2 |
| 15 | DeepSeek-V4-Flash-Max | deepseek | 86.2 |
| 16 | Qwen3.5-27B | qwen | 86.1 |
| 17 | Qwen3 Max Thinking | qwen | 85.7 |
| 18 | Qwen3.5-35B-A3B | qwen | 85.3 |
| 19 | Qwen3.6-35B-A3B | qwen | 85.2 |
| 20 | Gemma 4 31B | google | 85.2 |
| 21 | MAI-Thinking-1 | microsoft | 85.0 |
| 22 | DeepSeek-R1-0528 | deepseek | 85.0 |
| 23 | DeepSeek-V3.2-Exp | deepseek | 85.0 |
| 24 | DeepSeek-V3.2 | deepseek | 85.0 |
| 25 | Seed 1.8 | bytedance | 84.9 |
| 26 | MiMo-V2-Flash | xiaomi | 84.9 |
| 27 | Kimi K2-Thinking-0905 | moonshotai | 84.6 |
| 28 | GLM-4.5 | zai-org | 84.6 |

## LLM Stats 基准榜 · MMLU
- id: `llmstats_bench_mmlu`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=mmlu，全站 728 条，本次取回 200 条，按模型名去重后 28 个模型，本表取前 28）。HF 侧无同基准榜（补充）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | GPT-5 | openai | 92.5 |
| 2 | Seed 1.8 | bytedance | 92.3 |
| 3 | o1 | openai | 91.8 |
| 4 | o1-preview | openai | 90.8 |
| 5 | GPT-4.5 | openai | 90.8 |
| 6 | Sarvam-105B | sarvamai | 90.6 |
| 7 | Qwen3 VL 235B A22B Thinking | qwen | 90.6 |
| 8 | Claude 3.5 Sonnet | anthropic | 90.4 |
| 9 | Kimi K2 0905 | moonshotai | 90.2 |
| 10 | GPT-4.1 | openai | 90.2 |
| 11 | GPT OSS 120B | openai | 90.0 |
| 12 | LongCat-Flash-Chat | meituan | 89.71 |
| 13 | Kimi K2 Instruct | moonshotai | 89.5 |
| 14 | Kimi K2-Instruct-0905 | moonshotai | 89.5 |
| 15 | MiMo-V2.5-Pro | xiaomi | 89.4 |
| 16 | Qwen3 VL 235B A22B Instruct | qwen | 88.8 |
| 17 | Qwen3 VL 32B Thinking | qwen | 88.7 |
| 18 | GPT-4o | openai | 88.7 |
| 19 | DeepSeek-V3 | deepseek | 88.5 |
| 20 | Qwen3 235B A22B | qwen | 87.81 |
| 21 | Kimi K2 Base | moonshotai | 87.8 |
| 22 | Qwen3 VL 30B A3B Thinking | qwen | 87.6 |
| 23 | Grok-2 | xai | 87.5 |
| 24 | GPT-4.1 mini | openai | 87.5 |
| 25 | Kimi-k1.5 | moonshotai | 87.4 |
| 26 | Llama 3.1 405B Instruct | meta | 87.3 |
| 27 | o3-mini | openai | 86.9 |
| 28 | Claude 3 Opus | anthropic | 86.8 |

## LLM Stats 基准榜 · AIME 2025
- id: `llmstats_bench_aime_2025`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=aime-2025，全站 246 条，本次取回 200 条，按模型名去重后 97 个模型，本表取前 30）。HF 侧为 MathArena 口径，可交叉。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Kimi K2-Thinking-0905 | moonshotai | 100.0 |
| 2 | Grok-4 Heavy | xai | 100.0 |
| 3 | GPT-5.2 Pro | openai | 100.0 |
| 4 | GPT-5.2 | openai | 100.0 |
| 5 | Gemini 3 Pro | google | 100.0 |
| 6 | Claude Opus 4.6 | anthropic | 99.79 |
| 7 | Gemini 3 Flash | google | 99.7 |
| 8 | GPT-5.1 High | openai | 99.6 |
| 9 | LongCat-Flash-Thinking-2601 | meituan | 99.6 |
| 10 | Nemotron 3 Nano (30B A3B) | nvidia | 99.2 |
| 11 | GPT OSS 20B High | openai | 98.7 |
| 12 | GPT-5.1 Medium | openai | 98.4 |
| 13 | Seed 2.0 Pro | bytedance | 98.3 |
| 14 | Step-3.5-Flash | stepfun | 97.3 |
| 15 | MAI-Thinking-1 | microsoft | 97.0 |
| 16 | Sarvam-30B | sarvamai | 96.7 |
| 17 | Sarvam-105B | sarvamai | 96.7 |
| 18 | GPT-5.1 Codex High | openai | 96.7 |
| 19 | Kimi K2.5 | moonshotai | 96.1 |
| 20 | DeepSeek-V3.2-Speciale | deepseek | 96.0 |
| 21 | GLM-4.7 | zai-org | 95.7 |
| 22 | GPT-5 High | openai | 94.6 |
| 23 | GPT-5 | openai | 94.6 |
| 24 | Seed 1.8 | bytedance | 94.3 |
| 25 | MiMo-V2-Flash | xiaomi | 94.1 |
| 26 | GPT-5.1 Thinking | openai | 94.0 |
| 27 | GPT-5.1 | openai | 94.0 |
| 28 | GPT-5.1 Instant | openai | 94.0 |
| 29 | GLM-4.6 | zai-org | 93.9 |
| 30 | Grok-3 | xai | 93.3 |

## LLM Stats 基准榜 · AIME 2026
- id: `llmstats_bench_aime_2026`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=aime-2026，全站 56 条，本次取回 56 条，按模型名去重后 28 个模型，本表取前 28）。与 HF 官方榜 matharena-aime-2026 同赛事。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | GLM-5.2 | zai-org | 99.2 |
| 2 | Beam 1.0 | reflection | 97.7 |
| 3 | Inkling | thinking-machines | 97.1 |
| 4 | Sakana Namazu | sakana | 96.67 |
| 5 | Kimi K2.6 | moonshotai | 96.4 |
| 6 | Inkling-Small | thinking-machines | 95.5 |
| 7 | Solar Pro 4 | upstage | 95.3 |
| 8 | GLM-5.1 | zai-org | 95.3 |
| 9 | Qwen3.6 Plus | qwen | 95.3 |
| 10 | Muse Glimmer-30B | meta | 94.7 |
| 11 | MAI-Thinking-1 | microsoft | 94.5 |
| 12 | Seed 2.0 Pro | bytedance | 94.2 |
| 13 | Qwen3.6-27B | qwen | 94.1 |
| 14 | Qwen3 Max Thinking | qwen | 93.3 |
| 15 | Ling 3.0 Flash | inclusionai | 93.2 |
| 16 | Qwen3.6-35B-A3B | qwen | 92.7 |
| 17 | EXAONE 4.5 33B | lg | 92.6 |
| 18 | MAI-Code-1-Flash | microsoft | 92.5 |
| 19 | Qwen3.5-397B-A17B | qwen | 91.3 |
| 20 | Gemma 4 31B | google | 89.2 |
| 21 | Gemma 4 26B-A4B | google | 88.3 |
| 22 | Seed 2.0 Lite | bytedance | 88.3 |
| 23 | Seed 2.0 Mini | bytedance | 86.7 |
| 24 | Gemma 4 12B | google | 77.5 |
| 25 | DiffusionGemma 26B-A4B | google | 69.1 |
| 26 | K2 Horizon 0.9B | ifm | 48.5 |
| 27 | Gemma 4 E4B | google | 42.5 |
| 28 | Gemma 4 E2B | google | 37.5 |

## LLM Stats 基准榜 · Humanity's Last Exam
- id: `llmstats_bench_humanity_s_last_exam`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=humanity's-last-exam，全站 354 条，本次取回 200 条，按模型名去重后 67 个模型，本表取前 30）。与 HF 官方榜 cais-hle 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Claude Fable 5.2 | anthropic | 73.2 |
| 2 | Claude Fable 5.1 | anthropic | 65.0 |
| 3 | Claude Opus 5 | anthropic | 64.7 |
| 4 | Claude Mythos Preview | anthropic | 64.7 |
| 5 | Claude Fable 5 | anthropic | 64.5 |
| 6 | GLM-5.3 | zai-org | 62.5 |
| 7 | Muse Spark 1.1 | meta | 62.1 |
| 8 | DeepSeek-V4-Pro-0813 | deepseek | 60.0 |
| 9 | Muse Spark | meta | 58.4 |
| 10 | Claude Opus 4.8 | anthropic | 57.9 |
| 11 | Claude Sonnet 5 | anthropic | 57.4 |
| 12 | GPT-5.5 Pro | openai | 57.2 |
| 13 | Kimi K3 | moonshotai | 56.0 |
| 14 | Seed 2.1 Pro | bytedance | 55.7 |
| 15 | GLM-5.3-Flash | zai-org | 55.3 |
| 16 | GLM-5.2 | zai-org | 54.7 |
| 17 | Claude Opus 4.7 | anthropic | 54.7 |
| 18 | Seed 2.1 Turbo | bytedance | 54.6 |
| 19 | Claude Opus 4.6 | anthropic | 53.1 |
| 20 | GLM-5.1 | zai-org | 52.3 |
| 21 | GPT-5.5 | openai | 52.2 |
| 22 | Gemini 3.1 Pro | google | 51.4 |
| 23 | Kimi K3.1 Pro | moonshotai | 51.1 |
| 24 | Kimi K2-Thinking-0905 | moonshotai | 51.0 |
| 25 | Grok-4 Heavy | xai | 50.7 |
| 26 | Kimi K2.5 | moonshotai | 50.2 |
| 27 | Claude Sonnet 4.6 | anthropic | 49.0 |
| 28 | Qwen3.5-27B | qwen | 48.5 |
| 29 | DeepSeek-V4-Pro-Max | deepseek | 48.2 |
| 30 | Qwen3.5-122B-A10B | qwen | 47.5 |

## LLM Stats 基准榜 · MMMU-Pro
- id: `llmstats_bench_mmmu_pro`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=mmmu-pro，全站 304 条，本次取回 200 条，按模型名去重后 50 个模型，本表取前 30）。与 HF 官方榜 mmmu-mmmu-pro 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | GPT-6.1 Sol | openai | 85.95 |
| 2 | Kimi K3.1 Pro | moonshotai | 84.1 |
| 3 | Gemini 3.5 Flash | google | 83.6 |
| 4 | GPT-5.5 | openai | 83.2 |
| 5 | GPT-5.6 Sol | openai | 83.0 |
| 6 | Seed 2.1 Pro | bytedance | 82.7 |
| 7 | Qwen3.8 Max | qwen | 82.3 |
| 8 | Seed 2.1 Turbo | bytedance | 82.2 |
| 9 | Inkling 2 Small | thinking-machines | 81.6 |
| 10 | Kimi K3 | moonshotai | 81.6 |
| 11 | GPT-5.4 | openai | 81.2 |
| 12 | Gemini 3 Flash | google | 81.2 |
| 13 | Gemini 3 Pro | google | 81.0 |
| 14 | GPT-5.6 Terra | openai | 80.7 |
| 15 | Gemini 3.1 Pro | google | 80.5 |
| 16 | Muse Spark | meta | 80.4 |
| 17 | Kimi K2.6 | moonshotai | 80.1 |
| 18 | GPT-5.2 | openai | 79.5 |
| 19 | Qwen3.7-Plus | qwen | 79.0 |
| 20 | Qwen3.6 Plus | qwen | 78.8 |
| 21 | Kimi K2.5 | moonshotai | 78.5 |
| 22 | GPT-5.6 Luna | openai | 78.4 |
| 23 | GPT-5 | openai | 78.4 |
| 24 | MiniMax M3 | minimax | 78.1 |
| 25 | MiMo-V2.5 | xiaomi | 77.9 |
| 26 | Claude Opus 4.6 | anthropic | 77.3 |
| 27 | Qwen3.5-122B-A10B | qwen | 76.9 |
| 28 | Gemma 4 31B | google | 76.9 |
| 29 | Gemini 3.1 Flash-Lite | google | 76.8 |
| 30 | GPT-5.4 mini | openai | 76.6 |

## LLM Stats 基准榜 · MATH
- id: `llmstats_bench_math`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=math，全站 142 条，本次取回 142 条，按模型名去重后 68 个模型，本表取前 30）。HF 侧无同基准榜（补充）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | o3-mini | openai | 97.9 |
| 2 | o1 | openai | 96.4 |
| 3 | Mistral Large 3 | mistral | 90.4 |
| 4 | MiniStral 3 (14B Instruct 2512) | mistral | 90.4 |
| 5 | Gemini 2.0 Flash | google | 89.7 |
| 6 | Kimi K2 0905 | moonshotai | 89.1 |
| 7 | Gemma 3 27B | google | 89.0 |
| 8 | Gemini 2.0 Flash-Lite | google | 86.8 |
| 9 | Gemini 1.5 Pro | google | 86.5 |
| 10 | MiMo-V2.5-Pro | xiaomi | 86.2 |
| 11 | o1-preview | openai | 85.5 |
| 12 | GPT-5 | openai | 84.7 |
| 13 | Gemma 3 12B | google | 83.8 |
| 14 | Qwen2.5 72B Instruct | qwen | 83.1 |
| 15 | Qwen2.5 32B Instruct | qwen | 83.1 |
| 16 | Qwen2.5 VL 32B Instruct | qwen | 82.2 |
| 17 | Phi 4 | microsoft | 80.4 |
| 18 | Qwen2.5 14B Instruct | qwen | 80.0 |
| 19 | Claude 3.5 Sonnet | anthropic | 78.3 |
| 20 | Gemini 1.5 Flash | google | 77.9 |
| 21 | Llama 3.3 70B Instruct | meta | 77.0 |
| 22 | GPT-4o | openai | 76.6 |
| 23 | Nova Pro | amazon | 76.6 |
| 24 | Grok-2 | xai | 76.1 |
| 25 | Gemma 3 4B | google | 75.6 |
| 26 | Qwen2.5 7B Instruct | qwen | 75.5 |
| 27 | DeepSeek-V2.5 | deepseek | 74.7 |
| 28 | Llama 3.1 405B Instruct | meta | 73.8 |
| 29 | Nova Lite | amazon | 73.3 |
| 30 | Grok-2 mini | xai | 73.0 |

## LLM Stats 基准榜 · BFCL v4（函数调用）
- id: `llmstats_bench_bfcl_v4`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=bfcl-v4，全站 48 条，本次取回 48 条，按模型名去重后 24 个模型，本表取前 24）。★补缺口：HF 侧无含分数的函数调用官方榜。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Qwen3.7 Max | qwen | 75.0 |
| 2 | Ling 3.0 Flash | inclusionai | 73.0 |
| 3 | Qwen3.7-Plus | qwen | 72.9 |
| 4 | Qwen3.5-397B-A17B | qwen | 72.9 |
| 5 | Qwen3.5-122B-A10B | qwen | 72.2 |
| 6 | LFM3-1.7B | liquid | 71.39 |
| 7 | Qwen3.5-27B | qwen | 68.5 |
| 8 | Qwen3 Max Thinking | qwen | 67.7 |
| 9 | Qwen3.5-35B-A3B | qwen | 67.3 |
| 10 | Qwen3.5-9B | qwen | 66.1 |
| 11 | K2 Horizon 3.7B | ifm | 64.6 |
| 12 | Nova 2 Pro | amazon | 61.6 |
| 13 | IBM Granite 4.2 30B | ibm | 61.39 |
| 14 | Nova 2 Lite | amazon | 60.3 |
| 15 | Nova 2 Omni | amazon | 58.3 |
| 16 | Seed 1.8 | bytedance | 57.2 |
| 17 | LFM2.5-2.6B | liquid | 56.88 |
| 18 | IBM Granite 4.2 3B | ibm | 52.41 |
| 19 | IBM Granite 4.2 8B | ibm | 52.39 |
| 20 | Qwen3.5-4B | qwen | 50.3 |
| 21 | Qwen3.5-2B | qwen | 43.6 |
| 22 | LFM2.5-VL-3B | liquid | 32.5 |
| 23 | K2 Horizon 0.9B | ifm | 28.0 |
| 24 | Qwen3.5-0.8B | qwen | 25.3 |

## LLM Stats 基准榜 · tau2-bench Retail
- id: `llmstats_bench_tau2_retail`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=tau2-retail，全站 84 条，本次取回 84 条，按模型名去重后 28 个模型，本表取前 28）。★补缺口：工具调用 Agent 真实场景。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Claude Opus 4.6 | anthropic | 91.9 |
| 2 | Claude Sonnet 4.6 | anthropic | 91.7 |
| 3 | Claude Opus 4.5 | anthropic | 88.9 |
| 4 | LongCat-Flash-Thinking-2601 | meituan | 88.6 |
| 5 | Muse Glimmer-30B | meta | 87.1 |
| 6 | Claude Haiku 4.5 | anthropic | 83.2 |
| 7 | GPT-5.2 | openai | 82.0 |
| 8 | GPT-5 | openai | 81.1 |
| 9 | o3 | openai | 80.2 |
| 10 | Nova 2 Omni | amazon | 78.3 |
| 11 | EXAONE 4.5 33B | lg | 77.9 |
| 12 | GPT-5.1 Thinking | openai | 77.9 |
| 13 | GPT-5.1 | openai | 77.9 |
| 14 | GPT-5.1 Instant | openai | 77.9 |
| 15 | Nova 2 Pro | amazon | 77.7 |
| 16 | Nova 2 Lite | amazon | 76.5 |
| 17 | LongCat-Flash-Lite | meituan | 73.1 |
| 18 | Qwen3-235B-A22B-Thinking-2507 | qwen | 71.9 |
| 19 | LongCat-Flash-Thinking | meituan | 71.5 |
| 20 | Qwen3-235B-A22B-Instruct-2507 | qwen | 71.3 |
| 21 | LongCat-Flash-Chat | meituan | 71.27 |
| 22 | Kimi K2 Instruct | moonshotai | 70.6 |
| 23 | Kimi K2-Instruct-0905 | moonshotai | 70.6 |
| 24 | Qwen3-Next-80B-A3B-Thinking | qwen | 67.8 |
| 25 | GPT-4o | openai | 63.4 |
| 26 | Nemotron 3 Super (120B A12B) | nvidia | 62.83 |
| 27 | Qwen3-Next-80B-A3B-Instruct | qwen | 57.3 |
| 28 | Nemotron 3 Nano (30B A3B) | nvidia | 56.9 |

## LLM Stats 基准榜 · tau3-bench Banking
- id: `llmstats_bench_tau3_banking`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=tau3-banking，全站 63 条，本次取回 63 条，按模型名去重后 21 个模型，本表取前 21）。★补缺口：金融域工具调用 Agent。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Ling 3.0 Flash Fin | inclusionai | 41.0 |
| 2 | Inkling 2 Small | thinking-machines | 40.4 |
| 3 | Beam 1.0 | reflection | 36.1 |
| 4 | K2 Horizon 375B-A23B | ifm | 34.0 |
| 5 | Grok 4.5 | xai | 33.0 |
| 6 | Mercury 3 | inceptionlabs | 30.24 |
| 7 | Ling 3.0 Flash | inclusionai | 28.0 |
| 8 | K2 Horizon MoVA 36B-A4B | ifm | 26.8 |
| 9 | K2 Horizon 7B | ifm | 25.8 |
| 10 | K2 Horizon 32B | ifm | 24.1 |
| 11 | Inkling | thinking-machines | 23.7 |
| 12 | Muse Glimmer-30B | meta | 23.5 |
| 13 | Solar Pro 4 | upstage | 23.0 |
| 14 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 18.88 |
| 15 | K2 Horizon 3.7B | ifm | 17.7 |
| 16 | Nemotron 3.5 Bolt (74B A9B 24GB) | nvidia | 17.01 |
| 17 | Inkling-Small | thinking-machines | 15.5 |
| 18 | Mistral Medium 3.5 | mistral | 13.4 |
| 19 | Nemotron Labs Dory 1.0 (4B) | nvidia | 12.89 |
| 20 | Nemotron 3.5 Lightning (30B A3B) | nvidia | 9.28 |
| 21 | LFM2.5-2.6B | liquid | 5.67 |

## LLM Stats 基准榜 · Arena-Hard v2
- id: `llmstats_bench_arena_hard_v2`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=arena-hard-v2，全站 76 条，本次取回 76 条，按模型名去重后 19 个模型，本表取前 19）。与 HF LMArena 偏好榜口径互补。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | MiMo-V2-Flash | xiaomi | 86.2 |
| 2 | Qwen3-Next-80B-A3B-Instruct | qwen | 82.7 |
| 3 | Qwen3-235B-A22B-Thinking-2507 | qwen | 79.7 |
| 4 | Qwen3-235B-A22B-Instruct-2507 | qwen | 79.2 |
| 5 | Qwen3 VL 235B A22B Instruct | qwen | 77.4 |
| 6 | Nemotron 3 Super (120B A12B) | nvidia | 73.88 |
| 7 | Sarvam-105B | sarvamai | 71.0 |
| 8 | IBM Granite 4.2 30B | ibm | 67.93 |
| 9 | Nemotron 3 Nano (30B A3B) | nvidia | 67.7 |
| 10 | IBM Granite 4.2 8B | ibm | 65.19 |
| 11 | Qwen3 VL 32B Instruct | qwen | 64.7 |
| 12 | Qwen3-Next-80B-A3B-Thinking | qwen | 62.3 |
| 13 | Qwen3 VL 32B Thinking | qwen | 60.5 |
| 14 | Qwen3 VL 30B A3B Instruct | qwen | 58.5 |
| 15 | Qwen3 VL 30B A3B Thinking | qwen | 56.7 |
| 16 | Qwen3 VL 8B Thinking | qwen | 51.1 |
| 17 | Sarvam-30B | sarvamai | 49.0 |
| 18 | Qwen3 VL 4B Thinking | qwen | 36.8 |
| 19 | IBM Granite 4.2 3B | ibm | 34.96 |

## LLM Stats 基准榜 · ARC-AGI v2
- id: `llmstats_bench_arc_agi_v2`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=arc-agi-v2，全站 57 条，本次取回 57 条，按模型名去重后 19 个模型，本表取前 19）。HF 侧无同基准榜（补充）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | GPT-6 Astra | openai | 95.0 |
| 2 | GPT-5.5 | openai | 85.0 |
| 3 | Gemini 3.1 Pro | google | 77.1 |
| 4 | GPT-5.4 | openai | 73.3 |
| 5 | Gemini 3.5 Flash | google | 72.1 |
| 6 | Claude Opus 4.6 | anthropic | 68.8 |
| 7 | Claude Sonnet 4.6 | anthropic | 58.3 |
| 8 | GPT-5.2 Pro | openai | 54.2 |
| 9 | GPT-5.2 | openai | 52.9 |
| 10 | Muse Spark | meta | 42.5 |
| 11 | Inkling-Small | thinking-machines | 40.1 |
| 12 | Claude Opus 4.5 | anthropic | 37.6 |
| 13 | Gemini 3 Flash | google | 33.6 |
| 14 | Gemini 3 Pro | google | 31.1 |
| 15 | Grok-4 | xai | 15.9 |
| 16 | Claude Opus 4 | anthropic | 8.6 |
| 17 | o3 | openai | 6.5 |
| 18 | Gemini 2.5 Pro | google | 4.9 |
| 19 | Seed 2.0 Mini | bytedance | 1.5 |

## LLM Stats 基准榜 · Toolathlon（工具编排）
- id: `llmstats_bench_toolathlon`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=toolathlon，全站 126 条，本次取回 126 条，按模型名去重后 41 个模型，本表取前 30）。与 HF 官方榜 hkust-nlp-toolathlon 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | GLM-5.3-Flash | zai-org | 78.4 |
| 2 | Muse Spark 1.1 | meta | 75.6 |
| 3 | Hy4 preview | tencent | 74.1 |
| 4 | DeepSeek-V4-Pro-0813 | deepseek | 74.1 |
| 5 | Qwen3.8 Flash | qwen | 73.5 |
| 6 | Qwen3.8-Flash-Next | qwen | 73.5 |
| 7 | Kimi K3 | moonshotai | 73.2 |
| 8 | GLM-5.3 | zai-org | 73.0 |
| 9 | Qwen3.8 Max | qwen | 72.5 |
| 10 | DeepSeek-V4-Flash-0731 | deepseek | 70.3 |
| 11 | Claude Opus 4.8 | anthropic | 59.9 |
| 12 | GPT-5.6 Sol | openai | 58.0 |
| 13 | Gemini 3.5 Flash | google | 56.5 |
| 14 | GPT-5.5 | openai | 55.6 |
| 15 | GPT-5.4 | openai | 54.6 |
| 16 | Inkling-Small | thinking-machines | 54.4 |
| 17 | Claude Sonnet 5 | anthropic | 54.3 |
| 18 | GPT-5.6 Luna | openai | 53.4 |
| 19 | GPT-5.6 Terra | openai | 53.1 |
| 20 | DeepSeek-V4-Pro-Max | deepseek | 51.8 |
| 21 | Seed 2.1 Pro | bytedance | 50.6 |
| 22 | Kimi K2.6 | moonshotai | 50.0 |
| 23 | Laguna S 2.1 | poolside | 49.7 |
| 24 | Gemini 3 Flash | google | 49.4 |
| 25 | Seed 2.1 Turbo | bytedance | 49.1 |
| 26 | Hy3 | tencent | 48.5 |
| 27 | GLM-5.2 | zai-org | 48.2 |
| 28 | DeepSeek-V4-Flash-Max | deepseek | 47.8 |
| 29 | GPT-5.2 | openai | 46.3 |
| 30 | MiniMax M2.7 | minimax | 46.3 |

## LLM Stats 基准榜 · Terminal-Bench 2.0
- id: `llmstats_bench_terminal_bench_2`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=terminal-bench-2，全站 212 条，本次取回 200 条，按模型名去重后 49 个模型，本表取前 30）。与 HF 官方榜 harborframework-terminal-bench-2-0 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | GPT-5.5 | openai | 82.7 |
| 2 | Claude Mythos Preview | anthropic | 82.0 |
| 3 | Claude Sonnet 5 | anthropic | 80.4 |
| 4 | GPT-5.3 Codex | openai | 77.3 |
| 5 | Gemini 3.5 Flash | google | 76.2 |
| 6 | GPT-5.4 | openai | 75.1 |
| 7 | Claude Opus 4.8 | anthropic | 74.6 |
| 8 | Qwen3.7-Plus | qwen | 70.3 |
| 9 | Qwen3.7 Max | qwen | 69.7 |
| 10 | Claude Opus 4.7 | anthropic | 69.4 |
| 11 | GLM-5.1 | zai-org | 69.0 |
| 12 | Gemini 3.1 Pro | google | 68.5 |
| 13 | MiMo-V2.5-Pro | xiaomi | 68.4 |
| 14 | DeepSeek-V4-Pro-Max | deepseek | 67.9 |
| 15 | Kimi K2.6 | moonshotai | 66.7 |
| 16 | MiMo-V2.5 | xiaomi | 65.8 |
| 17 | Claude Opus 4.6 | anthropic | 65.4 |
| 18 | GPT-5.2 Codex | openai | 64.0 |
| 19 | Qwen3.6 Plus | qwen | 61.6 |
| 20 | GPT-5.4 mini | openai | 60.0 |
| 21 | Qwen3.6-27B | qwen | 59.3 |
| 22 | Claude Opus 4.5 | anthropic | 59.3 |
| 23 | Claude Sonnet 4.6 | anthropic | 59.1 |
| 24 | Muse Spark | meta | 59.0 |
| 25 | MiMo-V2-Pro | xiaomi | 57.1 |
| 26 | MiniMax M2.7 | minimax | 57.0 |
| 27 | DeepSeek-V4-Flash-Max | deepseek | 56.9 |
| 28 | DeepSeek-V4-Flash-0423 | deepseek | 56.6 |
| 29 | GLM-5 | zai-org | 56.2 |
| 30 | MAI-Code-1-Flash | microsoft | 54.8 |

## LLM Stats 基准榜 · ScreenSpot Pro（GUI 定位）
- id: `llmstats_bench_screenspot_pro`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=screenspot-pro，全站 108 条，本次取回 108 条，按模型名去重后 27 个模型，本表取前 27）。与 HF 官方榜 likaixin-screenspot-pro 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | GPT-6 Astra | openai | 92.7 |
| 2 | Claude Opus 4.8 | anthropic | 87.9 |
| 3 | GPT-5.2 | openai | 86.3 |
| 4 | Qwen3.8 Max | qwen | 84.5 |
| 5 | Muse Spark | meta | 84.1 |
| 6 | Qwen3.7-Plus | qwen | 79.0 |
| 7 | Muse Glimmer-30B | meta | 75.4 |
| 8 | Gemini 3 Pro | google | 72.7 |
| 9 | Qwen3.5-122B-A10B | qwen | 70.4 |
| 10 | Qwen3.5-27B | qwen | 70.3 |
| 11 | Gemini 3 Flash | google | 69.1 |
| 12 | Qwen3.5-35B-A3B | qwen | 68.6 |
| 13 | Qwen3.6 Plus | qwen | 68.2 |
| 14 | Qwen3 VL 235B A22B Instruct | qwen | 62.0 |
| 15 | Qwen3 VL 235B A22B Thinking | qwen | 61.8 |
| 16 | Qwen3 VL 30B A3B Instruct | qwen | 60.5 |
| 17 | Qwen3 VL 4B Instruct | qwen | 59.5 |
| 18 | Qwen3 VL 32B Instruct | qwen | 57.9 |
| 19 | Qwen3 VL 30B A3B Thinking | qwen | 57.3 |
| 20 | Qwen3 VL 32B Thinking | qwen | 57.1 |
| 21 | LFM3-VL-2B | liquid | 55.5 |
| 22 | Qwen3 VL 8B Instruct | qwen | 54.6 |
| 23 | Qwen3 VL 4B Thinking | qwen | 49.2 |
| 24 | Qwen3 VL 8B Thinking | qwen | 46.6 |
| 25 | Qwen2.5 VL 72B Instruct | qwen | 43.6 |
| 26 | Qwen2.5 VL 32B Instruct | qwen | 39.4 |
| 27 | Qwen2.5 VL 7B Instruct | qwen | 29.0 |

## LLM Stats 基准榜 · GSM8K
- id: `llmstats_bench_gsm8k`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=gsm8k，全站 96 条，本次取回 96 条，按模型名去重后 47 个模型，本表取前 30）。与 HF 官方榜 openai-gsm8k 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | MiMo-V2.5-Pro | xiaomi | 99.6 |
| 2 | Kimi K2 Instruct | moonshotai | 97.3 |
| 3 | o1 | openai | 97.1 |
| 4 | GPT-4.5 | openai | 97.0 |
| 5 | Llama 3.1 405B Instruct | meta | 96.8 |
| 6 | Claude 3.5 Sonnet | anthropic | 96.4 |
| 7 | Qwen2.5 32B Instruct | qwen | 95.9 |
| 8 | Gemma 3 27B | google | 95.9 |
| 9 | Qwen2.5 72B Instruct | qwen | 95.8 |
| 10 | DeepSeek-V2.5 | deepseek | 95.1 |
| 11 | Claude 3 Opus | anthropic | 95.0 |
| 12 | Qwen2.5 14B Instruct | qwen | 94.8 |
| 13 | Nova Pro | amazon | 94.8 |
| 14 | Nova Lite | amazon | 94.5 |
| 15 | Gemma 3 12B | google | 94.4 |
| 16 | Qwen3 235B A22B | qwen | 94.39 |
| 17 | Mistral Large 2 | mistral | 93.0 |
| 18 | Claude 3 Sonnet | anthropic | 92.3 |
| 19 | Nova Micro | amazon | 92.3 |
| 20 | Kimi K2 Base | moonshotai | 92.1 |
| 21 | Qwen2.5 7B Instruct | qwen | 91.6 |
| 22 | Llama 3.1 Nemotron 70B Instruct | nvidia | 91.43 |
| 23 | Qwen2.5-Coder 32B Instruct | qwen | 91.1 |
| 24 | Qwen2 72B Instruct | qwen | 91.1 |
| 25 | Gemini 1.5 Pro | google | 90.8 |
| 26 | Grok-1.5 | xai | 90.0 |
| 27 | Gemma 3 4B | google | 89.2 |
| 28 | Claude 3 Haiku | anthropic | 88.9 |
| 29 | Qwen2.5-Omni-7B | qwen | 88.7 |
| 30 | Phi-3.5-MoE-instruct | microsoft | 88.7 |

## LLM Stats 基准榜 · MMMU
- id: `llmstats_bench_mmmu`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=mmmu，全站 330 条，本次取回 200 条，按模型名去重后 40 个模型，本表取前 30）。与 HF MMMU-Pro 同族（不同拆分）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Qwen3.6 Plus | qwen | 86.0 |
| 2 | GPT-5.1 Thinking | openai | 85.4 |
| 3 | GPT-5.1 | openai | 85.4 |
| 4 | GPT-5.1 Instant | openai | 85.4 |
| 5 | GPT-5 | openai | 84.2 |
| 6 | Qwen3.5-122B-A10B | qwen | 83.9 |
| 7 | Seed 1.8 | bytedance | 83.4 |
| 8 | Qwen3.6-27B | qwen | 82.9 |
| 9 | o3 | openai | 82.9 |
| 10 | Qwen3.5-27B | qwen | 82.3 |
| 11 | Gemini 2.5 Pro Preview 06-05 | google | 82.0 |
| 12 | Qwen3.6-35B-A3B | qwen | 81.7 |
| 13 | o4-mini | openai | 81.6 |
| 14 | Qwen3.5-35B-A3B | qwen | 81.4 |
| 15 | Seed 2.0 Mini | bytedance | 79.7 |
| 16 | Gemini 2.5 Flash | google | 79.7 |
| 17 | Gemini 2.5 Pro | google | 79.6 |
| 18 | EXAONE 4.5 33B | lg | 78.7 |
| 19 | Step3-VL-10B | stepfun | 78.1 |
| 20 | Grok-3 | xai | 78.0 |
| 21 | o1 | openai | 77.6 |
| 22 | Gemini 2.0 Flash Thinking | google | 75.4 |
| 23 | GPT-4.5 | openai | 75.2 |
| 24 | Command A+ | cohere | 75.1 |
| 25 | Claude 3.7 Sonnet | anthropic | 75.0 |
| 26 | GPT-4.1 | openai | 74.8 |
| 27 | Claude Sonnet 4 | anthropic | 74.4 |
| 28 | Llama 4 Maverick | meta | 73.4 |
| 29 | Gemini 2.5 Flash-Lite | google | 72.9 |
| 30 | GPT-4.1 mini | openai | 72.7 |

## LLM Stats 基准榜 · BrowseComp（联网检索）
- id: `llmstats_bench_browsecomp`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=browsecomp，全站 225 条，本次取回 200 条，按模型名去重后 66 个模型，本表取前 30）。★补缺口：HF 侧只有 Search 偏好榜，无客观检索分。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Kimi K3.1 Pro | moonshotai | 92.1 |
| 2 | LongCat-2.5 | meituan | 91.9 |
| 3 | GPT-6 Astra | openai | 91.5 |
| 4 | Kimi K3 | moonshotai | 91.2 |
| 5 | Claude Opus 5 | anthropic | 90.8 |
| 6 | GPT-5.6 Sol | openai | 90.4 |
| 7 | Inkling 2 Small | thinking-machines | 90.2 |
| 8 | GPT-5.5 Pro | openai | 90.1 |
| 9 | GPT-5.6 Terra | openai | 87.5 |
| 10 | Claude Mythos Preview | anthropic | 86.9 |
| 11 | Kimi K2.6 | moonshotai | 86.3 |
| 12 | Seed 2.1 Pro | bytedance | 86.2 |
| 13 | Gemini 3.1 Pro | google | 85.9 |
| 14 | Seed 2.1 Turbo | bytedance | 84.9 |
| 15 | Claude Sonnet 5 | anthropic | 84.7 |
| 16 | Mistral Large 4 | mistral | 84.5 |
| 17 | GPT-5.5 | openai | 84.4 |
| 18 | Claude Opus 4.8 | anthropic | 84.3 |
| 19 | Hy3 | tencent | 84.2 |
| 20 | Claude Opus 4.6 | anthropic | 84.0 |
| 21 | MiniMax M3 | minimax | 83.52 |
| 22 | DeepSeek-V4-Pro-Max | deepseek | 83.4 |
| 23 | GPT-5.6 Luna | openai | 83.3 |
| 24 | GPT-5.4 | openai | 82.7 |
| 25 | GLM-5.1 | zai-org | 79.3 |
| 26 | Claude Opus 4.7 | anthropic | 79.3 |
| 27 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 78.0 |
| 28 | GPT-5.2 Pro | openai | 77.9 |
| 29 | Inkling-Small | thinking-machines | 77.4 |
| 30 | Seed 2.0 Pro | bytedance | 77.3 |

## LLM Stats 基准榜 · MCP Atlas（MCP 工具生态）
- id: `llmstats_bench_mcp_atlas`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=mcp-atlas，全站 168 条，本次取回 168 条，按模型名去重后 42 个模型，本表取前 30）。★补缺口：MCP 工具调用专榜，HF 侧无。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Muse Spark Open | meta | 89.2 |
| 2 | Muse Spark 1.1 | meta | 88.1 |
| 3 | Inkling 2 Small | thinking-machines | 85.0 |
| 4 | Kimi K3 | moonshotai | 84.2 |
| 5 | Seed 2.1 Pro | bytedance | 83.8 |
| 6 | Hy4 preview | tencent | 83.7 |
| 7 | Gemini 3.5 Flash | google | 83.6 |
| 8 | LongCat-2.5 | meituan | 83.1 |
| 9 | Claude Opus 4.8 | anthropic | 82.2 |
| 10 | Beam 1.0 | reflection | 80.8 |
| 11 | Seed 2.1 Turbo | bytedance | 80.3 |
| 12 | Inkling-Small | thinking-machines | 79.6 |
| 13 | Hy3 | tencent | 79.1 |
| 14 | Claude Opus 4.7 | anthropic | 77.3 |
| 15 | GLM-5.2 | zai-org | 76.8 |
| 16 | Qwen3.7 Max | qwen | 76.4 |
| 17 | Inkling | thinking-machines | 76.0 |
| 18 | Kimi K2.7 Code | moonshotai | 76.0 |
| 19 | Muse Glimmer-30B | meta | 75.5 |
| 20 | GPT-5.5 | openai | 75.3 |
| 21 | MiniMax M3 | minimax | 74.2 |
| 22 | Qwen3.6 Plus | qwen | 74.1 |
| 23 | DeepSeek-V4-Pro-Max | deepseek | 73.6 |
| 24 | Qwen3.7-Plus | qwen | 73.2 |
| 25 | GLM-5.1 | zai-org | 71.8 |
| 26 | Gemini 3.1 Pro | google | 69.2 |
| 27 | DeepSeek-V4-Flash-Max | deepseek | 69.0 |
| 28 | GLM-5 | zai-org | 67.8 |
| 29 | DeepSeek-V4-Flash-0423 | deepseek | 67.4 |
| 30 | GPT-5.4 | openai | 67.2 |

## LLM Stats 基准榜 · OSWorld-Verified（GUI Agent）
- id: `llmstats_bench_osworld_verified`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=osworld-verified，全站 112 条，本次取回 112 条，按模型名去重后 28 个模型，本表取前 28）。★补缺口：整机 GUI 操作 Agent。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Qwen3.8 Max | qwen | 86.1 |
| 2 | Claude Fable 5 | anthropic | 85.0 |
| 3 | Qwen3.8-27B | qwen | 84.3 |
| 4 | Claude Opus 4.8 | anthropic | 83.4 |
| 5 | Gemini 3.6 Flash | google | 83.0 |
| 6 | MiMo-V2.6-Pro | xiaomi | 82.0 |
| 7 | Claude Sonnet 5 | anthropic | 81.2 |
| 8 | MiMo-V2.6-Flash | xiaomi | 80.8 |
| 9 | Muse Spark 1.1 | meta | 80.8 |
| 10 | Muse Spark Open | meta | 80.4 |
| 11 | Claude Mythos Preview | anthropic | 79.6 |
| 12 | GPT-5.5 | openai | 78.7 |
| 13 | Gemini 3.5 Flash | google | 78.4 |
| 14 | Claude Opus 4.7 | anthropic | 78.0 |
| 15 | GPT-5.4 | openai | 75.0 |
| 16 | Gemini 3.5 Flash-Lite | google | 74.0 |
| 17 | Qwen3.7-Plus | qwen | 73.3 |
| 18 | Kimi K2.6 | moonshotai | 73.1 |
| 19 | GPT-5.4 mini | openai | 72.1 |
| 20 | MiniMax M3 | minimax | 70.06 |
| 21 | Muse Glimmer-30B | meta | 65.9 |
| 22 | GPT-5.3 Codex | openai | 64.7 |
| 23 | Qwen3.6 Plus | qwen | 62.5 |
| 24 | Qwen3.5-122B-A10B | qwen | 58.0 |
| 25 | Qwen3.5-27B | qwen | 56.2 |
| 26 | Qwen3.5-35B-A3B | qwen | 54.5 |
| 27 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 51.14 |
| 28 | GPT-5.4 nano | openai | 39.0 |

## LLM Stats 基准榜 · tau2-bench Telecom
- id: `llmstats_bench_tau2_telecom`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=tau2-telecom，全站 111 条，本次取回 111 条，按模型名去重后 37 个模型，本表取前 30）。tau2 家族补充（retail/airline/telecom 三域）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | LongCat-Flash-Thinking-2601 | meituan | 99.3 |
| 2 | Claude Opus 4.6 | anthropic | 99.3 |
| 3 | GPT-5.4 | openai | 98.9 |
| 4 | GPT-5.2 | openai | 98.7 |
| 5 | Claude Opus 4.5 | anthropic | 98.2 |
| 6 | GPT-5.5 | openai | 98.0 |
| 7 | Claude Sonnet 4.6 | anthropic | 97.9 |
| 8 | MiMo-V2-Pro | xiaomi | 96.8 |
| 9 | GPT-5 | openai | 96.7 |
| 10 | GPT-5.1 Thinking | openai | 95.6 |
| 11 | GPT-5.1 | openai | 95.6 |
| 12 | GPT-5.1 Instant | openai | 95.6 |
| 13 | Muse Glimmer-30B | meta | 94.1 |
| 14 | GPT-5.4 mini | openai | 93.4 |
| 15 | Nova 2 Pro | amazon | 92.7 |
| 16 | GPT-5.4 nano | openai | 92.5 |
| 17 | Muse Spark | meta | 91.5 |
| 18 | MiniMax M2.1 | minimax | 87.0 |
| 19 | MiniMax M2 | minimax | 87.0 |
| 20 | Command A+ | cohere | 85.0 |
| 21 | LongCat-Flash-Thinking | meituan | 83.1 |
| 22 | Claude Haiku 4.5 | anthropic | 83.0 |
| 23 | Nova 2 Omni | amazon | 80.0 |
| 24 | Nova 2 Lite | amazon | 76.0 |
| 25 | LongCat-Flash-Chat | meituan | 73.68 |
| 26 | EXAONE 4.5 33B | lg | 73.0 |
| 27 | LongCat-Flash-Lite | meituan | 72.8 |
| 28 | MAI-Code-1-Flash | microsoft | 71.7 |
| 29 | Kimi K2 Instruct | moonshotai | 65.8 |
| 30 | Kimi K2-Instruct-0905 | moonshotai | 65.8 |

## LLM Stats 基准榜 · SciCode（科学计算代码）
- id: `llmstats_bench_scicode`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=scicode，全站 222 条，本次取回 200 条，按模型名去重后 34 个模型，本表取前 30）。★补缺口：科研代码生成。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Mistral Large 4 | mistral | 91.8 |
| 2 | Seed 2.1 Pro | bytedance | 59.8 |
| 3 | Gemini 3.1 Pro | google | 59.0 |
| 4 | Muse Spark Open | meta | 58.5 |
| 5 | Seed 2.1 Turbo | bytedance | 57.8 |
| 6 | Qwen3.7 Max | qwen | 53.5 |
| 7 | Kimi K2.6 | moonshotai | 52.2 |
| 8 | Qwen3.7-Plus | qwen | 51.3 |
| 9 | Beam 1.0 | reflection | 49.2 |
| 10 | Inkling-Small | thinking-machines | 48.7 |
| 11 | Kimi K2.5 | moonshotai | 48.7 |
| 12 | Solar Mini 4 | upstage | 47.6 |
| 13 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 47.13 |
| 14 | Kimi K2-Thinking-0905 | moonshotai | 44.8 |
| 15 | Nemotron 3 Ultra (550B A55B) | nvidia | 44.6 |
| 16 | Muse Glimmer-30B | meta | 43.6 |
| 17 | K2 Horizon 375B-A23B | ifm | 42.7 |
| 18 | Nemotron 3 Super (120B A12B) | nvidia | 42.05 |
| 19 | GLM-4.5 | zai-org | 41.7 |
| 20 | Nemotron 3.5 Bolt (74B A9B 24GB) | nvidia | 41.02 |
| 21 | MiniMax M2.1 | minimax | 39.0 |
| 22 | K2 Horizon MoVA 36B-A4B | ifm | 38.9 |
| 23 | IBM Granite 4.2 30B | ibm | 38.76 |
| 24 | North Mini Code 1.0 | cohere | 38.2 |
| 25 | Command A+ | cohere | 38.0 |
| 26 | Mercury 2 | inceptionlabs | 38.0 |
| 27 | K2 Horizon 32B | ifm | 37.9 |
| 28 | GLM-4.5-Air | zai-org | 37.3 |
| 29 | IBM Granite 4.2 8B | ibm | 36.09 |
| 30 | MiniMax M2 | minimax | 36.0 |

## LLM Stats 基准榜 · Aider-Polyglot（多语言代码编辑）
- id: `llmstats_bench_aider_polyglot`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=aider-polyglot，全站 44 条，本次取回 44 条，按模型名去重后 22 个模型，本表取前 22）。HF 侧无同基准榜（补充）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | GPT-5 | openai | 88.0 |
| 2 | Gemini 2.5 Pro Preview 06-05 | google | 82.2 |
| 3 | o3 | openai | 81.3 |
| 4 | Gemini 2.5 Pro | google | 76.5 |
| 5 | DeepSeek-V3.2-Exp | deepseek | 74.5 |
| 6 | DeepSeek-R1-0528 | deepseek | 71.6 |
| 7 | o4-mini | openai | 68.9 |
| 8 | DeepSeek-V3.1 | deepseek | 68.4 |
| 9 | o3-mini | openai | 66.7 |
| 10 | Gemini 2.5 Flash | google | 61.9 |
| 11 | Qwen3-Coder 480B A35B Instruct | qwen | 61.8 |
| 12 | Kimi K2 Instruct | moonshotai | 60.0 |
| 13 | Kimi K2-Instruct-0905 | moonshotai | 60.0 |
| 14 | Qwen3-235B-A22B-Instruct-2507 | qwen | 57.3 |
| 15 | GPT-4.1 | openai | 51.6 |
| 16 | Qwen3-Next-80B-A3B-Instruct | qwen | 49.8 |
| 17 | DeepSeek-V3 | deepseek | 49.6 |
| 18 | Magistral Medium | mistral | 47.1 |
| 19 | GPT-4.1 mini | openai | 34.7 |
| 20 | GPT-4o | openai | 30.7 |
| 21 | Gemini 2.5 Flash-Lite | google | 26.7 |
| 22 | GPT-4.1 nano | openai | 9.8 |

## LLM Stats 基准榜 · SuperGPQA（跨学科专家题）
- id: `llmstats_bench_supergpqa`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=supergpqa，全站 333 条，本次取回 200 条，按模型名去重后 23 个模型，本表取前 23）。比 GPQA 更广的学科覆盖。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Qwen3.7 Max | qwen | 73.6 |
| 2 | Qwen3.6 Plus | qwen | 71.6 |
| 3 | Qwen3.7-Plus | qwen | 71.4 |
| 4 | Seed 2.1 Pro | bytedance | 70.8 |
| 5 | Qwen3.5-397B-A17B | qwen | 70.4 |
| 6 | Seed 2.1 Turbo | bytedance | 67.4 |
| 7 | Qwen3 Max Thinking | qwen | 67.3 |
| 8 | Qwen3.5-122B-A10B | qwen | 67.1 |
| 9 | Qwen3.6-27B | qwen | 66.0 |
| 10 | Qwen3.5-27B | qwen | 65.6 |
| 11 | Qwen3 Max | qwen | 65.1 |
| 12 | Qwen3-235B-A22B-Thinking-2507 | qwen | 64.9 |
| 13 | Seed 1.8 | bytedance | 64.8 |
| 14 | Qwen3.6-35B-A3B | qwen | 64.7 |
| 15 | Qwen3 VL 235B A22B Thinking | qwen | 64.3 |
| 16 | Qwen3.5-35B-A3B | qwen | 63.4 |
| 17 | Qwen3-235B-A22B-Instruct-2507 | qwen | 62.6 |
| 18 | Seed 2.0 Mini | bytedance | 61.6 |
| 19 | Qwen3-Next-80B-A3B-Thinking | qwen | 60.8 |
| 20 | Qwen3 VL 235B A22B Instruct | qwen | 60.4 |
| 21 | Qwen3 VL 32B Thinking | qwen | 59.0 |
| 22 | Qwen3-Next-80B-A3B-Instruct | qwen | 58.8 |
| 23 | Qwen3.5-9B | qwen | 58.2 |

## LLM Stats 基准榜 · MMLU-Redux
- id: `llmstats_bench_mmlu_redux`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=mmlu-redux，全站 200 条，本次取回 200 条，按模型名去重后 48 个模型，本表取前 30）。MMLU 数据修正版（对照 mmlu）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Qwen3.7 Max | qwen | 95.0 |
| 2 | Qwen3.5-397B-A17B | qwen | 94.9 |
| 3 | Qwen3.7-Plus | qwen | 94.5 |
| 4 | Qwen3.6 Plus | qwen | 94.5 |
| 5 | Kimi K2-Thinking-0905 | moonshotai | 94.4 |
| 6 | Qwen3.5-122B-A10B | qwen | 94.0 |
| 7 | Qwen3-235B-A22B-Thinking-2507 | qwen | 93.8 |
| 8 | Qwen3 VL 235B A22B Thinking | qwen | 93.7 |
| 9 | Qwen3.6-27B | qwen | 93.5 |
| 10 | DeepSeek-R1-0528 | deepseek | 93.4 |
| 11 | Qwen3.6-35B-A3B | qwen | 93.3 |
| 12 | Qwen3.5-35B-A3B | qwen | 93.3 |
| 13 | Qwen3.5-27B | qwen | 93.2 |
| 14 | Qwen3-235B-A22B-Instruct-2507 | qwen | 93.1 |
| 15 | Qwen3 Max Thinking | qwen | 92.8 |
| 16 | MiMo-V2.5-Pro | xiaomi | 92.8 |
| 17 | Kimi K2 Instruct | moonshotai | 92.7 |
| 18 | Kimi K2-Instruct-0905 | moonshotai | 92.7 |
| 19 | Qwen3-Next-80B-A3B-Thinking | qwen | 92.5 |
| 20 | Qwen3 VL 235B A22B Instruct | qwen | 92.2 |
| 21 | Qwen3 VL 32B Thinking | qwen | 91.9 |
| 22 | DeepSeek-V3.1 | deepseek | 91.8 |
| 23 | Qwen3.5-9B | qwen | 91.1 |
| 24 | Qwen3 VL 30B A3B Thinking | qwen | 90.9 |
| 25 | Qwen3-Next-80B-A3B-Instruct | qwen | 90.9 |
| 26 | Qwen3 VL 32B Instruct | qwen | 89.8 |
| 27 | LongCat-Flash-Thinking | meituan | 89.3 |
| 28 | DeepSeek-V3 | deepseek | 89.1 |
| 29 | Qwen3.5-4B | qwen | 88.8 |
| 30 | Qwen3 VL 8B Thinking | qwen | 88.8 |

## LLM Stats 基准榜 · AIME 2024
- id: `llmstats_bench_aime_2024`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=aime-2024，全站 108 条，本次取回 108 条，按模型名去重后 52 个模型，本表取前 30）。与 AIME 2025/2026 构成时间序列。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Grok-3 Mini | xai | 95.8 |
| 2 | o4-mini | openai | 93.4 |
| 3 | Grok-3 | xai | 93.3 |
| 4 | LongCat-Flash-Thinking | meituan | 93.3 |
| 5 | Gemini 2.5 Pro | google | 92.0 |
| 6 | o3 | openai | 91.6 |
| 7 | DeepSeek-R1-0528 | deepseek | 91.4 |
| 8 | GLM-4.5 | zai-org | 91.0 |
| 9 | Ministral 3 (14B Reasoning 2512) | mistral | 89.8 |
| 10 | GLM-4.5-Air | zai-org | 89.4 |
| 11 | Gemini 2.5 Flash | google | 88.0 |
| 12 | o3-mini | openai | 87.3 |
| 13 | DeepSeek R1 Zero | deepseek | 86.7 |
| 14 | DeepSeek R1 Distill Llama 70B | deepseek | 86.7 |
| 15 | o1-pro | openai | 86.0 |
| 16 | MiniMax M1 80K | minimax | 86.0 |
| 17 | Qwen3 235B A22B | qwen | 85.7 |
| 18 | MiniCPM-SALA | openbmb | 83.75 |
| 19 | MiniMax M1 40K | minimax | 83.3 |
| 20 | DeepSeek R1 Distill Qwen 7B | deepseek | 83.3 |
| 21 | DeepSeek R1 Distill Qwen 32B | deepseek | 83.3 |
| 22 | Qwen3 32B | qwen | 81.4 |
| 23 | Phi 4 Reasoning Plus | microsoft | 81.3 |
| 24 | Granite 3.3 8B Instruct | ibm | 81.2 |
| 25 | Granite 3.3 8B Base | ibm | 81.2 |
| 26 | Qwen3 30B A3B | qwen | 80.4 |
| 27 | DeepSeek R1 Distill Qwen 14B | deepseek | 80.0 |
| 28 | DeepSeek R1 Distill Llama 8B | deepseek | 80.0 |
| 29 | Claude 3.7 Sonnet | anthropic | 80.0 |
| 30 | QwQ-32B | qwen | 79.5 |

## LLM Stats 基准榜 · LiveBench（动态更新）
- id: `llmstats_bench_livebench`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=livebench，全站 114 条，本次取回 114 条，按模型名去重后 38 个模型，本表取前 30）。抗污染动态基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | o3-mini | openai | 84.6 |
| 2 | GPT-5.5 | openai | 80.71 |
| 3 | GPT-5.4 | openai | 80.28 |
| 4 | Gemini 3.1 Pro | google | 79.93 |
| 5 | Claude Fable 5 | anthropic | 78.31 |
| 6 | Claude Opus 4.8 | anthropic | 77.22 |
| 7 | Qwen3 235B A22B | qwen | 77.1 |
| 8 | Claude Opus 4.7 | anthropic | 76.91 |
| 9 | Kimi K2 Instruct | moonshotai | 76.4 |
| 10 | Kimi K2-Instruct-0905 | moonshotai | 76.4 |
| 11 | Claude Opus 4.6 | anthropic | 76.33 |
| 12 | Claude Opus 4.5 | anthropic | 75.96 |
| 13 | Claude Sonnet 4.6 | anthropic | 75.47 |
| 14 | Gemini 3.5 Flash | google | 75.02 |
| 15 | Qwen3 32B | qwen | 74.9 |
| 16 | GPT-5.2 | openai | 74.84 |
| 17 | GPT-5.2 Codex | openai | 74.3 |
| 18 | Qwen3 30B A3B | qwen | 74.3 |
| 19 | Qwen3.7 Max | qwen | 74.29 |
| 20 | DeepSeek-V4-Pro-Max | deepseek | 73.58 |
| 21 | Gemini 3 Pro | google | 73.39 |
| 22 | QwQ-32B | qwen | 73.1 |
| 23 | GPT-5.3 Codex | openai | 72.76 |
| 24 | Gemini 3 Flash | google | 72.4 |
| 25 | Kimi K2.6 | moonshotai | 72.17 |
| 26 | GPT-5.1 High | openai | 72.04 |
| 27 | Kimi K2.7 Code | moonshotai | 71.89 |
| 28 | Qwen3.6 Plus | qwen | 70.85 |
| 29 | GLM-5.1 | zai-org | 70.18 |
| 30 | GPT-5.4 nano | openai | 70.13 |

## LLM Stats 基准榜 · SimpleQA（事实性）
- id: `llmstats_bench_simpleqa`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=simpleqa，全站 141 条，本次取回 141 条，按模型名去重后 44 个模型，本表取前 30）。★补缺口：短事实问答准确率。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | DeepSeek-V3.2-Exp | deepseek | 97.1 |
| 2 | Grok 4 Fast | xai | 95.0 |
| 3 | DeepSeek-V3.1 | deepseek | 93.4 |
| 4 | DeepSeek-R1-0528 | deepseek | 92.3 |
| 5 | ERNIE 5.0 | baidu | 75.0 |
| 6 | Gemini 3 Pro | google | 72.1 |
| 7 | Gemini 3 Flash | google | 68.7 |
| 8 | GPT-4.5 | openai | 62.5 |
| 9 | DeepSeek-V4-Pro-Max | deepseek | 57.9 |
| 10 | Qwen3 VL 32B Thinking | qwen | 55.4 |
| 11 | Qwen3-235B-A22B-Instruct-2507 | qwen | 54.3 |
| 12 | Gemini 2.5 Pro Preview 06-05 | google | 54.0 |
| 13 | Qwen3 VL 235B A22B Instruct | qwen | 51.9 |
| 14 | Gemini 2.5 Pro | google | 50.8 |
| 15 | Qwen3 VL 8B Thinking | qwen | 49.6 |
| 16 | Qwen3 VL 4B Instruct | qwen | 48.0 |
| 17 | o1 | openai | 47.0 |
| 18 | Qwen3 VL 235B A22B Thinking | qwen | 44.4 |
| 19 | Gemini 3.1 Flash-Lite | google | 43.3 |
| 20 | o1-preview | openai | 42.4 |
| 21 | GPT-4o | openai | 38.2 |
| 22 | Kimi K2 Base | moonshotai | 35.3 |
| 23 | DeepSeek-V4-Flash-Max | deepseek | 34.1 |
| 24 | Kimi K2 Instruct | moonshotai | 31.0 |
| 25 | Kimi K2-Instruct-0905 | moonshotai | 31.0 |
| 26 | DeepSeek-V4-Flash-0423 | deepseek | 28.9 |
| 27 | Qwen3 VL 30B A3B Instruct | qwen | 27.0 |
| 28 | Gemini 2.5 Flash | google | 26.9 |
| 29 | DeepSeek-V3 | deepseek | 24.9 |
| 30 | Qwen3 VL 30B A3B Thinking | qwen | 23.9 |

## LLM Stats 基准榜 · IFEval（指令遵循）
- id: `llmstats_bench_ifeval`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=ifeval，全站 284 条，本次取回 200 条，按模型名去重后 50 个模型，本表取前 30）。★补缺口：可验证指令遵循（HF 侧仅偏好切片）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | LFM3-1.7B | liquid | 96.66 |
| 2 | Qwen3.5-27B | qwen | 95.0 |
| 3 | Qwen3.7-Plus | qwen | 94.6 |
| 4 | Qwen3.7 Max | qwen | 94.3 |
| 5 | Qwen3.6 Plus | qwen | 94.3 |
| 6 | o3-mini | openai | 93.9 |
| 7 | Qwen3 Max Thinking | qwen | 93.4 |
| 8 | Qwen3.5-122B-A10B | qwen | 93.4 |
| 9 | Claude 3.7 Sonnet | anthropic | 93.2 |
| 10 | Qwen3.5-397B-A17B | qwen | 92.6 |
| 11 | Llama 3.3 70B Instruct | meta | 92.1 |
| 12 | Nova Pro | amazon | 92.1 |
| 13 | Qwen3.5-35B-A3B | qwen | 91.9 |
| 14 | Qwen3.5-9B | qwen | 91.5 |
| 15 | Gemma 3 27B | google | 90.4 |
| 16 | Nemotron Nano 9B v2 | nvidia | 90.3 |
| 17 | Gemma 3 4B | google | 90.2 |
| 18 | Kimi K2 Instruct | moonshotai | 89.8 |
| 19 | Qwen3.5-4B | qwen | 89.8 |
| 20 | Kimi K2-Instruct-0905 | moonshotai | 89.8 |
| 21 | Nova Lite | amazon | 89.7 |
| 22 | LongCat-Flash-Chat | meituan | 89.65 |
| 23 | EXAONE 4.5 33B | lg | 89.6 |
| 24 | Llama 3.1 Nemotron Ultra 253B v1 | nvidia | 89.45 |
| 25 | Qwen3-Next-80B-A3B-Thinking | qwen | 88.9 |
| 26 | Gemma 3 12B | google | 88.9 |
| 27 | Qwen3-235B-A22B-Instruct-2507 | qwen | 88.7 |
| 28 | Llama 3.1 405B Instruct | meta | 88.6 |
| 29 | Qwen3 VL 235B A22B Thinking | qwen | 88.2 |
| 30 | GPT-4.5 | openai | 88.2 |

## LLM Stats 基准榜 · CharXiv-R（图表推理）
- id: `llmstats_bench_charxiv_r`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=charxiv-r，全站 192 条，本次取回 192 条，按模型名去重后 64 个模型，本表取前 30）。★补缺口：论文图表理解。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Claude Mythos Preview | anthropic | 93.2 |
| 2 | Kimi K3 | moonshotai | 91.3 |
| 3 | Claude Opus 4.7 | anthropic | 91.0 |
| 4 | Qwen3.8 Flash | qwen | 90.6 |
| 5 | Qwen3.8-Flash-Next | qwen | 90.6 |
| 6 | LongCat-2.5 | meituan | 90.2 |
| 7 | Qwen3.8-27B | qwen | 90.2 |
| 8 | Claude Opus 4.8 | anthropic | 89.9 |
| 9 | GLM-5.3-Flash | zai-org | 89.4 |
| 10 | Gemini 3.6 Flash | google | 89.4 |
| 11 | Kimi K3.1 Pro | moonshotai | 89.0 |
| 12 | Gemini 3.7 Flash | google | 88.7 |
| 13 | Muse Spark 1.1 | meta | 88.4 |
| 14 | Claude Sonnet 5 | anthropic | 88.3 |
| 15 | Kimi K2.6 | moonshotai | 86.7 |
| 16 | Seed 2.1 Pro | bytedance | 86.4 |
| 17 | Muse Spark | meta | 86.4 |
| 18 | Gemini 3.8 Flash | google | 86.2 |
| 19 | Qwen3.7-Plus | qwen | 85.9 |
| 20 | Inkling 2 Small | thinking-machines | 85.6 |
| 21 | Gemini 3.5 Flash | google | 84.2 |
| 22 | Seed 2.1 Turbo | bytedance | 83.6 |
| 23 | MiniMax M3.1 Flash | minimax | 82.5 |
| 24 | GPT-5.2 | openai | 82.1 |
| 25 | GPT-5.5 Instant | openai | 81.6 |
| 26 | Qwen3.6 Plus | qwen | 81.5 |
| 27 | Gemini 3 Pro | google | 81.4 |
| 28 | GPT-5 | openai | 81.1 |
| 29 | MiMo-V2.5 | xiaomi | 81.0 |
| 30 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 80.82 |

## LLM Stats 基准榜 · AA-LCR（长上下文推理）
- id: `llmstats_bench_aa_lcr`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=aa-lcr，全站 64 条，本次取回 64 条，按模型名去重后 32 个模型，本表取前 30）。★补缺口：长上下文客观评测。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Solar Mini 4 | upstage | 83.3 |
| 2 | Muse Glimmer-30B | meta | 80.0 |
| 3 | Beam 1.0 | reflection | 78.2 |
| 4 | Mercury 3 | inceptionlabs | 77.67 |
| 5 | K2 Horizon 375B-A23B | ifm | 76.0 |
| 6 | Hy3 | tencent | 73.4 |
| 7 | Mistral Small 4 | mistral | 71.2 |
| 8 | Nemotron Labs Dory 1.0 (4B) | nvidia | 71.0 |
| 9 | Solar Pro 4 | upstage | 71.0 |
| 10 | Kimi K2.5 | moonshotai | 70.0 |
| 11 | Qwen3 Max Thinking | qwen | 68.7 |
| 12 | Qwen3.5-397B-A17B | qwen | 68.7 |
| 13 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 68.62 |
| 14 | Qwen3.6 Plus | qwen | 68.3 |
| 15 | K2 Horizon 7B | ifm | 68.0 |
| 16 | K2 Horizon 32B | ifm | 68.0 |
| 17 | Qwen3.5-122B-A10B | qwen | 66.9 |
| 18 | K2 Horizon MoVA 36B-A4B | ifm | 66.3 |
| 19 | Qwen3.5-27B | qwen | 66.1 |
| 20 | Nemotron 3 Ultra (550B A55B) | nvidia | 65.4 |
| 21 | Ling 3.0 Flash | inclusionai | 65.1 |
| 22 | Nemotron 3.5 Bolt (74B A9B 24GB) | nvidia | 64.06 |
| 23 | Qwen3.5-9B | qwen | 63.0 |
| 24 | MiniMax M2.1 | minimax | 62.0 |
| 25 | Qwen3.5-35B-A3B | qwen | 58.5 |
| 26 | Nemotron 3 Super (120B A12B) | nvidia | 58.31 |
| 27 | Qwen3.5-4B | qwen | 57.0 |
| 28 | LFM3-1.7B | liquid | 52.83 |
| 29 | Nemotron 3.5 Lightning (30B A3B) | nvidia | 52.0 |
| 30 | EXAONE 4.5 33B | lg | 50.6 |

## LLM Stats 基准榜 · Finance Agent v2（金融 Agent）
- id: `llmstats_bench_finance_agent_v2`；日期：2026-11-11；指标：得分（%，满分 100，越高越好）
- 说明：LLM Stats 单基准榜（benchmark=finance-agent-v2，全站 84 条，本次取回 84 条，按模型名去重后 28 个模型，本表取前 28）。★金融域 Agent 专榜。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| 名次 | 模型 | 组织 | 分数 |
|---:|---|---|---:|
| 1 | Ling 3.0 Flash Fin | inclusionai | 59.81 |
| 2 | Gemini 3.5 Flash | google | 57.86 |
| 3 | Muse Spark 1.1 | meta | 57.2 |
| 4 | Claude Fable 5 | anthropic | 56.31 |
| 5 | Mistral Large 4 | mistral | 54.7 |
| 6 | Claude Opus 4.8 | anthropic | 53.92 |
| 7 | GPT-5.5 | openai | 51.76 |
| 8 | Claude Opus 4.7 | anthropic | 51.51 |
| 9 | Claude Sonnet 4.6 | anthropic | 51.03 |
| 10 | Qwen3.7 Max | qwen | 48.35 |
| 11 | MiniMax M3 | minimax | 48.27 |
| 12 | GPT-5.4 mini | openai | 45.36 |
| 13 | Kimi K2.6 | moonshotai | 44.87 |
| 14 | GLM-5.1 | zai-org | 44.79 |
| 15 | Gemini 3.1 Pro | google | 42.98 |
| 16 | Gemini 3 Flash | google | 42.55 |
| 17 | MiMo-V2.5-Pro | xiaomi | 41.5 |
| 18 | Qwen3.6 Plus | qwen | 40.85 |
| 19 | Qwen3.7-Plus | qwen | 38.22 |
| 20 | GPT-5.4 nano | openai | 38.22 |
| 21 | Grok 4.3 | xai | 37.71 |
| 22 | Nemotron 3 Ultra (550B A55B) | nvidia | 37.53 |
| 23 | MiMo-V2.5 | xiaomi | 36.73 |
| 24 | Mistral Medium 3.5 | mistral | 32.1 |
| 25 | Claude Haiku 4.5 | anthropic | 31.01 |
| 26 | Gemini 3.1 Flash-Lite | google | 29.99 |
| 27 | Grok-4.20 Beta Reasoning | xai | 28.49 |
| 28 | MiniMax M2.7 | minimax | 27.89 |
