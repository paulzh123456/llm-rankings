# 代码 / 软件工程 / 终端 Agent 能力榜单 Top 30

- 生成时间：2026-11-13T22:59:56+08:00
- 数据组：`code-bench`
- 表格数：10；取数失败来源数：2

## 使用说明

- 所有数值均为从公开来源抓取后**逐字保留**，未作插值、平滑或推测；缺失字段记为 `null`。
- 各表 `as_of` 为该榜自身的数据日期。**停更榜单已在对应表的 notes 中显式标注**。
- 不同榜单口径差异很大（solve rate / pass@1 / Elo / Win Rate），**跨表不可直接比较数值**。
- 本次仅使用公开数据，未使用任何私有 token。

## SWE-Arena 编码 Agent 竞技场（Elo）

- 来源：[SWE-Arena Agent Arena](https://huggingface.co/datasets/SWE-Arena/leaderboard_data)
- 指标：Elo Score（Bradley-Terry 竞技场评分，无量纲）
- 数据日期（as_of）：2026-10-29
- 行数：8
- 说明：数据取自仓库根目录 agent_arena.json（HF datasets-server 未为该 repo 建视图，故直接读 raw 文件）。该榜按『编码 Agent/CLI 产品』排名，而非底层模型；Provider 填入 organization 字段。**该榜上就只有 8 个 Agent**（源文件共 8 条记录，已逐条核对），不足 30 个，故为全量收录；rank 直接采用源数据 Rank 列（经查为 1..8 唯一无并列）。raw 文件本身不含时间戳，as_of 取自该 HF 仓库最近更新时间 2026-10-29（最近一次 commit 为 'Add agent_arena.json'）。

| # | 模型 / Agent | 机构 | 分数 | 备注 |
|---|---|---|---|---|
| 1 | Gemini CLI | Google | 1018.07 | website=https://github.com/google-gemini/gemini-cli；win_rate=1；bradley_terry=0.93 |
| 2 | Qwen Code | Alibaba | 1016 | website=https://github.com/QwenLM/qwen-code；win_rate=1；bradley_terry=0.03 |
| 3 | Cursor | Cursor | 1015.26 | website=https://cursor.com；win_rate=1；bradley_terry=0.03 |
| 4 | OpenAI Codex | OpenAI | 1009.15 | website=https://github.com/openai/codex；win_rate=0.6；bradley_terry=0.01 |
| 5 | Claude Code | Anthropic | 1004.49 | website=https://github.com/anthropics/claude-code；win_rate=0.5；bradley_terry=0.01 |
| 6 | MiniMax CLI | MiniMax AI | 998.82 | website=https://github.com/MiniMax-AI/cli；win_rate=0.5；bradley_terry=0.01 |
| 7 | Grok CLI | Superagent | 969.47 | website=https://github.com/superagent-ai/grok-cli；win_rate=0；bradley_terry=0 |
| 8 | Kimi Code | Moonshot AI | 968.74 | website=https://www.kimi.com/code；win_rate=0；bradley_terry=0 |

## SWE-Arena 代码模型竞技场（Elo）

- 来源：[SWE-Arena Model Arena](https://huggingface.co/datasets/SWE-Arena/leaderboard_data)
- 指标：Elo Score（Bradley-Terry 竞技场评分，无量纲）
- 数据日期（as_of）：2026-10-29
- 行数：23
- 说明：agent_arena.json 的模型侧对应榜，仓库共 23 条记录，全部收录（不足 30 个，故为全量）。**rank 语义说明（重要）**：源数据的 `Rank` 列**不是唯一名次**，而是含并列的分组名次 —— 实测分布为 {1:7, 8:1, 9:12, 21:1, 22:2}（7 个模型并列第 1，12 个并列第 9），故源 Rank 最大值只到 22 而非 23。本表的 `rank` 字段已按**榜单文件自身的展示顺序**重新编号为 1..23；该文件顺序经校验与 Elo 严格非递增一致，即等价于 Elo 降序。源数据的原始并列名次保留在 `extra.source_rank`，未作任何篡改。**可信度提示**：该榜样本量仅 23 条、并列严重、Elo 区间极窄（996~1002，跨度 6 分），区分度很低，不宜作为模型代码能力的强证据，仅供参考。

| # | 模型 / Agent | 机构 | 分数 | 备注 |
|---|---|---|---|---|
| 1 | MiMo-V2-Flash | Xiaomi | 1002.0 | source_rank=1；win_rate=1.0；bradley_terry=0.0 |
| 2 | Qwen-Plus | Qwen | 1002.0 | source_rank=1；win_rate=1.0；bradley_terry=0.0 |
| 3 | Grok Code Fast 1 | xAI | 1002.0 | source_rank=1；win_rate=1.0；bradley_terry=0.0 |
| 4 | Llama 3.1 70B Instruct | Meta | 1002.0 | source_rank=1；win_rate=1.0；bradley_terry=0.0 |
| 5 | o3 Mini High | OpenAI | 1002.0 | source_rank=1；win_rate=1.0；bradley_terry=0.0 |
| 6 | DeepSeek V3.1 Terminus | DeepSeek | 1002.0 | source_rank=1；win_rate=1.0；bradley_terry=0.0 |
| 7 | Qwen-Turbo | Qwen | 1002.0 | source_rank=1；win_rate=1.0；bradley_terry=0.0 |
| 8 | Qwen VL Max | Qwen | 1000.01 | source_rank=8；win_rate=1.0；bradley_terry=0.0 |
| 9 | Qwen3 8B | Qwen | 998.0 | source_rank=9；win_rate=0.0；bradley_terry=0.0 |
| 10 | Gemini 2.5 Pro | Google | 998.0 | source_rank=9；win_rate=0.0；bradley_terry=0.0 |
| 11 | Gemini 2.5 Flash Lite | Google | 998.0 | source_rank=9；win_rate=0.0；bradley_terry=0.0 |
| 12 | Nemotron Nano 9B V2 | NVIDIA | 998.0 | source_rank=9；win_rate=0.0；bradley_terry=0.0 |
| 13 | GLM 4.5 | Z.AI | 998.0 | source_rank=9；win_rate=0.0；bradley_terry=0.0 |
| 14 | Ministral 8B | Mistral | 998.0 | source_rank=9；win_rate=0.0；bradley_terry=0.0 |
| 15 | GPT-5.1-Codex-Max | OpenAI | 998.0 | source_rank=9；win_rate=0.0；bradley_terry=0.0 |
| 16 | Sonar Deep Research | Perplexity | 998.0 | source_rank=9；win_rate=0.0；bradley_terry=0.0 |
| 17 | GPT-5 Pro | OpenAI | 998.0 | source_rank=9；win_rate=0.0；bradley_terry=0.0 |
| 18 | Mixtral 8x22B Instruct | Mistral | 998.0 | source_rank=9；win_rate=0.0；bradley_terry=0.0 |
| 19 | Claude Haiku 4.5 | Anthropic | 998.0 | source_rank=9；win_rate=0.0；bradley_terry=0.0 |
| 20 | GPT-4.1 | OpenAI | 998.0 | source_rank=9；win_rate=0.0；bradley_terry=0.0 |
| 21 | GPT-5.1-Codex | OpenAI | 997.99 | source_rank=21；win_rate=0.0；bradley_terry=0.0 |
| 22 | GLM 4.7 | Z.AI | 996.0 | source_rank=22；win_rate=0.0；bradley_terry=0.0 |
| 23 | Ministral 3 14B 2512 | Mistral | 996.0 | source_rank=22；win_rate=0.0；bradley_terry=0.0 |

## BigCodeBench 代码生成·代码补全（Complete）

- 来源：[BigCodeBench Leaderboard](https://huggingface.co/spaces/bigcode/bigcodebench-leaderboard)
- 指标：solve rate (%) — 任务通过率，越高越好
- 数据日期（as_of）：2025-04-14
- 行数：154
- 说明：数据表 bigcode/bigcodebench-results（config=default, split=train，源表 202 行，其中 complete 非空 154 行）。按 complete 列（Complete 代码补全 设定）降序取 Top30。'complete' 与 'instruct' 是两种评测设定，同一模型两个值均保留在 extra。榜上最新提交日期 2025-04-14。**停更警告**：提供该数据的 Space bigcode/bigcodebench-leaderboard 最后更新 2025-02-04，底层 results 表最后一条提交为 2025-04-14，此后无新增，已实质停更（距本次抓取 2026-11-07 约 19 个月）。organization 列源数据未提供，记为 null。

| # | 模型 / Agent | 机构 | 分数 | 备注 |
|---|---|---|---|---|
| 1 | Gemini-Exp-1206 |  | 62.4 | setting=Complete；submission_date=2024-12-06 |
| 2 | DeepSeek-V3 |  | 62.2 | setting=Complete；size_b=671.0；submission_date=2024-12-26 |
| 3 | Llama-4-Maverick |  | 61.4 | setting=Complete；size_b=109.0；submission_date=2025-04-05 |
| 4 | GPT-4o-2024-05-13 |  | 61.1 | setting=Complete；submission_date=2024-05-13 |
| 5 | Quasar-Alpha |  | 60.6 | setting=Complete；submission_date=2025-04-02 |
| 6 | Gemini-2.0-Flash-Exp |  | 59.9 | setting=Complete；submission_date=2025-02-05 |
| 7 | DeepSeek-Coder-V2-Instruct |  | 59.7 | setting=Complete；size_b=236.0；submission_date=2024-06-17 |
| 8 | DeepSeek-V2-Chat (2024-06-28) |  | 59.4 | setting=Complete；size_b=236.0；submission_date=2024-06-28 |
| 9 | GPT-4.1-Mini-2025-04-14 |  | 59.3 | setting=Complete；submission_date=2025-04-14 |
| 10 | Gemini-Exp-1114 |  | 59.3 | setting=Complete；submission_date=2024-11-14 |
| 11 | Claude-3.5-Haiku-20241022 |  | 59.0 | setting=Complete；submission_date=2024-10-22 |
| 12 | GPT-4o-2024-11-20 |  | 58.9 | setting=Complete；submission_date=2024-11-20 |
| 13 | Claude-3.5-Sonnet-20240620 |  | 58.6 | setting=Complete；submission_date=2024-06-20 |
| 14 | GPT-4-Turbo-2024-04-09 |  | 58.2 | setting=Complete；submission_date=2024-04-09 |
| 15 | Gemini-Exp-1121 |  | 58.1 | setting=Complete；submission_date=2024-11-21 |
| 16 | Qwen2.5-Coder-32B-Instruct |  | 58.0 | setting=Complete；size_b=32.0；submission_date=2024-09-19 |
| 17 | Llama-3.3-70B-Instruct |  | 57.5 | setting=Complete；size_b=70.0；submission_date=2024-12-19 |
| 18 | Gemini-1.5-Pro-API-0514 |  | 57.5 | setting=Complete；submission_date=2024-05-14 |
| 19 | Claude-3.5-Sonnet-20241022 |  | 57.5 | setting=Complete；submission_date=2024-10-22 |
| 20 | GPT-4o-mini-2024-07-18 |  | 57.4 | setting=Complete；submission_date=2024-07-18 |
| 21 | Claude-3-Opus-20240229 |  | 57.4 | setting=Complete；submission_date=2024-02-29 |
| 22 | GPT-4-0613 |  | 57.2 | setting=Complete；submission_date=2024-06-13 |
| 23 | Athene-V2-Chat |  | 56.8 | setting=Complete；size_b=72.0；submission_date=2024-11-14 |
| 24 | Qwen2.5-Coder-14B-Instruct |  | 56.7 | setting=Complete；size_b=14.0；submission_date=2024-09-19 |
| 25 | Athene-V2-Agent |  | 56.1 | setting=Complete；size_b=72.0；submission_date=2024-11-14 |
| 26 | Qwen2.5-72B-Instruct |  | 55.9 | setting=Complete；size_b=72.0；submission_date=2024-09-19 |
| 27 | Hermes-2-Theta-Llama-3-70B |  | 55.6 | setting=Complete；size_b=70.0；submission_date=2024-06-24 |
| 28 | Phi-4 |  | 55.4 | setting=Complete；size_b=14.7；submission_date=2024-12-13 |
| 29 | Gemini-1.5-Flash-API-0514 |  | 55.1 | setting=Complete；submission_date=2024-05-14 |
| 30 | DeepSeek-R1-Distill-Qwen-32B |  | 54.9 | setting=Complete；size_b=32.0；submission_date=2025-01-20 |
| 31 | Llama-3.1-70B-Instruct |  | 54.8 | setting=Complete；size_b=70.0；submission_date=2024-07-23 |
| 32 | Hermes-2-Pro-Llama-3-70B |  | 54.5 | setting=Complete；size_b=70.0；submission_date=2024-06-27 |
| 33 | Llama-3-70B-Instruct |  | 54.5 | setting=Complete；size_b=70.0；submission_date=2024-04-18 |
| 34 | QwQ-32B-Preview |  | 54.4 | setting=Complete；size_b=32.0；submission_date=2024-11-28 |
| 35 | Llama-3-70B-Synthia-v3.5 |  | 54.1 | setting=Complete；size_b=70.0；submission_date=2024-05-27 |
| 36 | Qwen2-72B-Chat |  | 54.0 | setting=Complete；size_b=72.0；submission_date=2024-06-07 |
| 37 | Claude-3-Sonnet-20240229 |  | 53.8 | setting=Complete；submission_date=2024-02-29 |
| 38 | DeepSeek-V2.5-1210 |  | 53.2 | setting=Complete；size_b=236.0；submission_date=2024-12-10 |
| 39 | ReflectionCoder-DS-33B |  | 52.9 | setting=Complete；size_b=33.0；submission_date=2024-05-27 |
| 40 | WhiteRabbitNeo-33B-v1.5 |  | 52.6 | setting=Complete；size_b=33.0；submission_date=2024-02-10 |
| 41 | AutoCoder |  | 52.5 | setting=Complete；size_b=33.0；submission_date=2024-05-23 |
| 42 | Gemma-2-27B-Instruct |  | 52.5 | setting=Complete；size_b=27.0；submission_date=2024-06-19 |
| 43 | Codestral-22B-v0.1 |  | 52.5 | setting=Complete；size_b=22.0；submission_date=2024-05-23 |
| 44 | Qwen2.5-32B-Instruct |  | 52.3 | setting=Complete；size_b=32.0；submission_date=2024-09-19 |
| 45 | Qwen2.5-14B-Instruct |  | 52.2 | setting=Complete；size_b=14.0；submission_date=2024-09-19 |
| 46 | Sky-T1-32B-Flash |  | 51.2 | setting=Complete；size_b=32.0；submission_date=2025-01-12 |
| 47 | DeepSeek-Coder-33B-Instruct |  | 51.1 | setting=Complete；size_b=33.0；submission_date=2023-10-28 |
| 48 | Sky-T1-32B-Preview |  | 51.1 | setting=Complete；size_b=32.0；submission_date=2025-01-12 |
| 49 | OpenCodeInterpreter-DS-33B |  | 51.0 | setting=Complete；size_b=33.0；submission_date=2024-02-22 |
| 50 | OpenCoder-8B-Instruct |  | 50.9 | setting=Complete；size_b=8.0；submission_date=2024-11-09 |
| 51 | GPT-3.5-Turbo-0125 |  | 50.6 | setting=Complete；submission_date=2024-01-25 |
| 52 | Mistral-Small-24B-Instruct-2501 |  | 50.4 | setting=Complete；size_b=24.0；submission_date=2025-01-31 |
| 53 | Mixtral-8x22B-Instruct |  | 50.2 | setting=Complete；size_b=176.0；submission_date=2024-04-17 |
| 54 | Claude-3-Haiku-20240307 |  | 50.1 | setting=Complete；submission_date=2024-03-07 |
| 55 | KwaiCoder-23B-A4B-v1 |  | 49.9 | setting=Complete；size_b=23.0；submission_date=2025-01-25 |
| 56 | DeepSeek-R1-Distill-Llama-70B |  | 49.9 | setting=Complete；size_b=70.0；submission_date=2025-01-20 |
| 57 | CodeLlama-70B-Instruct |  | 49.6 | setting=Complete；size_b=70.0；submission_date=2023-08-25 |
| 58 | DeepCoder-14B-Preview |  | 49.6 | setting=Complete；size_b=14.0；submission_date=2025-04-09 |
| 59 | DeepSeek-V2-Chat |  | 49.0 | setting=Complete；size_b=236.0；submission_date=2024-04-06 |
| 60 | Yi-Coder-9B-Chat |  | 49.0 | setting=Complete；size_b=9.0；submission_date=2024-09-04 |
| 61 | CodeGeex4-All-9B |  | 49.0 | setting=Complete；size_b=9.0；submission_date=2024-07-05 |
| 62 | Qwen2.5-Coder-7B-Instruct |  | 48.8 | setting=Complete；size_b=7.0；submission_date=2024-11-12 |
| 63 | Phi-3-Medium-128K-Instruct |  | 48.7 | setting=Complete；size_b=14.0；submission_date=2024-05-21 |
| 64 | DeepSeek-R1-Distill-Qwen-14B |  | 48.4 | setting=Complete；size_b=14.0；submission_date=2025-01-20 |
| 65 | Llama-3.1-Nemotron-70B-Instruct |  | 48.2 | setting=Complete；size_b=70.0；submission_date=2024-09-25 |
| 66 | ReflectionCoder-DS-6.7B |  | 47.8 | setting=Complete；size_b=6.7；submission_date=2024-05-27 |
| 67 | DeepSeek-Coder-V2-Lite-Instruct |  | 47.6 | setting=Complete；size_b=16.0；submission_date=2024-06-17 |
| 68 | Magicoder-S-DS-6.7B |  | 47.6 | setting=Complete；size_b=6.7；submission_date=2024-12-04 |
| 69 | Phind-CodeLlama-34B-v2 |  | 47.5 | setting=Complete；size_b=34.0；submission_date=2023-08-25 |
| 70 | Athene-70B |  | 47.5 | setting=Complete；size_b=70.0；submission_date=2024-07-20 |
| 71 | Yi-Large |  | 47.2 | setting=Complete；submission_date=2024-05-13 |
| 72 | Artigenz-Coder-DS-6.7B |  | 47.1 | setting=Complete；size_b=6.7；submission_date=2024-04-16 |
| 73 | ReflectionCoder-CL-34B |  | 46.8 | setting=Complete；size_b=34.0；submission_date=2024-05-27 |
| 74 | Qwen2-57B-A14B |  | 46.8 | setting=Complete；size_b=57.0；submission_date=2024-06-07 |
| 75 | Mistral-Small-Instruct-2409 |  | 46.6 | setting=Complete；size_b=22.2；submission_date=2024-09-18 |
| 76 | DeepSeek-Coder-33B-Base |  | 46.6 | setting=Complete；size_b=33.0；submission_date=2023-10-28 |
| 77 | AutoCoder-S-6.7B |  | 46.5 | setting=Complete；size_b=6.7；submission_date=2024-05-23 |
| 78 | Tess-v2.5.2-Qwen2-72B |  | 46.3 | setting=Complete；size_b=72.0；submission_date=2024-07-18 |
| 79 | Phi-3.1-Mini-128K-Instruct |  | 46.2 | setting=Complete；size_b=3.8；submission_date=2024-05-21 |
| 80 | Qwen2.5-7B-Instruct |  | 46.1 | setting=Complete；size_b=7.0；submission_date=2024-09-19 |
| 81 | CodeQwen1.5-7B |  | 45.6 | setting=Complete；size_b=7.0；submission_date=2024-04-16 |
| 82 | Mixtral-8x22B-Base |  | 45.3 | setting=Complete；size_b=176.0；submission_date=2024-04-17 |
| 83 | C4AI-Command-R-08-2024 |  | 45.2 | setting=Complete；size_b=32.3；submission_date=2024-08-30 |
| 84 | StarCoder2-15B-Instruct-v0.1 |  | 45.1 | setting=Complete；size_b=15.0；submission_date=2024-04-30 |
| 85 | OpenCodeInterpreter-DS-6.7B |  | 44.6 | setting=Complete；size_b=6.7；submission_date=2024-02-22 |
| 86 | Nxcode-CQ-7B-Orpo |  | 44.6 | setting=Complete；size_b=7.0；submission_date=2024-04-25 |
| 87 | Codestral-Mamba |  | 44.6 | setting=Complete；size_b=7.0；submission_date=2024-07-16 |
| 88 | Qwen1.5-110B-Chat |  | 44.4 | setting=Complete；size_b=110.0；submission_date=2024-04-26 |
| 89 | Granite-Code-34B-Instruct |  | 44.4 | setting=Complete；size_b=34.0；submission_date=2024-05-06 |
| 90 | CodeLlama-70B-Base |  | 44.0 | setting=Complete；size_b=70.0；submission_date=2023-08-25 |
| 91 | DeepSeek-Coder-6.7B-Instruct |  | 43.8 | setting=Complete；size_b=6.7；submission_date=2023-10-28 |
| 92 | Yi-1.5-34B-Chat |  | 43.8 | setting=Complete；size_b=34.0；submission_date=2024-05-20 |
| 93 | WaveCoder-Ultra-6.7B |  | 43.7 | setting=Complete；size_b=6.7；submission_date=2023-12-26 |
| 94 | CodeQwen1.5-7B-Chat |  | 43.6 | setting=Complete；size_b=7.0；submission_date=2024-04-16 |
| 95 | Llama-3-70B-Base |  | 43.3 | setting=Complete；size_b=70.0；submission_date=2024-04-18 |
| 96 | Llama-4-Scout |  | 43.1 | setting=Complete；size_b=109.0；submission_date=2025-04-05 |
| 97 | Yi-1.5-9B-Chat |  | 42.4 | setting=Complete；size_b=9.0；submission_date=2024-05-20 |
| 98 | Qwen2-7B-Instruct |  | 42.1 | setting=Complete；size_b=7.0；submission_date=2024-06-07 |
| 99 | Granite-Code-20B-Instruct |  | 42.0 | setting=Complete；size_b=20.0；submission_date=2024-05-06 |
| 100 | Qwen1.5-32B-Chat |  | 42.0 | setting=Complete；size_b=32.0；submission_date=2024-04-26 |
| 101 | Command R+ |  | 41.9 | setting=Complete；size_b=104.0；submission_date=2024-04-04 |
| 102 | AutoCoder-QW-7B |  | 41.8 | setting=Complete；size_b=7.0；submission_date=2024-05-23 |
| 103 | DeepSeek-Coder-6.7B-Base |  | 41.8 | setting=Complete；size_b=6.7；submission_date=2023-10-28 |
| 104 | Mistral-Small-2402 |  | 41.3 | setting=Complete；submission_date=2024-02-26 |
| 105 | Gemma-2-9B-Instruct |  | 40.6 | setting=Complete；size_b=9.0；submission_date=2024-06-19 |
| 106 | Phi-3-Mini-128K-Instruct |  | 40.6 | setting=Complete；size_b=3.8；submission_date=2024-05-21 |
| 107 | Llama-3.1-8B-Instruct |  | 40.5 | setting=Complete；size_b=8.0；submission_date=2024-07-23 |
| 108 | ReflectionCoder-CL-7B |  | 40.5 | setting=Complete；size_b=7.0；submission_date=2024-05-27 |
| 109 | Qwen1.5-72B-Chat |  | 40.3 | setting=Complete；size_b=72.0；submission_date=2024-04-26 |
| 110 | Yi-1.5-34B |  | 40.0 | setting=Complete；size_b=34.0；submission_date=2024-05-20 |
| 111 | Granite-Code-8B-Instruct |  | 39.7 | setting=Complete；size_b=8.0；submission_date=2024-05-06 |
| 112 | Phi-3-Small-128K-Instruct |  | 39.4 | setting=Complete；size_b=7.0；submission_date=2024-05-21 |
| 113 | CodeGemma-7B-Instruct |  | 39.3 | setting=Complete；size_b=7.0；submission_date=2024-04-10 |
| 114 | OpenCoder-1.5B-Instruct |  | 38.8 | setting=Complete；size_b=1.5；submission_date=2024-11-09 |
| 115 | Phi-3.5-Mini-Instruct |  | 38.5 | setting=Complete；size_b=3.8；submission_date=2024-08-21 |
| 116 | Granite-Code-34B-Base |  | 38.4 | setting=Complete；size_b=34.0；submission_date=2024-05-06 |
| 117 | StarCoder2-15B |  | 38.4 | setting=Complete；size_b=15.0；submission_date=2024-02-29 |
| 118 | Mistral-Large-2402 |  | 38.3 | setting=Complete；submission_date=2024-02-26 |
| 119 | CodeGemma-7B |  | 38.3 | setting=Complete；size_b=7.0；submission_date=2024-04-10 |
| 120 | CodeLlama-34B-Base |  | 37.1 | setting=Complete；size_b=34.0；submission_date=2023-08-25 |
| 121 | OpenChat-3.6-8B-20240522 |  | 37.1 | setting=Complete；size_b=8.0；submission_date=2024-05-22 |
| 122 | Llama-3-8B-Instruct |  | 36.9 | setting=Complete；size_b=8.0；submission_date=2024-04-18 |
| 123 | Granite-Code-8B-Base |  | 35.7 | setting=Complete；size_b=8.0；submission_date=2024-05-06 |
| 124 | CodeLlama-34B-Instruct |  | 35.6 | setting=Complete；size_b=34.0；submission_date=2023-08-25 |
| 125 | Yi-1.5-9B |  | 35.5 | setting=Complete；size_b=9.0；submission_date=2024-05-20 |
| 126 | Granite-3.0-8B-Instruct |  | 35.4 | setting=Complete；size_b=8.0；submission_date=2024-10-21 |
| 127 | Yi-1.5-6B-Chat |  | 33.9 | setting=Complete；size_b=6.0；submission_date=2024-05-20 |
| 128 | InternLM2.5-7B-Chat |  | 33.1 | setting=Complete；size_b=7.0；submission_date=2024-07-03 |
| 129 | Qwen2.5-Coder-1.5B-Instruct |  | 32.7 | setting=Complete；size_b=1.5；submission_date=2024-11-12 |
| 130 | CodeLlama-13B-Base |  | 32.0 | setting=Complete；size_b=13.0；submission_date=2023-08-25 |
| 131 | CodeLlama-13B-Instruct |  | 31.7 | setting=Complete；size_b=13.0；submission_date=2023-08-25 |
| 132 | Granite-Code-3B-Instruct |  | 31.4 | setting=Complete；size_b=3.0；submission_date=2024-05-06 |
| 133 | DeepSeek-Coder-V2-Lite-Base |  | 30.6 | setting=Complete；size_b=16.0；submission_date=2024-06-17 |
| 134 | OpenCodeInterpreter-DS-1.3B |  | 29.8 | setting=Complete；size_b=1.3；submission_date=2024-02-22 |
| 135 | DeepSeek-Coder-1.3B-Instruct |  | 29.6 | setting=Complete；size_b=1.3；submission_date=2023-10-28 |
| 136 | Llama-3-8B-Base |  | 28.8 | setting=Complete；size_b=8.0；submission_date=2024-04-18 |
| 137 | CodeLlama-7B-Base |  | 28.7 | setting=Complete；size_b=7.0；submission_date=2023-08-25 |
| 138 | Llama-3.2-3B-Instruct |  | 28.3 | setting=Complete；size_b=3.0；submission_date=2024-09-25 |
| 139 | StarCoder2-7B |  | 27.7 | setting=Complete；size_b=7.0；submission_date=2024-02-29 |
| 140 | Yi-1.5-6B |  | 27.5 | setting=Complete；size_b=6.0；submission_date=2024-05-20 |
| 141 | Mistral-7B-Instruct-v0.3 |  | 27.3 | setting=Complete；size_b=7.0；submission_date=2024-05-22 |
| 142 | Qwen2.5-1.5B-Instruct |  | 27.1 | setting=Complete；size_b=1.5；submission_date=2024-09-19 |
| 143 | CodeLlama-7B-Instruct |  | 25.7 | setting=Complete；size_b=7.0；submission_date=2023-08-25 |
| 144 | Granite-Code-20B-Base |  | 25.6 | setting=Complete；size_b=20.0；submission_date=2024-05-06 |
| 145 | DeepSeek-R1-Distill-Qwen-7B |  | 24.9 | setting=Complete；size_b=7.0；submission_date=2025-01-20 |
| 146 | CodeGemma-2B |  | 23.9 | setting=Complete；size_b=2.0；submission_date=2024-04-10 |
| 147 | Mistral-7B-v0.3 |  | 23.5 | setting=Complete；size_b=7.0；submission_date=2024-05-22 |
| 148 | DeepSeek-Coder-1.3B-Base |  | 22.2 | setting=Complete；size_b=1.3；submission_date=2023-10-28 |
| 149 | StarCoder2-3B |  | 21.4 | setting=Complete；size_b=3.0；submission_date=2024-02-29 |
| 150 | Granite-Code-3B-Base |  | 20.0 | setting=Complete；size_b=3.0；submission_date=2024-05-06 |
| 151 | DeepSeek-R1-Distill-Llama-8B |  | 15.3 | setting=Complete；size_b=8.0；submission_date=2025-01-20 |
| 152 | Qwen2.5-0.5B-Instruct |  | 11.3 | setting=Complete；size_b=0.5；submission_date=2024-09-19 |
| 153 | Llama-3.2-1B-Instruct |  | 11.3 | setting=Complete；size_b=1.0；submission_date=2024-09-25 |
| 154 | DeepSeek-R1-Distill-Qwen-1.5B |  | 7.9 | setting=Complete；size_b=1.5；submission_date=2025-01-20 |

## BigCodeBench 代码生成·指令式（Instruct）

- 来源：[BigCodeBench Leaderboard](https://huggingface.co/spaces/bigcode/bigcodebench-leaderboard)
- 指标：solve rate (%) — 任务通过率，越高越好
- 数据日期（as_of）：2025-04-14
- 行数：126
- 说明：数据表 bigcode/bigcodebench-results（config=default, split=train，源表 202 行，其中 instruct 非空 126 行）。按 instruct 列（Instruct 指令式 设定）降序取 Top30。'complete' 与 'instruct' 是两种评测设定，同一模型两个值均保留在 extra。榜上最新提交日期 2025-04-14。**停更警告**：提供该数据的 Space bigcode/bigcodebench-leaderboard 最后更新 2025-02-04，底层 results 表最后一条提交为 2025-04-14，此后无新增，已实质停更（距本次抓取 2026-11-07 约 19 个月）。organization 列源数据未提供，记为 null。

| # | 模型 / Agent | 机构 | 分数 | 备注 |
|---|---|---|---|---|
| 1 | GPT-4o-2024-05-13 |  | 51.1 | setting=Instruct；submission_date=2024-05-13 |
| 2 | DeepSeek-V3 |  | 50.0 | setting=Instruct；size_b=671.0；submission_date=2024-12-26 |
| 3 | Llama-4-Maverick |  | 49.7 | setting=Instruct；size_b=109.0；submission_date=2025-04-05 |
| 4 | Quasar-Alpha |  | 49.6 | setting=Instruct；submission_date=2025-04-02 |
| 5 | Gemini-Exp-1114 |  | 49.2 | setting=Instruct；submission_date=2024-11-14 |
| 6 | Qwen2.5-Coder-32B-Instruct |  | 49.0 | setting=Instruct；size_b=32.0；submission_date=2024-09-19 |
| 7 | DeepSeek-V2-Chat (2024-06-28) |  | 48.9 | setting=Instruct；size_b=236.0；submission_date=2024-06-28 |
| 8 | GPT-4.1-Mini-2025-04-14 |  | 48.9 | setting=Instruct；submission_date=2025-04-14 |
| 9 | DeepSeek-V2.5-1210 |  | 48.6 | setting=Instruct；size_b=236.0；submission_date=2024-12-10 |
| 10 | GPT-4-Turbo-2024-04-09 |  | 48.2 | setting=Instruct；submission_date=2024-04-09 |
| 11 | DeepSeek-Coder-V2-Instruct |  | 48.2 | setting=Instruct；size_b=236.0；submission_date=2024-06-17 |
| 12 | Qwen2.5-Coder-14B-Instruct |  | 48.2 | setting=Instruct；size_b=14.0；submission_date=2024-09-19 |
| 13 | GPT-4o-2024-11-20 |  | 48.0 | setting=Instruct；submission_date=2024-11-20 |
| 14 | Athene-V2-Chat |  | 47.2 | setting=Instruct；size_b=72.0；submission_date=2024-11-14 |
| 15 | Gemini-Exp-1206 |  | 47.0 | setting=Instruct；submission_date=2024-12-06 |
| 16 | Llama-3.3-70B-Instruct |  | 46.9 | setting=Instruct；size_b=70.0；submission_date=2024-12-19 |
| 17 | Claude-3.5-Sonnet-20240620 |  | 46.8 | setting=Instruct；submission_date=2024-06-20 |
| 18 | Athene-V2-Agent |  | 46.2 | setting=Instruct；size_b=72.0；submission_date=2024-11-14 |
| 19 | GPT-4o-mini-2024-07-18 |  | 46.1 | setting=Instruct；submission_date=2024-07-18 |
| 20 | Llama-3.1-70B-Instruct |  | 46.1 | setting=Instruct；size_b=70.0；submission_date=2024-07-23 |
| 21 | Claude-3.5-Haiku-20241022 |  | 46.1 | setting=Instruct；submission_date=2024-10-22 |
| 22 | GPT-4-0613 |  | 46.0 | setting=Instruct；submission_date=2024-06-13 |
| 23 | Gemini-2.0-Flash-Exp |  | 45.9 | setting=Instruct；submission_date=2025-02-05 |
| 24 | Qwen2.5-72B-Instruct |  | 45.8 | setting=Instruct；size_b=72.0；submission_date=2024-09-19 |
| 25 | Hermes-2-Theta-Llama-3-70B |  | 45.6 | setting=Instruct；size_b=70.0；submission_date=2024-06-24 |
| 26 | Claude-3-Opus-20240229 |  | 45.5 | setting=Instruct；submission_date=2024-02-29 |
| 27 | Phi-4 |  | 45.5 | setting=Instruct；size_b=14.7；submission_date=2024-12-13 |
| 28 | Gemini-Exp-1121 |  | 45.4 | setting=Instruct；submission_date=2024-11-21 |
| 29 | Mistral-Small-24B-Instruct-2501 |  | 45.3 | setting=Instruct；size_b=24.0；submission_date=2025-01-31 |
| 30 | Sky-T1-32B-Flash |  | 45.1 | setting=Instruct；size_b=32.0；submission_date=2025-01-12 |
| 31 | Qwen2.5-32B-Instruct |  | 45.0 | setting=Instruct；size_b=32.0；submission_date=2024-09-19 |
| 32 | Sky-T1-32B-Preview |  | 44.9 | setting=Instruct；size_b=32.0；submission_date=2025-01-12 |
| 33 | Claude-3.5-Sonnet-20241022 |  | 44.6 | setting=Instruct；submission_date=2024-10-22 |
| 34 | QwQ-32B-Preview |  | 44.6 | setting=Instruct；size_b=32.0；submission_date=2024-11-28 |
| 35 | DeepSeek-R1-Distill-Qwen-32B |  | 43.9 | setting=Instruct；size_b=32.0；submission_date=2025-01-20 |
| 36 | Gemini-1.5-Pro-API-0514 |  | 43.8 | setting=Instruct；submission_date=2024-05-14 |
| 37 | Llama-3-70B-Instruct |  | 43.6 | setting=Instruct；size_b=70.0；submission_date=2024-04-18 |
| 38 | Gemini-1.5-Flash-API-0514 |  | 43.5 | setting=Instruct；submission_date=2024-05-14 |
| 39 | OpenCoder-8B-Instruct |  | 43.2 | setting=Instruct；size_b=8.0；submission_date=2024-11-09 |
| 40 | Llama-3-70B-Synthia-v3.5 |  | 42.8 | setting=Instruct；size_b=70.0；submission_date=2024-05-27 |
| 41 | Gemma-2-27B-Instruct |  | 42.8 | setting=Instruct；size_b=27.0；submission_date=2024-06-19 |
| 42 | Claude-3-Sonnet-20240229 |  | 42.7 | setting=Instruct；submission_date=2024-02-29 |
| 43 | ReflectionCoder-DS-33B |  | 42.4 | setting=Instruct；size_b=33.0；submission_date=2024-05-27 |
| 44 | DeepSeek-Coder-33B-Instruct |  | 42.0 | setting=Instruct；size_b=33.0；submission_date=2023-10-28 |
| 45 | Codestral-22B-v0.1 |  | 41.8 | setting=Instruct；size_b=22.0；submission_date=2024-05-23 |
| 46 | WhiteRabbitNeo-33B-v1.5 |  | 41.7 | setting=Instruct；size_b=33.0；submission_date=2024-02-10 |
| 47 | AutoCoder |  | 40.7 | setting=Instruct；size_b=33.0；submission_date=2024-05-23 |
| 48 | CodeLlama-70B-Instruct |  | 40.7 | setting=Instruct；size_b=70.0；submission_date=2023-08-25 |
| 49 | Mixtral-8x22B-Instruct |  | 40.6 | setting=Instruct；size_b=176.0；submission_date=2024-04-17 |
| 50 | DeepSeek-V2-Chat |  | 40.4 | setting=Instruct；size_b=236.0；submission_date=2024-04-06 |
| 51 | Qwen2.5-Coder-7B-Instruct |  | 40.4 | setting=Instruct；size_b=7.0；submission_date=2024-11-12 |
| 52 | CodeGeex4-All-9B |  | 40.0 | setting=Instruct；size_b=9.0；submission_date=2024-07-05 |
| 53 | WarriorCoder-6.7B (Reproduced) |  | 39.9 | setting=Instruct；size_b=6.7；submission_date=2025-02-18 |
| 54 | Qwen2.5-14B-Instruct |  | 39.8 | setting=Instruct；size_b=14.0；submission_date=2024-09-19 |
| 55 | CodeQwen1.5-7B-Chat |  | 39.6 | setting=Instruct；size_b=7.0；submission_date=2024-04-16 |
| 56 | Nxcode-CQ-7B-Orpo |  | 39.6 | setting=Instruct；size_b=7.0；submission_date=2024-04-25 |
| 57 | Claude-3-Haiku-20240307 |  | 39.4 | setting=Instruct；submission_date=2024-03-07 |
| 58 | GPT-3.5-Turbo-0125 |  | 39.1 | setting=Instruct；submission_date=2024-01-25 |
| 59 | Llama-3.1-Nemotron-70B-Instruct |  | 38.7 | setting=Instruct；size_b=70.0；submission_date=2024-09-25 |
| 60 | Qwen2-72B-Chat |  | 38.5 | setting=Instruct；size_b=72.0；submission_date=2024-06-07 |
| 61 | Phind-CodeLlama-34B-v2 |  | 38.2 | setting=Instruct；size_b=34.0；submission_date=2023-08-25 |
| 62 | DeepCoder-14B-Preview |  | 38.2 | setting=Instruct；size_b=14.0；submission_date=2025-04-09 |
| 63 | Yi-Coder-9B-Chat |  | 38.1 | setting=Instruct；size_b=9.0；submission_date=2024-09-04 |
| 64 | DeepSeek-R1-Distill-Qwen-14B |  | 38.1 | setting=Instruct；size_b=14.0；submission_date=2025-01-20 |
| 65 | Artigenz-Coder-DS-6.7B |  | 38.0 | setting=Instruct；size_b=6.7；submission_date=2024-04-16 |
| 66 | Yi-Large |  | 37.7 | setting=Instruct；submission_date=2024-05-13 |
| 67 | ReflectionCoder-CL-34B |  | 37.7 | setting=Instruct；size_b=34.0；submission_date=2024-05-27 |
| 68 | Qwen2.5-7B-Instruct |  | 37.6 | setting=Instruct；size_b=7.0；submission_date=2024-09-19 |
| 69 | Phi-3-Medium-128K-Instruct |  | 37.6 | setting=Instruct；size_b=14.0；submission_date=2024-05-21 |
| 70 | StarCoder2-15B-Instruct-v0.1 |  | 37.6 | setting=Instruct；size_b=15.0；submission_date=2024-04-30 |
| 71 | Hermes-2-Pro-Llama-3-70B |  | 37.2 | setting=Instruct；size_b=70.0；submission_date=2024-06-27 |
| 72 | C4AI-Command-R-08-2024 |  | 37.1 | setting=Instruct；size_b=32.3；submission_date=2024-08-30 |
| 73 | OpenCodeInterpreter-DS-6.7B |  | 37.1 | setting=Instruct；size_b=6.7；submission_date=2024-02-22 |
| 74 | Tess-v2.5.2-Qwen2-72B |  | 37.0 | setting=Instruct；size_b=72.0；submission_date=2024-07-18 |
| 75 | DeepSeek-Coder-V2-Lite-Instruct |  | 36.8 | setting=Instruct；size_b=16.0；submission_date=2024-06-17 |
| 76 | ReflectionCoder-DS-6.7B |  | 36.8 | setting=Instruct；size_b=6.7；submission_date=2024-05-27 |
| 77 | Phi-3.1-Mini-128K-Instruct |  | 36.8 | setting=Instruct；size_b=3.8；submission_date=2024-05-21 |
| 78 | Athene-70B |  | 36.8 | setting=Instruct；size_b=70.0；submission_date=2024-07-20 |
| 79 | Magicoder-S-DS-6.7B |  | 36.2 | setting=Instruct；size_b=6.7；submission_date=2024-12-04 |
| 80 | Mistral-Small-Instruct-2409 |  | 36.1 | setting=Instruct；size_b=22.2；submission_date=2024-09-18 |
| 81 | Qwen2-57B-A14B |  | 36.1 | setting=Instruct；size_b=57.0；submission_date=2024-06-07 |
| 82 | Granite-Code-34B-Instruct |  | 36.1 | setting=Instruct；size_b=34.0；submission_date=2024-05-06 |
| 83 | AutoCoder-S-6.7B |  | 36.1 | setting=Instruct；size_b=6.7；submission_date=2024-05-23 |
| 84 | Codestral-Mamba |  | 35.9 | setting=Instruct；size_b=7.0；submission_date=2024-07-16 |
| 85 | DeepSeek-Coder-6.7B-Instruct |  | 35.5 | setting=Instruct；size_b=6.7；submission_date=2023-10-28 |
| 86 | DeepSeek-R1-Distill-Llama-70B |  | 35.3 | setting=Instruct；size_b=70.0；submission_date=2025-01-20 |
| 87 | Qwen1.5-110B-Chat |  | 35.0 | setting=Instruct；size_b=110.0；submission_date=2024-04-26 |
| 88 | OpenCoder-1.5B-Instruct |  | 34.9 | setting=Instruct；size_b=1.5；submission_date=2024-11-09 |
| 89 | Gemma-2-9B-Instruct |  | 34.7 | setting=Instruct；size_b=9.0；submission_date=2024-06-19 |
| 90 | Yi-1.5-9B-Chat |  | 34.5 | setting=Instruct；size_b=9.0；submission_date=2024-05-20 |
| 91 | Granite-Code-20B-Instruct |  | 34.0 | setting=Instruct；size_b=20.0；submission_date=2024-05-06 |
| 92 | Yi-1.5-34B-Chat |  | 33.9 | setting=Instruct；size_b=34.0；submission_date=2024-05-20 |
| 93 | WaveCoder-Ultra-6.7B |  | 33.9 | setting=Instruct；size_b=6.7；submission_date=2023-12-26 |
| 94 | Command R+ |  | 33.8 | setting=Instruct；size_b=104.0；submission_date=2024-04-04 |
| 95 | Qwen1.5-72B-Chat |  | 33.2 | setting=Instruct；size_b=72.0；submission_date=2024-04-26 |
| 96 | Llama-3.1-8B-Instruct |  | 32.8 | setting=Instruct；size_b=8.0；submission_date=2024-07-23 |
| 97 | Phi-3.5-Mini-Instruct |  | 32.8 | setting=Instruct；size_b=3.8；submission_date=2024-08-21 |
| 98 | CodeGemma-7B-Instruct |  | 32.3 | setting=Instruct；size_b=7.0；submission_date=2024-04-10 |
| 99 | Qwen1.5-32B-Chat |  | 32.3 | setting=Instruct；size_b=32.0；submission_date=2024-04-26 |
| 100 | AutoCoder-QW-7B |  | 32.2 | setting=Instruct；size_b=7.0；submission_date=2024-05-23 |
| 101 | Mistral-Small-2402 |  | 32.1 | setting=Instruct；submission_date=2024-02-26 |
| 102 | Llama-3-8B-Instruct |  | 31.9 | setting=Instruct；size_b=8.0；submission_date=2024-04-18 |
| 103 | Phi-3-Small-128K-Instruct |  | 31.1 | setting=Instruct；size_b=7.0；submission_date=2024-05-21 |
| 104 | Mistral-Large-2402 |  | 30.0 | setting=Instruct；submission_date=2024-02-26 |
| 105 | Phi-3-Mini-128K-Instruct |  | 29.6 | setting=Instruct；size_b=3.8；submission_date=2024-05-21 |
| 106 | Granite-3.0-8B-Instruct |  | 29.3 | setting=Instruct；size_b=8.0；submission_date=2024-10-21 |
| 107 | Qwen2-7B-Instruct |  | 29.1 | setting=Instruct；size_b=7.0；submission_date=2024-06-07 |
| 108 | CodeLlama-34B-Instruct |  | 29.0 | setting=Instruct；size_b=34.0；submission_date=2023-08-25 |
| 109 | CodeLlama-13B-Instruct |  | 28.5 | setting=Instruct；size_b=13.0；submission_date=2023-08-25 |
| 110 | ReflectionCoder-CL-7B |  | 28.4 | setting=Instruct；size_b=7.0；submission_date=2024-05-27 |
| 111 | OpenChat-3.6-8B-20240522 |  | 28.1 | setting=Instruct；size_b=8.0；submission_date=2024-05-22 |
| 112 | Qwen2.5-Coder-1.5B-Instruct |  | 27.0 | setting=Instruct；size_b=1.5；submission_date=2024-11-12 |
| 113 | InternLM2.5-7B-Chat |  | 25.8 | setting=Instruct；size_b=7.0；submission_date=2024-07-03 |
| 114 | Yi-1.5-6B-Chat |  | 25.6 | setting=Instruct；size_b=6.0；submission_date=2024-05-20 |
| 115 | OpenCodeInterpreter-DS-1.3B |  | 25.3 | setting=Instruct；size_b=1.3；submission_date=2024-02-22 |
| 116 | Llama-3.2-3B-Instruct |  | 23.4 | setting=Instruct；size_b=3.0；submission_date=2024-09-25 |
| 117 | DeepSeek-Coder-1.3B-Instruct |  | 22.8 | setting=Instruct；size_b=1.3；submission_date=2023-10-28 |
| 118 | CodeLlama-7B-Instruct |  | 21.9 | setting=Instruct；size_b=7.0；submission_date=2023-08-25 |
| 119 | Granite-3.0-2B-Instruct |  | 20.5 | setting=Instruct；size_b=2.0；submission_date=2024-10-21 |
| 120 | Qwen2.5-1.5B-Instruct |  | 20.3 | setting=Instruct；size_b=1.5；submission_date=2024-09-19 |
| 121 | Mistral-7B-Instruct-v0.3 |  | 19.5 | setting=Instruct；size_b=7.0；submission_date=2024-05-22 |
| 122 | DeepSeek-R1-Distill-Qwen-7B |  | 17.5 | setting=Instruct；size_b=7.0；submission_date=2025-01-20 |
| 123 | DeepSeek-R1-Distill-Llama-8B |  | 10.6 | setting=Instruct；size_b=8.0；submission_date=2025-01-20 |
| 124 | Qwen2.5-0.5B-Instruct |  | 8.8 | setting=Instruct；size_b=0.5；submission_date=2024-09-19 |
| 125 | Llama-3.2-1B-Instruct |  | 8.2 | setting=Instruct；size_b=1.0；submission_date=2024-09-25 |
| 126 | DeepSeek-R1-Distill-Qwen-1.5B |  | 7.0 | setting=Instruct；size_b=1.5；submission_date=2025-01-20 |

## BigCodeBench 模型 Elo 总分榜

- 来源：[BigCodeBench Leaderboard (Elo)](https://huggingface.co/datasets/bigcode/bigcodebench-elo)
- 指标：Elo rating（Bradley-Terry 拟合评分；含 95% 置信区间）
- 数据日期（as_of）：2025-02-04
- 行数：111
- 说明：数据表 bigcode/bigcodebench-elo，config=default, split=benchmark_tie（111 行），按 rating 降序取 Top30。score 取源数据 rating_rounded，置信区间放在 extra。**停更警告**：提供该数据的 Space bigcode/bigcodebench-leaderboard 最后更新 2025-02-04，已停更（距本次抓取 2026-11-07 超过 21 个月），榜单不再接收新模型。

| # | 模型 / Agent | 机构 | 分数 | 备注 |
|---|---|---|---|---|
| 1 | DeepSeek-V3-Chat |  | 2802.81 | rating_raw=2802.8063572589163；ci_lower=2676.1794731376053；ci_upper=2932.5130863310915 |
| 2 | GPT-4o-2024-05-13 |  | 2797.45 | rating_raw=2797.448710767752；ci_lower=2675.349276101762；ci_upper=2943.371520060642 |
| 3 | Gemini-Exp-1114 |  | 2588.47 | rating_raw=2588.468691404191；ci_lower=2475.3466165217756；ci_upper=2708.117199822954 |
| 4 | DeepSeek-V2-Chat (2024-06-28) |  | 2555.22 | rating_raw=2555.2245621320753；ci_lower=2443.8890460226517；ci_upper=2674.9569586308253 |
| 5 | Gemini-Exp-1206 |  | 2537.26 | rating_raw=2537.2565325997857；ci_lower=2399.162291586093；ci_upper=2671.8000318033173 |
| 6 | DeepSeek-Coder-V2-Instruct |  | 2535.36 | rating_raw=2535.355122526941；ci_lower=2408.5985287675035；ci_upper=2646.6124615113736 |
| 7 | Qwen2.5-Coder-32B-Instruct |  | 2412.71 | rating_raw=2412.705632244665；ci_lower=2319.1599637748864；ci_upper=2543.814501852526 |
| 8 | GPT-4o-2024-11-20 |  | 2393.56 | rating_raw=2393.559972214529；ci_lower=2307.6745594774534；ci_upper=2488.754875546013 |
| 9 | GPT-4-Turbo-2024-04-09 |  | 2371.96 | rating_raw=2371.9580806018184；ci_lower=2275.108788712345；ci_upper=2470.3480114791773 |
| 10 | Claude-3.5-Sonnet-20240620 |  | 2297.4 | rating_raw=2297.4013663409964；ci_lower=2212.559535948698；ci_upper=2395.6327614133056 |
| 11 | Gemini-2.0-Flash-Exp |  | 2293.59 | rating_raw=2293.5872543655187；ci_lower=2184.267253311602；ci_upper=2417.4526210775743 |
| 12 | Claude-3.5-Haiku-20241022 |  | 2262.74 | rating_raw=2262.7417935540425；ci_lower=2167.337934795985；ci_upper=2359.3114052493975 |
| 13 | Llama-3.3-70B-Instruct |  | 2213.45 | rating_raw=2213.450621266057；ci_lower=2132.012648678862；ci_upper=2299.697168290357 |
| 14 | Athene-V2-Chat |  | 2158.11 | rating_raw=2158.111034464814；ci_lower=2062.9044473061244；ci_upper=2265.4901746156406 |
| 15 | GPT-4o-mini-2024-07-18 |  | 2112.44 | rating_raw=2112.4380152587837；ci_lower=2036.0387209945764；ci_upper=2200.3860775648504 |
| 16 | Codestral-2501 |  | 2081.32 | rating_raw=2081.3152434814383；ci_lower=1997.8963564643977；ci_upper=2167.483318894616 |
| 17 | Athene-V2-Agent |  | 2079.27 | rating_raw=2079.2656568034304；ci_lower=1985.2876382336542；ci_upper=2163.182645050531 |
| 18 | Gemini-Exp-1121 |  | 2060.25 | rating_raw=2060.245589207856；ci_lower=1975.5260898100246；ci_upper=2153.9168138654477 |
| 19 | GPT-4-0613 |  | 2052.2 | rating_raw=2052.1993324912055；ci_lower=1962.1467194281668；ci_upper=2134.0603550210626 |
| 20 | DeepSeek-V2.5-1210 |  | 2036.62 | rating_raw=2036.6243862043825；ci_lower=1898.2761138055212；ci_upper=2158.1117415631015 |
| 21 | Llama-3.1-70B-Instruct |  | 1990.28 | rating_raw=1990.2826536152556；ci_lower=1907.4897757550666；ci_upper=2086.2184035521627 |
| 22 | Claude-3.5-Sonnet-20241022 |  | 1989.34 | rating_raw=1989.3350110592235；ci_lower=1900.6930482927469；ci_upper=2081.1152062405563 |
| 23 | Claude-3-Opus-20240229 |  | 1976.97 | rating_raw=1976.97256215165；ci_lower=1899.1903618092963；ci_upper=2059.607494581301 |
| 24 | Qwen2.5-72B-Instruct |  | 1973.76 | rating_raw=1973.756414892215；ci_lower=1906.1312969680089；ci_upper=2046.4294405820558 |
| 25 | Hermes-2-Theta-Llama-3-70B |  | 1947.66 | rating_raw=1947.6587343711649；ci_lower=1873.161725180139；ci_upper=2031.6659821860312 |
| 26 | Gemini-1.5-Pro-API-0514 |  | 1945.7 | rating_raw=1945.6980939074563；ci_lower=1848.5558746324043；ci_upper=2031.1415601125689 |
| 27 | Phi-4 |  | 1901.92 | rating_raw=1901.9162970828825；ci_lower=1819.1809726279373；ci_upper=1970.5851394882238 |
| 28 | Gemini-1.5-Flash-API-0514 |  | 1776.6 | rating_raw=1776.5979506362403；ci_lower=1706.0351120615062；ci_upper=1851.272721258537 |
| 29 | Llama-3-70B-Instruct |  | 1749.88 | rating_raw=1749.882699752248；ci_lower=1680.9304592223466；ci_upper=1820.8753411505104 |
| 30 | Llama-3-70B-Synthia-v3.5 |  | 1687.38 | rating_raw=1687.383296753435；ci_lower=1608.7498653817704；ci_upper=1761.6472062296841 |
| 31 | Qwen2.5-32B-Instruct |  | 1647.06 | rating_raw=1647.0569399042386；ci_lower=1560.3015725480109；ci_upper=1739.1594788039365 |
| 32 | Claude-3-Sonnet-20240229 |  | 1633.02 | rating_raw=1633.0179833724492；ci_lower=1562.2118622987496；ci_upper=1711.100822877665 |
| 33 | Gemma-2-27B-Instruct |  | 1593.42 | rating_raw=1593.4188842726749；ci_lower=1514.7808763565597；ci_upper=1651.7970978119183 |
| 34 | ReflectionCoder-DS-33B |  | 1590.0 | rating_raw=1590.0037351848168；ci_lower=1520.6439255621092；ci_upper=1656.1596727696278 |
| 35 | WhiteRabbitNeo-33B-v1.5 |  | 1533.43 | rating_raw=1533.4289784890416；ci_lower=1461.1585969171244；ci_upper=1605.1221640988388 |
| 36 | OpenCoder-8B-Instruct |  | 1532.69 | rating_raw=1532.6876484538686；ci_lower=1462.7010447327254；ci_upper=1591.10247501324 |
| 37 | Codestral-22B-v0.1 |  | 1504.62 | rating_raw=1504.6201589446123；ci_lower=1437.2819201862153；ci_upper=1571.83065083508 |
| 38 | AutoCoder |  | 1491.32 | rating_raw=1491.3151930541908；ci_lower=1421.3810401721692；ci_upper=1552.6489834972515 |
| 39 | DeepSeek-Coder-33B-Instruct |  | 1475.32 | rating_raw=1475.3160167471474；ci_lower=1402.5534274686847；ci_upper=1548.8655031831847 |
| 40 | Qwen2-72B-Chat |  | 1403.82 | rating_raw=1403.8152348654326；ci_lower=1303.3211838364232；ci_upper=1498.6590841181023 |
| 41 | Qwen2.5-14B-Instruct |  | 1369.35 | rating_raw=1369.3457859267455；ci_lower=1297.0714415125854；ci_upper=1440.299670159868 |
| 42 | Mixtral-8x22B-Instruct |  | 1369.05 | rating_raw=1369.0528223098995；ci_lower=1309.0455829219106；ci_upper=1435.311752671411 |
| 43 | CodeLlama-70B-Instruct |  | 1353.36 | rating_raw=1353.356579669019；ci_lower=1290.786786724491；ci_upper=1419.1578745308811 |
| 44 | Hermes-2-Pro-Llama-3-70B |  | 1330.5 | rating_raw=1330.4987423366495；ci_lower=1205.705983385655；ci_upper=1452.802172501801 |
| 45 | GPT-3.5-Turbo-0125 |  | 1278.21 | rating_raw=1278.2120706526205；ci_lower=1205.0574088596406；ci_upper=1348.5914399714572 |
| 46 | Qwen2.5-Coder-7B-Instruct |  | 1277.51 | rating_raw=1277.5072394562499；ci_lower=1210.2030237239865；ci_upper=1344.9335906907097 |
| 47 | CodeGeex4-All-9B |  | 1275.21 | rating_raw=1275.2050052525597；ci_lower=1210.1597014343142；ci_upper=1343.658764641924 |
| 48 | DeepSeek-V2-Chat |  | 1274.2 | rating_raw=1274.2019015191236；ci_lower=1216.2541800292659；ci_upper=1339.9788785733265 |
| 49 | Claude-3-Haiku-20240307 |  | 1260.12 | rating_raw=1260.123252462397；ci_lower=1189.2952463197382；ci_upper=1334.7416677366245 |
| 50 | Yi-Coder-9B-Chat |  | 1173.84 | rating_raw=1173.8358409036114；ci_lower=1107.4847307215628；ci_upper=1239.1615984859689 |
| 51 | Llama-3.1-Nemotron-70B-Instruct |  | 1148.0 | rating_raw=1148.0043386990699；ci_lower=1085.4736829313044；ci_upper=1213.5051559962012 |
| 52 | Phind-CodeLlama-34B-v2 |  | 1062.21 | rating_raw=1062.2083593221498；ci_lower=991.8974302345803；ci_upper=1132.0824581293286 |
| 53 | Phi-3-Medium-128K-Instruct |  | 1061.01 | rating_raw=1061.0086226296792；ci_lower=985.7345244147147；ci_upper=1129.8467696345872 |
| 54 | Artigenz-Coder-DS-6.7B |  | 1013.29 | rating_raw=1013.289477782979；ci_lower=933.0542873408892；ci_upper=1088.424871882258 |
| 55 | Yi-Large |  | 1010.01 | rating_raw=1010.014762056629；ci_lower=942.1149469846669；ci_upper=1080.0632465028525 |
| 56 | ReflectionCoder-CL-34B |  | 974.81 | rating_raw=974.8087831883668；ci_lower=905.3538895832858；ci_upper=1042.3993366761715 |
| 57 | ReflectionCoder-DS-6.7B |  | 958.73 | rating_raw=958.7253622463879；ci_lower=883.4489331898955；ci_upper=1035.658799331605 |
| 58 | Nxcode-CQ-7B-Orpo |  | 957.94 | rating_raw=957.938122374976；ci_lower=863.0859467737939；ci_upper=1054.3593780752317 |
| 59 | DeepSeek-Coder-V2-Lite-Instruct |  | 913.8 | rating_raw=913.8040593712378；ci_lower=836.117034902509；ci_upper=983.1317543811035 |
| 60 | Athene-70B |  | 910.1 | rating_raw=910.1049976442998；ci_lower=828.8726295110735；ci_upper=987.3444206896843 |
| 61 | CodeQwen1.5-7B-Chat |  | 887.53 | rating_raw=887.5259145090026；ci_lower=787.4028584783754；ci_upper=993.5533500389145 |
| 62 | Qwen2.5-7B-Instruct |  | 887.4 | rating_raw=887.3973988669743；ci_lower=812.3152194873873；ci_upper=962.7875080936191 |
| 63 | Magicoder-S-DS-6.7B |  | 886.71 | rating_raw=886.7075706015944；ci_lower=819.6459044153286；ci_upper=964.1280901482983 |
| 64 | StarCoder2-15B-Instruct-v0.1 |  | 833.14 | rating_raw=833.1434379614785；ci_lower=762.7493885632139；ci_upper=912.8476750281741 |
| 65 | Tess-v2.5.2-Qwen2-72B |  | 833.11 | rating_raw=833.1069743595943；ci_lower=757.6950074769901；ci_upper=902.2438992715549 |
| 66 | C4AI-Command-R-08-2024 |  | 819.86 | rating_raw=819.8591415211314；ci_lower=747.9134352292565；ci_upper=899.5423247150616 |
| 67 | OpenCodeInterpreter-DS-6.7B |  | 786.65 | rating_raw=786.6534095715854；ci_lower=708.7408436172947；ci_upper=854.8662222212878 |
| 68 | Mistral-Small-Instruct-2409 |  | 785.21 | rating_raw=785.2087454947707；ci_lower=716.0631933324265；ci_upper=847.8713021273355 |
| 69 | Phi-3.1-Mini-128K-Instruct |  | 782.05 | rating_raw=782.0522174368302；ci_lower=710.6128225484113；ci_upper=860.393226175469 |
| 70 | Qwen2-57B-A14B |  | 769.92 | rating_raw=769.9181567784649；ci_lower=702.2405736423361；ci_upper=843.5753168740919 |
| 71 | AutoCoder-S-6.7B |  | 756.69 | rating_raw=756.6928290453559；ci_lower=683.1029709726731；ci_upper=820.04784864388 |
| 72 | Granite-Code-34B-Instruct |  | 607.85 | rating_raw=607.8516090019978；ci_lower=549.9471306569337；ci_upper=667.278991944961 |
| 73 | Codestral-Mamba |  | 606.26 | rating_raw=606.2636235841749；ci_lower=546.6308175363046；ci_upper=668.3170504637808 |
| 74 | Qwen1.5-110B-Chat |  | 549.23 | rating_raw=549.2271556574865；ci_lower=482.89512588036484；ci_upper=610.1992852905794 |
| 75 | DeepSeek-Coder-6.7B-Instruct |  | 536.49 | rating_raw=536.4937344276889；ci_lower=464.08411725136654；ci_upper=612.6321925311433 |
| 76 | Yi-1.5-34B-Chat |  | 441.47 | rating_raw=441.46703292675545；ci_lower=370.5351553045259；ci_upper=519.7127184583766 |
| 77 | Yi-1.5-9B-Chat |  | 431.55 | rating_raw=431.5471187445778；ci_lower=361.61632038843874；ci_upper=497.65531468867385 |
| 78 | WaveCoder-Ultra-6.7B |  | 427.69 | rating_raw=427.68999875363033；ci_lower=357.3324472918775；ci_upper=507.33369709551647 |
| 79 | Granite-Code-20B-Instruct |  | 383.29 | rating_raw=383.28993597241254；ci_lower=315.86719623832965；ci_upper=451.3752957862566 |
| 80 | Gemma-2-9B-Instruct |  | 322.39 | rating_raw=322.38740608057446；ci_lower=240.01848824308627；ci_upper=402.5005937510206 |
| 81 | Command R+ |  | 310.3 | rating_raw=310.30195906771837；ci_lower=238.40347609071333；ci_upper=377.78745482006343 |
| 82 | Qwen1.5-32B-Chat |  | 260.1 | rating_raw=260.09721348751805；ci_lower=186.668314923516；ci_upper=325.05283369322757 |
| 83 | OpenCoder-1.5B-Instruct |  | 247.92 | rating_raw=247.9194803034403；ci_lower=151.65119756710965；ci_upper=341.67150164965943 |
| 84 | AutoCoder-QW-7B |  | 198.17 | rating_raw=198.17189570539796；ci_lower=123.88443938221235；ci_upper=282.27683926730253 |
| 85 | Qwen1.5-72B-Chat |  | 186.49 | rating_raw=186.48767822227893；ci_lower=99.72921043531228；ci_upper=265.91729444430916 |
| 86 | Llama-3.1-8B-Instruct |  | 180.08 | rating_raw=180.08333539528826；ci_lower=109.70163689720818；ci_upper=262.2684933970429 |
| 87 | Mistral-Small-2402 |  | 166.36 | rating_raw=166.3593780644249；ci_lower=94.86214743772628；ci_upper=247.72891794774233 |
| 88 | Qwen2-7B-Instruct |  | 149.32 | rating_raw=149.3204036882383；ci_lower=49.956027689088856；ci_upper=247.74554824581858 |
| 89 | Phi-3.5-Mini-Instruct |  | 106.9 | rating_raw=106.89983202522956；ci_lower=27.951137411816667；ci_upper=189.32349304331066 |
| 90 | CodeGemma-7B-Instruct |  | 92.03 | rating_raw=92.02606008445468；ci_lower=9.772377655313333；ci_upper=167.7164558472909 |
| 91 | Phi-3-Mini-128K-Instruct |  | 90.22 | rating_raw=90.21948911626646；ci_lower=-0.7116365588191271；ci_upper=168.68824883245682 |
| 92 | Phi-3-Small-128K-Instruct |  | 40.77 | rating_raw=40.76911337286714；ci_lower=-38.204067036832576；ci_upper=118.79949510324779 |
| 93 | Mistral-Large-2402 |  | -44.67 | rating_raw=-44.66868528916507；ci_lower=-127.75533483919116；ci_upper=33.456038116427244 |
| 94 | ReflectionCoder-CL-7B |  | -45.58 | rating_raw=-45.58038552097673；ci_lower=-142.57139730027177；ci_upper=46.593764920698 |
| 95 | Llama-3-8B-Instruct |  | -47.39 | rating_raw=-47.3944273461326；ci_lower=-125.09792492679891；ci_upper=37.11939561346875 |
| 96 | Granite-3.0-8B-Instruct |  | -154.74 | rating_raw=-154.73570090395071；ci_lower=-234.1176703014302；ci_upper=-71.14367917385614 |
| 97 | CodeLlama-34B-Instruct |  | -178.3 | rating_raw=-178.2996029673227；ci_lower=-253.54318554141588；ci_upper=-104.36801935491341 |
| 98 | OpenChat-3.6-8B-20240522 |  | -197.94 | rating_raw=-197.94492900454975；ci_lower=-276.86932817927783；ci_upper=-113.46810413071678 |
| 99 | CodeLlama-13B-Instruct |  | -298.95 | rating_raw=-298.94919908516556；ci_lower=-405.741765514444；ci_upper=-201.07442455643374 |
| 100 | Qwen2.5-Coder-1.5B-Instruct |  | -345.04 | rating_raw=-345.0372338141152；ci_lower=-427.2655752081285；ci_upper=-267.7278809921439 |
| 101 | Yi-1.5-6B-Chat |  | -347.3 | rating_raw=-347.3018230551693；ci_lower=-428.6187639868704；ci_upper=-267.8693341854188 |
| 102 | InternLM2.5-7B-Chat |  | -350.44 | rating_raw=-350.43963429937924；ci_lower=-437.5620672781997；ci_upper=-265.56854136422294 |
| 103 | OpenCodeInterpreter-DS-1.3B |  | -469.5 | rating_raw=-469.500224680654；ci_lower=-542.9679830906649；ci_upper=-389.01846598740565 |
| 104 | DeepSeek-Coder-1.3B-Instruct |  | -549.74 | rating_raw=-549.742474462083；ci_lower=-632.2246069845927；ci_upper=-464.46495947208325 |
| 105 | Llama-3.2-3B-Instruct |  | -550.51 | rating_raw=-550.5109556738504；ci_lower=-635.2607236869744；ci_upper=-473.5031388242737 |
| 106 | Granite-3.0-2B-Instruct |  | -624.33 | rating_raw=-624.3279142249384；ci_lower=-752.2319793613708；ci_upper=-475.8664992385515 |
| 107 | CodeLlama-7B-Instruct |  | -710.53 | rating_raw=-710.5314722180178；ci_lower=-825.5486084412015；ci_upper=-597.9516219053701 |
| 108 | Mistral-7B-Instruct-v0.3 |  | -741.35 | rating_raw=-741.3451620136884；ci_lower=-845.2768371657841；ci_upper=-656.52540367157 |
| 109 | Qwen2.5-1.5B-Instruct |  | -743.74 | rating_raw=-743.7375564442102；ci_lower=-849.7304877140588；ci_upper=-657.7795753701757 |
| 110 | Llama-3.2-1B-Instruct |  | -961.02 | rating_raw=-961.0240969326303；ci_lower=-1067.1409397984664；ci_upper=-834.1878084864074 |
| 111 | Qwen2.5-0.5B-Instruct |  | -965.85 | rating_raw=-965.8485550020227；ci_lower=-1060.7038502914777；ci_upper=-842.2809160393282 |

## BigCode 模型榜（HumanEval + MultiPL-E 多语言）

- 来源：[Big Code Models Leaderboard](https://huggingface.co/spaces/bigcode/bigcode-models-leaderboard)
- 指标：Win Rate (%) — 相对基线模型的胜率，越高越好
- 数据日期（as_of）：2024-11-11
- 行数：60
- 说明：数据取自 Space 仓库内静态文件 data/code_eval_board.csv（共 60 个模型），按 Win Rate 降序取 Top30；Average score 及各语言分数放 extra。评分影像：仅覆盖开放权重代码模型，且以 HumanEval/MultiPL-E 为口径。**停更警告**：Space 最后更新 2024-11-11，已停更（距本次抓取 2026-11-07 约 24 个月）；榜上最新模型为 2024 年的 Qwen2.5-Coder 系列。organization 列源数据未提供，记为 null（可从 model_url 的 owner 推断）。

| # | 模型 / Agent | 机构 | 分数 | 备注 |
|---|---|---|---|---|
| 1 | Qwen2.5-Coder-32B-Instruct |  | 59.17 | average_score=63.38；size_b=32.0；seq_length=32768.0 |
| 2 | Qwen2.5-Coder-32B |  | 56.67 | average_score=55.07；size_b=32.0；seq_length=32768.0 |
| 3 | OpenCodeInterpreter-DS-33B |  | 56.25 | average_score=53.32；size_b=33.0；seq_length=16384.0 |
| 4 | Nxcode-CQ-7B-orpo |  | 55.92 | average_score=55.24；size_b=7.0；seq_length=65536.0 |
| 5 | CodeQwen1.5-7B-Chat |  | 55.67 | average_score=54.95；size_b=7.0；seq_length=65536.0 |
| 6 | CodeFuse-DeepSeek-33b |  | 54.67 | average_score=51.69；size_b=33.0；seq_length=16384.0 |
| 7 | DeepSeek-Coder-33b-instruct |  | 52.25 | average_score=49.99；size_b=33.0；seq_length=16384.0 |
| 8 | Artigenz-Coder-DS-6.7B |  | 51.67 | average_score=48.19；size_b=6.7；seq_length=16384.0 |
| 9 | DeepSeek-Coder-7b-instruct |  | 50.58 | average_score=48.17；size_b=6.7；seq_length=16384.0 |
| 10 | OpenCodeInterpreter-DS-6.7B |  | 49.75 | average_score=47.14；size_b=6.7；seq_length=16384.0 |
| 11 | Phind-CodeLlama-34B-v2 |  | 49.42 | average_score=48.7；size_b=34.0；seq_length=16384.0 |
| 12 | Phind-CodeLlama-34B-v1 |  | 48.15 | average_score=46.9；size_b=34.0；seq_length=16384.0 |
| 13 | Phind-CodeLlama-34B-Python-v1 |  | 46.65 | average_score=45.25；size_b=34.0；seq_length=16384.0 |
| 14 | CodeQwen1.5-7B |  | 45.17 | average_score=40.47；size_b=7.0；seq_length=65536.0 |
| 15 | CodeLlama-70b-Instruct |  | 43.58 | average_score=42.64；size_b=70.0；seq_length=2048.0 |
| 16 | WizardCoder-Python-34B-V1.0 |  | 43.58 | average_score=41.95；size_b=34.0；seq_length=16384.0 |
| 17 | CodeLlama-70b |  | 43.21 | average_score=39.93；size_b=70.0；seq_length=16384.0 |
| 18 | DeepSeek-Coder-33b-base |  | 42.75 | average_score=38.07；size_b=33.0；seq_length=16384.0 |
| 19 | CodeLlama-70b-Python |  | 42.33 | average_score=39.61；size_b=70.0；seq_length=2048.0 |
| 20 | StarCoder2-15B |  | 39.92 | average_score=34.85；size_b=15.0；seq_length=16384.0 |
| 21 | CodeLlama-34b-Instruct |  | 38.65 | average_score=35.09；size_b=34.0；seq_length=16384.0 |
| 22 | WizardCoder-Python-13B-V1.0 |  | 38.35 | average_score=35.94；size_b=13.0；seq_length=16384.0 |
| 23 | DeepSeek-Coder-7b-base |  | 38.33 | average_score=33.54；size_b=6.7；seq_length=16384.0 |
| 24 | CodeLlama-34b |  | 37.81 | average_score=33.89；size_b=34.0；seq_length=16384.0 |
| 25 | CodeLlama-34b-Python |  | 36.96 | average_score=33.87；size_b=34.0；seq_length=16384.0 |
| 26 | WizardCoder-15B-V1.0 |  | 35.31 | average_score=32.07；size_b=15.0；seq_length=8192.0 |
| 27 | CodeLlama-13b-Instruct |  | 34.35 | average_score=31.29；size_b=13.0；seq_length=16384.0 |
| 28 | CodeGemma-7B |  | 33.83 | average_score=30.6；size_b=7.0；seq_length=8192.0 |
| 29 | CodeLlama-13b |  | 32.27 | average_score=28.35；size_b=13.0；seq_length=16384.0 |
| 30 | CodeLlama-13b-Python |  | 30.19 | average_score=28.67；size_b=13.0；seq_length=16384.0 |
| 31 | CodeLlama-7b-Instruct |  | 28.46 | average_score=26.45；size_b=7.0；seq_length=16384.0 |
| 32 | StarCoder2-7B |  | 28.25 | average_score=26.1；size_b=7.0；seq_length=16384.0 |
| 33 | CodeGemma-7B-it |  | 27.0 | average_score=27.76；size_b=7.0；seq_length=8192.0 |
| 34 | CodeShell-7B |  | 26.92 | average_score=24.74；size_b=7.0；seq_length=8194.0 |
| 35 | CodeLlama-7b |  | 26.85 | average_score=24.36；size_b=7.0；seq_length=16384.0 |
| 36 | OctoCoder-15B |  | 25.31 | average_score=24.01；size_b=15.0；seq_length=8192.0 |
| 37 | CodeLlama-7b-Python |  | 25.08 | average_score=23.5；size_b=7.0；seq_length=16384.0 |
| 38 | StarCoder-15B |  | 24.65 | average_score=22.74；size_b=15.0；seq_length=8192.0 |
| 39 | Falcon-180B |  | 24.2 | average_score=24.08；size_b=180.0；seq_length=2048.0 |
| 40 | StarCoderBase-15B |  | 24.0 | average_score=22.4；size_b=15.0；seq_length=8192.0 |
| 41 | StarCoder2-3B |  | 22.75 | average_score=23.43；size_b=3.0；seq_length=16384.0 |
| 42 | CodeGeex2-6B |  | 20.65 | average_score=21.23；size_b=6.0；seq_length=8192.0 |
| 43 | StarCoderBase-7B |  | 20.15 | average_score=20.17；size_b=7.0；seq_length=8192.0 |
| 44 | OctoGeeX-7B |  | 19.88 | average_score=20.79；size_b=7.0；seq_length=8192.0 |
| 45 | WizardCoder-3B-V1.0 |  | 18.65 | average_score=20.15；size_b=3.0；seq_length=8192.0 |
| 46 | CodeGen25-7B-multi |  | 18.19 | average_score=20.04；size_b=7.0；seq_length=2048.0 |
| 47 | CodeGemma-2B |  | 17.5 | average_score=18.95；size_b=2.0；seq_length=8192.0 |
| 48 | Refact-1.6B |  | 17.23 | average_score=17.86；size_b=1.6；seq_length=4096.0 |
| 49 | Stable-code-3b |  | 16.17 | average_score=19.06；size_b=3.0；seq_length=16384.0 |
| 50 | DeepSeek-Coder-1b-base |  | 16.0 | average_score=19.46；size_b=1.0；seq_length=16384.0 |
| 51 | StarCoderBase-3B |  | 13.88 | average_score=15.29；size_b=3.0；seq_length=8192.0 |
| 52 | WizardCoder-1B-V1.0 |  | 12.42 | average_score=13.89；size_b=1.1；seq_length=8192.0 |
| 53 | Replit-2.7B |  | 10.46 | average_score=11.62；size_b=2.7；seq_length=2048.0 |
| 54 | CodeGen25-7B-mono |  | 10.08 | average_score=12.1；size_b=7.0；seq_length=2048.0 |
| 55 | StarCoderBase-1.1B |  | 10.04 | average_score=9.81；size_b=1.1；seq_length=8192.0 |
| 56 | CodeGen-16B-Multi |  | 8.92 | average_score=9.89；size_b=16.0；seq_length=2048.0 |
| 57 | StableCode-3B-alpha |  | 7.88 | average_score=8.1；size_b=3.0；seq_length=16384.0 |
| 58 | DeciCoder-1B |  | 7.65 | average_score=5.86；size_b=1.0；seq_length=2048.0 |
| 59 | Phi-1 |  | 6.92 | average_score=12.15；size_b=1.0；seq_length=2048.0 |
| 60 | SantaCoder-1.1B |  | 6.27 | average_score=4.92；size_b=1.1；seq_length=2048.0 |

## Terminal-Bench 2.0（终端 Agent 任务解决率）

- 来源：[Red Hat Coding Agent Leaderboard](https://huggingface.co/spaces/red-hat-emerging-technologies/coding-agent-leaderboard)
- 指标：score (0-1) — Terminal-Bench 2.0 任务解决率（89 个任务）
- 数据日期（as_of）：2026-11-03
- 行数：2
- 说明：来源为 Red Hat Coding Agent Leaderboard 的 results.csv，其中 'Terminal Bench 2.0' 分组直接评测 terminal-bench/terminal-bench-2（89 tasks）。**注意**：原候选来源 harborframework/terminal-bench-2-leaderboard 取数失败（见 failed_sources），此为独立的第三方实测榜，**不是同一个榜单**，请勿与 tbench.ai 官方榜互相印证。**本表仅 2 条公开记录**：该榜当前只对 Qwen3.6-35B-A3B-NVFP4 一个模型跑了 Terminal-Bench 2.0，且分别在 OpenCode 与 Pi 两个 harness 下各一条；并非取数遗漏或分页截断（源 CSV 该分组实际就只有 2 行，已核验）。因此本表**不足以代表终端 Agent 的完整排名**。 榜单以其自身 metrics.score 降序排名（榜单未给 rank 字段，由本脚本按分数降序编号）。同一模型在不同 harness（Claude Code / OpenCode / Pi / OpenClaw / Codex / Qwen Code）下成绩不同，故按 (benchmark, harness, model) 三元组并列展示，harness 记录在 extra。**行数已核验非漏取**：results.csv 共 96 条数据行，按 benchmark.name 分组计数为 {'SWE-Bench Pro -- Ansible': 30, 'SWE-Bench Verified': 30, 'RH SWE-Bench': 11, 'ITBench AA': 10, 'Shellbench': 7, 'RH SWE-Bench v1.1': 6, 'Terminal Bench 2.0': 2}；本表对应分组共 2 条，已全量收录。

| # | 模型 / Agent | 机构 | 分数 | 备注 |
|---|---|---|---|---|
| 1 | Qwen3.6-35B-A3B-NVFP4 |  | 0.36 | harness=Pi；benchmark=Terminal Bench 2.0；n_tasks=89.0 |
| 2 | Qwen3.6-35B-A3B-NVFP4 |  | 0.303 | harness=OpenCode；benchmark=Terminal Bench 2.0；n_tasks=89.0 |

## SWE-Bench Verified（真实 GitHub issue 修复，第三方 harness 实测）

- 来源：[Red Hat Coding Agent Leaderboard](https://huggingface.co/spaces/red-hat-emerging-technologies/coding-agent-leaderboard)
- 指标：score (0-1) — SWE-Bench Verified 解决率（500 个任务）
- 数据日期（as_of）：2026-11-03
- 行数：30
- 说明：来源为 Red Hat Coding Agent Leaderboard 的 results.csv 中 'SWE-Bench Verified' 分组（benchmark repo = SWE-bench/SWE-bench_Verified，500 tasks）。这是第三方 harness 复现榜，与 nvidia/official 榜口径可能不同，请勿直接与官方 SWE-bench 榜数值比较。 榜单以其自身 metrics.score 降序排名（榜单未给 rank 字段，由本脚本按分数降序编号）。同一模型在不同 harness（Claude Code / OpenCode / Pi / OpenClaw / Codex / Qwen Code）下成绩不同，故按 (benchmark, harness, model) 三元组并列展示，harness 记录在 extra。**行数已核验非漏取**：results.csv 共 96 条数据行，按 benchmark.name 分组计数为 {'SWE-Bench Pro -- Ansible': 30, 'SWE-Bench Verified': 30, 'RH SWE-Bench': 11, 'ITBench AA': 10, 'Shellbench': 7, 'RH SWE-Bench v1.1': 6, 'Terminal Bench 2.0': 2}；本表对应分组共 30 条，已全量收录。

| # | 模型 / Agent | 机构 | 分数 | 备注 |
|---|---|---|---|---|
| 1 | Qwen3.8-27B |  | 0.94 | harness=OpenCode；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 2 | Qwen3.8-27B-FP8 |  | 0.936 | harness=OpenCode；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 3 | Opus 4.8 |  | 0.868 | harness=Claude Code；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 4 | Qwen3.8-27B |  | 0.868 | harness=Claude Code；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 5 | Opus 4.8 |  | 0.834 | harness=OpenCode；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 6 | Qwen3.8-27B-FP8 |  | 0.822 | harness=Claude Code；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 7 | GPT 5.5 - high |  | 0.798 | harness=Codex；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 8 | Sonnet 4.6 |  | 0.796 | harness=Claude Code；benchmark=SWE-Bench Verified |
| 9 | Qwen3.6-27B-FP8 |  | 0.694 | harness=Pi；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 10 | Qwen3.6-27B-FP8 |  | 0.694 | harness=Claude Code；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 11 | Qwen3.8-27B-FP8 |  | 0.66 | harness=Pi；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 12 | Qwen3.6-35B-A3B-NVFP4 |  | 0.65 | harness=Pi；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 13 | Qwen3.6-27B-FP8 |  | 0.642 | harness=OpenCode；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 14 | Qwen3.6-35B-A3B-NVFP4 |  | 0.638 | harness=Qwen Code；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 15 | Qwen3.6-35B-A3B-NVFP4 |  | 0.632 | harness=Claude Code；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 16 | Qwen3.8-27B |  | 0.632 | harness=Pi；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 17 | Gemma4-31B-FP8 |  | 0.612 | harness=Claude Code；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 18 | Gemma4-31B-FP8 |  | 0.606 | harness=OpenCode；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 19 | Qwen3.6-35B-A3B-NVFP4 |  | 0.588 | harness=OpenClaw；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 20 | Gemma4-31B-FP8 |  | 0.574 | harness=Pi；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 21 | Qwen3.6-35B-A3B-NVFP4 |  | 0.548 | harness=OpenCode；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 22 | Nemotron-3-Super-120B-NVFP4 |  | 0.498 | harness=Pi；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 23 | Nemotron-3-Super-120B-NVFP4 |  | 0.472 | harness=Claude Code；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 24 | Nemotron-3-Super-120B-NVFP4 |  | 0.41 | harness=OpenCode；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 25 | GPT-OSS-120B |  | 0.376 | harness=Claude Code；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 26 | GPT-OSS-120B |  | 0.326 | harness=OpenCode；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 27 | Mistral-Small-4-119B-2603-NVFP4 |  | 0.318 | harness=OpenCode；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 28 | GPT-OSS-120B |  | 0.234 | harness=Pi；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 29 | Mistral-Small-4-119B-2603-NVFP4 |  | 0.232 | harness=Pi；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 30 | Mistral-Small-4-119B-2603-NVFP4 |  | 0.118 | harness=Claude Code；benchmark=SWE-Bench Verified；n_tasks=500.0 |

## SWE-Bench Pro — Ansible 子集（长上下文真实工程任务）

- 来源：[Red Hat Coding Agent Leaderboard](https://huggingface.co/spaces/red-hat-emerging-technologies/coding-agent-leaderboard)
- 指标：score (0-1) — SWE-Bench Pro (Ansible, 96 tasks) 解决率
- 数据日期（as_of）：2026-11-03
- 行数：30
- 说明：来源为 Red Hat Coding Agent Leaderboard 的 results.csv 中 'SWE-Bench Pro -- Ansible' 分组（ScaleAI/SWE-bench_Pro 的 Ansible 子集，96 tasks）。 榜单以其自身 metrics.score 降序排名（榜单未给 rank 字段，由本脚本按分数降序编号）。同一模型在不同 harness（Claude Code / OpenCode / Pi / OpenClaw / Codex / Qwen Code）下成绩不同，故按 (benchmark, harness, model) 三元组并列展示，harness 记录在 extra。**行数已核验非漏取**：results.csv 共 96 条数据行，按 benchmark.name 分组计数为 {'SWE-Bench Pro -- Ansible': 30, 'SWE-Bench Verified': 30, 'RH SWE-Bench': 11, 'ITBench AA': 10, 'Shellbench': 7, 'RH SWE-Bench v1.1': 6, 'Terminal Bench 2.0': 2}；本表对应分组共 30 条，已全量收录。

| # | 模型 / Agent | 机构 | 分数 | 备注 |
|---|---|---|---|---|
| 1 | Qwen3.8-27B |  | 0.896 | harness=OpenCode；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 2 | Qwen3.8-27B-FP8 |  | 0.875 | harness=OpenCode；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 3 | Qwen3.8-27B |  | 0.865 | harness=Claude Code；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 4 | Qwen3.8-27B-FP8 |  | 0.823 | harness=Claude Code；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 5 | Opus 4.8 |  | 0.781 | harness=OpenCode；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 6 | Qwen3.8-27B-FP8 |  | 0.76 | harness=Pi；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 7 | Qwen3.8-27B |  | 0.708 | harness=Pi；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 8 | Opus 4.8 |  | 0.698 | harness=Claude Code；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 9 | GPT 5.5 - high |  | 0.604 | harness=Codex；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 10 | Qwen3.6-27B-FP8 |  | 0.573 | harness=OpenCode；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 11 | Qwen3.6-27B-FP8 |  | 0.521 | harness=Claude Code；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 12 | Sonnet 4.6 |  | 0.5 | harness=Claude Code；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 13 | Qwen3.6-27B-FP8 |  | 0.49 | harness=Pi；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 14 | Qwen3.6-35B-A3B-NVFP4 |  | 0.479 | harness=Pi；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 15 | Gemma4-31B-FP8 |  | 0.469 | harness=Pi；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 16 | Qwen3.6-35B-A3B-NVFP4 |  | 0.458 | harness=Claude Code；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 17 | Qwen3.6-35B-A3B-NVFP4 |  | 0.438 | harness=Qwen Code；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 18 | Nemotron-3-Super-120B-NVFP4 |  | 0.432 | harness=Claude Code；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 19 | Gemma4-31B-FP8 |  | 0.417 | harness=Claude Code；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 20 | Gemma4-31B-FP8 |  | 0.417 | harness=OpenCode；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 21 | Qwen3.6-35B-A3B-NVFP4 |  | 0.406 | harness=OpenClaw；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 22 | Mistral-Small-4-119B-2603-NVFP4 |  | 0.385 | harness=OpenCode；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 23 | GPT-OSS-120B |  | 0.375 | harness=Claude Code；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 24 | Nemotron-3-Super-120B-NVFP4 |  | 0.375 | harness=Pi；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 25 | Qwen3.6-35B-A3B-NVFP4 |  | 0.375 | harness=OpenCode；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 26 | Mistral-Small-4-119B-2603-NVFP4 |  | 0.333 | harness=Pi；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 27 | GPT-OSS-120B |  | 0.333 | harness=OpenCode；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 28 | Nemotron-3-Super-120B-NVFP4 |  | 0.323 | harness=OpenCode；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 29 | GPT-OSS-120B |  | 0.292 | harness=Pi；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 30 | Mistral-Small-4-119B-2603-NVFP4 |  | 0.26 | harness=Claude Code；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |

## CWE-bench v2（安全漏洞修复，公开 100 题）

- 来源：[CWE-bench Leaderboard](https://huggingface.co/spaces/collinear-ai/cwe-bench-leaderboard)
- 指标：pass@1 (%) — 单次尝试修复率（pass@4 见 extra）
- 数据日期（as_of）：2026-11-12
- 行数：13
- 说明：来源为静态 Space 仓库内 results.json（benchmark=CWE-bench v2 (public 100)，tasks=100，rollouts_per_task=4，updated=2026-11-12）。**该榜上就只有 13 个模型**（results.json 的 models 数组共 13 项，已逐条核对，非分页遗漏），不足 30 个，故为全量收录；rank 由本脚本按 pass1 降序编号（源数据未给 rank 字段）。**命名提示**：这是『用大模型修复 CWE 安全漏洞』的评测，属于 AI 安全/代码安全能力，不是通用代码生成能力，引用时请勿与 SWE-bench/代码生成榜混为一谈。organization 源数据未提供，记为 null。

| # | 模型 / Agent | 机构 | 分数 | 备注 |
|---|---|---|---|---|
| 1 | Claude Fable 5.2 |  | 78.5 | pass4=87.0；cost_usd=7.73；rollouts=400 |
| 2 | Gemini 4 Hydrogen |  | 69.5 | pass4=82.0；cost_usd=2.72；rollouts=400 |
| 3 | Gemini 4 Argon |  | 67.75 | pass4=81.0；cost_usd=3.92；rollouts=400 |
| 4 | Claude Opus 5.5 |  | 67.25 | pass4=78.0；cost_usd=1.83；rollouts=400 |
| 5 | Muse Wonder |  | 64.75 | pass4=79.0；cost_usd=2.54；rollouts=400 |
| 6 | GPT-6 Astra |  | 63.75 | pass4=70.0；cost_usd=3.86；rollouts=400 |
| 7 | DeepSeek V4.1 Flash (1017) |  | 57.0 | pass4=72.0；cost_usd=0.04；rollouts=400 |
| 8 | Grok 4.7 |  | 55.5 | pass4=74.0；cost_usd=2.86；rollouts=400 |
| 9 | Hy4 Preview |  | 52.0 | pass4=68.0；cost_usd=0.42；rollouts=400 |
| 10 | Mistral Large 4 |  | 46.25 | pass4=59.0；cost_usd=0.36；rollouts=400 |
| 11 | Qwen 3.8 Max (0902) |  | 45.0 | pass4=62.0；cost_usd=2.05；rollouts=400 |
| 12 | GLM 5.3 |  | 44.0 | pass4=65.0；cost_usd=0.6；rollouts=400 |
| 13 | Kimi K3.1 Pro |  | 41.5 | pass4=63.0；cost_usd=0.92；rollouts=400 |

## 候选来源核实结果

| 候选来源 | 类型 | 结果 |
|---|---|---|
| `nebius/SWE-rebench-leaderboard` | HF dataset | ❌ 失败（详见下表） |
| `SWE-Arena/leaderboard_data` | HF dataset（JSON 仓库） | ✅ 收录 2 表（Agent / Model 竞技场） |
| `harborframework/terminal-bench-2-leaderboard` | HF dataset | ❌ 失败（详见下表） |
| `bigcode/bigcodebench-leaderboard` | Space（Gradio） | ⚠️ 改由配套 dataset 取数，收录 3 表；已停更 |
| `bigcode/bigcode-models-leaderboard` | Space（Gradio） | ✅ 收录 1 表（读仓库内静态 CSV）；已停更 |
| `collinear-ai/cwe-bench-leaderboard` | 静态 Space | ✅ 收录 1 表（读 results.json） |
| `harborframework/terminal-bench-science[-lfs]` | HF dataset | ❌ 仅有评测题目，无模型分数榜 |
| `red-hat-emerging-technologies/coding-agent-leaderboard` | Space（HF 自主发现） | ✅ 收录 3 表（含 Terminal-Bench 2.0 / SWE-Bench Verified / SWE-Bench Pro） |
| LiveCodeBench 类榜单 | HF | ❌ 未在 HF 上发现发布分数的官方榜（只有评测题目数据集），故**不写入结果** |
| finals-bench | HF | ❌ 未发现可用榜单，故**不写入结果** |

## 取数失败的来源

| 来源 | URL | 原因 |
|---|---|---|
| SWE-rebench Leaderboard (HF dataset) | https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard | 该 HF dataset 只包含评测任务本身（instance_id/problem_statement/patch/FAIL_TO_PASS），不含模型 resolved rate 排名；README 指向 https://swe-rebench.com/leaderboard 的网站榜单，HF 上无对应的分数数据集。故不使用，也不以任何其他榜单冒充。 |
| Terminal-Bench 2.0 Leaderboard (HF dataset) | https://huggingface.co/datasets/harborframework/terminal-bench-2-leaderboard | 该 dataset 只有 submissions/ 目录（原始 job 结果与 metadata.yaml），HF 上无聚合榜单文件；且 datasets-server 未为其建视图（HTTP 501）。README 顶部标注『SUBMISSIONS CLOSED』，新提交流程未公布。因此 Terminal-Bench 2.0 的模型得分改用下方红帽编码 Agent 榜中已实测发布的 Terminal Bench 2.0 条目（不同来源，已在表中单独标注），不混充。 |
