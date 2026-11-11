# 大模型能力分类排行榜（Top 30）· HF + LLM Stats 双数据源

> 汇总生成时间：**2026-11-11 17:15（UTC+8）**　|　共 **285** 张榜单、**7537** 条模型条目

## 说明（必读）

1. **数据来自两个独立数据源**：① Hugging Face 站内的官方/权威榜单（Space 或配套 dataset，第〇～五章）；② LLM Stats（https://llm-stats.com，第六章，经 MCP/Stats API 获取）。两源口径独立，可互相交叉验证（见「双源对照」章节）。
2. **排名一律采用榜单自身的 rank/行序**，未按分数自行重排；不同榜单之间**不可横向比较**（指标口径、评测集、时间点都不同）。
3. 分数列保留榜单原始数值（未做单位换算）；`—` 表示来源未提供该字段。
4. 每类榜单取前 30 名；**原始榜单不足 30 个模型的**，全量收录并在该表「口径/说明」中写明实际数量。
5. 部分榜单已停更（HF 上仍可访问但不再更新），其「数据日期」即为最后更新日，请谨慎引用。

## 数据源总览

| 来源 | 表数 | 条目数 | 数据日期 | 链接 |
|---|---:|---:|---|---|
| LMArena Leaderboard | 144 | 4212 | 2025-01-24 ~ 2026-11-06 | https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset |
| LLM Stats（单基准实测） | 40 | 1133 | 2026-11-11 | https://llm-stats.com/benchmarks |
| LLM Stats（TrueSkill 跨基准综合） | 30 | 870 | 2026-11-11 | https://llm-stats.com/leaderboards |
| Red Hat Coding Agent Leaderboard | 3 | 62 | 2026-11-03 | https://huggingface.co/spaces/red-hat-emerging-technologies/coding-agent-leaderboard |
| BigCodeBench Leaderboard | 2 | 60 | 2025-04-14 | https://huggingface.co/spaces/bigcode/bigcodebench-leaderboard |
| MTEB / MMTEB Leaderboard | 2 | 60 | 2026-11-07 | https://huggingface.co/datasets/mteb/results |
| OpenVLM Leaderboard (OpenCompass / VLMEvalKit) | 1 | 30 | 2025/04/16 | https://huggingface.co/spaces/opencompass/open_vlm_leaderboard |
| Open ASR Leaderboard | 1 | 30 | 2026-11-06 | https://huggingface.co/spaces/hf-audio/open_asr_leaderboard |
| Open ASR Leaderboard (Multilingual) | 1 | 30 | 2026-11-06 | https://huggingface.co/spaces/hf-audio/open_asr_leaderboard |
| Open TTS Leaderboard | 1 | 30 | 2026-11-03 | https://huggingface.co/spaces/hf-audio/open_tts_leaderboard |
| BigCodeBench Leaderboard (Elo) | 1 | 30 | 2025-02-04 | https://huggingface.co/datasets/bigcode/bigcodebench-elo |
| Big Code Models Leaderboard | 1 | 30 | 2024-11-11 | https://huggingface.co/spaces/bigcode/bigcode-models-leaderboard |
| TabArena Leaderboard | 1 | 30 | 2026-11-06 | https://huggingface.co/spaces/TabArena/leaderboard |
| OpenNLI Leaderboard | 1 | 30 | 2026-11-06 | https://huggingface.co/spaces/dleemiller/open-nli-leaderboard |
| VBench Leaderboard | 1 | 30 | 2026-10-19 | https://huggingface.co/spaces/Vchitect/VBench_Leaderboard |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 30 | 2026-11-08 | https://huggingface.co/datasets/Idavidrein/gpqa |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 30 | 2026-11-08 | https://huggingface.co/datasets/MathArena/aime_2026 |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 30 | 2026-11-08 | https://huggingface.co/datasets/SWE-bench/SWE-bench_Multilingual |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 30 | 2026-11-08 | https://huggingface.co/datasets/SWE-bench/SWE-bench_Verified |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 30 | 2026-11-08 | https://huggingface.co/datasets/ScaleAI/SWE-bench_Pro |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 30 | 2026-11-08 | https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 30 | 2026-11-08 | https://huggingface.co/datasets/cais/hle |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 30 | 2026-11-08 | https://huggingface.co/datasets/datacurve/deep-swe |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 30 | 2026-11-08 | https://huggingface.co/datasets/harborframework/terminal-bench-2.0 |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 30 | 2026-11-08 | https://huggingface.co/datasets/harborframework/terminal-bench-2.1 |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 30 | 2026-11-08 | https://huggingface.co/datasets/hf-audio/open-asr-leaderboard |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 30 | 2026-11-08 | https://huggingface.co/datasets/likaixin/ScreenSpot-Pro |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 30 | 2026-11-08 | https://huggingface.co/datasets/llamaindex/ParseBench |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 28 | 2026-11-08 | https://huggingface.co/datasets/openai/gsm8k |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 26 | 2026-11-08 | https://huggingface.co/datasets/VCLab-PolyU/OmniCompass |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 25 | 2026-11-08 | https://huggingface.co/datasets/MathArena/hmmt_feb_2026 |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 24 | 2026-11-08 | https://huggingface.co/datasets/allenai/olmOCR-bench |
| SWE-Arena Model Arena | 1 | 23 | 2026-10-29 | https://huggingface.co/datasets/SWE-Arena/leaderboard_data |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 23 | 2026-11-08 | https://huggingface.co/datasets/internlm/WildClawBench |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 21 | 2026-11-08 | https://huggingface.co/datasets/claw-eval/Claw-Eval |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 18 | 2026-11-08 | https://huggingface.co/datasets/PaddlePaddle/Real5-OmniDocBench |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 18 | 2026-11-08 | https://huggingface.co/datasets/hkust-nlp/Toolathlon |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 16 | 2026-11-08 | https://huggingface.co/datasets/Delores-Lin/MDPBench |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 16 | 2026-11-08 | https://huggingface.co/datasets/harborframework/terminal-bench |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 16 | 2026-11-08 | https://huggingface.co/datasets/hongzhuyi/VDEBench |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 15 | 2026-11-08 | https://huggingface.co/datasets/crosbylegal/RedlineBench |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 14 | 2026-11-08 | https://huggingface.co/datasets/mercor/apex-agents |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 13 | 2026-11-08 | https://huggingface.co/datasets/MMMU/MMMU_Pro |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 12 | 2026-11-08 | https://huggingface.co/datasets/benchflow/skillsbench |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 12 | 2026-11-08 | https://huggingface.co/datasets/joelniklaus/LEXam-hard |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 12 | 2026-11-08 | https://huggingface.co/datasets/llamaindex/ExtractBench |
| CWE-bench Leaderboard | 1 | 11 | 2026-11-03 | https://huggingface.co/spaces/collinear-ai/cwe-bench-leaderboard |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 11 | 2026-11-08 | https://huggingface.co/datasets/ARTPARK-IISc/Vaani-Benchmark-V1.0 |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 10 | 2026-11-08 | https://huggingface.co/datasets/LEXam-Benchmark/LEXam |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 10 | 2026-11-08 | https://huggingface.co/datasets/collinear-ai/yc-bench |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 9 | 2026-11-08 | https://huggingface.co/datasets/IntelligenceLab/Long-Horizon-Terminal-Bench |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 9 | 2026-11-08 | https://huggingface.co/datasets/LocalLLaMA/typed-decisions |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 9 | 2026-11-08 | https://huggingface.co/datasets/agents-last-exam/agents-last-exam |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 9 | 2026-11-08 | https://huggingface.co/datasets/harborframework/terminal-bench-science |
| SWE-Arena Agent Arena | 1 | 8 | 2026-10-29 | https://huggingface.co/datasets/SWE-Arena/leaderboard_data |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 8 | 2026-11-08 | https://huggingface.co/datasets/meituan-longcat/WBench |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 7 | 2026-11-08 | https://huggingface.co/datasets/InternScience/ResearchClawBench |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 7 | 2026-11-08 | https://huggingface.co/datasets/google/physical-engineerings-last-exam |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 6 | 2026-11-08 | https://huggingface.co/datasets/LiquidAI/ifstruct-v1.0 |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 5 | 2026-11-08 | https://huggingface.co/datasets/FutureMa/EvasionBench |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 5 | 2026-11-08 | https://huggingface.co/datasets/MME-Benchmarks/Video-MME-v2 |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 5 | 2026-11-08 | https://huggingface.co/datasets/facebook/mmi |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 4 | 2026-11-08 | https://huggingface.co/datasets/collinear-ai/cwe-bench |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 4 | 2026-11-08 | https://huggingface.co/datasets/mteb/arguana |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 3 | 2026-11-08 | https://huggingface.co/datasets/actava/chi-bench |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 2 | 2026-11-08 | https://huggingface.co/datasets/harness-hub/safeagents-judge-bench |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 2 | 2026-11-08 | https://huggingface.co/datasets/mercor/APEX-v1-extended |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 2 | 2026-11-08 | https://huggingface.co/datasets/mteb/BRIGHT |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 1 | 2026-11-08 | https://huggingface.co/datasets/VLABench/vlabench_primitive_ft_lerobot_video |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 1 | 2026-11-08 | https://huggingface.co/datasets/multimodalart/decision-index-leaderboard |

## 口径与可比性（重要）

不同榜单之间**不能横向比较**，原因如下（均来自各榜单官方说明）：

- **LMArena 系列（text / vision / webdev / search / document / 图像视频生成）**：指标为 Arena Score（投票对战胜率拟合值），
  2024-01-09 起由 Elo 改为 Bradley-Terry 模型；2025-05-16 起 text/vision 默认启用风格控制（style control）；
  2025-07-23 起加入频次重加权；Search 与 Webdev 分榜分别自 2025-08-07、2025-11-12 起有数据。
  因此 **`text` 与 `text_style_control` 是两条口径不同的榜**，本报告分别列出，请勿混看。
- **LMArena Agent Arena（agent 系列）**：改用 **IPS 分数（τ̂）** 而非 Bradley-Terry，并给出 95% 置信区间与观测数，
  与上面的 Arena Score **不同量纲**；Agent Arena 数据自 2026-06-04 起。
- **代码类榜（SWE-rebench / SWE-Arena / terminal-bench / BigCodeBench 等）**：指标为任务解决率、pass@1 或 Elo，
  评测集与运行环境（是否给 agent 脚手架、是否联网）各不相同，分数不可跨榜比较。
- **语音 ASR**：指标为 WER（越低越好）；**语音 TTS** 与 **MTEB 嵌入**、**VBench 视频**、**目标检测** 等各用自身主指标。
- **停更榜单**：HF 上仍有部分 2024–2025 年停更的榜（如旧版 Open LLM Leaderboard 结果集已失效）。
  本报告对每个来源都标注「数据日期」，凡明显滞后的会在对应表下注明，请按需取舍。
- **HF 官方基准榜（第〇组）的口径**：数据来自各模型仓库**自报**的 `.eval_results` 评估文件，
  由 HF 自动聚合，**未经第三方审计**（条目级 `verified` 标志与评估协议摘录见 extra）。
  自报榜覆盖广（含最新模型）但可能有选择性提交；第三方独立实测（如第三组 Red Hat 榜）可信度更高
  但覆盖少。**两者名次可能不一致**（如 SWE-bench Verified：自报榜第一 Ornith-1.5-397B 86%，
  而红帽独立实测第一 Qwen3.8-27B 94%），引用时请注意口径。


## 核心结论速览（各能力维度前三名）

> 每行对应一张榜单，**分数口径各不相同，行与行之间不可比较**；完整 Top 30 见下文各章节。

| 能力维度 | 第 1 名 | 第 2 名 | 第 3 名 | 数据日期 |
|---|---|---|---|---|
| 文本对话 · 综合 | Gemini 4 Carbon (High) (1539.0779) | Gemini 4 Argon (High) (1530.3608) | Claude Fable 5.1 (Max) (1513.4587) | 2026-11-06 |
| 文本对话 · 综合（风格控制） | Gemini 4 Carbon (High) (1526.4957) | Gemini 4 Argon (High) (1522.6255) | Muse Wonder (Max) (1513.1136) | 2026-11-06 |
| 文本 · 编程 | Gemini 4 Carbon (High) (1564.6661) | Claude Opus 5.5 (High) (1545.5423) | Gemini 4 Argon (High) (1539.6545) | 2026-11-06 |
| 文本 · 数学 | Gemini 4 Argon (High) (1542.158) | Claude Opus 5 (Max) (1532.282) | Claude Opus 5 (High) (1531.1086) | 2026-11-06 |
| 文本 · 中文 | Gemini 4 Carbon (High) (1618.8487) | Gemini 4 Argon (High) (1602.5183) | Claude Fable 5.1 (Max) (1582.6891) | 2026-11-06 |
| 文本 · 难题(Hard Prompts) | Gemini 4 Carbon (High) (1551.6826) | Gemini 4 Argon (High) (1543.1478) | Claude Opus 5.5 (High) (1531.8873) | 2026-11-06 |
| 文本 · 指令遵循 | Gemini 4 Carbon (High) (1539.47) | Gemini 4 Argon (High) (1536.1625) | Claude Opus 5.5 (High) (1535.6565) | 2026-11-06 |
| 文本 · 多轮对话 | Gemini 4 Carbon (High) (1565.4446) | Gemini 4 Argon (High) (1542.2226) | Muse Wonder (Max) (1513.7353) | 2026-11-06 |
| Agent 能力（IPS 分） | Claude Opus 5.5 (Max) (0.2014) | Gemini 4 Carbon (High) (0.1672) | Claude Sonnet 5.5 (Max) (0.1542) | 2026-11-04 |
| 搜索/联网 | Qwen3.8-Max (1259.7196) | GPT-5.6 Sol (xHigh) (1258.5049) | Claude Opus 4.6 (Search) (1251.8327) | 2026-11-06 |
| 文档处理 | Claude Fable 5.1 (Max) (1515.5025) | Claude Opus 5 (High) (1508.2129) | Claude Opus 4.6 (High) (1506.9078) | 2026-11-06 |
| 网页开发 | Claude Opus 5.5 (Max) (1814.3381) | Claude Sonnet 5.5 (xHigh) (1772.0232) | GPT-6 Astra (Max) (1769.8137) | 2026-11-06 |
| 视觉理解 · 综合 | Claude Fable 5 (High) (1325.5775) | Claude Opus 5.5 (High) (1324.1482) | Claude Fable 5.1 (Max) (1320.6854) | 2026-11-06 |
| 视觉 · OCR | Claude Fable 5 (High) (1336.5594) | Claude Opus 5.5 (High) (1332.3993) | Gemini 3.8 Flash (High) (1331.7648) | 2026-11-06 |
| 图像编辑 | GPT-Image-2.5 Sunburst (1517.4229) | GPT-Image-2.5 Flare (1483.0817) | GPT-Image-2.6 Sunburst (Medium) (1475.7722) | 2026-11-06 |
| 文生图 | GPT-Image-2.5 Sunburst (1428.8761) | GPT-Image-2.6 Sunburst (Medium) (1408.8626) | GPT-Image-2.5 Flare (1401.7567) | 2026-11-06 |
| 文生视频 | Gemini Omni 1.2 Flash (1541.4082) | Gemini Omni 1.1 Flash (1513.5769) | gemini-omni-flash (1509.4552) | 2026-11-06 |
| 图生视频 | Gemini Omni 1.2 Flash (1502.4404) | MiniMax H3 (1493.1333) | Dreamina Seedance 2.5 (720p) (1488.1573) | 2026-11-06 |
| 语音识别（英文主榜，WER 越低越好） | zoom/scribe_v2.1_pro (4.28) | OtterAI/speech-v3.1 (4.51) | microsoft/azure-speech-09-2026 (4.89) | 2026-11-06 |
| 语音合成 | inclusionAI/Ming-3.0-tts-0.5B (0.66) | hexgrad/Kokoro-82M (0.69) | sahilmahendrakar/Paradee-8M-v1.0 (0.71) | 2026-11-03 |
| 文本嵌入（MTEB 英文均值） | BAAI/bge-m3 (77.75) | infly/inf-retriever-v1 (67.74) | DataScience-UIBK/uibk-embedding-v1 (67.69) | 2026-11-07 |
| 文本检索（MTEB Retrieval） | google/gemini-embedding-001 (86.45) | tencent/KaLM-Embedding-Gemma3-12B-2511 (85.88) | Octen/Octen-Embedding-8B (85.6) | 2026-11-07 |
| 代码 · SWE-Bench Verified | Qwen3.8-27B (0.94) | Qwen3.8-27B-FP8 (0.936) | Opus 4.8 (0.868) | 2026-11-03 |
| 代码 · SWE-Arena Agent | Gemini CLI (1018.07) | Qwen Code (1016) | Cursor (1015.26) | 2026-10-29 |
| 视频生成质量（VBench T2V） | HiDream-O1-Video (89.74) | Vivy-R-Vision-3B (89.69) | IPOW (88.26) | 2026-10-19 |
| 表格 ML（TabArena） | Kumo-Tabular (default) (1938) | LimiX-2 (default) (1928) | Kumo-Tabular-Medium (default) (1879) | 2026-11-06 |
| 自然语言推理（NLI） | AbsoluteZero-nli-4b (83.72) | finecat-nli-v2-xl (82.63) | finecat-nli-ultra-l (82.13) | 2026-11-06 |
| LLM Stats 综合 · 代码与软件工程 | Claude Fable 5.2 (50.74) | Claude Opus 5.5 (48.8) | Claude Sonnet 5.5 (47.07) | 2026-11-11 |
| LLM Stats 综合 · 数学 | Claude Mythos Preview (47.31) | Claude Fable 5.2 (46.8) | Claude Fable 5.1 (43.84) | 2026-11-11 |
| LLM Stats 综合 · 推理 | Claude Fable 5.2 (60.25) | Claude Opus 5.5 (57.6) | Claude Sonnet 5.5 (55.63) | 2026-11-11 |
| LLM Stats 综合 · Agent | Claude Fable 5.2 (47.12) | Claude Mythos 5.2 (44.62) | Claude Opus 5.5 (44.49) | 2026-11-11 |
| LLM Stats · BFCL v4（函数调用，补 HF 缺口） | Qwen3.7 Max (75) | Ling 3.0 Flash (73) | Qwen3.7-Plus (72.9) | 2026-11-11 |
| LLM Stats · tau3-bench 金融工具调用 | Ling 3.0 Flash Fin (41) | Inkling 2 Small (40.4) | Beam 1.0 (36.1) | 2026-11-11 |
| LLM Stats · Finance Agent v2（金融 Agent） | Ling 3.0 Flash Fin (59.81) | Gemini 3.5 Flash (57.86) | Muse Spark 1.1 (57.2) | 2026-11-11 |
| LLM Stats · BrowseComp（联网检索客观分） | Kimi K3.1 Pro (92.1) | LongCat-2.5 (91.9) | GPT-6 Astra (91.5) | 2026-11-11 |
| LLM Stats · IFEval（指令遵循客观分） | LFM3-1.7B (96.66) | Qwen3.5-27B (95) | Qwen3.7-Plus (94.6) | 2026-11-11 |
| LLM Stats · OSWorld（GUI Agent） | Qwen3.8 Max (86.1) | Claude Fable 5 (85) | Qwen3.8-27B (84.3) | 2026-11-11 |

（速览覆盖 37/37 个维度；未收录的维度见「附录 A」或下文各章节。）

## 双源对照：Hugging Face × LLM Stats

> 两个独立数据源在同一基准上的名次一致性。**ρ 越接近 1 越一致**；ρ 低通常来自口径不同（人类偏好 vs 跨榜综合）或版本差异，不代表谁错。
> 模型名按「去 owner 前缀 / 去括号 / 忽略大小写与符号」归一化后匹配。

| 对照基准 | HF 模型数 | LLM Stats 模型数 | 共同模型 | Spearman ρ | 数据日期（HF / LS） |
|---|---:|---:|---:|---:|---|
| SWE-Bench Verified | 30 | 30 | 8 | 0.738 | 2026-11-08 / 2026-11-11 |
| SWE-Bench Pro | 30 | 30 | 9 | 1.000 | 2026-11-08 / 2026-11-11 |
| SWE-Bench Multilingual | 30 | 30 | 10 | 1.000 | 2026-11-08 / 2026-11-11 |
| Terminal-Bench 2.1 | 30 | 30 | 10 | 0.988 | 2026-11-08 / 2026-11-11 |
| DeepSWE（同族） | 30 | 30 | 5 | 1.000 | 2026-11-08 / 2026-11-11 |
| GPQA | 30 | 30 | 8 | 1.000 | 2026-11-08 / 2026-11-11 |
| MMLU-Pro | 29 | 28 | 10 | 1.000 | 2026-11-08 / 2026-11-11 |
| Humanity's Last Exam | 30 | 30 | 9 | 0.750 | 2026-11-08 / 2026-11-11 |
| AIME 2026 | 30 | 28 | 11 | 0.945 | 2026-11-08 / 2026-11-11 |
| MMMU-Pro | 13 | 30 | 3 | 1.000 | 2026-11-08 / 2026-11-11 |
| 编程能力（偏好 vs 综合，口径不同） | 26 | 28 | 11 | 0.236 | 2026-11-06 / 2026-11-11 |
| Toolathlon（工具编排） | 18 | 30 | 7 | 0.750 | 2026-11-08 / 2026-11-11 |
| Terminal-Bench 2.0 | 29 | 30 | 7 | 1.000 | 2026-11-08 / 2026-11-11 |
| ScreenSpot Pro（GUI 定位） | 30 | 27 | 7 | 1.000 | 2026-11-08 / 2026-11-11 |
| GSM8K | 28 | 30 | 2 | — | 2026-11-08 / 2026-11-11 |

### SWE-Bench Verified

- HF 榜：代码与软件工程·SWE-bench/SWE-bench_Verified（30 个模型，2026-11-08）
- LLM Stats 榜：LLM Stats 基准榜 · SWE-Bench Verified（30 个模型，2026-11-11）
- 共同模型：8 个；Spearman ρ = 0.738

| 模型 | HF 名次 | HF 分数 | LLM Stats 名次 | LLM Stats 分数 | Δ名次 |
|---|---:|---:|---:|---:|---:|
| MiniMaxAI/MiniMax-M3 | 7 | 80.5 | 13 | 80.5 | -6 |
| moonshotai/Kimi-K2.6 | 8 | 80.2 | 16 | 80.2 | -8 |
| thinkingmachines/Inkling-Small | 9 | 80.2 | 15 | 80.2 | -6 |
| XiaomiMiMo/MiMo-V2.5-Pro | 12 | 78.9 | 21 | 78.9 | -9 |
| tencent/Hy3 | 14 | 78 | 24 | 78 | -10 |
| zai-org/GLM-5 | 15 | 77.8 | 27 | 77.8 | -12 |
| thinkingmachines/Inkling | 17 | 77.6 | 29 | 77.6 | -12 |
| MiniMaxAI/MiniMax-M2.5 | 21 | 75.8 | 17 | 80.2 | +4 |

### SWE-Bench Pro

- HF 榜：代码与软件工程·ScaleAI/SWE-bench_Pro（30 个模型，2026-11-08）
- LLM Stats 榜：LLM Stats 基准榜 · SWE-Bench Pro（30 个模型，2026-11-11）
- 共同模型：9 个；Spearman ρ = 1.000

| 模型 | HF 名次 | HF 分数 | LLM Stats 名次 | LLM Stats 分数 | Δ名次 |
|---|---:|---:|---:|---:|---:|
| tencent/Hy4-preview | 5 | 65.7 | 9 | 65.7 | -4 |
| Qwen/Qwen3.8-Flash-Next | 8 | 62.5 | 18 | 62.5 | -10 |
| zai-org/GLM-5.2 | 10 | 62.1 | 19 | 62.1 | -9 |
| Qwen/Qwen3.8-27B | 11 | 61.7 | 20 | 61.7 | -9 |
| poolside/Laguna-S-2.1 | 18 | 59.4 | 23 | 59.4 | -5 |
| MiniMaxAI/MiniMax-M3 | 19 | 59 | 24 | 59 | -5 |
| moonshotai/Kimi-K2.6 | 20 | 58.6 | 27 | 58.6 | -7 |
| zai-org/GLM-5.1 | 21 | 58.4 | 28 | 58.4 | -7 |
| tencent/Hy3 | 23 | 57.9 | 29 | 57.9 | -6 |

### SWE-Bench Multilingual

- HF 榜：代码与软件工程·SWE-bench/SWE-bench_Multilingual（30 个模型，2026-11-08）
- LLM Stats 榜：LLM Stats 基准榜 · SWE-Bench Multilingual（30 个模型，2026-11-11）
- 共同模型：10 个；Spearman ρ = 1.000

| 模型 | HF 名次 | HF 分数 | LLM Stats 名次 | LLM Stats 分数 | Δ名次 |
|---|---:|---:|---:|---:|---:|
| tencent/Hy4-preview | 2 | 82.9 | 7 | 82.9 | -5 |
| Qwen/Qwen3.8-Flash-Next | 4 | 81 | 9 | 81 | -5 |
| moonshotai/Kimi-K2.6 | 9 | 76.7 | 15 | 76.7 | -6 |
| MiniMaxAI/MiniMax-M2.7 | 10 | 76.5 | 16 | 76.5 | -6 |
| tencent/Hy3 | 12 | 75.8 | 18 | 75.8 | -6 |
| moonshotai/Kimi-K2.5 | 16 | 73 | 22 | 73 | -6 |
| inclusionAI/Ling-3.0-flash | 17 | 72.4 | 24 | 72.4 | -7 |
| XiaomiMiMo/MiMo-V2-Flash | 18 | 71.7 | 26 | 71.7 | -8 |
| Qwen/Qwen3.6-27B | 20 | 71.3 | 27 | 71.3 | -7 |
| Qwen/Qwen3.5-397B-A17B | 21 | 69.3 | 30 | 69.3 | -9 |

### Terminal-Bench 2.1

- HF 榜：终端与技能 Agent·harborframework/terminal-bench-2.1（30 个模型，2026-11-08）
- LLM Stats 榜：LLM Stats 基准榜 · Terminal-Bench 2.1（30 个模型，2026-11-11）
- 共同模型：10 个；Spearman ρ = 0.988

| 模型 | HF 名次 | HF 分数 | LLM Stats 名次 | LLM Stats 分数 | Δ名次 |
|---|---:|---:|---:|---:|---:|
| deepseek-ai/DeepSeek-V4.1-Flash | 1 | 90.6 | 2 | 90.6 | -1 |
| zai-org/GLM-5.3 | 3 | 88.2 | 9 | 88.2 | -6 |
| deepseek-ai/DeepSeek-V4-Pro-0813 | 4 | 87.9 | 10 | 87.9 | -6 |
| tencent/Hy4-preview | 8 | 85.4 | 15 | 85.4 | -7 |
| zai-org/GLM-5.3-Flash | 9 | 84.3 | 17 | 84.3 | -8 |
| deepseek-ai/DeepSeek-V4-Flash-Vision-Exp | 11 | 83.9 | 19 | 83.9 | -8 |
| zai-org/GLM-5.2 | 12 | 82.7 | 23 | 82.7 | -11 |
| deepseek-ai/DeepSeek-V4-Flash-0731 | 13 | 82.7 | 22 | 82.7 | -9 |
| Qwen/Qwen3.8-27B | 22 | 73 | 29 | 73 | -7 |
| tencent/Hy3 | 23 | 71.7 | 30 | 71.7 | -7 |

### DeepSWE（同族）

- HF 榜：代码与软件工程·datacurve/deep-swe（30 个模型，2026-11-08）
- LLM Stats 榜：LLM Stats 基准榜 · DeepSWE 1.1（30 个模型，2026-11-11）
- 共同模型：5 个；Spearman ρ = 1.000

| 模型 | HF 名次 | HF 分数 | LLM Stats 名次 | LLM Stats 分数 | Δ名次 |
|---|---:|---:|---:|---:|---:|
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | 2 | 77 | 4 | 77 | -2 |
| deepseek-ai/DeepSeek-V4.1-Flash | 4 | 74.2 | 10 | 74.2 | -6 |
| MiniMaxAI/MiniMax-M3.1-Flash | 5 | 73.7 | 12 | 73.7 | -7 |
| moonshotai/Kimi-K3 | 10 | 67.5 | 21 | 69 | -11 |
| zai-org/GLM-5.3 | 11 | 66.9 | 27 | 66.9 | -16 |

### GPQA

- HF 榜：科学与知识·Idavidrein/gpqa（30 个模型，2026-11-08）
- LLM Stats 榜：LLM Stats 基准榜 · GPQA（30 个模型，2026-11-11）
- 共同模型：8 个；Spearman ρ = 1.000

| 模型 | HF 名次 | HF 分数 | LLM Stats 名次 | LLM Stats 分数 | Δ名次 |
|---|---:|---:|---:|---:|---:|
| moonshotai/Kimi-K3.1-Pro | 2 | 94.2 | 5 | 94.2 | -3 |
| moonshotai/Kimi-K3 | 3 | 93.5 | 9 | 93.5 | -6 |
| tencent/Hy4-preview | 7 | 92.3 | 18 | 92.3 | -11 |
| Qwen/Qwen3.8-Flash-Next | 8 | 91.7 | 22 | 91.7 | -14 |
| zai-org/GLM-5.2 | 9 | 91.2 | 24 | 91.2 | -15 |
| deepseek-ai/DeepSeek-V4.1-Flash | 11 | 90.9 | 25 | 90.9 | -14 |
| moonshotai/Kimi-K2.6 | 13 | 90.5 | 27 | 90.5 | -14 |
| tencent/Hy3 | 14 | 90.4 | 29 | 90.4 | -15 |

### MMLU-Pro

- HF 榜：科学与知识·TIGER-Lab/MMLU-Pro（29 个模型，2026-11-08）
- LLM Stats 榜：LLM Stats 基准榜 · MMLU-Pro（28 个模型，2026-11-11）
- 共同模型：10 个；Spearman ρ = 1.000

| 模型 | HF 名次 | HF 分数 | LLM Stats 名次 | LLM Stats 分数 | Δ名次 |
|---|---:|---:|---:|---:|---:|
| MiniMaxAI/MiniMax-M2.1 | 3 | 88 | 5 | 88 | -2 |
| Qwen/Qwen3.5-397B-A17B | 5 | 87.8 | 6 | 87.8 | -1 |
| moonshotai/Kimi-K2.5 | 7 | 87.1 | 8 | 87.1 | -1 |
| Qwen/Qwen3.5-122B-A10B | 10 | 86.7 | 11 | 86.7 | -1 |
| Qwen/Qwen3.6-27B | 14 | 86.2 | 14 | 86.2 | +0 |
| Qwen/Qwen3.5-27B | 16 | 86.1 | 16 | 86.1 | +0 |
| Qwen/Qwen3.6-35B-A3B | 18 | 85.2 | 19 | 85.2 | -1 |
| deepseek-ai/DeepSeek-R1-0528 | 19 | 85 | 22 | 85 | -3 |
| XiaomiMiMo/MiMo-V2-Flash | 20 | 84.9 | 26 | 84.9 | -6 |
| zai-org/GLM-4.5 | 21 | 84.6 | 28 | 84.6 | -7 |

### Humanity's Last Exam

- HF 榜：科学与知识·cais/hle（30 个模型，2026-11-08）
- LLM Stats 榜：LLM Stats 基准榜 · Humanity's Last Exam（30 个模型，2026-11-11）
- 共同模型：9 个；Spearman ρ = 0.750

| 模型 | HF 名次 | HF 分数 | LLM Stats 名次 | LLM Stats 分数 | Δ名次 |
|---|---:|---:|---:|---:|---:|
| moonshotai/Kimi-K3.1-Pro | 1 | 70 | 23 | 51.1 | -22 |
| zai-org/GLM-5.3 | 3 | 62.5 | 6 | 62.5 | -3 |
| moonshotai/Kimi-K3 | 6 | 56 | 13 | 56 | -7 |
| zai-org/GLM-5.3-Flash | 8 | 55.3 | 15 | 55.3 | -7 |
| zai-org/GLM-5.2 | 10 | 54.7 | 16 | 54.7 | -6 |
| zai-org/GLM-5.1 | 14 | 52.3 | 20 | 52.3 | -6 |
| moonshotai/Kimi-K2.5 | 18 | 50.2 | 26 | 50.2 | -8 |
| Qwen/Qwen3.5-27B | 19 | 48.5 | 28 | 48.5 | -9 |
| Qwen/Qwen3.5-122B-A10B | 24 | 47.5 | 30 | 47.5 | -6 |

### AIME 2026

- HF 榜：数学·MathArena/aime_2026（30 个模型，2026-11-08）
- LLM Stats 榜：LLM Stats 基准榜 · AIME 2026（28 个模型，2026-11-11）
- 共同模型：11 个；Spearman ρ = 0.945

| 模型 | HF 名次 | HF 分数 | LLM Stats 名次 | LLM Stats 分数 | Δ名次 |
|---|---:|---:|---:|---:|---:|
| zai-org/GLM-5.2 | 3 | 99.2 | 1 | 99.2 | +2 |
| thinkingmachines/Inkling | 5 | 97.1 | 3 | 97.1 | +2 |
| moonshotai/Kimi-K2.6 | 8 | 96.4 | 5 | 96.4 | +3 |
| thinkingmachines/Inkling-Small | 13 | 95.5 | 6 | 95.5 | +7 |
| zai-org/GLM-5.1 | 14 | 95.3 | 8 | 95.3 | +6 |
| meta-models/Muse-Glimmer-30B | 16 | 94.7 | 10 | 94.7 | +6 |
| Qwen/Qwen3.6-27B | 18 | 94.1 | 13 | 94.1 | +5 |
| Qwen/Qwen3.5-397B-A17B | 20 | 93.33 | 19 | 91.3 | +1 |
| inclusionAI/Ling-3.0-flash | 23 | 93.2 | 15 | 93.2 | +8 |
| Qwen/Qwen3.6-35B-A3B | 24 | 92.7 | 16 | 92.7 | +8 |
| LGAI-EXAONE/EXAONE-4.5-33B | 25 | 92.6 | 17 | 92.6 | +8 |

### MMMU-Pro

- HF 榜：视觉与视频·MMMU/MMMU_Pro（13 个模型，2026-11-08）
- LLM Stats 榜：LLM Stats 基准榜 · MMMU-Pro（30 个模型，2026-11-11）
- 共同模型：3 个；Spearman ρ = 1.000

| 模型 | HF 名次 | HF 分数 | LLM Stats 名次 | LLM Stats 分数 | Δ名次 |
|---|---:|---:|---:|---:|---:|
| moonshotai/Kimi-K3.1-Pro | 1 | 90 | 2 | 84.1 | -1 |
| moonshotai/Kimi-K2.6 | 3 | 79.4 | 17 | 80.1 | -14 |
| moonshotai/Kimi-K2.5 | 4 | 78.5 | 21 | 78.5 | -17 |

### 编程能力（偏好 vs 综合，口径不同）

- HF 榜：LMArena 文本·主榜·编程(Coding)（26 个模型，2026-11-06）
- LLM Stats 榜：LLM Stats 综合榜 · 代码与软件工程（28 个模型，2026-11-11）
- 共同模型：11 个；Spearman ρ = 0.236

| 模型 | HF 名次 | HF 分数 | LLM Stats 名次 | LLM Stats 分数 | Δ名次 |
|---|---:|---:|---:|---:|---:|
| Gemini 4 Carbon (High) | 1 | 1564.6661 | 4 | 46.43 | -3 |
| Claude Opus 5.5 (High) | 2 | 1545.5423 | 2 | 48.8 | +0 |
| Gemini 4 Argon (High) | 3 | 1539.6545 | 10 | 42.26 | -7 |
| Claude Opus 5 (High) | 6 | 1532.0635 | 20 | 38.78 | -14 |
| MiMo-V2.6-Pro | 8 | 1530.8179 | 23 | 38.34 | -15 |
| Muse Wonder (Max) | 10 | 1520.9059 | 13 | 40.43 | -3 |
| Claude Fable 5 (High) | 12 | 1518.7133 | 8 | 43.02 | +4 |
| Muse Spark 1.3 (Max) | 17 | 1507.9826 | 18 | 38.98 | -1 |
| Kimi K3 (Max) | 18 | 1506.5461 | 15 | 39.97 | +3 |
| Claude Sonnet 5.5 (xHigh) | 19 | 1505.4728 | 3 | 47.07 | +16 |
| GLM-5.3 (Max) | 27 | 1498.2902 | 17 | 39.11 | +10 |

### Toolathlon（工具编排）

- HF 榜：终端与技能 Agent·hkust-nlp/Toolathlon（18 个模型，2026-11-08）
- LLM Stats 榜：LLM Stats 基准榜 · Toolathlon（工具编排）（30 个模型，2026-11-11）
- 共同模型：7 个；Spearman ρ = 0.750

| 模型 | HF 名次 | HF 分数 | LLM Stats 名次 | LLM Stats 分数 | Δ名次 |
|---|---:|---:|---:|---:|---:|
| moonshotai/Kimi-K3 | 2 | 76.5 | 7 | 73.2 | -5 |
| deepseek-ai/DeepSeek-V4-Pro-0813 | 5 | 74.1 | 4 | 74.1 | +1 |
| tencent/Hy4-preview | 6 | 74.1 | 3 | 74.1 | +3 |
| Qwen/Qwen3.8-Flash-Next | 8 | 73.5 | 6 | 73.5 | +2 |
| zai-org/GLM-5.3 | 9 | 73 | 8 | 73 | +1 |
| deepseek-ai/DeepSeek-V4-Flash-0731 | 13 | 70.3 | 10 | 70.3 | +3 |
| poolside/Laguna-S-2.1 | 16 | 49.7 | 23 | 49.7 | -7 |

### Terminal-Bench 2.0

- HF 榜：终端与技能 Agent·harborframework/terminal-bench-2.0（29 个模型，2026-11-08）
- LLM Stats 榜：LLM Stats 基准榜 · Terminal-Bench 2.0（30 个模型，2026-11-11）
- 共同模型：7 个；Spearman ρ = 1.000

| 模型 | HF 名次 | HF 分数 | LLM Stats 名次 | LLM Stats 分数 | Δ名次 |
|---|---:|---:|---:|---:|---:|
| zai-org/GLM-5.1 | 2 | 69 | 11 | 69 | -9 |
| XiaomiMiMo/MiMo-V2.5-Pro | 4 | 68.4 | 13 | 68.4 | -9 |
| moonshotai/Kimi-K2.6 | 6 | 66.7 | 15 | 66.7 | -9 |
| XiaomiMiMo/MiMo-V2.5 | 7 | 65.8 | 16 | 65.8 | -9 |
| Qwen/Qwen3.6-27B | 8 | 59.3 | 21 | 59.3 | -13 |
| MiniMaxAI/MiniMax-M2.7 | 9 | 57 | 26 | 57 | -17 |
| zai-org/GLM-5 | 13 | 52.4 | 29 | 56.2 | -16 |

### ScreenSpot Pro（GUI 定位）

- HF 榜：视觉与视频·likaixin/ScreenSpot-Pro（30 个模型，2026-11-08）
- LLM Stats 榜：LLM Stats 基准榜 · ScreenSpot Pro（GUI 定位）（27 个模型，2026-11-11）
- 共同模型：7 个；Spearman ρ = 1.000

| 模型 | HF 名次 | HF 分数 | LLM Stats 名次 | LLM Stats 分数 | Δ名次 |
|---|---:|---:|---:|---:|---:|
| meta-models/Muse-Glimmer-30B | 3 | 75.4 | 7 | 75.4 | -4 |
| Qwen/Qwen3.5-122B-A10B | 5 | 70.4 | 9 | 70.4 | -4 |
| Qwen/Qwen3.5-27B | 6 | 70.3 | 10 | 70.3 | -4 |
| Qwen/Qwen3-VL-235B-A22B-Instruct | 10 | 62 | 14 | 62 | -4 |
| Qwen/Qwen2.5-VL-72B-Instruct | 15 | 53.3 | 25 | 43.6 | -10 |
| Qwen/Qwen2.5-VL-32B-Instruct | 18 | 48 | 26 | 39.4 | -8 |
| Qwen/Qwen2.5-VL-7B-Instruct | 25 | 26.8 | 27 | 29 | -2 |

### GSM8K

- HF 榜：数学·openai/gsm8k（28 个模型，2026-11-08）
- LLM Stats 榜：LLM Stats 基准榜 · GSM8K（30 个模型，2026-11-11）
- 共同模型：2 个；Spearman ρ = —

| 模型 | HF 名次 | HF 分数 | LLM Stats 名次 | LLM Stats 分数 | Δ名次 |
|---|---:|---:|---:|---:|---:|
| XiaomiMiMo/MiMo-V2.5-Pro | 1 | 99.6 | 1 | 99.6 | +0 |
| Qwen/Qwen2.5-Omni-7B | 13 | 88.7 | 29 | 88.7 | -16 |

## 目录

- **〇、HF 官方基准实测榜（58 官方基准 · eval_results 实测 · 含数学/知识/Agent/文档）**（52 张表）
  - 综合/其他·ARTPARK-IISc/Vaani-Benchmark-V1.0（11 条）
  - 文档与 OCR·Delores-Lin/MDPBench（16 条）
  - 决策与安全·FutureMa/EvasionBench（5 条）
  - 科学与知识·Idavidrein/gpqa（30 条）
  - 终端与技能 Agent·IntelligenceLab/Long-Horizon-Terminal-Bench（9 条）
  - 视觉与视频·InternScience/ResearchClawBench（7 条）
  - 法律·LEXam-Benchmark/LEXam（10 条）
  - 文档与 OCR·LiquidAI/ifstruct-v1.0（6 条）
  - 决策与安全·LocalLLaMA/typed-decisions（9 条）
  - 视觉与视频·MME-Benchmarks/Video-MME-v2（5 条）
  - 视觉与视频·MMMU/MMMU_Pro（13 条）
  - 数学·MathArena/aime_2026（30 条）
  - 数学·MathArena/hmmt_feb_2026（25 条）
  - 文档与 OCR·PaddlePaddle/Real5-OmniDocBench（18 条）
  - 代码与软件工程·SWE-bench/SWE-bench_Multilingual（30 条）
  - 代码与软件工程·SWE-bench/SWE-bench_Verified（30 条）
  - 代码与软件工程·ScaleAI/SWE-bench_Pro（30 条）
  - 科学与知识·TIGER-Lab/MMLU-Pro（30 条）
  - 视觉与视频·VCLab-PolyU/OmniCompass（26 条）
  - 长程 Agent·VLABench/vlabench_primitive_ft_lerobot_video（1 条）
  - 长程 Agent·actava/chi-bench（3 条）
  - 长程 Agent·agents-last-exam/agents-last-exam（9 条）
  - 文档与 OCR·allenai/olmOCR-bench（24 条）
  - 终端与技能 Agent·benchflow/skillsbench（12 条）
  - 科学与知识·cais/hle（30 条）
  - 长程 Agent·claw-eval/Claw-Eval（21 条）
  - 代码与软件工程·collinear-ai/cwe-bench（4 条）
  - 长程 Agent·collinear-ai/yc-bench（10 条）
  - 法律·crosbylegal/RedlineBench（15 条）
  - 代码与软件工程·datacurve/deep-swe（30 条）
  - 视觉与视频·facebook/mmi（5 条）
  - 科学与知识·google/physical-engineerings-last-exam（7 条）
  - 终端与技能 Agent·harborframework/terminal-bench（16 条）
  - 终端与技能 Agent·harborframework/terminal-bench-2.0（30 条）
  - 终端与技能 Agent·harborframework/terminal-bench-2.1（30 条）
  - 终端与技能 Agent·harborframework/terminal-bench-science（9 条）
  - 决策与安全·harness-hub/safeagents-judge-bench（2 条）
  - 语音识别·hf-audio/open-asr-leaderboard（30 条）
  - 终端与技能 Agent·hkust-nlp/Toolathlon（18 条）
  - 综合/其他·hongzhuyi/VDEBench（16 条）
  - 视觉与视频·internlm/WildClawBench（23 条）
  - 法律·joelniklaus/LEXam-hard（12 条）
  - 视觉与视频·likaixin/ScreenSpot-Pro（30 条）
  - 文档与 OCR·llamaindex/ExtractBench（12 条）
  - 文档与 OCR·llamaindex/ParseBench（30 条）
  - 视觉与视频·meituan-longcat/WBench（8 条）
  - 代码与软件工程·mercor/APEX-v1-extended（2 条）
  - 代码与软件工程·mercor/apex-agents（14 条）
  - 检索（推理型）·mteb/BRIGHT（2 条）
  - 检索（推理型）·mteb/arguana（4 条）
  - 决策与安全·multimodalart/decision-index-leaderboard（1 条）
  - 数学·openai/gsm8k（28 条）
- **一、文本对话与知识推理（LMArena 人类偏好）**（98 张表）
  - LMArena 文本·综合(Overall)（30 条）
  - LMArena 文本·主榜·英语(English)（30 条）
  - LMArena 文本·主榜·中文(Chinese)（30 条）
  - LMArena 文本·主榜·编程(Coding)（30 条）
  - LMArena 文本·主榜·数学(Math)（30 条）
  - LMArena 文本·主榜·创意写作(Creative Writing)（30 条）
  - LMArena 文本·主榜·指令遵循(Instruction Following)（30 条）
  - LMArena 文本·主榜·多轮对话(Multi-Turn)（30 条）
  - LMArena 文本·主榜·长查询(Longer Query)（30 条）
  - LMArena 文本·主榜·难题(Hard Prompts)（30 条）
  - LMArena 文本·主榜·难题·英文(Hard Prompts English)（30 条）
  - LMArena 文本·主榜·专家级(Expert)（30 条）
  - LMArena 文本·主榜·去并列(Exclude Ties)（30 条）
  - LMArena 文本·主榜·非英语(Non-English)（30 条）
  - LMArena 文本·主榜·法语(French)（30 条）
  - LMArena 文本·主榜·德语(German)（30 条）
  - LMArena 文本·主榜·日语(Japanese)（30 条）
  - LMArena 文本·主榜·韩语(Korean)（30 条）
  - LMArena 文本·主榜·波兰语(Polish)（30 条）
  - LMArena 文本·主榜·俄语(Russian)（30 条）
  - LMArena 文本·主榜·西班牙语(Spanish)（30 条）
  - LMArena 文本·主榜·行业·商业/管理/金融运营（30 条）
  - LMArena 文本·主榜·行业·娱乐/体育/传媒（30 条）
  - LMArena 文本·主榜·行业·法律与政府（30 条）
  - LMArena 文本·主榜·行业·生命/物理/社会科学（30 条）
  - LMArena 文本·主榜·行业·数学（30 条）
  - LMArena 文本·主榜·行业·医疗健康（30 条）
  - LMArena 文本·主榜·行业·软件与 IT 服务（30 条）
  - LMArena 文本·主榜·行业·写作/文学/语言（30 条）
  - LMArena 文本·风格控制·综合(Overall)（30 条）
  - LMArena 文本·风格控制·英语(English)（30 条）
  - LMArena 文本·风格控制·中文(Chinese)（30 条）
  - LMArena 文本·风格控制·编程(Coding)（30 条）
  - LMArena 文本·风格控制·数学(Math)（30 条）
  - LMArena 文本·风格控制·创意写作(Creative Writing)（30 条）
  - LMArena 文本·风格控制·指令遵循(Instruction Following)（30 条）
  - LMArena 文本·风格控制·多轮对话(Multi-Turn)（30 条）
  - LMArena 文本·风格控制·长查询(Longer Query)（30 条）
  - LMArena 文本·风格控制·难题(Hard Prompts)（30 条）
  - LMArena 文本·风格控制·难题·英文(Hard Prompts English)（30 条）
  - LMArena 文本·风格控制·专家级(Expert)（30 条）
  - LMArena 文本·风格控制·去并列(Exclude Ties)（30 条）
  - LMArena 文本·风格控制·非英语(Non-English)（30 条）
  - LMArena 文本·风格控制·法语(French)（30 条）
  - LMArena 文本·风格控制·德语(German)（30 条）
  - LMArena 文本·风格控制·日语(Japanese)（30 条）
  - LMArena 文本·风格控制·韩语(Korean)（30 条）
  - LMArena 文本·风格控制·波兰语(Polish)（30 条）
  - LMArena 文本·风格控制·俄语(Russian)（30 条）
  - LMArena 文本·风格控制·西班牙语(Spanish)（30 条）
  - LMArena 文本·风格控制·行业·商业/管理/金融运营（30 条）
  - LMArena 文本·风格控制·行业·娱乐/体育/传媒（30 条）
  - LMArena 文本·风格控制·行业·法律与政府（30 条）
  - LMArena 文本·风格控制·行业·生命/物理/社会科学（30 条）
  - LMArena 文本·风格控制·行业·数学（30 条）
  - LMArena 文本·风格控制·行业·医疗健康（30 条）
  - LMArena 文本·风格控制·行业·软件与 IT 服务（30 条）
  - LMArena 文本·风格控制·行业·写作/文学/语言（30 条）
  - LMArena 文本·事实性·综合(Overall)（30 条）
  - LMArena 文本·事实性·英语(English)（30 条）
  - LMArena 文本·事实性·中文(Chinese)（30 条）
  - LMArena 文本·事实性·编程(Coding)（30 条）
  - LMArena 文本·事实性·数学(Math)（30 条）
  - LMArena 文本·事实性·创意写作(Creative Writing)（30 条）
  - LMArena 文本·事实性·指令遵循(Instruction Following)（30 条）
  - LMArena 文本·事实性·多轮对话(Multi-Turn)（30 条）
  - LMArena 文本·事实性·长查询(Longer Query)（30 条）
  - LMArena 文本·事实性·难题(Hard Prompts)（30 条）
  - LMArena 文本·事实性·难题·英文(Hard Prompts English)（30 条）
  - LMArena 文本·事实性·专家级(Expert)（30 条）
  - LMArena 文本·事实性·去并列(Exclude Ties)（30 条）
  - LMArena 文本·事实性·非英语(Non-English)（30 条）
  - LMArena 文本·事实性·法语(French)（30 条）
  - LMArena 文本·事实性·德语(German)（30 条）
  - LMArena 文本·事实性·日语(Japanese)（30 条）
  - LMArena 文本·事实性·韩语(Korean)（30 条）
  - LMArena 文本·事实性·波兰语(Polish)（30 条）
  - LMArena 文本·事实性·俄语(Russian)（30 条）
  - LMArena 文本·事实性·西班牙语(Spanish)（30 条）
  - LMArena 文本·事实性·行业·商业/管理/金融运营（30 条）
  - LMArena 文本·事实性·行业·娱乐/体育/传媒（30 条）
  - LMArena 文本·事实性·行业·法律与政府（30 条）
  - LMArena 文本·事实性·行业·生命/物理/社会科学（30 条）
  - LMArena 文本·事实性·行业·数学（30 条）
  - LMArena 文本·事实性·行业·医疗健康（30 条）
  - LMArena 文本·事实性·行业·软件与 IT 服务（30 条）
  - LMArena 文本·事实性·行业·写作/文学/语言（30 条）
  - LMArena 文档处理·综合(Overall)（30 条）
  - LMArena 文档·风格控制·综合(Overall)（30 条）
  - LMArena 搜索/联网·综合(Overall)（30 条）
  - LMArena 搜索·事实性·综合(Overall)（30 条）
  - LMArena 搜索·风格控制·综合(Overall)（30 条）
  - LMArena Agent 综合能力（30 条）
  - LMArena Agent·Shell/环境操作可靠性（30 条）
  - LMArena Agent·任务结果明确性（30 条）
  - LMArena Agent·可操控性（30 条）
  - LMArena Agent·工具调用幻觉（30 条）
  - LMArena Agent·赞誉/抱怨表达（30 条）
- **二、多模态理解与图像/视频生成（LMArena + 视觉榜）**（47 张表）
  - LMArena 视觉理解·综合（30 条）
  - LMArena 视觉理解·英文（30 条）
  - LMArena 视觉理解·中文（30 条）
  - LMArena 视觉理解·OCR（30 条）
  - LMArena 视觉理解·图表理解（30 条）
  - LMArena 视觉理解·作业题（30 条）
  - LMArena 视觉理解·实体识别（30 条）
  - LMArena 视觉理解·幽默（30 条）
  - LMArena 视觉理解·图像描述（30 条）
  - LMArena 视觉理解·视觉创意写作（30 条）
  - LMArena 视觉理解·创意写作（30 条）
  - LMArena 视觉理解·风格控制·综合（30 条）
  - LMArena 视觉理解·风格控制·英文（30 条）
  - LMArena 视觉理解·风格控制·中文（30 条）
  - LMArena 视觉理解·风格控制·OCR（30 条）
  - LMArena 视觉理解·风格控制·图表理解（30 条）
  - LMArena 视觉理解·风格控制·作业题（30 条）
  - LMArena 视觉理解·风格控制·实体识别（30 条）
  - LMArena 视觉理解·风格控制·幽默（30 条）
  - LMArena 视觉理解·风格控制·图像描述（30 条）
  - LMArena 视觉理解·风格控制·视觉创意写作（30 条）
  - LMArena 视觉理解·风格控制·创意写作（30 条）
  - LMArena 网页开发·综合（30 条）
  - LMArena 网页开发·网页开发（30 条）
  - LMArena 网页开发·网页开发·HTML（30 条）
  - LMArena 网页开发·网页开发·React（30 条）
  - LMArena 网页开发·图生网页（30 条）
  - LMArena 图像编辑·综合（30 条）
  - LMArena 图像编辑·多图编辑（30 条）
  - LMArena 图像编辑·智能体式（23 条）
  - LMArena 图像编辑·多图编辑·智能体式（17 条）
  - LMArena 文生图·综合（30 条）
  - LMArena 文生图·艺术（30 条）
  - LMArena 文生图·写实（30 条）
  - LMArena 文生图·人像（30 条）
  - LMArena 文生图·卡通（30 条）
  - LMArena 文生图·3D 建模（30 条）
  - LMArena 文生图·商业设计（30 条）
  - LMArena 文生图·文字渲染（30 条）
  - LMArena 文生图·智能体式（27 条）
  - LMArena 文生图·英文（8 条）
  - LMArena 文生图·中文（8 条）
  - LMArena 文生图·俄语（8 条）
  - LMArena 文生视频·综合（30 条）
  - LMArena 图生视频·综合（30 条）
  - LMArena 视频编辑·综合（11 条）
  - OpenVLM Leaderboard（OpenCompass）·综合榜（30 条）
- **三、代码与软件工程能力**（10 张表）
  - SWE-Arena 编码 Agent 竞技场（Elo）（8 条）
  - SWE-Arena 代码模型竞技场（Elo）（23 条）
  - BigCodeBench 代码生成·代码补全（Complete）（30 条）
  - BigCodeBench 代码生成·指令式（Instruct）（30 条）
  - BigCodeBench 模型 Elo 总分榜（30 条）
  - BigCode 模型榜（HumanEval + MultiPL-E 多语言）（30 条）
  - Terminal-Bench 2.0（终端 Agent 任务解决率）（2 条）
  - SWE-Bench Verified（真实 GitHub issue 修复，第三方 harness 实测）（30 条）
  - SWE-Bench Pro — Ansible 子集（长上下文真实工程任务）（30 条）
  - CWE-bench v2（安全漏洞修复，公开 100 题）（11 条）
- **四、语音识别与语音合成**（3 张表）
  - 语音识别·英文主榜（平均 WER）（30 条）
  - 语音识别·多语言榜（Language averages）（30 条）
  - 语音合成·英文主榜（TTS，平均 WER）（30 条）
- **五、嵌入检索、工具调用与其他专项能力**（5 张表）
  - 文本嵌入/检索（MTEB 英文任务均值）（30 条）
  - 文本检索（MTEB Retrieval 任务均值）（30 条）
  - 表格机器学习（TabArena Elo）（30 条）
  - 自然语言推理 NLI（OpenNLI 综合 skill 分）（30 条）
  - 视频生成（VBench 文生视频总分）（30 条）
- **六、LLM Stats 第二数据源（30 张跨榜综合榜 + 40 张单基准实测榜）**（70 张表）
  - LLM Stats 综合榜 · 代码与软件工程（28 条）
  - LLM Stats 综合榜 · 数学（30 条）
  - LLM Stats 综合榜 · 推理（30 条）
  - LLM Stats 综合榜 · 通用能力（28 条）
  - LLM Stats 综合榜 · 对话（30 条）
  - LLM Stats 综合榜 · 长上下文（30 条）
  - LLM Stats 综合榜 · 指令遵循（30 条）
  - LLM Stats 综合榜 · 写作（30 条）
  - LLM Stats 综合榜 · Agent（28 条）
  - LLM Stats 综合榜 · 工具调用（30 条）
  - LLM Stats 综合榜 · 视觉理解（30 条）
  - LLM Stats 综合榜 · 多模态（30 条）
  - LLM Stats 综合榜 · 语音（8 条）
  - LLM Stats 综合榜 · 金融（30 条）
  - LLM Stats 综合榜 · 法律（30 条）
  - LLM Stats 综合榜 · 医疗健康（30 条）
  - LLM Stats 综合榜 · 科学（30 条）
  - LLM Stats 综合榜 · 知识（28 条）
  - LLM Stats 综合榜 · 安全与对齐（30 条）
  - LLM Stats 综合榜 · 检索与联网（30 条）
  - LLM Stats 综合榜 · 空间推理（30 条）
  - LLM Stats 综合榜 · 视频理解（30 条）
  - LLM Stats 综合榜 · 生物学（30 条）
  - LLM Stats 综合榜 · 物理学（30 条）
  - LLM Stats 综合榜 · 结构化输出（30 条）
  - LLM Stats 综合榜 · 创造力（30 条）
  - LLM Stats 综合榜 · 经济学（30 条）
  - LLM Stats 综合榜 · 图像转文字（OCR/VQA）（30 条）
  - LLM Stats 综合榜 · 视觉定位（30 条）
  - LLM Stats 综合榜 · 前端开发（30 条）
  - LLM Stats 基准榜 · SWE-Bench Verified（30 条）
  - LLM Stats 基准榜 · SWE-Bench Pro（30 条）
  - LLM Stats 基准榜 · SWE-Bench Multilingual（30 条）
  - LLM Stats 基准榜 · Terminal-Bench 2.1（30 条）
  - LLM Stats 基准榜 · DeepSWE 1.1（30 条）
  - LLM Stats 基准榜 · LiveCodeBench v6（30 条）
  - LLM Stats 基准榜 · HumanEval（30 条）
  - LLM Stats 基准榜 · GPQA（30 条）
  - LLM Stats 基准榜 · MMLU-Pro（28 条）
  - LLM Stats 基准榜 · MMLU（28 条）
  - LLM Stats 基准榜 · AIME 2025（30 条）
  - LLM Stats 基准榜 · AIME 2026（28 条）
  - LLM Stats 基准榜 · Humanity's Last Exam（30 条）
  - LLM Stats 基准榜 · MMMU-Pro（30 条）
  - LLM Stats 基准榜 · MATH（30 条）
  - LLM Stats 基准榜 · BFCL v4（函数调用）（24 条）
  - LLM Stats 基准榜 · tau2-bench Retail（28 条）
  - LLM Stats 基准榜 · tau3-bench Banking（21 条）
  - LLM Stats 基准榜 · Arena-Hard v2（19 条）
  - LLM Stats 基准榜 · ARC-AGI v2（19 条）
  - LLM Stats 基准榜 · Toolathlon（工具编排）（30 条）
  - LLM Stats 基准榜 · Terminal-Bench 2.0（30 条）
  - LLM Stats 基准榜 · ScreenSpot Pro（GUI 定位）（27 条）
  - LLM Stats 基准榜 · GSM8K（30 条）
  - LLM Stats 基准榜 · MMMU（30 条）
  - LLM Stats 基准榜 · BrowseComp（联网检索）（30 条）
  - LLM Stats 基准榜 · MCP Atlas（MCP 工具生态）（30 条）
  - LLM Stats 基准榜 · OSWorld-Verified（GUI Agent）（28 条）
  - LLM Stats 基准榜 · tau2-bench Telecom（30 条）
  - LLM Stats 基准榜 · SciCode（科学计算代码）（30 条）
  - LLM Stats 基准榜 · Aider-Polyglot（多语言代码编辑）（22 条）
  - LLM Stats 基准榜 · SuperGPQA（跨学科专家题）（23 条）
  - LLM Stats 基准榜 · MMLU-Redux（30 条）
  - LLM Stats 基准榜 · AIME 2024（30 条）
  - LLM Stats 基准榜 · LiveBench（动态更新）（30 条）
  - LLM Stats 基准榜 · SimpleQA（事实性）（30 条）
  - LLM Stats 基准榜 · IFEval（指令遵循）（30 条）
  - LLM Stats 基准榜 · CharXiv-R（图表推理）（30 条）
  - LLM Stats 基准榜 · AA-LCR（长上下文推理）（30 条）
  - LLM Stats 基准榜 · Finance Agent v2（金融 Agent）（28 条）

## 〇、HF 官方基准实测榜（58 官方基准 · eval_results 实测 · 含数学/知识/Agent/文档）

### 综合/其他·ARTPARK-IISc/Vaani-Benchmark-V1.0

- **指标**：分数（越低越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/ARTPARK-IISc/Vaani-Benchmark-V1.0)
- **口径/说明**：榜上共 11 条提交 / 11 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | gnani/gnani | Gnani.ai | 13 | source_rank=1；verified=False；external_source=False |
| 2 | fonada/kapture-v3 | Fonadalabs pvt ltd | 13.1 | source_rank=2；verified=False；external_source=False |
| 3 | bharatgenai/Shrutam-2 | BharatGen AI | 17.4 | source_rank=3；verified=False；external_source=False |
| 4 | bharatgenai/Shrutam-HindiASR-1.0 | BharatGen AI | 18.1 | source_rank=4；verified=False；external_source=False |
| 5 | SPRINGLab/data2vec_aqc | SPRINGLab | 20.1 | source_rank=5；verified=False；external_source=False |
| 6 | Qwen/Qwen3-ASR-0.6B-hf | Qwen | 20.6 | source_rank=6；verified=False；external_source=False |
| 7 | mistralai/Voxtral-Mini-3B-2507 | Mistral | 21.3 | source_rank=7；verified=False；external_source=False |
| 8 | shunyalabs/pingala-v1-universal | Shunya Labs | 22.1 | source_rank=8；verified=False；external_source=False |
| 9 | google/gemma-4-12B | Google | 24.6 | source_rank=9；verified=False；external_source=False |
| 10 | facebook/omniASR-LLM-1B | AI at Meta | 25.6 | source_rank=10；verified=False；external_source=False |
| 11 | openai/whisper-large-v3 | OpenAI | 26.8 | source_rank=11；verified=False；external_source=False |

---

### 文档与 OCR·Delores-Lin/MDPBench

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/Delores-Lin/MDPBench)
- **口径/说明**：榜上共 16 条提交 / 16 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | FINAL-Bench/Darwin-180B-RSI | FINAL_Bench | 83.65 | source_rank=1；verified=False；external_source=True |
| 2 | moonshotai/Kimi-K3 | Moonshot AI | 83.6 | source_rank=2；verified=False；external_source=True |
| 3 | dots-studio/dots.mocr | dots studio | 80.5 | source_rank=3；verified=False；external_source=True |
| 4 | datalab-to/chandra-ocr-2 | Datalab | 79.7 | source_rank=4；verified=False；external_source=True |
| 5 | PaddlePaddle/PaddleOCR-VL-1.6 | PaddlePaddle | 78.9 | source_rank=5；verified=False；external_source=True |
| 6 | PaddlePaddle/PaddleOCR-VL-1.5 | PaddlePaddle | 78.3 | source_rank=6；verified=False；external_source=True |
| 7 | moonshotai/Kimi-K2.5 | Moonshot AI | 77.5 | source_rank=7；verified=False；external_source=True |
| 8 | dots-studio/dots.ocr | dots studio | 76.5 | source_rank=8；verified=False；external_source=True |
| 9 | opendatalab/MinerU2.5-Pro-2605-1.2B | OpenDataLab | 71 | source_rank=9；verified=False；external_source=True |
| 10 | Qwen/Qwen3-VL-8B-Instruct | Qwen | 68.3 | source_rank=10；verified=False；external_source=True |
| 11 | tencent/HunyuanOCR | Tencent | 68.3 | source_rank=11；verified=False；external_source=True |
| 12 | zai-org/GLM-OCR | Z.ai | 67.3 | source_rank=12；verified=False；external_source=True |
| 13 | lightonai/LightOnOCR-2-1B | LightOn AI | 63.9 | source_rank=13；verified=False；external_source=True |
| 14 | tiiuae/Falcon-OCR | Technology Innovation Institute | 56.3 | source_rank=14；verified=False；external_source=True |
| 15 | deepseek-ai/DeepSeek-OCR | DeepSeek | 51.8 | source_rank=15；verified=False；external_source=True |
| 16 | opendatalab/MinerU2.5-2509-1.2B | OpenDataLab | 46.3 | source_rank=16；verified=False；external_source=True |

---

### 决策与安全·FutureMa/EvasionBench

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/FutureMa/EvasionBench)
- **口径/说明**：榜上共 5 条提交 / 5 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | zai-org/GLM-4.7 | Z.ai | 82.91 | source_rank=1；verified=False；external_source=True |
| 2 | Qwen/Qwen3-Coder-480B-A35B-Instruct | Qwen | 78.16 | source_rank=2；verified=False；external_source=True |
| 3 | FINAL-Bench/Darwin-180B-RSI-R3 | FINAL_Bench | 77.83 | source_rank=3；verified=False；external_source=True |
| 4 | MiniMaxAI/MiniMax-M2.1 | MiniMax | 71.31 | source_rank=4；verified=False；external_source=True |
| 5 | moonshotai/Kimi-K2-Instruct-0905 | Moonshot AI | 66.68 | source_rank=5；verified=False；external_source=True |

---

### 科学与知识·Idavidrein/gpqa

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/Idavidrein/gpqa)
- **口径/说明**：榜上共 123 条提交 / 105 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | FINAL-Bench/Darwin-180B-RSI | FINAL_Bench | 94.44 | source_rank=1；verified=False；external_source=False |
| 2 | moonshotai/Kimi-K3.1-Pro | Moonshot AI | 94.2 | source_rank=2；verified=False；external_source=False |
| 3 | moonshotai/Kimi-K3 | Moonshot AI | 93.5 | source_rank=3；verified=False；external_source=False |
| 4 | FINAL-Bench/Darwin-397B-ZTC | FINAL_Bench | 93.43 | source_rank=4；verified=False；external_source=False |
| 5 | ornith-ai/Ornith-1.5-397B | Ornith | 92.8 | source_rank=5；verified=False；external_source=False |
| 6 | Qwen/Qwen3.8-2.4T-A95B | Qwen | 92.6 | source_rank=6；verified=False；external_source=False |
| 7 | tencent/Hy4-preview | Tencent | 92.3 | source_rank=7；verified=False；external_source=False |
| 8 | Qwen/Qwen3.8-Flash-Next | Qwen | 91.7 | source_rank=8；verified=False；external_source=False |
| 9 | zai-org/GLM-5.2 | Z.ai | 91.2 | source_rank=9；verified=False；external_source=False |
| 10 | FINAL-Bench/Darwin-398B-JGOS | FINAL_Bench | 90.9 | source_rank=10；verified=False；external_source=False |
| 11 | deepseek-ai/DeepSeek-V4.1-Flash | DeepSeek | 90.9 | source_rank=11；verified=False；external_source=False |
| 12 | reflection/Beam-1.0-501B-A23B | Reflection | 90.6 | source_rank=12；verified=False；external_source=False |
| 13 | moonshotai/Kimi-K2.6 | Moonshot AI | 90.5 | source_rank=13；verified=False；external_source=False |
| 14 | tencent/Hy3 | Tencent | 90.4 | source_rank=14；verified=False；external_source=False |
| 15 | deepseek-ai/DeepSeek-V4-Pro | DeepSeek | 90.1 | source_rank=15；verified=False；external_source=False |
| 16 | nitrai-research/Moderato-V1-Pro | NitrAI | 90 | source_rank=16；verified=False；external_source=False |
| 17 | MiniMaxAI/MiniMax-M2.7 | MiniMax | 89.8 | source_rank=17；verified=False；external_source=True |
| 18 | thinkingmachines/Inkling-Small | Thinking Machines Lab | 89.5 | source_rank=18；verified=False；external_source=False |
| 19 | FINAL-Bench/Darwin-28B-REASON | FINAL_Bench | 89.39 | source_rank=19；verified=False；external_source=False |
| 20 | Qwen/Qwen3.8-27B | Qwen | 89.2 | source_rank=20；verified=False；external_source=False |
| 21 | ornith-ai/Ornith-1.5-35B-A3B | Ornith | 89.2 | source_rank=21；verified=False；external_source=False |
| 22 | meta-models/Muse-Spark-Open-816B-A42B | Meta Inc. | 89 | source_rank=22；verified=False；external_source=False |
| 23 | meituan-longcat/LongCat-2.0 | LongCat | 88.9 | source_rank=23；verified=False；external_source=False |
| 24 | Qwen/Qwen3.5-397B-A17B | Qwen | 88.4 | source_rank=24；verified=False；external_source=False |
| 25 | FINAL-Bench/Darwin-36B-Opus | FINAL_Bench | 88.4 | source_rank=25；verified=False；external_source=False |
| 26 | FINAL-Bench/Darwin-60B-DUO | FINAL_Bench | 88.38 | source_rank=26；verified=False；external_source=False |
| 27 | inclusionAI/Ring-2.6-1T | inclusionAI | 88.27 | source_rank=27；verified=False；external_source=False |
| 28 | deepseek-ai/DeepSeek-V4-Flash | DeepSeek | 88.1 | source_rank=28；verified=False；external_source=False |
| 29 | nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-NVFP4 | NVIDIA | 87.9 | source_rank=29；verified=False；external_source=False |
| 30 | zai-org/GLM-4.7-FP8 | Z.ai | 87.8788 | source_rank=30；verified=False；external_source=True |

---

### 终端与技能 Agent·IntelligenceLab/Long-Horizon-Terminal-Bench

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/IntelligenceLab/Long-Horizon-Terminal-Bench)
- **口径/说明**：榜上共 9 条提交 / 9 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | moonshotai/Kimi-K3 | Moonshot AI | 6 | source_rank=1；verified=False；external_source=True |
| 2 | deepseek-ai/DeepSeek-V4-Pro | DeepSeek | 3 | source_rank=2；verified=False；external_source=True |
| 3 | MiniMaxAI/MiniMax-M3 | MiniMax | 3 | source_rank=3；verified=False；external_source=True |
| 4 | moonshotai/Kimi-K2.7-Code | Moonshot AI | 3 | source_rank=4；verified=False；external_source=True |
| 5 | zai-org/GLM-5.1 | Z.ai | 2 | source_rank=5；verified=False；external_source=True |
| 6 | deepseek-ai/DeepSeek-V4-Flash | DeepSeek | 2 | source_rank=6；verified=False；external_source=True |
| 7 | zai-org/GLM-5.2 | Z.ai | 1 | source_rank=7；verified=False；external_source=True |
| 8 | tencent/Hy3 | Tencent | 1 | source_rank=8；verified=False；external_source=True |
| 9 | moonshotai/Kimi-K2.6 | Moonshot AI | 0 | source_rank=9；verified=False；external_source=True |

---

### 视觉与视频·InternScience/ResearchClawBench

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/InternScience/ResearchClawBench)
- **口径/说明**：榜上共 7 条提交 / 7 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | zai-org/GLM-5.2 | Z.ai | 20.7092 | source_rank=1；verified=False；external_source=False |
| 2 | zai-org/GLM-5.1 | Z.ai | 18.19 | source_rank=2；verified=False；external_source=False |
| 3 | moonshotai/Kimi-K2.6 | Moonshot AI | 18 | source_rank=3；verified=False；external_source=False |
| 4 | deepseek-ai/DeepSeek-V4-Pro | DeepSeek | 17.12 | source_rank=4；verified=False；external_source=False |
| 5 | XiaomiMiMo/MiMo-V2.5 | Xiaomi MiMo | 16.91 | source_rank=5；verified=False；external_source=False |
| 6 | Qwen/Qwen3.5-397B-A17B | Qwen | 14.23 | source_rank=6；verified=False；external_source=False |
| 7 | moonshotai/Kimi-K2.5 | Moonshot AI | 13.96 | source_rank=7；verified=False；external_source=False |

---

### 法律·LEXam-Benchmark/LEXam

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/LEXam-Benchmark/LEXam)
- **口径/说明**：榜上共 10 条提交 / 10 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | FINAL-Bench/Darwin-180B-RSI | FINAL_Bench | 68.94 | source_rank=1；verified=False；external_source=False |
| 2 | deepseek-ai/DeepSeek-R1 | DeepSeek | 52.41 | source_rank=2；verified=False；external_source=True |
| 3 | Qwen/Qwen3-235B-A22B-Thinking-2507 | Qwen | 48.19 | source_rank=3；verified=False；external_source=True |
| 4 | openai/gpt-oss-120b | OpenAI | 47.71 | source_rank=4；verified=False；external_source=True |
| 5 | deepseek-ai/DeepSeek-V3 | DeepSeek | 46.57 | source_rank=5；verified=False；external_source=True |
| 6 | Qwen/Qwen3-32B | Qwen | 45.3 | source_rank=6；verified=False；external_source=True |
| 7 | Qwen/Qwen3-Next-80B-A3B-Thinking | Qwen | 43.31 | source_rank=7；verified=False；external_source=True |
| 8 | openai/gpt-oss-20b | OpenAI | 40.78 | source_rank=8；verified=False；external_source=True |
| 9 | microsoft/phi-4 | Microsoft | 40.66 | source_rank=9；verified=False；external_source=True |
| 10 | mistralai/Ministral-8B-Instruct-2410 | Mistral | 26.27 | source_rank=10；verified=False；external_source=True |

---

### 文档与 OCR·LiquidAI/ifstruct-v1.0

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/LiquidAI/ifstruct-v1.0)
- **口径/说明**：榜上共 6 条提交 / 6 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | FINAL-Bench/Darwin-180B-RSI | FINAL_Bench | 98.95 | source_rank=1；verified=False；external_source=True |
| 2 | InternScience/Agents-A1 | Intern Science | 93.25 | source_rank=2；verified=False；external_source=True |
| 3 | openai/gpt-oss-20b | OpenAI | 91.95 | source_rank=3；verified=False；external_source=True |
| 4 | nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | NVIDIA | 86.8 | source_rank=4；verified=False；external_source=True |
| 5 | ibm-granite/granite-4.1-8b | IBM Granite | 68.45 | source_rank=5；verified=False；external_source=True |
| 6 | ibm-granite/granite-4.0-h-tiny | IBM Granite | 38.75 | source_rank=6；verified=False；external_source=True |

---

### 决策与安全·LocalLLaMA/typed-decisions

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/LocalLLaMA/typed-decisions)
- **口径/说明**：榜上共 9 条提交 / 9 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | FINAL-Bench/Darwin-27B-ZTC-v5 | FINAL_Bench | 0.812 | source_rank=1；verified=False；external_source=True |
| 2 | FINAL-Bench/Darwin-27B-RSI-Decision | FINAL_Bench | 0.7755 | source_rank=2；verified=False；external_source=True |
| 3 | FINAL-Bench/Darwin-27B-ZTC | FINAL_Bench | 0.743 | source_rank=3；verified=False；external_source=True |
| 4 | empiriolabsai/aplomb-1 | EmpirioLabs AI | 0.737 | source_rank=4；verified=False；external_source=True |
| 5 | vllm-sr/d3-turbo | vLLM Semantic Router | 0.736 | source_rank=5；verified=False；external_source=True |
| 6 | openjev/openjev | OpenJev | 0.7275 | source_rank=6；verified=False；external_source=True |
| 7 | ProKope-AI/ProKope-421M-8K | ProKope-AI | 0.7185 | source_rank=7；verified=False；external_source=False |
| 8 | ProKope-AI/ProKope-421M | ProKope-AI | 0.714 | source_rank=8；verified=False；external_source=False |
| 9 | adaptive-classifier/typed-decisions-minilm-l6-specialist | Adaptive Classifier | 0.607 | source_rank=9；verified=False；external_source=True |

---

### 视觉与视频·MME-Benchmarks/Video-MME-v2

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/MME-Benchmarks/Video-MME-v2)
- **口径/说明**：榜上共 7 条提交 / 5 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | MiniMaxAI/MiniMax-M3 | MiniMax | 85.4 | source_rank=1；verified=False；external_source=False |
| 2 | meta-models/Muse-Spark-Open-816B-A42B | Meta Inc. | 61.5 | source_rank=2；verified=False；external_source=False |
| 3 | moonshotai/Kimi-K2.5 | Moonshot AI | 61.1 | source_rank=3；verified=False；external_source=True |
| 4 | Qwen/Qwen3.5-397B-A17B | Qwen | 55.9 | source_rank=4；verified=False；external_source=True |
| 5 | dots-studio/dots3-note-prev | dots studio | 39.3 | source_rank=7；verified=False；external_source=False |

---

### 视觉与视频·MMMU/MMMU_Pro

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/MMMU/MMMU_Pro)
- **口径/说明**：榜上共 14 条提交 / 13 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | moonshotai/Kimi-K3.1-Pro | Moonshot AI | 90 | source_rank=1；verified=False；external_source=False |
| 2 | FINAL-Bench/Darwin-180B-RSI | FINAL_Bench | 79.48 | source_rank=3；verified=False；external_source=False |
| 3 | moonshotai/Kimi-K2.6 | Moonshot AI | 79.4 | source_rank=4；verified=False；external_source=False |
| 4 | moonshotai/Kimi-K2.5 | Moonshot AI | 78.5 | source_rank=5；verified=False；external_source=False |
| 5 | internlm/Intern-S2-Preview | Intern Large Models | 76.88 | source_rank=6；verified=False；external_source=False |
| 6 | Qwen/Qwen3.6-27B | Qwen | 75.8 | source_rank=7；verified=False；external_source=False |
| 7 | Qwen/Qwen3.6-35B-A3B | Qwen | 75.3 | source_rank=8；verified=False；external_source=False |
| 8 | Qwen/Qwen3.5-27B | Qwen | 75 | source_rank=9；verified=False；external_source=False |
| 9 | ATH-MaaS/Ovis2.6-80B-A3B | ATH-MaaS | 66.3 | source_rank=10；verified=False；external_source=True |
| 10 | Qwen/Qwen2.5-VL-7B-Instruct | Qwen | 34.3 | source_rank=11；verified=False；external_source=False |
| 11 | Qwen/Qwen2.5-VL-3B-Instruct | Qwen | 32.7 | source_rank=12；verified=False；external_source=False |
| 12 | ProKope-AI/ProKope-VL-7B | ProKope-AI | 31.67 | source_rank=13；verified=False；external_source=False |
| 13 | LiquidAI/LFM3-Omni-2B | Liquid AI | 27.28 | source_rank=14；verified=False；external_source=False |

---

### 数学·MathArena/aime_2026

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/MathArena/aime_2026)
- **口径/说明**：榜上共 39 条提交 / 38 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | deepseek-ai/DeepSeek-V4.1-Flash | DeepSeek | 100 | source_rank=1；verified=False；external_source=False |
| 2 | FINAL-Bench/Darwin-180B-RSI | FINAL_Bench | 100 | source_rank=2；verified=False；external_source=False |
| 3 | zai-org/GLM-5.2 | Z.ai | 99.2 | source_rank=3；verified=False；external_source=False |
| 4 | reflection/Beam-1.0-501B-A23B | Reflection | 97.7 | source_rank=4；verified=False；external_source=False |
| 5 | thinkingmachines/Inkling | Thinking Machines Lab | 97.1 | source_rank=5；verified=False；external_source=False |
| 6 | skt/A.X-K2 | SK Telecom | 97.1 | source_rank=6；verified=False；external_source=False |
| 7 | stepfun-ai/Step-3.5-Flash | StepFun | 96.67 | source_rank=7；verified=False；external_source=True |
| 8 | moonshotai/Kimi-K2.6 | Moonshot AI | 96.4 | source_rank=8；verified=False；external_source=False |
| 9 | moonshotai/Kimi-K2.5 | Moonshot AI | 95.83 | source_rank=9；verified=False；external_source=True |
| 10 | zai-org/GLM-5 | Z.ai | 95.83 | source_rank=10；verified=False；external_source=True |
| 11 | inclusionAI/Ring-2.6-1T | inclusionAI | 95.83 | source_rank=11；verified=False；external_source=False |
| 12 | upstage/Solar-Open2-250B | upstage | 95.7 | source_rank=12；verified=False；external_source=False |
| 13 | thinkingmachines/Inkling-Small | Thinking Machines Lab | 95.5 | source_rank=13；verified=False；external_source=False |
| 14 | zai-org/GLM-5.1 | Z.ai | 95.3 | source_rank=14；verified=False；external_source=False |
| 15 | INCModel3/GLM-5.1-MXFP4-Mixed-CT-AutoRound | INC Optimized Models 3 | 95.3 | source_rank=15；verified=False；external_source=True |
| 16 | meta-models/Muse-Glimmer-30B | Meta Inc. | 94.7 | source_rank=16；verified=False；external_source=False |
| 17 | MiniMaxAI/MiniMax-M2.7 | MiniMax | 94.2 | source_rank=17；verified=False；external_source=True |
| 18 | Qwen/Qwen3.6-27B | Qwen | 94.1 | source_rank=18；verified=False；external_source=False |
| 19 | paradigma-inc/limite-1b-violetto | Paradigma | 94.01 | source_rank=19；verified=False；external_source=False |
| 20 | Qwen/Qwen3.5-397B-A17B | Qwen | 93.33 | source_rank=20；verified=False；external_source=True |
| 21 | Simplified-Reasoning/SU-01 | Simplified Reasoning | 93.3 | source_rank=21；verified=False；external_source=False |
| 22 | openpangu/openPangu-2.0-Flash | openPangu | 93.3 | source_rank=22；verified=False；external_source=False |
| 23 | inclusionAI/Ling-3.0-flash | inclusionAI | 93.2 | source_rank=23；verified=False；external_source=False |
| 24 | Qwen/Qwen3.6-35B-A3B | Qwen | 92.7 | source_rank=24；verified=False；external_source=False |
| 25 | LGAI-EXAONE/EXAONE-4.5-33B | LG AI Research | 92.6 | source_rank=25；verified=False；external_source=False |
| 26 | nvidia/Nemotron-Cascade-2-30B-A3B | NVIDIA | 90.9 | source_rank=26；verified=False；external_source=False |
| 27 | Qwen/Qwen3.5-27B | Qwen | 90.83 | source_rank=27；verified=False；external_source=True |
| 28 | nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 | NVIDIA | 90 | source_rank=28；verified=False；external_source=True |
| 29 | nvidia/Nemotron-Labs-Audex-30B-A3B | NVIDIA | 89.4 | source_rank=29；verified=False；external_source=False |
| 30 | Qwen/Qwen3-30B-A3B-Thinking-2507 | Qwen | 87.5 | source_rank=30；verified=False；external_source=True |

---

### 数学·MathArena/hmmt_feb_2026

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/MathArena/hmmt_feb_2026)
- **口径/说明**：榜上共 25 条提交 / 25 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | FINAL-Bench/Darwin-180B-RSI | FINAL_Bench | 100 | source_rank=1；verified=False；external_source=False |
| 2 | deepseek-ai/DeepSeek-V4-Pro | DeepSeek | 95.2 | source_rank=2；verified=False；external_source=False |
| 3 | moonshotai/Kimi-K2.6 | Moonshot AI | 92.7 | source_rank=3；verified=False；external_source=False |
| 4 | zai-org/GLM-5.2 | Z.ai | 92.5 | source_rank=4；verified=False；external_source=False |
| 5 | internlm/Intern-S2-Preview-397B | Intern Large Models | 91.57 | source_rank=5；verified=False；external_source=True |
| 6 | thinkingmachines/Inkling-Small | Thinking Machines Lab | 90.2 | source_rank=6；verified=False；external_source=False |
| 7 | Qwen/Qwen3.5-397B-A17B | Qwen | 87.88 | source_rank=7；verified=False；external_source=True |
| 8 | internlm/Intern-S2-Preview | Intern Large Models | 87.31 | source_rank=8；verified=False；external_source=False |
| 9 | moonshotai/Kimi-K2.5 | Moonshot AI | 87.12 | source_rank=9；verified=False；external_source=True |
| 10 | inclusionAI/Ling-3.0-flash | inclusionAI | 87 | source_rank=10；verified=False；external_source=False |
| 11 | stepfun-ai/Step-3.5-Flash | StepFun | 86.36 | source_rank=11；verified=False；external_source=True |
| 12 | zai-org/GLM-5 | Z.ai | 86.36 | source_rank=12；verified=False；external_source=True |
| 13 | nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 | NVIDIA | 84.85 | source_rank=13；verified=False；external_source=True |
| 14 | Qwen/Qwen3.6-27B | Qwen | 84.3 | source_rank=14；verified=False；external_source=False |
| 15 | paradigma-inc/limite-1b-violetto | Paradigma | 83.62 | source_rank=15；verified=False；external_source=False |
| 16 | Qwen/Qwen3.6-35B-A3B | Qwen | 83.6 | source_rank=16；verified=False；external_source=False |
| 17 | zai-org/GLM-5.1 | Z.ai | 82.6 | source_rank=17；verified=False；external_source=False |
| 18 | INCModel3/GLM-5.1-MXFP4-Mixed-CT-AutoRound | INC Optimized Models 3 | 82.6 | source_rank=18；verified=False；external_source=True |
| 19 | Qwen/Qwen3.5-27B | Qwen | 81.06 | source_rank=19；verified=False；external_source=True |
| 20 | nvidia/Nemotron-Cascade-2-30B-A3B | NVIDIA | 81.06 | source_rank=20；verified=False；external_source=False |
| 21 | Qwen/Qwen3-30B-A3B-Thinking-2507 | Qwen | 78.79 | source_rank=21；verified=False；external_source=True |
| 22 | openbmb/MiniCPM5-2B | OpenBMB | 63.8 | source_rank=22；verified=False；external_source=False |
| 23 | Qwen/Qwen3-4B-Thinking-2507 | Qwen | 53.03 | source_rank=23；verified=False；external_source=True |
| 24 | inclusionAI/Ling-2.6-flash | inclusionAI | 49.29 | source_rank=24；verified=False；external_source=False |
| 25 | openbmb/MiniCPM5-1B | OpenBMB | 25.76 | source_rank=25；verified=False；external_source=False |

---

### 文档与 OCR·PaddlePaddle/Real5-OmniDocBench

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/PaddlePaddle/Real5-OmniDocBench)
- **口径/说明**：榜上共 18 条提交 / 18 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | PaddlePaddle/PaddleOCR-VL-1.6 | PaddlePaddle | 93.19 | source_rank=1；verified=False；external_source=True |
| 2 | PaddlePaddle/PaddleOCR-VL-1.5 | PaddlePaddle | 92.05 | source_rank=2；verified=False；external_source=True |
| 3 | zai-org/GLM-5.3-Flash | Z.ai | 90.76 | source_rank=3；verified=False；external_source=True |
| 4 | XingChen-AGI/TeleOCR | XingChen-AGI | 90.72 | source_rank=4；verified=False；external_source=True |
| 5 | zai-org/GLM-OCR | Z.ai | 90.32 | source_rank=5；verified=False；external_source=True |
| 6 | moonshotai/Kimi-K2.6 | Moonshot AI | 89.76 | source_rank=6；verified=False；external_source=True |
| 7 | moonshotai/Kimi-K2.5 | Moonshot AI | 89.09 | source_rank=7；verified=False；external_source=True |
| 8 | opendatalab/MinerU2.5-Pro-2604-1.2B | OpenDataLab | 88.94 | source_rank=8；verified=False；external_source=True |
| 9 | Qwen/Qwen3-VL-235B-A22B-Instruct | Qwen | 88.9 | source_rank=9；verified=False；external_source=True |
| 10 | Qwen/Qwen2.5-VL-72B-Instruct | Qwen | 86.92 | source_rank=10；verified=False；external_source=True |
| 11 | dots-studio/dots.ocr | dots studio | 86.38 | source_rank=11；verified=False；external_source=True |
| 12 | opendatalab/MinerU2.5-2509-1.2B | OpenDataLab | 85.61 | source_rank=12；verified=False；external_source=True |
| 13 | opendatalab/MinerU2.0-2505-0.9B | OpenDataLab | 76.95 | source_rank=13；verified=False；external_source=True |
| 14 | ProKope-AI/ProKope-4B-Eagle-Eye | ProKope-AI | 76.61 | source_rank=14；verified=False；external_source=False |
| 15 | deepseek-ai/DeepSeek-OCR | DeepSeek | 73.99 | source_rank=15；verified=False；external_source=True |
| 16 | deepseek-ai/DeepSeek-OCR-2 | DeepSeek | 73.01 | source_rank=16；verified=False；external_source=True |
| 17 | ByteDance/Dolphin | ByteDance | 61.78 | source_rank=17；verified=False；external_source=True |
| 18 | ByteDance/Dolphin-1.5 | ByteDance | 61.48 | source_rank=18；verified=False；external_source=True |

---

### 代码与软件工程·SWE-bench/SWE-bench_Multilingual

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/SWE-bench/SWE-bench_Multilingual)
- **口径/说明**：榜上共 34 条提交 / 34 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | inclusionAI/Ling-3.1-flash | inclusionAI | 88.5 | source_rank=1；verified=False；external_source=False |
| 2 | tencent/Hy4-preview | Tencent | 82.9 | source_rank=2；verified=False；external_source=False |
| 3 | internlm/Intern-S2-Preview-397B | Intern Large Models | 81.67 | source_rank=3；verified=False；external_source=True |
| 4 | Qwen/Qwen3.8-Flash-Next | Qwen | 81 | source_rank=4；verified=False；external_source=False |
| 5 | ornith-ai/Ornith-1.5-397B | Ornith | 79.6 | source_rank=5；verified=False；external_source=False |
| 6 | ornith-ai/Ornith-1.0-397B | Ornith | 78.9 | source_rank=6；verified=False；external_source=False |
| 7 | reflection/Beam-1.0-501B-A23B | Reflection | 78.3 | source_rank=7；verified=False；external_source=False |
| 8 | meituan-longcat/LongCat-2.0 | LongCat | 77.3 | source_rank=8；verified=False；external_source=False |
| 9 | moonshotai/Kimi-K2.6 | Moonshot AI | 76.7 | source_rank=9；verified=False；external_source=False |
| 10 | MiniMaxAI/MiniMax-M2.7 | MiniMax | 76.5 | source_rank=10；verified=False；external_source=False |
| 11 | deepseek-ai/DeepSeek-V4-Pro | DeepSeek | 76.2 | source_rank=11；verified=False；external_source=False |
| 12 | tencent/Hy3 | Tencent | 75.8 | source_rank=12；verified=False；external_source=False |
| 13 | dots-studio/dots3-note-prev | dots studio | 75.7 | source_rank=13；verified=False；external_source=False |
| 14 | zai-org/GLM-5 | Z.ai | 73.3 | source_rank=14；verified=False；external_source=False |
| 15 | deepseek-ai/DeepSeek-V4-Flash | DeepSeek | 73.3 | source_rank=15；verified=False；external_source=False |
| 16 | moonshotai/Kimi-K2.5 | Moonshot AI | 73 | source_rank=16；verified=False；external_source=False |
| 17 | inclusionAI/Ling-3.0-flash | inclusionAI | 72.4 | source_rank=17；verified=False；external_source=False |
| 18 | XiaomiMiMo/MiMo-V2-Flash | Xiaomi MiMo | 71.7 | source_rank=18；verified=False；external_source=False |
| 19 | ornith-ai/Ornith-1.5-35B-A3B | Ornith | 71.4 | source_rank=19；verified=False；external_source=False |
| 20 | Qwen/Qwen3.6-27B | Qwen | 71.3 | source_rank=20；verified=False；external_source=False |
| 21 | Qwen/Qwen3.5-397B-A17B | Qwen | 69.3 | source_rank=21；verified=False；external_source=False |
| 22 | ornith-ai/Ornith-1.0-35B | Ornith | 69.3 | source_rank=22；verified=False；external_source=False |
| 23 | nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 | NVIDIA | 67.72 | source_rank=23；verified=False；external_source=False |
| 24 | nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16 | NVIDIA | 67.7 | source_rank=24；verified=False；external_source=False |
| 25 | Qwen/Qwen3.6-35B-A3B | Qwen | 67.2 | source_rank=25；verified=False；external_source=False |
| 26 | Qwen/Qwen3-Coder-Next | Qwen | 64.3 | source_rank=26；verified=False；external_source=True |
| 27 | poolside/Laguna-XS-2.1 | Poolside | 63.1 | source_rank=27；verified=False；external_source=False |
| 28 | poolside/Laguna-XS.2 | Poolside | 57.7 | source_rank=28；verified=False；external_source=False |
| 29 | ornith-ai/Ornith-1.5-9B | Ornith | 54.4 | source_rank=29；verified=False；external_source=False |
| 30 | ornith-ai/Ornith-1.0-9B | Ornith | 52 | source_rank=30；verified=False；external_source=False |

---

### 代码与软件工程·SWE-bench/SWE-bench_Verified

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/SWE-bench/SWE-bench_Verified)
- **口径/说明**：榜上共 78 条提交 / 68 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | ornith-ai/Ornith-1.5-397B | Ornith | 86 | source_rank=1；verified=False；external_source=False |
| 2 | mindlab-research/Macaron-V1-Venti | Mind Lab | 85.6 | source_rank=2；verified=False；external_source=False |
| 3 | mindlab-research/Macaron-V1-Coding-Venti | Mind Lab | 85.6 | source_rank=3；verified=False；external_source=False |
| 4 | ornith-ai/Ornith-1.0-397B | Ornith | 82.4 | source_rank=4；verified=False；external_source=True |
| 5 | reflection/Beam-1.0-501B-A23B | Reflection | 81.6 | source_rank=5；verified=False；external_source=False |
| 6 | deepseek-ai/DeepSeek-V4-Pro | DeepSeek | 80.6 | source_rank=6；verified=False；external_source=False |
| 7 | MiniMaxAI/MiniMax-M3 | MiniMax | 80.5 | source_rank=7；verified=False；external_source=False |
| 8 | moonshotai/Kimi-K2.6 | Moonshot AI | 80.2 | source_rank=8；verified=False；external_source=False |
| 9 | thinkingmachines/Inkling-Small | Thinking Machines Lab | 80.2 | source_rank=9；verified=False；external_source=False |
| 10 | deepseek-ai/DeepSeek-V4-Flash | DeepSeek | 79 | source_rank=10；verified=False；external_source=False |
| 11 | ornith-ai/Ornith-1.5-35B-A3B | Ornith | 79 | source_rank=11；verified=False；external_source=False |
| 12 | XiaomiMiMo/MiMo-V2.5-Pro | Xiaomi MiMo | 78.9 | source_rank=12；verified=False；external_source=False |
| 13 | dots-studio/dots3-note-prev | dots studio | 78.4 | source_rank=13；verified=False；external_source=False |
| 14 | tencent/Hy3 | Tencent | 78 | source_rank=14；verified=False；external_source=False |
| 15 | zai-org/GLM-5 | Z.ai | 77.8 | source_rank=15；verified=False；external_source=False |
| 16 | mistralai/Mistral-Medium-3.5-128B | Mistral | 77.6 | source_rank=16；verified=False；external_source=False |
| 17 | thinkingmachines/Inkling | Thinking Machines Lab | 77.6 | source_rank=17；verified=False；external_source=False |
| 18 | Qwen/Qwen3.6-27B | Qwen | 77.2 | source_rank=18；verified=False；external_source=False |
| 19 | Qwen/Qwen3.5-397B-A17B | Qwen | 76.4 | source_rank=19；verified=False；external_source=False |
| 20 | meta-models/Muse-Glimmer-30B | Meta Inc. | 76 | source_rank=20；verified=False；external_source=False |
| 21 | MiniMaxAI/MiniMax-M2.5 | MiniMax | 75.8 | source_rank=21；verified=False；external_source=True |
| 22 | ornith-ai/Ornith-1.0-35B | Ornith | 75.6 | source_rank=22；verified=False；external_source=True |
| 23 | mindlab-research/Macaron-V1-Tall | Mind Lab | 75.4 | source_rank=23；verified=False；external_source=False |
| 24 | Multilingual-Multimodal-NLP/IndustrialCoder | Multilingual-Multimodal-NLP | 74.8 | source_rank=24；verified=False；external_source=True |
| 25 | poolside/Laguna-M.1 | Poolside | 74.6 | source_rank=25；verified=False；external_source=False |
| 26 | stepfun-ai/Step-3.5-Flash | StepFun | 74.4 | source_rank=26；verified=False；external_source=True |
| 27 | tencent/Hy3-preview | Tencent | 74.4 | source_rank=27；verified=False；external_source=False |
| 28 | RecursiveSI/flint | Recursive Superintelligence, Inc. | 74.2 | source_rank=28；verified=False；external_source=False |
| 29 | MiniMaxAI/MiniMax-M2.1 | MiniMax | 74 | source_rank=29；verified=False；external_source=False |
| 30 | inclusionAI/Ring-2.6-1T | inclusionAI | 74 | source_rank=30；verified=False；external_source=False |

---

### 代码与软件工程·ScaleAI/SWE-bench_Pro

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/ScaleAI/SWE-bench_Pro)
- **口径/说明**：榜上共 55 条提交 / 55 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | PCL-RSI-lab/Seshat-agent | PCL-RSI-Lab | 94.94 | source_rank=1；verified=False；external_source=True |
| 2 | inclusionAI/Ling-3.1-flash | inclusionAI | 68.74 | source_rank=2；verified=False；external_source=False |
| 3 | Qwen/Qwen3.8-2.4T-A95B | Qwen | 67.7 | source_rank=3；verified=False；external_source=False |
| 4 | reflection/Beam-1.0-501B-A23B | Reflection | 66.1 | source_rank=4；verified=False；external_source=False |
| 5 | tencent/Hy4-preview | Tencent | 65.7 | source_rank=5；verified=False；external_source=False |
| 6 | ornith-ai/Ornith-1.5-397B | Ornith | 65.1 | source_rank=6；verified=False；external_source=False |
| 7 | nitrai-research/Moderato-V1-Pro | NitrAI | 63.3 | source_rank=7；verified=False；external_source=False |
| 8 | Qwen/Qwen3.8-Flash-Next | Qwen | 62.5 | source_rank=8；verified=False；external_source=False |
| 9 | ornith-ai/Ornith-1.0-397B | Ornith | 62.2 | source_rank=9；verified=False；external_source=True |
| 10 | zai-org/GLM-5.2 | Z.ai | 62.1 | source_rank=10；verified=False；external_source=False |
| 11 | Qwen/Qwen3.8-27B | Qwen | 61.7 | source_rank=11；verified=False；external_source=False |
| 12 | internlm/Intern-S2-Preview-397B | Intern Large Models | 61.56 | source_rank=12；verified=False；external_source=True |
| 13 | nex-agi/Nex-N2.5-Pro | Nex AGI | 61.2 | source_rank=13；verified=False；external_source=False |
| 14 | dots-studio/dots3-note-prev | dots studio | 61 | source_rank=14；verified=False；external_source=False |
| 15 | ornith-ai/Ornith-1.5-35B-A3B | Ornith | 59.6 | source_rank=15；verified=False；external_source=False |
| 16 | internlm/Atria-Dawn-Preview | Intern Large Models | 59.6 | source_rank=16；verified=False；external_source=False |
| 17 | meituan-longcat/LongCat-2.0 | LongCat | 59.5 | source_rank=17；verified=False；external_source=False |
| 18 | poolside/Laguna-S-2.1 | Poolside | 59.4 | source_rank=18；verified=False；external_source=False |
| 19 | MiniMaxAI/MiniMax-M3 | MiniMax | 59 | source_rank=19；verified=False；external_source=False |
| 20 | moonshotai/Kimi-K2.6 | Moonshot AI | 58.6 | source_rank=20；verified=False；external_source=False |
| 21 | zai-org/GLM-5.1 | Z.ai | 58.4 | source_rank=21；verified=False；external_source=False |
| 22 | INCModel3/GLM-5.1-MXFP4-Mixed-CT-AutoRound | INC Optimized Models 3 | 58.4 | source_rank=22；verified=False；external_source=True |
| 23 | tencent/Hy3 | Tencent | 57.9 | source_rank=23；verified=False；external_source=False |
| 24 | XiaomiMiMo/MiMo-V2.5-Pro | Xiaomi MiMo | 57.2 | source_rank=24；verified=False；external_source=False |
| 25 | inclusionAI/Ling-3.0-flash | inclusionAI | 56.6 | source_rank=25；verified=False；external_source=False |
| 26 | stepfun-ai/Step-3.7-Flash | StepFun | 56.3 | source_rank=26；verified=False；external_source=False |
| 27 | MiniMaxAI/MiniMax-M2.7 | MiniMax | 56.2 | source_rank=27；verified=False；external_source=False |
| 28 | XiaomiMiMo/MiMo-V2.5 | Xiaomi MiMo | 56.1 | source_rank=28；verified=False；external_source=False |
| 29 | thinkingmachines/Inkling-Small | Thinking Machines Lab | 55.9 | source_rank=29；verified=False；external_source=False |
| 30 | MiniMaxAI/MiniMax-M2.5 | MiniMax | 55.4 | source_rank=30；verified=False；external_source=False |

---

### 科学与知识·TIGER-Lab/MMLU-Pro

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro)
- **口径/说明**：榜上共 163 条提交 / 163 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | internlm/Intern-S2-Preview-397B | Intern Large Models | 89.75 | source_rank=1；verified=False；external_source=True |
| 2 | FINAL-Bench/Darwin-180B-RSI | FINAL_Bench | 88.12 | source_rank=2；verified=False；external_source=False |
| 3 | MiniMaxAI/MiniMax-M2.1 | MiniMax | 88 | source_rank=3；verified=False；external_source=True |
| 4 | internlm/Intern-S2-Preview | Intern Large Models | 88 | source_rank=4；verified=False；external_source=False |
| 5 | Qwen/Qwen3.5-397B-A17B | Qwen | 87.8 | source_rank=5；verified=False；external_source=False |
| 6 | deepseek-ai/DeepSeek-V4-Pro | DeepSeek | 87.5 | source_rank=6；verified=False；external_source=False |
| 7 | moonshotai/Kimi-K2.5 | Moonshot AI | 87.1 | source_rank=7；verified=False；external_source=False |
| 8 | nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16 | NVIDIA | 86.8 | source_rank=8；verified=False；external_source=False |
| 9 | nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-NVFP4 | NVIDIA | 86.8 | source_rank=9；verified=False；external_source=False |
| 10 | Qwen/Qwen3.5-122B-A10B | Qwen | 86.7 | source_rank=10；verified=False；external_source=True |
| 11 | sensenova/SenseNova-U1.5-8B-MoT | SenseNova | 86.67 | source_rank=11；verified=False；external_source=True |
| 12 | internlm/Intern-S1-Pro | Intern Large Models | 86.6 | source_rank=12；verified=False；external_source=True |
| 13 | deepseek-ai/DeepSeek-V4-Flash | DeepSeek | 86.4 | source_rank=13；verified=False；external_source=False |
| 14 | Qwen/Qwen3.6-27B | Qwen | 86.2 | source_rank=14；verified=False；external_source=False |
| 15 | upstage/Solar-Open2-250B | upstage | 86.2 | source_rank=15；verified=False；external_source=False |
| 16 | Qwen/Qwen3.5-27B | Qwen | 86.1 | source_rank=16；verified=False；external_source=True |
| 17 | zai-org/GLM-5 | Z.ai | 86 | source_rank=17；verified=False；external_source=True |
| 18 | Qwen/Qwen3.6-35B-A3B | Qwen | 85.2 | source_rank=18；verified=False；external_source=False |
| 19 | deepseek-ai/DeepSeek-R1-0528 | DeepSeek | 85 | source_rank=19；verified=False；external_source=False |
| 20 | XiaomiMiMo/MiMo-V2-Flash | Xiaomi MiMo | 84.9 | source_rank=20；verified=False；external_source=False |
| 21 | zai-org/GLM-4.5 | Z.ai | 84.6 | source_rank=21；verified=False；external_source=True |
| 22 | stepfun-ai/Step-3.5-Flash | StepFun | 84.4 | source_rank=22；verified=False；external_source=True |
| 23 | sensenova/SenseNova-U1-A3B-MoT | SenseNova | 84.04 | source_rank=23；verified=False；external_source=True |
| 24 | deepseek-ai/DeepSeek-R1 | DeepSeek | 84 | source_rank=24；verified=False；external_source=False |
| 25 | Qwen/Qwen3-VL-235B-A22B-Thinking | Qwen | 83.8 | source_rank=25；verified=False；external_source=False |
| 26 | LGAI-EXAONE/K-EXAONE-236B-A23B | LG AI Research | 83.8 | source_rank=26；verified=False；external_source=False |
| 27 | nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 | NVIDIA | 83.73 | source_rank=27；verified=False；external_source=False |
| 28 | RedHatAI/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 | Red Hat AI | 83.73 | source_rank=28；verified=False；external_source=True |
| 29 | internlm/Intern-S1 | Intern Large Models | 83.5 | source_rank=29；verified=False；external_source=True |
| 30 | openbmb/MiniCPM-V-4.7-35B-A3B | OpenBMB | 83.45 | source_rank=30；verified=False；external_source=False |

---

### 视觉与视频·VCLab-PolyU/OmniCompass

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/VCLab-PolyU/OmniCompass)
- **口径/说明**：榜上共 26 条提交 / 26 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | moonshotai/Kimi-K3.1-Pro | Moonshot AI | 43.5 | source_rank=1；verified=False；external_source=True |
| 2 | moonshotai/Kimi-K3 | Moonshot AI | 39.6 | source_rank=2；verified=False；external_source=True |
| 3 | Qwen/Qwen3.5-397B-A17B | Qwen | 37.2 | source_rank=3；verified=False；external_source=True |
| 4 | Qwen/Qwen3-VL-235B-A22B-Instruct | Qwen | 34.5 | source_rank=4；verified=False；external_source=True |
| 5 | Qwen/Qwen3.5-122B-A10B | Qwen | 33.5 | source_rank=5；verified=False；external_source=True |
| 6 | zai-org/GLM-5.3-Flash | Z.ai | 30.8 | source_rank=6；verified=False；external_source=True |
| 7 | Qwen/Qwen3.8-27B | Qwen | 29.6 | source_rank=7；verified=False；external_source=True |
| 8 | Qwen/Qwen3.5-27B | Qwen | 28.9 | source_rank=8；verified=False；external_source=True |
| 9 | Qwen/Qwen3.6-27B | Qwen | 28.6 | source_rank=9；verified=False；external_source=True |
| 10 | Qwen/Qwen3.6-35B-A3B | Qwen | 28.5 | source_rank=10；verified=False；external_source=True |
| 11 | deepseek-ai/DeepSeek-V4.1-Flash-1017 | DeepSeek | 28 | source_rank=11；verified=False；external_source=True |
| 12 | Qwen/Qwen3.5-35B-A3B | Qwen | 27.1 | source_rank=12；verified=False；external_source=True |
| 13 | Qwen/Qwen3.5-9B | Qwen | 27 | source_rank=13；verified=False；external_source=True |
| 14 | deepseek-ai/DeepSeek-V4.1-Flash | DeepSeek | 26.5 | source_rank=14；verified=False；external_source=True |
| 15 | openbmb/MiniCPM-V-4.7-35B-A3B | OpenBMB | 26.3 | source_rank=15；verified=False；external_source=True |
| 16 | Qwen/Qwen3-VL-8B-Instruct | Qwen | 26.1 | source_rank=16；verified=False；external_source=True |
| 17 | XiaomiMiMo/MiMo-V2.5 | Xiaomi MiMo | 25.5 | source_rank=17；verified=False；external_source=True |
| 18 | Qwen/Qwen3.5-4B | Qwen | 24.3 | source_rank=18；verified=False；external_source=True |
| 19 | MCG-NJU/TimeLens2-8B | Multimedia Computing Group-Nanjing University | 24.2 | source_rank=19；verified=False；external_source=True |
| 20 | Qwen/Qwen3-VL-30B-A3B-Instruct | Qwen | 23.6 | source_rank=20；verified=False；external_source=True |
| 21 | TencentARC/TimeLens-8B | ARC Lab, Tencent | 23.6 | source_rank=21；verified=False；external_source=True |
| 22 | Qwen/Qwen3-VL-4B-Instruct | Qwen | 23.3 | source_rank=22；verified=False；external_source=True |
| 23 | OpenGVLab/InternVL3_5-38B | OpenGVLab | 21.3 | source_rank=23；verified=False；external_source=True |
| 24 | lmms-lab-encoder/LLaVA-OneVision-2-8B-Instruct | LMMs-Lab-Encoder | 20.4 | source_rank=24；verified=False；external_source=True |
| 25 | lmms-lab/LLaVA-Video-7B-Qwen2 | LMMs-Lab | 15.7 | source_rank=25；verified=False；external_source=True |
| 26 | lmms-lab/llava-onevision-qwen2-7b-ov | LMMs-Lab | 14.8 | source_rank=26；verified=False；external_source=True |

---

### 长程 Agent·VLABench/vlabench_primitive_ft_lerobot_video

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/VLABench/vlabench_primitive_ft_lerobot_video)
- **口径/说明**：榜上共 1 条提交 / 1 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | nvidia/GR00T-N1-2B | NVIDIA | 39.7 | source_rank=1；verified=False；external_source=True |

---

### 长程 Agent·actava/chi-bench

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/actava/chi-bench)
- **口径/说明**：榜上共 3 条提交 / 3 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | zai-org/GLM-5.1 | Z.ai | 18.7 | source_rank=1；verified=False；external_source=True |
| 2 | moonshotai/Kimi-K2.6 | Moonshot AI | 15.6 | source_rank=2；verified=False；external_source=True |
| 3 | deepseek-ai/DeepSeek-V4-Pro | DeepSeek | 14.2 | source_rank=3；verified=False；external_source=True |

---

### 长程 Agent·agents-last-exam/agents-last-exam

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/agents-last-exam/agents-last-exam)
- **口径/说明**：榜上共 10 条提交 / 9 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | moonshotai/Kimi-K3.1-Pro | Moonshot AI | 43.2 | source_rank=1；verified=False；external_source=False |
| 2 | deepseek-ai/DeepSeek-V4.1-Flash-1017 | DeepSeek | 35.4 | source_rank=2；verified=False；external_source=False |
| 3 | XiaomiMiMo/MiMo-V2.6-Pro-RL | Xiaomi MiMo | 31.6 | source_rank=3；verified=False；external_source=False |
| 4 | MiniMaxAI/MiniMax-M3.1-Flash | MiniMax | 29.6 | source_rank=4；verified=False；external_source=False |
| 5 | moonshotai/Kimi-K3 | Moonshot AI | 28.2895 | source_rank=5；verified=False；external_source=True |
| 6 | XiaomiMiMo/MiMo-V2.6-Flash-RL | Xiaomi MiMo | 27.6 | source_rank=6；verified=False；external_source=False |
| 7 | Qwen/Qwen3.8-Flash-Next | Qwen | 24.3 | source_rank=8；verified=False；external_source=False |
| 8 | Qwen/Qwen3.8-27B | Qwen | 20.3947 | source_rank=9；verified=False；external_source=True |
| 9 | deepseek-ai/DeepSeek-V4-Pro | DeepSeek | 12.3904 | source_rank=10；verified=False；external_source=True |

---

### 文档与 OCR·allenai/olmOCR-bench

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/allenai/olmOCR-bench)
- **口径/说明**：榜上共 24 条提交 / 24 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | SoMarkAI/OXR-1.0 | SoMark | 87.84 | source_rank=1；verified=False；external_source=False |
| 2 | infly/Infinity-Parser2-Pro | inftech.ai | 87.6 | source_rank=2；verified=False；external_source=True |
| 3 | ProKope-AI/ProKope-4B-Eagle-Eye | ProKope-AI | 87.06 | source_rank=3；verified=False；external_source=False |
| 4 | lightonai/LightOnOCR-3-4B | LightOn AI | 86.3 | source_rank=4；verified=False；external_source=True |
| 5 | datalab-to/chandra-ocr-2 | Datalab | 85.8 | source_rank=5；verified=False；external_source=False |
| 6 | lightonai/LightOnOCR-3-0.8B | LightOn AI | 85.5 | source_rank=6；verified=False；external_source=True |
| 7 | lightonai/LightOnOCR-3-1B | LightOn AI | 84.5 | source_rank=7；verified=False；external_source=True |
| 8 | dots-studio/dots.mocr | dots studio | 83.9 | source_rank=8；verified=False；external_source=True |
| 9 | datalab-to/surya-ocr-2.5 | Datalab | 83.7 | source_rank=9；verified=False；external_source=False |
| 10 | jinaai/jina-ocr-v1 | Jina AI | 83.4 | source_rank=10；verified=False；external_source=True |
| 11 | datalab-to/surya-ocr-2 | Datalab | 83.3 | source_rank=11；verified=False；external_source=False |
| 12 | onnx-community/Surya-Ocr-2-Onnx | ONNX Community | 83.3 | source_rank=12；verified=False；external_source=True |
| 13 | lightonai/LightOnOCR-2-1B | LightOn AI | 83.2 | source_rank=13；verified=False；external_source=True |
| 14 | datalab-to/chandra | Datalab | 83.1 | source_rank=14；verified=False；external_source=True |
| 15 | infly/Infinity-Parser-7B | inftech.ai | 82.5 | source_rank=15；verified=False；external_source=True |
| 16 | tiiuae/Falcon-OCR | Technology Innovation Institute | 80.3 | source_rank=16；verified=False；external_source=False |
| 17 | baidu/Qianfan-OCR | BAIDU | 79.8 | source_rank=17；verified=False；external_source=True |
| 18 | dots-studio/dots.ocr | dots studio | 79.1 | source_rank=18；verified=False；external_source=True |
| 19 | deepseek-ai/DeepSeek-OCR-2 | DeepSeek | 76.3 | source_rank=19；verified=False；external_source=True |
| 20 | lightonai/LightOnOCR-1B-1025 | LightOn AI | 76.1 | source_rank=20；verified=False；external_source=True |
| 21 | deepseek-ai/DeepSeek-OCR | DeepSeek | 75.7 | source_rank=21；verified=False；external_source=True |
| 22 | opendatalab/MinerU2.5-2509-1.2B | OpenDataLab | 75.2 | source_rank=22；verified=False；external_source=True |
| 23 | zai-org/GLM-OCR | Z.ai | 75.2 | source_rank=23；verified=False；external_source=False |
| 24 | small-models-for-glam/kraken-ppocrv6-medium | Small Models for GLAM | 36.7741 | source_rank=24；verified=False；external_source=True |

---

### 终端与技能 Agent·benchflow/skillsbench

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/benchflow/skillsbench)
- **口径/说明**：榜上共 12 条提交 / 12 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | inclusionAI/Ling-3.1-flash | inclusionAI | 68.7 | source_rank=1；verified=False；external_source=False |
| 2 | tencent/Hy4-preview | Tencent | 62.9 | source_rank=2；verified=False；external_source=False |
| 3 | zai-org/GLM-5.1 | Z.ai | 58.4 | source_rank=3；verified=False；external_source=True |
| 4 | tencent/Hy3 | Tencent | 55.3 | source_rank=4；verified=False；external_source=False |
| 5 | moonshotai/Kimi-K2.6 | Moonshot AI | 54 | source_rank=5；verified=False；external_source=True |
| 6 | MiniMaxAI/MiniMax-M3 | MiniMax | 53 | source_rank=6；verified=False；external_source=True |
| 7 | dots-studio/dots3-note-prev | dots studio | 52.8 | source_rank=7；verified=False；external_source=False |
| 8 | deepseek-ai/DeepSeek-V4-Pro | DeepSeek | 50.1 | source_rank=8；verified=False；external_source=True |
| 9 | Qwen/Qwen3.6-27B | Qwen | 48.2 | source_rank=9；verified=False；external_source=False |
| 10 | deepseek-ai/DeepSeek-V4-Flash | DeepSeek | 44.7 | source_rank=10；verified=False；external_source=True |
| 11 | meta-models/Muse-Glimmer-30B | Meta Inc. | 44.3 | source_rank=11；verified=False；external_source=False |
| 12 | MiniMaxAI/MiniMax-M2.7 | MiniMax | 34.9 | source_rank=12；verified=False；external_source=True |

---

### 科学与知识·cais/hle

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/cais/hle)
- **口径/说明**：榜上共 103 条提交 / 70 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | moonshotai/Kimi-K3.1-Pro | Moonshot AI | 70 | source_rank=1；verified=False；external_source=False |
| 2 | deepseek-ai/DeepSeek-V4.1-Flash | DeepSeek | 63.9 | source_rank=2；verified=False；external_source=False |
| 3 | zai-org/GLM-5.3 | Z.ai | 62.5 | source_rank=3；verified=False；external_source=False |
| 4 | meta-models/Muse-Spark-Open-816B-A42B | Meta Inc. | 61 | source_rank=4；verified=False；external_source=False |
| 5 | ornith-ai/Ornith-1.5-397B | Ornith | 56.1 | source_rank=5；verified=False；external_source=False |
| 6 | moonshotai/Kimi-K3 | Moonshot AI | 56 | source_rank=6；verified=False；external_source=False |
| 7 | tencent/Hy4-preview | Tencent | 55.4 | source_rank=7；verified=False；external_source=False |
| 8 | zai-org/GLM-5.3-Flash | Z.ai | 55.3 | source_rank=8；verified=False；external_source=False |
| 9 | inference-optimization/GLM-5.3-Flash-MXFP4xFP8 | Inference Optimization | 55.3 | source_rank=9；verified=False；external_source=True |
| 10 | zai-org/GLM-5.2 | Z.ai | 54.7 | source_rank=10；verified=False；external_source=False |
| 11 | moonshotai/Kimi-K2.6 | Moonshot AI | 54 | source_rank=11；verified=False；external_source=False |
| 12 | tencent/Hy3 | Tencent | 53.2 | source_rank=12；verified=False；external_source=False |
| 13 | dots-studio/dots3-note-prev | dots studio | 52.6 | source_rank=13；verified=False；external_source=False |
| 14 | zai-org/GLM-5.1 | Z.ai | 52.3 | source_rank=14；verified=False；external_source=False |
| 15 | INCModel3/GLM-5.1-MXFP4-Mixed-CT-AutoRound | INC Optimized Models 3 | 52.3 | source_rank=15；verified=False；external_source=True |
| 16 | reflection/Beam-1.0-501B-A23B | Reflection | 51.1 | source_rank=16；verified=False；external_source=False |
| 17 | zai-org/GLM-5 | Z.ai | 50.4 | source_rank=18；verified=False；external_source=False |
| 18 | moonshotai/Kimi-K2.5 | Moonshot AI | 50.2 | source_rank=19；verified=False；external_source=False |
| 19 | Qwen/Qwen3.5-27B | Qwen | 48.5 | source_rank=20；verified=False；external_source=False |
| 20 | Qwen/Qwen3.5-397B-A17B | Qwen | 48.3 | source_rank=21；verified=False；external_source=False |
| 21 | stepfun-ai/Step-3.7-Flash | StepFun | 48.1 | source_rank=22；verified=False；external_source=False |
| 22 | XiaomiMiMo/MiMo-V2.5-Pro | Xiaomi MiMo | 48 | source_rank=23；verified=False；external_source=False |
| 23 | InternScience/Agents-A1 | Intern Science | 47.6 | source_rank=24；verified=False；external_source=False |
| 24 | Qwen/Qwen3.5-122B-A10B | Qwen | 47.5 | source_rank=25；verified=False；external_source=False |
| 25 | thinkingmachines/Inkling | Thinking Machines Lab | 46 | source_rank=26；verified=False；external_source=False |
| 26 | moonshotai/Kimi-K2-Thinking | Moonshot AI | 44.9 | source_rank=27；verified=False；external_source=False |
| 27 | deepseek-ai/DeepSeek-V4.1-Flash-1017 | DeepSeek | 44 | source_rank=29；verified=False；external_source=False |
| 28 | Qwen/Qwen3.8-2.4T-A95B | Qwen | 43.6 | source_rank=30；verified=False；external_source=False |
| 29 | MiniMaxAI/MiniMax-M3.1-Flash | MiniMax | 43.4 | source_rank=32；verified=False；external_source=False |
| 30 | zai-org/GLM-4.7 | Z.ai | 42.8 | source_rank=33；verified=False；external_source=False |

---

### 长程 Agent·claw-eval/Claw-Eval

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/claw-eval/Claw-Eval)
- **口径/说明**：榜上共 22 条提交 / 21 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | ornith-ai/Ornith-1.5-397B | Ornith | 81.4 | source_rank=1；verified=False；external_source=False |
| 2 | ornith-ai/Ornith-1.0-397B | Ornith | 77.1 | source_rank=2；verified=False；external_source=True |
| 3 | MiniMaxAI/MiniMax-M3 | MiniMax | 74.5 | source_rank=3；verified=False；external_source=False |
| 4 | dots-studio/dots3-note-prev | dots studio | 73.4 | source_rank=4；verified=False；external_source=False |
| 5 | ornith-ai/Ornith-1.5-35B-A3B | Ornith | 72.5 | source_rank=5；verified=False；external_source=False |
| 6 | ornith-ai/Ornith-1.0-35B | Ornith | 69.8 | source_rank=6；verified=False；external_source=True |
| 7 | ornith-ai/Ornith-1.5-9B | Ornith | 66.5 | source_rank=7；verified=False；external_source=False |
| 8 | XiaomiMiMo/MiMo-V2.5-Pro | Xiaomi MiMo | 64 | source_rank=8；verified=False；external_source=True |
| 9 | inclusionAI/Ring-2.6-1T | inclusionAI | 63.82 | source_rank=9；verified=False；external_source=False |
| 10 | ornith-ai/Ornith-1.0-9B | Ornith | 63.1 | source_rank=10；verified=False；external_source=True |
| 11 | zai-org/GLM-5.1 | Z.ai | 62.7 | source_rank=11；verified=False；external_source=True |
| 12 | INCModel3/GLM-5.1-MXFP4-Mixed-CT-AutoRound | INC Optimized Models 3 | 62.7 | source_rank=12；verified=False；external_source=True |
| 13 | XiaomiMiMo/MiMo-V2.5 | Xiaomi MiMo | 62.1 | source_rank=13；verified=False；external_source=True |
| 14 | moonshotai/Kimi-K2.6 | Moonshot AI | 61.5 | source_rank=14；verified=False；external_source=True |
| 15 | deepseek-ai/DeepSeek-V4-Pro | DeepSeek | 58.4 | source_rank=15；verified=False；external_source=True |
| 16 | openpangu/openPangu-2.0-Flash | openPangu | 58.2 | source_rank=16；verified=False；external_source=False |
| 17 | Qwen/Qwen3.5-397B-A17B | Qwen | 57.8 | source_rank=17；verified=False；external_source=True |
| 18 | deepseek-ai/DeepSeek-V4-Flash | DeepSeek | 57.8 | source_rank=18；verified=False；external_source=True |
| 19 | moonshotai/Kimi-K2.5 | Moonshot AI | 52.8 | source_rank=20；verified=False；external_source=True |
| 20 | MiniMaxAI/MiniMax-M2.7 | MiniMax | 49.7 | source_rank=21；verified=False；external_source=True |
| 21 | nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 | NVIDIA | 6.8 | source_rank=22；verified=False；external_source=True |

---

### 代码与软件工程·collinear-ai/cwe-bench

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/collinear-ai/cwe-bench)
- **口径/说明**：榜上共 4 条提交 / 4 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | deepseek-ai/DeepSeek-V4.1-Flash-1017 | DeepSeek | 57 | source_rank=1；verified=False；external_source=True |
| 2 | tencent/Hy4-preview | Tencent | 52 | source_rank=2；verified=False；external_source=True |
| 3 | mistralai/Mistral-Large-4-1T-A52B | Mistral | 46.3 | source_rank=3；verified=False；external_source=True |
| 4 | zai-org/GLM-5.3 | Z.ai | 44 | source_rank=4；verified=False；external_source=True |

---

### 长程 Agent·collinear-ai/yc-bench

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/collinear-ai/yc-bench)
- **口径/说明**：榜上共 10 条提交 / 10 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | MiniMaxAI/MiniMax-M3 | MiniMax | 2100000 | source_rank=1；verified=False；external_source=False |
| 2 | zai-org/GLM-5.1 | Z.ai | 1510772 | source_rank=2；verified=False；external_source=True |
| 3 | zai-org/GLM-5 | Z.ai | 1208190 | source_rank=3；verified=False；external_source=True |
| 4 | deepseek-ai/DeepSeek-V4-Pro | DeepSeek | 1066426 | source_rank=4；verified=False；external_source=True |
| 5 | moonshotai/Kimi-K2.6 | Moonshot AI | 511137 | source_rank=5；verified=False；external_source=True |
| 6 | moonshotai/Kimi-K2.5 | Moonshot AI | 408822 | source_rank=6；verified=False；external_source=True |
| 7 | zai-org/GLM-4.7 | Z.ai | 398410 | source_rank=7；verified=False；external_source=True |
| 8 | MiniMaxAI/MiniMax-M2.5 | MiniMax | 230465 | source_rank=8；verified=False；external_source=True |
| 9 | Qwen/Qwen3.5-397B-A17B | Qwen | 90787 | source_rank=9；verified=False；external_source=True |
| 10 | Qwen/Qwen3.5-122B-A10B | Qwen | 0 | source_rank=10；verified=False；external_source=True |

---

### 法律·crosbylegal/RedlineBench

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/crosbylegal/RedlineBench)
- **口径/说明**：榜上共 15 条提交 / 15 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | crosbylegal/gemini-4-argon | Crosby | 59.5 | source_rank=1；verified=False；external_source=True |
| 2 | crosbylegal/claude-opus-5 | Crosby | 56.9 | source_rank=2；verified=False；external_source=True |
| 3 | crosbylegal/gpt-5.6-sol | Crosby | 56.2 | source_rank=3；verified=False；external_source=True |
| 4 | crosbylegal/gpt-5.6-luna | Crosby | 55.5 | source_rank=4；verified=False；external_source=True |
| 5 | crosbylegal/gemini-3.8-flash | Crosby | 55.2 | source_rank=5；verified=False；external_source=True |
| 6 | crosbylegal/claude-opus-5-5 | Crosby | 53.5 | source_rank=6；verified=False；external_source=True |
| 7 | crosbylegal/gemini-3.6-flash | Crosby | 51 | source_rank=7；verified=False；external_source=True |
| 8 | crosbylegal/gpt-5.5 | Crosby | 50.5 | source_rank=8；verified=False；external_source=True |
| 9 | moonshotai/Kimi-K3 | Moonshot AI | 49.3 | source_rank=9；verified=False；external_source=False |
| 10 | crosbylegal/gpt-5.6-terra | Crosby | 49.3 | source_rank=10；verified=False；external_source=True |
| 11 | reflection/Beam-1.0-501B-A23B-FP8 | Reflection | 48.5 | source_rank=11；verified=False；external_source=False |
| 12 | crosbylegal/claude-fable-5 | Crosby | 47.3 | source_rank=12；verified=False；external_source=True |
| 13 | zai-org/GLM-5.2 | Z.ai | 45.7 | source_rank=13；verified=False；external_source=False |
| 14 | crosbylegal/gemini-3.5-flash | Crosby | 45.1 | source_rank=14；verified=False；external_source=True |
| 15 | crosbylegal/claude-opus-4-8 | Crosby | 44.4 | source_rank=15；verified=False；external_source=True |

---

### 代码与软件工程·datacurve/deep-swe

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/datacurve/deep-swe)
- **口径/说明**：榜上共 33 条提交 / 33 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | PCL-RSI-lab/Seshat-agent | PCL-RSI-Lab | 90.3 | source_rank=1；verified=False；external_source=True |
| 2 | deepseek-ai/DeepSeek-V4.1-Flash-1017 | DeepSeek | 77 | source_rank=2；verified=False；external_source=False |
| 3 | moonshotai/Kimi-K3.1-Pro | Moonshot AI | 75.5 | source_rank=3；verified=False；external_source=False |
| 4 | deepseek-ai/DeepSeek-V4.1-Flash | DeepSeek | 74.2 | source_rank=4；verified=False；external_source=False |
| 5 | MiniMaxAI/MiniMax-M3.1-Flash | MiniMax | 73.7 | source_rank=5；verified=False；external_source=False |
| 6 | XiaomiMiMo/MiMo-V2.6-Pro-RL | Xiaomi MiMo | 71.9 | source_rank=6；verified=False；external_source=False |
| 7 | mindlab-research/Macaron-V1.1 | Mind Lab | 71.7 | source_rank=7；verified=False；external_source=False |
| 8 | XiaomiMiMo/MiMo-V2.6-Flash-RL | Xiaomi MiMo | 67.9 | source_rank=8；verified=False；external_source=False |
| 9 | stepfun-ai/Step-5-Preview | StepFun | 67.7 | source_rank=9；verified=False；external_source=False |
| 10 | moonshotai/Kimi-K3 | Moonshot AI | 67.5 | source_rank=10；verified=False；external_source=False |
| 11 | zai-org/GLM-5.3 | Z.ai | 66.9 | source_rank=11；verified=False；external_source=False |
| 12 | tencent/Hy4-preview | Tencent | 64.3 | source_rank=12；verified=False；external_source=False |
| 13 | zai-org/GLM-5.3-Flash | Z.ai | 63.4 | source_rank=13；verified=False；external_source=False |
| 14 | inference-optimization/GLM-5.3-Flash-MXFP4xFP8 | Inference Optimization | 63.4 | source_rank=14；verified=False；external_source=True |
| 15 | deepseek-ai/DeepSeek-V4-Pro-0813 | DeepSeek | 62.7 | source_rank=15；verified=False；external_source=False |
| 16 | meta-models/Muse-Spark-Open-816B-A42B | Meta Inc. | 60 | source_rank=16；verified=False；external_source=False |
| 17 | inclusionAI/Ling-3.1-flash | inclusionAI | 59.7 | source_rank=17；verified=False；external_source=False |
| 18 | deepseek-ai/DeepSeek-V4-Flash-Vision-Exp | DeepSeek | 59.3 | source_rank=18；verified=False；external_source=False |
| 19 | Qwen/Qwen3.8-Flash-Next | Qwen | 58.7 | source_rank=19；verified=False；external_source=False |
| 20 | mindlab-research/Macaron-V1-Venti | Mind Lab | 58.4 | source_rank=20；verified=False；external_source=False |
| 21 | mindlab-research/Macaron-V1-Coding-Venti | Mind Lab | 58.4 | source_rank=21；verified=False；external_source=False |
| 22 | Qwen/Qwen3.8-2.4T-A95B | Qwen | 56.6 | source_rank=22；verified=False；external_source=False |
| 23 | ornith-ai/Ornith-1.5-397B | Ornith | 56 | source_rank=23；verified=False；external_source=False |
| 24 | nex-agi/Nex-N2.5-Pro | Nex AGI | 55.8 | source_rank=24；verified=False；external_source=False |
| 25 | deepseek-ai/DeepSeek-V4-Flash-0731 | DeepSeek | 54.4 | source_rank=25；verified=False；external_source=False |
| 26 | nitrai-research/Moderato-V1-Pro | NitrAI | 53.2 | source_rank=26；verified=False；external_source=False |
| 27 | zai-org/GLM-5.2 | Z.ai | 46.2 | source_rank=27；verified=False；external_source=False |
| 28 | reflection/Beam-1.0-501B-A23B | Reflection | 43.3 | source_rank=28；verified=False；external_source=False |
| 29 | Qwen/Qwen3.8-27B | Qwen | 42.2 | source_rank=29；verified=False；external_source=False |
| 30 | poolside/Laguna-S-2.1 | Poolside | 40.4 | source_rank=30；verified=False；external_source=False |

---

### 视觉与视频·facebook/mmi

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/facebook/mmi)
- **口径/说明**：榜上共 5 条提交 / 5 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | meta-models/Muse-Spark-Open-816B-A42B | Meta Inc. | 15.55 | source_rank=1；verified=False；external_source=True |
| 2 | Qwen/Qwen3-Omni-30B-A3B-Instruct | Qwen | 13.54 | source_rank=2；verified=False；external_source=True |
| 3 | meta-models/Muse-Glimmer-30B | Meta Inc. | 11.58 | source_rank=3；verified=False；external_source=True |
| 4 | Qwen/Qwen3.8-27B | Qwen | 11.46 | source_rank=4；verified=False；external_source=True |
| 5 | microsoft/Phi-4-multimodal-instruct | Microsoft | 7.47 | source_rank=5；verified=False；external_source=True |

---

### 科学与知识·google/physical-engineerings-last-exam

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/google/physical-engineerings-last-exam)
- **口径/说明**：榜上共 7 条提交 / 7 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | zai-org/GLM-5.2 | Z.ai | 26 | source_rank=1；verified=False；external_source=True |
| 2 | deepseek-ai/DeepSeek-V4.1-Flash | DeepSeek | 17 | source_rank=2；verified=False；external_source=True |
| 3 | Qwen/Qwen3-Coder-480B-A35B-Instruct | Qwen | 6.1 | source_rank=3；verified=False；external_source=True |
| 4 | moonshotai/Kimi-K2-Thinking | Moonshot AI | 5.7 | source_rank=4；verified=False；external_source=True |
| 5 | MiniMaxAI/MiniMax-M2 | MiniMax | 4.8 | source_rank=5；verified=False；external_source=True |
| 6 | openai/gpt-oss-120b | OpenAI | 3.8 | source_rank=6；verified=False；external_source=True |
| 7 | Qwen/Qwen3-Next-80B-A3B-Instruct | Qwen | 2.6 | source_rank=7；verified=False；external_source=True |

---

### 终端与技能 Agent·harborframework/terminal-bench

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/harborframework/terminal-bench)
- **口径/说明**：榜上共 16 条提交 / 16 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | moonshotai/Kimi-K3.1-Pro | Moonshot AI | 65.7 | source_rank=1；verified=False；external_source=False |
| 2 | inclusionAI/Ling-3.1-flash | inclusionAI | 46.03 | source_rank=2；verified=False；external_source=False |
| 3 | deepseek-ai/DeepSeek-V4.1-Flash-1017 | DeepSeek | 42.3 | source_rank=3；verified=False；external_source=False |
| 4 | zai-org/GLM-5.3 | Z.ai | 41.9 | source_rank=4；verified=False；external_source=True |
| 5 | mistralai/Mistral-Large-4-1T-A52B | Mistral | 41 | source_rank=5；verified=False；external_source=True |
| 6 | MiniMaxAI/MiniMax-M3.1-Flash | MiniMax | 38.1 | source_rank=6；verified=False；external_source=False |
| 7 | XiaomiMiMo/MiMo-V2.6-Pro-RL | Xiaomi MiMo | 34.9 | source_rank=7；verified=False；external_source=False |
| 8 | stepfun-ai/Step-5-Preview | StepFun | 33.3 | source_rank=8；verified=False；external_source=False |
| 9 | inclusionAI/Ling-3.1-flash-1019 | inclusionAI | 32.8 | source_rank=9；verified=False；external_source=True |
| 10 | deepseek-ai/DeepSeek-V4.1-Flash | DeepSeek | 31.2 | source_rank=10；verified=False；external_source=False |
| 11 | XiaomiMiMo/MiMo-V2.6-Flash-RL | Xiaomi MiMo | 28.8 | source_rank=11；verified=False；external_source=False |
| 12 | Qwen/Qwen3.8-27B | Qwen | 5.6 | source_rank=12；verified=False；external_source=True |
| 13 | reflection/Beam-1.0-501B-A23B | Reflection | 3 | source_rank=13；verified=False；external_source=True |
| 14 | XiaomiMiMo/MiMo-V2.5-Pro | Xiaomi MiMo | 1.5 | source_rank=14；verified=False；external_source=True |
| 15 | IFM/K2-Horizon-375B-A23B | Institute of Foundation Models | 1.5 | source_rank=15；verified=False；external_source=True |
| 16 | thinkingmachines/Inkling | Thinking Machines Lab | 1 | source_rank=16；verified=False；external_source=True |

---

### 终端与技能 Agent·harborframework/terminal-bench-2.0

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/harborframework/terminal-bench-2.0)
- **口径/说明**：榜上共 44 条提交 / 42 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | mindlab-research/Macaron-V1-Venti | Mind Lab | 87.6 | source_rank=1；verified=False；external_source=False |
| 2 | zai-org/GLM-5.1 | Z.ai | 69 | source_rank=2；verified=False；external_source=False |
| 3 | INCModel3/GLM-5.1-MXFP4-Mixed-CT-AutoRound | INC Optimized Models 3 | 69 | source_rank=3；verified=False；external_source=True |
| 4 | XiaomiMiMo/MiMo-V2.5-Pro | Xiaomi MiMo | 68.4 | source_rank=4；verified=False；external_source=False |
| 5 | deepseek-ai/DeepSeek-V4-Pro | DeepSeek | 67.9 | source_rank=5；verified=False；external_source=False |
| 6 | moonshotai/Kimi-K2.6 | Moonshot AI | 66.7 | source_rank=6；verified=False；external_source=False |
| 7 | XiaomiMiMo/MiMo-V2.5 | Xiaomi MiMo | 65.8 | source_rank=7；verified=False；external_source=False |
| 8 | Qwen/Qwen3.6-27B | Qwen | 59.3 | source_rank=10；verified=False；external_source=False |
| 9 | MiniMaxAI/MiniMax-M2.7 | MiniMax | 57 | source_rank=11；verified=False；external_source=False |
| 10 | deepseek-ai/DeepSeek-V4-Flash | DeepSeek | 56.9 | source_rank=12；verified=False；external_source=False |
| 11 | tencent/Hy3-preview | Tencent | 54.4 | source_rank=13；verified=False；external_source=False |
| 12 | Qwen/Qwen3.5-397B-A17B | Qwen | 52.5 | source_rank=14；verified=False；external_source=False |
| 13 | zai-org/GLM-5 | Z.ai | 52.4 | source_rank=15；verified=False；external_source=True |
| 14 | Qwen/Qwen3.6-35B-A3B | Qwen | 51.5 | source_rank=16；verified=False；external_source=False |
| 15 | stepfun-ai/Step-3.5-Flash | StepFun | 51 | source_rank=17；verified=False；external_source=True |
| 16 | Qwen/Qwen3.5-122B-A10B | Qwen | 49.4 | source_rank=18；verified=False；external_source=False |
| 17 | poolside/Laguna-M.1 | Poolside | 45.8 | source_rank=19；verified=False；external_source=False |
| 18 | moonshotai/Kimi-K2.5 | Moonshot AI | 43.2 | source_rank=20；verified=False；external_source=True |
| 19 | Qwen/Qwen3.5-27B | Qwen | 41.6 | source_rank=21；verified=False；external_source=False |
| 20 | inclusionAI/Ling-2.6-1T | inclusionAI | 40.45 | source_rank=22；verified=False；external_source=True |
| 21 | XiaomiMiMo/MiMo-V2-Flash | Xiaomi MiMo | 38.5 | source_rank=23；verified=False；external_source=False |
| 22 | poolside/Laguna-XS-2.1 | Poolside | 37.5 | source_rank=24；verified=False；external_source=False |
| 23 | Qwen/Qwen3-Coder-Next | Qwen | 36.2 | source_rank=25；verified=False；external_source=False |
| 24 | CohereLabs/North-Mini-Code-1.0 | Cohere Labs | 36 | source_rank=26；verified=False；external_source=False |
| 25 | moonshotai/Kimi-K2-Thinking | Moonshot AI | 35.7 | source_rank=27；verified=False；external_source=True |
| 26 | poolside/Laguna-XS.2 | Poolside | 35.7 | source_rank=28；verified=False；external_source=False |
| 27 | zai-org/GLM-4.7 | Z.ai | 33.4 | source_rank=29；verified=False；external_source=True |
| 28 | microsoft/FrogNano-4B-2609 | Microsoft | 31.1 | source_rank=30；verified=False；external_source=False |
| 29 | nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 | NVIDIA | 31 | source_rank=31；verified=False；external_source=False |
| 30 | RedHatAI/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 | Red Hat AI | 31 | source_rank=32；verified=False；external_source=True |

---

### 终端与技能 Agent·harborframework/terminal-bench-2.1

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/harborframework/terminal-bench-2.1)
- **口径/说明**：榜上共 44 条提交 / 38 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | deepseek-ai/DeepSeek-V4.1-Flash | DeepSeek | 90.6 | source_rank=1；verified=False；external_source=False |
| 2 | XiaomiMiMo/MiMo-V2.6-Pro-RL | Xiaomi MiMo | 89.9 | source_rank=2；verified=False；external_source=False |
| 3 | zai-org/GLM-5.3 | Z.ai | 88.2 | source_rank=3；verified=False；external_source=False |
| 4 | deepseek-ai/DeepSeek-V4-Pro-0813 | DeepSeek | 87.9 | source_rank=4；verified=False；external_source=False |
| 5 | XiaomiMiMo/MiMo-V2.6-Flash-RL | Xiaomi MiMo | 87.6 | source_rank=5；verified=False；external_source=False |
| 6 | Qwen/Qwen3.8-2.4T-A95B | Qwen | 86.6 | source_rank=6；verified=False；external_source=False |
| 7 | ornith-ai/Ornith-1.5-397B | Ornith | 86.1 | source_rank=7；verified=False；external_source=False |
| 8 | tencent/Hy4-preview | Tencent | 85.4 | source_rank=8；verified=False；external_source=False |
| 9 | zai-org/GLM-5.3-Flash | Z.ai | 84.3 | source_rank=10；verified=False；external_source=False |
| 10 | inference-optimization/GLM-5.3-Flash-MXFP4xFP8 | Inference Optimization | 84.3 | source_rank=11；verified=False；external_source=True |
| 11 | deepseek-ai/DeepSeek-V4-Flash-Vision-Exp | DeepSeek | 83.9 | source_rank=12；verified=False；external_source=False |
| 12 | zai-org/GLM-5.2 | Z.ai | 82.7 | source_rank=13；verified=False；external_source=False |
| 13 | deepseek-ai/DeepSeek-V4-Flash-0731 | DeepSeek | 82.7 | source_rank=14；verified=False；external_source=False |
| 14 | nex-agi/Nex-N2.5-Pro | Nex AGI | 82.7 | source_rank=15；verified=False；external_source=False |
| 15 | inclusionAI/Ling-3.1-flash | inclusionAI | 81.18 | source_rank=16；verified=False；external_source=False |
| 16 | reflection/Beam-1.0-501B-A23B | Reflection | 80.1 | source_rank=18；verified=False；external_source=False |
| 17 | nitrai-research/Moderato-V1-Pro | NitrAI | 79.5 | source_rank=19；verified=False；external_source=False |
| 18 | internlm/Atria-Dawn-Preview | Intern Large Models | 78.3 | source_rank=20；verified=False；external_source=False |
| 19 | ornith-ai/Ornith-1.0-397B | Ornith | 78.2 | source_rank=21；verified=False；external_source=False |
| 20 | meta-models/Muse-Spark-Open-816B-A42B | Meta Inc. | 76.4 | source_rank=23；verified=False；external_source=False |
| 21 | dots-studio/dots3-note-prev | dots studio | 75.1 | source_rank=24；verified=False；external_source=False |
| 22 | Qwen/Qwen3.8-27B | Qwen | 73 | source_rank=25；verified=False；external_source=False |
| 23 | tencent/Hy3 | Tencent | 71.7 | source_rank=26；verified=False；external_source=False |
| 24 | meituan-longcat/LongCat-2.0 | LongCat | 70.8 | source_rank=27；verified=False；external_source=False |
| 25 | poolside/Laguna-S-2.1 | Poolside | 70.2 | source_rank=28；verified=False；external_source=False |
| 26 | internlm/Intern-S2-Preview-397B | Intern Large Models | 67.42 | source_rank=29；verified=False；external_source=True |
| 27 | thinkingmachines/Inkling-Small | Thinking Machines Lab | 64.7 | source_rank=30；verified=False；external_source=False |
| 28 | ornith-ai/Ornith-1.0-35B | Ornith | 64.2 | source_rank=31；verified=False；external_source=False |
| 29 | thinkingmachines/Inkling | Thinking Machines Lab | 63.8 | source_rank=32；verified=False；external_source=False |
| 30 | nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 | NVIDIA | 60.67 | source_rank=34；verified=False；external_source=False |

---

### 终端与技能 Agent·harborframework/terminal-bench-science

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/harborframework/terminal-bench-science)
- **口径/说明**：榜上共 9 条提交 / 9 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | moonshotai/Kimi-K3.1-Pro | Moonshot AI | 38.1 | source_rank=1；verified=False；external_source=False |
| 2 | deepseek-ai/DeepSeek-V4.1-Flash-1017 | DeepSeek | 12.9 | source_rank=2；verified=False；external_source=True |
| 3 | zai-org/GLM-5.3 | Z.ai | 9.5 | source_rank=3；verified=False；external_source=True |
| 4 | mistralai/Mistral-Large-4-1T-A52B | Mistral | 4.3 | source_rank=4；verified=False；external_source=True |
| 5 | inclusionAI/Ling-3.1-flash-1019 | inclusionAI | 4.3 | source_rank=5；verified=False；external_source=True |
| 6 | MiniMaxAI/MiniMax-M3.1-Flash | MiniMax | 3.3 | source_rank=6；verified=False；external_source=True |
| 7 | stepfun-ai/Step-5-Preview | StepFun | 2.4 | source_rank=7；verified=False；external_source=True |
| 8 | Qwen/Qwen3.8-27B | Qwen | 0.5 | source_rank=8；verified=False；external_source=True |
| 9 | reflection/Beam-1.0-501B-A23B | Reflection | 0.5 | source_rank=9；verified=False；external_source=True |

---

### 决策与安全·harness-hub/safeagents-judge-bench

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/harness-hub/safeagents-judge-bench)
- **口径/说明**：榜上共 2 条提交 / 2 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | vllm-sr/d3-ultra | vLLM Semantic Router | 0.756 | source_rank=1；verified=False；external_source=True |
| 2 | vllm-sr/d3-turbo | vLLM Semantic Router | 0.718 | source_rank=2；verified=False；external_source=True |

---

### 语音识别·hf-audio/open-asr-leaderboard

- **指标**：分数（越低越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/hf-audio/open-asr-leaderboard)
- **口径/说明**：榜上共 65 条提交 / 65 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Edge0/ARK-ASR-3B | Edge0 | 4.76 | source_rank=1；verified=False；external_source=True |
| 2 | OpenMOSS-Team/MOSS-Transcribe-preview-2B | OpenMOSS | 4.87 | source_rank=2；verified=False；external_source=True |
| 3 | OpenMOSS-Team/MOSS-Transcribe-Diarize | OpenMOSS | 5.17 | source_rank=3；verified=False；external_source=True |
| 4 | hf-audio/MOSS-Transcribe-Diarize-HF | Hugging Face for Audio | 5.17 | source_rank=4；verified=False；external_source=True |
| 5 | moondream/parakeet-ultra | moondream | 5.32 | source_rank=5；verified=False；external_source=False |
| 6 | CohereLabs/cohere-transcribe-03-2026 | Cohere Labs | 5.42 | source_rank=6；verified=False；external_source=True |
| 7 | Edge0/ARK-ASR-0.6B | Edge0 | 5.53 | source_rank=7；verified=False；external_source=True |
| 8 | soundsgoodai/Zipformer-cr-ctc-transducer-XL-290M | SoundsGoodAI | 5.56 | source_rank=8；verified=False；external_source=True |
| 9 | Qwen/Qwen3-ASR-1.7B | Qwen | 5.76 | source_rank=9；verified=False；external_source=True |
| 10 | microsoft/Phi-4-multimodal-instruct | Microsoft | 6.02 | source_rank=10；verified=False；external_source=True |
| 11 | nvidia/parakeet-tdt-0.6b-v2 | NVIDIA | 6.05 | source_rank=11；verified=False；external_source=True |
| 12 | moondream/parakeet-redux | moondream | 6.05 | source_rank=12；verified=False；external_source=False |
| 13 | LiquidAI/LFM3-Audio-2B | Liquid AI | 6.23 | source_rank=13；verified=False；external_source=False |
| 14 | nvidia/canary-1b-flash | NVIDIA | 6.35 | source_rank=14；verified=False；external_source=True |
| 15 | LiquidAI/LFM3-Omni-2B | Liquid AI | 6.36 | source_rank=15；verified=False；external_source=False |
| 16 | kyutai/stt-2.6b-en | Kyutai | 6.4 | source_rank=16；verified=False；external_source=True |
| 17 | Qwen/Qwen3-ASR-0.6B | Qwen | 6.42 | source_rank=17；verified=False；external_source=True |
| 18 | nvidia/canary-1b | NVIDIA | 6.5038 | source_rank=18；verified=False；external_source=True |
| 19 | moonshine-ai/moonshine-streaming-medium | Moonshine AI | 6.66 | source_rank=19；verified=False；external_source=True |
| 20 | soundsgoodai/Zipformer-transducer-XL-290M | SoundsGoodAI | 6.71 | source_rank=20；verified=False；external_source=True |
| 21 | nvidia/parakeet-tdt-1.1b | NVIDIA | 7.015 | source_rank=21；verified=False；external_source=True |
| 22 | zai-org/GLM-ASR-Nano-2512 | Z.ai | 7.03 | source_rank=22；verified=False；external_source=True |
| 23 | Edge0/Audio8-ASR-0.1B | Edge0 | 7.03 | source_rank=23；verified=False；external_source=True |
| 24 | mistralai/Voxtral-Mini-3B-2507 | Mistral | 7.05 | source_rank=24；verified=False；external_source=True |
| 25 | nvidia/canary-180m-flash | NVIDIA | 7.12 | source_rank=25；verified=False；external_source=True |
| 26 | nvidia/parakeet-rnnt-1.1b | NVIDIA | 7.1238 | source_rank=26；verified=False；external_source=True |
| 27 | nvidia/canary-1b-v2 | NVIDIA | 7.15 | source_rank=27；verified=False；external_source=True |
| 28 | distil-whisper/distil-large-v3.5 | Whisper Distillation | 7.21 | source_rank=28；verified=False；external_source=True |
| 29 | espnet/owsm_ctc_v4_1B | ESPnet | 7.42 | source_rank=29；verified=False；external_source=True |
| 30 | openai/whisper-large-v3 | OpenAI | 7.44 | source_rank=30；verified=False；external_source=True |

---

### 终端与技能 Agent·hkust-nlp/Toolathlon

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/hkust-nlp/Toolathlon)
- **口径/说明**：榜上共 18 条提交 / 18 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | XiaomiMiMo/MiMo-V2.6-Pro-RL | Xiaomi MiMo | 76.9 | source_rank=1；verified=False；external_source=False |
| 2 | moonshotai/Kimi-K3 | Moonshot AI | 76.5 | source_rank=2；verified=False；external_source=False |
| 3 | mindlab-research/Macaron-V1.1 | Mind Lab | 76 | source_rank=3；verified=False；external_source=False |
| 4 | deepseek-ai/DeepSeek-V4-Flash-Vision-Exp | DeepSeek | 75.9 | source_rank=4；verified=False；external_source=False |
| 5 | deepseek-ai/DeepSeek-V4-Pro-0813 | DeepSeek | 74.1 | source_rank=5；verified=False；external_source=False |
| 6 | tencent/Hy4-preview | Tencent | 74.1 | source_rank=6；verified=False；external_source=False |
| 7 | XiaomiMiMo/MiMo-V2.6-Flash-RL | Xiaomi MiMo | 73.6 | source_rank=7；verified=False；external_source=False |
| 8 | Qwen/Qwen3.8-Flash-Next | Qwen | 73.5 | source_rank=8；verified=False；external_source=False |
| 9 | zai-org/GLM-5.3 | Z.ai | 73 | source_rank=9；verified=False；external_source=False |
| 10 | meta-models/Muse-Spark-Open-816B-A42B | Meta Inc. | 72.8 | source_rank=10；verified=False；external_source=False |
| 11 | Qwen/Qwen3.8-2.4T-A95B | Qwen | 72.5 | source_rank=11；verified=False；external_source=False |
| 12 | ornith-ai/Ornith-1.5-397B | Ornith | 71.2 | source_rank=12；verified=False；external_source=False |
| 13 | deepseek-ai/DeepSeek-V4-Flash-0731 | DeepSeek | 70.3 | source_rank=13；verified=False；external_source=False |
| 14 | nex-agi/Nex-N2.5-Pro | Nex AGI | 68.5 | source_rank=14；verified=False；external_source=False |
| 15 | dots-studio/dots3-note-prev | dots studio | 55.6 | source_rank=15；verified=False；external_source=False |
| 16 | poolside/Laguna-S-2.1 | Poolside | 49.7 | source_rank=16；verified=False；external_source=False |
| 17 | ornith-ai/Ornith-1.5-35B-A3B | Ornith | 48.7 | source_rank=17；verified=False；external_source=False |
| 18 | ornith-ai/Ornith-1.5-9B | Ornith | 41.2 | source_rank=18；verified=False；external_source=False |

---

### 综合/其他·hongzhuyi/VDEBench

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/hongzhuyi/VDEBench)
- **口径/说明**：榜上共 16 条提交 / 16 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | sensenova/SenseNova-U1.5-8B-MoT | SenseNova | 0.828 | source_rank=1；verified=False；external_source=True |
| 2 | Qwen/Qwen-Image-2.1 | Qwen | 0.806 | source_rank=2；verified=False；external_source=True |
| 3 | black-forest-labs/FLUX.2-klein-4B | Black Forest Labs | 0.767 | source_rank=3；verified=False；external_source=True |
| 4 | Qwen/Qwen-Image-Edit | Qwen | 0.757 | source_rank=4；verified=False；external_source=True |
| 5 | meituan-longcat/LongCat-Image-Edit | LongCat | 0.701 | source_rank=5；verified=False；external_source=True |
| 6 | FireRedTeam/FireRed-Image-Edit-1.0 | FireRed Team | 0.69 | source_rank=6；verified=False；external_source=True |
| 7 | Qwen/Qwen-Image-Edit-2511 | Qwen | 0.656 | source_rank=7；verified=False；external_source=True |
| 8 | stepfun-ai/Step1X-Edit-v1p2 | StepFun | 0.638 | source_rank=8；verified=False；external_source=True |
| 9 | FireRedTeam/FireRed-Image-Edit-1.1 | FireRed Team | 0.638 | source_rank=9；verified=False；external_source=True |
| 10 | meituan-longcat/LongCat-Image-Edit-Turbo | LongCat | 0.627 | source_rank=10；verified=False；external_source=True |
| 11 | Qwen/Qwen-Image-Edit-2509 | Qwen | 0.618 | source_rank=11；verified=False；external_source=True |
| 12 | OmniGen2/OmniGen2 | OmniGen | 0.565 | source_rank=12；verified=False；external_source=True |
| 13 | HiDream-ai/HiDream-O1-Image | HiDream.ai | 0.51 | source_rank=13；verified=False；external_source=True |
| 14 | stepfun-ai/Step1X-Edit | StepFun | 0.482 | source_rank=14；verified=False；external_source=True |
| 15 | zai-org/GLM-Image | Z.ai | 0.459 | source_rank=15；verified=False；external_source=True |
| 16 | black-forest-labs/FLUX.1-Kontext-dev | Black Forest Labs | 0.423 | source_rank=16；verified=False；external_source=True |

---

### 视觉与视频·internlm/WildClawBench

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/internlm/WildClawBench)
- **口径/说明**：榜上共 52 条提交 / 23 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen/Qwen3.8-2.4T-A95B | Qwen | 708 | source_rank=1；verified=False；external_source=True |
| 2 | moonshotai/Kimi-K2.7-Code | Moonshot AI | 674 | source_rank=2；verified=False；external_source=True |
| 3 | deepseek-ai/DeepSeek-V4-Pro | DeepSeek | 605 | source_rank=3；verified=False；external_source=True |
| 4 | MiniMaxAI/MiniMax-M2.7 | MiniMax | 551 | source_rank=4；verified=False；external_source=True |
| 5 | MiniMaxAI/MiniMax-M2.5 | MiniMax | 542 | source_rank=5；verified=False；external_source=True |
| 6 | internlm/Intern-S2-Preview-397B | Intern Large Models | 541 | source_rank=6；verified=False；external_source=True |
| 7 | Qwen/Qwen3.8-27B | Qwen | 516 | source_rank=7；verified=False；external_source=True |
| 8 | zai-org/GLM-5.1 | Z.ai | 515 | source_rank=8；verified=False；external_source=True |
| 9 | moonshotai/Kimi-K3 | Moonshot AI | 488 | source_rank=9；verified=False；external_source=True |
| 10 | Qwen/Qwen3.5-397B-A17B | Qwen | 459 | source_rank=10；verified=False；external_source=True |
| 11 | XiaomiMiMo/MiMo-V2.5-Pro | Xiaomi MiMo | 451 | source_rank=11；verified=False；external_source=True |
| 12 | zai-org/GLM-5.2 | Z.ai | 442 | source_rank=12；verified=False；external_source=True |
| 13 | stepfun-ai/Step-3.5-Flash | StepFun | 430 | source_rank=13；verified=False；external_source=True |
| 14 | Qwen/Qwen3.6-27B | Qwen | 421 | source_rank=14；verified=False；external_source=True |
| 15 | moonshotai/Kimi-K2.5 | Moonshot AI | 406 | source_rank=15；verified=False；external_source=True |
| 16 | zai-org/GLM-5 | Z.ai | 373 | source_rank=16；verified=False；external_source=True |
| 17 | dots-studio/dots3-note-prev | dots studio | 61.7 | source_rank=17；verified=False；external_source=False |
| 18 | tencent/Hy3 | Tencent | 53.6 | source_rank=21；verified=False；external_source=False |
| 19 | nex-agi/Nex-N2-Pro | Nex AGI | 53.5 | source_rank=22；verified=False；external_source=True |
| 20 | nitrai-research/Moderato-V1-Pro | NitrAI | 52.2 | source_rank=23；verified=False；external_source=False |
| 21 | meta-models/Muse-Glimmer-30B | Meta Inc. | 47.6 | source_rank=26；verified=False；external_source=False |
| 22 | openpangu/openPangu-2.0-Flash | openPangu | 41.5 | source_rank=33；verified=False；external_source=False |
| 23 | internlm/Intern-S2-Preview | Intern Large Models | 39.2 | source_rank=35；verified=False；external_source=True |

---

### 法律·joelniklaus/LEXam-hard

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/joelniklaus/LEXam-hard)
- **口径/说明**：榜上共 12 条提交 / 12 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | FINAL-Bench/Darwin-180B-RSI | FINAL_Bench | 45.72 | source_rank=1；verified=False；external_source=False |
| 2 | thinkingmachines/Inkling | Thinking Machines Lab | 40.82 | source_rank=2；verified=False；external_source=True |
| 3 | deepseek-ai/DeepSeek-V4-Pro | DeepSeek | 38.93 | source_rank=3；verified=False；external_source=True |
| 4 | deepseek-ai/DeepSeek-V4-Flash | DeepSeek | 38.19 | source_rank=4；verified=False；external_source=True |
| 5 | openai/gpt-oss-120b | OpenAI | 37.55 | source_rank=5；verified=False；external_source=True |
| 6 | zai-org/GLM-5.2 | Z.ai | 37.55 | source_rank=6；verified=False；external_source=True |
| 7 | MiniMaxAI/MiniMax-M3 | MiniMax | 37.07 | source_rank=7；verified=False；external_source=True |
| 8 | nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-NVFP4 | NVIDIA | 36.69 | source_rank=8；verified=False；external_source=True |
| 9 | moonshotai/Kimi-K2.6 | Moonshot AI | 36.18 | source_rank=9；verified=False；external_source=True |
| 10 | mistralai/Mistral-Medium-3.5-128B | Mistral | 31.89 | source_rank=10；verified=False；external_source=True |
| 11 | moonshotai/Kimi-K3 | Moonshot AI | 29.54 | source_rank=11；verified=False；external_source=True |
| 12 | swiss-ai/Apertus-v1.5-70B | Swiss AI Initiative | 24.44 | source_rank=12；verified=False；external_source=True |

---

### 视觉与视频·likaixin/ScreenSpot-Pro

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/likaixin/ScreenSpot-Pro)
- **口径/说明**：榜上共 31 条提交 / 31 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | beipo-ai/NorthCUA-Pro | beipo-ai | 93.3 | source_rank=1；verified=False；external_source=True |
| 2 | beipo-ai/NorthCUA-Mini | beipo-ai | 92.4 | source_rank=2；verified=False；external_source=True |
| 3 | meta-models/Muse-Glimmer-30B | Meta Inc. | 75.4 | source_rank=3；verified=False；external_source=False |
| 4 | beipo-ai/NorthCUA-Nano | beipo-ai | 72.9 | source_rank=4；verified=False；external_source=True |
| 5 | Qwen/Qwen3.5-122B-A10B | Qwen | 70.4 | source_rank=5；verified=False；external_source=False |
| 6 | Qwen/Qwen3.5-27B | Qwen | 70.3 | source_rank=6；verified=False；external_source=False |
| 7 | inclusionAI/UI-Venus-1.5-8B | inclusionAI | 68.4 | source_rank=7；verified=False；external_source=True |
| 8 | Qwen/Qwen3.5-397B-A17B | Qwen | 65.6 | source_rank=8；verified=False；external_source=False |
| 9 | Salesforce/GTA1-32B | Salesforce AI Research | 63.6 | source_rank=9；verified=False；external_source=True |
| 10 | Qwen/Qwen3-VL-235B-A22B-Instruct | Qwen | 62 | source_rank=10；verified=False；external_source=False |
| 11 | inclusionAI/UI-Venus-Ground-72B | inclusionAI | 61.9 | source_rank=11；verified=False；external_source=True |
| 12 | ByteDance-Seed/UI-TARS-1.5-7B | ByteDance Seed | 61.6 | source_rank=12；verified=False；external_source=True |
| 13 | inclusionAI/UI-Venus-1.5-2B | inclusionAI | 57.7 | source_rank=13；verified=False；external_source=True |
| 14 | Salesforce/GTA1-7B | Salesforce AI Research | 55.5 | source_rank=14；verified=False；external_source=True |
| 15 | Qwen/Qwen2.5-VL-72B-Instruct | Qwen | 53.3 | source_rank=15；verified=False；external_source=True |
| 16 | inclusionAI/LLaDA-UI | inclusionAI | 52.9 | source_rank=16；verified=False；external_source=True |
| 17 | inclusionAI/UI-Venus-Ground-7B | inclusionAI | 50.8 | source_rank=17；verified=False；external_source=True |
| 18 | Qwen/Qwen2.5-VL-32B-Instruct | Qwen | 48 | source_rank=18；verified=False；external_source=True |
| 19 | inclusionAI/GUI-G2-7B | inclusionAI | 47.5 | source_rank=19；verified=False；external_source=True |
| 20 | KDEGroup/UI-AGILE-3B | Knowledge and Data Engineering Group at Xiamen University | 45 | source_rank=20；verified=False；external_source=True |
| 21 | ByteDance-Seed/UI-TARS-72B-SFT | ByteDance Seed | 38.1 | source_rank=21；verified=False；external_source=True |
| 22 | ByteDance-Seed/UI-TARS-7B-SFT | ByteDance Seed | 35.7 | source_rank=22；verified=False；external_source=True |
| 23 | ProKope-AI/ProKope-VL-7B | ProKope-AI | 28.33 | source_rank=23；verified=False；external_source=False |
| 24 | ByteDance-Seed/UI-TARS-2B-SFT | ByteDance Seed | 27.7 | source_rank=24；verified=False；external_source=True |
| 25 | Qwen/Qwen2.5-VL-7B-Instruct | Qwen | 26.8 | source_rank=25；verified=False；external_source=True |
| 26 | xlangai/Aguvis-7B-720P | XLang NLP Lab | 22.9 | source_rank=26；verified=False；external_source=True |
| 27 | Qwen/Qwen2.5-VL-3B-Instruct | Qwen | 16.1 | source_rank=27；verified=False；external_source=True |
| 28 | zai-org/CogAgent | Z.ai | 7.7 | source_rank=28；verified=False；external_source=True |
| 29 | showlab/ShowUI-pi | Show Lab | 6.1 | source_rank=29；verified=False；external_source=True |
| 30 | openbmb/MiniCPM-V-2 | OpenBMB | 3 | source_rank=30；verified=False；external_source=True |

---

### 文档与 OCR·llamaindex/ExtractBench

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/llamaindex/ExtractBench)
- **口径/说明**：榜上共 12 条提交 / 12 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | FINAL-Bench/Darwin-180B-RSI-R3 | FINAL_Bench | 90.29 | source_rank=1；verified=False；external_source=True |
| 2 | Qwen/Qwen3.8-Flash-Next | Qwen | 89.88 | source_rank=2；verified=False；external_source=True |
| 3 | Qwen/Qwen3.8-27B | Qwen | 89.75 | source_rank=3；verified=False；external_source=True |
| 4 | nitrai-research/Moderato-V1-Pro | NitrAI | 88.65 | source_rank=4；verified=False；external_source=False |
| 5 | Qwen/Qwen3.6-35B-A3B | Qwen | 88.11 | source_rank=5；verified=False；external_source=True |
| 6 | deepseek-ai/DeepSeek-V4.1-Flash | DeepSeek | 87.11 | source_rank=6；verified=False；external_source=True |
| 7 | moonshotai/Kimi-K3 | Moonshot AI | 83.17 | source_rank=7；verified=False；external_source=True |
| 8 | zai-org/GLM-5.3-Flash | Z.ai | 80.75 | source_rank=8；verified=False；external_source=True |
| 9 | datalab-to/lift | Datalab | 78.43 | source_rank=9；verified=False；external_source=True |
| 10 | numind/NuExtract-2.0-8B | NuMind | 49.42 | source_rank=10；verified=False；external_source=True |
| 11 | openbmb/MiniCPM-V-4_5 | OpenBMB | 45.85 | source_rank=11；verified=False；external_source=True |
| 12 | zai-org/GLM-4.6V-Flash | Z.ai | 45.19 | source_rank=12；verified=False；external_source=True |

---

### 文档与 OCR·llamaindex/ParseBench

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/llamaindex/ParseBench)
- **口径/说明**：榜上共 34 条提交 / 34 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | KDLAI/KDL-Frontier-Parser-nano-v2 | KoreaDeepLearning | 78.9594 | source_rank=1；verified=False；external_source=False |
| 2 | nvidia/Nemotron-3.5-Parse | NVIDIA | 75.1962 | source_rank=2；verified=False；external_source=False |
| 3 | lightonai/LightOnOCR-3-4B | LightOn AI | 75.1 | source_rank=3；verified=False；external_source=True |
| 4 | lightonai/LightOnOCR-3-0.8B | LightOn AI | 74.6 | source_rank=4；verified=False；external_source=True |
| 5 | infly/Infinity-Parser2-Pro | inftech.ai | 74.3 | source_rank=5；verified=False；external_source=True |
| 6 | infly/Infinity-Parser2-Flash | inftech.ai | 73.25 | source_rank=6；verified=False；external_source=True |
| 7 | opendatalab/MinerU2.5-Pro-2605-1.2B | OpenDataLab | 72.78 | source_rank=7；verified=False；external_source=True |
| 8 | lightonai/LightOnOCR-3-1B | LightOn AI | 71.4 | source_rank=8；verified=False；external_source=True |
| 9 | Qwen/Qwen3.8-27B | Qwen | 70.79 | source_rank=9；verified=False；external_source=True |
| 10 | zai-org/GLM-5.3-Flash | Z.ai | 70.75 | source_rank=10；verified=False；external_source=True |
| 11 | datalab-to/chandra-ocr-2 | Datalab | 70.1 | source_rank=11；verified=False；external_source=True |
| 12 | PaddlePaddle/PaddleOCR-VL-1.6 | PaddlePaddle | 67.43 | source_rank=12；verified=False；external_source=True |
| 13 | PaddlePaddle/PaddleOCR-VL-1.5 | PaddlePaddle | 65.95 | source_rank=13；verified=False；external_source=True |
| 14 | datalab-to/surya-ocr-2 | Datalab | 64.83 | source_rank=14；verified=False；external_source=True |
| 15 | tencent/HunyuanOCR | Tencent | 63.86 | source_rank=15；verified=False；external_source=True |
| 16 | XingChen-AGI/TeleOCR | XingChen-AGI | 58.67 | source_rank=16；verified=False；external_source=True |
| 17 | deepseek-ai/DeepSeek-V4.1-Flash | DeepSeek | 56.57 | source_rank=17；verified=False；external_source=True |
| 18 | dots-studio/dots.mocr | dots studio | 55.8 | source_rank=18；verified=False；external_source=True |
| 19 | tiiuae/Falcon-OCR | Technology Innovation Institute | 53.08 | source_rank=19；verified=False；external_source=True |
| 20 | docling-project/docling-models | Docling | 50.6 | source_rank=20；verified=False；external_source=True |
| 21 | nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16 | NVIDIA | 48.51 | source_rank=21；verified=False；external_source=True |
| 22 | lightonai/LightOnOCR-2-1B | LightOn AI | 48 | source_rank=22；verified=False；external_source=True |
| 23 | Qwen/Qwen3-VL-8B-Instruct | Qwen | 46.8 | source_rank=23；verified=False；external_source=True |
| 24 | baidu/Qianfan-OCR | BAIDU | 46.2 | source_rank=24；verified=False；external_source=True |
| 25 | baidu/Unlimited-OCR | BAIDU | 46.17 | source_rank=25；verified=False；external_source=True |
| 26 | jinaai/jina-ocr-v1 | Jina AI | 45.93 | source_rank=26；verified=False；external_source=True |
| 27 | opendatalab/MinerU2.5-2509-1.2B | OpenDataLab | 45.9 | source_rank=27；verified=False；external_source=True |
| 28 | Qwen/Qwen3.6-35B-A3B | Qwen | 44.1 | source_rank=28；verified=False；external_source=True |
| 29 | opendatalab/MinerU-Diffusion-V1-0320-2.5B | OpenDataLab | 42.63 | source_rank=29；verified=False；external_source=True |
| 30 | deepseek-ai/DeepSeek-OCR-2 | DeepSeek | 41.2 | source_rank=30；verified=False；external_source=True |

---

### 视觉与视频·meituan-longcat/WBench

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/meituan-longcat/WBench)
- **口径/说明**：榜上共 8 条提交 / 8 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | robbyant/lingbot-world-fast | Robbyant | 78.8 | source_rank=1；verified=False；external_source=True |
| 2 | tencent/HY-WorldPlay | Tencent | 78.4 | source_rank=2；verified=False；external_source=True |
| 3 | tencent/HunyuanVideo-1.5 | Tencent | 78.2 | source_rank=3；verified=False；external_source=True |
| 4 | Lightricks/LTX-2.3 | LTX.io | 74.4 | source_rank=4；verified=False；external_source=True |
| 5 | inspatio/world | InSpatio | 74.3 | source_rank=5；verified=False；external_source=True |
| 6 | meituan-longcat/LongCat-Video | LongCat | 73.7 | source_rank=6；verified=False；external_source=True |
| 7 | ACERobotics/kairos-sensenova-robot-4B-480P | ACE Robotics | 70.7 | source_rank=7；verified=False；external_source=True |
| 8 | tencent/Hunyuan-GameCraft-1.0 | Tencent | 68.5 | source_rank=8；verified=False；external_source=True |

---

### 代码与软件工程·mercor/APEX-v1-extended

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/mercor/APEX-v1-extended)
- **口径/说明**：榜上共 2 条提交 / 2 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | zai-org/GLM-4.7 | Z.ai | 51.7 | source_rank=1；verified=False；external_source=True |
| 2 | zai-org/GLM-5 | Z.ai | 49 | source_rank=2；verified=False；external_source=True |

---

### 代码与软件工程·mercor/apex-agents

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/mercor/apex-agents)
- **口径/说明**：榜上共 14 条提交 / 14 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | moonshotai/Kimi-K3.1-Pro | Moonshot AI | 69.4 | source_rank=1；verified=False；external_source=False |
| 2 | moonshotai/Kimi-K3 | Moonshot AI | 41 | source_rank=2；verified=False；external_source=False |
| 3 | tencent/Hy4-preview | Tencent | 37.1 | source_rank=3；verified=False；external_source=False |
| 4 | dots-studio/dots3-note-prev | dots studio | 30.8 | source_rank=4；verified=False；external_source=False |
| 5 | MiniMaxAI/MiniMax-M3 | MiniMax | 27.7 | source_rank=5；verified=False；external_source=False |
| 6 | tencent/Hy3 | Tencent | 25.6 | source_rank=6；verified=False；external_source=False |
| 7 | zai-org/GLM-5 | Z.ai | 17.2 | source_rank=7；verified=False；external_source=True |
| 8 | upstage/Solar-Open2-250B | upstage | 16.6 | source_rank=8；verified=False；external_source=False |
| 9 | moonshotai/Kimi-K2.5 | Moonshot AI | 14.4 | source_rank=9；verified=False；external_source=True |
| 10 | Qwen/Qwen3.5-397B-A17B | Qwen | 13.6 | source_rank=10；verified=False；external_source=True |
| 11 | MiniMaxAI/MiniMax-M2.5 | MiniMax | 6.2 | source_rank=11；verified=False；external_source=True |
| 12 | moonshotai/Kimi-K2-Instruct | Moonshot AI | 4.1 | source_rank=12；verified=False；external_source=True |
| 13 | zai-org/GLM-4.6 | Z.ai | 4 | source_rank=13；verified=False；external_source=True |
| 14 | zai-org/GLM-4.7 | Z.ai | 3.1 | source_rank=14；verified=False；external_source=True |

---

### 检索（推理型）·mteb/BRIGHT

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/mteb/BRIGHT)
- **口径/说明**：榜上共 2 条提交 / 2 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | FINAL-Bench/Darwin-BRIGHT-Retriever | FINAL_Bench | 0.307 | source_rank=1；verified=False；external_source=True |
| 2 | mteb/baseline-bm25s | Massive Text Embedding Benchmark | 0.11 | source_rank=2；verified=False；external_source=True |

---

### 检索（推理型）·mteb/arguana

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/mteb/arguana)
- **口径/说明**：榜上共 4 条提交 / 4 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | FINAL-Bench/Darwin-180B-RSI-R3 | FINAL_Bench | 83.83 | source_rank=1；verified=False；external_source=False |
| 2 | google/embeddinggemma-300m | Google | 71.535 | source_rank=2；verified=False；external_source=True |
| 3 | mteb/baseline-bm25s | Massive Text Embedding Benchmark | 49.276 | source_rank=3；verified=False；external_source=True |
| 4 | Surpem/Supertron-embedding-190M | Surpem | 42.019 | source_rank=4；verified=False；external_source=True |

---

### 决策与安全·multimodalart/decision-index-leaderboard

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/multimodalart/decision-index-leaderboard)
- **口径/说明**：榜上共 1 条提交 / 1 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | FINAL-Bench/Darwin-27B-ZTC | FINAL_Bench | 63.03 | source_rank=1；verified=False；external_source=True |

---

### 数学·openai/gsm8k

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-08　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/openai/gsm8k)
- **口径/说明**：榜上共 28 条提交 / 28 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | XiaomiMiMo/MiMo-V2.5-Pro | Xiaomi MiMo | 99.6 | source_rank=1；verified=False；external_source=False |
| 2 | meta-llama/Llama-3.1-405B | Meta Llama | 96.8 | source_rank=2；verified=False；external_source=True |
| 3 | inclusionAI/LLaDA2.0-flash | inclusionAI | 96.06 | source_rank=3；verified=False；external_source=False |
| 4 | ibm-granite/granite-4.1-30b | IBM Granite | 94.16 | source_rank=4；verified=False；external_source=False |
| 5 | Motif-Technologies/Motif-3-Base | Motif Technologies | 93.93 | source_rank=5；verified=False；external_source=False |
| 6 | meta-llama/Llama-3.2-90B-Vision-Instruct | Meta Llama | 93.1008 | source_rank=6；verified=False；external_source=True |
| 7 | deepseek-ai/DeepSeek-V4-Pro | DeepSeek | 92.6 | source_rank=7；verified=False；external_source=False |
| 8 | ibm-granite/granite-4.1-8b | IBM Granite | 92.49 | source_rank=8；verified=False；external_source=False |
| 9 | SJTU-DENG-Lab/MBD-Math-LLaDA2-mini-16B | DENG Lab @ SJTU | 91.96 | source_rank=9；verified=False；external_source=True |
| 10 | microsoft/Phi-3-medium-4k-instruct | Microsoft | 91 | source_rank=10；verified=False；external_source=False |
| 11 | Qwen/Qwen2-72B | Qwen | 89.5 | source_rank=11；verified=False；external_source=False |
| 12 | deepseek-ai/DeepSeek-V3 | DeepSeek | 89.3 | source_rank=12；verified=False；external_source=False |
| 13 | Qwen/Qwen2.5-Omni-7B | Qwen | 88.7 | source_rank=13；verified=False；external_source=False |
| 14 | stepfun-ai/Step-3.5-Flash-Base | StepFun | 88.2 | source_rank=14；verified=False；external_source=False |
| 15 | ibm-granite/granite-4.1-3b | IBM Granite | 86.88 | source_rank=15；verified=False；external_source=False |
| 16 | microsoft/Phi-3.5-mini-instruct | Microsoft | 86.2 | source_rank=16；verified=False；external_source=True |
| 17 | internlm/internlm2_5-7b-chat | Intern Large Models | 86 | source_rank=17；verified=False；external_source=False |
| 18 | microsoft/Phi-3-mini-4k-instruct | Microsoft | 85.7 | source_rank=18；verified=False；external_source=False |
| 19 | swiss-ai/Apertus-v1.5-70B | Swiss AI Initiative | 84.9886 | source_rank=19；verified=False；external_source=True |
| 20 | LiquidAI/LFM2-8B-A1B | Liquid AI | 84.38 | source_rank=20；verified=False；external_source=False |
| 21 | JetBrains/Mellum2-12B-A2.5B-Base-Pretrain | JetBrains | 81.73 | source_rank=21；verified=False；external_source=False |
| 22 | JetBrains/Mellum2-12B-A2.5B-Base | JetBrains | 81.73 | source_rank=22；verified=False；external_source=False |
| 23 | ProKope-AI/ProKope-7B | ProKope-AI | 81.5 | source_rank=23；verified=False；external_source=False |
| 24 | Qwen/Qwen2-7B | Qwen | 79.9 | source_rank=24；verified=False；external_source=False |
| 25 | internlm/internlm2-chat-20b | Intern Large Models | 79.6 | source_rank=25；verified=False；external_source=False |
| 26 | deepseek-ai/DeepSeek-V2 | DeepSeek | 79.2 | source_rank=26；verified=False；external_source=False |
| 27 | swiss-ai/Apertus-v1.5-8B | Swiss AI Initiative | 78.4685 | source_rank=27；verified=False；external_source=True |
| 28 | tohoku-nlp/sumi-7b | tohoku-nlp | 32.8 | source_rank=28；verified=False；external_source=True |

---

## 一、文本对话与知识推理（LMArena 人类偏好）

### LMArena 文本·综合(Overall)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1539.0779 | votes=4483；license=Proprietary；variance=22.61203547453283 |
| 2 | Gemini 4 Argon (High) | google | 1530.3608 | votes=18399；license=Proprietary；variance=7.903993924528268 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1513.4587 | votes=19892；license=Proprietary；variance=8.078453931687278 |
| 4 | Claude Opus 5.5 (High) | anthropic | 1512.2749 | votes=14849；license=Proprietary；variance=9.63108288883491 |
| 5 | Claude Opus 5 (Max) | anthropic | 1506.8337 | votes=36681；license=Proprietary；variance=5.613150556450374 |
| 6 | Muse Wonder (Max) | meta | 1505.1196 | votes=11229；license=Proprietary；variance=10.96361012956319 |
| 7 | Claude Opus 5 (High) | anthropic | 1502.8371 | votes=75732；license=Proprietary；variance=3.32700930197799 |
| 8 | Claude Opus 4.6 (High) | anthropic | 1501.7257 | votes=85548；license=Proprietary；variance=2.7010562140350394 |
| 9 | Gemini 3.8 Flash (High) | google | 1500.5434 | votes=59680；license=Proprietary；variance=4.6232363595378425 |
| 10 | Claude Opus 4.6 | anthropic | 1496.5327 | votes=90487；license=Proprietary；variance=2.577474823490974 |
| 11 | Claude Fable 5 (High) | anthropic | 1491.7837 | votes=46601；license=Proprietary；variance=4.480312245066831 |
| 12 | MiMo-V2.6-Pro | xiaomi | 1490.9614 | votes=4189；license=MIT；variance=22.43009436491418 |
| 13 | Muse Spark 1.3 (Max) | meta | 1490.661 | votes=25672；license=Proprietary；variance=6.702339851860944 |
| 14 | Claude Opus 4.7 (High) | anthropic | 1489.7035 | votes=65007；license=Proprietary；variance=3.637094932354594 |
| 15 | Gemini 3.7 Flash (High) | google | 1488.3592 | votes=34346；license=Proprietary；variance=5.561854498644763 |
| 16 | Qwen3.8-Max | alibaba | 1484.1273 | votes=36028；license=Proprietary；variance=5.554398824586838 |
| 17 | Muse Spark 1.2 (xHigh) | meta | 1483.5817 | votes=14436；license=Proprietary；variance=9.145216214628837 |
| 18 | Claude Opus 4.7 | anthropic | 1483.1853 | votes=66092；license=Proprietary；variance=3.656615379061885 |
| 19 | Gemini 3.5 Flash (High) | google | 1482.3255 | votes=48503；license=Proprietary；variance=3.873840628019534 |
| 20 | Gemini 3.1 Pro Preview | google | 1480.0312 | votes=134284；license=Proprietary；variance=2.189563570654019 |
| 21 | Gemini 3 Pro | google | 1479.5804 | votes=42019；license=Proprietary；variance=3.685195382791215 |
| 22 | Gemini 3.6 Flash (High) | google | 1479.1775 | votes=36116；license=Proprietary；variance=5.012117824379372 |
| 23 | Muse Spark 1.1 | meta | 1478.2399 | votes=46714；license=Proprietary；variance=4.402470422984597 |
| 24 | Gemini 3.5 Flash (Medium) | google | 1478.0894 | votes=47284；license=Proprietary；variance=4.411169972560758 |
| 25 | GLM-5.3 (Max) | zai | 1475.8955 | votes=30776；license=MIT；variance=5.885483110015959 |
| 26 | Kimi K3 (Max) | moonshot | 1475.4365 | votes=40814；license=Kimi K3 license；variance=4.860453874699268 |
| 27 | Qwen3.7-Max-Preview | alibaba | 1474.9068 | votes=3926；license=Proprietary；variance=24.3885448710632 |
| 28 | Muse Spark | meta | 1474.1245 | votes=14119；license=Proprietary；variance=8.481720989173674 |
| 29 | GLM-5.3-Flash | zai | 1472.4329 | votes=49824；license=MIT；variance=5.146391826267458 |
| 30 | GPT-5.5 (High) | openai | 1471.4245 | votes=69197；license=Proprietary；variance=3.539729882590396 |

---

### LMArena 文本·主榜·英语(English)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1531.5921 | votes=1575；license=Proprietary；variance=61.86355290287791 |
| 2 | Gemini 4 Argon (High) | google | 1529.3809 | votes=7066；license=Proprietary；variance=16.48921539493448 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1521.3239 | votes=5556；license=Proprietary；variance=20.735599755533997 |
| 4 | Claude Opus 4.6 (High) | anthropic | 1511.9787 | votes=37341；license=Proprietary；variance=4.931936637445981 |
| 5 | Muse Wonder (Max) | meta | 1509.0548 | votes=4361；license=Proprietary；variance=24.722577776402833 |
| 6 | Claude Fable 5.1 (Max) | anthropic | 1508.6127 | votes=7856；license=Proprietary；variance=14.52809254072617 |
| 7 | Claude Opus 5 (Max) | anthropic | 1506.9124 | votes=14635；license=Proprietary；variance=9.553884228384648 |
| 8 | Claude Opus 4.6 | anthropic | 1506.3325 | votes=40051；license=Proprietary；variance=4.657254495649027 |
| 9 | Claude Opus 5 (High) | anthropic | 1502.4161 | votes=30510；license=Proprietary；variance=6.524829424386001 |
| 10 | MiMo-V2.6-Pro | xiaomi | 1502.2146 | votes=1536；license=MIT；variance=57.560104930625286 |
| 11 | Gemini 3.8 Flash (High) | google | 1500.5228 | votes=23144；license=Proprietary；variance=7.996610491920088 |
| 12 | Claude Fable 5 (High) | anthropic | 1498.3827 | votes=19694；license=Proprietary；variance=7.415597960355966 |
| 13 | Claude Opus 4.7 (High) | anthropic | 1496.13 | votes=30128；license=Proprietary；variance=6.208301616796531 |
| 14 | Muse Spark 1.3 (Max) | meta | 1493.0733 | votes=9911；license=Proprietary；variance=12.369102380686533 |
| 15 | Qwen3.8-Max | alibaba | 1492.4849 | votes=13451；license=Proprietary；variance=9.727626038526473 |
| 16 | Claude Opus 4.7 | anthropic | 1487.3599 | votes=30471；license=Proprietary；variance=6.138200162162155 |
| 17 | Gemini 3.7 Flash (High) | google | 1484.5092 | votes=13593；license=Proprietary；variance=9.923762912984657 |
| 18 | Muse Spark 1.2 (xHigh) | meta | 1484.2919 | votes=5594；license=Proprietary；variance=19.059113094716825 |
| 19 | GLM-5.3 (Max) | zai | 1483.2553 | votes=12156；license=MIT；variance=10.554230495741349 |
| 20 | Gemini 3.6 Flash (High) | google | 1481.1019 | votes=15169；license=Proprietary；variance=8.849733277996407 |
| 21 | Gemini 3.5 Flash (High) | google | 1480.9717 | votes=20589；license=Proprietary；variance=6.877260139844237 |
| 22 | Muse Spark | meta | 1480.1544 | votes=6669；license=Proprietary；variance=15.18899355068584 |
| 23 | Kimi K3 (Max) | moonshot | 1479.8635 | votes=15247；license=Kimi K3 license；variance=8.497865535002564 |
| 24 | Claude Sonnet 5.5 (xHigh) | anthropic | 1478.9255 | votes=4982；license=Proprietary；variance=21.931445621114595 |
| 25 | Gemini 3.1 Pro Preview | google | 1478.3136 | votes=58579；license=Proprietary；variance=3.8386968517816697 |
| 26 | Gemini 3 Pro | google | 1477.8619 | votes=16929；license=Proprietary；variance=7.575697502221035 |
| 27 | ERNIE 5.1 | baidu | 1477.4933 | votes=17966；license=Proprietary；variance=8.579549967240535 |
| 28 | Muse Spark 1.1 | meta | 1477.1997 | votes=18851；license=Proprietary；variance=7.575509509910255 |
| 29 | MiMo-V2.5-Pro | xiaomi | 1476.6509 | votes=32525；license=MIT；variance=5.398204310692229 |
| 30 | GLM-5.3-Flash | zai | 1476.2463 | votes=17987；license=MIT；variance=8.691558410408668 |

---

### LMArena 文本·主榜·中文(Chinese)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=chinese, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 395 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1618.8487 | votes=453；license=Proprietary；variance=214.26060973586365 |
| 2 | Gemini 4 Argon (High) | google | 1602.5183 | votes=1474；license=Proprietary；variance=70.46749164244284 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1582.6891 | votes=1594；license=Proprietary；variance=64.63509896038308 |
| 4 | Claude Opus 5.5 (High) | anthropic | 1578.638 | votes=1296；license=Proprietary；variance=79.49993862363876 |
| 5 | Claude Opus 5 (Max) | anthropic | 1574.8654 | votes=2916；license=Proprietary；variance=36.94964412903454 |
| 6 | Claude Opus 5 (High) | anthropic | 1569.1562 | votes=6080；license=Proprietary；variance=20.19444233825723 |
| 7 | Gemini 3.8 Flash (High) | google | 1551.9753 | votes=4911；license=Proprietary；variance=23.580531286468055 |
| 8 | Claude Opus 4.6 (High) | anthropic | 1550.6923 | votes=6004；license=Proprietary；variance=18.847173895047113 |
| 9 | Gemini 3.7 Flash (High) | google | 1549.9841 | votes=2748；license=Proprietary；variance=38.21075971828977 |
| 10 | Claude Opus 4.6 | anthropic | 1545.8883 | votes=6240；license=Proprietary；variance=18.097957277649396 |
| 11 | Claude Fable 5 (High) | anthropic | 1545.1641 | votes=3458；license=Proprietary；variance=30.15381326699592 |
| 12 | Muse Wonder (Max) | meta | 1541.6685 | votes=911；license=Proprietary；variance=101.8413991845197 |
| 13 | Qwen3.8-Max | alibaba | 1541.6119 | votes=2729；license=Proprietary；variance=37.39327873462142 |
| 14 | GPT-5.5 | openai | 1534.0575 | votes=4447；license=Proprietary；variance=24.37188985834454 |
| 15 | Claude Sonnet 5.5 (xHigh) | anthropic | 1533.8109 | votes=1128；license=Proprietary；variance=87.8786884493143 |
| 16 | Qwen3.5-Max-Preview | alibaba | 1533.005 | votes=1585；license=Proprietary；variance=60.876729527577325 |
| 17 | GLM-5.3 (Max) | zai | 1532.6252 | votes=2408；license=MIT；variance=42.19343765598994 |
| 18 | MiMo-V2.6-Pro | xiaomi | 1531.9431 | votes=302；license=MIT；variance=278.76830026619547 |
| 19 | Claude Opus 4.7 (High) | anthropic | 1531.4715 | votes=4164；license=Proprietary；variance=25.053555422725527 |
| 20 | Gemini 3.6 Flash (High) | google | 1531.3839 | votes=2678；license=Proprietary；variance=36.53316484505192 |
| 21 | Claude Opus 4.7 | anthropic | 1530.7023 | votes=4123；license=Proprietary；variance=25.90286798355612 |
| 22 | GLM-5.3-Flash | zai | 1528.9587 | votes=3900；license=MIT；variance=28.011689168129227 |
| 23 | Kimi K3 (Max) | moonshot | 1527.0105 | votes=2990；license=Kimi K3 license；variance=33.526276778904155 |
| 24 | Gemini 3.1 Pro Preview | google | 1526.9019 | votes=9291；license=Proprietary；variance=13.044064809869552 |
| 25 | Gemini 3.5 Flash (Medium) | google | 1525.933 | votes=3429；license=Proprietary；variance=29.62087660666734 |
| 26 | GPT-5.5 (High) | openai | 1525.6575 | votes=4483；license=Proprietary；variance=23.652473531092955 |
| 27 | Qwen3.7-Max-Preview | alibaba | 1525.6101 | votes=321；license=Proprietary；variance=296.78761537139184 |
| 28 | Gemini 3.5 Flash (High) | google | 1525.2312 | votes=3578；license=Proprietary；variance=28.83172704726978 |
| 29 | Muse Spark 1.3 (Max) | meta | 1525.2308 | votes=2004；license=Proprietary；variance=48.97339565493138 |
| 30 | GPT-5.6 Sol (xHigh) | openai | 1524.5013 | votes=3522；license=Proprietary；variance=29.85887798976521 |

---

### LMArena 文本·主榜·编程(Coding)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=coding, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 414 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1564.6661 | votes=1129；license=Proprietary；variance=85.73168271289362 |
| 2 | Claude Opus 5.5 (High) | anthropic | 1545.5423 | votes=3360；license=Proprietary；variance=31.93838217993322 |
| 3 | Gemini 4 Argon (High) | google | 1539.6545 | votes=4459；license=Proprietary；variance=24.202861812638815 |
| 4 | Claude Opus 4.6 | anthropic | 1533.6521 | votes=24960；license=Proprietary；variance=6.549923148706245 |
| 5 | Claude Opus 5 (Max) | anthropic | 1532.6781 | votes=9119；license=Proprietary；variance=13.507671092620818 |
| 6 | Claude Opus 5 (High) | anthropic | 1532.0635 | votes=19417；license=Proprietary；variance=8.800585564286735 |
| 7 | Claude Opus 4.6 (High) | anthropic | 1530.9829 | votes=22053；license=Proprietary；variance=7.0845714018499 |
| 8 | MiMo-V2.6-Pro | xiaomi | 1530.8179 | votes=1136；license=MIT；variance=80.14827391121332 |
| 9 | Claude Fable 5.1 (Max) | anthropic | 1529.8838 | votes=3948；license=Proprietary；variance=26.322228248412596 |
| 10 | Muse Wonder (Max) | meta | 1520.9059 | votes=2801；license=Proprietary；variance=35.9130801198361 |
| 11 | Claude Opus 4.7 (High) | anthropic | 1518.7458 | votes=18564；license=Proprietary；variance=8.763463145083675 |
| 12 | Claude Fable 5 (High) | anthropic | 1518.7133 | votes=11974；license=Proprietary；variance=10.446248165138892 |
| 13 | Claude Opus 4.7 | anthropic | 1515.0919 | votes=18782；license=Proprietary；variance=8.628594889687456 |
| 14 | GLM-5.3-Flash | zai | 1510.6692 | votes=12782；license=MIT；variance=11.09852613618832 |
| 15 | Gemini 3.8 Flash (High) | google | 1509.5783 | votes=15469；license=Proprietary；variance=10.014825289869886 |
| 16 | Muse Spark 1.2 (xHigh) | meta | 1508.2087 | votes=3732；license=Proprietary；variance=28.132150398284818 |
| 17 | Muse Spark 1.3 (Max) | meta | 1507.9826 | votes=6690；license=Proprietary；variance=16.91783312162 |
| 18 | Kimi K3 (Max) | moonshot | 1506.5461 | votes=10238；license=Kimi K3 license；variance=11.7239650383757 |
| 19 | Claude Sonnet 5.5 (xHigh) | anthropic | 1505.4728 | votes=3190；license=Proprietary；variance=32.846075905001356 |
| 20 | Claude Sonnet 4.6 | anthropic | 1503.6535 | votes=19686；license=Proprietary；variance=7.920870405205671 |
| 21 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1503.3886 | votes=7778；license=Proprietary；variance=13.33940933680597 |
| 22 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1502.97 | votes=3855；license=MIT；variance=25.327644424749842 |
| 23 | Qwen3.8-Max | alibaba | 1502.22 | votes=9760；license=Proprietary；variance=12.535146366641726 |
| 24 | Gemini 3.7 Flash (High) | google | 1500.6771 | votes=9322；license=Proprietary；variance=13.367429905234511 |
| 25 | MiMo-V2.5-Pro | xiaomi | 1500.5994 | votes=20963；license=MIT；variance=7.53500849935617 |
| 26 | Claude Opus 4.5 (20251101) | anthropic | 1498.5877 | votes=17938；license=Proprietary；variance=7.246902795536997 |
| 27 | GLM-5.3 (Max) | zai | 1498.2902 | votes=7286；license=MIT；variance=15.601700242856904 |
| 28 | Muse Spark 1.1 | meta | 1497.7498 | votes=12872；license=Proprietary；variance=10.17069051683927 |
| 29 | Qwen3.7-Max-Preview | alibaba | 1497.7417 | votes=1156；license=Proprietary；variance=84.60513955142466 |
| 30 | MiMo-V2.6-Flash | xiaomi | 1496.8279 | votes=5095；license=MIT；variance=21.752957163149034 |

---

### LMArena 文本·主榜·数学(Math)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=math, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 404 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1542.158 | votes=982；license=Proprietary；variance=96.68195557313591 |
| 2 | Claude Opus 5 (Max) | anthropic | 1532.282 | votes=1754；license=Proprietary；variance=54.145599857685816 |
| 3 | Claude Opus 5 (High) | anthropic | 1531.1086 | votes=3624；license=Proprietary；variance=29.674212396802876 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1527.1142 | votes=976；license=Proprietary；variance=93.588330270994 |
| 5 | Gemini 3.8 Flash (High) | google | 1523.3071 | votes=3002；license=Proprietary；variance=35.33121955169345 |
| 6 | Claude Opus 5.5 (High) | anthropic | 1522.2012 | votes=751；license=Proprietary；variance=123.29562179089936 |
| 7 | Claude Opus 4.6 (High) | anthropic | 1517.4598 | votes=4365；license=Proprietary；variance=23.057967365692807 |
| 8 | Claude Fable 5 (High) | anthropic | 1516.7353 | votes=2311；license=Proprietary；variance=40.8558677078135 |
| 9 | Claude Opus 4.6 | anthropic | 1509.4272 | votes=4886；license=Proprietary；variance=21.364641232567656 |
| 10 | Qwen3.8-Max | alibaba | 1508.1639 | votes=1815；license=Proprietary；variance=52.31574586225511 |
| 11 | Gemini 3.7 Flash (High) | google | 1507.5108 | votes=1746；license=Proprietary；variance=55.008511622465804 |
| 12 | Gemini 3.6 Flash (High) | google | 1506.5892 | votes=1758；license=Proprietary；variance=51.889054461130854 |
| 13 | Gemini 3.5 Flash (High) | google | 1503.589 | votes=2378；license=Proprietary；variance=40.14956942748219 |
| 14 | GLM-5.3-Flash | zai | 1502.0956 | votes=2482；license=MIT；variance=40.61519760969601 |
| 15 | Claude Opus 4.7 (High) | anthropic | 1498.0856 | votes=3269；license=Proprietary；variance=29.781006006512314 |
| 16 | GLM-5.3 (Max) | zai | 1496.1291 | votes=1331；license=MIT；variance=68.21985745203614 |
| 17 | Muse Spark 1.3 (Max) | meta | 1495.5764 | votes=1273；license=Proprietary；variance=71.75031910525873 |
| 18 | Kimi K3 (Max) | moonshot | 1495.4341 | votes=1843；license=Kimi K3 license；variance=51.27354022981551 |
| 19 | Claude Opus 4.7 | anthropic | 1489.3676 | votes=3376；license=Proprietary；variance=29.6327795358498 |
| 20 | MiMo-V2.6-Pro | xiaomi | 1488.7442 | votes=217；license=MIT；variance=410.82159683255384 |
| 21 | GPT-5.4 (High) | openai | 1487.7711 | votes=3375；license=Proprietary；variance=28.974282641676865 |
| 22 | Qwen3.7-Max-Preview | alibaba | 1487.7182 | votes=233；license=Proprietary；variance=375.99602446137817 |
| 23 | Gemini 3.5 Flash (Medium) | google | 1486.7412 | votes=2212；license=Proprietary；variance=42.77641086942594 |
| 24 | GPT-5.5 | openai | 1486.4777 | votes=3506；license=Proprietary；variance=28.408354694538513 |
| 25 | Gemini 3.1 Pro Preview | google | 1485.3798 | votes=6994；license=Proprietary；variance=15.826146292951199 |
| 26 | GLM-5.2 (Max) | zai | 1484.8244 | votes=2484；license=MIT；variance=37.57092038527577 |
| 27 | Claude Sonnet 5.5 (xHigh) | anthropic | 1484.3551 | votes=637；license=Proprietary；variance=139.56395351747284 |
| 28 | Claude Opus 4.8 (High) | anthropic | 1484.206 | votes=2970；license=Proprietary；variance=32.48237162346317 |
| 29 | ERNIE 5.1 | baidu | 1481.7004 | votes=1978；license=Proprietary；variance=46.54925444228553 |
| 30 | Muse Wonder (Max) | meta | 1481.4083 | votes=591；license=Proprietary；variance=145.28468626353558 |

---

### LMArena 文本·主榜·创意写作(Creative Writing)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=creative_writing, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 417 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1535.9189 | votes=4299；license=Proprietary；variance=28.91801506799564 |
| 2 | Claude Opus 5.5 (High) | anthropic | 1531.9857 | votes=3536；license=Proprietary；variance=35.43573900883487 |
| 3 | Gemini 4 Carbon (High) | google | 1531.2444 | votes=1040；license=Proprietary；variance=99.7273593010274 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1514.3294 | votes=4541；license=Proprietary；variance=26.29291458234226 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1504.6609 | votes=15863；license=Proprietary；variance=9.494722815060841 |
| 6 | Claude Fable 5 (High) | anthropic | 1494.6016 | votes=10085；license=Proprietary；variance=13.18707300505467 |
| 7 | Claude Opus 5 (Max) | anthropic | 1494.2945 | votes=8398；license=Proprietary；variance=15.958333967744615 |
| 8 | Muse Wonder (Max) | meta | 1493.4213 | votes=2556；license=Proprietary；variance=43.22436505312982 |
| 9 | Gemini 3.8 Flash (High) | google | 1493.1258 | votes=13414；license=Proprietary；variance=11.975056176018494 |
| 10 | Claude Opus 5 (High) | anthropic | 1486.7686 | votes=16988；license=Proprietary；variance=10.530903412909655 |
| 11 | Claude Opus 4.7 (High) | anthropic | 1485.8386 | votes=11748；license=Proprietary；variance=12.29267799793378 |
| 12 | Gemini 3.7 Flash (High) | google | 1485.016 | votes=7641；license=Proprietary；variance=17.022414288834717 |
| 13 | Claude Opus 4.6 | anthropic | 1483.0043 | votes=16093；license=Proprietary；variance=8.99304415792104 |
| 14 | Gemini 3.1 Pro Preview | google | 1482.6925 | votes=25045；license=Proprietary；variance=6.988017416323791 |
| 15 | Gemini 3 Pro | google | 1482.0742 | votes=6536；license=Proprietary；variance=16.914817243269887 |
| 16 | Qwen3.8-Max | alibaba | 1480.461 | votes=7292；license=Proprietary；variance=16.883857848018 |
| 17 | Claude Opus 4.7 | anthropic | 1480.0769 | votes=11972；license=Proprietary；variance=12.136098465314177 |
| 18 | Gemini 3.5 Flash (Medium) | google | 1471.0342 | votes=9453；license=Proprietary；variance=13.898460687158043 |
| 19 | Gemini 3.5 Flash (High) | google | 1468.2749 | votes=9458；license=Proprietary；variance=13.349463000756582 |
| 20 | Muse Spark 1.3 (Max) | meta | 1466.1437 | votes=5677；license=Proprietary；variance=21.281441769417043 |
| 21 | MiMo-V2.6-Pro | xiaomi | 1465.8253 | votes=831；license=MIT；variance=111.5331599075593 |
| 22 | Claude Sonnet 5.5 (xHigh) | anthropic | 1465.3261 | votes=3081；license=Proprietary；variance=37.50235410803025 |
| 23 | Gemini 3.6 Flash (High) | google | 1465.2315 | votes=7548；license=Proprietary；variance=16.368836394199477 |
| 24 | Qwen3.5-Max-Preview | alibaba | 1464.1498 | votes=3310；license=Proprietary；variance=29.881307632187706 |
| 25 | GLM-5.3 (Max) | zai | 1460.1174 | votes=7019；license=MIT；variance=17.60615463236014 |
| 26 | GLM-5.2 (Max) | zai | 1459.335 | votes=11087；license=MIT；variance=11.836975832437203 |
| 27 | Muse Spark | meta | 1458.5197 | votes=2030；license=Proprietary；variance=48.195576869563226 |
| 28 | Gemini 3 Flash | google | 1456.3452 | votes=4819；license=Proprietary；variance=21.976618795430433 |
| 29 | Claude Opus 4.8 (High) | anthropic | 1455.2633 | votes=12766；license=Proprietary；variance=11.024835951558146 |
| 30 | GPT-5.5 (High) | openai | 1455.055 | votes=13100；license=Proprietary；variance=10.921878552764408 |

---

### LMArena 文本·主榜·指令遵循(Instruction Following)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=instruction_following, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1539.47 | votes=1509；license=Proprietary；variance=65.2330329528 |
| 2 | Gemini 4 Argon (High) | google | 1536.1625 | votes=6671；license=Proprietary；variance=17.946813190816258 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1535.6565 | votes=5185；license=Proprietary；variance=22.581817552510763 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1521.1071 | votes=6050；license=Proprietary；variance=19.17512693523503 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1520.9728 | votes=27631；license=Proprietary；variance=6.178179551867395 |
| 6 | Claude Opus 5 (Max) | anthropic | 1517.2564 | votes=12780；license=Proprietary；variance=10.965335278345576 |
| 7 | Claude Opus 5 (High) | anthropic | 1515.1584 | votes=26817；license=Proprietary；variance=7.463974964416981 |
| 8 | Claude Opus 4.6 | anthropic | 1509.5241 | votes=30308；license=Proprietary；variance=5.68814593536746 |
| 9 | Claude Fable 5 (High) | anthropic | 1502.8124 | votes=16481；license=Proprietary；variance=8.660082619571048 |
| 10 | Claude Opus 4.7 (High) | anthropic | 1498.049 | votes=22696；license=Proprietary；variance=7.5764308177973545 |
| 11 | Muse Wonder (Max) | meta | 1496.5714 | votes=3987；license=Proprietary；variance=27.222690214357065 |
| 12 | Gemini 3.8 Flash (High) | google | 1494.3823 | votes=21742；license=Proprietary；variance=8.512890015796295 |
| 13 | MiMo-V2.6-Pro | xiaomi | 1491.1617 | votes=1438；license=MIT；variance=64.00675657235807 |
| 14 | Claude Opus 4.7 | anthropic | 1488.7149 | votes=23252；license=Proprietary；variance=7.404026955192315 |
| 15 | Claude Sonnet 5.5 (xHigh) | anthropic | 1486.4787 | votes=4611；license=Proprietary；variance=23.648042927384054 |
| 16 | Gemini 3.7 Flash (High) | google | 1484.7429 | votes=12404；license=Proprietary；variance=11.133711867526195 |
| 17 | Kimi K3 (Max) | moonshot | 1484.205 | votes=13643；license=Kimi K3 license；variance=9.648620463913955 |
| 18 | GPT-5.6 Sol (xHigh) | openai | 1482.9342 | votes=15762；license=Proprietary；variance=9.190152932908234 |
| 19 | GLM-5.3 (Max) | zai | 1482.6139 | votes=10275；license=MIT；variance=12.241342514926059 |
| 20 | Qwen3.8-Max | alibaba | 1480.9943 | votes=12740；license=Proprietary；variance=10.397286741142066 |
| 21 | GLM-5.3-Flash | zai | 1480.2726 | votes=17395；license=MIT；variance=9.381202590464026 |
| 22 | GPT-5.5 (High) | openai | 1478.5306 | votes=23933；license=Proprietary；variance=7.203500288089179 |
| 23 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1478.1711 | votes=9872；license=Proprietary；variance=11.407614166781048 |
| 24 | Muse Spark 1.3 (Max) | meta | 1477.8912 | votes=9271；license=Proprietary；variance=13.223609358063179 |
| 25 | Claude Opus 4.8 (High) | anthropic | 1476.9836 | votes=22647；license=Proprietary；variance=7.342410669622241 |
| 26 | Claude Sonnet 4.6 | anthropic | 1475.6398 | votes=23621；license=Proprietary；variance=6.884786931764641 |
| 27 | MiMo-V2.5-Pro | xiaomi | 1475.4393 | votes=26120；license=MIT；variance=6.421353731150939 |
| 28 | GPT-5.5 | openai | 1475.0886 | votes=24741；license=Proprietary；variance=7.034563050485128 |
| 29 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1473.8857 | votes=4920；license=MIT；variance=21.004928635816142 |
| 30 | Claude Opus 4.5 (20251101) | anthropic | 1472.5485 | votes=21790；license=Proprietary；variance=6.362054617052445 |

---

### LMArena 文本·主榜·多轮对话(Multi-Turn)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=multi_turn, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 417 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1565.4446 | votes=638；license=Proprietary；variance=156.3040067663226 |
| 2 | Gemini 4 Argon (High) | google | 1542.2226 | votes=2623；license=Proprietary；variance=41.8804819399037 |
| 3 | Muse Wonder (Max) | meta | 1513.7353 | votes=1657；license=Proprietary；variance=61.33419017532764 |
| 4 | Claude Opus 4.6 (High) | anthropic | 1512.0538 | votes=14484；license=Proprietary；variance=9.486940692897512 |
| 5 | Claude Opus 4.6 | anthropic | 1505.5322 | votes=15779；license=Proprietary；variance=8.817377905155022 |
| 6 | Claude Opus 4.7 (High) | anthropic | 1505.2754 | votes=11416；license=Proprietary；variance=12.148472135072524 |
| 7 | Claude Fable 5 (High) | anthropic | 1504.4453 | votes=7577；license=Proprietary；variance=15.164516552760244 |
| 8 | Claude Opus 4.7 | anthropic | 1504.2523 | votes=11700；license=Proprietary；variance=12.136194898789999 |
| 9 | Gemini 3.8 Flash (High) | google | 1503.6549 | votes=9099；license=Proprietary；variance=14.34098978356331 |
| 10 | Claude Opus 5 (Max) | anthropic | 1499.4553 | votes=5511；license=Proprietary；variance=19.828788454847896 |
| 11 | Muse Spark 1.2 (xHigh) | meta | 1499.4396 | votes=2197；license=Proprietary；variance=47.67041487684609 |
| 12 | Claude Opus 5.5 (High) | anthropic | 1498.4194 | votes=2056；license=Proprietary；variance=51.020875735624415 |
| 13 | Claude Fable 5.1 (Max) | anthropic | 1495.7097 | votes=2680；license=Proprietary；variance=38.42043368866102 |
| 14 | Qwen3.8-Max | alibaba | 1493.5357 | votes=5453；license=Proprietary；variance=19.880411330108842 |
| 15 | Claude Opus 5 (High) | anthropic | 1493.3252 | votes=11838；license=Proprietary；variance=11.808906065646145 |
| 16 | Kimi K3 (Max) | moonshot | 1488.8456 | votes=6251；license=Kimi K3 license；variance=17.55772508987303 |
| 17 | Muse Spark 1.3 (Max) | meta | 1486.3993 | votes=3873；license=Proprietary；variance=27.04290215625792 |
| 18 | Gemini 3.1 Pro Preview | google | 1486.0181 | votes=22673；license=Proprietary；variance=6.893532043753125 |
| 19 | Gemini 3.7 Flash (High) | google | 1485.3654 | votes=5311；license=Proprietary；variance=21.158557364003325 |
| 20 | Muse Spark 1.1 | meta | 1484.6387 | votes=7174；license=Proprietary；variance=15.61448399613732 |
| 21 | Gemini 3 Pro | google | 1484.097 | votes=6849；license=Proprietary；variance=15.592873280465147 |
| 22 | Gemini 3.6 Flash (High) | google | 1482.7599 | votes=5831；license=Proprietary；variance=18.461269706829913 |
| 23 | GPT-5.4 (High) | openai | 1482.2461 | votes=11966；license=Proprietary；variance=11.234601677742416 |
| 24 | Gemini 3.5 Flash (High) | google | 1481.4029 | votes=8128；license=Proprietary；variance=14.01361651961127 |
| 25 | Qwen3.7-Max-Preview | alibaba | 1479.5165 | votes=698；license=Proprietary；variance=133.47659915909932 |
| 26 | Qwen3.5-Max-Preview | alibaba | 1477.6695 | votes=3818；license=Proprietary；variance=25.5326527563425 |
| 27 | Gemini 3.5 Flash (Medium) | google | 1477.5302 | votes=7687；license=Proprietary；variance=14.988365489207048 |
| 28 | Muse Spark | meta | 1477.2357 | votes=2280；license=Proprietary；variance=44.5415420890682 |
| 29 | GPT-5.5 (High) | openai | 1476.1279 | votes=11815；license=Proprietary；variance=11.564959633813345 |
| 30 | Claude Opus 4.8 (High) | anthropic | 1475.8773 | votes=11210；license=Proprietary；variance=11.50298739547042 |

---

### LMArena 文本·主榜·长查询(Longer Query)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=longer_query, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 397 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1549.525 | votes=1999；license=Proprietary；variance=51.89762979077557 |
| 2 | Gemini 4 Argon (High) | google | 1545.4938 | votes=8243；license=Proprietary；variance=15.617213985704309 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1528.2753 | votes=6548；license=Proprietary；variance=19.33823195619997 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1525.3618 | votes=8346；license=Proprietary；variance=15.255132971002615 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1517.6253 | votes=36348；license=Proprietary；variance=5.596634741543622 |
| 6 | Claude Opus 5 (Max) | anthropic | 1516.9669 | votes=17263；license=Proprietary；variance=9.549730467350424 |
| 7 | Claude Opus 4.6 | anthropic | 1514.5553 | votes=39385；license=Proprietary；variance=5.287155356821469 |
| 8 | Claude Opus 5 (High) | anthropic | 1513.1475 | votes=35611；license=Proprietary；variance=6.634560732925276 |
| 9 | Claude Fable 5 (High) | anthropic | 1510.3427 | votes=21727；license=Proprietary；variance=7.75993157322833 |
| 10 | Gemini 3.8 Flash (High) | google | 1509.5398 | votes=27797；license=Proprietary；variance=7.976460153533397 |
| 11 | Claude Opus 4.7 (High) | anthropic | 1505.2715 | votes=30039；license=Proprietary；variance=6.834221590513137 |
| 12 | MiMo-V2.6-Pro | xiaomi | 1501.0966 | votes=1714；license=MIT；variance=54.58941272194625 |
| 13 | Muse Wonder (Max) | meta | 1500.4558 | votes=5081；license=Proprietary；variance=22.358373181891015 |
| 14 | Claude Opus 4.7 | anthropic | 1499.2205 | votes=30804；license=Proprietary；variance=6.799040381820506 |
| 15 | Gemini 3.7 Flash (High) | google | 1493.4247 | votes=15996；license=Proprietary；variance=9.815112141883201 |
| 16 | Kimi K3 (Max) | moonshot | 1491.5572 | votes=17777；license=Kimi K3 license；variance=8.648994830867998 |
| 17 | Qwen3.8-Max | alibaba | 1489.7808 | votes=15966；license=Proprietary；variance=9.499550089875259 |
| 18 | Muse Spark 1.3 (Max) | meta | 1487.2167 | votes=11658；license=Proprietary；variance=11.86627151546119 |
| 19 | Claude Sonnet 5.5 (xHigh) | anthropic | 1487.0767 | votes=5844；license=Proprietary；variance=20.56700974834975 |
| 20 | GLM-5.3 (Max) | zai | 1486.1925 | votes=14002；license=MIT；variance=10.334079757199339 |
| 21 | GPT-5.5 (High) | openai | 1484.0754 | votes=31940；license=Proprietary；variance=6.4623548347856 |
| 22 | Claude Opus 4.8 (High) | anthropic | 1483.9761 | votes=30236；license=Proprietary；variance=6.79746595107393 |
| 23 | Gemini 3.5 Flash (High) | google | 1483.1019 | votes=22869；license=Proprietary；variance=7.284053170907825 |
| 24 | GPT-5.5 | openai | 1482.456 | votes=33332；license=Proprietary；variance=6.290054248041807 |
| 25 | GLM-5.3-Flash | zai | 1482.1203 | votes=22188；license=MIT；variance=8.833875872550959 |
| 26 | Gemini 3.1 Pro Preview | google | 1481.8511 | votes=59544；license=Proprietary；variance=4.301416233470725 |
| 27 | Qwen3.7-Max-Preview | alibaba | 1481.4963 | votes=1709；license=Proprietary；variance=59.6386202741991 |
| 28 | MiMo-V2.5-Pro | xiaomi | 1480.6023 | votes=34685；license=MIT；variance=5.860356875440008 |
| 29 | GPT-5.6 Sol (xHigh) | openai | 1480.4611 | votes=20796；license=Proprietary；variance=8.12411343438896 |
| 30 | Claude Opus 4.8 | anthropic | 1479.7007 | votes=30940；license=Proprietary；variance=6.762621620743176 |

---

### LMArena 文本·主榜·难题(Hard Prompts)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=hard_prompts, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1551.6826 | votes=2815；license=Proprietary；variance=35.73488159289043 |
| 2 | Gemini 4 Argon (High) | google | 1543.1478 | votes=11788；license=Proprietary；variance=11.285572731075222 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1531.8873 | votes=9364；license=Proprietary；variance=13.905255254675689 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1527.7418 | votes=11643；license=Proprietary；variance=11.36341899105548 |
| 5 | Claude Opus 5 (Max) | anthropic | 1525.5744 | votes=23643；license=Proprietary；variance=7.557282543277445 |
| 6 | Claude Opus 4.6 (High) | anthropic | 1524.6757 | votes=54422；license=Proprietary；variance=4.02633480164401 |
| 7 | Claude Opus 5 (High) | anthropic | 1522.7496 | votes=49337；license=Proprietary；variance=4.8801546947574375 |
| 8 | Claude Opus 4.6 | anthropic | 1521.9596 | votes=58681；license=Proprietary；variance=3.8154024982932904 |
| 9 | Muse Wonder (Max) | meta | 1516.1682 | votes=7153；license=Proprietary；variance=15.989322262508574 |
| 10 | Gemini 3.8 Flash (High) | google | 1510.8966 | votes=38719；license=Proprietary；variance=6.53880205174296 |
| 11 | MiMo-V2.6-Pro | xiaomi | 1509.2924 | votes=2706；license=MIT；variance=34.00343475262998 |
| 12 | Claude Fable 5 (High) | anthropic | 1507.8811 | votes=30305；license=Proprietary；variance=6.004027050369716 |
| 13 | Claude Opus 4.7 (High) | anthropic | 1505.6613 | votes=43596；license=Proprietary；variance=5.104112029270318 |
| 14 | Muse Spark 1.3 (Max) | meta | 1501.8414 | votes=16740；license=Proprietary；variance=8.96380485390341 |
| 15 | Claude Opus 4.7 | anthropic | 1499.7767 | votes=44314；license=Proprietary；variance=5.153731819932697 |
| 16 | Gemini 3.7 Flash (High) | google | 1497.5183 | votes=22428；license=Proprietary；variance=7.513287701088082 |
| 17 | Qwen3.8-Max | alibaba | 1497.4902 | votes=23653；license=Proprietary；variance=7.1162273690130275 |
| 18 | Kimi K3 (Max) | moonshot | 1494.797 | votes=26119；license=Kimi K3 license；variance=6.397234753884819 |
| 19 | Muse Spark 1.2 (xHigh) | meta | 1493.8729 | votes=9229；license=Proprietary；variance=13.251938583336466 |
| 20 | GLM-5.3 (Max) | zai | 1492.3369 | votes=19359；license=MIT；variance=8.021492152826337 |
| 21 | GLM-5.3-Flash | zai | 1491.6732 | votes=31982；license=MIT；variance=7.0171439433542915 |
| 22 | GPT-5.5 (High) | openai | 1488.8794 | votes=45435；license=Proprietary；variance=4.890282523677437 |
| 23 | Gemini 3.5 Flash (High) | google | 1488.381 | votes=32412；license=Proprietary；variance=5.376472897520529 |
| 24 | Claude Sonnet 5.5 (xHigh) | anthropic | 1488.3687 | votes=8410；license=Proprietary；variance=14.400339915468773 |
| 25 | GPT-5.5 | openai | 1485.764 | votes=47178；license=Proprietary；variance=4.806178905182647 |
| 26 | Muse Spark 1.1 | meta | 1485.744 | votes=30864；license=Proprietary；variance=5.851732112231128 |
| 27 | Gemini 3.6 Flash (High) | google | 1485.4745 | votes=24168；license=Proprietary；variance=6.853463926102586 |
| 28 | MiMo-V2.5-Pro | xiaomi | 1485.4431 | votes=50885；license=MIT；variance=4.38464581870419 |
| 29 | Gemini 3.5 Flash (Medium) | google | 1485.2277 | votes=31556；license=Proprietary；variance=5.990046448897962 |
| 30 | GPT-5.4 (High) | openai | 1485.0544 | votes=42065；license=Proprietary；variance=5.186507225027449 |

---

### LMArena 文本·主榜·难题·英文(Hard Prompts English)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=hard_prompts_english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 417 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1545.5745 | votes=1040；license=Proprietary；variance=94.94555996308826 |
| 2 | Gemini 4 Argon (High) | google | 1539.6634 | votes=4579；license=Proprietary；variance=24.201734268941827 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1538.1721 | votes=3562；license=Proprietary；variance=31.20195911952512 |
| 4 | Claude Opus 4.6 (High) | anthropic | 1530.8477 | votes=24272；license=Proprietary；variance=6.818140753294502 |
| 5 | Claude Opus 4.6 | anthropic | 1527.9539 | votes=26548；license=Proprietary；variance=6.375038013089525 |
| 6 | Claude Fable 5.1 (Max) | anthropic | 1523.4237 | votes=4652；license=Proprietary；variance=22.980409019269683 |
| 7 | Claude Opus 5 (Max) | anthropic | 1522.4421 | votes=9434；license=Proprietary；variance=13.180540863066852 |
| 8 | Claude Opus 5 (High) | anthropic | 1518.2742 | votes=19830；license=Proprietary；variance=8.547557311725923 |
| 9 | Muse Wonder (Max) | meta | 1517.7334 | votes=2841；license=Proprietary；variance=37.07122435819155 |
| 10 | MiMo-V2.6-Pro | xiaomi | 1515.52 | votes=964；license=MIT；variance=90.92040078345215 |
| 11 | Claude Fable 5 (High) | anthropic | 1509.9486 | votes=12901；license=Proprietary；variance=9.870442445929722 |
| 12 | Claude Opus 4.7 (High) | anthropic | 1507.7937 | votes=20822；license=Proprietary；variance=8.176707075776845 |
| 13 | Gemini 3.8 Flash (High) | google | 1507.237 | votes=15093；license=Proprietary；variance=10.087691733129732 |
| 14 | Qwen3.8-Max | alibaba | 1503.4091 | votes=8942；license=Proprietary；variance=13.245443493411518 |
| 15 | Claude Opus 4.7 | anthropic | 1500.9865 | votes=21129；license=Proprietary；variance=8.011613543773283 |
| 16 | Muse Spark 1.3 (Max) | meta | 1499.5569 | votes=6451；license=Proprietary；variance=17.464146680941568 |
| 17 | GLM-5.3 (Max) | zai | 1498.3293 | votes=7693；license=MIT；variance=14.910360292109008 |
| 18 | Kimi K3 (Max) | moonshot | 1494.9647 | votes=9847；license=Kimi K3 license；variance=11.955653526556503 |
| 19 | Claude Sonnet 5.5 (xHigh) | anthropic | 1494.5965 | votes=3213；license=Proprietary；variance=32.72156509155752 |
| 20 | MiMo-V2.5-Pro | xiaomi | 1493.7827 | votes=21911；license=MIT；variance=7.266424527657638 |
| 21 | Claude Sonnet 4.6 | anthropic | 1493.385 | votes=21341；license=Proprietary；variance=7.615017380682159 |
| 22 | Muse Spark 1.2 (xHigh) | meta | 1492.651 | votes=3635；license=Proprietary；variance=28.365195854181774 |
| 23 | MiMo-V2.6-Flash | xiaomi | 1491.7776 | votes=4879；license=MIT；variance=22.328634787790726 |
| 24 | GLM-5.3-Flash | zai | 1490.8485 | votes=11736；license=MIT；variance=11.26380947704878 |
| 25 | Gemini 3.7 Flash (High) | google | 1488.7558 | votes=8948；license=Proprietary；variance=13.633353086758348 |
| 26 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1487.8092 | votes=3381；license=MIT；variance=28.706338551424754 |
| 27 | Claude Opus 4.8 (High) | anthropic | 1487.11 | votes=18810；license=Proprietary；variance=8.298954923433897 |
| 28 | ERNIE 5.1 | baidu | 1484.7463 | votes=12411；license=Proprietary；variance=11.338250376126163 |
| 29 | Gemini 3.6 Flash (High) | google | 1483.8839 | votes=10160；license=Proprietary；variance=11.854297524464366 |
| 30 | Gemini 3.5 Flash (High) | google | 1482.9848 | votes=13818；license=Proprietary；variance=9.357659143023803 |

---

### LMArena 文本·主榜·专家级(Expert)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=expert, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 369 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1586.6992 | votes=439；license=Proprietary；variance=208.49336067574552 |
| 2 | Gemini 4 Argon (High) | google | 1553.6434 | votes=1929；license=Proprietary；variance=53.185266408986585 |
| 3 | Claude Opus 5 (High) | anthropic | 1553.1392 | votes=8333；license=Proprietary；variance=15.73522308617808 |
| 4 | Claude Opus 5 (Max) | anthropic | 1552.8436 | votes=3859；license=Proprietary；variance=28.140805406611076 |
| 5 | Claude Opus 5.5 (High) | anthropic | 1550.6931 | votes=1518；license=Proprietary；variance=67.03303383146707 |
| 6 | Claude Fable 5.1 (Max) | anthropic | 1544.5872 | votes=1748；license=Proprietary；variance=57.01541631156563 |
| 7 | Claude Opus 4.6 (High) | anthropic | 1543.2793 | votes=7784；license=Proprietary；variance=14.982587745344029 |
| 8 | MiMo-V2.6-Pro | xiaomi | 1541.238 | votes=468；license=MIT；variance=188.50583660184415 |
| 9 | Claude Opus 4.6 | anthropic | 1537.4713 | votes=9283；license=Proprietary；variance=13.245742772546391 |
| 10 | Claude Fable 5 (High) | anthropic | 1535.2541 | votes=5140；license=Proprietary；variance=20.72106537358748 |
| 11 | Gemini 3.8 Flash (High) | google | 1526.827 | votes=6832；license=Proprietary；variance=17.544273309911397 |
| 12 | Claude Opus 4.7 | anthropic | 1520.3078 | votes=7069；license=Proprietary；variance=16.51978165166474 |
| 13 | Claude Opus 4.7 (High) | anthropic | 1519.4514 | votes=6893；license=Proprietary；variance=16.63967147047546 |
| 14 | GLM-5.3 (Max) | zai | 1518.8488 | votes=2956；license=MIT；variance=33.84056745468663 |
| 15 | Muse Wonder (Max) | meta | 1517.9342 | votes=1174；license=Proprietary；variance=78.42420605489812 |
| 16 | Kimi K3 (Max) | moonshot | 1517.6684 | votes=3694；license=Kimi K3 license；variance=26.750673772160685 |
| 17 | GPT-5.6 Sol (xHigh) | openai | 1516.0038 | votes=5003；license=Proprietary；variance=21.197557508205158 |
| 18 | Gemini 3.7 Flash (High) | google | 1514.5779 | votes=3909；license=Proprietary；variance=26.57669214136625 |
| 19 | Muse Spark 1.3 (Max) | meta | 1511.8376 | votes=2743；license=Proprietary；variance=35.560862491282904 |
| 20 | Claude Sonnet 5.5 (xHigh) | anthropic | 1511.7865 | votes=1337；license=Proprietary；variance=71.091427098887 |
| 21 | GLM-5.3-Flash | zai | 1511.1799 | votes=5069；license=MIT；variance=21.956631259267084 |
| 22 | GPT-5.5 (High) | openai | 1507.3747 | votes=7375；license=Proprietary；variance=15.430095423123936 |
| 23 | GPT-5.4 (High) | openai | 1506.0614 | votes=6354；license=Proprietary；variance=17.643774145216312 |
| 24 | Qwen3.8-Max | alibaba | 1505.9267 | votes=3861；license=Proprietary；variance=25.43694938104319 |
| 25 | amazon-nova-experimental-chat (26-02-10) | amazon | 1505.4896 | votes=305；license=Proprietary；variance=268.4658738350318 |
| 26 | GPT-5.5 | openai | 1503.3965 | votes=7668；license=Proprietary；variance=15.160980705129896 |
| 27 | Claude Opus 4.8 (High) | anthropic | 1502.4827 | votes=7054；license=Proprietary；variance=15.882989363132397 |
| 28 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1501.3164 | votes=1518；license=MIT；variance=59.416503313924075 |
| 29 | MiMo-V2.5-Pro | xiaomi | 1501.219 | votes=7650；license=MIT；variance=14.703460634929579 |
| 30 | MiMo-V2.6-Flash | xiaomi | 1500.2243 | votes=2047；license=MIT；variance=47.2203878625234 |

---

### LMArena 文本·主榜·去并列(Exclude Ties)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=exclude_ties, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1565.8866 | votes=3451；license=Proprietary；variance=40.7664406614632 |
| 2 | Gemini 4 Argon (High) | google | 1555.8101 | votes=13969；license=Proprietary；variance=14.044067171020679 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1533.7227 | votes=14871；license=Proprietary；variance=13.504165965350744 |
| 4 | Claude Opus 5.5 (High) | anthropic | 1532.8528 | votes=11119；license=Proprietary；variance=17.125683711424493 |
| 5 | Claude Opus 5 (Max) | anthropic | 1524.3756 | votes=27734；license=Proprietary；variance=9.272535648699746 |
| 6 | Muse Wonder (Max) | meta | 1521.9938 | votes=8312；license=Proprietary；variance=19.74242765986463 |
| 7 | Claude Opus 5 (High) | anthropic | 1519.0245 | votes=57331；license=Proprietary；variance=5.837591841090291 |
| 8 | Claude Opus 4.6 (High) | anthropic | 1517.0187 | votes=65230；license=Proprietary；variance=4.799789271207291 |
| 9 | Gemini 3.8 Flash (High) | google | 1516.1829 | votes=44646；license=Proprietary；variance=8.052417075615049 |
| 10 | Claude Opus 4.6 | anthropic | 1511.7309 | votes=68733；license=Proprietary；variance=4.632942865651703 |
| 11 | Claude Fable 5 (High) | anthropic | 1504.283 | votes=35210；license=Proprietary；variance=7.421397095245709 |
| 12 | Muse Spark 1.3 (Max) | meta | 1503.4336 | votes=19040；license=Proprietary；variance=11.588648171004031 |
| 13 | MiMo-V2.6-Pro | xiaomi | 1502.3273 | votes=3071；license=MIT；variance=41.91401863693072 |
| 14 | Claude Opus 4.7 (High) | anthropic | 1501.6221 | votes=49546；license=Proprietary；variance=6.222187151716876 |
| 15 | Gemini 3.7 Flash (High) | google | 1499.75 | votes=25776；license=Proprietary；variance=9.412414400305156 |
| 16 | Qwen3.8-Max | alibaba | 1495.1007 | votes=26692；license=Proprietary；variance=8.995987868695948 |
| 17 | Muse Spark 1.2 (xHigh) | meta | 1492.8482 | votes=10766；license=Proprietary；variance=15.89739797408476 |
| 18 | Claude Opus 4.7 | anthropic | 1492.258 | votes=50587；license=Proprietary；variance=6.110463806141397 |
| 19 | Gemini 3 Pro | google | 1491.2037 | votes=30170；license=Proprietary；variance=7.362609435739993 |
| 20 | Gemini 3.5 Flash (High) | google | 1491.0926 | votes=36681；license=Proprietary；variance=6.641491988187655 |
| 21 | Gemini 3.1 Pro Preview | google | 1489.5034 | votes=101068；license=Proprietary；variance=3.878160651406557 |
| 22 | Gemini 3.6 Flash (High) | google | 1487.6058 | votes=26976；license=Proprietary；variance=8.606049075674443 |
| 23 | Gemini 3.5 Flash (Medium) | google | 1486.3598 | votes=35593；license=Proprietary；variance=7.463602848360272 |
| 24 | Muse Spark 1.1 | meta | 1485.9259 | votes=34794；license=Proprietary；variance=7.446824259117889 |
| 25 | Kimi K3 (Max) | moonshot | 1482.8662 | votes=30213；license=Kimi K3 license；variance=7.967672359886574 |
| 26 | GLM-5.3 (Max) | zai | 1482.2167 | votes=22872；license=MIT；variance=9.778859532345614 |
| 27 | Qwen3.7-Max-Preview | alibaba | 1479.6417 | votes=3014；license=Proprietary；variance=41.94911414763227 |
| 28 | Muse Spark | meta | 1479.4111 | votes=10699；license=Proprietary；variance=14.321273555172302 |
| 29 | Qwen3.5-Max-Preview | alibaba | 1478.6476 | votes=16511；license=Proprietary；variance=10.994388577917327 |
| 30 | GLM-5.3-Flash | zai | 1478.1672 | votes=36919；license=MIT；variance=8.765850341908013 |

---

### LMArena 文本·主榜·非英语(Non-English)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=non_english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1534.2754 | votes=2908；license=Proprietary；variance=34.23470024730254 |
| 2 | Gemini 4 Argon (High) | google | 1523.9366 | votes=11333；license=Proprietary；variance=11.494994915010993 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1508.6744 | votes=12034；license=Proprietary；variance=10.968269097211818 |
| 4 | Claude Opus 5.5 (High) | anthropic | 1501.7476 | votes=9290；license=Proprietary；variance=13.690193708028326 |
| 5 | Claude Opus 5 (Max) | anthropic | 1500.7604 | votes=22045；license=Proprietary；variance=7.736697343201762 |
| 6 | Claude Opus 5 (High) | anthropic | 1496.1585 | votes=45217；license=Proprietary；variance=5.107269027904984 |
| 7 | Gemini 3.8 Flash (High) | google | 1493.065 | votes=36533；license=Proprietary；variance=6.56422555543755 |
| 8 | Muse Wonder (Max) | meta | 1492.881 | votes=6868；license=Proprietary；variance=16.157697266677328 |
| 9 | Claude Opus 4.6 (High) | anthropic | 1487.2324 | votes=48204；license=Proprietary；variance=4.008208282557305 |
| 10 | Gemini 3.7 Flash (High) | google | 1484.7699 | votes=20751；license=Proprietary；variance=7.865818195261003 |
| 11 | Claude Opus 4.6 | anthropic | 1483.9997 | votes=50434；license=Proprietary；variance=3.8678651555953625 |
| 12 | Muse Spark 1.3 (Max) | meta | 1482.3361 | votes=15757；license=Proprietary；variance=9.123100960819205 |
| 13 | Claude Fable 5 (High) | anthropic | 1482.1254 | votes=26904；license=Proprietary；variance=6.183762658728028 |
| 14 | Claude Opus 4.7 (High) | anthropic | 1480.3807 | votes=34877；license=Proprietary；variance=5.519183800498553 |
| 15 | Muse Spark 1.2 (xHigh) | meta | 1476.3759 | votes=8842；license=Proprietary；variance=13.678651006545417 |
| 16 | Gemini 3.1 Pro Preview | google | 1475.8272 | votes=75697；license=Proprietary；variance=3.2911041684040296 |
| 17 | Gemini 3.5 Flash (High) | google | 1475.5813 | votes=27911；license=Proprietary；variance=5.758082512903965 |
| 18 | MiMo-V2.6-Pro | xiaomi | 1474.5487 | votes=2649；license=MIT；variance=34.54962964448971 |
| 19 | Gemini 3 Pro | google | 1474.3397 | votes=25087；license=Proprietary；variance=5.768408570072589 |
| 20 | Claude Opus 4.7 | anthropic | 1474.2918 | votes=35621；license=Proprietary；variance=5.552887415500673 |
| 21 | Qwen3.8-Max | alibaba | 1474.0801 | votes=22577；license=Proprietary；variance=7.132976986854193 |
| 22 | Qwen3.7-Max-Preview | alibaba | 1472.6893 | votes=2043；license=Proprietary；variance=45.8621724351152 |
| 23 | Gemini 3.5 Flash (Medium) | google | 1472.0134 | votes=27241；license=Proprietary；variance=6.274617740366798 |
| 24 | Muse Spark 1.1 | meta | 1471.801 | votes=27862；license=Proprietary；variance=6.108263159448486 |
| 25 | Gemini 3.6 Flash (High) | google | 1469.8855 | votes=20945；license=Proprietary；variance=7.369308972842785 |
| 26 | GPT-5.5 (High) | openai | 1467.1775 | votes=37733；license=Proprietary；variance=5.242643369243287 |
| 27 | Kimi K3 (Max) | moonshot | 1465.7857 | votes=25561；license=Kimi K3 license；variance=6.471071800515754 |
| 28 | Qwen3.5-Max-Preview | alibaba | 1465.2103 | votes=12409；license=Proprietary；variance=9.26933738282741 |
| 29 | GPT-5.4 (High) | openai | 1465.0985 | votes=35381；license=Proprietary；variance=5.47610106965045 |
| 30 | Muse Spark | meta | 1463.6061 | votes=7450；license=Proprietary；variance=14.078043650772477 |

---

### LMArena 文本·主榜·法语(French)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=french, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 301 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1555.7006 | votes=720；license=Proprietary；variance=151.5390197113319 |
| 2 | Claude Opus 5 (High) | anthropic | 1519.457 | votes=2419；license=Proprietary；variance=51.43538081712809 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1515.6311 | votes=701；license=Proprietary；variance=148.31198029170957 |
| 4 | Claude Opus 4.6 (High) | anthropic | 1512.0494 | votes=2812；license=Proprietary；variance=43.70769664091556 |
| 5 | Claude Fable 5 (High) | anthropic | 1507.4592 | votes=1614；license=Proprietary；variance=69.96348365480611 |
| 6 | Muse Spark 1.3 (Max) | meta | 1506.9238 | votes=862；license=Proprietary；variance=122.00081555027236 |
| 7 | Gemini 3.6 Flash (High) | google | 1502.899 | votes=1159；license=Proprietary；variance=89.97417535784044 |
| 8 | Claude Opus 4.7 (High) | anthropic | 1502.736 | votes=2299；license=Proprietary；variance=52.13299783850876 |
| 9 | Claude Opus 5.5 (High) | anthropic | 1500.8202 | votes=516；license=Proprietary；variance=187.87925640177738 |
| 10 | Qwen3.8-Max | alibaba | 1500.2974 | votes=1297；license=Proprietary；variance=81.57768749522562 |
| 11 | GLM-5.3 (Max) | zai | 1499.2687 | votes=1071；license=MIT；variance=98.0808999952923 |
| 12 | Claude Opus 5 (Max) | anthropic | 1499.0409 | votes=1190；license=Proprietary；variance=89.98558957572484 |
| 13 | Claude Opus 4.6 | anthropic | 1498.9988 | votes=3015；license=Proprietary；variance=41.34476846616296 |
| 14 | Muse Spark 1.2 (xHigh) | meta | 1498.6138 | votes=510；license=Proprietary；variance=197.24753223915096 |
| 15 | Claude Opus 4.7 | anthropic | 1497.3627 | votes=2378；license=Proprietary；variance=51.134317561934004 |
| 16 | Muse Spark | meta | 1495.5201 | votes=479；license=Proprietary；variance=203.94083561085517 |
| 17 | Muse Wonder (Max) | meta | 1495.2946 | votes=443；license=Proprietary；variance=222.00333096160543 |
| 18 | Gemini 3.8 Flash (High) | google | 1493.6135 | votes=2049；license=Proprietary；variance=58.6379724486228 |
| 19 | GPT-5.4 (High) | openai | 1493.5427 | votes=2396；license=Proprietary；variance=50.06245426155398 |
| 20 | Gemini 3 Pro | google | 1493.1978 | votes=967；license=Proprietary；variance=99.39513070856025 |
| 21 | Gemini 3.7 Flash (High) | google | 1492.6612 | votes=1095；license=Proprietary；variance=97.81322742663619 |
| 22 | Muse Spark 1.1 | meta | 1490.9681 | votes=1620；license=Proprietary；variance=68.27318290832831 |
| 23 | Claude Sonnet 5.5 (xHigh) | anthropic | 1490.3191 | votes=503；license=Proprietary；variance=184.69999326302928 |
| 24 | Gemini 3.5 Flash (High) | google | 1490.2765 | votes=1548；license=Proprietary；variance=70.32533693282137 |
| 25 | GLM-5.3-Flash | zai | 1489.2142 | votes=1838；license=MIT；variance=63.33348496307676 |
| 26 | Gemini 3.1 Pro Preview | google | 1487.7177 | votes=4475；license=Proprietary；variance=30.94263037878671 |
| 27 | ERNIE 5.1 | baidu | 1486.6549 | votes=1506；license=Proprietary；variance=73.77759967208327 |
| 28 | MiMo-V2.5-Pro | xiaomi | 1486.1836 | votes=2890；license=MIT；variance=42.98289482568647 |
| 29 | GPT-5.5 | openai | 1484.9535 | votes=2515；license=Proprietary；variance=48.25299457479822 |
| 30 | Qwen3.5-Max-Preview | alibaba | 1484.3896 | votes=749；license=Proprietary；variance=128.03322388508968 |

---

### LMArena 文本·主榜·德语(German)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=german, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 320 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1562.2349 | votes=266；license=Proprietary；variance=408.1325975262582 |
| 2 | Claude Opus 5 (Max) | anthropic | 1521.7168 | votes=640；license=Proprietary；variance=156.32208049814534 |
| 3 | Gemini 3.7 Flash (High) | google | 1517.5158 | votes=518；license=Proprietary；variance=181.1716437480272 |
| 4 | Gemini 3 Pro | google | 1515.6378 | votes=812；license=Proprietary；variance=124.59583977985577 |
| 5 | Claude Opus 5.5 (High) | anthropic | 1504.8657 | votes=213；license=Proprietary；variance=445.1346498461177 |
| 6 | Muse Spark 1.3 (Max) | meta | 1504.491 | votes=375；license=Proprietary；variance=247.44069148140923 |
| 7 | Gemini 3.8 Flash (High) | google | 1503.7755 | votes=909；license=Proprietary；variance=110.01817524162571 |
| 8 | Claude Opus 4.6 (High) | anthropic | 1502.5499 | votes=1361；license=Proprietary；variance=74.99366220556385 |
| 9 | Claude Fable 5.1 (Max) | anthropic | 1502.2897 | votes=355；license=Proprietary；variance=260.3827680571219 |
| 10 | Claude Opus 5 (High) | anthropic | 1501.5186 | votes=1194；license=Proprietary；variance=88.8378012304261 |
| 11 | Muse Spark | meta | 1498.1835 | votes=236；license=Proprietary；variance=395.37410290468165 |
| 12 | GLM-5.3 (Max) | zai | 1497.5322 | votes=464；license=MIT；variance=191.5938973648382 |
| 13 | Gemini 3 Flash | google | 1497.1641 | votes=573；license=Proprietary；variance=162.68646576903748 |
| 14 | Claude Opus 4.7 (High) | anthropic | 1496.3454 | votes=1025；license=Proprietary；variance=92.17645347650888 |
| 15 | Gemini 3.5 Flash (Medium) | google | 1493.4019 | votes=761；license=Proprietary；variance=131.03836263416287 |
| 16 | Gemini 3.5 Flash (High) | google | 1491.2985 | votes=773；license=Proprietary；variance=128.03226361087187 |
| 17 | Gemini 3.1 Pro Preview | google | 1490.938 | votes=2238；license=Proprietary；variance=51.00296871182422 |
| 18 | Claude Opus 4.6 | anthropic | 1489.4931 | votes=1420；license=Proprietary；variance=72.7604156559219 |
| 19 | Qwen3.5-Max-Preview | alibaba | 1487.5407 | votes=383；license=Proprietary；variance=232.67936614240853 |
| 20 | Gemini 2.5 Pro | google | 1487.0271 | votes=2652；license=Proprietary；variance=40.72994836354837 |
| 21 | Claude Opus 4.7 | anthropic | 1485.8235 | votes=1046；license=Proprietary；variance=93.8310061266915 |
| 22 | Kimi K3 (Max) | moonshot | 1483.8778 | votes=781；license=Kimi K3 license；variance=125.55244933298009 |
| 23 | Claude Fable 5 (High) | anthropic | 1483.214 | votes=727；license=Proprietary；variance=131.20675586379753 |
| 24 | Muse Spark 1.2 (xHigh) | meta | 1481.9895 | votes=216；license=Proprietary；variance=411.6505324659922 |
| 25 | GPT-5.5 | openai | 1481.4707 | votes=1115；license=Proprietary；variance=92.98828046968723 |
| 26 | Gemini 3.6 Flash (High) | google | 1480.4024 | votes=593；license=Proprietary；variance=155.01333322250034 |
| 27 | GPT-5.6 Sol (xHigh) | openai | 1474.8137 | votes=713；license=Proprietary；variance=131.14082156801385 |
| 28 | Qwen3.8-Max | alibaba | 1473.9973 | votes=548；license=Proprietary；variance=159.80140430226538 |
| 29 | GPT-5.4 (High) | openai | 1472.073 | votes=1093；license=Proprietary；variance=89.21136584851428 |
| 30 | NVIDIA-Nemotron-3-Ultra-550B-A55B (NVFP4) | nvidia | 1472.0076 | votes=212；license=OpenMDW-1.1；variance=395.49847350218744 |

---

### LMArena 文本·主榜·日语(Japanese)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=japanese, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 288 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.1 (Max) | anthropic | 1560.7922 | votes=360；license=Proprietary；variance=302.5393180609015 |
| 2 | Muse Wonder (Max) | meta | 1537.1998 | votes=199；license=Proprietary；variance=513.5502729081959 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1535.8749 | votes=245；license=Proprietary；variance=403.359722220547 |
| 4 | Gemini 4 Argon (High) | google | 1531.0705 | votes=269；license=Proprietary；variance=388.5821468398032 |
| 5 | Claude Opus 5 (Max) | anthropic | 1520.6962 | votes=650；license=Proprietary；variance=170.55004445972494 |
| 6 | Claude Opus 5 (High) | anthropic | 1515.8822 | votes=1258；license=Proprietary；variance=101.7263558771371 |
| 7 | Gemini 3.8 Flash (High) | google | 1512.0883 | votes=1003；license=Proprietary；variance=119.95838559486918 |
| 8 | Gemini 3.7 Flash (High) | google | 1510.0941 | votes=568；license=Proprietary；variance=189.64727955569546 |
| 9 | Gemini 3 Pro | google | 1509.4784 | votes=475；license=Proprietary；variance=226.90457757949318 |
| 10 | Claude Fable 5 (High) | anthropic | 1503.6002 | votes=689；license=Proprietary；variance=153.30584851766292 |
| 11 | GPT-5.5 (High) | openai | 1500.1755 | votes=904；license=Proprietary；variance=118.21004897838591 |
| 12 | Qwen3.5-Max-Preview | alibaba | 1494.4342 | votes=209；license=Proprietary；variance=508.46602628921477 |
| 13 | Kimi K3 (Max) | moonshot | 1494.4303 | votes=766；license=Kimi K3 license；variance=142.88541980213765 |
| 14 | Gemini 3.1 Pro Preview | google | 1493.4679 | votes=1667；license=Proprietary；variance=72.85376086459266 |
| 15 | Gemini 3.5 Flash (High) | google | 1490.1394 | votes=705；license=Proprietary；variance=147.13450850313745 |
| 16 | Gemini 3 Flash | google | 1489.7236 | votes=339；license=Proprietary；variance=303.2582663070149 |
| 17 | Claude Opus 4.6 (High) | anthropic | 1487.3642 | votes=991；license=Proprietary；variance=110.5965281831754 |
| 18 | GPT-5.4 (High) | openai | 1483.2642 | votes=676；license=Proprietary；variance=156.88952982897416 |
| 19 | Muse Spark 1.3 (Max) | meta | 1480.3407 | votes=419；license=Proprietary；variance=253.00493298571186 |
| 20 | Gemini 3.6 Flash (High) | google | 1477.4566 | votes=631；license=Proprietary；variance=167.72959053329632 |
| 21 | Muse Spark 1.2 (xHigh) | meta | 1475.0094 | votes=233；license=Proprietary；variance=402.351812043353 |
| 22 | GPT-5.5 | openai | 1473.3339 | votes=809；license=Proprietary；variance=133.8913090837749 |
| 23 | Claude Opus 4.6 | anthropic | 1472.7044 | votes=1040；license=Proprietary；variance=105.80164404094359 |
| 24 | Claude Opus 4.7 (High) | anthropic | 1471.8561 | votes=714；license=Proprietary；variance=151.2868692512359 |
| 25 | GPT-5.6 Sol (xHigh) | openai | 1471.4559 | votes=726；license=Proprietary；variance=149.71934210013478 |
| 26 | GLM-5.3 (Max) | zai | 1467.7906 | votes=536；license=MIT；variance=188.7857611710954 |
| 27 | Qwen3.8-Max | alibaba | 1466.365 | votes=626；license=Proprietary；variance=173.90255695316912 |
| 28 | Claude Sonnet 5.5 (xHigh) | anthropic | 1463.3344 | votes=238；license=Proprietary；variance=368.71239661938506 |
| 29 | Claude Opus 4.7 | anthropic | 1462.3558 | votes=811；license=Proprietary；variance=133.5596782095379 |
| 30 | Gemini 3.5 Flash (Medium) | google | 1461.7296 | votes=692；license=Proprietary；variance=157.46702758591078 |

---

### LMArena 文本·主榜·韩语(Korean)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=korean, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 290 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5 (Max) | anthropic | 1515.1261 | votes=723；license=Proprietary；variance=136.55712422168057 |
| 2 | Claude Fable 5.1 (Max) | anthropic | 1510.9305 | votes=297；license=Proprietary；variance=327.93465760285534 |
| 3 | Claude Opus 5 (High) | anthropic | 1509.2798 | votes=1474；license=Proprietary；variance=79.51710252327688 |
| 4 | Claude Opus 5.5 (High) | anthropic | 1505.5387 | votes=238；license=Proprietary；variance=392.7879429271176 |
| 5 | Gemini 4 Argon (High) | google | 1502.9511 | votes=255；license=Proprietary；variance=376.36841265301837 |
| 6 | Muse Spark 1.3 (Max) | meta | 1493.5269 | votes=455；license=Proprietary；variance=217.0003126642727 |
| 7 | Claude Fable 5 (High) | anthropic | 1490.9849 | votes=884；license=Proprietary；variance=121.65559950008173 |
| 8 | Gemini 3.7 Flash (High) | google | 1482.2632 | votes=641；license=Proprietary；variance=162.79383911018672 |
| 9 | Gemini 3.8 Flash (High) | google | 1475.5455 | votes=1041；license=Proprietary；variance=109.1612079823539 |
| 10 | Claude Opus 4.7 | anthropic | 1463.4085 | votes=1153；license=Proprietary；variance=89.08129177942004 |
| 11 | Claude Opus 4.6 | anthropic | 1461.8695 | votes=1598；license=Proprietary；variance=70.24572853116089 |
| 12 | GPT-5.5 (High) | openai | 1460.2872 | votes=1185；license=Proprietary；variance=86.20855801548099 |
| 13 | Muse Spark | meta | 1458.9559 | votes=252；license=Proprietary；variance=385.4302426233354 |
| 14 | Qwen3.8-Max | alibaba | 1458.4629 | votes=718；license=Proprietary；variance=136.39211634481518 |
| 15 | Kimi K3 (Max) | moonshot | 1457.0998 | votes=835；license=Kimi K3 license；variance=116.61606626241202 |
| 16 | Muse Spark 1.1 | meta | 1457.0476 | votes=885；license=Proprietary；variance=111.5165779140112 |
| 17 | Muse Spark 1.2 (xHigh) | meta | 1455.7765 | votes=279；license=Proprietary；variance=301.4371517539985 |
| 18 | Gemini 3.1 Pro Preview | google | 1455.6306 | votes=2398；license=Proprietary；variance=50.23404401879921 |
| 19 | Claude Opus 4.7 (High) | anthropic | 1453.3378 | votes=1115；license=Proprietary；variance=93.55515912530807 |
| 20 | Claude Opus 4.6 (High) | anthropic | 1451.8723 | votes=1447；license=Proprietary；variance=74.34195478175755 |
| 21 | GPT-5.4 (High) | openai | 1449.257 | votes=1120；license=Proprietary；variance=96.3582064073589 |
| 22 | Gemini 3 Pro | google | 1448.5367 | votes=722；license=Proprietary；variance=135.32622958952808 |
| 23 | GPT-5.6 Sol (xHigh) | openai | 1448.4619 | votes=870；license=Proprietary；variance=117.08107540158203 |
| 24 | Gemini 3.5 Flash (Medium) | google | 1447.3406 | votes=882；license=Proprietary；variance=111.0776114663054 |
| 25 | DeepSeek-V4-Pro (High, 20260813) | deepseek | 1446.9731 | votes=198；license=MIT；variance=430.0446337137916 |
| 26 | GPT-5.5 | openai | 1445.4707 | votes=1186；license=Proprietary；variance=88.77555541411768 |
| 27 | Gemini 3.5 Flash (High) | google | 1444.5447 | votes=985；license=Proprietary；variance=98.23595822786939 |
| 28 | GLM-5.3 (Max) | zai | 1444.1472 | votes=523；license=MIT；variance=180.50915919025618 |
| 29 | GPT-6.1 Sol (Max) | openai | 1443.8444 | votes=234；license=Proprietary；variance=393.7876200119999 |
| 30 | Gemini 3 Flash | google | 1443.7491 | votes=582；license=Proprietary；variance=168.67550901854716 |

---

### LMArena 文本·主榜·波兰语(Polish)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=polish, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 244 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Muse Wonder (Max) | meta | 1561.572 | votes=181；license=Proprietary；variance=484.57595612142416 |
| 2 | Gemini 4 Argon (High) | google | 1539.1079 | votes=274；license=Proprietary；variance=370.60769425191967 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1536.3042 | votes=307；license=Proprietary；variance=278.6812955305528 |
| 4 | Claude Opus 5 (Max) | anthropic | 1521.6505 | votes=582；license=Proprietary；variance=151.7499992868153 |
| 5 | Claude Opus 5 (High) | anthropic | 1518.6704 | votes=1149；license=Proprietary；variance=87.31658106596093 |
| 6 | Gemini 3.5 Flash (High) | google | 1515.2369 | votes=814；license=Proprietary；variance=115.69493956930839 |
| 7 | Gemini 3.8 Flash (High) | google | 1509.0142 | votes=894；license=Proprietary；variance=105.58288167195175 |
| 8 | Muse Spark 1.2 (xHigh) | meta | 1508.4966 | votes=201；license=Proprietary；variance=421.3268809021117 |
| 9 | Gemini 3.7 Flash (High) | google | 1506.7574 | votes=552；license=Proprietary；variance=167.68722096343257 |
| 10 | Gemini 3 Pro | google | 1503.1868 | votes=1354；license=Proprietary；variance=70.61104078211035 |
| 11 | Muse Spark 1.1 | meta | 1501.5657 | votes=740；license=Proprietary；variance=127.53016466816075 |
| 12 | Claude Opus 5.5 (High) | anthropic | 1499.9638 | votes=188；license=Proprietary；variance=437.9712906440186 |
| 13 | Gemini 3.5 Flash (Medium) | google | 1499.421 | votes=699；license=Proprietary；variance=131.52308825865646 |
| 14 | Muse Spark 1.3 (Max) | meta | 1499.3615 | votes=387；license=Proprietary；variance=239.74949095019457 |
| 15 | Gemini 3.1 Pro Preview | google | 1497.7432 | votes=2559；license=Proprietary；variance=38.178892937570765 |
| 16 | Claude Opus 4.6 (High) | anthropic | 1496.6813 | votes=1634；license=Proprietary；variance=56.986028633880565 |
| 17 | Gemini 3 Flash | google | 1494.4075 | votes=974；license=Proprietary；variance=94.28411733922485 |
| 18 | Claude Opus 4.7 | anthropic | 1490.1185 | votes=1121；license=Proprietary；variance=81.79895942574001 |
| 19 | Claude Fable 5 (High) | anthropic | 1489.3809 | votes=701；license=Proprietary；variance=125.7895609225151 |
| 20 | Claude Opus 4.6 | anthropic | 1488.7633 | votes=1665；license=Proprietary；variance=58.556772454310604 |
| 21 | Dola Seed 2.0 Pro | bytedance | 1486.412 | votes=1652；license=Proprietary；variance=59.45455022840189 |
| 22 | Claude Sonnet 5.5 (xHigh) | anthropic | 1484.9934 | votes=211；license=Proprietary；variance=388.3847287824547 |
| 23 | ERNIE-5.0-Preview (1022) | baidu | 1482.9294 | votes=216；license=Proprietary；variance=407.3273514866507 |
| 24 | ERNIE-5.0-Preview (1203) | baidu | 1482.8336 | votes=355；license=Proprietary；variance=244.30145120636413 |
| 25 | Claude Opus 4.7 (High) | anthropic | 1479.1359 | votes=1198；license=Proprietary；variance=74.98904830752396 |
| 26 | Gemini 2.5 Pro | google | 1478.9321 | votes=6495；license=Proprietary；variance=18.44384571629729 |
| 27 | Qwen3.8-Max | alibaba | 1477.9431 | votes=534；license=Proprietary；variance=160.19266617386114 |
| 28 | Gemini 3.6 Flash (High) | google | 1476.3623 | votes=542；license=Proprietary；variance=164.3223302747791 |
| 29 | Muse Spark | meta | 1474.3296 | votes=315；license=Proprietary；variance=277.362213163361 |
| 30 | GPT-5.4 (High) | openai | 1472.5741 | votes=1319；license=Proprietary；variance=71.23427555878828 |

---

### LMArena 文本·主榜·俄语(Russian)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=russian, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 383 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1560.8035 | votes=662；license=Proprietary；variance=144.05149891741914 |
| 2 | Gemini 4 Argon (High) | google | 1542.0476 | votes=2584；license=Proprietary；variance=41.14083990944805 |
| 3 | Gemini 3.8 Flash (High) | google | 1519.0382 | votes=8159；license=Proprietary；variance=15.656843684560588 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1517.902 | votes=2704；license=Proprietary；variance=38.816206853522125 |
| 5 | Muse Wonder (Max) | meta | 1516.586 | votes=1614；license=Proprietary；variance=60.28707487311298 |
| 6 | Claude Opus 5.5 (High) | anthropic | 1514.4712 | votes=2123；license=Proprietary；variance=48.28453256595863 |
| 7 | Gemini 3.7 Flash (High) | google | 1511.3848 | votes=4460；license=Proprietary；variance=24.187729382682864 |
| 8 | Claude Opus 5 (Max) | anthropic | 1506.9535 | votes=4564；license=Proprietary；variance=23.56235281108384 |
| 9 | Claude Opus 5 (High) | anthropic | 1506.5225 | votes=9403；license=Proprietary；variance=13.9522229134411 |
| 10 | Claude Fable 5 (High) | anthropic | 1502.1899 | votes=5404；license=Proprietary；variance=19.600773562181335 |
| 11 | Gemini 3.1 Pro Preview | google | 1496.3978 | votes=15534；license=Proprietary；variance=8.584888554622713 |
| 12 | Claude Opus 4.6 | anthropic | 1494.7141 | votes=10380；license=Proprietary；variance=11.258849183737302 |
| 13 | Claude Opus 4.7 (High) | anthropic | 1494.4122 | votes=6843；license=Proprietary；variance=16.595250437153666 |
| 14 | Claude Opus 4.6 (High) | anthropic | 1494.3716 | votes=10002；license=Proprietary；variance=11.677464201606806 |
| 15 | Gemini 3.5 Flash (High) | google | 1493.7915 | votes=5451；license=Proprietary；variance=19.127735374851454 |
| 16 | Muse Spark 1.3 (Max) | meta | 1493.2763 | votes=3588；license=Proprietary；variance=28.962288072457312 |
| 17 | Gemini 3.5 Flash (Medium) | google | 1492.6975 | votes=5408；license=Proprietary；variance=19.596710026618318 |
| 18 | Gemini 3 Pro | google | 1492.244 | votes=5063；license=Proprietary；variance=19.025827445952544 |
| 19 | Gemini 3.6 Flash (High) | google | 1488.2291 | votes=4156；license=Proprietary；variance=24.433154696181067 |
| 20 | Qwen3.8-Max | alibaba | 1485.539 | votes=4999；license=Proprietary；variance=21.073882588801045 |
| 21 | Muse Spark 1.2 (xHigh) | meta | 1485.1634 | votes=1957；license=Proprietary；variance=51.69222261732039 |
| 22 | Claude Opus 4.7 | anthropic | 1484.3516 | votes=7002；license=Proprietary；variance=16.573570463880635 |
| 23 | Muse Spark 1.1 | meta | 1483.0568 | votes=5547；license=Proprietary；variance=18.934871285700737 |
| 24 | Kimi K3 (Max) | moonshot | 1482.686 | votes=5395；license=Kimi K3 license；variance=19.803305087215325 |
| 25 | GPT-5.4 (High) | openai | 1480.4105 | votes=7184；license=Proprietary；variance=15.726290262756555 |
| 26 | Gemini 3 Flash | google | 1480.2935 | votes=4144；license=Proprietary；variance=22.266312656596973 |
| 27 | Qwen3.7-Max-Preview | alibaba | 1479.9725 | votes=403；license=Proprietary；variance=247.11953114717403 |
| 28 | MiMo-V2.6-Pro | xiaomi | 1477.417 | votes=617；license=MIT；variance=140.31005063519635 |
| 29 | Claude Opus 4.8 (High) | anthropic | 1475.1858 | votes=7126；license=Proprietary；variance=15.31792990983872 |
| 30 | GPT-5.5 | openai | 1473.0155 | votes=7389；license=Proprietary；variance=15.103930353924145 |

---

### LMArena 文本·主榜·西班牙语(Spanish)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=spanish, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 302 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5 (Max) | anthropic | 1521.7548 | votes=1112；license=Proprietary；variance=90.96138939690168 |
| 2 | Gemini 4 Argon (High) | google | 1514.1955 | votes=702；license=Proprietary；variance=137.39523598873978 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1512.7847 | votes=661；license=Proprietary；variance=135.52985919844974 |
| 4 | Claude Opus 4.6 | anthropic | 1506.6864 | votes=3024；license=Proprietary；variance=37.52406776373365 |
| 5 | Claude Opus 5 (High) | anthropic | 1504.7971 | votes=2330；license=Proprietary；variance=48.736139768726986 |
| 6 | Claude Opus 4.6 (High) | anthropic | 1503.8399 | votes=2902；license=Proprietary；variance=38.749967311886024 |
| 7 | Claude Opus 5.5 (High) | anthropic | 1503.1415 | votes=488；license=Proprietary；variance=196.93295570976647 |
| 8 | Claude Opus 4.7 (High) | anthropic | 1494.6835 | votes=2051；license=Proprietary；variance=53.187331113702164 |
| 9 | Qwen3.8-Max | alibaba | 1492.5501 | votes=1184；license=Proprietary；variance=83.81605279371402 |
| 10 | Gemini 3.8 Flash (High) | google | 1490.2666 | votes=2040；license=Proprietary；variance=54.14999065652733 |
| 11 | Claude Fable 5 (High) | anthropic | 1489.3002 | votes=1474；license=Proprietary；variance=68.52259513464666 |
| 12 | Muse Spark 1.3 (Max) | meta | 1488.6184 | votes=869；license=Proprietary；variance=114.28462468811927 |
| 13 | Muse Spark 1.2 (xHigh) | meta | 1485.8104 | votes=481；license=Proprietary；variance=189.02202875309854 |
| 14 | Gemini 3.7 Flash (High) | google | 1485.0579 | votes=1097；license=Proprietary；variance=91.56200537561669 |
| 15 | GLM-5.2 (Max) | zai | 1481.5293 | votes=1708；license=MIT；variance=60.065929534422736 |
| 16 | Gemini 3.5 Flash (High) | google | 1480.8254 | votes=1435；license=Proprietary；variance=71.04755053929291 |
| 17 | Gemini 3.1 Pro Preview | google | 1479.5151 | votes=4311；license=Proprietary；variance=28.06395396213919 |
| 18 | Gemini 3.5 Flash (Medium) | google | 1477.242 | votes=1299；license=Proprietary；variance=76.1038274081376 |
| 19 | Kimi K3 (Max) | moonshot | 1476.3825 | votes=1287；license=Kimi K3 license；variance=76.1676213343236 |
| 20 | Gemini 2.5 Pro | google | 1473.7012 | votes=3451；license=Proprietary；variance=31.39978264923434 |
| 21 | Gemini 3.6 Flash (High) | google | 1473.2199 | votes=952；license=Proprietary；variance=104.7828296770681 |
| 22 | GLM-5.3-Flash | zai | 1473.2192 | votes=1844；license=MIT；variance=58.07754289090512 |
| 23 | ERNIE-5.0-Preview (1203) | baidu | 1472.7445 | votes=239；license=Proprietary；variance=352.213376884723 |
| 24 | ERNIE 5.1 | baidu | 1472.4669 | votes=1293；license=Proprietary；variance=82.08340076198282 |
| 25 | Claude Opus 4.7 | anthropic | 1472.2588 | votes=2094；license=Proprietary；variance=49.78896921616471 |
| 26 | GLM-5.3 (Max) | zai | 1470.4929 | votes=993；license=MIT；variance=94.03050071762968 |
| 27 | Qwen3.5-Max-Preview | alibaba | 1470.3006 | votes=801；license=Proprietary；variance=114.00097171806766 |
| 28 | Gemini 3 Pro | google | 1469.5614 | votes=1227；license=Proprietary；variance=79.08580726837947 |
| 29 | GLM-5.1 | zai | 1469.3427 | votes=2284；license=MIT；variance=45.98784921223522 |
| 30 | Gemini 3 Flash | google | 1469.317 | votes=1006；license=Proprietary；variance=91.23185010660988 |

---

### LMArena 文本·主榜·行业·商业/管理/金融运营

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=industry_business_and_management_and_financial_operations, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 412 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1521.6541 | votes=751；license=Proprietary；variance=120.93400233046032 |
| 2 | Gemini 4 Argon (High) | google | 1521.0137 | votes=3103；license=Proprietary；variance=34.05268632052889 |
| 3 | Claude Opus 5 (Max) | anthropic | 1498.3849 | votes=6793；license=Proprietary；variance=16.95288501610022 |
| 4 | Claude Opus 4.6 (High) | anthropic | 1497.0286 | votes=16699；license=Proprietary；variance=8.27918616147244 |
| 5 | Claude Opus 5 (High) | anthropic | 1496.7517 | votes=14115；license=Proprietary；variance=10.434712916887669 |
| 6 | Claude Opus 5.5 (High) | anthropic | 1495.9549 | votes=2624；license=Proprietary；variance=40.00944634769788 |
| 7 | Claude Opus 4.6 | anthropic | 1495.7328 | votes=17749；license=Proprietary；variance=7.918405714681188 |
| 8 | Muse Wonder (Max) | meta | 1495.0129 | votes=1926；license=Proprietary；variance=50.440495928450616 |
| 9 | Claude Fable 5.1 (Max) | anthropic | 1494.2087 | votes=3547；license=Proprietary；variance=28.249174057959564 |
| 10 | Claude Opus 4.7 (High) | anthropic | 1490.2893 | votes=13010；license=Proprietary；variance=10.703871745203116 |
| 11 | Gemini 3.8 Flash (High) | google | 1485.4808 | votes=10678；license=Proprietary；variance=12.365515232330983 |
| 12 | Muse Spark 1.3 (Max) | meta | 1484.3578 | votes=4627；license=Proprietary；variance=22.557594908500032 |
| 13 | Muse Spark 1.2 (xHigh) | meta | 1484.1052 | votes=2563；license=Proprietary；variance=39.42394510024398 |
| 14 | Claude Fable 5 (High) | anthropic | 1480.1119 | votes=9169；license=Proprietary；variance=12.691044671809346 |
| 15 | Gemini 3.7 Flash (High) | google | 1480.1049 | votes=6183；license=Proprietary；variance=17.94852754499875 |
| 16 | Qwen3.8-Max | alibaba | 1478.5234 | votes=6579；license=Proprietary；variance=16.72571990587888 |
| 17 | GPT-5.5 (High) | openai | 1478.2532 | votes=13688；license=Proprietary；variance=10.143151999811732 |
| 18 | Claude Opus 4.7 | anthropic | 1477.7657 | votes=13217；license=Proprietary；variance=10.612482666796899 |
| 19 | GPT-5.4 (High) | openai | 1474.8326 | votes=13070；license=Proprietary；variance=10.535262500816163 |
| 20 | ERNIE 5.1 | baidu | 1473.6934 | votes=7798；license=Proprietary；variance=15.138119893647925 |
| 21 | GPT-5.5 | openai | 1472.7553 | votes=14065；license=Proprietary；variance=10.034967511650768 |
| 22 | Muse Spark 1.1 | meta | 1469.1298 | votes=8885；license=Proprietary；variance=13.212778258998261 |
| 23 | Kimi K3 (Max) | moonshot | 1468.711 | votes=7588；license=Kimi K3 license；variance=14.608738672891166 |
| 24 | Gemini 3.5 Flash (High) | google | 1466.7922 | votes=9386；license=Proprietary；variance=12.18699759916727 |
| 25 | MiMo-V2.6-Pro | xiaomi | 1466.6088 | votes=746；license=MIT；variance=122.8015815502963 |
| 26 | MiMo-V2.5-Pro | xiaomi | 1466.3913 | votes=14980；license=MIT；variance=9.011637720347363 |
| 27 | Gemini 3.6 Flash (High) | google | 1465.1843 | votes=6842；license=Proprietary；variance=15.698252990371683 |
| 28 | Claude Sonnet 4.6 | anthropic | 1463.4183 | votes=14044；license=Proprietary；variance=9.688375934870459 |
| 29 | Qwen3.5-Max-Preview | alibaba | 1462.6907 | votes=4504；license=Proprietary；variance=21.5103205824117 |
| 30 | GLM-5.3-Flash | zai | 1462.1156 | votes=9035；license=MIT；variance=13.636557572116462 |

---

### LMArena 文本·主榜·行业·娱乐/体育/传媒

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=industry_entertainment_and_sports_and_media, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 417 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1526.8905 | votes=1236；license=Proprietary；variance=82.1716889545274 |
| 2 | Gemini 4 Argon (High) | google | 1525.0823 | votes=4987；license=Proprietary；variance=24.863537560707332 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1508.601 | votes=4060；license=Proprietary；variance=29.767635615567606 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1499.4753 | votes=5108；license=Proprietary；variance=23.05345354656204 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1492.312 | votes=19482；license=Proprietary；variance=8.033006513931987 |
| 6 | Muse Wonder (Max) | meta | 1486.8145 | votes=3002；license=Proprietary；variance=37.11544511273231 |
| 7 | Gemini 3.8 Flash (High) | google | 1484.126 | votes=16031；license=Proprietary；variance=10.574546325804276 |
| 8 | Claude Fable 5 (High) | anthropic | 1482.8667 | votes=12245；license=Proprietary；variance=11.13258883623738 |
| 9 | Claude Opus 5 (Max) | anthropic | 1480.6233 | votes=9872；license=Proprietary；variance=13.663662838906127 |
| 10 | Claude Opus 4.6 | anthropic | 1478.0501 | votes=20374；license=Proprietary；variance=7.544591931747008 |
| 11 | Claude Opus 5 (High) | anthropic | 1477.0174 | votes=20247；license=Proprietary；variance=9.24000124141802 |
| 12 | Claude Opus 4.7 (High) | anthropic | 1473.738 | votes=15096；license=Proprietary；variance=10.377756901100263 |
| 13 | Gemini 3.7 Flash (High) | google | 1473.5176 | votes=9203；license=Proprietary；variance=14.444810655943298 |
| 14 | Qwen3.8-Max | alibaba | 1468.7134 | votes=9105；license=Proprietary；variance=13.841846041261114 |
| 15 | Claude Opus 4.7 | anthropic | 1466.6458 | votes=15507；license=Proprietary；variance=10.029891123342663 |
| 16 | Gemini 3.1 Pro Preview | google | 1465.1993 | votes=31357；license=Proprietary；variance=6.027971715693349 |
| 17 | Gemini 3 Pro | google | 1464.4766 | votes=7897；license=Proprietary；variance=14.118149589714744 |
| 18 | Muse Spark 1.3 (Max) | meta | 1461.2517 | votes=6698；license=Proprietary；variance=18.31667726490027 |
| 19 | MiMo-V2.6-Pro | xiaomi | 1459.7316 | votes=978；license=MIT；variance=95.76909460972911 |
| 20 | Gemini 3.5 Flash (Medium) | google | 1459.3446 | votes=12079；license=Proprietary；variance=11.348639846335654 |
| 21 | Gemini 3.5 Flash (High) | google | 1459.0267 | votes=11896；license=Proprietary；variance=11.01838129921027 |
| 22 | Qwen3.5-Max-Preview | alibaba | 1455.9709 | votes=4267；license=Proprietary；variance=23.422905355997464 |
| 23 | Gemini 3.6 Flash (High) | google | 1455.6143 | votes=9301；license=Proprietary；variance=13.463591156123961 |
| 24 | Claude Sonnet 5.5 (xHigh) | anthropic | 1453.5294 | votes=3546；license=Proprietary；variance=31.969604221596196 |
| 25 | Kimi K3 (Max) | moonshot | 1449.5722 | votes=10170；license=Kimi K3 license；variance=12.633993398484922 |
| 26 | GPT-5.6 Sol (xHigh) | openai | 1448.9339 | votes=11573；license=Proprietary；variance=11.900052391235723 |
| 27 | GPT-5.5 (High) | openai | 1448.6876 | votes=16677；license=Proprietary；variance=9.382138255734057 |
| 28 | Muse Spark | meta | 1448.593 | votes=2632；license=Proprietary；variance=37.247701746995666 |
| 29 | Gemini 3 Flash | google | 1448.4747 | votes=5712；license=Proprietary；variance=18.22977805455062 |
| 30 | GLM-5.3 (Max) | zai | 1448.4599 | votes=8169；license=MIT；variance=15.3169614017965 |

---

### LMArena 文本·主榜·行业·法律与政府

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=industry_legal_and_government, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 392 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1546.4817 | votes=297；license=Proprietary；variance=330.134517692387 |
| 2 | Gemini 4 Argon (High) | google | 1540.4228 | votes=1481；license=Proprietary；variance=71.49051856348166 |
| 3 | Claude Opus 5 (Max) | anthropic | 1526.5937 | votes=3139；license=Proprietary；variance=33.51106444484475 |
| 4 | Claude Opus 5 (High) | anthropic | 1520.9904 | votes=6407；license=Proprietary；variance=18.865764025071538 |
| 5 | Claude Opus 5.5 (High) | anthropic | 1519.4636 | votes=1205；license=Proprietary；variance=88.93923962462046 |
| 6 | Muse Wonder (Max) | meta | 1515.2293 | votes=926；license=Proprietary；variance=109.97143295475308 |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1514.9709 | votes=1617；license=Proprietary；variance=63.21827676993273 |
| 8 | Claude Opus 4.6 (High) | anthropic | 1511.4172 | votes=6980；license=Proprietary；variance=16.424485028873065 |
| 9 | Claude Opus 4.6 | anthropic | 1508.6008 | votes=7210；license=Proprietary；variance=15.957599562092486 |
| 10 | Muse Spark 1.2 (xHigh) | meta | 1504.6441 | votes=1115；license=Proprietary；variance=87.71369235201595 |
| 11 | Claude Opus 4.7 (High) | anthropic | 1504.5267 | votes=5243；license=Proprietary；variance=20.979178456605503 |
| 12 | Gemini 3.8 Flash (High) | google | 1503.338 | votes=5057；license=Proprietary；variance=23.08812730816709 |
| 13 | Kimi K3 (Max) | moonshot | 1499.5394 | votes=3163；license=Kimi K3 license；variance=32.233098571792866 |
| 14 | Claude Fable 5 (High) | anthropic | 1499.0524 | votes=3888；license=Proprietary；variance=27.42052533733322 |
| 15 | Muse Spark 1.3 (Max) | meta | 1498.6751 | votes=2129；license=Proprietary；variance=47.10286197518726 |
| 16 | Gemini 3.7 Flash (High) | google | 1496.224 | votes=2859；license=Proprietary；variance=36.55358905631801 |
| 17 | Qwen3.8-Max | alibaba | 1494.8378 | votes=2659；license=Proprietary；variance=38.24997305013425 |
| 18 | GPT-5.5 (High) | openai | 1491.7816 | votes=5612；license=Proprietary；variance=19.581049058423787 |
| 19 | Gemini 3 Pro | google | 1491.3894 | votes=3029；license=Proprietary；variance=30.63243205489965 |
| 20 | GLM-5.2 (Max) | zai | 1488.9146 | votes=4459；license=MIT；variance=23.495348386172555 |
| 21 | MiMo-V2.6-Pro | xiaomi | 1488.6591 | votes=348；license=MIT；variance=265.8884465102799 |
| 22 | Claude Opus 4.7 | anthropic | 1488.3131 | votes=5430；license=Proprietary；variance=20.248196585056757 |
| 23 | Gemini 3.5 Flash (Medium) | google | 1486.867 | votes=3856；license=Proprietary；variance=27.05323496318958 |
| 24 | Gemini 3.5 Flash (High) | google | 1486.7172 | votes=4074；license=Proprietary；variance=25.24059037366182 |
| 25 | Gemini 3.1 Pro Preview | google | 1485.9384 | votes=11049；license=Proprietary；variance=11.368620388054286 |
| 26 | GPT-5.4 (High) | openai | 1485.779 | votes=5233；license=Proprietary；variance=20.81233819277202 |
| 27 | Muse Spark | meta | 1484.6484 | votes=1020；license=Proprietary；variance=94.04109783015092 |
| 28 | Qwen3.5-Max-Preview | alibaba | 1483.8095 | votes=1741；license=Proprietary；variance=52.32883047855858 |
| 29 | GPT-5.5 | openai | 1481.9299 | votes=5918；license=Proprietary；variance=18.45569607218445 |
| 30 | Muse Spark 1.1 | meta | 1480.7527 | votes=4004；license=Proprietary；variance=26.11071165322167 |

---

### LMArena 文本·主榜·行业·生命/物理/社会科学

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=industry_life_and_physical_and_social_science, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 417 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1545.4952 | votes=2996；license=Proprietary；variance=35.435419780480224 |
| 2 | Gemini 4 Carbon (High) | google | 1536.3991 | votes=667；license=Proprietary；variance=141.8459259087048 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1534.7313 | votes=3299；license=Proprietary；variance=31.024977345440924 |
| 4 | Claude Opus 5 (Max) | anthropic | 1533.1432 | votes=6142；license=Proprietary；variance=18.00398584675257 |
| 5 | Gemini 3.8 Flash (High) | google | 1523.4102 | votes=9845；license=Proprietary；variance=13.085972821012733 |
| 6 | Claude Opus 5.5 (High) | anthropic | 1522.5859 | votes=2470；license=Proprietary；variance=43.320510155036665 |
| 7 | Claude Opus 5 (High) | anthropic | 1520.3453 | votes=12930；license=Proprietary；variance=11.038533494647437 |
| 8 | Claude Opus 4.6 (High) | anthropic | 1518.4845 | votes=14204；license=Proprietary；variance=9.178346837384122 |
| 9 | Qwen3.8-Max | alibaba | 1512.7243 | votes=5559；license=Proprietary；variance=19.129555005082555 |
| 10 | Muse Wonder (Max) | meta | 1511.933 | votes=1831；license=Proprietary；variance=53.84416354588826 |
| 11 | Claude Opus 4.6 | anthropic | 1511.0312 | votes=15009；license=Proprietary；variance=8.766467865118324 |
| 12 | Gemini 3.7 Flash (High) | google | 1509.9594 | votes=5749；license=Proprietary；variance=18.830894671014345 |
| 13 | Muse Spark 1.3 (Max) | meta | 1508.1163 | votes=4148；license=Proprietary；variance=25.42804785208281 |
| 14 | Claude Opus 4.7 (High) | anthropic | 1508.0262 | votes=11032；license=Proprietary；variance=11.716717235400417 |
| 15 | Claude Fable 5 (High) | anthropic | 1506.7758 | votes=7563；license=Proprietary；variance=14.674665948216859 |
| 16 | MiMo-V2.6-Pro | xiaomi | 1506.4434 | votes=613；license=MIT；variance=140.13206771062093 |
| 17 | Kimi K3 (Max) | moonshot | 1506.3805 | votes=6337；license=Kimi K3 license；variance=16.789556583156642 |
| 18 | GLM-5.3 (Max) | zai | 1498.8739 | votes=5156；license=MIT；variance=20.315930899184764 |
| 19 | Claude Opus 4.7 | anthropic | 1497.3012 | votes=11180；license=Proprietary；variance=11.716643925597657 |
| 20 | Qwen3.5-Max-Preview | alibaba | 1497.2508 | votes=3727；license=Proprietary；variance=25.469439453054687 |
| 21 | Muse Spark 1.2 (xHigh) | meta | 1496.9653 | votes=2253；license=Proprietary；variance=43.54045679810857 |
| 22 | Gemini 3.1 Pro Preview | google | 1496.2043 | votes=22350；license=Proprietary；variance=6.659722189592025 |
| 23 | Gemini 3.5 Flash (Medium) | google | 1495.6042 | votes=7807；license=Proprietary；variance=14.128282685956133 |
| 24 | Gemini 3.5 Flash (High) | google | 1493.5053 | votes=8032；license=Proprietary；variance=13.423524485036692 |
| 25 | Gemini 3.6 Flash (High) | google | 1489.5492 | votes=5835；license=Proprietary；variance=17.4449015585357 |
| 26 | GLM-5.2 (Max) | zai | 1488.4068 | votes=9195；license=MIT；variance=12.328743261269858 |
| 27 | GLM-5.3-Flash | zai | 1486.2715 | votes=8132；license=MIT；variance=14.71752265939991 |
| 28 | GPT-5.5 (High) | openai | 1485.6558 | votes=11596；license=Proprietary；variance=10.919300187926856 |
| 29 | Gemini 3 Pro | google | 1485.1466 | votes=6955；license=Proprietary；variance=15.080074755752904 |
| 30 | GPT-5.5 | openai | 1484.9064 | votes=11783；license=Proprietary；variance=10.784455534151698 |

---

### LMArena 文本·主榜·行业·数学

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=industry_mathematical, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 402 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1553.0973 | votes=1122；license=Proprietary；variance=86.5747501420646 |
| 2 | Claude Opus 5 (High) | anthropic | 1543.7693 | votes=4288；license=Proprietary；variance=27.022527930034197 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1541.3147 | votes=1098；license=Proprietary；variance=86.35644572456697 |
| 4 | Claude Opus 5 (Max) | anthropic | 1540.9655 | votes=2065；license=Proprietary；variance=48.992705885212864 |
| 5 | Gemini 4 Carbon (High) | google | 1536.1641 | votes=241；license=Proprietary；variance=403.4054019744466 |
| 6 | Claude Opus 5.5 (High) | anthropic | 1535.527 | votes=836；license=Proprietary；variance=113.13642605992523 |
| 7 | Claude Opus 4.6 (High) | anthropic | 1524.9716 | votes=4449；license=Proprietary；variance=24.39714900556623 |
| 8 | Gemini 3.8 Flash (High) | google | 1518.9796 | votes=3518；license=Proprietary；variance=31.319785400122 |
| 9 | Claude Fable 5 (High) | anthropic | 1517.1939 | votes=2702；license=Proprietary；variance=37.25589205709117 |
| 10 | Claude Opus 4.6 | anthropic | 1516.1826 | votes=5094；license=Proprietary；variance=21.65282826701025 |
| 11 | MiMo-V2.6-Pro | xiaomi | 1515.6303 | votes=232；license=MIT；variance=378.33608233832007 |
| 12 | Claude Opus 4.7 (High) | anthropic | 1508.9596 | votes=3653；license=Proprietary；variance=29.06969974562405 |
| 13 | Kimi K3 (Max) | moonshot | 1507.4292 | votes=2144；license=Kimi K3 license；variance=46.30918193176656 |
| 14 | Claude Sonnet 5.5 (xHigh) | anthropic | 1506.3203 | votes=681；license=Proprietary；variance=135.44151498952596 |
| 15 | GPT-6.1 Sol (Max) | openai | 1502.7538 | votes=677；license=Proprietary；variance=127.02693837671256 |
| 16 | GLM-5.3 (Max) | zai | 1501.627 | votes=1623；license=MIT；variance=58.51007707360939 |
| 17 | Gemini 3.7 Flash (High) | google | 1500.5267 | votes=2115；license=Proprietary；variance=47.03904575986886 |
| 18 | Muse Wonder (Max) | meta | 1499.5626 | votes=648；license=Proprietary；variance=140.68322262525461 |
| 19 | GPT-5.4 (High) | openai | 1496.2825 | votes=3544；license=Proprietary；variance=29.103917789545626 |
| 20 | Qwen3.8-Max | alibaba | 1496.0643 | votes=2082；license=Proprietary；variance=46.604404267148055 |
| 21 | amazon-nova-experimental-chat (26-02-10) | amazon | 1496.0255 | votes=201；license=Proprietary；variance=405.0112302486935 |
| 22 | Claude Opus 4.8 (High) | anthropic | 1496.0145 | votes=3474；license=Proprietary；variance=29.420291367292215 |
| 23 | Claude Opus 4.7 | anthropic | 1495.6354 | votes=3858；license=Proprietary；variance=27.37922238044705 |
| 24 | GPT-5.5 (High) | openai | 1495.0295 | votes=3969；license=Proprietary；variance=26.54637173266061 |
| 25 | Gemini 3.5 Flash (Medium) | google | 1494.3061 | votes=2694；license=Proprietary；variance=37.269197687195195 |
| 26 | GPT-5.6 Sol (xHigh) | openai | 1493.9259 | votes=2519；license=Proprietary；variance=40.34565587828365 |
| 27 | GLM-5.3-Flash | zai | 1493.8039 | votes=2826；license=MIT；variance=36.73476091980807 |
| 28 | Muse Spark 1.3 (Max) | meta | 1493.4354 | votes=1480；license=Proprietary；variance=63.788912144650304 |
| 29 | ERNIE 5.1 | baidu | 1491.0945 | votes=2042；license=Proprietary；variance=47.42626792674536 |
| 30 | MiMo-V2.5-Pro | xiaomi | 1490.7722 | votes=4231；license=MIT；variance=24.793032039876273 |

---

### LMArena 文本·主榜·行业·医疗健康

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=industry_medicine_and_healthcare, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 390 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1534.6986 | votes=1234；license=Proprietary；variance=82.43859277498142 |
| 2 | Claude Fable 5.1 (Max) | anthropic | 1533.0899 | votes=1492；license=Proprietary；variance=67.9088248803912 |
| 3 | Claude Opus 5 (Max) | anthropic | 1526.0683 | votes=2775；license=Proprietary；variance=38.11531342892612 |
| 4 | Gemini 4 Carbon (High) | google | 1520.6325 | votes=293；license=Proprietary；variance=330.5330472606561 |
| 5 | Qwen3.8-Max | alibaba | 1510.5968 | votes=2348；license=Proprietary；variance=44.50063531692899 |
| 6 | Claude Opus 5 (High) | anthropic | 1509.9524 | votes=5630；license=Proprietary；variance=20.971793448630557 |
| 7 | Claude Opus 5.5 (High) | anthropic | 1507.7118 | votes=998；license=Proprietary；variance=106.50256830292705 |
| 8 | Gemini 3.8 Flash (High) | google | 1505.7884 | votes=4128；license=Proprietary；variance=28.262675547402953 |
| 9 | Muse Wonder (Max) | meta | 1504.2118 | votes=756；license=Proprietary；variance=123.81482542918594 |
| 10 | Claude Opus 4.6 (High) | anthropic | 1504.1455 | votes=6432；license=Proprietary；variance=17.699532466121077 |
| 11 | Gemini 3.7 Flash (High) | google | 1498.7325 | votes=2482；license=Proprietary；variance=42.36466997724082 |
| 12 | Qwen3.5-Max-Preview | alibaba | 1497.5898 | votes=1644；license=Proprietary；variance=57.25330858066911 |
| 13 | Claude Opus 4.6 | anthropic | 1497.02 | votes=6699；license=Proprietary；variance=17.099399684646112 |
| 14 | Claude Opus 4.7 (High) | anthropic | 1495.7068 | votes=4943；license=Proprietary；variance=22.16607960866076 |
| 15 | Muse Spark 1.3 (Max) | meta | 1495.4971 | votes=1741；license=Proprietary；variance=58.354645493381746 |
| 16 | Gemini 3 Pro | google | 1492.3328 | votes=2659；license=Proprietary；variance=35.755326784057274 |
| 17 | MiMo-V2.6-Pro | xiaomi | 1491.7625 | votes=262；license=MIT；variance=339.60155050041703 |
| 18 | Claude Opus 4.7 | anthropic | 1490.5246 | votes=4986；license=Proprietary；variance=22.17926351716292 |
| 19 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1489.5811 | votes=942；license=MIT；variance=103.35769099673541 |
| 20 | Kimi K3 (Max) | moonshot | 1488.3591 | votes=2732；license=Kimi K3 license；variance=36.95395655412022 |
| 21 | ERNIE 5.1 | baidu | 1488.0385 | votes=2902；license=Proprietary；variance=34.99037052664415 |
| 22 | Gemini 3.1 Pro Preview | google | 1485.6946 | votes=10029；license=Proprietary；variance=12.676784368836454 |
| 23 | Muse Spark 1.2 (xHigh) | meta | 1484.9888 | votes=971；license=Proprietary；variance=104.21402491822842 |
| 24 | Gemini 3.5 Flash (High) | google | 1483.8699 | votes=3561；license=Proprietary；variance=29.060786026917768 |
| 25 | Gemini 3.5 Flash (Medium) | google | 1482.9362 | votes=3452；license=Proprietary；variance=30.089546761104156 |
| 26 | Claude Fable 5 (High) | anthropic | 1481.5086 | votes=3318；license=Proprietary；variance=31.709649699319115 |
| 27 | GLM-5.3 (Max) | zai | 1481.1209 | votes=2288；license=MIT；variance=44.91521453022842 |
| 28 | Qwen3.7-Max-Preview | alibaba | 1479.0532 | votes=324；license=Proprietary；variance=295.9231140822163 |
| 29 | Muse Spark 1.1 | meta | 1478.3829 | votes=3435；license=Proprietary；variance=30.13581199842944 |
| 30 | GLM-5.3-Flash | zai | 1477.5106 | votes=3334；license=MIT；variance=31.952185054946785 |

---

### LMArena 文本·主榜·行业·软件与 IT 服务

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=industry_software_and_it_services, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1553.0447 | votes=1661；license=Proprietary；variance=58.124044343272 |
| 2 | Gemini 4 Argon (High) | google | 1542.908 | votes=6588；license=Proprietary；variance=17.164346890737285 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1534.5482 | votes=5097；license=Proprietary；variance=21.71918202897346 |
| 4 | Claude Opus 5 (Max) | anthropic | 1527.5236 | votes=13264；license=Proprietary；variance=10.30561943736303 |
| 5 | Claude Opus 5 (High) | anthropic | 1527.2202 | votes=27974；license=Proprietary；variance=7.042374972907122 |
| 6 | Claude Opus 4.6 | anthropic | 1526.3989 | votes=35189；license=Proprietary；variance=5.12311192830212 |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1526.3507 | votes=6549；license=Proprietary；variance=16.92363169345544 |
| 8 | MiMo-V2.6-Pro | xiaomi | 1526.1416 | votes=1688；license=MIT；variance=52.96920039326841 |
| 9 | Claude Opus 4.6 (High) | anthropic | 1525.3535 | votes=32370；license=Proprietary；variance=5.382524166860246 |
| 10 | Muse Wonder (Max) | meta | 1521.6324 | votes=4107；license=Proprietary；variance=25.305510095851265 |
| 11 | Claude Opus 4.7 (High) | anthropic | 1516.1707 | votes=26151；license=Proprietary；variance=6.812248012603839 |
| 12 | Claude Fable 5 (High) | anthropic | 1511.9681 | votes=17246；license=Proprietary；variance=8.009696175375272 |
| 13 | Gemini 3.8 Flash (High) | google | 1509.8707 | votes=22275；license=Proprietary；variance=8.175347505285211 |
| 14 | Muse Spark 1.3 (Max) | meta | 1508.4685 | votes=9612；license=Proprietary；variance=12.672643473631622 |
| 15 | Muse Spark 1.2 (xHigh) | meta | 1507.8393 | votes=5391；license=Proprietary；variance=20.058539768353487 |
| 16 | Claude Opus 4.7 | anthropic | 1506.3072 | votes=26477；license=Proprietary；variance=6.82671117846512 |
| 17 | GLM-5.3-Flash | zai | 1501.938 | votes=18749；license=MIT；variance=8.985403394548223 |
| 18 | Gemini 3.7 Flash (High) | google | 1500.052 | votes=13155；license=Proprietary；variance=10.21641841894643 |
| 19 | Qwen3.8-Max | alibaba | 1499.4962 | votes=14059；license=Proprietary；variance=9.54733174969076 |
| 20 | Claude Sonnet 5.5 (xHigh) | anthropic | 1498.7471 | votes=4696；license=Proprietary；variance=22.84055891942029 |
| 21 | Muse Spark 1.1 | meta | 1498.5093 | votes=18057；license=Proprietary；variance=7.9485821497091935 |
| 22 | Kimi K3 (Max) | moonshot | 1498.0066 | votes=15425；license=Kimi K3 license；variance=8.56244422853752 |
| 23 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1496.3558 | votes=5493；license=MIT；variance=18.487598841284473 |
| 24 | GLM-5.3 (Max) | zai | 1495.4885 | votes=11173；license=MIT；variance=11.199165089836228 |
| 25 | Qwen3.7-Max-Preview | alibaba | 1494.7199 | votes=1613；license=Proprietary；variance=59.93354942566349 |
| 26 | MiMo-V2.5-Pro | xiaomi | 1494.5545 | votes=30534；license=MIT；variance=5.7988156671001425 |
| 27 | Gemini 3.5 Flash (High) | google | 1493.5934 | votes=19397；license=Proprietary；variance=7.324170266627248 |
| 28 | MiMo-V2.6-Flash | xiaomi | 1493.3249 | votes=7899；license=MIT；variance=14.729476175422542 |
| 29 | GPT-5.5 (High) | openai | 1492.7317 | votes=27394；license=Proprietary；variance=6.443586359282146 |
| 30 | Gemini 3.6 Flash (High) | google | 1492.0682 | votes=14535；license=Proprietary；variance=9.202590073052567 |

---

### LMArena 文本·主榜·行业·写作/文学/语言

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=industry_writing_and_literature_and_language, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 418 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1543.0488 | votes=1330；license=Proprietary；variance=77.88795320999557 |
| 2 | Gemini 4 Argon (High) | google | 1535.7806 | votes=5518；license=Proprietary；variance=22.19874275037381 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1528.7901 | votes=4518；license=Proprietary；variance=26.975163523174075 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1514.3015 | votes=5814；license=Proprietary；variance=20.466158521741978 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1502.1243 | votes=22320；license=Proprietary；variance=7.049118141305031 |
| 6 | Claude Fable 5 (High) | anthropic | 1501.8285 | votes=13162；license=Proprietary；variance=10.447882749215806 |
| 7 | Claude Opus 5 (Max) | anthropic | 1498.6083 | votes=10706；license=Proprietary；variance=12.770796372112303 |
| 8 | Gemini 3.8 Flash (High) | google | 1496.6344 | votes=17308；license=Proprietary；variance=9.91019688932892 |
| 9 | Muse Wonder (Max) | meta | 1496.0262 | votes=3364；license=Proprietary；variance=32.831429811952646 |
| 10 | Claude Opus 5 (High) | anthropic | 1493.9962 | votes=21750；license=Proprietary；variance=8.668422150856285 |
| 11 | Claude Opus 4.7 (High) | anthropic | 1492.3982 | votes=16535；license=Proprietary；variance=9.41815817875213 |
| 12 | Claude Opus 4.6 | anthropic | 1491.8504 | votes=22708；license=Proprietary；variance=6.79872904310263 |
| 13 | Gemini 3.7 Flash (High) | google | 1487.7955 | votes=9682；license=Proprietary；variance=13.662257005638425 |
| 14 | Gemini 3.1 Pro Preview | google | 1481.1178 | votes=34587；license=Proprietary；variance=5.472055426297983 |
| 15 | Claude Opus 4.7 | anthropic | 1479.2495 | votes=16949；license=Proprietary；variance=9.257419427955647 |
| 16 | Gemini 3.5 Flash (High) | google | 1478.4532 | votes=12658；license=Proprietary；variance=10.306231253963569 |
| 17 | Qwen3.8-Max | alibaba | 1478.1602 | votes=9643；license=Proprietary；variance=13.111502602257172 |
| 18 | Gemini 3 Pro | google | 1477.9868 | votes=9560；license=Proprietary；variance=12.27139450786473 |
| 19 | Muse Spark 1.3 (Max) | meta | 1474.831 | votes=7343；license=Proprietary；variance=16.610477386391324 |
| 20 | Gemini 3.5 Flash (Medium) | google | 1473.2045 | votes=12825；license=Proprietary；variance=10.641257542109278 |
| 21 | Claude Sonnet 5.5 (xHigh) | anthropic | 1471.0327 | votes=3899；license=Proprietary；variance=29.1029798442764 |
| 22 | Gemini 3.6 Flash (High) | google | 1470.0845 | votes=9831；license=Proprietary；variance=12.894257438770392 |
| 23 | GLM-5.3 (Max) | zai | 1469.9313 | votes=8929；license=MIT；variance=14.056179336083975 |
| 24 | MiMo-V2.6-Pro | xiaomi | 1469.2705 | votes=1050；license=MIT；variance=86.50172564765465 |
| 25 | Kimi K3 (Max) | moonshot | 1468.1971 | votes=11077；license=Kimi K3 license；variance=11.789686038159816 |
| 26 | GPT-5.5 (High) | openai | 1466.0264 | votes=18124；license=Proprietary；variance=8.653191805306655 |
| 27 | Qwen3.5-Max-Preview | alibaba | 1465.907 | votes=5162；license=Proprietary；variance=19.35271740047578 |
| 28 | GPT-5.6 Sol (xHigh) | openai | 1464.0853 | votes=12399；license=Proprietary；variance=11.22264798203906 |
| 29 | GPT-5.5 | openai | 1463.7964 | votes=18484；license=Proprietary；variance=8.630948483089416 |
| 30 | Claude Opus 4.8 (High) | anthropic | 1462.1644 | votes=17270；license=Proprietary；variance=8.745114869259423 |

---

### LMArena 文本·风格控制·综合(Overall)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1526.4957 | votes=4483；license=Proprietary；variance=22.87470997708115 |
| 2 | Gemini 4 Argon (High) | google | 1522.6255 | votes=18399；license=Proprietary；variance=7.98593681480976 |
| 3 | Muse Wonder (Max) | meta | 1513.1136 | votes=11229；license=Proprietary；variance=11.063300373383074 |
| 4 | Claude Opus 5.5 (High) | anthropic | 1505.0984 | votes=14849；license=Proprietary；variance=9.677567065664237 |
| 5 | Claude Fable 5 (High) | anthropic | 1504.0257 | votes=46601；license=Proprietary；variance=4.471628248018671 |
| 6 | Claude Fable 5.1 (Max) | anthropic | 1503.6508 | votes=19892；license=Proprietary；variance=8.101121570744565 |
| 7 | Claude Opus 4.6 (High) | anthropic | 1503.1717 | votes=85548；license=Proprietary；variance=2.7382693683571038 |
| 8 | Claude Opus 4.7 (High) | anthropic | 1500.9896 | votes=65007；license=Proprietary；variance=3.6748736578899046 |
| 9 | Gemini 3.8 Flash (High) | google | 1497.7816 | votes=59680；license=Proprietary；variance=4.631697064961353 |
| 10 | Claude Opus 4.6 | anthropic | 1496.3125 | votes=90487；license=Proprietary；variance=2.6141521818518454 |
| 11 | Muse Spark 1.3 (Max) | meta | 1495.4818 | votes=25672；license=Proprietary；variance=6.754247756592864 |
| 12 | Claude Opus 4.7 | anthropic | 1493.8354 | votes=66092；license=Proprietary；variance=3.6787731487374926 |
| 13 | Muse Spark 1.2 (xHigh) | meta | 1493.3045 | votes=14436；license=Proprietary；variance=9.177910036692827 |
| 14 | Claude Opus 5 (High) | anthropic | 1490.3848 | votes=75732；license=Proprietary；variance=3.355744657083167 |
| 15 | Muse Spark 1.1 | meta | 1490.235 | votes=46714；license=Proprietary；variance=4.469314617854303 |
| 16 | Claude Opus 5 (Max) | anthropic | 1489.3719 | votes=36681；license=Proprietary；variance=5.6999894355816085 |
| 17 | Muse Spark | meta | 1489.1501 | votes=14119；license=Proprietary；variance=8.55845490774629 |
| 18 | Gemini 3.7 Flash (High) | google | 1488.9127 | votes=34346；license=Proprietary；variance=5.588366689929034 |
| 19 | Kimi K3 (Max) | moonshot | 1488.0628 | votes=40814；license=Kimi K3 license；variance=4.873158906577251 |
| 20 | Gemini 3.1 Pro Preview | google | 1486.8061 | votes=134284；license=Proprietary；variance=2.2109367487200546 |
| 21 | Gemini 3 Pro | google | 1485.5924 | votes=42019；license=Proprietary；variance=3.7409018073484397 |
| 22 | GPT-5.6 Sol (xHigh) | openai | 1485.4244 | votes=45082；license=Proprietary；variance=4.614142586663918 |
| 23 | Qwen3.8-Max | alibaba | 1483.0305 | votes=36028；license=Proprietary；variance=5.611041141542544 |
| 24 | GPT-6.1 Sol (Max) | openai | 1482.8 | votes=12539；license=Proprietary；variance=10.726034385126862 |
| 25 | Gemini 3.6 Flash (High) | google | 1482.5764 | votes=36116；license=Proprietary；variance=5.07990883901935 |
| 26 | GLM-5.3 (Max) | zai | 1482.4488 | votes=30776；license=MIT；variance=5.9475393650245465 |
| 27 | Claude Opus 4.8 (High) | anthropic | 1481.7105 | votes=64088；license=Proprietary；variance=3.8765547344898645 |
| 28 | GPT-5.5 (High) | openai | 1481.4777 | votes=69197；license=Proprietary；variance=3.60287502178156 |
| 29 | MiMo-V2.6-Pro | xiaomi | 1479.4628 | votes=4189；license=MIT；variance=22.647984717248136 |
| 30 | Gemini 3.5 Flash (High) | google | 1477.735 | votes=48503；license=Proprietary；variance=3.919841169262416 |

---

### LMArena 文本·风格控制·英语(English)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1524.9012 | votes=7066；license=Proprietary；variance=16.665544119878213 |
| 2 | Gemini 4 Carbon (High) | google | 1523.5064 | votes=1575；license=Proprietary；variance=62.3235699256035 |
| 3 | Muse Wonder (Max) | meta | 1518.8473 | votes=4361；license=Proprietary；variance=24.95931148971951 |
| 4 | Claude Opus 5.5 (High) | anthropic | 1515.3286 | votes=5556；license=Proprietary；variance=20.896315375337025 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1513.5641 | votes=37341；license=Proprietary；variance=4.9940759498257385 |
| 6 | Claude Fable 5 (High) | anthropic | 1511.9087 | votes=19694；license=Proprietary；variance=7.417382913463385 |
| 7 | Claude Opus 4.7 (High) | anthropic | 1509.7014 | votes=30128；license=Proprietary；variance=6.242674731668932 |
| 8 | Claude Opus 4.6 | anthropic | 1506.5734 | votes=40051；license=Proprietary；variance=4.699431760701364 |
| 9 | Claude Fable 5.1 (Max) | anthropic | 1502.6106 | votes=7856；license=Proprietary；variance=14.614829024081793 |
| 10 | Muse Spark 1.3 (Max) | meta | 1500.4641 | votes=9911；license=Proprietary；variance=12.426361779978022 |
| 11 | Gemini 3.8 Flash (High) | google | 1500.332 | votes=23144；license=Proprietary；variance=8.036746915262588 |
| 12 | Claude Opus 4.7 | anthropic | 1500.0878 | votes=30471；license=Proprietary；variance=6.158911680612028 |
| 13 | Muse Spark | meta | 1496.3342 | votes=6669；license=Proprietary；variance=15.276965055101154 |
| 14 | GPT-6.1 Sol (Max) | openai | 1493.9394 | votes=4693；license=Proprietary；variance=23.71059531346797 |
| 15 | Claude Opus 5 (High) | anthropic | 1493.7263 | votes=30510；license=Proprietary；variance=6.580894356802755 |
| 16 | Kimi K3 (Max) | moonshot | 1493.3516 | votes=15247；license=Kimi K3 license；variance=8.581036756704266 |
| 17 | Muse Spark 1.2 (xHigh) | meta | 1493.3205 | votes=5594；license=Proprietary；variance=19.245217766129368 |
| 18 | MiMo-V2.6-Pro | xiaomi | 1493.3073 | votes=1536；license=MIT；variance=57.96163777132864 |
| 19 | Claude Opus 5 (Max) | anthropic | 1492.8198 | votes=14635；license=Proprietary；variance=9.69634445178734 |
| 20 | Qwen3.8-Max | alibaba | 1491.2889 | votes=13451；license=Proprietary；variance=9.808005421910599 |
| 21 | GLM-5.3 (Max) | zai | 1491.017 | votes=12156；license=MIT；variance=10.641667941156173 |
| 22 | Claude Opus 4.8 (High) | anthropic | 1490.1412 | votes=28017；license=Proprietary；variance=6.450281539713789 |
| 23 | Gemini 3.1 Pro Preview | google | 1490.0933 | votes=58579；license=Proprietary；variance=3.8765566212137337 |
| 24 | GPT-5.6 Sol (xHigh) | openai | 1489.971 | votes=17973；license=Proprietary；variance=8.13626471306523 |
| 25 | Muse Spark 1.1 | meta | 1489.7954 | votes=18851；license=Proprietary；variance=7.649694446418702 |
| 26 | Gemini 3 Pro | google | 1487.4711 | votes=16929；license=Proprietary；variance=7.691846575055954 |
| 27 | Gemini 3.7 Flash (High) | google | 1486.3034 | votes=13593；license=Proprietary；variance=10.037018569849094 |
| 28 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1486.0981 | votes=5132；license=MIT；variance=19.70351360860097 |
| 29 | Gemini 3.6 Flash (High) | google | 1485.9947 | votes=15169；license=Proprietary；variance=8.961977480243151 |
| 30 | GPT-6 Astra (Max) | openai | 1485.0636 | votes=7102；license=Proprietary；variance=15.832777354469824 |

---

### LMArena 文本·风格控制·中文(Chinese)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=chinese, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 395 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1590.093 | votes=453；license=Proprietary；variance=219.16447781438256 |
| 2 | Gemini 4 Argon (High) | google | 1580.1911 | votes=1474；license=Proprietary；variance=70.15582305805862 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1570.5489 | votes=1296；license=Proprietary；variance=79.7986255393697 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1566.0662 | votes=1594；license=Proprietary；variance=65.4826092418048 |
| 5 | Claude Fable 5 (High) | anthropic | 1556.5822 | votes=3458；license=Proprietary；variance=30.044092710648282 |
| 6 | Claude Opus 4.6 (High) | anthropic | 1550.2479 | votes=6004；license=Proprietary；variance=19.23545363463322 |
| 7 | Claude Opus 5 (High) | anthropic | 1548.2148 | votes=6080；license=Proprietary；variance=20.348626570784376 |
| 8 | Claude Opus 5 (Max) | anthropic | 1546.8113 | votes=2916；license=Proprietary；variance=37.24558875608982 |
| 9 | Muse Wonder (Max) | meta | 1545.0191 | votes=911；license=Proprietary；variance=102.77081464099788 |
| 10 | Gemini 3.7 Flash (High) | google | 1543.524 | votes=2748；license=Proprietary；variance=37.84812259418842 |
| 11 | Claude Opus 4.6 | anthropic | 1543.4451 | votes=6240；license=Proprietary；variance=18.30404094743366 |
| 12 | Claude Sonnet 5.5 (xHigh) | anthropic | 1541.6535 | votes=1128；license=Proprietary；variance=87.68363875355226 |
| 13 | Qwen3.8-Max | alibaba | 1539.9572 | votes=2729；license=Proprietary；variance=37.89153172594671 |
| 14 | Kimi K3 (Max) | moonshot | 1539.8862 | votes=2990；license=Kimi K3 license；variance=33.55972030984264 |
| 15 | GPT-5.6 Sol (xHigh) | openai | 1539.2702 | votes=3522；license=Proprietary；variance=29.746979808664044 |
| 16 | GLM-5.3 (Max) | zai | 1538.791 | votes=2408；license=MIT；variance=42.58435437989505 |
| 17 | Gemini 3.8 Flash (High) | google | 1538.4693 | votes=4911；license=Proprietary；variance=23.681735622599213 |
| 18 | Claude Opus 4.7 (High) | anthropic | 1537.4462 | votes=4164；license=Proprietary；variance=25.017770665658464 |
| 19 | Claude Opus 4.7 | anthropic | 1535.752 | votes=4123；license=Proprietary；variance=26.002416979457443 |
| 20 | Gemini 3.6 Flash (High) | google | 1530.8177 | votes=2678；license=Proprietary；variance=36.46554106346661 |
| 21 | GLM-5.3-Flash | zai | 1529.7484 | votes=3900；license=MIT；variance=28.430859197973046 |
| 22 | Muse Spark 1.1 | meta | 1529.5418 | votes=3660；license=Proprietary；variance=29.118411223676254 |
| 23 | Muse Spark 1.3 (Max) | meta | 1528.9435 | votes=2004；license=Proprietary；variance=49.21738109074725 |
| 24 | GPT-6.1 Sol (Max) | openai | 1527.7113 | votes=1133；license=Proprietary；variance=83.89562950768895 |
| 25 | Gemini 3.1 Pro Preview | google | 1526.6834 | votes=9291；license=Proprietary；variance=13.095872315090672 |
| 26 | Muse Spark | meta | 1526.0892 | votes=975；license=Proprietary；variance=103.58366027769624 |
| 27 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1525.7427 | votes=1053；license=MIT；variance=89.47193046366185 |
| 28 | GPT-5.5 | openai | 1525.6343 | votes=4447；license=Proprietary；variance=24.805810503973305 |
| 29 | GLM-5.2 (Max) | zai | 1525.5076 | votes=4000；license=MIT；variance=25.94684131937942 |
| 30 | Claude Opus 4.8 (High) | anthropic | 1525.3319 | votes=4354；license=Proprietary；variance=23.947547830792153 |

---

### LMArena 文本·风格控制·编程(Coding)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=coding, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 414 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1568.1532 | votes=1129；license=Proprietary；variance=88.26102259664859 |
| 2 | Gemini 4 Argon (High) | google | 1552.586 | votes=4459；license=Proprietary；variance=24.683264405059834 |
| 3 | Claude Fable 5 (High) | anthropic | 1551.3715 | votes=11974；license=Proprietary；variance=10.579408463229251 |
| 4 | Claude Opus 4.7 (High) | anthropic | 1550.8087 | votes=18564；license=Proprietary；variance=8.863051447483194 |
| 5 | Claude Opus 5.5 (High) | anthropic | 1549.2436 | votes=3360；license=Proprietary；variance=32.440769263443435 |
| 6 | Muse Wonder (Max) | meta | 1548.0869 | votes=2801；license=Proprietary；variance=36.50194336852446 |
| 7 | GPT-6 Astra (Max) | openai | 1547.9428 | votes=4152；license=Proprietary；variance=25.447365965033303 |
| 8 | Claude Opus 4.6 (High) | anthropic | 1547.4943 | votes=22053；license=Proprietary；variance=7.334703932651858 |
| 9 | Claude Opus 4.6 | anthropic | 1546.6431 | votes=24960；license=Proprietary；variance=6.745162249801046 |
| 10 | Claude Opus 4.7 | anthropic | 1546.4064 | votes=18782；license=Proprietary；variance=8.72110539105609 |
| 11 | GPT-6.1 Sol (Max) | openai | 1544.3116 | votes=2698；license=Proprietary；variance=40.43745068431608 |
| 12 | Muse Spark 1.2 (xHigh) | meta | 1544.1273 | votes=3732；license=Proprietary；variance=28.741180493847203 |
| 13 | Kimi K3 (Max) | moonshot | 1538.2501 | votes=10238；license=Kimi K3 license；variance=11.835447444278097 |
| 14 | Claude Fable 5.1 (Max) | anthropic | 1536.2537 | votes=3948；license=Proprietary；variance=26.605225376125517 |
| 15 | MiMo-V2.6-Pro | xiaomi | 1536.1798 | votes=1136；license=MIT；variance=80.81353853393357 |
| 16 | Claude Opus 5 (High) | anthropic | 1533.6049 | votes=19417；license=Proprietary；variance=8.954642874530103 |
| 17 | Claude Opus 4.8 (High) | anthropic | 1533.5282 | votes=17422；license=Proprietary；variance=8.7163789667484 |
| 18 | GPT-5.6 Sol (xHigh) | openai | 1533.198 | votes=11955；license=Proprietary；variance=11.153560890676538 |
| 19 | Muse Spark 1.3 (Max) | meta | 1532.9733 | votes=6690；license=Proprietary；variance=17.227925071770073 |
| 20 | Muse Spark 1.1 | meta | 1532.8362 | votes=12872；license=Proprietary；variance=10.394191587187263 |
| 21 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1530.5076 | votes=7778；license=Proprietary；variance=13.562312713743257 |
| 22 | Gemini 3.8 Flash (High) | google | 1530.3709 | votes=15469；license=Proprietary；variance=10.102064461972617 |
| 23 | Claude Opus 4.8 | anthropic | 1529.5631 | votes=18110；license=Proprietary；variance=8.648397035495474 |
| 24 | Claude Opus 5 (Max) | anthropic | 1529.2565 | votes=9119；license=Proprietary；variance=13.781139885402606 |
| 25 | Claude Sonnet 4.6 | anthropic | 1528.6605 | votes=19686；license=Proprietary；variance=8.1771023664266 |
| 26 | Muse Spark | meta | 1528.5264 | votes=3941；license=Proprietary；variance=25.534529168582086 |
| 27 | GLM-5.3-Flash | zai | 1527.6876 | votes=12782；license=MIT；variance=11.308633763690137 |
| 28 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1524.8106 | votes=3855；license=MIT；variance=25.65481978318411 |
| 29 | Qwen3.7-Max-Preview | alibaba | 1524.6717 | votes=1156；license=Proprietary；variance=85.12708298697005 |
| 30 | Qwen3.8-Max | alibaba | 1523.721 | votes=9760；license=Proprietary；variance=12.77492603291711 |

---

### LMArena 文本·风格控制·数学(Math)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=math, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 404 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1535.4917 | votes=982；license=Proprietary；variance=96.31864943894946 |
| 2 | Claude Fable 5.1 (Max) | anthropic | 1523.5045 | votes=976；license=Proprietary；variance=93.09441684066421 |
| 3 | Claude Fable 5 (High) | anthropic | 1520.8145 | votes=2311；license=Proprietary；variance=40.51682505630298 |
| 4 | Claude Opus 5 (High) | anthropic | 1520.3641 | votes=3624；license=Proprietary；variance=29.81196018542919 |
| 5 | Gemini 3.8 Flash (High) | google | 1517.3827 | votes=3002；license=Proprietary；variance=35.29697283709342 |
| 6 | Claude Opus 5.5 (High) | anthropic | 1516.7469 | votes=751；license=Proprietary；variance=121.78108904383384 |
| 7 | Claude Opus 5 (Max) | anthropic | 1516.481 | votes=1754；license=Proprietary；variance=54.35426063863634 |
| 8 | Claude Opus 4.6 (High) | anthropic | 1516.1528 | votes=4365；license=Proprietary；variance=23.23164423723807 |
| 9 | Qwen3.8-Max | alibaba | 1504.9871 | votes=1815；license=Proprietary；variance=52.50268357510204 |
| 10 | GPT-6.1 Sol (Max) | openai | 1504.1369 | votes=653；license=Proprietary；variance=134.0719686511932 |
| 11 | GLM-5.3-Flash | zai | 1503.6291 | votes=2482；license=MIT；variance=40.63551711592688 |
| 12 | Muse Spark 1.3 (Max) | meta | 1503.5519 | votes=1273；license=Proprietary；variance=71.39404344737521 |
| 13 | Gemini 3.6 Flash (High) | google | 1503.3665 | votes=1758；license=Proprietary；variance=51.909832019523584 |
| 14 | Claude Opus 4.6 | anthropic | 1503.3199 | votes=4886；license=Proprietary；variance=21.447183264761573 |
| 15 | Claude Opus 4.7 (High) | anthropic | 1503.1227 | votes=3269；license=Proprietary；variance=29.70657638689456 |
| 16 | Gemini 3.7 Flash (High) | google | 1502.6773 | votes=1746；license=Proprietary；variance=54.877225060490765 |
| 17 | Kimi K3 (Max) | moonshot | 1501.5535 | votes=1843；license=Kimi K3 license；variance=51.34458339164626 |
| 18 | GPT-5.5 | openai | 1499.7288 | votes=3506；license=Proprietary；variance=28.68351508847043 |
| 19 | GLM-5.3 (Max) | zai | 1498.1439 | votes=1331；license=MIT；variance=67.8977170299574 |
| 20 | Gemini 3.5 Flash (High) | google | 1496.6463 | votes=2378；license=Proprietary；variance=40.226768202938935 |
| 21 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1496.6425 | votes=730；license=MIT；variance=117.98941002714531 |
| 22 | GPT-5.6 Sol (xHigh) | openai | 1493.7456 | votes=2164；license=Proprietary；variance=43.28914463500393 |
| 23 | Muse Wonder (Max) | meta | 1493.6834 | votes=591；license=Proprietary；variance=145.06278036718697 |
| 24 | GPT-5.5 (High) | openai | 1492.1048 | votes=3459；license=Proprietary；variance=28.062146067835403 |
| 25 | Muse Spark 1.1 | meta | 1491.7411 | votes=2169；license=Proprietary；variance=44.00850833063294 |
| 26 | Claude Opus 4.8 (High) | anthropic | 1491.6808 | votes=2970；license=Proprietary；variance=32.45112932430811 |
| 27 | GPT-5.4 (High) | openai | 1491.1362 | votes=3375；license=Proprietary；variance=29.12579592855043 |
| 28 | Claude Opus 4.7 | anthropic | 1491.1112 | votes=3376；license=Proprietary；variance=29.74344303413905 |
| 29 | Muse Spark 1.2 (xHigh) | meta | 1489.5059 | votes=744；license=Proprietary；variance=121.9694912198326 |
| 30 | GLM-5.2 (Max) | zai | 1488.2227 | votes=2484；license=MIT；variance=37.41799627320555 |

---

### LMArena 文本·风格控制·创意写作(Creative Writing)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=creative_writing, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 417 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1525.287 | votes=4299；license=Proprietary；variance=29.133290988080265 |
| 2 | Claude Opus 5.5 (High) | anthropic | 1517.8346 | votes=3536；license=Proprietary；variance=35.38368931286038 |
| 3 | Gemini 4 Carbon (High) | google | 1514.3494 | votes=1040；license=Proprietary；variance=101.68451096838254 |
| 4 | Claude Fable 5 (High) | anthropic | 1501.5347 | votes=10085；license=Proprietary；variance=13.1754668151483 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1499.1721 | votes=15863；license=Proprietary；variance=9.52023072989785 |
| 6 | Muse Wonder (Max) | meta | 1492.3782 | votes=2556；license=Proprietary；variance=43.381239395825084 |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1490.2431 | votes=4541；license=Proprietary；variance=26.378501857004625 |
| 8 | Claude Opus 4.7 (High) | anthropic | 1488.6928 | votes=11748；license=Proprietary；variance=12.436360465062899 |
| 9 | Gemini 3.8 Flash (High) | google | 1488.6065 | votes=13414；license=Proprietary；variance=12.053253061032978 |
| 10 | Gemini 3.7 Flash (High) | google | 1487.3893 | votes=7641；license=Proprietary；variance=17.08969680399156 |
| 11 | Gemini 3 Pro | google | 1484.4585 | votes=6536；license=Proprietary；variance=17.245317993967483 |
| 12 | Claude Opus 4.7 | anthropic | 1482.3962 | votes=11972；license=Proprietary；variance=12.215645375872672 |
| 13 | Gemini 3.1 Pro Preview | google | 1481.7333 | votes=25045；license=Proprietary；variance=7.068002186892146 |
| 14 | Claude Opus 4.6 | anthropic | 1477.4242 | votes=16093；license=Proprietary；variance=9.05112223171925 |
| 15 | Claude Opus 5 (Max) | anthropic | 1473.4381 | votes=8398；license=Proprietary；variance=16.17990321283809 |
| 16 | Claude Opus 5 (High) | anthropic | 1471.4427 | votes=16988；license=Proprietary；variance=10.598687390488795 |
| 17 | GPT-5.6 Sol (xHigh) | openai | 1470.5598 | votes=9515；license=Proprietary；variance=14.089208979613446 |
| 18 | Gemini 3.6 Flash (High) | google | 1470.4943 | votes=7548；license=Proprietary；variance=16.53078448232379 |
| 19 | Qwen3.8-Max | alibaba | 1470.0286 | votes=7292；license=Proprietary；variance=17.125066837722024 |
| 20 | Claude Opus 4.8 (High) | anthropic | 1469.9648 | votes=12766；license=Proprietary；variance=11.074068092387211 |
| 21 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1469.743 | votes=5686；license=Proprietary；variance=17.702902034054187 |
| 22 | Gemini 3.5 Flash (Medium) | google | 1469.6188 | votes=9453；license=Proprietary；variance=14.048314105719168 |
| 23 | Muse Spark 1.3 (Max) | meta | 1466.6857 | votes=5677；license=Proprietary；variance=21.381114260150028 |
| 24 | Gemini 3.5 Flash (High) | google | 1464.3607 | votes=9458；license=Proprietary；variance=13.449170284801518 |
| 25 | Muse Spark | meta | 1464.0501 | votes=2030；license=Proprietary；variance=48.703193987971574 |
| 26 | Grok 4.20 Beta 1 | xai | 1463.7129 | votes=4162；license=Proprietary；variance=24.30873745171906 |
| 27 | Claude Opus 4.8 | anthropic | 1463.544 | votes=12806；license=Proprietary；variance=10.904133735056527 |
| 28 | Claude Sonnet 5.5 (xHigh) | anthropic | 1462.7229 | votes=3081；license=Proprietary；variance=38.42278404403287 |
| 29 | Claude Opus 4.5 (20251101) | anthropic | 1461.3037 | votes=11380；license=Proprietary；variance=10.441966179391153 |
| 30 | Kimi K3 (Max) | moonshot | 1460.5097 | votes=8383；license=Kimi K3 license；variance=14.857315231793708 |

---

### LMArena 文本·风格控制·指令遵循(Instruction Following)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=instruction_following, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1527.6384 | votes=6671；license=Proprietary；variance=18.11297002627625 |
| 2 | Gemini 4 Carbon (High) | google | 1524.4263 | votes=1509；license=Proprietary；variance=65.94911758688197 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1518.4875 | votes=5185；license=Proprietary；variance=22.652157580341797 |
| 4 | Claude Opus 4.6 (High) | anthropic | 1510.9379 | votes=27631；license=Proprietary；variance=6.279852568530213 |
| 5 | Claude Fable 5 (High) | anthropic | 1508.6952 | votes=16481；license=Proprietary；variance=8.654871252511395 |
| 6 | Claude Opus 4.7 (High) | anthropic | 1502.3632 | votes=22696；license=Proprietary；variance=7.639588044204803 |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1502.2962 | votes=6050；license=Proprietary；variance=19.230141851734526 |
| 8 | Muse Wonder (Max) | meta | 1500.8616 | votes=3987；license=Proprietary；variance=27.57968961453514 |
| 9 | Claude Opus 4.6 | anthropic | 1497.9922 | votes=30308；license=Proprietary；variance=5.779417007942726 |
| 10 | Claude Opus 5 (High) | anthropic | 1496.2715 | votes=26817；license=Proprietary；variance=7.546666867092414 |
| 11 | Claude Opus 5 (Max) | anthropic | 1493.608 | votes=12780；license=Proprietary；variance=11.170436588660884 |
| 12 | Gemini 3.8 Flash (High) | google | 1492.8816 | votes=21742；license=Proprietary；variance=8.53883590911377 |
| 13 | Claude Opus 4.7 | anthropic | 1492.8291 | votes=23252；license=Proprietary；variance=7.428451512950212 |
| 14 | Claude Opus 4.8 (High) | anthropic | 1491.5108 | votes=22647；license=Proprietary；variance=7.3152071114542325 |
| 15 | GPT-5.6 Sol (xHigh) | openai | 1490.7139 | votes=15762；license=Proprietary；variance=9.262592298178362 |
| 16 | Kimi K3 (Max) | moonshot | 1489.1387 | votes=13643；license=Kimi K3 license；variance=9.63444679082866 |
| 17 | Gemini 3.7 Flash (High) | google | 1485.9896 | votes=12404；license=Proprietary；variance=11.26169522318958 |
| 18 | GPT-6.1 Sol (Max) | openai | 1485.044 | votes=3988；license=Proprietary；variance=27.944375675575742 |
| 19 | Muse Spark 1.3 (Max) | meta | 1483.6622 | votes=9271；license=Proprietary；variance=13.274362387255687 |
| 20 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1483.6443 | votes=9872；license=Proprietary；variance=11.47554793390675 |
| 21 | Claude Sonnet 5.5 (xHigh) | anthropic | 1480.9645 | votes=4611；license=Proprietary；variance=23.899354058388052 |
| 22 | GLM-5.3 (Max) | zai | 1480.2947 | votes=10275；license=MIT；variance=12.266044603112384 |
| 23 | Gemini 3.1 Pro Preview | google | 1479.7564 | votes=46069；license=Proprietary；variance=4.537845765642736 |
| 24 | Muse Spark 1.2 (xHigh) | meta | 1478.7653 | votes=5092；license=Proprietary；variance=21.341313792259204 |
| 25 | Claude Opus 4.8 | anthropic | 1478.1538 | votes=23285；license=Proprietary；variance=7.3433244583530755 |
| 26 | GPT-5.5 (High) | openai | 1477.4924 | votes=23933；license=Proprietary；variance=7.300149675030165 |
| 27 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1476.4584 | votes=4920；license=MIT；variance=21.1094789895993 |
| 28 | Qwen3.8-Max | alibaba | 1475.4596 | votes=12740；license=Proprietary；variance=10.542743356125326 |
| 29 | GPT-5.5 | openai | 1474.778 | votes=24741；license=Proprietary；variance=7.140841810485531 |
| 30 | Claude Opus 4.5 (20251101) | anthropic | 1474.3743 | votes=21790；license=Proprietary；variance=6.471501074327386 |

---

### LMArena 文本·风格控制·多轮对话(Multi-Turn)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=multi_turn, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 417 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1560.0266 | votes=638；license=Proprietary；variance=156.91392284665102 |
| 2 | Gemini 4 Argon (High) | google | 1539.6283 | votes=2623；license=Proprietary；variance=42.0986350120698 |
| 3 | Muse Wonder (Max) | meta | 1524.8316 | votes=1657；license=Proprietary；variance=62.184076549239926 |
| 4 | Claude Fable 5 (High) | anthropic | 1517.0643 | votes=7577；license=Proprietary；variance=15.20622865528455 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1516.6899 | votes=14484；license=Proprietary；variance=9.585507217559817 |
| 6 | Claude Opus 4.7 (High) | anthropic | 1515.7426 | votes=11416；license=Proprietary；variance=12.216615776956942 |
| 7 | Claude Opus 4.7 | anthropic | 1513.9797 | votes=11700；license=Proprietary；variance=12.151821621972637 |
| 8 | Muse Spark 1.2 (xHigh) | meta | 1511.932 | votes=2197；license=Proprietary；variance=48.1096118610654 |
| 9 | Claude Opus 4.6 | anthropic | 1509.8082 | votes=15779；license=Proprietary；variance=8.909474103822664 |
| 10 | Gemini 3.8 Flash (High) | google | 1505.1991 | votes=9099；license=Proprietary；variance=14.443124885441083 |
| 11 | Kimi K3 (Max) | moonshot | 1501.4954 | votes=6251；license=Kimi K3 license；variance=17.680886170530627 |
| 12 | Claude Opus 5.5 (High) | anthropic | 1497.288 | votes=2056；license=Proprietary；variance=51.234833954975414 |
| 13 | Claude Opus 4.8 (High) | anthropic | 1496.8758 | votes=11210；license=Proprietary；variance=11.571515467683327 |
| 14 | Muse Spark 1.1 | meta | 1496.4538 | votes=7174；license=Proprietary；variance=15.820176384590686 |
| 15 | Qwen3.8-Max | alibaba | 1496.3395 | votes=5453；license=Proprietary；variance=20.044238182913695 |
| 16 | Gemini 3.1 Pro Preview | google | 1495.7305 | votes=22673；license=Proprietary；variance=6.930911061912414 |
| 17 | Gemini 3 Pro | google | 1495.7217 | votes=6849；license=Proprietary；variance=15.727809405428616 |
| 18 | GPT-5.2 Chat (20260210) | openai | 1494.3189 | votes=6796；license=Proprietary；variance=15.92188874544327 |
| 19 | Claude Opus 4.8 | anthropic | 1493.8345 | votes=11434；license=Proprietary；variance=11.60963479279785 |
| 20 | Muse Spark | meta | 1493.327 | votes=2280；license=Proprietary；variance=44.756924367626354 |
| 21 | GPT-5.4 (High) | openai | 1492.897 | votes=11966；license=Proprietary；variance=11.396497457690147 |
| 22 | Muse Spark 1.3 (Max) | meta | 1491.8735 | votes=3873；license=Proprietary；variance=27.131376326163632 |
| 23 | GPT-5.6 Sol (xHigh) | openai | 1490.4874 | votes=7387；license=Proprietary；variance=15.795371158840918 |
| 24 | Gemini 3.6 Flash (High) | google | 1489.2694 | votes=5831；license=Proprietary；variance=18.65741081974138 |
| 25 | Claude Fable 5.1 (Max) | anthropic | 1488.994 | votes=2680；license=Proprietary；variance=38.54501038323463 |
| 26 | Gemini 3.7 Flash (High) | google | 1488.2439 | votes=5311；license=Proprietary；variance=21.280084525541167 |
| 27 | GPT-5.5 (High) | openai | 1487.4179 | votes=11815；license=Proprietary；variance=11.709507078183144 |
| 28 | GPT-6.1 Sol (Max) | openai | 1487.0828 | votes=1822；license=Proprietary；variance=56.273426641337316 |
| 29 | Claude Opus 5 (Max) | anthropic | 1486.8425 | votes=5511；license=Proprietary；variance=19.975067490309677 |
| 30 | Claude Opus 5 (High) | anthropic | 1485.6554 | votes=11838；license=Proprietary；variance=11.931618061838277 |

---

### LMArena 文本·风格控制·长查询(Longer Query)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=longer_query, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 397 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1542.6155 | votes=8243；license=Proprietary；variance=15.820384573149939 |
| 2 | Gemini 4 Carbon (High) | google | 1538.1335 | votes=1999；license=Proprietary；variance=52.76016117573357 |
| 3 | Claude Fable 5 (High) | anthropic | 1522.1501 | votes=21727；license=Proprietary；variance=7.787098344627276 |
| 4 | Claude Opus 4.6 (High) | anthropic | 1521.613 | votes=36348；license=Proprietary；variance=5.693327399657327 |
| 5 | Claude Opus 5.5 (High) | anthropic | 1520.5197 | votes=6548；license=Proprietary；variance=19.515938444340932 |
| 6 | Claude Opus 4.6 | anthropic | 1516.2364 | votes=39385；license=Proprietary；variance=5.393640249696149 |
| 7 | Claude Opus 4.7 (High) | anthropic | 1515.0738 | votes=30039；license=Proprietary；variance=6.919305864306108 |
| 8 | Gemini 3.8 Flash (High) | google | 1512.5069 | votes=27797；license=Proprietary；variance=7.990624107393462 |
| 9 | Claude Fable 5.1 (Max) | anthropic | 1511.5317 | votes=8346；license=Proprietary；variance=15.342229785171146 |
| 10 | Muse Wonder (Max) | meta | 1510.6439 | votes=5081；license=Proprietary；variance=22.610498165361903 |
| 11 | Claude Opus 4.7 | anthropic | 1507.6815 | votes=30804；license=Proprietary；variance=6.864695798426968 |
| 12 | Claude Opus 4.8 (High) | anthropic | 1503.1884 | votes=30236；license=Proprietary；variance=6.810283931842404 |
| 13 | Claude Opus 5 (High) | anthropic | 1502.9431 | votes=35611；license=Proprietary；variance=6.7325868936980475 |
| 14 | Claude Opus 5 (Max) | anthropic | 1502.3865 | votes=17263；license=Proprietary；variance=9.748789679664373 |
| 15 | Kimi K3 (Max) | moonshot | 1501.4051 | votes=17777；license=Kimi K3 license；variance=8.737278905444299 |
| 16 | Gemini 3.7 Flash (High) | google | 1500.4319 | votes=15996；license=Proprietary；variance=9.912761213673441 |
| 17 | Claude Opus 4.8 | anthropic | 1498.9693 | votes=30940；license=Proprietary；variance=6.821011202996096 |
| 18 | Gemini 3.1 Pro Preview | google | 1498.7057 | votes=59544；license=Proprietary；variance=4.354079856463969 |
| 19 | GPT-5.6 Sol (xHigh) | openai | 1498.1207 | votes=20796；license=Proprietary；variance=8.237346758462811 |
| 20 | Muse Spark 1.3 (Max) | meta | 1496.2348 | votes=11658；license=Proprietary；variance=12.00172189738109 |
| 21 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1495.1494 | votes=9822；license=Proprietary；variance=11.385696343197083 |
| 22 | MiMo-V2.6-Pro | xiaomi | 1494.2894 | votes=1714；license=MIT；variance=55.15025211553392 |
| 23 | Qwen3.8-Max | alibaba | 1492.939 | votes=15966；license=Proprietary；variance=9.614817847415717 |
| 24 | Claude Opus 4.5 (20251101) | anthropic | 1492.5318 | votes=24197；license=Proprietary；variance=6.349023125908206 |
| 25 | Claude Sonnet 4.6 | anthropic | 1492.1335 | votes=31020；license=Proprietary；variance=6.4799767997657645 |
| 26 | Muse Spark 1.2 (xHigh) | meta | 1490.9455 | votes=6432；license=Proprietary；variance=18.514532628056163 |
| 27 | Gemini 3 Pro | google | 1490.6707 | votes=11153；license=Proprietary；variance=10.765318408203159 |
| 28 | GPT-6.1 Sol (Max) | openai | 1490.6652 | votes=5240；license=Proprietary；variance=22.93283912835257 |
| 29 | Qwen3.7-Max-Preview | alibaba | 1490.5546 | votes=1709；license=Proprietary；variance=60.616268303156076 |
| 30 | Claude Sonnet 5.5 (xHigh) | anthropic | 1490.4924 | votes=5844；license=Proprietary；variance=20.89060923491445 |

---

### LMArena 文本·风格控制·难题(Hard Prompts)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=hard_prompts, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1547.0807 | votes=2815；license=Proprietary；variance=36.32962477416541 |
| 2 | Gemini 4 Argon (High) | google | 1545.8681 | votes=11788；license=Proprietary；variance=11.472962740849068 |
| 3 | Muse Wonder (Max) | meta | 1533.2983 | votes=7153；license=Proprietary；variance=16.222635031233715 |
| 4 | Claude Opus 5.5 (High) | anthropic | 1530.6908 | votes=9364；license=Proprietary；variance=13.986989194571844 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1530.6853 | votes=54422；license=Proprietary；variance=4.109060754947921 |
| 6 | Claude Fable 5 (High) | anthropic | 1529.5853 | votes=30305；license=Proprietary；variance=6.016649858055957 |
| 7 | Claude Opus 4.6 | anthropic | 1526.1719 | votes=58681；license=Proprietary；variance=3.888544982367737 |
| 8 | Claude Opus 4.7 (High) | anthropic | 1525.2642 | votes=43596；license=Proprietary；variance=5.171779398254551 |
| 9 | Claude Fable 5.1 (Max) | anthropic | 1522.2843 | votes=11643；license=Proprietary；variance=11.435859515211446 |
| 10 | Gemini 3.8 Flash (High) | google | 1519.412 | votes=38719；license=Proprietary；variance=6.540666248608192 |
| 11 | Claude Opus 4.7 | anthropic | 1519.0165 | votes=44314；license=Proprietary；variance=5.196629909038112 |
| 12 | Kimi K3 (Max) | moonshot | 1516.2959 | votes=26119；license=Kimi K3 license；variance=6.407913194973443 |
| 13 | Claude Opus 5 (High) | anthropic | 1515.9196 | votes=49337；license=Proprietary；variance=4.955315614550104 |
| 14 | Muse Spark 1.3 (Max) | meta | 1515.9099 | votes=16740；license=Proprietary；variance=9.045290021652637 |
| 15 | Muse Spark 1.2 (xHigh) | meta | 1515.5537 | votes=9229；license=Proprietary；variance=13.347766460038276 |
| 16 | Claude Opus 5 (Max) | anthropic | 1513.7455 | votes=23643；license=Proprietary；variance=7.713949306245175 |
| 17 | Claude Opus 4.8 (High) | anthropic | 1513.0381 | votes=42553；license=Proprietary；variance=5.360964957606198 |
| 18 | GPT-5.6 Sol (xHigh) | openai | 1510.9073 | votes=29257；license=Proprietary；variance=6.328706815854523 |
| 19 | Muse Spark 1.1 | meta | 1510.4891 | votes=30864；license=Proprietary；variance=5.951282625093948 |
| 20 | Gemini 3.7 Flash (High) | google | 1509.4804 | votes=22428；license=Proprietary；variance=7.559167674769756 |
| 21 | GPT-6.1 Sol (Max) | openai | 1507.9376 | votes=7529；license=Proprietary；variance=16.457976359783615 |
| 22 | Gemini 3.1 Pro Preview | google | 1507.3974 | votes=87329；license=Proprietary；variance=3.2331707868094703 |
| 23 | GLM-5.3 (Max) | zai | 1506.6753 | votes=19359；license=MIT；variance=8.087208397923373 |
| 24 | Muse Spark | meta | 1505.8931 | votes=9142；license=Proprietary；variance=12.278835671546714 |
| 25 | Claude Opus 4.8 | anthropic | 1505.0518 | votes=43437；license=Proprietary；variance=5.352941443143127 |
| 26 | Qwen3.8-Max | alibaba | 1504.7258 | votes=23653；license=Proprietary；variance=7.242983793687137 |
| 27 | Claude Sonnet 4.6 | anthropic | 1503.1563 | votes=46162；license=Proprietary；variance=4.76414278581408 |
| 28 | MiMo-V2.6-Pro | xiaomi | 1502.6974 | votes=2706；license=MIT；variance=34.52215885557967 |
| 29 | Gemini 3 Pro | google | 1502.3799 | votes=23159；license=Proprietary；variance=6.191315693614579 |
| 30 | GLM-5.3-Flash | zai | 1501.4497 | votes=31982；license=MIT；variance=7.089570712828715 |

---

### LMArena 文本·风格控制·难题·英文(Hard Prompts English)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=hard_prompts_english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 417 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1543.8405 | votes=4579；license=Proprietary；variance=24.716030937030446 |
| 2 | Gemini 4 Carbon (High) | google | 1543.5011 | votes=1040；license=Proprietary；variance=96.0805513403268 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1536.3892 | votes=3562；license=Proprietary；variance=31.374039722087534 |
| 4 | Claude Opus 4.6 (High) | anthropic | 1535.492 | votes=24272；license=Proprietary；variance=6.942062568334229 |
| 5 | Muse Wonder (Max) | meta | 1535.4698 | votes=2841；license=Proprietary；variance=37.52404404364169 |
| 6 | Claude Fable 5 (High) | anthropic | 1531.4556 | votes=12901；license=Proprietary；variance=9.886008527426588 |
| 7 | Claude Opus 4.6 | anthropic | 1530.6191 | votes=26548；license=Proprietary；variance=6.482920794184212 |
| 8 | Claude Opus 4.7 (High) | anthropic | 1528.1167 | votes=20822；license=Proprietary；variance=8.267152644902788 |
| 9 | Claude Fable 5.1 (Max) | anthropic | 1521.0805 | votes=4652；license=Proprietary；variance=22.98246785175883 |
| 10 | Claude Opus 4.7 | anthropic | 1520.5294 | votes=21129；license=Proprietary；variance=8.069948514526587 |
| 11 | Claude Opus 4.8 (High) | anthropic | 1517.1666 | votes=18810；license=Proprietary；variance=8.342865454104025 |
| 12 | GPT-6.1 Sol (Max) | openai | 1516.98 | votes=2884；license=Proprietary；variance=38.28718941795496 |
| 13 | Gemini 3.8 Flash (High) | google | 1516.8949 | votes=15093；license=Proprietary；variance=10.135669320044483 |
| 14 | Kimi K3 (Max) | moonshot | 1516.009 | votes=9847；license=Kimi K3 license；variance=12.06117729405717 |
| 15 | Muse Spark 1.3 (Max) | meta | 1515.6857 | votes=6451；license=Proprietary；variance=17.549742225136825 |
| 16 | Claude Opus 5 (High) | anthropic | 1513.4137 | votes=19830；license=Proprietary；variance=8.677575898725788 |
| 17 | GLM-5.3 (Max) | zai | 1512.6796 | votes=7693；license=MIT；variance=15.019208238303188 |
| 18 | Muse Spark 1.2 (xHigh) | meta | 1512.2611 | votes=3635；license=Proprietary；variance=28.800042933663256 |
| 19 | Claude Opus 5 (Max) | anthropic | 1512.018 | votes=9434；license=Proprietary；variance=13.402726931357794 |
| 20 | GPT-5.6 Sol (xHigh) | openai | 1510.2039 | votes=11684；license=Proprietary；variance=11.100842835829416 |
| 21 | MiMo-V2.6-Pro | xiaomi | 1508.8964 | votes=964；license=MIT；variance=92.40534782401421 |
| 22 | Qwen3.8-Max | alibaba | 1508.8182 | votes=8942；license=Proprietary；variance=13.439269215214118 |
| 23 | Muse Spark | meta | 1508.181 | votes=4501；license=Proprietary；variance=22.296753344630208 |
| 24 | GPT-6 Astra (Max) | openai | 1507.3402 | votes=4380；license=Proprietary；variance=24.42511417610266 |
| 25 | Gemini 3.1 Pro Preview | google | 1506.8416 | votes=38961；license=Proprietary；variance=5.1416018039684666 |
| 26 | Claude Sonnet 4.6 | anthropic | 1506.2683 | votes=21341；license=Proprietary；variance=7.793707936691256 |
| 27 | Claude Opus 4.8 | anthropic | 1506.1763 | votes=19516；license=Proprietary；variance=8.284259161212555 |
| 28 | Claude Sonnet 5.5 (xHigh) | anthropic | 1505.7576 | votes=3213；license=Proprietary；variance=33.031587720543314 |
| 29 | Muse Spark 1.1 | meta | 1504.452 | votes=12446；license=Proprietary；variance=10.34708421893393 |
| 30 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1503.6934 | votes=3381；license=MIT；variance=29.258155191626145 |

---

### LMArena 文本·风格控制·专家级(Expert)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=expert, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 369 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1571.9608 | votes=439；license=Proprietary；variance=207.70816041167922 |
| 2 | Claude Fable 5 (High) | anthropic | 1550.6473 | votes=5140；license=Proprietary；variance=20.783078597268442 |
| 3 | Gemini 4 Argon (High) | google | 1546.3838 | votes=1929；license=Proprietary；variance=54.235004408492934 |
| 4 | Claude Opus 4.6 (High) | anthropic | 1544.0838 | votes=7784；license=Proprietary；variance=15.409103443946078 |
| 5 | Claude Opus 5.5 (High) | anthropic | 1540.8458 | votes=1518；license=Proprietary；variance=67.83223171254608 |
| 6 | Claude Opus 5 (High) | anthropic | 1537.5482 | votes=8333；license=Proprietary；variance=15.998651977152893 |
| 7 | Claude Opus 4.7 (High) | anthropic | 1534.0434 | votes=6893；license=Proprietary；variance=16.853065635199275 |
| 8 | Claude Opus 4.6 | anthropic | 1533.9108 | votes=9283；license=Proprietary；variance=13.560173486528116 |
| 9 | Claude Opus 4.7 | anthropic | 1533.695 | votes=7069；license=Proprietary；variance=16.791743816079194 |
| 10 | GPT-5.6 Sol (xHigh) | openai | 1532.1598 | votes=5003；license=Proprietary；variance=21.331094935707352 |
| 11 | Claude Fable 5.1 (Max) | anthropic | 1531.7816 | votes=1748；license=Proprietary；variance=57.399314912147716 |
| 12 | Claude Opus 5 (Max) | anthropic | 1531.0002 | votes=3859；license=Proprietary；variance=28.704587742364644 |
| 13 | Kimi K3 (Max) | moonshot | 1530.2648 | votes=3694；license=Kimi K3 license；variance=27.037218881403753 |
| 14 | Muse Wonder (Max) | meta | 1528.5283 | votes=1174；license=Proprietary；variance=78.82700117331997 |
| 15 | MiMo-V2.6-Pro | xiaomi | 1527.6978 | votes=468；license=MIT；variance=194.42685497059654 |
| 16 | Gemini 3.8 Flash (High) | google | 1527.0288 | votes=6832；license=Proprietary；variance=17.752831582506065 |
| 17 | Claude Opus 4.8 (High) | anthropic | 1525.781 | votes=7054；license=Proprietary；variance=15.902377271348051 |
| 18 | Muse Spark 1.3 (Max) | meta | 1523.2426 | votes=2743；license=Proprietary；variance=35.831411948427146 |
| 19 | GPT-6.1 Sol (Max) | openai | 1522.9031 | votes=1162；license=Proprietary；variance=79.93861236530854 |
| 20 | GLM-5.3 (Max) | zai | 1522.5626 | votes=2956；license=MIT；variance=34.15599851298321 |
| 21 | GPT-6 Astra (Max) | openai | 1518.6065 | votes=1721；license=Proprietary；variance=55.61946848758 |
| 22 | Gemini 3.7 Flash (High) | google | 1518.5034 | votes=3909；license=Proprietary；variance=26.9154839811585 |
| 23 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1516.0419 | votes=1518；license=MIT；variance=60.000082010153704 |
| 24 | Claude Sonnet 5.5 (xHigh) | anthropic | 1516.0012 | votes=1337；license=Proprietary；variance=71.85591048814598 |
| 25 | Claude Opus 4.8 | anthropic | 1514.5551 | votes=7401；license=Proprietary；variance=15.491930730915842 |
| 26 | GPT-5.4 (High) | openai | 1513.7933 | votes=6354；license=Proprietary；variance=18.034345938412187 |
| 27 | GPT-5.5 (High) | openai | 1512.251 | votes=7375；license=Proprietary；variance=15.737445800723707 |
| 28 | Qwen3.8-Max | alibaba | 1510.9757 | votes=3861；license=Proprietary；variance=25.640368703170296 |
| 29 | GLM-5.3-Flash | zai | 1510.3851 | votes=5069；license=MIT；variance=22.129540190297014 |
| 30 | GPT-5.5 | openai | 1509.981 | votes=7668；license=Proprietary；variance=15.53933749195111 |

---

### LMArena 文本·风格控制·去并列(Exclude Ties)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=exclude_ties, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1551.2456 | votes=3451；license=Proprietary；variance=42.016519114741975 |
| 2 | Gemini 4 Argon (High) | google | 1548.2519 | votes=13969；license=Proprietary；variance=14.471964242622997 |
| 3 | Muse Wonder (Max) | meta | 1536.0981 | votes=8312；license=Proprietary；variance=20.22447136654857 |
| 4 | Claude Opus 5.5 (High) | anthropic | 1524.5801 | votes=11119；license=Proprietary；variance=17.46584498866964 |
| 5 | Claude Fable 5 (High) | anthropic | 1523.243 | votes=35210；license=Proprietary；variance=7.541987361914956 |
| 6 | Claude Opus 4.6 (High) | anthropic | 1522.1531 | votes=65230；license=Proprietary；variance=4.962561163764721 |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1522.0274 | votes=14871；license=Proprietary；variance=13.749645958139453 |
| 8 | Claude Opus 4.7 (High) | anthropic | 1518.6432 | votes=49546；license=Proprietary；variance=6.405974642699106 |
| 9 | Gemini 3.8 Flash (High) | google | 1515.5055 | votes=44646；license=Proprietary；variance=8.221635360579546 |
| 10 | Claude Opus 4.6 | anthropic | 1514.8957 | votes=68733；license=Proprietary；variance=4.792257968754819 |
| 11 | Muse Spark 1.3 (Max) | meta | 1512.9267 | votes=19040；license=Proprietary；variance=11.879252434805975 |
| 12 | Muse Spark 1.2 (xHigh) | meta | 1509.5439 | votes=10766；license=Proprietary；variance=16.219171180906805 |
| 13 | Claude Opus 4.7 | anthropic | 1508.2788 | votes=50587；license=Proprietary；variance=6.269643135343767 |
| 14 | Muse Spark 1.1 | meta | 1505.5622 | votes=34794；license=Proprietary；variance=7.700994936491184 |
| 15 | Claude Opus 5 (High) | anthropic | 1504.8603 | votes=57331；license=Proprietary；variance=5.982983267713811 |
| 16 | Gemini 3.7 Flash (High) | google | 1503.3731 | votes=25776；license=Proprietary；variance=9.648499359441784 |
| 17 | Claude Opus 5 (Max) | anthropic | 1503.364 | votes=27734；license=Proprietary；variance=9.600387887701086 |
| 18 | Muse Spark | meta | 1502.3153 | votes=10699；license=Proprietary；variance=14.721690764618877 |
| 19 | Kimi K3 (Max) | moonshot | 1502.004 | votes=30213；license=Kimi K3 license；variance=8.133260891139344 |
| 20 | Gemini 3.1 Pro Preview | google | 1501.3351 | votes=101068；license=Proprietary；variance=3.9922289235275636 |
| 21 | Gemini 3 Pro | google | 1501.3333 | votes=30170；license=Proprietary；variance=7.601379942974369 |
| 22 | GPT-5.6 Sol (xHigh) | openai | 1500.8038 | votes=33978；license=Proprietary；variance=7.748830643648938 |
| 23 | GPT-6.1 Sol (Max) | openai | 1496.7853 | votes=9216；license=Proprietary；variance=19.030745095928545 |
| 24 | Qwen3.8-Max | alibaba | 1496.4014 | votes=26692；license=Proprietary；variance=9.254582812654274 |
| 25 | Gemini 3.6 Flash (High) | google | 1494.813 | votes=26976；license=Proprietary；variance=8.904000324510234 |
| 26 | Claude Opus 4.8 (High) | anthropic | 1493.9002 | votes=48226；license=Proprietary；variance=6.621096791957779 |
| 27 | GLM-5.3 (Max) | zai | 1492.1543 | votes=22872；license=MIT；variance=10.084946248476962 |
| 28 | GPT-5.5 (High) | openai | 1492.0415 | votes=52621；license=Proprietary；variance=6.053537854816219 |
| 29 | MiMo-V2.6-Pro | xiaomi | 1488.4768 | votes=3071；license=MIT；variance=43.397361574039316 |
| 30 | GPT-6 Astra (Max) | openai | 1487.7548 | votes=13439；license=Proprietary；variance=13.89532163329061 |

---

### LMArena 文本·风格控制·非英语(Non-English)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=non_english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1518.2067 | votes=2908；license=Proprietary；variance=34.64771659863595 |
| 2 | Gemini 4 Argon (High) | google | 1513.4714 | votes=11333；license=Proprietary；variance=11.620129039841096 |
| 3 | Muse Wonder (Max) | meta | 1499.5498 | votes=6868；license=Proprietary；variance=16.294990384381485 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1496.0537 | votes=12034；license=Proprietary；variance=11.006672802287978 |
| 5 | Claude Fable 5 (High) | anthropic | 1493.205 | votes=26904；license=Proprietary；variance=6.184695103973285 |
| 6 | Claude Opus 5.5 (High) | anthropic | 1492.9587 | votes=9290；license=Proprietary；variance=13.730069453767754 |
| 7 | Claude Opus 4.7 (High) | anthropic | 1489.5439 | votes=34877；license=Proprietary；variance=5.572444024840999 |
| 8 | Gemini 3.8 Flash (High) | google | 1488.1863 | votes=36533；license=Proprietary；variance=6.579606914972217 |
| 9 | Claude Opus 4.6 (High) | anthropic | 1488.1565 | votes=48204；license=Proprietary；variance=4.056785786841677 |
| 10 | Muse Spark 1.2 (xHigh) | meta | 1486.0716 | votes=8842；license=Proprietary；variance=13.687994520931818 |
| 11 | Muse Spark 1.3 (Max) | meta | 1485.1362 | votes=15757；license=Proprietary；variance=9.186119149957573 |
| 12 | Gemini 3.7 Flash (High) | google | 1483.8856 | votes=20751；license=Proprietary；variance=7.880500810102298 |
| 13 | Muse Spark 1.1 | meta | 1483.4034 | votes=27862；license=Proprietary；variance=6.188733150267298 |
| 14 | Claude Opus 4.6 | anthropic | 1483.1597 | votes=50434；license=Proprietary；variance=3.9214979214242764 |
| 15 | Claude Opus 4.7 | anthropic | 1482.8399 | votes=35621；license=Proprietary；variance=5.595234056821498 |
| 16 | Claude Opus 5 (Max) | anthropic | 1480.7309 | votes=22045；license=Proprietary；variance=7.827419472740759 |
| 17 | Claude Opus 5 (High) | anthropic | 1480.6418 | votes=45217；license=Proprietary；variance=5.143935780098962 |
| 18 | Gemini 3.1 Pro Preview | google | 1478.54 | votes=75697；license=Proprietary；variance=3.3201594432956996 |
| 19 | Muse Spark | meta | 1477.4923 | votes=7450；license=Proprietary；variance=14.235010238061886 |
| 20 | Gemini 3 Pro | google | 1477.4689 | votes=25087；license=Proprietary；variance=5.845392374050672 |
| 21 | Kimi K3 (Max) | moonshot | 1477.2343 | votes=25561；license=Kimi K3 license；variance=6.458000583142366 |
| 22 | GPT-5.6 Sol (xHigh) | openai | 1475.2602 | votes=27105；license=Proprietary；variance=6.443804677410908 |
| 23 | GPT-5.5 (High) | openai | 1473.8206 | votes=37733；license=Proprietary；variance=5.3258641551593975 |
| 24 | Qwen3.8-Max | alibaba | 1472.7655 | votes=22577；license=Proprietary；variance=7.211253915980518 |
| 25 | Gemini 3.6 Flash (High) | google | 1471.802 | votes=20945；license=Proprietary；variance=7.435023806053949 |
| 26 | GPT-5.5 Instant | openai | 1469.7421 | votes=14190；license=Proprietary；variance=10.09632733726821 |
| 27 | GPT-6.1 Sol (Max) | openai | 1469.4702 | votes=7846；license=Proprietary；variance=15.364332044728181 |
| 28 | Claude Opus 4.8 (High) | anthropic | 1469.441 | votes=36064；license=Proprietary；variance=5.581764178793991 |
| 29 | Qwen3.7-Max-Preview | alibaba | 1468.8832 | votes=2043；license=Proprietary；variance=46.512254210721856 |
| 30 | Gemini 3.5 Flash (High) | google | 1468.7756 | votes=27911；license=Proprietary；variance=5.804643548564256 |

---

### LMArena 文本·风格控制·法语(French)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=french, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 301 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1553.9928 | votes=720；license=Proprietary；variance=154.19101776291993 |
| 2 | Claude Fable 5 (High) | anthropic | 1525.1618 | votes=1614；license=Proprietary；variance=69.9720598569598 |
| 3 | Muse Spark | meta | 1519.5614 | votes=479；license=Proprietary；variance=207.9400789516752 |
| 4 | Muse Spark 1.2 (xHigh) | meta | 1517.0079 | votes=510；license=Proprietary；variance=203.0564265510316 |
| 5 | Claude Opus 4.7 (High) | anthropic | 1516.8138 | votes=2299；license=Proprietary；variance=52.62060236908517 |
| 6 | Muse Spark 1.3 (Max) | meta | 1516.0811 | votes=862；license=Proprietary；variance=122.1387382888141 |
| 7 | GLM-5.3 (Max) | zai | 1513.2186 | votes=1071；license=MIT；variance=98.18850956161096 |
| 8 | Gemini 3.6 Flash (High) | google | 1512.3759 | votes=1159；license=Proprietary；variance=90.17632038637464 |
| 9 | Muse Spark 1.1 | meta | 1511.5802 | votes=1620；license=Proprietary；variance=69.73470901975278 |
| 10 | Claude Opus 4.7 | anthropic | 1510.394 | votes=2378；license=Proprietary；variance=51.56545023111991 |
| 11 | Claude Opus 4.6 (High) | anthropic | 1509.2999 | votes=2812；license=Proprietary；variance=44.694885175766075 |
| 12 | Muse Wonder (Max) | meta | 1508.9315 | votes=443；license=Proprietary；variance=226.49554235292155 |
| 13 | Claude Opus 4.8 (High) | anthropic | 1507.8585 | votes=2200；license=Proprietary；variance=52.614492748254655 |
| 14 | Claude Opus 5 (High) | anthropic | 1506.9956 | votes=2419；license=Proprietary；variance=52.559786141919616 |
| 15 | Gemini 3 Pro | google | 1506.722 | votes=967；license=Proprietary；variance=100.1579203571107 |
| 16 | GPT-5.6 Sol (xHigh) | openai | 1506.1752 | votes=1520；license=Proprietary；variance=73.94383879852535 |
| 17 | Claude Opus 4.8 | anthropic | 1505.9015 | votes=2250；license=Proprietary；variance=52.40179514928521 |
| 18 | Claude Fable 5.1 (Max) | anthropic | 1504.6365 | votes=701；license=Proprietary；variance=152.18762215346257 |
| 19 | Qwen3.8-Max | alibaba | 1503.2399 | votes=1297；license=Proprietary；variance=81.93524462116284 |
| 20 | Grok 4.20 Beta (Reasoning, 0309) | xai | 1503.0542 | votes=2220；license=Proprietary；variance=53.18116671063396 |
| 21 | Gemini 3.1 Pro Preview | google | 1502.1094 | votes=4475；license=Proprietary；variance=31.152463508849095 |
| 22 | Kimi K3 (Max) | moonshot | 1501.8919 | votes=1560；license=Kimi K3 license；variance=71.56536423286809 |
| 23 | GPT-5.4 (High) | openai | 1500.8718 | votes=2396；license=Proprietary；variance=51.35772484122939 |
| 24 | Claude Opus 5.5 (High) | anthropic | 1500.015 | votes=516；license=Proprietary；variance=186.54084891844062 |
| 25 | GPT-5.5 | openai | 1499.8469 | votes=2515；license=Proprietary；variance=49.13864074812201 |
| 26 | Gemini 3.7 Flash (High) | google | 1499.1777 | votes=1095；license=Proprietary；variance=97.5101802096953 |
| 27 | GLM-5.3-Flash | zai | 1498.8383 | votes=1838；license=MIT；variance=63.51413459756905 |
| 28 | Gemini 3.8 Flash (High) | google | 1497.6201 | votes=2049；license=Proprietary；variance=59.65487857786054 |
| 29 | GPT-6.1 Sol (Max) | openai | 1497.2451 | votes=470；license=Proprietary；variance=201.12002611446147 |
| 30 | Claude Sonnet 5.5 (xHigh) | anthropic | 1497.1447 | votes=503；license=Proprietary；variance=185.6507309380257 |

---

### LMArena 文本·风格控制·德语(German)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=german, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 320 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1554.8787 | votes=266；license=Proprietary；variance=405.82808608171 |
| 2 | Gemini 3 Pro | google | 1521.1432 | votes=812；license=Proprietary；variance=124.97726170300331 |
| 3 | Gemini 3.7 Flash (High) | google | 1513.48 | votes=518；license=Proprietary；variance=184.85678509163847 |
| 4 | Muse Spark | meta | 1512.0116 | votes=236；license=Proprietary；variance=410.77245035279475 |
| 5 | GLM-5.3 (Max) | zai | 1510.5397 | votes=464；license=MIT；variance=194.48851127499003 |
| 6 | Muse Spark 1.3 (Max) | meta | 1508.6584 | votes=375；license=Proprietary；variance=246.2090047712629 |
| 7 | Claude Opus 4.6 (High) | anthropic | 1508.0605 | votes=1361；license=Proprietary；variance=74.19597373421628 |
| 8 | Claude Opus 4.7 (High) | anthropic | 1505.9392 | votes=1025；license=Proprietary；variance=91.12503245069998 |
| 9 | GPT-5.6 Sol (xHigh) | openai | 1504.9518 | votes=713；license=Proprietary；variance=132.31888578056012 |
| 10 | Claude Opus 5 (Max) | anthropic | 1503.2236 | votes=640；license=Proprietary；variance=156.9790116560177 |
| 11 | Claude Opus 5.5 (High) | anthropic | 1500.8735 | votes=213；license=Proprietary；variance=431.5910603749318 |
| 12 | Gemini 3 Flash | google | 1499.4954 | votes=573；license=Proprietary；variance=165.4984836456559 |
| 13 | Kimi K3 (Max) | moonshot | 1499.4897 | votes=781；license=Kimi K3 license；variance=126.22238537608514 |
| 14 | Claude Fable 5 (High) | anthropic | 1498.3374 | votes=727；license=Proprietary；variance=133.37320531569813 |
| 15 | Gemini 3.8 Flash (High) | google | 1497.284 | votes=909；license=Proprietary；variance=110.28521165337109 |
| 16 | Claude Opus 4.7 | anthropic | 1496.9264 | votes=1046；license=Proprietary；variance=95.13022718969482 |
| 17 | GPT-6 Astra (Max) | openai | 1494.499 | votes=277；license=Proprietary；variance=332.709447599877 |
| 18 | Gemini 3.1 Pro Preview | google | 1494.4917 | votes=2238；license=Proprietary；variance=51.428064964249856 |
| 19 | Claude Opus 4.6 | anthropic | 1493.8576 | votes=1420；license=Proprietary；variance=73.42002555859555 |
| 20 | Claude Fable 5.1 (Max) | anthropic | 1493.0833 | votes=355；license=Proprietary；variance=254.45538862973766 |
| 21 | Gemini 3.5 Flash (Medium) | google | 1491.4534 | votes=761；license=Proprietary；variance=132.3204825767492 |
| 22 | Claude Opus 4.8 (High) | anthropic | 1491.3968 | votes=1086；license=Proprietary；variance=89.88641280038053 |
| 23 | GPT-5.5 | openai | 1491.3552 | votes=1115；license=Proprietary；variance=94.07511935152228 |
| 24 | Muse Spark 1.2 (xHigh) | meta | 1489.2914 | votes=216；license=Proprietary；variance=415.50630293023573 |
| 25 | Grok 4.20 Beta 1 | xai | 1488.9385 | votes=443；license=Proprietary；variance=196.69838757046682 |
| 26 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1488.1483 | votes=252；license=MIT；variance=335.5719093299769 |
| 27 | Claude Opus 5 (High) | anthropic | 1487.7187 | votes=1194；license=Proprietary；variance=90.18539402569333 |
| 28 | Gemini 3.5 Flash (High) | google | 1484.1974 | votes=773；license=Proprietary；variance=126.86003168206686 |
| 29 | Gemini 3.6 Flash (High) | google | 1483.6099 | votes=593；license=Proprietary；variance=154.52336295220465 |
| 30 | Muse Spark 1.1 | meta | 1481.7695 | votes=861；license=Proprietary；variance=118.5423571582974 |

---

### LMArena 文本·风格控制·日语(Japanese)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=japanese, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 288 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.1 (Max) | anthropic | 1552.6076 | votes=360；license=Proprietary；variance=305.68795148369924 |
| 2 | Muse Wonder (Max) | meta | 1547.6672 | votes=199；license=Proprietary；variance=497.74174562039974 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1532.9835 | votes=245；license=Proprietary；variance=399.8856465663129 |
| 4 | Gemini 4 Argon (High) | google | 1520.1566 | votes=269；license=Proprietary；variance=391.7290094007772 |
| 5 | Claude Fable 5 (High) | anthropic | 1517.4722 | votes=689；license=Proprietary；variance=153.01314352078307 |
| 6 | Gemini 3.7 Flash (High) | google | 1511.4264 | votes=568；license=Proprietary；variance=190.65650645353733 |
| 7 | Kimi K3 (Max) | moonshot | 1508.0357 | votes=766；license=Kimi K3 license；variance=142.22338964351965 |
| 8 | Gemini 3.8 Flash (High) | google | 1507.5258 | votes=1003；license=Proprietary；variance=120.05401141030993 |
| 9 | Claude Opus 5 (Max) | anthropic | 1507.0838 | votes=650；license=Proprietary；variance=171.33157503076274 |
| 10 | Claude Opus 5 (High) | anthropic | 1507.0632 | votes=1258；license=Proprietary；variance=102.21340183848748 |
| 11 | GPT-5.5 (High) | openai | 1505.9164 | votes=904；license=Proprietary；variance=120.79728010166572 |
| 12 | Gemini 3 Pro | google | 1503.3059 | votes=475；license=Proprietary；variance=228.73205183178055 |
| 13 | Claude Opus 4.6 (High) | anthropic | 1497.8522 | votes=991；license=Proprietary；variance=110.36946697497807 |
| 14 | Gemini 3.1 Pro Preview | google | 1496.4835 | votes=1667；license=Proprietary；variance=72.99411761013182 |
| 15 | GPT-5.6 Sol (xHigh) | openai | 1494.9875 | votes=726；license=Proprietary；variance=147.82549470573403 |
| 16 | Muse Spark 1.3 (Max) | meta | 1490.603 | votes=419；license=Proprietary；variance=253.2382612368267 |
| 17 | Gemini 3 Flash | google | 1488.0492 | votes=339；license=Proprietary；variance=299.9059757500676 |
| 18 | Claude Opus 4.7 (High) | anthropic | 1487.2023 | votes=714；license=Proprietary；variance=150.9391843986149 |
| 19 | Qwen3.5-Max-Preview | alibaba | 1483.211 | votes=209；license=Proprietary；variance=504.8980503256014 |
| 20 | Gemini 3.5 Flash (High) | google | 1482.5847 | votes=705；license=Proprietary；variance=148.2069427974874 |
| 21 | Muse Spark 1.2 (xHigh) | meta | 1479.448 | votes=233；license=Proprietary；variance=398.79686015034315 |
| 22 | Claude Opus 4.6 | anthropic | 1479.1431 | votes=1040；license=Proprietary；variance=106.38167978195588 |
| 23 | Gemini 3.6 Flash (High) | google | 1478.7776 | votes=631；license=Proprietary；variance=165.64543042749204 |
| 24 | GPT-5.4 (High) | openai | 1477.9166 | votes=676；license=Proprietary；variance=157.67465212506292 |
| 25 | GLM-5.3 (Max) | zai | 1477.7402 | votes=536；license=MIT；variance=190.01988963041399 |
| 26 | GPT-5.5 | openai | 1476.6333 | votes=809；license=Proprietary；variance=135.57325690885673 |
| 27 | Grok 4.20 Beta 1 | xai | 1476.0507 | votes=226；license=Proprietary；variance=417.30792112736924 |
| 28 | Claude Opus 4.7 | anthropic | 1473.3028 | votes=811；license=Proprietary；variance=133.5155258859477 |
| 29 | Claude Sonnet 5.5 (xHigh) | anthropic | 1470.5263 | votes=238；license=Proprietary；variance=367.3336733175603 |
| 30 | Qwen3.8-Max | alibaba | 1469.4671 | votes=626；license=Proprietary；variance=174.8329750261412 |

---

### LMArena 文本·风格控制·韩语(Korean)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=korean, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 290 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5 (High) | anthropic | 1499.1348 | votes=884；license=Proprietary；variance=123.1674551122253 |
| 2 | Claude Fable 5.1 (Max) | anthropic | 1493.384 | votes=297；license=Proprietary；variance=327.01428919577637 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1493.3093 | votes=238；license=Proprietary；variance=401.3341511324349 |
| 4 | Claude Opus 5 (Max) | anthropic | 1492.9959 | votes=723；license=Proprietary；variance=138.88736954076367 |
| 5 | Claude Opus 5 (High) | anthropic | 1490.5717 | votes=1474；license=Proprietary；variance=80.95502629554639 |
| 6 | Muse Spark 1.3 (Max) | meta | 1490.0306 | votes=455；license=Proprietary；variance=216.05840158444715 |
| 7 | Gemini 4 Argon (High) | google | 1486.9425 | votes=255；license=Proprietary；variance=393.31932674602393 |
| 8 | Gemini 3.7 Flash (High) | google | 1477.4233 | votes=641；license=Proprietary；variance=166.48869698050308 |
| 9 | Muse Spark 1.1 | meta | 1473.8197 | votes=885；license=Proprietary；variance=113.48139164544328 |
| 10 | Muse Spark | meta | 1473.7548 | votes=252；license=Proprietary；variance=390.5451243446839 |
| 11 | GPT-6.1 Sol (Max) | openai | 1470.4471 | votes=234；license=Proprietary；variance=399.68914857396953 |
| 12 | Claude Opus 4.7 | anthropic | 1470.2048 | votes=1153；license=Proprietary；variance=89.95433754970384 |
| 13 | Kimi K3 (Max) | moonshot | 1469.7539 | votes=835；license=Kimi K3 license；variance=116.17426214773589 |
| 14 | DeepSeek-V4-Pro (High, 20260813) | deepseek | 1464.8397 | votes=198；license=MIT；variance=425.22502160084684 |
| 15 | Gemini 3.8 Flash (High) | google | 1463.8523 | votes=1041；license=Proprietary；variance=111.45255333699642 |
| 16 | Claude Opus 4.7 (High) | anthropic | 1463.5372 | votes=1115；license=Proprietary；variance=93.03612634763624 |
| 17 | Muse Spark 1.2 (xHigh) | meta | 1463.0976 | votes=279；license=Proprietary；variance=303.4709300655589 |
| 18 | GPT-5.6 Sol (xHigh) | openai | 1461.6327 | votes=870；license=Proprietary；variance=117.61675069388212 |
| 19 | Claude Opus 4.6 | anthropic | 1461.3242 | votes=1598；license=Proprietary；variance=70.42919270867402 |
| 20 | Gemini 3.1 Pro Preview | google | 1454.8864 | votes=2398；license=Proprietary；variance=50.21345655955587 |
| 21 | Qwen3.8-Max | alibaba | 1453.052 | votes=718；license=Proprietary；variance=137.24264737630375 |
| 22 | GPT-6 Astra (Max) | openai | 1451.799 | votes=302；license=Proprietary；variance=319.5924549478441 |
| 23 | GPT-5.5 Instant | openai | 1451.3426 | votes=431；license=Proprietary；variance=229.73214602776864 |
| 24 | Gemini 3 Pro | google | 1449.1184 | votes=722；license=Proprietary；variance=135.97357710630033 |
| 25 | Claude Opus 4.5 (20251101) | anthropic | 1448.608 | votes=1169；license=Proprietary；variance=86.04152945171182 |
| 26 | Claude Opus 4.6 (High) | anthropic | 1448.0829 | votes=1447；license=Proprietary；variance=75.76686190286459 |
| 27 | GLM-5.3 (Max) | zai | 1447.2464 | votes=523；license=MIT；variance=180.9477293937525 |
| 28 | Claude Opus 4.8 (High) | anthropic | 1446.3992 | votes=1121；license=Proprietary；variance=96.05337700842432 |
| 29 | Gemini 3 Flash | google | 1445.4358 | votes=582；license=Proprietary；variance=166.6290434755841 |
| 30 | Grok 4.20 Beta 1 | xai | 1444.0907 | votes=469；license=Proprietary；variance=205.20019677619774 |

---

### LMArena 文本·风格控制·波兰语(Polish)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=polish, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 244 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Muse Wonder (Max) | meta | 1569.7836 | votes=181；license=Proprietary；variance=511.0627467034913 |
| 2 | Gemini 4 Argon (High) | google | 1528.052 | votes=274；license=Proprietary；variance=379.2963893346583 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1525.6489 | votes=307；license=Proprietary；variance=279.42295792513954 |
| 4 | Muse Spark 1.2 (xHigh) | meta | 1521.4107 | votes=201；license=Proprietary；variance=433.25820099912994 |
| 5 | Muse Spark 1.1 | meta | 1513.9527 | votes=740；license=Proprietary；variance=130.3247777843604 |
| 6 | Claude Fable 5 (High) | anthropic | 1508.3747 | votes=701；license=Proprietary；variance=125.34130776078261 |
| 7 | Gemini 3 Pro | google | 1505.252 | votes=1354；license=Proprietary；variance=71.86563282737507 |
| 8 | Gemini 3.8 Flash (High) | google | 1504.8109 | votes=894；license=Proprietary；variance=107.70054505347366 |
| 9 | Gemini 3.7 Flash (High) | google | 1504.4243 | votes=552；license=Proprietary；variance=171.13216742139565 |
| 10 | Gemini 3.5 Flash (High) | google | 1504.2193 | votes=814；license=Proprietary；variance=118.63835549668957 |
| 11 | Claude Opus 5 (High) | anthropic | 1502.2597 | votes=1149；license=Proprietary；variance=87.83457093222012 |
| 12 | Claude Opus 4.7 | anthropic | 1502.1917 | votes=1121；license=Proprietary；variance=83.05266397110721 |
| 13 | Claude Opus 4.6 (High) | anthropic | 1501.4982 | votes=1634；license=Proprietary；variance=58.036807382778015 |
| 14 | Claude Opus 5 (Max) | anthropic | 1500.3513 | votes=582；license=Proprietary；variance=154.19446006323247 |
| 15 | GPT-5.6 Sol (xHigh) | openai | 1499.4293 | votes=695；license=Proprietary；variance=133.73949078736246 |
| 16 | Muse Spark 1.3 (Max) | meta | 1499.3129 | votes=387；license=Proprietary；variance=244.39840508149115 |
| 17 | Gemini 3 Flash | google | 1496.9834 | votes=974；license=Proprietary；variance=95.5814321783986 |
| 18 | Gemini 3.5 Flash (Medium) | google | 1496.9343 | votes=699；license=Proprietary；variance=131.8862773578063 |
| 19 | Gemini 3.1 Pro Preview | google | 1496.3659 | votes=2559；license=Proprietary；variance=38.48582341352775 |
| 20 | Claude Opus 5.5 (High) | anthropic | 1494.4813 | votes=188；license=Proprietary；variance=432.69574042468673 |
| 21 | Claude Opus 4.6 | anthropic | 1494.3108 | votes=1665；license=Proprietary；variance=60.544038563891 |
| 22 | GPT-6.1 Sol (Max) | openai | 1492.4028 | votes=194；license=Proprietary；variance=454.3540844922294 |
| 23 | Claude Sonnet 5.5 (xHigh) | anthropic | 1491.6234 | votes=211；license=Proprietary；variance=395.02126027673216 |
| 24 | Claude Opus 4.7 (High) | anthropic | 1490.5321 | votes=1198；license=Proprietary；variance=76.94990819022472 |
| 25 | Dola Seed 2.0 Pro | bytedance | 1486.5615 | votes=1652；license=Proprietary；variance=63.84235097632366 |
| 26 | Grok 4.1 (Thinking) | xai | 1486.2635 | votes=1939；license=Proprietary；variance=50.65532478511574 |
| 27 | Muse Spark | meta | 1485.967 | votes=315；license=Proprietary；variance=283.8502635366911 |
| 28 | Claude Opus 4.8 (High) | anthropic | 1485.9152 | votes=1084；license=Proprietary；variance=85.90124580240659 |
| 29 | ERNIE-5.0-Preview (1203) | baidu | 1485.3926 | votes=355；license=Proprietary；variance=234.81500543762823 |
| 30 | Claude Opus 4.8 | anthropic | 1483.7679 | votes=1107；license=Proprietary；variance=78.71454255712715 |

---

### LMArena 文本·风格控制·俄语(Russian)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=russian, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 383 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1548.6103 | votes=662；license=Proprietary；variance=144.05364641754144 |
| 2 | Gemini 4 Argon (High) | google | 1534.3339 | votes=2584；license=Proprietary；variance=41.290621677153496 |
| 3 | Muse Wonder (Max) | meta | 1525.9224 | votes=1614；license=Proprietary；variance=60.86483594176322 |
| 4 | Gemini 3.8 Flash (High) | google | 1518.455 | votes=8159；license=Proprietary；variance=15.709282486329696 |
| 5 | Claude Fable 5 (High) | anthropic | 1514.7144 | votes=5404；license=Proprietary；variance=19.59639098177017 |
| 6 | Gemini 3.7 Flash (High) | google | 1513.9917 | votes=4460；license=Proprietary；variance=24.1785343232434 |
| 7 | Claude Opus 5.5 (High) | anthropic | 1510.5382 | votes=2123；license=Proprietary；variance=48.35572224710252 |
| 8 | Claude Fable 5.1 (Max) | anthropic | 1506.6892 | votes=2704；license=Proprietary；variance=38.76891133774712 |
| 9 | Claude Opus 4.7 (High) | anthropic | 1505.069 | votes=6843；license=Proprietary；variance=16.678741089563257 |
| 10 | Claude Opus 4.6 (High) | anthropic | 1504.3369 | votes=10002；license=Proprietary；variance=11.720891743634645 |
| 11 | Claude Opus 4.6 | anthropic | 1502.9484 | votes=10380；license=Proprietary；variance=11.3660424013762 |
| 12 | Gemini 3.1 Pro Preview | google | 1500.6909 | votes=15534；license=Proprietary；variance=8.645977430823018 |
| 13 | Gemini 3 Pro | google | 1499.2425 | votes=5063；license=Proprietary；variance=19.20698398736835 |
| 14 | Muse Spark 1.3 (Max) | meta | 1498.8817 | votes=3588；license=Proprietary；variance=29.08278738374712 |
| 15 | GPT-5.6 Sol (xHigh) | openai | 1497.7666 | votes=5424；license=Proprietary；variance=19.92432161623486 |
| 16 | Claude Opus 5 (High) | anthropic | 1497.1273 | votes=9403；license=Proprietary；variance=14.017132084907391 |
| 17 | Claude Opus 4.8 (High) | anthropic | 1495.7031 | votes=7126；license=Proprietary；variance=15.322068051426578 |
| 18 | Muse Spark 1.2 (xHigh) | meta | 1495.2841 | votes=1957；license=Proprietary；variance=51.5393722184393 |
| 19 | Kimi K3 (Max) | moonshot | 1495.2125 | votes=5395；license=Kimi K3 license；variance=19.86096370604715 |
| 20 | Muse Spark 1.1 | meta | 1494.6225 | votes=5547；license=Proprietary；variance=18.99683123685969 |
| 21 | Claude Opus 4.7 | anthropic | 1493.3006 | votes=7002；license=Proprietary；variance=16.680506213111975 |
| 22 | Gemini 3.6 Flash (High) | google | 1492.9079 | votes=4156；license=Proprietary；variance=24.63093441606484 |
| 23 | Claude Opus 5 (Max) | anthropic | 1492.4879 | votes=4564；license=Proprietary；variance=23.783988374398493 |
| 24 | Gemini 3.5 Flash (Medium) | google | 1491.9763 | votes=5408；license=Proprietary；variance=19.659788052165137 |
| 25 | Gemini 3.5 Flash (High) | google | 1491.1115 | votes=5451；license=Proprietary；variance=19.171389047617424 |
| 26 | GPT-6.1 Sol (Max) | openai | 1489.9608 | votes=1862；license=Proprietary；variance=53.621150378488196 |
| 27 | Qwen3.8-Max | alibaba | 1488.5233 | votes=4999；license=Proprietary；variance=21.097678101099756 |
| 28 | GPT-5.4 (High) | openai | 1486.8105 | votes=7184；license=Proprietary；variance=16.042114702131332 |
| 29 | Gemini 3 Flash | google | 1486.5676 | votes=4144；license=Proprietary；variance=22.405420787676874 |
| 30 | Claude Opus 4.8 | anthropic | 1485.9636 | votes=7107；license=Proprietary；variance=15.43712905623963 |

---

### LMArena 文本·风格控制·西班牙语(Spanish)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=spanish, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 302 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1505.8671 | votes=702；license=Proprietary；variance=138.79896824878983 |
| 2 | Claude Opus 4.7 (High) | anthropic | 1498.4234 | votes=2051；license=Proprietary；variance=53.640136660092374 |
| 3 | Claude Opus 4.6 | anthropic | 1496.0225 | votes=3024；license=Proprietary；variance=37.876712514140344 |
| 4 | Claude Fable 5 (High) | anthropic | 1495.6322 | votes=1474；license=Proprietary；variance=69.11218404541995 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1492.6495 | votes=2902；license=Proprietary；variance=39.03913891494414 |
| 6 | Claude Fable 5.1 (Max) | anthropic | 1491.996 | votes=661；license=Proprietary；variance=136.69865403518708 |
| 7 | Claude Opus 5 (Max) | anthropic | 1489.5951 | votes=1112；license=Proprietary；variance=92.51824189674484 |
| 8 | Muse Spark 1.2 (xHigh) | meta | 1489.5317 | votes=481；license=Proprietary；variance=191.2044643380891 |
| 9 | Claude Opus 5.5 (High) | anthropic | 1487.7357 | votes=488；license=Proprietary；variance=201.1105054181536 |
| 10 | Muse Spark 1.3 (Max) | meta | 1486.3087 | votes=869；license=Proprietary；variance=115.83843476822149 |
| 11 | Kimi K3 (Max) | moonshot | 1484.2162 | votes=1287；license=Kimi K3 license；variance=76.71634487199941 |
| 12 | GPT-5.5 Instant | openai | 1483.6544 | votes=806；license=Proprietary；variance=126.7964291509722 |
| 13 | Gemini 3.8 Flash (High) | google | 1483.4901 | votes=2040；license=Proprietary；variance=54.809884944509534 |
| 14 | GLM-5.2 (Max) | zai | 1482.4413 | votes=1708；license=MIT；variance=59.815265470995826 |
| 15 | Gemini 3.1 Pro Preview | google | 1482.2624 | votes=4311；license=Proprietary；variance=28.184805903285643 |
| 16 | Gemini 3.7 Flash (High) | google | 1480.2564 | votes=1097；license=Proprietary；variance=92.41252455789513 |
| 17 | Claude Opus 4.8 (High) | anthropic | 1479.8683 | votes=1870；license=Proprietary；variance=55.912866309750264 |
| 18 | Qwen3.8-Max | alibaba | 1478.8328 | votes=1184；license=Proprietary；variance=85.7365854722122 |
| 19 | Gemini 3 Flash | google | 1477.9563 | votes=1006；license=Proprietary；variance=91.21325533848935 |
| 20 | Muse Spark | meta | 1477.6317 | votes=510；license=Proprietary；variance=185.6899987201936 |
| 21 | Claude Opus 5 (High) | anthropic | 1476.9047 | votes=2330；license=Proprietary；variance=49.59813565772577 |
| 22 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1476.5064 | votes=1146；license=Proprietary；variance=80.3109752104616 |
| 23 | Muse Spark 1.1 | meta | 1474.83 | votes=1492；license=Proprietary；variance=67.65369961693843 |
| 24 | Muse Wonder (Max) | meta | 1474.6314 | votes=406；license=Proprietary；variance=224.31821807163695 |
| 25 | Gemini 3.6 Flash (High) | google | 1473.9524 | votes=952；license=Proprietary；variance=104.41488985820828 |
| 26 | GLM-5.3 (Max) | zai | 1473.8262 | votes=993；license=MIT；variance=94.83905936595484 |
| 27 | Claude Opus 4.7 | anthropic | 1473.8162 | votes=2094；license=Proprietary；variance=50.12098414773786 |
| 28 | GPT-5.2 Chat (20260210) | openai | 1473.3848 | votes=1203；license=Proprietary；variance=82.75507465780288 |
| 29 | Gemini 3.5 Flash (High) | google | 1473.3099 | votes=1435；license=Proprietary；variance=71.4669609969824 |
| 30 | Gemini 3 Pro | google | 1473.2644 | votes=1227；license=Proprietary；variance=80.33505919683284 |

---

### LMArena 文本·风格控制·行业·商业/管理/金融运营

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=industry_business_and_management_and_financial_operations, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 412 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1517.8804 | votes=3103；license=Proprietary；variance=34.52186380720111 |
| 2 | Gemini 4 Carbon (High) | google | 1513.9409 | votes=751；license=Proprietary；variance=123.17074616919628 |
| 3 | Muse Wonder (Max) | meta | 1510.0742 | votes=1926；license=Proprietary；variance=51.48292680647465 |
| 4 | Claude Opus 4.7 (High) | anthropic | 1507.9705 | votes=13010；license=Proprietary；variance=10.872977705616986 |
| 5 | Muse Spark 1.2 (xHigh) | meta | 1502.0004 | votes=2563；license=Proprietary；variance=39.63280113929453 |
| 6 | Claude Fable 5 (High) | anthropic | 1501.2845 | votes=9169；license=Proprietary；variance=12.770407913647787 |
| 7 | Claude Opus 4.6 (High) | anthropic | 1499.7049 | votes=16699；license=Proprietary；variance=8.465836627473003 |
| 8 | Claude Opus 4.6 | anthropic | 1499.2167 | votes=17749；license=Proprietary；variance=8.061895829099253 |
| 9 | Muse Spark 1.3 (Max) | meta | 1496.7283 | votes=4627；license=Proprietary；variance=22.765803498910817 |
| 10 | Claude Opus 4.7 | anthropic | 1495.0053 | votes=13217；license=Proprietary；variance=10.78928928432056 |
| 11 | Claude Opus 5.5 (High) | anthropic | 1494.6001 | votes=2624；license=Proprietary；variance=40.52312946590524 |
| 12 | Muse Spark 1.1 | meta | 1490.032 | votes=8885；license=Proprietary；variance=13.467041477328733 |
| 13 | GPT-5.5 (High) | openai | 1490.0212 | votes=13688；license=Proprietary；variance=10.399875576991814 |
| 14 | Muse Spark | meta | 1489.2579 | votes=2862；license=Proprietary；variance=34.739875109907466 |
| 15 | Claude Opus 4.8 (High) | anthropic | 1488.1982 | votes=12761；license=Proprietary；variance=10.5117722099241 |
| 16 | Gemini 3.8 Flash (High) | google | 1487.7569 | votes=10678；license=Proprietary；variance=12.587878648547454 |
| 17 | Claude Fable 5.1 (Max) | anthropic | 1487.554 | votes=3547；license=Proprietary；variance=28.57296586816619 |
| 18 | Kimi K3 (Max) | moonshot | 1487.5354 | votes=7588；license=Kimi K3 license；variance=14.7764742750616 |
| 19 | GPT-5.6 Sol (xHigh) | openai | 1486.2187 | votes=8275；license=Proprietary；variance=14.38779378643816 |
| 20 | Claude Opus 4.8 | anthropic | 1485.6944 | votes=12803；license=Proprietary；variance=10.384273729639661 |
| 21 | Claude Opus 5 (High) | anthropic | 1485.1975 | votes=14115；license=Proprietary；variance=10.661175177444525 |
| 22 | Gemini 3.7 Flash (High) | google | 1484.9929 | votes=6183；license=Proprietary；variance=18.173774926341775 |
| 23 | GPT-5.5 | openai | 1484.846 | votes=14065；license=Proprietary；variance=10.291016324945057 |
| 24 | GPT-5.2 Chat (20260210) | openai | 1484.5716 | votes=7002；license=Proprietary；variance=15.31641930461439 |
| 25 | Claude Opus 5 (Max) | anthropic | 1482.3084 | votes=6793；license=Proprietary；variance=17.452965324200004 |
| 26 | Qwen3.8-Max | alibaba | 1482.1738 | votes=6579；license=Proprietary；variance=16.94722826461416 |
| 27 | GPT-5.4 (High) | openai | 1481.8017 | votes=13070；license=Proprietary；variance=10.831770497231524 |
| 28 | GPT-6.1 Sol (Max) | openai | 1481.5283 | votes=2039；license=Proprietary；variance=50.73193001641881 |
| 29 | Claude Sonnet 4.6 | anthropic | 1481.2692 | votes=14044；license=Proprietary；variance=9.797711242120661 |
| 30 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1477.74 | votes=2452；license=MIT；variance=38.97723395567072 |

---

### LMArena 文本·风格控制·行业·娱乐/体育/传媒

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=industry_entertainment_and_sports_and_media, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 417 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1516.9788 | votes=4987；license=Proprietary；variance=25.270569829529304 |
| 2 | Gemini 4 Carbon (High) | google | 1509.0915 | votes=1236；license=Proprietary；variance=84.34981019472251 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1496.6606 | votes=4060；license=Proprietary；variance=29.83243375018761 |
| 4 | Claude Fable 5 (High) | anthropic | 1493.7835 | votes=12245；license=Proprietary；variance=11.130406228618936 |
| 5 | Muse Wonder (Max) | meta | 1491.1012 | votes=3002；license=Proprietary；variance=37.35587328126622 |
| 6 | Claude Opus 4.6 (High) | anthropic | 1491.0993 | votes=19482；license=Proprietary；variance=8.108570935743597 |
| 7 | Gemini 3.8 Flash (High) | google | 1480.8055 | votes=16031；license=Proprietary；variance=10.646984585320293 |
| 8 | Claude Opus 4.7 (High) | anthropic | 1480.3767 | votes=15096；license=Proprietary；variance=10.504975831854104 |
| 9 | Claude Fable 5.1 (Max) | anthropic | 1479.8667 | votes=5108；license=Proprietary；variance=23.15897697291597 |
| 10 | Claude Opus 4.6 | anthropic | 1475.7917 | votes=20374；license=Proprietary；variance=7.64918678490126 |
| 11 | Gemini 3.7 Flash (High) | google | 1474.8501 | votes=9203；license=Proprietary；variance=14.606562879379243 |
| 12 | Claude Opus 4.7 | anthropic | 1472.7905 | votes=15507；license=Proprietary；variance=10.07944711434657 |
| 13 | GPT-5.6 Sol (xHigh) | openai | 1470.0165 | votes=11573；license=Proprietary；variance=12.09509239646437 |
| 14 | Gemini 3.1 Pro Preview | google | 1469.4039 | votes=31357；license=Proprietary；variance=6.109675770696149 |
| 15 | Gemini 3 Pro | google | 1469.0927 | votes=7897；license=Proprietary；variance=14.380155156152295 |
| 16 | Claude Opus 5 (High) | anthropic | 1463.6227 | votes=20247；license=Proprietary；variance=9.305274595753337 |
| 17 | Muse Spark 1.3 (Max) | meta | 1463.6034 | votes=6698；license=Proprietary；variance=18.48074136250606 |
| 18 | Qwen3.8-Max | alibaba | 1462.9479 | votes=9105；license=Proprietary；variance=14.030456302219054 |
| 19 | Claude Opus 5 (Max) | anthropic | 1462.13 | votes=9872；license=Proprietary；variance=13.86342865039662 |
| 20 | Muse Spark | meta | 1461.4887 | votes=2632；license=Proprietary；variance=37.50499829467566 |
| 21 | Claude Opus 4.8 (High) | anthropic | 1460.9678 | votes=16205；license=Proprietary；variance=9.484799292093227 |
| 22 | Gemini 3.6 Flash (High) | google | 1460.5213 | votes=9301；license=Proprietary；variance=13.668991761390823 |
| 23 | Kimi K3 (Max) | moonshot | 1459.0393 | votes=10170；license=Kimi K3 license；variance=12.669915767861498 |
| 24 | Gemini 3.5 Flash (Medium) | google | 1457.5377 | votes=12079；license=Proprietary；variance=11.499214963215643 |
| 25 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1456.2663 | votes=6920；license=Proprietary；variance=14.675434334496666 |
| 26 | GPT-6 Astra (Max) | openai | 1455.7019 | votes=4634；license=Proprietary；variance=24.816224996775862 |
| 27 | Claude Sonnet 5.5 (xHigh) | anthropic | 1454.7893 | votes=3546；license=Proprietary；variance=32.36048606777193 |
| 28 | Gemini 3.5 Flash (High) | google | 1454.4582 | votes=11896；license=Proprietary；variance=11.190498239957932 |
| 29 | Claude Opus 4.5 (20251101) | anthropic | 1454.3432 | votes=14052；license=Proprietary；variance=8.770134306426197 |
| 30 | Claude Opus 4.8 | anthropic | 1454.1776 | votes=16042；license=Proprietary；variance=9.397937681138508 |

---

### LMArena 文本·风格控制·行业·法律与政府

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=industry_legal_and_government, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 392 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1529.9607 | votes=297；license=Proprietary；variance=334.01531727029345 |
| 2 | Gemini 4 Argon (High) | google | 1526.3495 | votes=1481；license=Proprietary；variance=73.12537523091211 |
| 3 | Muse Wonder (Max) | meta | 1519.5644 | votes=926；license=Proprietary；variance=112.18212035600098 |
| 4 | Muse Spark 1.2 (xHigh) | meta | 1514.1285 | votes=1115；license=Proprietary；variance=87.67934767547571 |
| 5 | Claude Fable 5 (High) | anthropic | 1510.9551 | votes=3888；license=Proprietary；variance=27.563345232147523 |
| 6 | Claude Opus 4.7 (High) | anthropic | 1510.7873 | votes=5243；license=Proprietary；variance=21.248514111817702 |
| 7 | Claude Opus 4.6 (High) | anthropic | 1509.1392 | votes=6980；license=Proprietary；variance=16.66580521311247 |
| 8 | GPT-6.1 Sol (Max) | openai | 1508.0632 | votes=1008；license=Proprietary；variance=102.24217868563325 |
| 9 | Claude Opus 5.5 (High) | anthropic | 1507.2331 | votes=1205；license=Proprietary；variance=90.22328819866755 |
| 10 | Kimi K3 (Max) | moonshot | 1507.1424 | votes=3163；license=Kimi K3 license；variance=32.459641762424575 |
| 11 | Claude Opus 4.6 | anthropic | 1507.0503 | votes=7210；license=Proprietary；variance=16.303137297795967 |
| 12 | Muse Spark 1.3 (Max) | meta | 1502.0389 | votes=2129；license=Proprietary；variance=47.87872704572745 |
| 13 | Claude Opus 5 (Max) | anthropic | 1501.3545 | votes=3139；license=Proprietary；variance=34.16590995276219 |
| 14 | Gemini 3 Pro | google | 1501.1253 | votes=3029；license=Proprietary；variance=30.800006638834684 |
| 15 | Muse Spark | meta | 1500.3089 | votes=1020；license=Proprietary；variance=96.4540263070488 |
| 16 | Claude Opus 5 (High) | anthropic | 1499.6436 | votes=6407；license=Proprietary；variance=19.312328899607053 |
| 17 | Gemini 3.1 Pro Preview | google | 1497.8491 | votes=11049；license=Proprietary；variance=11.559944023263482 |
| 18 | Claude Opus 4.8 | anthropic | 1497.5692 | votes=5519；license=Proprietary；variance=19.988941874712857 |
| 19 | GPT-5.6 Sol (xHigh) | openai | 1496.6893 | votes=3777；license=Proprietary；variance=28.146343171846702 |
| 20 | Muse Spark 1.1 | meta | 1496.3691 | votes=4004；license=Proprietary；variance=26.56168493433189 |
| 21 | Gemini 3.8 Flash (High) | google | 1496.1324 | votes=5057；license=Proprietary；variance=23.484222698410438 |
| 22 | GPT-5.5 (High) | openai | 1495.8099 | votes=5612；license=Proprietary；variance=20.07842364241818 |
| 23 | Claude Opus 4.8 (High) | anthropic | 1495.0496 | votes=5441；license=Proprietary；variance=20.142356251007346 |
| 24 | Gemini 3.7 Flash (High) | google | 1494.9013 | votes=2859；license=Proprietary；variance=36.7861303466793 |
| 25 | Claude Opus 4.7 | anthropic | 1494.7722 | votes=5430；license=Proprietary；variance=20.53239327176603 |
| 26 | Claude Fable 5.1 (Max) | anthropic | 1494.363 | votes=1617；license=Proprietary；variance=64.33845159478352 |
| 27 | GLM-5.2 (Max) | zai | 1493.8536 | votes=4459；license=MIT；variance=23.856072099561477 |
| 28 | Qwen3.8-Max | alibaba | 1490.4642 | votes=2659；license=Proprietary；variance=38.64026691493704 |
| 29 | GPT-5.4 (High) | openai | 1490.0518 | votes=5233；license=Proprietary；variance=21.363922706069253 |
| 30 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1486.9504 | votes=2777；license=Proprietary；variance=33.383482058434645 |

---

### LMArena 文本·风格控制·行业·生命/物理/社会科学

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=industry_life_and_physical_and_social_science, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 417 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1536.1715 | votes=2996；license=Proprietary；variance=36.12530811290164 |
| 2 | Claude Opus 4.6 (High) | anthropic | 1526.8286 | votes=14204；license=Proprietary；variance=9.319499178198091 |
| 3 | Claude Fable 5 (High) | anthropic | 1525.668 | votes=7563；license=Proprietary；variance=14.800662743625649 |
| 4 | Muse Wonder (Max) | meta | 1525.5907 | votes=1831；license=Proprietary；variance=54.482078910588335 |
| 5 | Claude Opus 4.7 (High) | anthropic | 1525.3974 | votes=11032；license=Proprietary；variance=11.880587248090208 |
| 6 | Gemini 4 Carbon (High) | google | 1523.5683 | votes=667；license=Proprietary；variance=144.97917400676317 |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1523.5209 | votes=3299；license=Proprietary；variance=31.497192953270343 |
| 8 | Kimi K3 (Max) | moonshot | 1522.6517 | votes=6337；license=Kimi K3 license；variance=17.04344114397201 |
| 9 | Gemini 3.8 Flash (High) | google | 1519.3353 | votes=9845；license=Proprietary；variance=13.378797991178269 |
| 10 | Claude Opus 5.5 (High) | anthropic | 1518.6327 | votes=2470；license=Proprietary；variance=43.80035119063468 |
| 11 | Claude Opus 4.6 | anthropic | 1518.2153 | votes=15009；license=Proprietary；variance=8.94093206144246 |
| 12 | Claude Opus 5 (Max) | anthropic | 1515.614 | votes=6142；license=Proprietary；variance=18.38419610071916 |
| 13 | Qwen3.8-Max | alibaba | 1514.4819 | votes=5559；license=Proprietary；variance=19.445621516319616 |
| 14 | Muse Spark 1.3 (Max) | meta | 1514.1092 | votes=4148；license=Proprietary；variance=25.937667341408954 |
| 15 | Claude Opus 4.7 | anthropic | 1513.4896 | votes=11180；license=Proprietary；variance=11.87417771599492 |
| 16 | Gemini 3.7 Flash (High) | google | 1511.7656 | votes=5749；license=Proprietary；variance=19.156994772749062 |
| 17 | Claude Opus 5 (High) | anthropic | 1509.6331 | votes=12930；license=Proprietary；variance=11.288924848343013 |
| 18 | Gemini 3.1 Pro Preview | google | 1509.4714 | votes=22350；license=Proprietary；variance=6.75385377515747 |
| 19 | Muse Spark 1.2 (xHigh) | meta | 1508.128 | votes=2253；license=Proprietary；variance=44.329170096413364 |
| 20 | GLM-5.3 (Max) | zai | 1507.6286 | votes=5156；license=MIT；variance=20.725812090108207 |
| 21 | Claude Opus 4.8 (High) | anthropic | 1504.1444 | votes=10459；license=Proprietary；variance=11.56408940312672 |
| 22 | Muse Spark 1.1 | meta | 1501.4224 | votes=7836；license=Proprietary；variance=14.455653715835046 |
| 23 | Claude Sonnet 4.6 | anthropic | 1499.4646 | votes=11633；license=Proprietary；variance=10.973477111790151 |
| 24 | Claude Opus 4.8 | anthropic | 1499.34 | votes=10762；license=Proprietary；variance=11.293709741815952 |
| 25 | GPT-6.1 Sol (Max) | openai | 1498.787 | votes=2101；license=Proprietary；variance=48.330650888281184 |
| 26 | MiMo-V2.6-Pro | xiaomi | 1498.1917 | votes=613；license=MIT；variance=145.05664382563225 |
| 27 | GPT-5.5 (High) | openai | 1498.1183 | votes=11596；license=Proprietary；variance=11.1623845708027 |
| 28 | Gemini 3 Pro | google | 1497.6719 | votes=6955；license=Proprietary；variance=15.46678073754236 |
| 29 | GLM-5.2 (Max) | zai | 1497.6624 | votes=9195；license=MIT；variance=12.556775558548118 |
| 30 | Gemini 3.5 Flash (Medium) | google | 1496.8362 | votes=7807；license=Proprietary；variance=14.390033771268518 |

---

### LMArena 文本·风格控制·行业·数学

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=industry_mathematical, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 402 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1542.2362 | votes=1122；license=Proprietary；variance=86.63229933836784 |
| 2 | Claude Fable 5.1 (Max) | anthropic | 1533.1491 | votes=1098；license=Proprietary；variance=85.86197550321845 |
| 3 | Claude Opus 5 (High) | anthropic | 1531.6548 | votes=4288；license=Proprietary；variance=27.131285971084946 |
| 4 | Claude Opus 5.5 (High) | anthropic | 1526.7922 | votes=836；license=Proprietary；variance=111.81376222216853 |
| 5 | GPT-6.1 Sol (Max) | openai | 1525.5066 | votes=677；license=Proprietary；variance=127.11398825857688 |
| 6 | Claude Opus 5 (Max) | anthropic | 1524.2108 | votes=2065；license=Proprietary；variance=49.507589963933704 |
| 7 | Claude Opus 4.6 (High) | anthropic | 1523.8238 | votes=4449；license=Proprietary；variance=24.482652385395486 |
| 8 | Gemini 4 Carbon (High) | google | 1521.5125 | votes=241；license=Proprietary；variance=405.6176652286989 |
| 9 | Claude Fable 5 (High) | anthropic | 1520.7077 | votes=2702；license=Proprietary；variance=37.054288312329426 |
| 10 | Claude Opus 4.7 (High) | anthropic | 1514.4378 | votes=3653；license=Proprietary；variance=28.97351473345084 |
| 11 | Gemini 3.8 Flash (High) | google | 1512.1227 | votes=3518；license=Proprietary；variance=31.371509237557873 |
| 12 | Kimi K3 (Max) | moonshot | 1511.4051 | votes=2144；license=Kimi K3 license；variance=46.36131647309669 |
| 13 | Claude Opus 4.6 | anthropic | 1511.3792 | votes=5094；license=Proprietary；variance=21.772222130532537 |
| 14 | GPT-5.6 Sol (xHigh) | openai | 1511.357 | votes=2519；license=Proprietary；variance=40.03233748690275 |
| 15 | Muse Wonder (Max) | meta | 1508.8596 | votes=648；license=Proprietary；variance=138.9272609037024 |
| 16 | GPT-6 Astra (Max) | openai | 1508.2136 | votes=1029；license=Proprietary；variance=90.81204505926917 |
| 17 | Claude Sonnet 5.5 (xHigh) | anthropic | 1507.8542 | votes=681；license=Proprietary；variance=136.03172029396958 |
| 18 | MiMo-V2.6-Pro | xiaomi | 1506.0572 | votes=232；license=MIT；variance=374.53541787598357 |
| 19 | Claude Opus 4.8 (High) | anthropic | 1505.3572 | votes=3474；license=Proprietary；variance=29.229628464893594 |
| 20 | GPT-5.5 (High) | openai | 1505.1869 | votes=3969；license=Proprietary；variance=26.553338895869345 |
| 21 | GLM-5.3 (Max) | zai | 1500.9203 | votes=1623；license=MIT；variance=58.58128400507288 |
| 22 | Muse Spark 1.3 (Max) | meta | 1500.6665 | votes=1480；license=Proprietary；variance=63.67261613850894 |
| 23 | GPT-5.5 | openai | 1499.2245 | votes=4060；license=Proprietary；variance=26.58505405078986 |
| 24 | GPT-5.4 (High) | openai | 1498.1753 | votes=3544；license=Proprietary；variance=29.160850200377652 |
| 25 | Claude Opus 4.7 | anthropic | 1497.6843 | votes=3858；license=Proprietary；variance=27.508540536404745 |
| 26 | Muse Spark 1.1 | meta | 1496.8717 | votes=2689；license=Proprietary；variance=36.565658752999184 |
| 27 | Gemini 3.7 Flash (High) | google | 1496.2877 | votes=2115；license=Proprietary；variance=46.673842401647136 |
| 28 | Qwen3.8-Max | alibaba | 1494.1823 | votes=2082；license=Proprietary；variance=46.78326864298306 |
| 29 | GLM-5.2 (Max) | zai | 1493.7828 | votes=2995；license=MIT；variance=32.75599954287932 |
| 30 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1492.8896 | votes=879；license=MIT；variance=97.2896397379414 |

---

### LMArena 文本·风格控制·行业·医疗健康

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=industry_medicine_and_healthcare, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 390 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1530.7668 | votes=1234；license=Proprietary；variance=83.65741945151892 |
| 2 | Claude Fable 5.1 (Max) | anthropic | 1526.7886 | votes=1492；license=Proprietary；variance=69.63629477776254 |
| 3 | Muse Wonder (Max) | meta | 1521.0599 | votes=756；license=Proprietary；variance=126.37720884595142 |
| 4 | Claude Opus 4.7 (High) | anthropic | 1517.328 | votes=4943；license=Proprietary；variance=22.571067613212023 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1517.1554 | votes=6432；license=Proprietary；variance=18.027720312630926 |
| 6 | Qwen3.8-Max | alibaba | 1516.9123 | votes=2348；license=Proprietary；variance=45.36003495076778 |
| 7 | Kimi K3 (Max) | moonshot | 1513.7407 | votes=2732；license=Kimi K3 license；variance=37.66682905554134 |
| 8 | Claude Opus 5 (Max) | anthropic | 1513.3242 | votes=2775；license=Proprietary；variance=38.91937869409435 |
| 9 | Claude Opus 4.7 | anthropic | 1512.1602 | votes=4986；license=Proprietary；variance=22.56614295786286 |
| 10 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1511.8276 | votes=942；license=MIT；variance=106.94725208782441 |
| 11 | Gemini 4 Carbon (High) | google | 1510.9427 | votes=293；license=Proprietary；variance=337.55360500130456 |
| 12 | Claude Opus 4.6 | anthropic | 1510.7205 | votes=6699；license=Proprietary；variance=17.655787919809246 |
| 13 | Gemini 3 Pro | google | 1509.6045 | votes=2659；license=Proprietary；variance=35.95680638476404 |
| 14 | Claude Opus 5.5 (High) | anthropic | 1508.6436 | votes=998；license=Proprietary；variance=108.46699033931064 |
| 15 | Gemini 3.8 Flash (High) | google | 1507.248 | votes=4128；license=Proprietary；variance=28.96554841552566 |
| 16 | Claude Fable 5 (High) | anthropic | 1506.7246 | votes=3318；license=Proprietary；variance=32.16847856103011 |
| 17 | Gemini 3.7 Flash (High) | google | 1505.9926 | votes=2482；license=Proprietary；variance=43.326644172146054 |
| 18 | Gemini 3.1 Pro Preview | google | 1504.4601 | votes=10029；license=Proprietary；variance=12.766182030206469 |
| 19 | Claude Opus 5 (High) | anthropic | 1504.3821 | votes=5630；license=Proprietary；variance=21.28817988044567 |
| 20 | Muse Spark 1.3 (Max) | meta | 1502.979 | votes=1741；license=Proprietary；variance=60.09110892104411 |
| 21 | Muse Spark 1.2 (xHigh) | meta | 1501.2318 | votes=971；license=Proprietary；variance=107.70210985477055 |
| 22 | Claude Opus 4.8 (High) | anthropic | 1500.1941 | votes=4778；license=Proprietary；variance=22.742885955034172 |
| 23 | Grok 4.1 (Thinking) | xai | 1499.4868 | votes=4466；license=Proprietary；variance=23.66081668938276 |
| 24 | GLM-5.3 (Max) | zai | 1499.2957 | votes=2288；license=MIT；variance=45.68331255937047 |
| 25 | Muse Spark 1.1 | meta | 1499.1236 | votes=3435；license=Proprietary；variance=30.887575355590986 |
| 26 | Muse Spark | meta | 1497.4 | votes=987；license=Proprietary；variance=96.23003418467425 |
| 27 | Grok 4.20 Beta 1 | xai | 1497.1346 | votes=2012；license=Proprietary；variance=50.03411449640666 |
| 28 | GPT-5.2 Chat (20260210) | openai | 1497.0465 | votes=2596；license=Proprietary；variance=38.30222326275275 |
| 29 | Claude Opus 4.8 | anthropic | 1496.997 | votes=4764；license=Proprietary；variance=22.98851265831013 |
| 30 | ERNIE 5.1 | baidu | 1493.643 | votes=2902；license=Proprietary；variance=36.42473438857099 |

---

### LMArena 文本·风格控制·行业·软件与 IT 服务

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=industry_software_and_it_services, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1550.0209 | votes=1661；license=Proprietary；variance=58.960578283179835 |
| 2 | Gemini 4 Argon (High) | google | 1548.9029 | votes=6588；license=Proprietary；variance=17.442828926193194 |
| 3 | Muse Wonder (Max) | meta | 1541.8481 | votes=4107；license=Proprietary；variance=25.77586277893202 |
| 4 | Claude Opus 4.7 (High) | anthropic | 1540.487 | votes=26151；license=Proprietary；variance=6.893302110499228 |
| 5 | Claude Fable 5 (High) | anthropic | 1537.9674 | votes=17246；license=Proprietary；variance=8.06703729931328 |
| 6 | Claude Opus 4.6 (High) | anthropic | 1537.3247 | votes=32370；license=Proprietary；variance=5.543082029025159 |
| 7 | Claude Opus 5.5 (High) | anthropic | 1534.9864 | votes=5097；license=Proprietary；variance=21.863466720671028 |
| 8 | Claude Opus 4.6 | anthropic | 1534.4536 | votes=35189；license=Proprietary；variance=5.239412716900323 |
| 9 | Muse Spark 1.2 (xHigh) | meta | 1533.7056 | votes=5391；license=Proprietary；variance=20.391210685610563 |
| 10 | GPT-6.1 Sol (Max) | openai | 1531.5685 | votes=4379；license=Proprietary；variance=25.658716162211743 |
| 11 | Claude Opus 4.7 | anthropic | 1530.6077 | votes=26477；license=Proprietary；variance=6.9012661958983985 |
| 12 | MiMo-V2.6-Pro | xiaomi | 1526.9059 | votes=1688；license=MIT；variance=53.70411424324414 |
| 13 | Claude Fable 5.1 (Max) | anthropic | 1526.7001 | votes=6549；license=Proprietary；variance=17.080347220831758 |
| 14 | GPT-6 Astra (Max) | openai | 1526.1524 | votes=6489；license=Proprietary；variance=16.9981270156271 |
| 15 | Muse Spark 1.3 (Max) | meta | 1525.8577 | votes=9612；license=Proprietary；variance=12.873046082117064 |
| 16 | Muse Spark 1.1 | meta | 1525.3748 | votes=18057；license=Proprietary；variance=8.091912359903379 |
| 17 | Claude Opus 5 (High) | anthropic | 1523.4293 | votes=27974；license=Proprietary；variance=7.173878565501771 |
| 18 | Kimi K3 (Max) | moonshot | 1523.227 | votes=15425；license=Kimi K3 license；variance=8.668607736603919 |
| 19 | Claude Opus 4.8 (High) | anthropic | 1523.0918 | votes=25138；license=Proprietary；variance=6.94338761401578 |
| 20 | Muse Spark | meta | 1522.4249 | votes=5552；license=Proprietary；variance=18.316216511937903 |
| 21 | GPT-5.6 Sol (xHigh) | openai | 1522.074 | votes=17347；license=Proprietary；variance=8.552161573163994 |
| 22 | Gemini 3.8 Flash (High) | google | 1521.5319 | votes=22275；license=Proprietary；variance=8.220687793801362 |
| 23 | Claude Opus 5 (Max) | anthropic | 1518.5649 | votes=13264；license=Proprietary；variance=10.516414183357137 |
| 24 | Claude Opus 4.8 | anthropic | 1517.3042 | votes=25783；license=Proprietary；variance=6.935043637739122 |
| 25 | GLM-5.3-Flash | zai | 1515.7912 | votes=18749；license=MIT；variance=9.08544804819991 |
| 26 | GLM-5.3 (Max) | zai | 1515.0014 | votes=11173；license=MIT；variance=11.345048459511716 |
| 27 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1514.587 | votes=5493；license=MIT；variance=18.727281987660277 |
| 28 | Claude Sonnet 4.6 | anthropic | 1514.3236 | votes=27725；license=Proprietary；variance=6.4130043737248865 |
| 29 | Qwen3.8-Max | alibaba | 1513.1307 | votes=14059；license=Proprietary；variance=9.682615534064448 |
| 30 | Gemini 3.7 Flash (High) | google | 1512.6975 | votes=13155；license=Proprietary；variance=10.325705307134559 |

---

### LMArena 文本·风格控制·行业·写作/文学/语言

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=industry_writing_and_literature_and_language, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 418 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1528.9807 | votes=1330；license=Proprietary；variance=79.41508546844746 |
| 2 | Gemini 4 Argon (High) | google | 1527.2468 | votes=5518；license=Proprietary；variance=22.306967849537326 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1516.9596 | votes=4518；license=Proprietary；variance=27.02564899449906 |
| 4 | Claude Fable 5 (High) | anthropic | 1508.2524 | votes=13162；license=Proprietary；variance=10.44020852529856 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1499.8318 | votes=22320；license=Proprietary；variance=7.07839503332458 |
| 6 | Muse Wonder (Max) | meta | 1499.4358 | votes=3364；license=Proprietary；variance=33.09346695685522 |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1496.8342 | votes=5814；license=Proprietary；variance=20.46500068028169 |
| 8 | Claude Opus 4.7 (High) | anthropic | 1496.8116 | votes=16535；license=Proprietary；variance=9.47873316368884 |
| 9 | Gemini 3.8 Flash (High) | google | 1492.9409 | votes=17308；license=Proprietary；variance=9.939352047193786 |
| 10 | Gemini 3.7 Flash (High) | google | 1489.631 | votes=9682；license=Proprietary；variance=13.766454001335878 |
| 11 | Claude Opus 4.6 | anthropic | 1489.0707 | votes=22708；license=Proprietary；variance=6.8513967307719215 |
| 12 | Claude Opus 4.7 | anthropic | 1483.0468 | votes=16949；license=Proprietary；variance=9.318751048233327 |
| 13 | GPT-5.6 Sol (xHigh) | openai | 1482.778 | votes=12399；license=Proprietary；variance=11.265852981916872 |
| 14 | Gemini 3.1 Pro Preview | google | 1482.1119 | votes=34587；license=Proprietary；variance=5.523085735946366 |
| 15 | Gemini 3 Pro | google | 1481.2512 | votes=9560；license=Proprietary；variance=12.436756866880524 |
| 16 | Claude Opus 5 (High) | anthropic | 1481.119 | votes=21750；license=Proprietary；variance=8.69100634185521 |
| 17 | Claude Opus 5 (Max) | anthropic | 1480.7542 | votes=10706；license=Proprietary；variance=12.895174845430695 |
| 18 | Muse Spark 1.3 (Max) | meta | 1478.0949 | votes=7343；license=Proprietary；variance=16.615077857416907 |
| 19 | Claude Opus 4.8 (High) | anthropic | 1476.0082 | votes=17270；license=Proprietary；variance=8.745955362975435 |
| 20 | Gemini 3.5 Flash (High) | google | 1474.6501 | votes=12658；license=Proprietary；variance=10.403408077817135 |
| 21 | Qwen3.8-Max | alibaba | 1474.5856 | votes=9643；license=Proprietary；variance=13.210053307890082 |
| 22 | Kimi K3 (Max) | moonshot | 1474.2364 | votes=11077；license=Kimi K3 license；variance=11.757170155080054 |
| 23 | Gemini 3.6 Flash (High) | google | 1474.0749 | votes=9831；license=Proprietary；variance=12.97872545986912 |
| 24 | Gemini 3.5 Flash (Medium) | google | 1472.5102 | votes=12825；license=Proprietary；variance=10.781478152297057 |
| 25 | GPT-6.1 Sol (Max) | openai | 1470.4274 | votes=3598；license=Proprietary；variance=31.826853068251197 |
| 26 | GPT-5.5 (High) | openai | 1468.9417 | votes=18124；license=Proprietary；variance=8.779195716520817 |
| 27 | Claude Sonnet 5.5 (xHigh) | anthropic | 1468.8373 | votes=3899；license=Proprietary；variance=29.464300590406598 |
| 28 | GLM-5.3 (Max) | zai | 1468.3793 | votes=8929；license=MIT；variance=14.100127931985293 |
| 29 | Claude Opus 4.8 | anthropic | 1467.905 | votes=17416；license=Proprietary；variance=8.792449645426576 |
| 30 | Claude Opus 4.5 (20251101) | anthropic | 1466.6088 | votes=16880；license=Proprietary；variance=7.669626337520934 |

---

### LMArena 文本·事实性·综合(Overall)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 188 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1521.6116 | votes=4483；license=Proprietary；variance=17.404147290562392 |
| 2 | Claude Opus 5.5 (High) | anthropic | 1505.3759 | votes=14849；license=Proprietary；variance=7.104070563672129 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1499.3713 | votes=19892；license=Proprietary；variance=5.801214616953405 |
| 4 | Gemini 4 Argon (High) | google | 1499.0393 | votes=18399；license=Proprietary；variance=6.017651638356668 |
| 5 | Muse Wonder (Max) | meta | 1497.1451 | votes=11229；license=Proprietary；variance=8.191281354927153 |
| 6 | Claude Opus 4.6 (High) | anthropic | 1492.7964 | votes=85218；license=Proprietary；variance=1.7791076178021263 |
| 7 | Claude Opus 4.6 | anthropic | 1487.7123 | votes=90114；license=Proprietary；variance=1.6959847712360576 |
| 8 | Claude Opus 5 (Max) | anthropic | 1487.6616 | votes=36681；license=Proprietary；variance=3.655205391033716 |
| 9 | GPT-5.5 (High) | openai | 1485.5957 | votes=69151；license=Proprietary；variance=2.128369160152102 |
| 10 | MiMo-V2.6-Pro | xiaomi | 1484.5347 | votes=4189；license=MIT；variance=16.296366518803122 |
| 11 | GPT-5.4 (High) | openai | 1484.3457 | votes=64578；license=Proprietary；variance=2.2659483375108063 |
| 12 | Claude Fable 5 (High) | anthropic | 1483.1497 | votes=46601；license=Proprietary；variance=2.81168069160024 |
| 13 | GPT-5.5 | openai | 1481.917 | votes=70771；license=Proprietary；variance=2.0771797737201143 |
| 14 | Gemini 3 Pro | google | 1481.5228 | votes=41084；license=Proprietary；variance=3.028720240030817 |
| 15 | Qwen3.7-Max-Preview | alibaba | 1479.8669 | votes=3926；license=Proprietary；variance=20.065698504116153 |
| 16 | Muse Spark 1.3 (Max) | meta | 1479.4737 | votes=25672；license=Proprietary；variance=4.907600161376215 |
| 17 | Muse Spark 1.2 (xHigh) | meta | 1479.1987 | votes=14436；license=Proprietary；variance=6.772208553784294 |
| 18 | Claude Opus 4.7 (High) | anthropic | 1477.5358 | votes=64912；license=Proprietary；variance=2.3715016392256714 |
| 19 | Claude Opus 5 (High) | anthropic | 1477.4978 | votes=75732；license=Proprietary；variance=2.147745526655908 |
| 20 | Gemini 3.5 Flash (High) | google | 1477.4751 | votes=48503；license=Proprietary；variance=2.865753950433524 |
| 21 | GPT-5.6 Sol (xHigh) | openai | 1476.9355 | votes=45082；license=Proprietary；variance=2.845483441200967 |
| 22 | Claude Opus 4.7 | anthropic | 1475.8166 | votes=65994；license=Proprietary；variance=2.4591303694396327 |
| 23 | Gemini 3.7 Flash (High) | google | 1475.2511 | votes=34346；license=Proprietary；variance=3.822893199293019 |
| 24 | GPT-5.4 | openai | 1474.7994 | votes=67609；license=Proprietary；variance=2.1921741153298315 |
| 25 | Qwen3.5-Max-Preview | alibaba | 1474.6657 | votes=22516；license=Proprietary；variance=4.939695853809573 |
| 26 | Claude Sonnet 5.5 (xHigh) | anthropic | 1472.7393 | votes=13410；license=Proprietary；variance=7.204723128958037 |
| 27 | Qwen3.8-Max | alibaba | 1472.2732 | votes=36028；license=Proprietary；variance=3.8475716759516825 |
| 28 | Gemini 3.6 Flash (High) | google | 1471.8105 | votes=36116；license=Proprietary；variance=3.4271305000944583 |
| 29 | Gemini 3.8 Flash (High) | google | 1471.6904 | votes=59680；license=Proprietary；variance=3.196702310227198 |
| 30 | Gemini 3.1 Pro Preview | google | 1471.5053 | votes=133945；license=Proprietary；variance=1.3250964810525654 |

---

### LMArena 文本·事实性·英语(English)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 183 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5.5 (High) | anthropic | 1518.8648 | votes=5537；license=Proprietary；variance=15.905648365781017 |
| 2 | Gemini 4 Carbon (High) | google | 1518.3003 | votes=1575；license=Proprietary；variance=46.84069678496052 |
| 3 | Gemini 4 Argon (High) | google | 1509.9524 | votes=7050；license=Proprietary；variance=12.39590860282008 |
| 4 | Muse Wonder (Max) | meta | 1507.463 | votes=4344；license=Proprietary；variance=18.299111019861154 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1504.5354 | votes=36654；license=Proprietary；variance=3.559168406871581 |
| 6 | Claude Fable 5.1 (Max) | anthropic | 1501.9553 | votes=7843；license=Proprietary；variance=11.148096453581461 |
| 7 | Claude Opus 4.6 | anthropic | 1500.7023 | votes=39340；license=Proprietary；variance=3.314691263365445 |
| 8 | MiMo-V2.6-Pro | xiaomi | 1496.7777 | votes=1536；license=MIT；variance=43.288490774326746 |
| 9 | Claude Opus 5 (Max) | anthropic | 1494.2462 | votes=14630；license=Proprietary；variance=6.820300937458735 |
| 10 | Claude Fable 5 (High) | anthropic | 1494.0026 | votes=19678；license=Proprietary；variance=5.156403637705239 |
| 11 | Muse Spark 1.2 (xHigh) | meta | 1489.8613 | votes=5568；license=Proprietary；variance=14.219526451107626 |
| 12 | Muse Spark 1.3 (Max) | meta | 1489.7555 | votes=9894；license=Proprietary；variance=9.564271020121614 |
| 13 | Claude Opus 5 (High) | anthropic | 1487.9157 | votes=30499；license=Proprietary；variance=4.296609125076242 |
| 14 | Claude Opus 4.7 (High) | anthropic | 1487.626 | votes=30014；license=Proprietary；variance=4.426232333019867 |
| 15 | GPT-5.5 | openai | 1487.4587 | votes=32057；license=Proprietary；variance=3.6948474263855604 |
| 16 | GPT-5.4 (High) | openai | 1487.4131 | votes=29042；license=Proprietary；variance=4.149714408352446 |
| 17 | GPT-5.5 (High) | openai | 1487.3476 | votes=31357；license=Proprietary；variance=3.909858129288898 |
| 18 | Qwen3.8-Max | alibaba | 1487.347 | votes=13433；license=Proprietary；variance=7.47847627323509 |
| 19 | Claude Sonnet 5.5 (xHigh) | anthropic | 1485.2924 | votes=4971；license=Proprietary；variance=15.74484957589657 |
| 20 | Qwen3.5-Max-Preview | alibaba | 1483.9638 | votes=10046；license=Proprietary；variance=8.868640066371873 |
| 21 | Claude Opus 4.7 | anthropic | 1483.38 | votes=30347；license=Proprietary；variance=4.53191737105544 |
| 22 | Gemini 3.5 Flash (High) | google | 1482.8677 | votes=20578；license=Proprietary；variance=5.518166979938907 |
| 23 | Gemini 3 Pro | google | 1482.5769 | votes=15014；license=Proprietary；variance=7.348030137807655 |
| 24 | Kimi K3 (Max) | moonshot | 1481.6418 | votes=15226；license=Kimi K3 license；variance=5.8968578339364335 |
| 25 | MiMo-V2.5-Pro | xiaomi | 1480.5712 | votes=32432；license=MIT；variance=3.8610408077555562 |
| 26 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1480.4667 | votes=5132；license=MIT；variance=15.112219497541249 |
| 27 | GPT-5.6 Sol (xHigh) | openai | 1480.2225 | votes=17958；license=Proprietary；variance=5.459138578218647 |
| 28 | Gemini 3.7 Flash (High) | google | 1479.5411 | votes=13591；license=Proprietary；variance=7.410929780739271 |
| 29 | GLM-5.3 (Max) | zai | 1479.1961 | votes=12144；license=MIT；variance=8.048413878642526 |
| 30 | Claude Opus 4.8 (High) | anthropic | 1479.1511 | votes=27987；license=Proprietary；variance=4.464135832305102 |

---

### LMArena 文本·事实性·中文(Chinese)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=chinese, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 123 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1560.7702 | votes=1275；license=Proprietary；variance=70.06882103894509 |
| 2 | Claude Opus 5.5 (High) | anthropic | 1556.8844 | votes=1112；license=Proprietary；variance=90.00829665308012 |
| 3 | Claude Opus 5 (Max) | anthropic | 1556.2975 | votes=2459；license=Proprietary；variance=32.931330913713296 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1549.1253 | votes=1352；license=Proprietary；variance=64.39227183245355 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1545.6072 | votes=4591；license=Proprietary；variance=19.36830782762429 |
| 6 | Claude Opus 5 (High) | anthropic | 1543.6623 | votes=5134；license=Proprietary；variance=15.784627959257262 |
| 7 | Claude Fable 5 (High) | anthropic | 1542.5901 | votes=2929；license=Proprietary；variance=26.420258669615123 |
| 8 | Claude Opus 4.6 | anthropic | 1542.4363 | votes=4808；license=Proprietary；variance=20.075715861006483 |
| 9 | GPT-6 Astra (Max) | openai | 1539.5191 | votes=1171；license=Proprietary；variance=75.22366402581432 |
| 10 | GPT-5.6 Sol (xHigh) | openai | 1538.4495 | votes=2964；license=Proprietary；variance=26.891883356557916 |
| 11 | Claude Sonnet 5.5 (xHigh) | anthropic | 1537.8995 | votes=944；license=Proprietary；variance=85.07136080946808 |
| 12 | GPT-5.5 | openai | 1537.3467 | votes=3725；license=Proprietary；variance=21.69964468439095 |
| 13 | GPT-5.5 (High) | openai | 1535.0401 | votes=3754；license=Proprietary；variance=21.476839279482295 |
| 14 | Gemini 3.7 Flash (High) | google | 1533.6863 | votes=2354；license=Proprietary；variance=34.88964283734375 |
| 15 | Gemini 3 Pro | google | 1532.8498 | votes=1786；license=Proprietary；variance=59.84506487253695 |
| 16 | GPT-5.4 (High) | openai | 1532.5648 | votes=3319；license=Proprietary；variance=23.935438505759613 |
| 17 | Gemini 3.8 Flash (High) | google | 1531.5228 | votes=4326；license=Proprietary；variance=21.423675117597632 |
| 18 | Qwen3.8-Max | alibaba | 1529.6479 | votes=2300；license=Proprietary；variance=40.38545799711339 |
| 19 | Muse Wonder (Max) | meta | 1528.3732 | votes=783；license=Proprietary；variance=108.29965918999117 |
| 20 | Claude Opus 4.7 (High) | anthropic | 1528.0367 | votes=3473；license=Proprietary；variance=23.803531089591893 |
| 21 | Claude Opus 4.7 | anthropic | 1527.2251 | votes=3463；license=Proprietary；variance=25.883624763753872 |
| 22 | GLM-5.3 (Max) | zai | 1526.9419 | votes=2005；license=MIT；variance=45.15221182878392 |
| 23 | Gemini 3.5 Flash (High) | google | 1525.4908 | votes=3033；license=Proprietary；variance=28.774459261991797 |
| 24 | GPT-5.6 Terra (xHigh) | openai | 1525.357 | votes=3407；license=Proprietary；variance=23.214278718748016 |
| 25 | GPT-5.4 | openai | 1525.2041 | votes=3525；license=Proprietary；variance=22.03804947697777 |
| 26 | Kimi K3 (Max) | moonshot | 1523.6657 | votes=2542；license=Kimi K3 license；variance=28.45358323871738 |
| 27 | GLM-5 | zai | 1523.6362 | votes=1419；license=MIT；variance=68.6246807602971 |
| 28 | Gemini 3.5 Flash (Medium) | google | 1523.5484 | votes=2873；license=Proprietary；variance=29.795686524908714 |
| 29 | Gemini 3.1 Pro Preview | google | 1522.878 | votes=7565；license=Proprietary；variance=11.901581672373295 |
| 30 | Gemini 3.6 Flash (High) | google | 1522.4034 | votes=2293；license=Proprietary；variance=35.63023856146348 |

---

### LMArena 文本·事实性·编程(Coding)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=coding, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 168 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1567.2814 | votes=1129；license=Proprietary；variance=67.32937265787757 |
| 2 | Claude Opus 5.5 (High) | anthropic | 1566.5868 | votes=3322；license=Proprietary；variance=26.11164992427098 |
| 3 | Claude Opus 4.6 (High) | anthropic | 1550.7273 | votes=19904；license=Proprietary；variance=5.884629985680444 |
| 4 | Gemini 4 Argon (High) | google | 1548.0367 | votes=4436；license=Proprietary；variance=19.528204870365396 |
| 5 | Claude Opus 4.6 | anthropic | 1547.0176 | votes=22579；license=Proprietary；variance=5.353502423753931 |
| 6 | Claude Opus 5 (Max) | anthropic | 1546.6547 | votes=9019；license=Proprietary；variance=10.220754863166787 |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1546.5863 | votes=3887；license=Proprietary；variance=21.52474472176975 |
| 8 | Muse Wonder (Max) | meta | 1546.4926 | votes=2785；license=Proprietary；variance=29.007998113426925 |
| 9 | MiMo-V2.6-Pro | xiaomi | 1546.1256 | votes=1130；license=MIT；variance=63.84178766139712 |
| 10 | Claude Fable 5 (High) | anthropic | 1537.3533 | votes=11848；license=Proprietary；variance=7.851273463420182 |
| 11 | Claude Opus 5 (High) | anthropic | 1536.3697 | votes=19191；license=Proprietary；variance=6.3097189844363015 |
| 12 | Claude Opus 4.7 (High) | anthropic | 1534.5016 | votes=17691；license=Proprietary；variance=6.942222553913759 |
| 13 | GPT-5.4 (High) | openai | 1533.8863 | votes=16285；license=Proprietary；variance=6.617246173544257 |
| 14 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1533.4738 | votes=4777；license=Proprietary；variance=19.03245258594448 |
| 15 | GPT-6 Astra (Max) | openai | 1533.3967 | votes=4069；license=Proprietary；variance=20.003370172479528 |
| 16 | Muse Spark 1.2 (xHigh) | meta | 1533.2421 | votes=3689；license=Proprietary；variance=21.684603543390224 |
| 17 | GPT-5.6 Sol (xHigh) | openai | 1532.9109 | votes=11845；license=Proprietary；variance=8.024032785516688 |
| 18 | Muse Spark 1.3 (Max) | meta | 1532.7786 | votes=6594；license=Proprietary；variance=14.030814158292895 |
| 19 | Claude Opus 4.7 | anthropic | 1532.5974 | votes=17906；license=Proprietary；variance=6.972120940109532 |
| 20 | GPT-5.5 (High) | openai | 1532.4092 | votes=18410；license=Proprietary；variance=5.802117431822141 |
| 21 | Claude Opus 4.5 (20251101) | anthropic | 1531.8244 | votes=13213；license=Proprietary；variance=8.650610939055328 |
| 22 | GPT-6.1 Sol (Max) | openai | 1530.6616 | votes=2658；license=Proprietary；variance=29.777645138443425 |
| 23 | Kimi K3 (Max) | moonshot | 1530.5706 | votes=10141；license=Kimi K3 license；variance=8.805882681317831 |
| 24 | Claude Sonnet 5.5 (xHigh) | anthropic | 1530.4798 | votes=3165；license=Proprietary；variance=27.063113864810774 |
| 25 | GLM-5.3-Flash | zai | 1530.1369 | votes=12672；license=MIT；variance=9.26525903109871 |
| 26 | Claude Sonnet 4.6 | anthropic | 1529.4185 | votes=18078；license=Proprietary；variance=6.344565995115397 |
| 27 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1528.2247 | votes=3782；license=MIT；variance=20.6568472930226 |
| 28 | MiMo-V2.5-Pro | xiaomi | 1528.047 | votes=20246；license=MIT；variance=5.743066627745812 |
| 29 | GPT-5.5 | openai | 1525.2435 | votes=19246；license=Proprietary；variance=5.727810452662857 |
| 30 | Gemini 3.7 Flash (High) | google | 1524.663 | votes=9240；license=Proprietary；variance=10.381353152044703 |

---

### LMArena 文本·事实性·数学(Math)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=math, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 121 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5.5 (High) | anthropic | 1521.963 | votes=604；license=Proprietary；variance=133.20979146570954 |
| 2 | Claude Opus 5 (Max) | anthropic | 1516.0452 | votes=1473；license=Proprietary；variance=57.08802544876175 |
| 3 | Claude Opus 5 (High) | anthropic | 1515.2144 | votes=3052；license=Proprietary；variance=27.22364237235522 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1513.6026 | votes=789；license=Proprietary；variance=119.9139332216873 |
| 5 | Claude Fable 5 (High) | anthropic | 1508.7633 | votes=1990；license=Proprietary；variance=41.2653765176027 |
| 6 | Claude Opus 4.6 (High) | anthropic | 1505.8872 | votes=3374；license=Proprietary；variance=23.186677925436545 |
| 7 | Gemini 4 Argon (High) | google | 1505.4809 | votes=738；license=Proprietary；variance=126.69455487738304 |
| 8 | Gemini 3.8 Flash (High) | google | 1502.6507 | votes=2484；license=Proprietary；variance=38.37388829249675 |
| 9 | Muse Spark 1.3 (Max) | meta | 1501.6152 | votes=1060；license=Proprietary；variance=56.241682976610235 |
| 10 | Gemini 3.7 Flash (High) | google | 1495.7756 | votes=1507；license=Proprietary；variance=50.63053247375485 |
| 11 | Claude Sonnet 5.5 (xHigh) | anthropic | 1495.7665 | votes=489；license=Proprietary；variance=158.2135429994902 |
| 12 | GPT-5.5 | openai | 1494.5952 | votes=2993；license=Proprietary；variance=26.25841371854976 |
| 13 | Claude Opus 4.6 | anthropic | 1494.1007 | votes=3793；license=Proprietary；variance=22.17382421066413 |
| 14 | Qwen3.8-Max | alibaba | 1491.6956 | votes=1496；license=Proprietary；variance=54.94770011199812 |
| 15 | GPT-6 Astra (Max) | openai | 1491.3115 | votes=757；license=Proprietary；variance=109.81546626808355 |
| 16 | Gemini 3.5 Flash (High) | google | 1490.7474 | votes=2074；license=Proprietary；variance=38.004278668642726 |
| 17 | Gemini 3.6 Flash (High) | google | 1490.4385 | votes=1538；license=Proprietary；variance=48.89144757459558 |
| 18 | GPT-5.4 (High) | openai | 1490.2391 | votes=2758；license=Proprietary；variance=28.22270965870009 |
| 19 | Claude Opus 4.7 (High) | anthropic | 1488.9962 | votes=2723；license=Proprietary；variance=28.088638283735655 |
| 20 | GLM-5.3-Flash | zai | 1488.8387 | votes=2039；license=MIT；variance=41.848991639740426 |
| 21 | GPT-5.5 (High) | openai | 1486.5183 | votes=2918；license=Proprietary；variance=23.391758458023343 |
| 22 | GPT-5.6 Sol (xHigh) | openai | 1485.603 | votes=1827；license=Proprietary；variance=40.716320463830684 |
| 23 | Gemini 3.5 Flash (Medium) | google | 1485.3952 | votes=1914；license=Proprietary；variance=36.91017792089016 |
| 24 | Inkling | thinky | 1481.0249 | votes=1938；license=Apache 2.0；variance=40.563877737594815 |
| 25 | GPT-5.6 Terra (xHigh) | openai | 1480.2125 | votes=1921；license=Proprietary；variance=40.27338169186434 |
| 26 | Claude Opus 4.8 (High) | anthropic | 1478.5794 | votes=2650；license=Proprietary；variance=27.730932753183716 |
| 27 | Kimi K3 (Max) | moonshot | 1478.3421 | votes=1540；license=Kimi K3 license；variance=50.48910838642647 |
| 28 | Claude Opus 4.7 | anthropic | 1477.5729 | votes=2857；license=Proprietary；variance=27.325807378131522 |
| 29 | MiMo-V2.5-Pro | xiaomi | 1476.9425 | votes=3194；license=MIT；variance=23.560575674926042 |
| 30 | Gemini 3 Pro | google | 1476.1281 | votes=1557；license=Proprietary；variance=51.95104134319155 |

---

### LMArena 文本·事实性·创意写作(Creative Writing)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=creative_writing, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 155 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5.5 (High) | anthropic | 1509.7786 | votes=3459；license=Proprietary；variance=25.880779325125346 |
| 2 | Gemini 4 Argon (High) | google | 1507.6152 | votes=4202；license=Proprietary；variance=19.83214962016228 |
| 3 | Gemini 4 Carbon (High) | google | 1501.4635 | votes=1034；license=Proprietary；variance=78.4362871319586 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1497.3249 | votes=4340；license=Proprietary；variance=19.004338151375073 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1490.5805 | votes=13283；license=Proprietary；variance=6.9891924511296235 |
| 6 | Muse Wonder (Max) | meta | 1481.2069 | votes=2477；license=Proprietary；variance=27.445308827560478 |
| 7 | Gemini 3 Pro | google | 1479.021 | votes=3900；license=Proprietary；variance=23.20909039944281 |
| 8 | Claude Fable 5 (High) | anthropic | 1478.4394 | votes=9504；license=Proprietary；variance=7.91688094811876 |
| 9 | Claude Opus 5 (Max) | anthropic | 1477.9451 | votes=8008；license=Proprietary；variance=10.350580151976173 |
| 10 | Claude Opus 4.7 (High) | anthropic | 1472.7283 | votes=10285；license=Proprietary；variance=8.85179724398444 |
| 11 | Gemini 3.7 Flash (High) | google | 1470.1526 | votes=7378；license=Proprietary；variance=10.737740031917022 |
| 12 | Gemini 3.8 Flash (High) | google | 1469.93 | votes=13052；license=Proprietary；variance=7.4721397993275565 |
| 13 | Claude Opus 4.6 | anthropic | 1468.3574 | votes=13494；license=Proprietary；variance=6.511938438835395 |
| 14 | Claude Opus 4.7 | anthropic | 1467.8051 | votes=10521；license=Proprietary；variance=8.673577644978796 |
| 15 | Claude Opus 5 (High) | anthropic | 1467.7676 | votes=16200；license=Proprietary；variance=5.546401162491706 |
| 16 | Qwen3.8-Max | alibaba | 1467.5112 | votes=6946；license=Proprietary；variance=11.159061932211683 |
| 17 | Gemini 3.5 Flash (High) | google | 1466.5899 | votes=8845；license=Proprietary；variance=9.68915652638814 |
| 18 | Gemini 3.1 Pro Preview | google | 1465.6317 | votes=22100；license=Proprietary；variance=4.180967131948605 |
| 19 | Gemini 3 Flash | google | 1462.0536 | votes=3138；license=Proprietary；variance=27.125209199517496 |
| 20 | MiMo-V2.6-Pro | xiaomi | 1461.0427 | votes=824；license=MIT；variance=69.27611729471889 |
| 21 | Gemini 3.5 Flash (Medium) | google | 1460.9604 | votes=8852；license=Proprietary；variance=9.131117745543929 |
| 22 | Muse Spark 1.3 (Max) | meta | 1460.5012 | votes=5415；license=Proprietary；variance=14.735303579383524 |
| 23 | Qwen3.5-Max-Preview | alibaba | 1460.3564 | votes=2496；license=Proprietary；variance=31.338245947852904 |
| 24 | Claude Sonnet 5.5 (xHigh) | anthropic | 1457.1945 | votes=3028；license=Proprietary；variance=25.87479036201815 |
| 25 | GPT-5.5 (High) | openai | 1456.7321 | votes=11735；license=Proprietary；variance=6.937690528558392 |
| 26 | Gemini 3.6 Flash (High) | google | 1455.8851 | votes=7139；license=Proprietary；variance=10.768862542361003 |
| 27 | Claude Opus 4.8 (High) | anthropic | 1455.4183 | votes=11761；license=Proprietary；variance=7.250020780810653 |
| 28 | GLM-5.3 (Max) | zai | 1454.8675 | votes=6718；license=MIT；variance=11.961189645521094 |
| 29 | GPT-5.5 | openai | 1454.7919 | votes=11970；license=Proprietary；variance=6.857805029567784 |
| 30 | GPT-5.6 Sol (xHigh) | openai | 1453.4444 | votes=9004；license=Proprietary；variance=8.877938852798819 |

---

### LMArena 文本·事实性·指令遵循(Instruction Following)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=instruction_following, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 173 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5.5 (High) | anthropic | 1525.2445 | votes=5168；license=Proprietary；variance=17.184949351756284 |
| 2 | Gemini 4 Carbon (High) | google | 1524.5874 | votes=1509；license=Proprietary；variance=50.23645259659774 |
| 3 | Gemini 4 Argon (High) | google | 1517.0805 | votes=6667；license=Proprietary；variance=13.274099198136122 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1511.1628 | votes=6033；license=Proprietary；variance=14.734073017155206 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1508.0595 | votes=25443；license=Proprietary；variance=4.832393406793223 |
| 6 | Claude Opus 5 (Max) | anthropic | 1500.3559 | votes=12768；license=Proprietary；variance=7.966770751778785 |
| 7 | Claude Opus 4.6 | anthropic | 1498.1616 | votes=27913；license=Proprietary；variance=4.348613434692598 |
| 8 | Muse Wonder (Max) | meta | 1496.5676 | votes=3983；license=Proprietary；variance=19.18142451644982 |
| 9 | Claude Fable 5 (High) | anthropic | 1494.9035 | votes=16453；license=Proprietary；variance=5.844437618589126 |
| 10 | Claude Opus 5 (High) | anthropic | 1494.7475 | votes=26783；license=Proprietary；variance=4.618562874212368 |
| 11 | GPT-5.6 Sol (xHigh) | openai | 1492.2299 | votes=15735；license=Proprietary；variance=6.102930754123153 |
| 12 | GPT-5.5 (High) | openai | 1491.1776 | votes=23289；license=Proprietary；variance=4.839620059482865 |
| 13 | GPT-5.5 | openai | 1488.9087 | votes=24092；license=Proprietary；variance=4.653792298616323 |
| 14 | Claude Opus 4.7 (High) | anthropic | 1487.5671 | votes=21933；license=Proprietary；variance=5.5070605164352076 |
| 15 | Claude Sonnet 5.5 (xHigh) | anthropic | 1486.3993 | votes=4605；license=Proprietary；variance=18.34203846753529 |
| 16 | MiMo-V2.6-Pro | xiaomi | 1484.8641 | votes=1428；license=MIT；variance=47.01452144668502 |
| 17 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1483.7204 | votes=6636；license=Proprietary；variance=14.402672488432053 |
| 18 | GPT-5.4 (High) | openai | 1483.7068 | votes=20400；license=Proprietary；variance=5.530056480572754 |
| 19 | Claude Opus 4.7 | anthropic | 1482.8308 | votes=22473；license=Proprietary；variance=5.583562925596456 |
| 20 | Claude Opus 4.8 (High) | anthropic | 1482.3425 | votes=22608；license=Proprietary；variance=5.1462802052538255 |
| 21 | GPT-6.1 Sol (Max) | openai | 1481.3818 | votes=3986；license=Proprietary；variance=19.821578844279557 |
| 22 | Kimi K3 (Max) | moonshot | 1480.8073 | votes=13620；license=Kimi K3 license；variance=6.555058564223317 |
| 23 | Muse Spark 1.3 (Max) | meta | 1480.0556 | votes=9257；license=Proprietary；variance=9.848591419956646 |
| 24 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1479.6108 | votes=4912；license=MIT；variance=15.967757699514015 |
| 25 | Qwen3.5-Max-Preview | alibaba | 1477.9804 | votes=6262；license=Proprietary；variance=13.553132821031314 |
| 26 | Gemini 3.7 Flash (High) | google | 1477.9036 | votes=12395；license=Proprietary；variance=7.846079690379045 |
| 27 | GLM-5.3 (Max) | zai | 1477.8539 | votes=10264；license=MIT；variance=8.975296273488299 |
| 28 | Claude Opus 4.5 (20251101) | anthropic | 1477.8277 | votes=16765；license=Proprietary；variance=7.199300238512656 |
| 29 | Gemini 3.8 Flash (High) | google | 1477.1752 | votes=21720；license=Proprietary；variance=6.4864985190020175 |
| 30 | Claude Sonnet 4.6 | anthropic | 1476.1583 | votes=22072；license=Proprietary；variance=5.361800959571721 |

---

### LMArena 文本·事实性·多轮对话(Multi-Turn)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=multi_turn, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 156 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1527.0849 | votes=2381；license=Proprietary；variance=37.81741434422912 |
| 2 | Muse Wonder (Max) | meta | 1511.8771 | votes=1519；license=Proprietary；variance=55.05843005967292 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1507.2375 | votes=1862；license=Proprietary；variance=44.888599969390086 |
| 4 | Claude Opus 4.6 (High) | anthropic | 1507.0968 | votes=11926；license=Proprietary；variance=9.648081201120464 |
| 5 | Claude Fable 5 (High) | anthropic | 1503.8994 | votes=6788；license=Proprietary；variance=13.024566811513573 |
| 6 | Claude Opus 4.6 | anthropic | 1502.3026 | votes=12975；license=Proprietary；variance=8.439837946262601 |
| 7 | GPT-5.4 (High) | openai | 1499.6967 | votes=10077；license=Proprietary；variance=10.403640802550914 |
| 8 | Claude Opus 4.7 (High) | anthropic | 1497.5547 | votes=9882；license=Proprietary；variance=11.27409906101671 |
| 9 | Claude Opus 5 (Max) | anthropic | 1497.0916 | votes=4941；license=Proprietary；variance=17.354711357747135 |
| 10 | Claude Opus 4.7 | anthropic | 1495.9255 | votes=10196；license=Proprietary；variance=11.568177187745833 |
| 11 | Muse Spark 1.2 (xHigh) | meta | 1494.6315 | votes=2016；license=Proprietary；variance=45.40536845729413 |
| 12 | Gemini 3.8 Flash (High) | google | 1492.5187 | votes=8432；license=Proprietary；variance=14.276517763322863 |
| 13 | GPT-5.5 (High) | openai | 1492.465 | votes=10354；license=Proprietary；variance=9.791900694496773 |
| 14 | Gemini 3 Pro | google | 1492.0127 | votes=4277；license=Proprietary；variance=25.301766733060134 |
| 15 | GPT-5.5 | openai | 1490.7986 | votes=10827；license=Proprietary；variance=9.422313921479281 |
| 16 | Claude Fable 5.1 (Max) | anthropic | 1490.3489 | votes=2376；license=Proprietary；variance=36.694171766567706 |
| 17 | Kimi K3 (Max) | moonshot | 1490.3141 | votes=5648；license=Kimi K3 license；variance=14.4342170654603 |
| 18 | Gemini 3.5 Flash (High) | google | 1490.2212 | votes=7360；license=Proprietary；variance=13.107007960136519 |
| 19 | Muse Spark 1.3 (Max) | meta | 1490.0857 | votes=3504；license=Proprietary；variance=24.933166614292823 |
| 20 | Claude Opus 4.8 (High) | anthropic | 1489.8728 | votes=10126；license=Proprietary；variance=10.656605938598103 |
| 21 | Qwen3.8-Max | alibaba | 1489.5108 | votes=4889；license=Proprietary；variance=18.93044929345099 |
| 22 | GPT-5.4 | openai | 1488.356 | votes=10589；license=Proprietary；variance=10.378006137178927 |
| 23 | Qwen3.5-Max-Preview | alibaba | 1486.8721 | votes=3031；license=Proprietary；variance=27.55356648380495 |
| 24 | Claude Opus 5 (High) | anthropic | 1486.1667 | votes=10679；license=Proprietary；variance=10.94714410758529 |
| 25 | Gemini 3.7 Flash (High) | google | 1484.2912 | votes=4857；license=Proprietary；variance=19.153273525986872 |
| 26 | Claude Opus 4.8 | anthropic | 1483.5482 | votes=10260；license=Proprietary；variance=9.714196386264783 |
| 27 | Gemini 3.6 Flash (High) | google | 1483.1716 | votes=5301；license=Proprietary；variance=16.257668187512067 |
| 28 | Gemini 3.1 Pro Preview | google | 1482.3182 | votes=19444；license=Proprietary；variance=6.520740663417782 |
| 29 | GPT-5.6 Sol (xHigh) | openai | 1481.9462 | votes=6624；license=Proprietary；variance=12.952553368388122 |
| 30 | GPT-5.6 Terra (xHigh) | openai | 1480.7349 | votes=7316；license=Proprietary；variance=11.936050998373869 |

---

### LMArena 文本·事实性·长查询(Longer Query)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=longer_query, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 173 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1539.6796 | votes=1999；license=Proprietary；variance=41.39965276259473 |
| 2 | Gemini 4 Argon (High) | google | 1533.9453 | votes=8243；license=Proprietary；variance=11.49067905512593 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1524.872 | votes=6548；license=Proprietary；variance=14.036553363472633 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1518.6784 | votes=8346；license=Proprietary；variance=11.116487030117367 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1513.4642 | votes=34047；license=Proprietary；variance=3.913871236881611 |
| 6 | Claude Opus 4.6 | anthropic | 1510.5442 | votes=37035；license=Proprietary；variance=3.6214788168502827 |
| 7 | Claude Opus 5 (Max) | anthropic | 1506.9026 | votes=17263；license=Proprietary；variance=6.487183564653181 |
| 8 | Muse Wonder (Max) | meta | 1506.7161 | votes=5081；license=Proprietary；variance=15.94968199152759 |
| 9 | Claude Fable 5 (High) | anthropic | 1504.9332 | votes=21720；license=Proprietary；variance=4.922468029600927 |
| 10 | MiMo-V2.6-Pro | xiaomi | 1502.6035 | votes=1714；license=MIT；variance=38.0860021926272 |
| 11 | GPT-5.5 (High) | openai | 1500.3953 | votes=31352；license=Proprietary；variance=4.000499642654589 |
| 12 | Claude Opus 4.7 (High) | anthropic | 1499.9008 | votes=29254；license=Proprietary；variance=4.621263537162977 |
| 13 | Claude Opus 5 (High) | anthropic | 1499.2459 | votes=35611；license=Proprietary；variance=3.7642371220578243 |
| 14 | GPT-5.5 | openai | 1498.1946 | votes=32737；license=Proprietary；variance=3.7473078717073838 |
| 15 | Qwen3.7-Max-Preview | alibaba | 1495.3203 | votes=1709；license=Proprietary；variance=47.33571688810124 |
| 16 | Gemini 3.8 Flash (High) | google | 1495.2667 | votes=27797；license=Proprietary；variance=5.252316495633162 |
| 17 | GPT-5.6 Sol (xHigh) | openai | 1495.1071 | votes=20782；license=Proprietary；variance=5.1996335197500425 |
| 18 | Claude Opus 4.7 | anthropic | 1494.6717 | votes=30042；license=Proprietary；variance=4.623950581409794 |
| 19 | Kimi K3 (Max) | moonshot | 1492.5697 | votes=17767；license=Kimi K3 license；variance=5.464153046905917 |
| 20 | Claude Opus 4.8 (High) | anthropic | 1491.9594 | votes=30211；license=Proprietary；variance=4.351767376697896 |
| 21 | Claude Sonnet 5.5 (xHigh) | anthropic | 1491.8375 | votes=5844；license=Proprietary；variance=14.765953595652629 |
| 22 | Qwen3.5-Max-Preview | alibaba | 1491.6512 | votes=7870；license=Proprietary；variance=11.866725341860072 |
| 23 | Claude Opus 4.5 (20251101) | anthropic | 1491.4473 | votes=19275；license=Proprietary；variance=6.242370597207307 |
| 24 | GPT-5.4 (High) | openai | 1491.2517 | votes=27007；license=Proprietary；variance=4.633064581556746 |
| 25 | Gemini 3.7 Flash (High) | google | 1490.7716 | votes=15996；license=Proprietary；variance=6.55633072176046 |
| 26 | Gemini 3.5 Flash (High) | google | 1490.7133 | votes=22828；license=Proprietary；variance=5.2061409943490835 |
| 27 | Muse Spark 1.3 (Max) | meta | 1490.5363 | votes=11658；license=Proprietary；variance=8.477804538784792 |
| 28 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1489.2684 | votes=6506；license=Proprietary；variance=13.473794843649095 |
| 29 | Qwen3.8-Max | alibaba | 1488.9744 | votes=15966；license=Proprietary；variance=6.652795263393276 |
| 30 | Claude Opus 4.8 | anthropic | 1488.2825 | votes=30902；license=Proprietary；variance=4.0982293421749425 |

---

### LMArena 文本·事实性·难题(Hard Prompts)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=hard_prompts, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 186 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1545.6159 | votes=2815；license=Proprietary；variance=28.248597694485756 |
| 2 | Claude Opus 5.5 (High) | anthropic | 1533.0413 | votes=9364；license=Proprietary；variance=10.725246906859324 |
| 3 | Gemini 4 Argon (High) | google | 1526.2801 | votes=11788；license=Proprietary；variance=8.96490233504399 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1523.4627 | votes=11643；license=Proprietary；variance=8.912994458671363 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1522.5646 | votes=54137；license=Proprietary；variance=2.74711476684797 |
| 6 | Muse Wonder (Max) | meta | 1521.9357 | votes=7153；license=Proprietary；variance=12.437567404044186 |
| 7 | Claude Opus 4.6 | anthropic | 1519.9382 | votes=58339；license=Proprietary；variance=2.6173345078033377 |
| 8 | Claude Opus 5 (Max) | anthropic | 1514.5554 | votes=23643；license=Proprietary；variance=5.403233870420344 |
| 9 | GPT-5.5 (High) | openai | 1513.0378 | votes=45399；license=Proprietary；variance=3.0968722766592625 |
| 10 | MiMo-V2.6-Pro | xiaomi | 1511.6879 | votes=2706；license=MIT；variance=25.105882269067838 |
| 11 | GPT-5.5 | openai | 1510.7713 | votes=47143；license=Proprietary；variance=2.9920528777320405 |
| 12 | GPT-5.4 (High) | openai | 1509.7047 | votes=41979；license=Proprietary；variance=3.3682180082840723 |
| 13 | GPT-5.6 Sol (xHigh) | openai | 1509.3306 | votes=29257；license=Proprietary；variance=4.116528692436773 |
| 14 | Claude Fable 5 (High) | anthropic | 1508.6574 | votes=30305；license=Proprietary；variance=4.139609719640137 |
| 15 | Claude Opus 5 (High) | anthropic | 1505.5527 | votes=49337；license=Proprietary；variance=3.2713078317024835 |
| 16 | Muse Spark 1.3 (Max) | meta | 1501.9823 | votes=16740；license=Proprietary；variance=7.078737272351974 |
| 17 | Muse Spark 1.2 (xHigh) | meta | 1501.8264 | votes=9229；license=Proprietary；variance=10.072693885137285 |
| 18 | Claude Opus 4.7 (High) | anthropic | 1501.5668 | votes=43540；license=Proprietary；variance=3.469157494713193 |
| 19 | GPT-5.4 | openai | 1501.2764 | votes=44548；license=Proprietary；variance=3.309772310848438 |
| 20 | Claude Opus 4.7 | anthropic | 1500.9278 | votes=44251；license=Proprietary；variance=3.632930871656613 |
| 21 | Claude Sonnet 5.5 (xHigh) | anthropic | 1500.6585 | votes=8410；license=Proprietary；variance=10.980683397959014 |
| 22 | Qwen3.7-Max-Preview | alibaba | 1499.1991 | votes=2668；license=Proprietary；variance=29.388704852990873 |
| 23 | Claude Opus 4.8 (High) | anthropic | 1499.0824 | votes=42519；license=Proprietary；variance=3.6064423308874587 |
| 24 | Qwen3.5-Max-Preview | alibaba | 1499.0086 | votes=14460；license=Proprietary；variance=7.2298992730404485 |
| 25 | GPT-5.6 Terra (xHigh) | openai | 1498.4004 | votes=32694；license=Proprietary；variance=3.8275451033480583 |
| 26 | Kimi K3 (Max) | moonshot | 1498.2342 | votes=26119；license=Kimi K3 license；variance=4.3012978320162425 |
| 27 | GPT-6.1 Sol (Max) | openai | 1498.0173 | votes=7529；license=Proprietary；variance=11.647124852916656 |
| 28 | GPT-6 Luna (Max) | openai | 1497.9106 | votes=67747；license=Proprietary；variance=3.8005889419546834 |
| 29 | Gemini 3 Pro | google | 1497.5881 | votes=22360；license=Proprietary；variance=5.16341760123934 |
| 30 | Gemini 3.5 Flash (High) | google | 1496.6892 | votes=32412；license=Proprietary；variance=4.1384049675451315 |

---

### LMArena 文本·事实性·难题·英文(Hard Prompts English)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=hard_prompts_english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 171 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5.5 (High) | anthropic | 1549.0595 | votes=3524；license=Proprietary；variance=24.656431852926648 |
| 2 | Gemini 4 Carbon (High) | google | 1544.7263 | votes=1040；license=Proprietary；variance=76.42590367758471 |
| 3 | Gemini 4 Argon (High) | google | 1539.115 | votes=4558；license=Proprietary；variance=18.23213620924744 |
| 4 | Muse Wonder (Max) | meta | 1534.123 | votes=2817；license=Proprietary；variance=28.115821101319433 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1533.8276 | votes=22184；license=Proprietary；variance=5.515767256259311 |
| 6 | Claude Fable 5.1 (Max) | anthropic | 1532.5949 | votes=4598；license=Proprietary；variance=18.312138349673948 |
| 7 | Claude Opus 4.6 | anthropic | 1531.2703 | votes=24289；license=Proprietary；variance=5.102777699829427 |
| 8 | Claude Opus 5 (Max) | anthropic | 1525.5054 | votes=9350；license=Proprietary；variance=9.712714968112417 |
| 9 | Claude Fable 5 (High) | anthropic | 1520.8998 | votes=12814；license=Proprietary；variance=7.195549179833179 |
| 10 | MiMo-V2.6-Pro | xiaomi | 1520.2813 | votes=964；license=MIT；variance=68.62877573928817 |
| 11 | Claude Opus 5 (High) | anthropic | 1517.9377 | votes=19680；license=Proprietary；variance=5.895646537687813 |
| 12 | Claude Sonnet 5.5 (xHigh) | anthropic | 1515.7193 | votes=3188；license=Proprietary；variance=24.305664014314846 |
| 13 | GPT-5.5 | openai | 1514.7106 | votes=21231；license=Proprietary；variance=5.095182639630252 |
| 14 | Qwen3.8-Max | alibaba | 1514.5996 | votes=8859；license=Proprietary；variance=10.378223013540078 |
| 15 | GPT-5.5 (High) | openai | 1513.1045 | votes=20533；license=Proprietary；variance=5.454517400681241 |
| 16 | Muse Spark 1.3 (Max) | meta | 1512.8508 | votes=6379；license=Proprietary；variance=13.559360541495963 |
| 17 | Muse Spark 1.2 (xHigh) | meta | 1512.5579 | votes=3598；license=Proprietary；variance=21.854927090232664 |
| 18 | Kimi K3 (Max) | moonshot | 1511.8986 | votes=9773；license=Kimi K3 license；variance=8.3887200056036 |
| 19 | GPT-5.4 (High) | openai | 1511.778 | votes=18364；license=Proprietary；variance=5.987113947058794 |
| 20 | Claude Opus 4.7 (High) | anthropic | 1511.2609 | votes=20078；license=Proprietary；variance=6.189205002343931 |
| 21 | Claude Opus 4.8 (High) | anthropic | 1510.2098 | votes=18720；license=Proprietary；variance=6.001348782709832 |
| 22 | Claude Opus 4.7 | anthropic | 1509.5101 | votes=20357；license=Proprietary；variance=6.294008756108627 |
| 23 | MiMo-V2.5-Pro | xiaomi | 1509.4265 | votes=21283；license=MIT；variance=5.394861119650336 |
| 24 | GPT-5.6 Sol (xHigh) | openai | 1509.1879 | votes=11603；license=Proprietary；variance=7.557357869881382 |
| 25 | GPT-6.1 Sol (Max) | openai | 1509.0542 | votes=2843；license=Proprietary；variance=28.066975870380457 |
| 26 | Qwen3.5-Max-Preview | alibaba | 1508.9767 | votes=5718；license=Proprietary；variance=14.86093139300627 |
| 27 | Claude Sonnet 4.6 | anthropic | 1507.5974 | votes=19926；license=Proprietary；variance=6.020012947218797 |
| 28 | GLM-5.3 (Max) | zai | 1507.2559 | votes=7633；license=MIT；variance=11.201614571373394 |
| 29 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1506.1004 | votes=3344；license=MIT；variance=23.636496461022155 |
| 30 | MiMo-V2.6-Flash | xiaomi | 1505.3148 | votes=4829；license=MIT；variance=17.297486425026474 |

---

### LMArena 文本·事实性·专家级(Expert)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=expert, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 130 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5.5 (High) | anthropic | 1554.2489 | votes=1317；license=Proprietary；variance=63.14089302831137 |
| 2 | Claude Opus 5 (Max) | anthropic | 1543.8633 | votes=3374；license=Proprietary；variance=25.74952196898646 |
| 3 | Claude Opus 4.6 (High) | anthropic | 1543.2183 | votes=6336；license=Proprietary；variance=14.704253845469008 |
| 4 | Gemini 4 Argon (High) | google | 1540.7664 | votes=1702；license=Proprietary；variance=51.09043624029915 |
| 5 | Claude Opus 4.6 | anthropic | 1535.4007 | votes=7515；license=Proprietary；variance=13.133432043887616 |
| 6 | Claude Fable 5 (High) | anthropic | 1534.5101 | votes=4478；license=Proprietary；variance=18.491659537970957 |
| 7 | Claude Opus 5 (High) | anthropic | 1534.497 | votes=7306；license=Proprietary；variance=12.16149761278862 |
| 8 | GPT-5.5 (High) | openai | 1531.9807 | votes=6278；license=Proprietary；variance=14.34889871823499 |
| 9 | GPT-5.6 Sol (xHigh) | openai | 1531.037 | votes=4360；license=Proprietary；variance=18.91160168294326 |
| 10 | GPT-5.4 (High) | openai | 1529.1253 | votes=5238；license=Proprietary；variance=16.671134971731362 |
| 11 | GPT-6.1 Sol (Max) | openai | 1527.2098 | votes=1007；license=Proprietary；variance=76.16299389579348 |
| 12 | Claude Sonnet 5.5 (xHigh) | anthropic | 1525.4932 | votes=1160；license=Proprietary；variance=74.07521387225644 |
| 13 | Claude Fable 5.1 (Max) | anthropic | 1524.767 | votes=1484；license=Proprietary；variance=52.32767190731705 |
| 14 | GPT-5.5 | openai | 1523.6296 | votes=6550；license=Proprietary；variance=13.641549454544188 |
| 15 | Muse Wonder (Max) | meta | 1522.299 | votes=1060；license=Proprietary；variance=77.17783464230229 |
| 16 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1521.5666 | votes=1376；license=MIT；variance=64.5409174803056 |
| 17 | Kimi K3 (Max) | moonshot | 1519.876 | votes=3237；license=Kimi K3 license；variance=22.614365828141743 |
| 18 | Claude Opus 4.7 | anthropic | 1519.7417 | votes=5998；license=Proprietary；variance=16.74389532206776 |
| 19 | Claude Opus 4.7 (High) | anthropic | 1518.9719 | votes=5856；license=Proprietary；variance=16.448336316562223 |
| 20 | GPT-5.6 Terra (xHigh) | openai | 1516.7796 | votes=5037；license=Proprietary；variance=15.597105918554444 |
| 21 | GLM-5.3 (Max) | zai | 1515.924 | votes=2536；license=MIT；variance=30.984651726575574 |
| 22 | GPT-6 Astra (Max) | openai | 1515.3907 | votes=1432；license=Proprietary；variance=56.47838357825421 |
| 23 | Claude Opus 4.8 (High) | anthropic | 1515.3665 | votes=6189；license=Proprietary；variance=14.76707704609436 |
| 24 | Gemini 3.8 Flash (High) | google | 1512.0467 | votes=6172；license=Proprietary；variance=16.672575421626128 |
| 25 | Gemini 3.7 Flash (High) | google | 1511.9883 | votes=3509；license=Proprietary；variance=25.078975484013867 |
| 26 | GLM-5.3-Flash | zai | 1511.5972 | votes=4548；license=MIT；variance=22.50990228201341 |
| 27 | Muse Spark 1.3 (Max) | meta | 1510.9474 | votes=2390；license=Proprietary；variance=33.89231262561884 |
| 28 | MiMo-V2.5-Pro | xiaomi | 1510.6287 | votes=6516；license=MIT；variance=14.340726182269387 |
| 29 | GPT-5.4 | openai | 1509.6812 | votes=5481；license=Proprietary；variance=17.7424407095529 |
| 30 | Claude Sonnet 4.6 | anthropic | 1508.4825 | votes=5965；license=Proprietary；variance=17.194432610966796 |

---

### LMArena 文本·事实性·去并列(Exclude Ties)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=exclude_ties, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 187 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1546.284 | votes=3451；license=Proprietary；variance=29.255138617926047 |
| 2 | Claude Opus 5.5 (High) | anthropic | 1521.6921 | votes=11119；license=Proprietary；variance=11.37286625205997 |
| 3 | Gemini 4 Argon (High) | google | 1516.8574 | votes=13969；license=Proprietary；variance=9.434369914784778 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1516.1459 | votes=14871；license=Proprietary；variance=9.094238296717451 |
| 5 | Muse Wonder (Max) | meta | 1510.0457 | votes=8312；license=Proprietary；variance=13.150135381145851 |
| 6 | Claude Opus 4.6 (High) | anthropic | 1505.6678 | votes=64981；license=Proprietary；variance=2.8244611730877627 |
| 7 | Claude Opus 5 (Max) | anthropic | 1501.1975 | votes=27734；license=Proprietary；variance=5.4242205638610335 |
| 8 | Claude Opus 4.6 | anthropic | 1500.7373 | votes=68443；license=Proprietary；variance=2.7269389077518182 |
| 9 | MiMo-V2.6-Pro | xiaomi | 1497.4782 | votes=3071；license=MIT；variance=29.054778989117256 |
| 10 | Gemini 3 Pro | google | 1494.0736 | votes=29390；license=Proprietary；variance=5.610886458244233 |
| 11 | Claude Fable 5 (High) | anthropic | 1491.4602 | votes=35210；license=Proprietary；variance=4.264529074627621 |
| 12 | GPT-5.5 (High) | openai | 1491.2123 | votes=52588；license=Proprietary；variance=3.23929864449524 |
| 13 | GPT-5.4 (High) | openai | 1490.4457 | votes=49488；license=Proprietary；variance=3.5387733229875034 |
| 14 | Muse Spark 1.3 (Max) | meta | 1490.2096 | votes=19040；license=Proprietary；variance=7.615865665994008 |
| 15 | Muse Spark 1.2 (xHigh) | meta | 1489.4962 | votes=10766；license=Proprietary；variance=10.95938128983701 |
| 16 | Qwen3.7-Max-Preview | alibaba | 1488.2699 | votes=3014；license=Proprietary；variance=32.934728425169936 |
| 17 | Claude Opus 5 (High) | anthropic | 1487.7349 | votes=57331；license=Proprietary；variance=3.0827529442408523 |
| 18 | GPT-5.5 | openai | 1487.3181 | votes=54023；license=Proprietary；variance=3.213353414271094 |
| 19 | Claude Opus 4.7 (High) | anthropic | 1486.7319 | votes=49471；license=Proprietary；variance=3.575326174393178 |
| 20 | Gemini 3.5 Flash (High) | google | 1486.4257 | votes=36681；license=Proprietary；variance=4.4941149621705625 |
| 21 | Qwen3.5-Max-Preview | alibaba | 1485.7077 | votes=16481；license=Proprietary；variance=8.413332899970795 |
| 22 | Claude Opus 4.7 | anthropic | 1484.5556 | votes=50519；license=Proprietary；variance=3.7213779570048073 |
| 23 | Gemini 3.7 Flash (High) | google | 1484.3095 | votes=25776；license=Proprietary；variance=5.74892860903016 |
| 24 | Gemini 3.8 Flash (High) | google | 1482.355 | votes=44646；license=Proprietary；variance=4.694780312175727 |
| 25 | Qwen3.8-Max | alibaba | 1481.9539 | votes=26692；license=Proprietary；variance=5.8076243172412205 |
| 26 | GPT-5.6 Sol (xHigh) | openai | 1480.6181 | votes=33978；license=Proprietary；variance=4.292767226816738 |
| 27 | Gemini 3.6 Flash (High) | google | 1479.5888 | votes=26976；license=Proprietary；variance=5.270802562526685 |
| 28 | Gemini 3.1 Pro Preview | google | 1479.2838 | votes=100804；license=Proprietary；variance=2.053629296140266 |
| 29 | Claude Sonnet 5.5 (xHigh) | anthropic | 1479.0487 | votes=9934；license=Proprietary；variance=11.585297586004268 |
| 30 | Kimi K3 (Max) | moonshot | 1478.2907 | votes=30213；license=Kimi K3 license；variance=4.638952659801356 |

---

### LMArena 文本·事实性·非英语(Non-English)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=non_english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 186 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1512.5638 | votes=2908；license=Proprietary；variance=26.991920082552994 |
| 2 | Claude Opus 5.5 (High) | anthropic | 1492.076 | votes=9290；license=Proprietary；variance=10.502361357214745 |
| 3 | Gemini 4 Argon (High) | google | 1490.5701 | votes=11333；license=Proprietary；variance=9.444858079197735 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1489.793 | votes=12034；license=Proprietary；variance=8.599173525069224 |
| 5 | Muse Wonder (Max) | meta | 1483.765 | votes=6868；license=Proprietary；variance=12.77776095348811 |
| 6 | Claude Opus 5 (Max) | anthropic | 1479.2824 | votes=22045；license=Proprietary；variance=5.602707037506971 |
| 7 | GPT-5.5 (High) | openai | 1478.896 | votes=37710；license=Proprietary；variance=3.3647861831057417 |
| 8 | Claude Opus 4.6 (High) | anthropic | 1478.4859 | votes=47920；license=Proprietary；variance=2.8222096401789063 |
| 9 | Qwen3.7-Max-Preview | alibaba | 1475.4265 | votes=2043；license=Proprietary；variance=37.40964603828509 |
| 10 | GPT-5.4 (High) | openai | 1475.3427 | votes=35310；license=Proprietary；variance=3.7056759745727224 |
| 11 | Claude Opus 4.6 | anthropic | 1474.5593 | votes=50128；license=Proprietary；variance=2.7431233626672915 |
| 12 | Gemini 3 Pro | google | 1474.0175 | votes=24317；license=Proprietary；variance=4.882220436232406 |
| 13 | Claude Fable 5 (High) | anthropic | 1471.614 | votes=26904；license=Proprietary；variance=4.31199291268448 |
| 14 | GPT-5.5 | openai | 1471.5598 | votes=38634；license=Proprietary；variance=3.3951290540473216 |
| 15 | Gemini 3.5 Flash (High) | google | 1468.5059 | votes=27911；license=Proprietary；variance=4.376778157343423 |
| 16 | Gemini 3.7 Flash (High) | google | 1467.923 | votes=20751；license=Proprietary；variance=5.910814721017165 |
| 17 | Claude Opus 5 (High) | anthropic | 1467.6578 | votes=45217；license=Proprietary；variance=3.43129847300587 |
| 18 | Muse Spark 1.3 (Max) | meta | 1467.5018 | votes=15757；license=Proprietary；variance=7.429132692200338 |
| 19 | GPT-5.6 Sol (xHigh) | openai | 1467.4628 | votes=27105；license=Proprietary；variance=4.302052218850154 |
| 20 | Claude Opus 4.7 (High) | anthropic | 1467.323 | votes=34826；license=Proprietary；variance=3.854570642653616 |
| 21 | Qwen3.5-Max-Preview | alibaba | 1466.3312 | votes=12348；license=Proprietary；variance=8.011710640469765 |
| 22 | Claude Opus 4.7 | anthropic | 1465.9074 | votes=35569；license=Proprietary；variance=3.977902807802499 |
| 23 | MiMo-V2.6-Pro | xiaomi | 1465.7668 | votes=2649；license=MIT；variance=24.9638211070675 |
| 24 | Gemini 3.8 Flash (High) | google | 1465.7574 | votes=36533；license=Proprietary；variance=5.0293355234525805 |
| 25 | Muse Spark 1.2 (xHigh) | meta | 1464.9789 | votes=8842；license=Proprietary；variance=10.691760198946028 |
| 26 | GPT-5.4 | openai | 1464.9244 | votes=36829；license=Proprietary；variance=3.6371271195024932 |
| 27 | Gemini 3.1 Pro Preview | google | 1463.093 | votes=75451；license=Proprietary；variance=2.152214322501461 |
| 28 | Gemini 3.6 Flash (High) | google | 1461.7369 | votes=20945；license=Proprietary；variance=5.384166052663882 |
| 29 | GPT-6 Luna (Max) | openai | 1460.5298 | votes=67061；license=Proprietary；variance=3.8009500971832013 |
| 30 | Gemini 3.5 Flash (Medium) | google | 1458.587 | votes=27241；license=Proprietary；variance=4.518729670788789 |

---

### LMArena 文本·事实性·法语(French)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=french, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 93 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 4.6 (High) | anthropic | 1529.5054 | votes=2222；license=Proprietary；variance=41.88998456483408 |
| 2 | Claude Opus 5 (High) | anthropic | 1524.4816 | votes=1904；license=Proprietary；variance=47.963435131105456 |
| 3 | GPT-5.4 (High) | openai | 1521.3717 | votes=1950；license=Proprietary；variance=42.96669133964419 |
| 4 | GPT-5.5 (High) | openai | 1514.6856 | votes=2092；license=Proprietary；variance=34.85566888978833 |
| 5 | Claude Fable 5 (High) | anthropic | 1513.6802 | votes=1349；license=Proprietary；variance=62.42086464681824 |
| 6 | Claude Opus 4.7 (High) | anthropic | 1513.081 | votes=1930；license=Proprietary；variance=41.76139955510002 |
| 7 | Qwen3.8-Max | alibaba | 1511.852 | votes=1018；license=Proprietary；variance=79.3189149177083 |
| 8 | Gemini 3.6 Flash (High) | google | 1511.8189 | votes=949；license=Proprietary；variance=82.25688383681361 |
| 9 | Gemini 3.7 Flash (High) | google | 1511.6055 | votes=839；license=Proprietary；variance=115.19055846432632 |
| 10 | GPT-5.5 | openai | 1510.7616 | votes=2122；license=Proprietary；variance=35.569460584685665 |
| 11 | GLM-5.3 (Max) | zai | 1507.8465 | votes=785；license=MIT；variance=121.57025635106244 |
| 12 | Claude Opus 4.6 | anthropic | 1506.6133 | votes=2401；license=Proprietary；variance=35.54768334578181 |
| 13 | Gemini 3.5 Flash (High) | google | 1506.5489 | votes=1276；license=Proprietary；variance=65.36130053400535 |
| 14 | GPT-5.4 | openai | 1506.1146 | votes=1916；license=Proprietary；variance=40.93016638075886 |
| 15 | Claude Opus 4.8 (High) | anthropic | 1502.062 | votes=1861；license=Proprietary；variance=47.8887188704906 |
| 16 | GPT-5.6 Terra (xHigh) | openai | 1501.8309 | votes=1304；license=Proprietary；variance=62.892060792770486 |
| 17 | Claude Opus 4.8 | anthropic | 1501.6668 | votes=1911；license=Proprietary；variance=45.074451112750616 |
| 18 | Claude Opus 4.7 | anthropic | 1501.1415 | votes=1940；license=Proprietary；variance=39.61149529035722 |
| 19 | MiMo-V2.5-Pro | xiaomi | 1499.8326 | votes=2381；license=MIT；variance=34.568565494146206 |
| 20 | Gemini 3.1 Pro Preview | google | 1499.0062 | votes=3563；license=Proprietary；variance=23.628684209737358 |
| 21 | Claude Opus 5 (Max) | anthropic | 1498.4349 | votes=959；license=Proprietary；variance=87.67737352108158 |
| 22 | GPT-5.6 Luna (xHigh) | openai | 1497.986 | votes=1142；license=Proprietary；variance=70.84476486288203 |
| 23 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1496.8315 | votes=575；license=Proprietary；variance=151.65111227965468 |
| 24 | GLM-5.3-Flash | zai | 1495.9839 | votes=1318；license=MIT；variance=69.44823171435226 |
| 25 | Kimi K3 (Max) | moonshot | 1495.6369 | votes=1209；license=Kimi K3 license；variance=71.24595982011229 |
| 26 | GPT-5.6 Sol (xHigh) | openai | 1493.8483 | votes=1227；license=Proprietary；variance=65.1820396079282 |
| 27 | Grok 4.20 Beta (Reasoning, 0309) | xai | 1492.5268 | votes=1756；license=Proprietary；variance=52.935726009326146 |
| 28 | Kimi K2.6 | moonshot | 1489.64 | votes=1282；license=Modified MIT；variance=60.63804623574154 |
| 29 | DeepSeek-V4-Pro | deepseek | 1489.4187 | votes=1864；license=MIT；variance=47.441431200765166 |
| 30 | Gemini 3.8 Flash (High) | google | 1488.4786 | votes=1487；license=Proprietary；variance=67.37126887600792 |

---

### LMArena 文本·事实性·德语(German)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=german, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 56 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 3 Pro | google | 1476.5672 | votes=393；license=Proprietary；variance=205.82806412147724 |
| 2 | GPT-5.5 | openai | 1472.7759 | votes=636；license=Proprietary；variance=97.68013640656723 |
| 3 | Claude Opus 4.6 (High) | anthropic | 1472.683 | votes=746；license=Proprietary；variance=120.67478620126718 |
| 4 | GPT-5.4 (High) | openai | 1466.7352 | votes=653；license=Proprietary；variance=105.79555517693068 |
| 5 | GPT-5.5 (High) | openai | 1464.3733 | votes=589；license=Proprietary；variance=97.0549194943767 |
| 6 | GPT-5.6 Sol (xHigh) | openai | 1464.0568 | votes=277；license=Proprietary；variance=201.88633417413055 |
| 7 | Claude Opus 4.7 (High) | anthropic | 1461.4856 | votes=597；license=Proprietary；variance=139.29522723668123 |
| 8 | Claude Opus 5 (High) | anthropic | 1461.1089 | votes=459；license=Proprietary；variance=181.61596665874845 |
| 9 | Claude Opus 4.7 | anthropic | 1455.5304 | votes=611；license=Proprietary；variance=121.78722749210236 |
| 10 | Claude Opus 4.6 | anthropic | 1452.9225 | votes=779；license=Proprietary；variance=89.17982964308696 |
| 11 | Gemini 3.1 Pro Preview | google | 1452.0975 | votes=1197；license=Proprietary；variance=66.97168221310376 |
| 12 | Claude Sonnet 5 (High) | anthropic | 1447.5963 | votes=404；license=Proprietary；variance=191.8504962106573 |
| 13 | Gemini 2.5 Pro | google | 1447.3631 | votes=585；license=Proprietary；variance=141.33727921107086 |
| 14 | Claude Opus 4.8 (High) | anthropic | 1445.3631 | votes=543；license=Proprietary；variance=136.44022767466134 |
| 15 | Gemini 3 Flash (Minimal) | google | 1443.4238 | votes=899；license=Proprietary；variance=85.3150213254502 |
| 16 | DeepSeek-V4-Pro | deepseek | 1439.3253 | votes=564；license=MIT；variance=131.98104524878886 |
| 17 | Inkling | thinky | 1436.967 | votes=314；license=Apache 2.0；variance=162.0588020495969 |
| 18 | Grok 4.20 Multi-Agent Beta (0309) | xai | 1435.7538 | votes=639；license=Proprietary；variance=117.16599480225412 |
| 19 | Claude Opus 4.8 | anthropic | 1435.231 | votes=578；license=Proprietary；variance=123.32001620004894 |
| 20 | MiMo-V2.5-Pro | xiaomi | 1426.8026 | votes=699；license=MIT；variance=123.44598462901271 |
| 21 | Kimi K3 (Max) | moonshot | 1426.684 | votes=317；license=Kimi K3 license；variance=254.2236017322583 |
| 22 | GPT-5.4 | openai | 1423.8391 | votes=628；license=Proprietary；variance=112.49445653581115 |
| 23 | Claude Opus 4.5 (20251101) | anthropic | 1423.1489 | votes=608；license=Proprietary；variance=108.26493846999968 |
| 24 | Grok 4.1 | xai | 1422.9209 | votes=718；license=Proprietary；variance=139.1831401505279 |
| 25 | GLM-5.1 | zai | 1422.1005 | votes=504；license=MIT；variance=156.93869701746493 |
| 26 | GPT-5.2 | openai | 1421.2223 | votes=726；license=Proprietary；variance=116.76925915410155 |
| 27 | GLM-5.3-Flash | zai | 1419.736 | votes=280；license=MIT；variance=320.4441445631608 |
| 28 | GPT-5.1 (High) | openai | 1419.415 | votes=381；license=Proprietary；variance=242.11485574244608 |
| 29 | Qwen3.5-397B-A17B | alibaba | 1415.3149 | votes=778；license=Apache 2.0；variance=101.8279932142475 |
| 30 | Qwen3-235B-A22B-Instruct (2507) | alibaba | 1414.3604 | votes=605；license=Apache 2.0；variance=116.48732748008291 |

---

### LMArena 文本·事实性·日语(Japanese)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=japanese, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 51 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5 (High) | anthropic | 1519.0968 | votes=578；license=Proprietary；variance=134.97331243560933 |
| 2 | Gemini 3.8 Flash (High) | google | 1513.6502 | votes=399；license=Proprietary；variance=184.9960846121315 |
| 3 | GPT-5.5 (High) | openai | 1506.4842 | votes=596；license=Proprietary；variance=104.4985037324286 |
| 4 | Kimi K3 (Max) | moonshot | 1491.3494 | votes=379；license=Kimi K3 license；variance=170.6076057748487 |
| 5 | GPT-5.5 | openai | 1489.5543 | votes=550；license=Proprietary；variance=104.03621564865097 |
| 6 | Claude Fable 5 (High) | anthropic | 1484.5284 | votes=413；license=Proprietary；variance=155.5297782956118 |
| 7 | Gemini 3.1 Pro Preview | google | 1483.966 | votes=954；license=Proprietary；variance=66.90171029900911 |
| 8 | GPT-5.4 (High) | openai | 1482.6483 | votes=475；license=Proprietary；variance=119.50477951063542 |
| 9 | Claude Opus 4.6 (High) | anthropic | 1478.165 | votes=632；license=Proprietary；variance=97.45908380328487 |
| 10 | Claude Opus 4.7 (High) | anthropic | 1476.6382 | votes=500；license=Proprietary；variance=120.0517825897994 |
| 11 | Claude Opus 4.6 | anthropic | 1473.9038 | votes=642；license=Proprietary；variance=89.34576843670295 |
| 12 | Claude Opus 4.7 | anthropic | 1466.7758 | votes=568；license=Proprietary；variance=113.54300835645512 |
| 13 | GPT-5.4 | openai | 1466.7277 | votes=467；license=Proprietary；variance=124.44658247946651 |
| 14 | Gemini 3.5 Flash (Medium) | google | 1460.3362 | votes=391；license=Proprietary；variance=172.10607116093442 |
| 15 | GLM-5.3-Flash | zai | 1459.4064 | votes=338；license=MIT；variance=235.65451349769813 |
| 16 | DeepSeek-V4-Pro | deepseek | 1459.1824 | votes=531；license=MIT；variance=109.9068334519926 |
| 17 | GPT-5.6 Terra (xHigh) | openai | 1458.9298 | votes=418；license=Proprietary；variance=163.08455664829495 |
| 18 | Claude Opus 4.8 | anthropic | 1458.1241 | votes=546；license=Proprietary；variance=103.41569479654655 |
| 19 | Claude Sonnet 4.6 | anthropic | 1456.5297 | votes=558；license=Proprietary；variance=121.94735773434205 |
| 20 | GLM-5.2 (Max) | zai | 1450.3004 | votes=515；license=MIT；variance=111.30045334215252 |
| 21 | Muse Spark 1.1 | meta | 1446.2329 | votes=440；license=Proprietary；variance=154.13497149786048 |
| 22 | GLM-5.1 | zai | 1442.4636 | votes=548；license=MIT；variance=111.17595044297664 |
| 23 | Claude Sonnet 5 (High) | anthropic | 1441.0635 | votes=467；license=Proprietary；variance=143.33279062221052 |
| 24 | Kimi K2.6 | moonshot | 1440.7919 | votes=383；license=Modified MIT；variance=141.08747566177647 |
| 25 | Claude Opus 4.8 (High) | anthropic | 1439.6811 | votes=561；license=Proprietary；variance=107.11386146413129 |
| 26 | Qwen3.5-397B-A17B | alibaba | 1434.4442 | votes=656；license=Apache 2.0；variance=92.71406935576381 |
| 27 | DeepSeek-V4-Pro Preview (High) | deepseek | 1431.5707 | votes=506；license=MIT；variance=105.61257251147886 |
| 28 | Grok 4.20 Multi-Agent Beta (0309) | xai | 1428.2152 | votes=442；license=Proprietary；variance=131.34105829082895 |
| 29 | Grok 4.20 Beta (Reasoning, 0309) | xai | 1426.981 | votes=502；license=Proprietary；variance=127.72298112202272 |
| 30 | Gemini 3 Flash (Minimal) | google | 1424.2481 | votes=503；license=Proprietary；variance=150.88469219528682 |

---

### LMArena 文本·事实性·韩语(Korean)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=korean, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 60 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5 (Max) | anthropic | 1516.8208 | votes=363；license=Proprietary；variance=274.6035240695533 |
| 2 | Gemini 3.8 Flash (High) | google | 1495.8542 | votes=446；license=Proprietary；variance=203.31977259064072 |
| 3 | Claude Opus 5 (High) | anthropic | 1485.7018 | votes=733；license=Proprietary；variance=73.62440964786413 |
| 4 | Claude Fable 5 (High) | anthropic | 1475.5108 | votes=525；license=Proprietary；variance=154.94721783369704 |
| 5 | GPT-5.5 (High) | openai | 1463.0353 | votes=739；license=Proprietary；variance=86.95923526171391 |
| 6 | Claude Opus 4.7 | anthropic | 1461.9214 | votes=715；license=Proprietary；variance=122.71071561705462 |
| 7 | Claude Opus 4.6 | anthropic | 1461.5614 | votes=984；license=Proprietary；variance=75.68681412572752 |
| 8 | Gemini 3.1 Pro Preview | google | 1457.1094 | votes=1404；license=Proprietary；variance=58.4660090484442 |
| 9 | GPT-5.6 Sol (xHigh) | openai | 1454.7528 | votes=446；license=Proprietary；variance=149.1974951845273 |
| 10 | GPT-5.5 | openai | 1453.6412 | votes=749；license=Proprietary；variance=105.55446637839601 |
| 11 | Gemini 3 Pro | google | 1452.1853 | votes=340；license=Proprietary；variance=229.7605888542739 |
| 12 | Claude Opus 4.6 (High) | anthropic | 1450.0603 | votes=868；license=Proprietary；variance=103.21377830837419 |
| 13 | Gemini 3.5 Flash (Medium) | google | 1444.2527 | votes=499；license=Proprietary；variance=142.49708339774122 |
| 14 | DeepSeek-V4-Pro Preview (High) | deepseek | 1440.7735 | votes=631；license=MIT；variance=113.20940009820787 |
| 15 | GPT-5.4 | openai | 1440.2412 | votes=727；license=Proprietary；variance=83.33952743234393 |
| 16 | Muse Spark 1.1 | meta | 1437.7208 | votes=464；license=Proprietary；variance=179.7995558442267 |
| 17 | GPT-5.6 Terra (xHigh) | openai | 1432.4088 | votes=492；license=Proprietary；variance=130.9307219707666 |
| 18 | Claude Opus 4.7 (High) | anthropic | 1431.1429 | votes=686；license=Proprietary；variance=131.1261136120644 |
| 19 | GLM-5.2 (Max) | zai | 1430.9802 | votes=596；license=MIT；variance=118.04665662462415 |
| 20 | Claude Opus 4.8 | anthropic | 1428.4723 | votes=645；license=Proprietary；variance=98.42647823156314 |
| 21 | Claude Sonnet 5 (High) | anthropic | 1426.434 | votes=518；license=Proprietary；variance=140.89513891622664 |
| 22 | Kimi K3 (Max) | moonshot | 1426.0381 | votes=435；license=Kimi K3 license；variance=141.4269357012071 |
| 23 | Gemini 3 Flash (Minimal) | google | 1421.7545 | votes=845；license=Proprietary；variance=82.4329623475648 |
| 24 | GLM-5.3-Flash | zai | 1419.7646 | votes=360；license=MIT；variance=226.3385544548164 |
| 25 | Kimi K2.5 (Thinking) | moonshot | 1417.7717 | votes=805；license=Modified MIT；variance=111.73093344717242 |
| 26 | Gemini 2.5 Pro | google | 1417.5908 | votes=568；license=Proprietary；variance=140.61179281951118 |
| 27 | MiMo-V2.5-Pro | xiaomi | 1416.933 | votes=840；license=MIT；variance=97.48998741966732 |
| 28 | DeepSeek-V4-Pro | deepseek | 1415.9612 | votes=698；license=MIT；variance=104.7850460978213 |
| 29 | Claude Opus 4.5 (20251101) | anthropic | 1414.6871 | votes=613；license=Proprietary；variance=138.2501452427123 |
| 30 | GLM-5.1 | zai | 1414.1937 | votes=744；license=MIT；variance=100.45137166898667 |

---

### LMArena 文本·事实性·波兰语(Polish)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=polish, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 70 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5 (Max) | anthropic | 1493.1952 | votes=264；license=Proprietary；variance=238.05694931370567 |
| 2 | Gemini 3 Pro | google | 1488.6149 | votes=868；license=Proprietary；variance=106.04501373787565 |
| 3 | Claude Opus 4.6 (High) | anthropic | 1482.522 | votes=1029；license=Proprietary；variance=84.29063733707336 |
| 4 | GPT-5.5 (High) | openai | 1479.1478 | votes=711；license=Proprietary；variance=112.76140405968917 |
| 5 | GPT-5.4 (High) | openai | 1477.3665 | votes=876；license=Proprietary；variance=87.97705042929132 |
| 6 | Gemini 3 Flash | google | 1476.4711 | votes=708；license=Proprietary；variance=125.58691074795468 |
| 7 | Gemini 3.1 Pro Preview | google | 1474.5215 | votes=1617；license=Proprietary；variance=45.041203126980754 |
| 8 | Claude Opus 5 (High) | anthropic | 1469.5295 | votes=524；license=Proprietary；variance=140.14063323788693 |
| 9 | Gemini 3.5 Flash (Medium) | google | 1468.3808 | votes=382；license=Proprietary；variance=185.60417811361205 |
| 10 | GPT-5.6 Sol (xHigh) | openai | 1467.5454 | votes=320；license=Proprietary；variance=268.5083788193431 |
| 11 | GPT-5.5 | openai | 1467.172 | votes=766；license=Proprietary；variance=90.06661455167355 |
| 12 | Claude Opus 4.7 | anthropic | 1467.0368 | votes=703；license=Proprietary；variance=113.21951609787372 |
| 13 | Claude Opus 4.6 | anthropic | 1465.0124 | votes=1073；license=Proprietary；variance=75.05023078478119 |
| 14 | Claude Opus 4.7 (High) | anthropic | 1464.145 | votes=766；license=Proprietary；variance=115.67416160095839 |
| 15 | GPT-5.4 | openai | 1457.6023 | votes=877；license=Proprietary；variance=95.06085591948994 |
| 16 | Claude Opus 4.8 (High) | anthropic | 1456.9743 | votes=643；license=Proprietary；variance=117.25606624177419 |
| 17 | Gemini 2.5 Pro | google | 1455.7156 | votes=1124；license=Proprietary；variance=80.89717584036619 |
| 18 | Gemini 3 Flash (Minimal) | google | 1455.4741 | votes=1273；license=Proprietary；variance=62.83244785355312 |
| 19 | Claude Opus 4.8 | anthropic | 1454.9506 | votes=671；license=Proprietary；variance=105.24947586500812 |
| 20 | MiMo-V2.5-Pro | xiaomi | 1454.7212 | votes=823；license=MIT；variance=99.51940550486106 |
| 21 | Gemini 3.8 Flash (High) | google | 1452.0975 | votes=324；license=Proprietary；variance=293.81484024471274 |
| 22 | Grok 4.5 | xai | 1451.2024 | votes=306；license=Proprietary；variance=237.04458830188315 |
| 23 | GPT-5.6 Terra (xHigh) | openai | 1447.8866 | votes=400；license=Proprietary；variance=182.94526362613772 |
| 24 | GPT-5.1 | openai | 1445.0193 | votes=891；license=Proprietary；variance=103.58820731566466 |
| 25 | ChatGPT-4o Latest (20250326) | openai | 1444.5652 | votes=804；license=Proprietary；variance=140.05516652827723 |
| 26 | GPT-5.2 | openai | 1441.1246 | votes=1075；license=Proprietary；variance=80.62995400234045 |
| 27 | Qwen3.5-397B-A17B | alibaba | 1440.2336 | votes=1035；license=Apache 2.0；variance=79.8448032048469 |
| 28 | Qwen3.7-Plus | alibaba | 1439.5963 | votes=494；license=Proprietary；variance=165.68731719378846 |
| 29 | Dola Seed 2.0 Pro | bytedance | 1438.9207 | votes=1092；license=Proprietary；variance=89.7989629781526 |
| 30 | GLM-5.1 | zai | 1438.8447 | votes=712；license=MIT；variance=119.03973333272783 |

---

### LMArena 文本·事实性·俄语(Russian)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=russian, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 141 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1528.1416 | votes=2345；license=Proprietary；variance=37.24055528606481 |
| 2 | Muse Wonder (Max) | meta | 1516.3116 | votes=1454；license=Proprietary；variance=59.660107522763866 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1515.3599 | votes=1878；license=Proprietary；variance=46.59073473803597 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1511.6314 | votes=2323；license=Proprietary；variance=38.689468830615354 |
| 5 | Claude Fable 5 (High) | anthropic | 1507.3471 | votes=4738；license=Proprietary；variance=16.674816433329784 |
| 6 | Gemini 3.8 Flash (High) | google | 1507.0391 | votes=7472；license=Proprietary；variance=14.231233999278661 |
| 7 | Gemini 3.7 Flash (High) | google | 1505.0683 | votes=4036；license=Proprietary；variance=21.812302482514724 |
| 8 | Claude Opus 5 (Max) | anthropic | 1504.0444 | votes=4078；license=Proprietary；variance=20.716800660969056 |
| 9 | Claude Opus 5 (High) | anthropic | 1500.3514 | votes=8319；license=Proprietary；variance=12.432693732761491 |
| 10 | GPT-5.4 (High) | openai | 1497.8562 | votes=5713；license=Proprietary；variance=15.458048056395835 |
| 11 | Gemini 3.5 Flash (High) | google | 1497.7566 | votes=4792；license=Proprietary；variance=17.540414844732254 |
| 12 | Claude Opus 4.6 | anthropic | 1497.7093 | votes=8183；license=Proprietary；variance=11.985771538642375 |
| 13 | Gemini 3.1 Pro Preview | google | 1496.1799 | votes=12940；license=Proprietary；variance=8.0974135814068 |
| 14 | Claude Opus 4.6 (High) | anthropic | 1495.1768 | votes=7880；license=Proprietary；variance=12.097292851112448 |
| 15 | Claude Opus 4.7 (High) | anthropic | 1494.283 | votes=5659；license=Proprietary；variance=15.830245245322361 |
| 16 | GPT-5.5 | openai | 1492.4252 | votes=6250；license=Proprietary；variance=13.422949640025141 |
| 17 | Muse Spark 1.3 (Max) | meta | 1492.2511 | votes=3178；license=Proprietary；variance=30.103770053718193 |
| 18 | Gemini 3 Pro | google | 1492.2503 | votes=2834；license=Proprietary；variance=29.919402021590077 |
| 19 | Qwen3.5-Max-Preview | alibaba | 1489.1183 | votes=1952；license=Proprietary；variance=46.85387388154194 |
| 20 | Claude Opus 4.7 | anthropic | 1489.0769 | votes=5863；license=Proprietary；variance=15.42041357699211 |
| 21 | GPT-5.6 Sol (xHigh) | openai | 1488.9778 | votes=4785；license=Proprietary；variance=16.732674988925243 |
| 22 | Gemini 3.5 Flash (Medium) | google | 1488.1522 | votes=4764；license=Proprietary；variance=17.848064061379393 |
| 23 | Gemini 3.6 Flash (High) | google | 1487.9546 | votes=3676；license=Proprietary；variance=22.4337796142768 |
| 24 | GPT-5.5 (High) | openai | 1486.6851 | votes=6166；license=Proprietary；variance=13.671846859443834 |
| 25 | Qwen3.8-Max | alibaba | 1486.401 | votes=4430；license=Proprietary；variance=19.620070310572007 |
| 26 | Kimi K3 (Max) | moonshot | 1485.5404 | votes=4791；license=Kimi K3 license；variance=17.00424842460162 |
| 27 | Claude Opus 4.8 (High) | anthropic | 1484.6405 | votes=6228；license=Proprietary；variance=14.335332520962977 |
| 28 | MiMo-V2.6-Pro | xiaomi | 1483.5289 | votes=603；license=MIT；variance=115.08054524117578 |
| 29 | GPT-6.1 Sol (Max) | openai | 1482.7054 | votes=1685；license=Proprietary；variance=48.00983501407783 |
| 30 | Muse Spark 1.2 (xHigh) | meta | 1482.1787 | votes=1801；license=Proprietary；variance=49.906444182394516 |

---

### LMArena 文本·事实性·西班牙语(Spanish)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=spanish, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 96 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 4.6 | anthropic | 1499.7481 | votes=2357；license=Proprietary；variance=36.91873418856704 |
| 2 | Claude Opus 5 (Max) | anthropic | 1489.5397 | votes=925；license=Proprietary；variance=89.52935779866762 |
| 3 | Claude Opus 4.6 (High) | anthropic | 1487.0983 | votes=2254；license=Proprietary；variance=34.37838292312041 |
| 4 | Claude Opus 4.7 (High) | anthropic | 1485.2515 | votes=1708；license=Proprietary；variance=48.88249800966696 |
| 5 | Gemini 4 Argon (High) | google | 1483.1544 | votes=477；license=Proprietary；variance=155.0947560483444 |
| 6 | Gemini 3 Pro | google | 1483.0886 | votes=775；license=Proprietary；variance=114.22013873975033 |
| 7 | GPT-5.5 (High) | openai | 1481.72 | votes=1597；license=Proprietary；variance=47.87504267687472 |
| 8 | Gemini 3.6 Flash (High) | google | 1481.3769 | votes=807；license=Proprietary；variance=112.03337457213925 |
| 9 | Claude Fable 5 (High) | anthropic | 1479.8288 | votes=1265；license=Proprietary；variance=60.753132378464336 |
| 10 | Claude Opus 5 (High) | anthropic | 1479.7127 | votes=1936；license=Proprietary；variance=36.70835140742014 |
| 11 | Gemini 3.8 Flash (High) | google | 1479.3412 | votes=1549；license=Proprietary；variance=56.330786630626115 |
| 12 | GLM-5.2 (Max) | zai | 1474.1313 | votes=1455；license=MIT；variance=54.27781227934448 |
| 13 | Gemini 3.5 Flash (Medium) | google | 1472.9692 | votes=1139；license=Proprietary；variance=69.19935373258379 |
| 14 | Gemini 3.5 Flash (High) | google | 1472.0082 | votes=1196；license=Proprietary；variance=64.80870489023442 |
| 15 | Qwen3.8-Max | alibaba | 1471.7932 | votes=918；license=Proprietary；variance=97.45208127050239 |
| 16 | Gemini 3.1 Pro Preview | google | 1471.7521 | votes=3394；license=Proprietary；variance=23.99109778734311 |
| 17 | Grok 4.5 | xai | 1471.3737 | votes=907；license=Proprietary；variance=98.57777159426941 |
| 18 | Claude Opus 4.8 (High) | anthropic | 1470.9897 | votes=1618；license=Proprietary；variance=47.01275810500614 |
| 19 | Gemini 2.5 Pro | google | 1470.7516 | votes=1285；license=Proprietary；variance=71.12213157115538 |
| 20 | Claude Opus 4.7 | anthropic | 1469.7084 | votes=1738；license=Proprietary；variance=47.76798411445203 |
| 21 | Gemini 3.7 Flash (High) | google | 1469.0507 | votes=869；license=Proprietary；variance=86.04696268079523 |
| 22 | GPT-5.6 Terra (xHigh) | openai | 1468.416 | votes=1254；license=Proprietary；variance=50.74549001754328 |
| 23 | Kimi K3 (Max) | moonshot | 1465.9604 | votes=1037；license=Kimi K3 license；variance=70.92588381609848 |
| 24 | MiMo-V2.5-Pro | xiaomi | 1465.5448 | votes=2037；license=MIT；variance=39.70257515880648 |
| 25 | GPT-5.4 | openai | 1465.4043 | votes=1643；license=Proprietary；variance=49.959141212689204 |
| 26 | GPT-5.6 Sol (xHigh) | openai | 1464.6389 | votes=1127；license=Proprietary；variance=63.29262430136222 |
| 27 | GPT-5.4 (High) | openai | 1462.7403 | votes=1646；license=Proprietary；variance=50.056945964871524 |
| 28 | GPT-5.6 Luna (xHigh) | openai | 1461.623 | votes=1013；license=Proprietary；variance=75.35685315902059 |
| 29 | Muse Spark 1.3 (Max) | meta | 1460.5931 | votes=668；license=Proprietary；variance=115.18756405738439 |
| 30 | GPT-6 Astra (Max) | openai | 1459.0235 | votes=444；license=Proprietary；variance=186.20946607908996 |

---

### LMArena 文本·事实性·行业·商业/管理/金融运营

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=industry_business_and_management_and_financial_operations, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 162 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1512.3365 | votes=2930；license=Proprietary；variance=28.02273215866143 |
| 2 | Muse Wonder (Max) | meta | 1504.3551 | votes=1792；license=Proprietary；variance=45.342376345168866 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1500.5341 | votes=2422；license=Proprietary；variance=35.66891396468187 |
| 4 | Claude Opus 4.6 (High) | anthropic | 1499.9049 | votes=14011；license=Proprietary；variance=7.75289279783728 |
| 5 | GPT-5.5 (High) | openai | 1499.8921 | votes=12308；license=Proprietary；variance=8.27690312031712 |
| 6 | GPT-5.4 (High) | openai | 1499.7957 | votes=11243；license=Proprietary；variance=9.115510139773077 |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1498.9856 | votes=3230；license=Proprietary；variance=25.318494420948834 |
| 8 | Claude Opus 5 (Max) | anthropic | 1498.151 | votes=6266；license=Proprietary；variance=15.505959483136426 |
| 9 | GPT-5.5 | openai | 1495.6139 | votes=12734；license=Proprietary；variance=8.254104985322227 |
| 10 | Claude Fable 5 (High) | anthropic | 1492.5072 | votes=8483；license=Proprietary；variance=10.554100875890459 |
| 11 | Claude Opus 4.6 | anthropic | 1492.3811 | votes=15055；license=Proprietary；variance=7.412594948595959 |
| 12 | Muse Spark 1.2 (xHigh) | meta | 1490.4196 | votes=2361；license=Proprietary；variance=37.543876508367816 |
| 13 | Claude Opus 4.7 (High) | anthropic | 1488.1941 | votes=11615；license=Proprietary；variance=9.402023744197106 |
| 14 | Muse Spark 1.3 (Max) | meta | 1487.1497 | votes=4263；license=Proprietary；variance=20.24137317704885 |
| 15 | Claude Opus 5 (High) | anthropic | 1486.872 | votes=13086；license=Proprietary；variance=8.579948316983812 |
| 16 | GPT-5.4 | openai | 1484.9656 | votes=11919；license=Proprietary；variance=8.90586444159454 |
| 17 | Claude Opus 4.7 | anthropic | 1484.3761 | votes=11840；license=Proprietary；variance=9.774167412781148 |
| 18 | Qwen3.5-Max-Preview | alibaba | 1483.5014 | votes=3475；license=Proprietary；variance=23.80272862713061 |
| 19 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1482.4835 | votes=2310；license=MIT；variance=30.994755882173315 |
| 20 | Qwen3.8-Max | alibaba | 1482.4691 | votes=6085；license=Proprietary；variance=15.738486703263327 |
| 21 | GPT-5.6 Sol (xHigh) | openai | 1481.9028 | votes=7714；license=Proprietary；variance=10.985811124146629 |
| 22 | Gemini 3.7 Flash (High) | google | 1481.2293 | votes=5808；license=Proprietary；variance=15.358309163335534 |
| 23 | Kimi K3 (Max) | moonshot | 1478.7596 | votes=7044；license=Kimi K3 license；variance=11.705762794786324 |
| 24 | Claude Opus 4.8 (High) | anthropic | 1478.5141 | votes=11934；license=Proprietary；variance=8.681580896056758 |
| 25 | Gemini 3.8 Flash (High) | google | 1478.4145 | votes=10124；license=Proprietary；variance=11.839657111404236 |
| 26 | Gemini 3.5 Flash (High) | google | 1478.0911 | votes=8781；license=Proprietary；variance=10.633026125174895 |
| 27 | MiMo-V2.6-Pro | xiaomi | 1476.9816 | votes=734；license=MIT；variance=86.38424159681838 |
| 28 | Gemini 3.6 Flash (High) | google | 1476.6545 | votes=6403；license=Proprietary；variance=13.332472292108962 |
| 29 | GPT-5.6 Terra (xHigh) | openai | 1475.8899 | votes=8640；license=Proprietary；variance=9.868746689953296 |
| 30 | Gemini 3 Pro | google | 1475.1244 | votes=4824；license=Proprietary；variance=21.6090546008521 |

---

### LMArena 文本·事实性·行业·娱乐/体育/传媒

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=industry_entertainment_and_sports_and_media, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 163 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1504.9805 | votes=1236；license=Proprietary；variance=65.46274892144693 |
| 2 | Gemini 4 Argon (High) | google | 1501.767 | votes=4951；license=Proprietary；variance=18.281236927031742 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1496.6438 | votes=4005；license=Proprietary；variance=22.12665038286637 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1489.2008 | votes=5026；license=Proprietary；variance=17.39094967163546 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1483.2205 | votes=17281；license=Proprietary；variance=6.173777900134587 |
| 6 | Muse Wonder (Max) | meta | 1479.675 | votes=2960；license=Proprietary；variance=27.33811849195247 |
| 7 | Claude Fable 5 (High) | anthropic | 1474.0681 | votes=12070；license=Proprietary；variance=7.353460233090277 |
| 8 | Claude Opus 4.6 | anthropic | 1469.0319 | votes=18181；license=Proprietary；variance=5.9245988660629125 |
| 9 | Claude Opus 5 (Max) | anthropic | 1468.8937 | votes=9786；license=Proprietary；variance=9.527109361778539 |
| 10 | Gemini 3.7 Flash (High) | google | 1465.1724 | votes=9126；license=Proprietary；variance=9.943038169382213 |
| 11 | Gemini 3.8 Flash (High) | google | 1464.4228 | votes=15926；license=Proprietary；variance=7.63616636184776 |
| 12 | Qwen3.8-Max | alibaba | 1464.33 | votes=9004；license=Proprietary；variance=9.728815742220107 |
| 13 | Claude Opus 4.7 (High) | anthropic | 1464.1478 | votes=14168；license=Proprietary；variance=7.577786445057874 |
| 14 | Gemini 3 Pro | google | 1463.1762 | votes=4872；license=Proprietary；variance=20.41703953635607 |
| 15 | Claude Opus 4.7 | anthropic | 1462.9629 | votes=14548；license=Proprietary；variance=7.6247251925577855 |
| 16 | Qwen3.5-Max-Preview | alibaba | 1462.7775 | votes=3347；license=Proprietary；variance=25.122937168041396 |
| 17 | Claude Opus 5 (High) | anthropic | 1462.7208 | votes=20030；license=Proprietary；variance=5.3557355038173675 |
| 18 | Gemini 3.5 Flash (High) | google | 1462.4593 | votes=11671；license=Proprietary；variance=8.049405381907919 |
| 19 | Muse Spark 1.3 (Max) | meta | 1460.7587 | votes=6589；license=Proprietary；variance=13.684845196947805 |
| 20 | GPT-5.6 Sol (xHigh) | openai | 1459.8054 | votes=11415；license=Proprietary；variance=7.941458969787519 |
| 21 | Gemini 3.1 Pro Preview | google | 1458.5834 | votes=29057；license=Proprietary；variance=4.138150060759168 |
| 22 | GPT-5.5 | openai | 1458.1305 | votes=16357；license=Proprietary；variance=6.225073856788389 |
| 23 | GPT-5.5 (High) | openai | 1456.5382 | votes=15839；license=Proprietary；variance=6.186482871469794 |
| 24 | MiMo-V2.6-Pro | xiaomi | 1456.369 | votes=970；license=MIT；variance=58.789274561052075 |
| 25 | Claude Sonnet 5.5 (xHigh) | anthropic | 1455.8861 | votes=3523；license=Proprietary；variance=23.137151794622767 |
| 26 | Gemini 3.6 Flash (High) | google | 1454.6427 | votes=9180；license=Proprietary；variance=9.411635574420854 |
| 27 | Gemini 3.5 Flash (Medium) | google | 1453.6837 | votes=11892；license=Proprietary；variance=7.850649235595189 |
| 28 | GPT-5.4 (High) | openai | 1452.6304 | votes=12659；license=Proprietary；variance=7.777521780660037 |
| 29 | Muse Spark | meta | 1450.6158 | votes=2181；license=Proprietary；variance=40.437814821159485 |
| 30 | Muse Spark 1.2 (xHigh) | meta | 1450.0614 | votes=3684；license=Proprietary；variance=22.14773556591053 |

---

### LMArena 文本·事实性·行业·法律与政府

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=industry_legal_and_government, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 129 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1525.2546 | votes=1287；license=Proprietary；variance=70.16617403513939 |
| 2 | Claude Opus 5 (High) | anthropic | 1521.9981 | votes=5539；license=Proprietary；variance=18.245340303445275 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1521.2801 | votes=1033；license=Proprietary；variance=102.26126614398054 |
| 4 | Claude Opus 5 (Max) | anthropic | 1521.0671 | votes=2753；license=Proprietary；variance=34.17960184620009 |
| 5 | GPT-5.5 (High) | openai | 1518.3326 | votes=4676；license=Proprietary；variance=19.408894400397898 |
| 6 | Claude Opus 4.6 (High) | anthropic | 1517.1489 | votes=5499；license=Proprietary；variance=19.230140970370133 |
| 7 | Claude Opus 4.6 | anthropic | 1513.1935 | votes=5721；license=Proprietary；variance=17.090359669549787 |
| 8 | Muse Spark 1.2 (xHigh) | meta | 1512.918 | votes=988；license=Proprietary；variance=105.0279876371955 |
| 9 | Claude Fable 5.1 (Max) | anthropic | 1512.353 | votes=1330；license=Proprietary；variance=69.72216668168382 |
| 10 | GPT-5.4 (High) | openai | 1510.6472 | votes=4234；license=Proprietary；variance=19.18140992123331 |
| 11 | Claude Opus 4.7 (High) | anthropic | 1508.4044 | votes=4373；license=Proprietary；variance=20.168188989337075 |
| 12 | Claude Fable 5 (High) | anthropic | 1508.37 | votes=3311；license=Proprietary；variance=26.25660658084376 |
| 13 | GPT-5.6 Sol (xHigh) | openai | 1505.6846 | votes=3259；license=Proprietary；variance=26.427072026549705 |
| 14 | Gemini 3 Pro | google | 1505.0505 | votes=1702；license=Proprietary；variance=56.63295856067557 |
| 15 | GPT-5.5 | openai | 1502.2411 | votes=4962；license=Proprietary；variance=16.683296524290967 |
| 16 | Kimi K3 (Max) | moonshot | 1502.0553 | votes=2700；license=Kimi K3 license；variance=27.465483762160265 |
| 17 | Gemini 3.5 Flash (High) | google | 1500.1021 | votes=3530；license=Proprietary；variance=25.209679628901593 |
| 18 | GPT-6 Astra (Max) | openai | 1498.2424 | votes=1230；license=Proprietary；variance=72.6862341676103 |
| 19 | Qwen3.5-Max-Preview | alibaba | 1498.1922 | votes=1309；license=Proprietary；variance=64.10896870655009 |
| 20 | GPT-5.4 | openai | 1497.7477 | votes=4329；license=Proprietary；variance=20.688931666344494 |
| 21 | Gemini 3.7 Flash (High) | google | 1497.4576 | votes=2526；license=Proprietary；variance=35.51262015263744 |
| 22 | Claude Sonnet 5.5 (xHigh) | anthropic | 1497.3122 | votes=911；license=Proprietary；variance=90.85957045977932 |
| 23 | Claude Opus 4.7 | anthropic | 1497.2909 | votes=4597；license=Proprietary；variance=22.78686347332336 |
| 24 | Muse Spark 1.3 (Max) | meta | 1496.4954 | votes=1844；license=Proprietary；variance=47.05261556807078 |
| 25 | Claude Opus 4.8 (High) | anthropic | 1494.6405 | votes=4700；license=Proprietary；variance=19.219643666769283 |
| 26 | Gemini 3.1 Pro Preview | google | 1494.4888 | votes=9190；license=Proprietary；variance=11.314148463557878 |
| 27 | GPT-5.6 Terra (xHigh) | openai | 1494.3572 | votes=3641；license=Proprietary；variance=22.642924641604264 |
| 28 | Claude Opus 4.8 | anthropic | 1492.9455 | votes=4754；license=Proprietary；variance=18.30765141542589 |
| 29 | Gemini 3.8 Flash (High) | google | 1491.9081 | votes=4492；license=Proprietary；variance=22.43093202327531 |
| 30 | Gemini 3.5 Flash (Medium) | google | 1491.7018 | votes=3349；license=Proprietary；variance=24.516779948300695 |

---

### LMArena 文本·事实性·行业·生命/物理/社会科学

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=industry_life_and_physical_and_social_science, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 153 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1532.1103 | votes=2723；license=Proprietary；variance=31.056708790099695 |
| 2 | Claude Opus 5.5 (High) | anthropic | 1530.4465 | votes=2234；license=Proprietary；variance=38.86855696937302 |
| 3 | Claude Opus 5 (Max) | anthropic | 1528.1243 | votes=5589；license=Proprietary；variance=16.00430535347817 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1526.721 | votes=2947；license=Proprietary；variance=28.57314782853906 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1520.9613 | votes=11666；license=Proprietary；variance=8.91110414843768 |
| 6 | Muse Wonder (Max) | meta | 1517.5294 | votes=1651；license=Proprietary；variance=46.967397049054895 |
| 7 | Claude Fable 5 (High) | anthropic | 1513.11 | votes=6914；license=Proprietary；variance=11.759924248772379 |
| 8 | Qwen3.5-Max-Preview | alibaba | 1512.2071 | votes=2846；license=Proprietary；variance=26.934616607595736 |
| 9 | Claude Opus 5 (High) | anthropic | 1511.8947 | votes=11787；license=Proprietary；variance=8.671452696478633 |
| 10 | Claude Opus 4.6 | anthropic | 1511.7963 | votes=12359；license=Proprietary；variance=8.656720752373639 |
| 11 | Qwen3.8-Max | alibaba | 1510.6896 | votes=5035；license=Proprietary；variance=16.333117485105795 |
| 12 | Gemini 3.7 Flash (High) | google | 1508.3832 | votes=5309；license=Proprietary；variance=17.445515718234297 |
| 13 | Kimi K3 (Max) | moonshot | 1507.2419 | votes=5770；license=Kimi K3 license；variance=13.50402369336734 |
| 14 | Gemini 3.8 Flash (High) | google | 1506.8083 | votes=9091；license=Proprietary；variance=12.205392150584412 |
| 15 | GPT-5.5 | openai | 1506.738 | votes=10490；license=Proprietary；variance=8.822026000295295 |
| 16 | GPT-5.5 (High) | openai | 1506.6142 | votes=10269；license=Proprietary；variance=9.404122232310236 |
| 17 | Claude Opus 4.7 (High) | anthropic | 1505.1707 | votes=9679；license=Proprietary；variance=10.563590882549187 |
| 18 | Gemini 3.5 Flash (High) | google | 1503.908 | votes=7388；license=Proprietary；variance=12.355818066933518 |
| 19 | Muse Spark 1.3 (Max) | meta | 1503.7716 | votes=3728；license=Proprietary；variance=23.122657988384034 |
| 20 | Claude Opus 4.7 | anthropic | 1499.8928 | votes=9833；license=Proprietary；variance=10.706734544315468 |
| 21 | Gemini 3 Pro | google | 1499.8897 | votes=4239；license=Proprietary；variance=22.929443367520374 |
| 22 | Muse Spark 1.2 (xHigh) | meta | 1499.4651 | votes=2086；license=Proprietary；variance=39.743057347666316 |
| 23 | GPT-5.4 (High) | openai | 1499.1449 | votes=8976；license=Proprietary；variance=9.970278669089717 |
| 24 | GLM-5.3 (Max) | zai | 1497.4349 | votes=4630；license=MIT；variance=18.34616921747637 |
| 25 | Claude Opus 4.8 (High) | anthropic | 1497.1098 | votes=9560；license=Proprietary；variance=9.828129572964022 |
| 26 | Gemini 3.5 Flash (Medium) | google | 1495.5781 | votes=7202；license=Proprietary；variance=11.605681215270218 |
| 27 | Gemini 3.1 Pro Preview | google | 1494.7948 | votes=19386；license=Proprietary；variance=5.6275400404180544 |
| 28 | Claude Sonnet 5.5 (xHigh) | anthropic | 1493.9399 | votes=2021；license=Proprietary；variance=39.5247728593628 |
| 29 | Gemini 3.6 Flash (High) | google | 1492.7765 | votes=5412；license=Proprietary；variance=15.084609848506156 |
| 30 | GLM-5.2 (Max) | zai | 1492.1975 | votes=8514；license=MIT；variance=10.000351418249917 |

---

### LMArena 文本·事实性·行业·数学

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=industry_mathematical, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 116 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5 (High) | anthropic | 1520.9879 | votes=3635；license=Proprietary；variance=21.716309766639906 |
| 2 | Gemini 4 Argon (High) | google | 1513.0679 | votes=891；license=Proprietary；variance=93.96453618170135 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1509.873 | votes=696；license=Proprietary；variance=124.21646480175478 |
| 4 | Claude Opus 5 (Max) | anthropic | 1508.6686 | votes=1743；license=Proprietary；variance=41.389755870231184 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1506.3906 | votes=3471；license=Proprietary；variance=24.21540829227378 |
| 6 | Claude Fable 5.1 (Max) | anthropic | 1502.0602 | votes=905；license=Proprietary；variance=83.29164442187093 |
| 7 | Claude Opus 4.6 | anthropic | 1499.9416 | votes=4021；license=Proprietary；variance=22.156663151582617 |
| 8 | GPT-5.4 (High) | openai | 1497.6912 | votes=2835；license=Proprietary；variance=27.732740811688615 |
| 9 | Claude Fable 5 (High) | anthropic | 1496.9414 | votes=2280；license=Proprietary；variance=33.85432197217805 |
| 10 | GPT-5.5 (High) | openai | 1492.7154 | votes=3296；license=Proprietary；variance=23.68511342950049 |
| 11 | GPT-5.6 Sol (xHigh) | openai | 1489.7246 | votes=2115；license=Proprietary；variance=33.43298896829124 |
| 12 | Gemini 3.8 Flash (High) | google | 1488.9413 | votes=2983；license=Proprietary；variance=32.894060675092284 |
| 13 | Kimi K3 (Max) | moonshot | 1488.7886 | votes=1796；license=Kimi K3 license；variance=43.24215862867208 |
| 14 | GPT-6 Astra (Max) | openai | 1488.7648 | votes=825；license=Proprietary；variance=97.2338034812612 |
| 15 | Claude Opus 4.7 (High) | anthropic | 1487.2137 | votes=2993；license=Proprietary；variance=29.58314339506262 |
| 16 | GPT-5.5 | openai | 1485.3973 | votes=3382；license=Proprietary；variance=24.543306344656358 |
| 17 | Claude Opus 4.8 (High) | anthropic | 1485.0321 | votes=3034；license=Proprietary；variance=26.240807734298755 |
| 18 | GPT-5.6 Terra (xHigh) | openai | 1483.907 | votes=2393；license=Proprietary；variance=31.745508449609247 |
| 19 | ERNIE 5.1 | baidu | 1483.6103 | votes=1712；license=Proprietary；variance=45.40700001096179 |
| 20 | Gemini 3.5 Flash (Medium) | google | 1482.5799 | votes=2282；license=Proprietary；variance=33.87348537287131 |
| 21 | Claude Opus 4.7 | anthropic | 1482.3912 | votes=3217；license=Proprietary；variance=26.73820085766229 |
| 22 | MiMo-V2.5-Pro | xiaomi | 1481.6102 | votes=3542；license=MIT；variance=21.58331416063738 |
| 23 | Grok 4.5 | xai | 1481.2136 | votes=1849；license=Proprietary；variance=45.049260255003865 |
| 24 | Muse Spark 1.3 (Max) | meta | 1480.8527 | votes=1214；license=Proprietary；variance=56.30478239650688 |
| 25 | Claude Opus 4.8 | anthropic | 1480.8352 | votes=3152；license=Proprietary；variance=26.521158568846964 |
| 26 | Gemini 3.7 Flash (High) | google | 1480.7343 | votes=1815；license=Proprietary；variance=40.16384177832179 |
| 27 | Gemini 3.6 Flash (High) | google | 1479.0116 | votes=1873；license=Proprietary；variance=37.41167208847096 |
| 28 | Claude Sonnet 5 (High) | anthropic | 1477.3816 | votes=2539；license=Proprietary；variance=29.02720312861784 |
| 29 | GLM-5.3-Flash | zai | 1476.632 | votes=2363；license=MIT；variance=34.75487234830916 |
| 30 | GLM-5.3 (Max) | zai | 1476.547 | votes=1344；license=MIT；variance=62.912420360940644 |

---

### LMArena 文本·事实性·行业·医疗健康

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=industry_medicine_and_healthcare, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 125 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1534.2246 | votes=1043；license=Proprietary；variance=84.15142315911618 |
| 2 | Claude Opus 5 (Max) | anthropic | 1525.8943 | votes=2417；license=Proprietary；variance=34.67491647195876 |
| 3 | Qwen3.5-Max-Preview | alibaba | 1525.2776 | votes=1208；license=Proprietary；variance=69.33875063394777 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1523.2707 | votes=1263；license=Proprietary；variance=64.70516847869905 |
| 5 | Claude Opus 5.5 (High) | anthropic | 1521.2727 | votes=822；license=Proprietary；variance=110.38066465052026 |
| 6 | Gemini 3 Pro | google | 1518.9836 | votes=1472；license=Proprietary；variance=59.50598369824217 |
| 7 | Claude Opus 4.6 (High) | anthropic | 1518.4414 | votes=4971；license=Proprietary；variance=18.669462195211352 |
| 8 | Claude Opus 5 (High) | anthropic | 1517.4439 | votes=4795；license=Proprietary；variance=17.329750538033235 |
| 9 | Qwen3.8-Max | alibaba | 1516.2129 | votes=2021；license=Proprietary；variance=40.30372385265685 |
| 10 | Claude Opus 4.7 | anthropic | 1514.7044 | votes=4122；license=Proprietary；variance=23.52205111587792 |
| 11 | Kimi K3 (Max) | moonshot | 1514.5142 | votes=2334；license=Kimi K3 license；variance=29.774324181473713 |
| 12 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1514.1107 | votes=836；license=MIT；variance=116.67514479797651 |
| 13 | Claude Opus 4.6 | anthropic | 1511.994 | votes=5249；license=Proprietary；variance=16.451028216552903 |
| 14 | Claude Opus 4.7 (High) | anthropic | 1510.5012 | votes=4037；license=Proprietary；variance=19.888597257342347 |
| 15 | Muse Spark 1.3 (Max) | meta | 1507.701 | votes=1470；license=Proprietary；variance=61.30275905803562 |
| 16 | Claude Fable 5 (High) | anthropic | 1505.7861 | votes=2827；license=Proprietary；variance=27.661450766517866 |
| 17 | Gemini 3.5 Flash (High) | google | 1505.0515 | votes=3070；license=Proprietary；variance=27.880641384182656 |
| 18 | Gemini 3.8 Flash (High) | google | 1504.5259 | votes=3587；license=Proprietary；variance=24.329947252860116 |
| 19 | GPT-5.5 (High) | openai | 1503.5828 | votes=4352；license=Proprietary；variance=17.827522776538665 |
| 20 | GLM-5.3 (Max) | zai | 1503.3923 | votes=1917；license=MIT；variance=41.11686568489681 |
| 21 | ERNIE 5.1 | baidu | 1502.319 | votes=2393；license=Proprietary；variance=36.772459467949695 |
| 22 | Gemini 2.5 Pro | google | 1502.2116 | votes=2618；license=Proprietary；variance=30.037629887956253 |
| 23 | Gemini 3.7 Flash (High) | google | 1501.9582 | votes=2133；license=Proprietary；variance=42.794911008115676 |
| 24 | GPT-5.4 (High) | openai | 1501.6279 | votes=3863；license=Proprietary；variance=20.1500704304775 |
| 25 | GPT-5.5 | openai | 1500.7353 | votes=4421；license=Proprietary；variance=18.404266818075513 |
| 26 | Claude Opus 4.8 (High) | anthropic | 1500.2619 | votes=4111；license=Proprietary；variance=20.808497062282367 |
| 27 | Gemini 3.5 Flash (Medium) | google | 1500.2174 | votes=2949；license=Proprietary；variance=26.526232191649658 |
| 28 | MiMo-V2.5-Pro | xiaomi | 1500.0658 | votes=4510；license=MIT；variance=18.102021270395344 |
| 29 | GPT-6.1 Sol (Max) | openai | 1499.4818 | votes=720；license=Proprietary；variance=102.67196382029542 |
| 30 | Gemini 3.1 Pro Preview | google | 1499.0017 | votes=8227；license=Proprietary；variance=11.011410645117033 |

---

### LMArena 文本·事实性·行业·软件与 IT 服务

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=industry_software_and_it_services, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 176 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1548.2291 | votes=1661；license=Proprietary；variance=45.24162212827751 |
| 2 | Claude Opus 5.5 (High) | anthropic | 1546.5413 | votes=5088；license=Proprietary；variance=17.08644464043133 |
| 3 | Gemini 4 Argon (High) | google | 1537.3721 | votes=6582；license=Proprietary；variance=13.858150184582346 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1533.4046 | votes=6548；license=Proprietary；variance=13.369115646372036 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1532.8895 | votes=31107；license=Proprietary；variance=4.121563062366674 |
| 6 | Claude Opus 4.6 | anthropic | 1532.877 | votes=33900；license=Proprietary；variance=3.8531585065669978 |
| 7 | Muse Wonder (Max) | meta | 1532.2014 | votes=4105；license=Proprietary；variance=20.65766215701498 |
| 8 | MiMo-V2.6-Pro | xiaomi | 1529.768 | votes=1688；license=MIT；variance=40.19408702392046 |
| 9 | Claude Opus 5 (Max) | anthropic | 1527.4487 | votes=13257；license=Proprietary；variance=7.637049824295814 |
| 10 | GPT-5.5 (High) | openai | 1522.5185 | votes=27070；license=Proprietary；variance=4.410068981729452 |
| 11 | Claude Fable 5 (High) | anthropic | 1520.6072 | votes=17228；license=Proprietary；variance=6.0442238168796525 |
| 12 | GPT-5.4 (High) | openai | 1519.5255 | votes=24632；license=Proprietary；variance=4.89440898148466 |
| 13 | Claude Opus 5 (High) | anthropic | 1519.4445 | votes=27962；license=Proprietary；variance=4.915104062594292 |
| 14 | Muse Spark 1.2 (xHigh) | meta | 1519.3943 | votes=5387；license=Proprietary；variance=15.29322651565683 |
| 15 | Claude Opus 4.7 (High) | anthropic | 1519.3909 | votes=25681；license=Proprietary；variance=5.136525222715525 |
| 16 | GPT-5.6 Sol (xHigh) | openai | 1518.3626 | votes=17325；license=Proprietary；variance=6.0663692504063285 |
| 17 | GPT-5.5 | openai | 1516.8229 | votes=27928；license=Proprietary；variance=4.348655195820095 |
| 18 | Claude Sonnet 5.5 (xHigh) | anthropic | 1516.7 | votes=4691；license=Proprietary；variance=18.115189199056108 |
| 19 | Muse Spark 1.3 (Max) | meta | 1516.3893 | votes=9607；license=Proprietary；variance=10.460161257306785 |
| 20 | Qwen3.7-Max-Preview | alibaba | 1515.722 | votes=1613；license=Proprietary；variance=49.88286890389115 |
| 21 | GPT-6 Astra (Max) | openai | 1514.8579 | votes=6485；license=Proprietary；variance=13.27722053819795 |
| 22 | GPT-6.1 Sol (Max) | openai | 1513.8653 | votes=4373；license=Proprietary；variance=18.45988621543958 |
| 23 | Claude Opus 4.7 | anthropic | 1513.3454 | votes=26027；license=Proprietary；variance=5.167052388028904 |
| 24 | Kimi K3 (Max) | moonshot | 1511.835 | votes=15409；license=Kimi K3 license；variance=6.324605166745739 |
| 25 | GPT-5.6 Terra (xHigh) | openai | 1511.4308 | votes=19261；license=Proprietary；variance=5.387742745095322 |
| 26 | GPT-5.4 | openai | 1510.8251 | votes=26087；license=Proprietary；variance=4.929647983457138 |
| 27 | GPT-6 Luna (Max) | openai | 1510.3742 | votes=38630；license=Proprietary；variance=5.598341342454434 |
| 28 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1509.8353 | votes=5493；license=MIT；variance=14.80074632253161 |
| 29 | Gemini 3.7 Flash (High) | google | 1509.7359 | votes=13152；license=Proprietary；variance=7.916385598190342 |
| 30 | Claude Opus 4.8 (High) | anthropic | 1509.2898 | votes=25106；license=Proprietary；variance=5.141083055565499 |

---

### LMArena 文本·事实性·行业·写作/文学/语言

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=industry_writing_and_literature_and_language, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 168 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1522.4082 | votes=1330；license=Proprietary；variance=59.09565454889052 |
| 2 | Gemini 4 Argon (High) | google | 1513.112 | votes=5433；license=Proprietary；variance=15.243977371100545 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1512.8469 | votes=4455；license=Proprietary；variance=19.72368905816778 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1500.6156 | votes=5746；license=Proprietary；variance=14.989897624877369 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1489.613 | votes=19786；license=Proprietary；variance=5.160018668855493 |
| 6 | Claude Fable 5 (High) | anthropic | 1489.5158 | votes=13027；license=Proprietary；variance=6.570961922670312 |
| 7 | Muse Wonder (Max) | meta | 1484.2685 | votes=3305；license=Proprietary；variance=23.28984793462806 |
| 8 | Claude Opus 5 (Max) | anthropic | 1483.7327 | votes=10650；license=Proprietary；variance=8.129930857308604 |
| 9 | Claude Opus 4.6 | anthropic | 1481.0578 | votes=20220；license=Proprietary；variance=5.0175223970602 |
| 10 | Claude Opus 4.7 (High) | anthropic | 1480.3081 | votes=15591；license=Proprietary；variance=6.651279460831417 |
| 11 | Gemini 3.5 Flash (High) | google | 1477.1458 | votes=12515；license=Proprietary；variance=7.678555662357326 |
| 12 | Gemini 3 Pro | google | 1476.3416 | votes=6120；license=Proprietary；variance=16.03895649395574 |
| 13 | Gemini 3.7 Flash (High) | google | 1474.667 | votes=9648；license=Proprietary；variance=8.814191558766069 |
| 14 | Gemini 3.8 Flash (High) | google | 1474.5766 | votes=17193；license=Proprietary；variance=6.48655413892273 |
| 15 | Claude Opus 5 (High) | anthropic | 1474.4809 | votes=21608；license=Proprietary；variance=4.748826798919489 |
| 16 | Claude Opus 4.7 | anthropic | 1472.117 | votes=15958；license=Proprietary；variance=6.346421754304156 |
| 17 | Qwen3.8-Max | alibaba | 1470.6213 | votes=9548；license=Proprietary；variance=8.859098615161589 |
| 18 | GPT-5.5 (High) | openai | 1470.4584 | votes=17354；license=Proprietary；variance=5.425339104415961 |
| 19 | Gemini 3.1 Pro Preview | google | 1470.3084 | votes=32081；license=Proprietary；variance=3.3599177749946407 |
| 20 | Claude Sonnet 5.5 (xHigh) | anthropic | 1469.6208 | votes=3862；license=Proprietary；variance=21.161249429741574 |
| 21 | GPT-5.5 | openai | 1469.269 | votes=17710；license=Proprietary；variance=5.3560185227443675 |
| 22 | Muse Spark 1.3 (Max) | meta | 1469.2301 | votes=7274；license=Proprietary；variance=11.581283453843163 |
| 23 | GPT-5.6 Sol (xHigh) | openai | 1468.9668 | votes=12279；license=Proprietary；variance=6.941662017569251 |
| 24 | Qwen3.5-Max-Preview | alibaba | 1468.0323 | votes=4065；license=Proprietary；variance=20.664265688029797 |
| 25 | Claude Opus 4.8 (High) | anthropic | 1466.3366 | votes=17073；license=Proprietary；variance=5.5635845920040135 |
| 26 | GPT-5.4 (High) | openai | 1464.1579 | votes=14687；license=Proprietary；variance=6.434841164786953 |
| 27 | Kimi K3 (Max) | moonshot | 1463.9764 | votes=10974；license=Kimi K3 license；variance=7.286237803479384 |
| 28 | Gemini 3.6 Flash (High) | google | 1463.6138 | votes=9756；license=Proprietary；variance=8.898397396292975 |
| 29 | Gemini 3.5 Flash (Medium) | google | 1463.1037 | votes=12693；license=Proprietary；variance=6.9947871491334 |
| 30 | Gemini 3 Flash | google | 1462.9654 | votes=4767；license=Proprietary；variance=18.374090361763788 |

---

### LMArena 文档处理·综合(Overall)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=document, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 46 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.1 (Max) | anthropic | 1515.5025 | votes=1476；license=Proprietary；variance=58.7574413825464 |
| 2 | Claude Opus 5 (High) | anthropic | 1508.2129 | votes=16659；license=Proprietary；variance=8.040161909567608 |
| 3 | Claude Opus 4.6 (High) | anthropic | 1506.9078 | votes=29695；license=Proprietary；variance=10.426117062588254 |
| 4 | Claude Opus 4.6 | anthropic | 1505.7287 | votes=47778；license=Proprietary；variance=6.97438196530687 |
| 5 | Claude Fable 5 (High) | anthropic | 1496.1414 | votes=12600；license=Proprietary；variance=11.31794365403218 |
| 6 | Claude Opus 4.7 (High) | anthropic | 1495.7325 | votes=23567；license=Proprietary；variance=10.647292518234938 |
| 7 | Claude Opus 4.7 | anthropic | 1494.9506 | votes=23830；license=Proprietary；variance=10.541673473867542 |
| 8 | GPT-5.5 (High) | openai | 1484.8258 | votes=27774；license=Proprietary；variance=7.282932046898107 |
| 9 | Claude Sonnet 4.6 | anthropic | 1481.6388 | votes=61511；license=Proprietary；variance=8.838279332032625 |
| 10 | GPT-5.5 | openai | 1481.4791 | votes=28182；license=Proprietary；variance=7.1775824130454255 |
| 11 | Gemini 3.8 Flash (High) | google | 1481.3432 | votes=7085；license=Proprietary；variance=16.10446740490723 |
| 12 | GPT-5.6 Sol (xHigh) | openai | 1479.5882 | votes=9782；license=Proprietary；variance=11.88871704784549 |
| 13 | Gemini 3.7 Flash (High) | google | 1476.2386 | votes=7830；license=Proprietary；variance=14.831750752767034 |
| 14 | Claude Opus 4.8 (High) | anthropic | 1474.6367 | votes=12180；license=Proprietary；variance=12.090030416609652 |
| 15 | GPT-5.4 | openai | 1472.9886 | votes=35425；license=Proprietary；variance=9.186389248992272 |
| 16 | Muse Spark 1.3 (Max) | meta | 1472.9493 | votes=7332；license=Proprietary；variance=15.426713628395772 |
| 17 | GPT-6 Astra (Max) | openai | 1470.4313 | votes=5842；license=Proprietary；variance=18.773240486616046 |
| 18 | GPT-5.6 Terra (xHigh) | openai | 1467.5763 | votes=11769；license=Proprietary；variance=10.490138502341136 |
| 19 | Claude Opus 4.5 (20251101) | anthropic | 1465.7938 | votes=8364；license=Proprietary；variance=27.092019618329182 |
| 20 | Claude Opus 4.8 | anthropic | 1464.6511 | votes=14938；license=Proprietary；variance=10.28858680662395 |
| 21 | Muse Spark 1.1 | meta | 1463.2535 | votes=9166；license=Proprietary；variance=12.83041600352102 |
| 22 | Gemini 3.5 Flash (High) | google | 1461.2265 | votes=4292；license=Proprietary；variance=21.61611535516338 |
| 23 | Gemini 3.5 Flash (Medium) | google | 1460.2494 | votes=6908；license=Proprietary；variance=15.587798091591988 |
| 24 | Claude Sonnet 5 (High) | anthropic | 1459.9698 | votes=11270；license=Proprietary；variance=11.019900077710592 |
| 25 | Gemini 3.6 Flash (High) | google | 1455.4214 | votes=3075；license=Proprietary；variance=29.301989696774424 |
| 26 | GPT-5.6 Luna (xHigh) | openai | 1453.5344 | votes=9023；license=Proprietary；variance=12.627158058843914 |
| 27 | Grok 4.5 | xai | 1451.5803 | votes=7589；license=Proprietary；variance=14.699167770120457 |
| 28 | Kimi K2.6 | moonshot | 1450.5967 | votes=11909；license=Modified MIT；variance=14.661111733767626 |
| 29 | Claude Sonnet 4.5 (20250929) | anthropic | 1449.4634 | votes=33166；license=Proprietary；variance=9.542667143526806 |
| 30 | Muse Spark | meta | 1443.4157 | votes=1130；license=Proprietary；variance=83.73030137534096 |

---

### LMArena 文档·风格控制·综合(Overall)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=document_style_control, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 46 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5 (High) | anthropic | 1499.4531 | votes=12600；license=Proprietary；variance=11.501716001927452 |
| 2 | Claude Fable 5.1 (Max) | anthropic | 1499.033 | votes=1476；license=Proprietary；variance=59.29225882220797 |
| 3 | Claude Opus 4.6 (High) | anthropic | 1496.2538 | votes=29695；license=Proprietary；variance=10.59546560588445 |
| 4 | Claude Opus 4.6 | anthropic | 1495.2906 | votes=47778；license=Proprietary；variance=7.1679245650901935 |
| 5 | Claude Opus 4.7 | anthropic | 1494.5522 | votes=23830；license=Proprietary；variance=10.527962312979344 |
| 6 | Claude Opus 4.7 (High) | anthropic | 1494.3886 | votes=23567；license=Proprietary；variance=10.805242814358062 |
| 7 | GPT-5.6 Sol (xHigh) | openai | 1485.9318 | votes=9782；license=Proprietary；variance=12.190506875372764 |
| 8 | Claude Opus 5 (High) | anthropic | 1485.728 | votes=16659；license=Proprietary；variance=8.365282445216764 |
| 9 | Claude Opus 4.8 (High) | anthropic | 1485.5175 | votes=12180；license=Proprietary；variance=12.216862121706159 |
| 10 | GPT-5.5 (High) | openai | 1481.9406 | votes=27774；license=Proprietary；variance=7.552535481954746 |
| 11 | GPT-5.5 | openai | 1479.7782 | votes=28182；license=Proprietary；variance=7.449271362758124 |
| 12 | Muse Spark 1.1 | meta | 1479.3493 | votes=9166；license=Proprietary；variance=13.214880770699283 |
| 13 | Claude Sonnet 4.6 | anthropic | 1477.8876 | votes=61511；license=Proprietary；variance=9.003305175467473 |
| 14 | GPT-6 Astra (Max) | openai | 1477.0481 | votes=5842；license=Proprietary；variance=18.95846243649517 |
| 15 | Claude Opus 4.8 | anthropic | 1475.6446 | votes=14938；license=Proprietary；variance=10.420434573602856 |
| 16 | Muse Spark 1.3 (Max) | meta | 1474.3887 | votes=7332；license=Proprietary；variance=15.73024581498907 |
| 17 | GPT-5.6 Terra (xHigh) | openai | 1474.0064 | votes=11769；license=Proprietary；variance=10.751991714688813 |
| 18 | GPT-5.4 | openai | 1471.3351 | votes=35425；license=Proprietary；variance=9.7303343485677 |
| 19 | Claude Sonnet 5 (High) | anthropic | 1469.295 | votes=11270；license=Proprietary；variance=11.131617490558165 |
| 20 | Gemini 3.8 Flash (High) | google | 1468.8328 | votes=7085；license=Proprietary；variance=16.460392337855158 |
| 21 | Gemini 3.7 Flash (High) | google | 1467.9238 | votes=7830；license=Proprietary；variance=15.12735126274538 |
| 22 | Claude Opus 4.5 (20251101) | anthropic | 1467.8277 | votes=8364；license=Proprietary；variance=26.98113938973302 |
| 23 | Muse Spark | meta | 1466.4238 | votes=1130；license=Proprietary；variance=84.12610746494701 |
| 24 | Grok 4.5 | xai | 1466.2105 | votes=7589；license=Proprietary；variance=15.111043625541098 |
| 25 | GPT-5.6 Luna (xHigh) | openai | 1459.7964 | votes=9023；license=Proprietary；variance=13.28373413000012 |
| 26 | GPT-5.5 Instant | openai | 1459.3822 | votes=8884；license=Proprietary；variance=18.3770390238297 |
| 27 | Gemini 3.1 Pro Preview | google | 1458.9351 | votes=52634；license=Proprietary；variance=7.0959380089568285 |
| 28 | Gemini 3.5 Flash (Medium) | google | 1458.3539 | votes=6908；license=Proprietary；variance=15.806500647203553 |
| 29 | Gemini 3.5 Flash (High) | google | 1454.6291 | votes=4292；license=Proprietary；variance=21.9424591549936 |
| 30 | Gemini 3.6 Flash (High) | google | 1453.5593 | votes=3075；license=Proprietary；variance=29.82433333221698 |

---

### LMArena 搜索/联网·综合(Overall)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=search, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 42 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.8-Max | alibaba | 1259.7196 | votes=1922；license=Proprietary；variance=48.53112733542876 |
| 2 | GPT-5.6 Sol (xHigh) | openai | 1258.5049 | votes=65771；license=Proprietary；variance=10.542056630636976 |
| 3 | Claude Opus 4.6 (Search) | anthropic | 1251.8327 | votes=172545；license=Proprietary；variance=5.414890327822108 |
| 4 | GPT-5.5 (Search) | openai | 1246.8593 | votes=125866；license=Proprietary；variance=6.426408730947816 |
| 5 | Claude Opus 5 (High) | anthropic | 1239.894 | votes=36480；license=Proprietary；variance=10.878389356190075 |
| 6 | Claude Fable 5.1 (High) | anthropic | 1238.5751 | votes=36045；license=Proprietary；variance=11.539170729096892 |
| 7 | GPT-6 Astra (Max) | openai | 1232.2813 | votes=19011；license=Proprietary；variance=15.761147069752655 |
| 8 | Claude Opus 4.7 | anthropic | 1231.0356 | votes=126869；license=Proprietary；variance=6.205160952620559 |
| 9 | GPT-6.1 Sol (Max) | openai | 1229.2247 | votes=28386；license=Proprietary；variance=14.832893067191531 |
| 10 | Claude Fable 5 (High) | anthropic | 1229.109 | votes=73418；license=Proprietary；variance=10.98435523325991 |
| 11 | ERNIE 5.1 | baidu | 1227.0715 | votes=4000；license=Proprietary；variance=23.565955208158265 |
| 12 | Claude Sonnet 4.6 (Search) | anthropic | 1220.2257 | votes=173339；license=Proprietary；variance=5.30279097454174 |
| 13 | Grok 4.5 | xai | 1215.4999 | votes=111628；license=Proprietary；variance=8.312324406686157 |
| 14 | Claude Opus 5.5 (Medium) | anthropic | 1214.4806 | votes=33971；license=Proprietary；variance=11.14484237692793 |
| 15 | Gemini 3.1 Pro (Grounding) | google | 1209.4454 | votes=177691；license=Proprietary；variance=5.362260398405293 |
| 16 | GPT-5.2 (Search) | openai | 1207.5712 | votes=55522；license=Proprietary；variance=8.11222178892582 |
| 17 | Gemini 3 Pro (Grounding) | google | 1206.2411 | votes=38827；license=Proprietary；variance=7.905602745182463 |
| 18 | Grok 4.20 Multi-Agent Beta (0309) | xai | 1204.4623 | votes=124909；license=Proprietary；variance=7.850200562113378 |
| 19 | Claude Opus 4.8 | anthropic | 1203.7442 | votes=105915；license=Proprietary；variance=8.25119949744437 |
| 20 | GPT-5.1 (Search) | openai | 1199.4206 | votes=62908；license=Proprietary；variance=7.125698855511065 |
| 21 | GPT-5.4 (Search) | openai | 1198.8835 | votes=125354；license=Proprietary；variance=7.896800464787713 |
| 22 | Gemini 3 Flash (Grounding) | google | 1194.9339 | votes=195985；license=Proprietary；variance=4.87799450602969 |
| 23 | Grok 4.20 Beta 1 | xai | 1190.2798 | votes=56865；license=Proprietary；variance=9.4044621376354 |
| 24 | Claude Sonnet 5 (Search) | anthropic | 1188.0446 | votes=75456；license=Proprietary；variance=10.332514846508866 |
| 25 | Claude Opus 4.5 (Search) | anthropic | 1179.1044 | votes=64890；license=Proprietary；variance=8.26726445165928 |
| 26 | GPT-6 Sol (Max) | openai | 1176.2261 | votes=14833；license=Proprietary；variance=13.657881352350572 |
| 27 | GPT-5.2 (Search, Non-Reasoning) | openai | 1171.3957 | votes=79591；license=Proprietary；variance=8.04931386285868 |
| 28 | Grok 4.1 Fast (Search) | xai | 1171.0545 | votes=85731；license=Proprietary；variance=6.494692935524803 |
| 29 | Grok 4 Fast (Search) | xai | 1169.9971 | votes=43050；license=Proprietary；variance=5.713639206596784 |
| 30 | Grok 4.3 | xai | 1165.6154 | votes=127879；license=Proprietary；variance=5.862879236094129 |

---

### LMArena 搜索·事实性·综合(Overall)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=search_factuality, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 40 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-5.6 Sol (xHigh) | openai | 1249.4328 | votes=65771；license=Proprietary；variance=6.197887900363804 |
| 2 | GPT-5.5 (Search) | openai | 1247.4212 | votes=125823；license=Proprietary；variance=4.052167107796379 |
| 3 | Qwen3.8-Max | alibaba | 1240.5297 | votes=1922；license=Proprietary；variance=39.24898912463363 |
| 4 | GPT-6 Astra (Max) | openai | 1239.3277 | votes=19011；license=Proprietary；variance=10.342752755943522 |
| 5 | GPT-6.1 Sol (Max) | openai | 1236.124 | votes=28386；license=Proprietary；variance=9.843589500064207 |
| 6 | Claude Opus 4.6 (Search) | anthropic | 1227.34 | votes=172496；license=Proprietary；variance=2.7954756874514226 |
| 7 | GPT-5.2 (Search) | openai | 1223.9655 | votes=55352；license=Proprietary；variance=4.0447103770531925 |
| 8 | Grok 4.5 | xai | 1219.4879 | votes=111628；license=Proprietary；variance=4.636627927725754 |
| 9 | Claude Fable 5.1 (High) | anthropic | 1215.0328 | votes=36045；license=Proprietary；variance=7.624553426958175 |
| 10 | ERNIE 5.1 | baidu | 1214.2021 | votes=4000；license=Proprietary；variance=21.52925022114037 |
| 11 | Claude Opus 5 (High) | anthropic | 1213.8825 | votes=36480；license=Proprietary；variance=7.417346773698026 |
| 12 | GPT-5.4 (Search) | openai | 1212.5895 | votes=125296；license=Proprietary；variance=3.9189689166966946 |
| 13 | Claude Fable 5 (High) | anthropic | 1212.5428 | votes=73418；license=Proprietary；variance=6.524052140026416 |
| 14 | Claude Opus 4.7 | anthropic | 1211.2051 | votes=126835；license=Proprietary；variance=3.729686537569066 |
| 15 | Claude Opus 5.5 (Medium) | anthropic | 1206.8704 | votes=33971；license=Proprietary；variance=7.888278708265168 |
| 16 | GPT-5.1 (Search) | openai | 1203.2507 | votes=62735；license=Proprietary；variance=4.328290169380432 |
| 17 | GPT-6 Sol (Max) | openai | 1202.3784 | votes=14833；license=Proprietary；variance=8.57438127896149 |
| 18 | Claude Sonnet 4.6 (Search) | anthropic | 1201.6791 | votes=173283；license=Proprietary；variance=3.1184425822428365 |
| 19 | GPT-5.2 (Search, Non-Reasoning) | openai | 1197.7255 | votes=79404；license=Proprietary；variance=2.877560592334246 |
| 20 | Grok 4.20 Multi-Agent Beta (0309) | xai | 1197.4804 | votes=124857；license=Proprietary；variance=4.658840743052642 |
| 21 | Gemini 3.1 Pro (Grounding) | google | 1197.1943 | votes=177635；license=Proprietary；variance=3.234754812386237 |
| 22 | Claude Opus 4.8 | anthropic | 1196.5064 | votes=105915；license=Proprietary；variance=5.19908017116444 |
| 23 | Grok 4.20 Beta 1 | xai | 1195.5563 | votes=56692；license=Proprietary；variance=5.2432858866865715 |
| 24 | Gemini 3 Pro (Grounding) | google | 1193.2876 | votes=38699；license=Proprietary；variance=6.057069468538962 |
| 25 | GPT-6 Luna (Max) | openai | 1186.0838 | votes=48977；license=Proprietary；variance=6.133283143767338 |
| 26 | Claude Opus 4.5 (Search) | anthropic | 1180.5032 | votes=64703；license=Proprietary；variance=4.982834664248935 |
| 27 | Claude Sonnet 5 (Search) | anthropic | 1179.1467 | votes=75456；license=Proprietary；variance=6.255842161141848 |
| 28 | Gemini 3 Flash (Grounding) | google | 1178.8803 | votes=195802；license=Proprietary；variance=3.10443107938613 |
| 29 | Grok 4.3 | xai | 1174.5708 | votes=127879；license=Proprietary；variance=3.679119839817528 |
| 30 | Claude Sonnet 4.5 (Search) | anthropic | 1162.0433 | votes=142816；license=Proprietary；variance=4.211159533069335 |

---

### LMArena 搜索·风格控制·综合(Overall)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=search_style_control, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 42 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-5.6 Sol (xHigh) | openai | 1255.2533 | votes=65771；license=Proprietary；variance=11.168973770212537 |
| 2 | GPT-6.1 Sol (Max) | openai | 1247.3534 | votes=28386；license=Proprietary；variance=15.643904361218027 |
| 3 | GPT-6 Astra (Max) | openai | 1245.423 | votes=19011；license=Proprietary；variance=16.60595590837811 |
| 4 | GPT-6 Sol (Max) | openai | 1229.8246 | votes=14833；license=Proprietary；variance=14.86870978766701 |
| 5 | Claude Fable 5 (High) | anthropic | 1229.3168 | votes=73418；license=Proprietary；variance=11.258112127749847 |
| 6 | Qwen3.8-Max | alibaba | 1227.9049 | votes=1922；license=Proprietary；variance=48.73790331516376 |
| 7 | Claude Fable 5.1 (High) | anthropic | 1227.4464 | votes=36045；license=Proprietary；variance=11.777104032475652 |
| 8 | GPT-5.5 (Search) | openai | 1227.0513 | votes=125866；license=Proprietary；variance=6.673687721599655 |
| 9 | Claude Opus 4.6 (Search) | anthropic | 1222.0808 | votes=172545；license=Proprietary；variance=5.755944866851311 |
| 10 | Claude Opus 5 (High) | anthropic | 1213.3702 | votes=36480；license=Proprietary；variance=11.021043789295497 |
| 11 | Claude Opus 5.5 (Medium) | anthropic | 1213.0036 | votes=33971；license=Proprietary；variance=11.139296048341471 |
| 12 | Claude Opus 4.7 | anthropic | 1210.4039 | votes=126869；license=Proprietary；variance=6.38335272741729 |
| 13 | GPT-6 Luna (Max) | openai | 1210.0975 | votes=48977；license=Proprietary；variance=12.321608471550192 |
| 14 | Gemini 3.1 Pro (Grounding) | google | 1207.5001 | votes=177691；license=Proprietary；variance=5.646382429152722 |
| 15 | Grok 4.20 Multi-Agent Beta (0309) | xai | 1206.2467 | votes=124909；license=Proprietary；variance=8.210754935284179 |
| 16 | Grok 4.5 | xai | 1204.7753 | votes=111628；license=Proprietary；variance=8.432198560630342 |
| 17 | Claude Sonnet 4.6 (Search) | anthropic | 1201.2475 | votes=173339；license=Proprietary；variance=5.744763787165436 |
| 18 | Gemini 3 Pro (Grounding) | google | 1200.4971 | votes=38827；license=Proprietary；variance=7.979529359833747 |
| 19 | Grok 4.20 Beta 1 | xai | 1199.3211 | votes=56865；license=Proprietary；variance=9.69670742793118 |
| 20 | o3 (Search) | openai | 1197.1932 | votes=20766；license=Proprietary；variance=11.9981393182218 |
| 21 | GPT-5.4 (Search) | openai | 1196.335 | votes=125354；license=Proprietary；variance=8.458173228928784 |
| 22 | Grok 4.1 Fast (Search) | xai | 1195.348 | votes=85731；license=Proprietary；variance=6.84757127568061 |
| 23 | Claude Opus 4.8 | anthropic | 1195.0255 | votes=105915；license=Proprietary；variance=8.303505925168068 |
| 24 | Grok 4.3 | xai | 1192.8078 | votes=127879；license=Proprietary；variance=6.194173320635673 |
| 25 | ERNIE 5.1 | baidu | 1192.1419 | votes=4000；license=Proprietary；variance=23.639995406717603 |
| 26 | Claude Sonnet 5 (Search) | anthropic | 1190.7827 | votes=75456；license=Proprietary；variance=10.791101957341109 |
| 27 | GPT-5 (Search) | openai | 1188.8644 | votes=20857；license=Proprietary；variance=14.344595744958879 |
| 28 | Gemini 3 Flash (Grounding) | google | 1187.8499 | votes=195985；license=Proprietary；variance=5.066096644062159 |
| 29 | Claude Opus 4.5 (Search) | anthropic | 1186.0579 | votes=64890；license=Proprietary；variance=8.673832447623472 |
| 30 | GPT-5.1 (Search) | openai | 1183.521 | votes=62908；license=Proprietary；variance=7.6257742095409204 |

---

### LMArena Agent 综合能力

- **指标**：Arena agent score (越高越好)　|　**数据日期**：2026-11-04　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=agent, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 score（Arena 原始打分尺度，可正可负，越高越好），rank 为榜单自身排名; 该 category 共有 58 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5.5 (Max) | anthropic | 0.2014 | license=Proprietary |
| 2 | Gemini 4 Carbon (High) | google | 0.1672 | license=Proprietary |
| 3 | Claude Sonnet 5.5 (Max) | anthropic | 0.1542 | license=Proprietary |
| 4 | GPT-6 Astra (Max) | openai | 0.147 | license=Proprietary |
| 5 | Claude Fable 5.1 (Max) | anthropic | 0.1386 | license=Proprietary |
| 6 | GPT-6.1 Sol (Max) | openai | 0.1251 | license=Proprietary |
| 7 | GPT-6.1 Terra (Max) | openai | 0.114 | license=Proprietary |
| 8 | Gemini 4 Argon (High) | google | 0.1053 | license=Proprietary |
| 9 | Muse Wonder Full (Max) | meta | 0.0942 | license=Proprietary |
| 10 | Claude Fable 5 (High) | anthropic | 0.0782 | license=Proprietary |
| 11 | Claude Opus 5 (Max) | anthropic | 0.0766 | license=Proprietary |
| 12 | GPT-6 Sol (Max) | openai | 0.0678 | license=Proprietary |
| 13 | Hy4 | tencent | 0.0539 | license=Proprietary |
| 14 | Kimi K3.1 Pro (Max) | moonshot | 0.0529 | license=Kimi K3.1 Pro License |
| 15 | GPT-5.6 Sol (xHigh) | openai | 0.0457 | license=Proprietary |
| 16 | MiMo-V2.6-Pro | xiaomi | 0.0268 | license=MIT |
| 17 | Grok 4.7 (xHigh) | xai | 0.0268 | license=Proprietary |
| 18 | Gemini 3.8 Flash (High) | google | 0.0258 | license=Proprietary |
| 19 | Muse Spark 1.3 (Max) | meta | 0.0251 | license=Proprietary |
| 20 | Claude Sonnet 5 (High) | anthropic | 0.0244 | license=Proprietary |
| 21 | Muse Wonder (Max) | meta | 0.0243 | license=Proprietary |
| 22 | DeepSeek-V4.1-Flash-20261017 (Max) | deepseek | 0.0237 | license=MIT |
| 23 | GPT-6 Luna (Max) | openai | 0.0189 | license=Proprietary |
| 24 | GLM-5.3 (Max) | zai | 0.0109 | license=MIT |
| 25 | Kimi K3 (Max) | moonshot | 0.0084 | license=Kimi K3 license |
| 26 | Hy4 preview | tencent | 0.0075 | license=Apache 2.0 |
| 27 | GLM-5.2 (Max) | zai | 0.0064 | license=MIT |
| 28 | Claude Haiku 5.5 (High) | anthropic | 0.0062 | license=Proprietary |
| 29 | Qwen3.8-Max | alibaba | 0.0048 | license=Proprietary |
| 30 | Grok 4.6 (xHigh) | xai | 0.0045 | license=Proprietary |

---

### LMArena Agent·Shell/环境操作可靠性

- **指标**：Arena agent score (越高越好)　|　**数据日期**：2026-11-04　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=agent_bash_reliability, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 score（Arena 原始打分尺度，可正可负，越高越好），rank 为榜单自身排名; 该 category 共有 58 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Sonnet 5 (High) | anthropic | 0.1508 | license=Proprietary |
| 2 | Claude Opus 5.5 (Max) | anthropic | 0.1501 | license=Proprietary |
| 3 | GPT-6.1 Terra (Max) | openai | 0.1352 | license=Proprietary |
| 4 | Claude Sonnet 5.5 (Max) | anthropic | 0.1265 | license=Proprietary |
| 5 | GPT-5.6 Sol (xHigh) | openai | 0.1131 | license=Proprietary |
| 6 | GPT-6 Sol (Max) | openai | 0.1127 | license=Proprietary |
| 7 | Claude Fable 5 (High) | anthropic | 0.1019 | license=Proprietary |
| 8 | Claude Opus 5 (Max) | anthropic | 0.1003 | license=Proprietary |
| 9 | Claude Fable 5.1 (Max) | anthropic | 0.1002 | license=Proprietary |
| 10 | Gemini 3.8 Flash (High) | google | 0.0997 | license=Proprietary |
| 11 | Grok 4.6 (xHigh) | xai | 0.0982 | license=Proprietary |
| 12 | GPT-6 Luna (Max) | openai | 0.096 | license=Proprietary |
| 13 | Grok 4.7 (xHigh) | xai | 0.0944 | license=Proprietary |
| 14 | Muse Wonder Full (Max) | meta | 0.084 | license=Proprietary |
| 15 | GPT-6 Astra (Max) | openai | 0.08 | license=Proprietary |
| 16 | Kimi K3.1 Pro (Max) | moonshot | 0.0779 | license=Kimi K3.1 Pro License |
| 17 | Claude Haiku 5.5 (High) | anthropic | 0.0736 | license=Proprietary |
| 18 | GPT-6 Luna (Medium) | openai | 0.0693 | license=Proprietary |
| 19 | Hy4 | tencent | 0.0662 | license=Proprietary |
| 20 | Gemini 3.7 Flash (High) | google | 0.0626 | license=Proprietary |
| 21 | GPT-6.1 Sol (Max) | openai | 0.0505 | license=Proprietary |
| 22 | Muse Wonder (Max) | meta | 0.0497 | license=Proprietary |
| 23 | Qwen3.7-Max | alibaba | 0.0358 | license=Proprietary |
| 24 | DeepSeek-V4.1-Flash-20261017 (Max) | deepseek | 0.032 | license=MIT |
| 25 | Beam 1.0 501B A23B | reflection | 0.0307 | license=Apache 2.0 |
| 26 | MiMo-V2.6-Pro | xiaomi | 0.0223 | license=MIT |
| 27 | Inkling-Small | thinky | 0.0212 | license=Apache 2.0 |
| 28 | GPT-6 Luna (Low) | openai | 0.0194 | license=Proprietary |
| 29 | Muse Spark 1.3 (Max) | meta | 0.0187 | license=Proprietary |
| 30 | DeepSeek-V4-Pro (High, 20260813) | deepseek | 0.018 | license=MIT |

---

### LMArena Agent·任务结果明确性

- **指标**：Arena agent score (越高越好)　|　**数据日期**：2026-11-04　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=agent_task_outcome_explicit, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 score（Arena 原始打分尺度，可正可负，越高越好），rank 为榜单自身排名; 该 category 共有 58 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5.5 (Max) | anthropic | 0.2115 | license=Proprietary |
| 2 | Claude Sonnet 5.5 (Max) | anthropic | 0.2021 | license=Proprietary |
| 3 | Gemini 4 Carbon (High) | google | 0.1802 | license=Proprietary |
| 4 | GPT-6 Astra (Max) | openai | 0.1417 | license=Proprietary |
| 5 | Gemini 4 Argon (High) | google | 0.1337 | license=Proprietary |
| 6 | Claude Fable 5.1 (Max) | anthropic | 0.1329 | license=Proprietary |
| 7 | GPT-6.1 Sol (Max) | openai | 0.1219 | license=Proprietary |
| 8 | Muse Wonder Full (Max) | meta | 0.1144 | license=Proprietary |
| 9 | Claude Opus 5 (Max) | anthropic | 0.1138 | license=Proprietary |
| 10 | GPT-6.1 Terra (Max) | openai | 0.1113 | license=Proprietary |
| 11 | Hy4 | tencent | 0.074 | license=Proprietary |
| 12 | Muse Wonder (Max) | meta | 0.0633 | license=Proprietary |
| 13 | Claude Fable 5 (High) | anthropic | 0.0565 | license=Proprietary |
| 14 | MiMo-V2.6-Flash | xiaomi | 0.055 | license=MIT |
| 15 | Grok 4.7 (xHigh) | xai | 0.0534 | license=Proprietary |
| 16 | MiMo-V2.6-Pro | xiaomi | 0.0525 | license=MIT |
| 17 | Hy4 preview | tencent | 0.0455 | license=Apache 2.0 |
| 18 | Qwen3.8-Max | alibaba | 0.0434 | license=Proprietary |
| 19 | Kimi K3.1 Pro (Max) | moonshot | 0.0402 | license=Kimi K3.1 Pro License |
| 20 | Muse Spark 1.3 (Max) | meta | 0.0398 | license=Proprietary |
| 21 | Kimi K3 (Max) | moonshot | 0.0375 | license=Kimi K3 license |
| 22 | GPT-6 Sol (Max) | openai | 0.0354 | license=Proprietary |
| 23 | DeepSeek-V4.1-Flash-20261017 (Max) | deepseek | 0.0338 | license=MIT |
| 24 | GLM-5.3 (Max) | zai | 0.0319 | license=MIT |
| 25 | GLM-5.2 (Max) | zai | 0.0254 | license=MIT |
| 26 | GLM-5.3-Flash | zai | 0.0232 | license=MIT |
| 27 | GPT-5.6 Sol (xHigh) | openai | 0.0197 | license=Proprietary |
| 28 | Claude Haiku 5.5 (High) | anthropic | 0.0143 | license=Proprietary |
| 29 | Gemini 3.8 Flash (High) | google | 0.012 | license=Proprietary |
| 30 | MiniMax-M3.1-Flash | minimax | 0.011 | license=MiniMax Community License |

---

### LMArena Agent·可操控性

- **指标**：Arena agent score (越高越好)　|　**数据日期**：2026-11-04　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=agent_steerability, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 score（Arena 原始打分尺度，可正可负，越高越好），rank 为榜单自身排名; 该 category 共有 58 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 0.1932 | license=Proprietary |
| 2 | Claude Opus 5.5 (Max) | anthropic | 0.1843 | license=Proprietary |
| 3 | Claude Fable 5.1 (Max) | anthropic | 0.1532 | license=Proprietary |
| 4 | GPT-6.1 Terra (Max) | openai | 0.1518 | license=Proprietary |
| 5 | GPT-6 Astra (Max) | openai | 0.1433 | license=Proprietary |
| 6 | Gemini 4 Argon (High) | google | 0.1352 | license=Proprietary |
| 7 | GPT-6.1 Sol (Max) | openai | 0.1329 | license=Proprietary |
| 8 | Claude Sonnet 5.5 (Max) | anthropic | 0.124 | license=Proprietary |
| 9 | Muse Wonder Full (Max) | meta | 0.1065 | license=Proprietary |
| 10 | GPT-6 Sol (Max) | openai | 0.0998 | license=Proprietary |
| 11 | Claude Fable 5 (High) | anthropic | 0.0879 | license=Proprietary |
| 12 | Hy4 | tencent | 0.0661 | license=Proprietary |
| 13 | Kimi K3.1 Pro (Max) | moonshot | 0.0655 | license=Kimi K3.1 Pro License |
| 14 | GPT-5.6 Sol (xHigh) | openai | 0.0634 | license=Proprietary |
| 15 | Claude Opus 5 (Max) | anthropic | 0.0532 | license=Proprietary |
| 16 | GPT-6 Luna (Max) | openai | 0.0419 | license=Proprietary |
| 17 | Claude Sonnet 5 (High) | anthropic | 0.0403 | license=Proprietary |
| 18 | DeepSeek-V4.1-Flash-20261017 (Max) | deepseek | 0.0342 | license=MIT |
| 19 | Muse Spark 1.3 (Max) | meta | 0.034 | license=Proprietary |
| 20 | Claude Haiku 5.5 (High) | anthropic | 0.0331 | license=Proprietary |
| 21 | Muse Wonder (Max) | meta | 0.0312 | license=Proprietary |
| 22 | MiMo-V2.6-Flash | xiaomi | 0.0214 | license=MIT |
| 23 | MiMo-V2.6-Pro | xiaomi | 0.0101 | license=MIT |
| 24 | GPT-5.6 Terra (xHigh) | openai | 0.0082 | license=Proprietary |
| 25 | GPT-6 Luna (Medium) | openai | 0.0038 | license=Proprietary |
| 26 | Kimi K3 (Max) | moonshot | 0.0013 | license=Kimi K3 license |
| 27 | Hy4 preview | tencent | 0.0007 | license=Apache 2.0 |
| 28 | Grok 4.6 (xHigh) | xai | 0.0001 | license=Proprietary |
| 29 | Gemini 3.8 Flash (High) | google | -0.0024 | license=Proprietary |
| 30 | Qwen3.8-Max | alibaba | -0.0025 | license=Proprietary |

---

### LMArena Agent·工具调用幻觉

- **指标**：Arena agent score (越高越好)　|　**数据日期**：2026-11-04　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=agent_tool_hallucination, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 score（Arena 原始打分尺度，可正可负，越高越好），rank 为榜单自身排名; 该 category 共有 58 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GLM-5.3-Flash | zai | 0.0089 | license=MIT |
| 2 | Grok 4.6 (xHigh) | xai | 0.0089 | license=Proprietary |
| 3 | GPT-6 Luna (Low) | openai | 0.0089 | license=Proprietary |
| 4 | GLM-5.3 (Max) | zai | 0.0089 | license=MIT |
| 5 | GPT-6.1 Sol (Max) | openai | 0.0089 | license=Proprietary |
| 6 | GPT-6 Astra (Max) | openai | 0.0089 | license=Proprietary |
| 7 | GPT-6.1 Terra (Max) | openai | 0.0089 | license=Proprietary |
| 8 | Kimi K3.1 Pro (Max) | moonshot | 0.0089 | license=Kimi K3.1 Pro License |
| 9 | DeepSeek-V4-Pro (High, 20260813) | deepseek | 0.0089 | license=MIT |
| 10 | GPT-5.6 Sol (xHigh) | openai | 0.0089 | license=Proprietary |
| 11 | GPT-6 Luna (Medium) | openai | 0.0089 | license=Proprietary |
| 12 | Kimi K3 (Max) | moonshot | 0.0089 | license=Kimi K3 license |
| 13 | GPT-6 Sol (Max) | openai | 0.0089 | license=Proprietary |
| 14 | Grok 4.7 (xHigh) | xai | 0.0089 | license=Proprietary |
| 15 | GPT-6 Luna (Max) | openai | 0.0089 | license=Proprietary |
| 16 | GLM-5.2 (Max) | zai | 0.0089 | license=MIT |
| 17 | GPT-5.6 Terra (xHigh) | openai | 0.0088 | license=Proprietary |
| 18 | Muse Spark 1.1 | meta | 0.0085 | license=Proprietary |
| 19 | Muse Spark 1.3 (Max) | meta | 0.0084 | license=Proprietary |
| 20 | Claude Opus 5 (Max) | anthropic | 0.0084 | license=Proprietary |
| 21 | Claude Fable 5.1 (Max) | anthropic | 0.0077 | license=Proprietary |
| 22 | Claude Sonnet 5.5 (Max) | anthropic | 0.0076 | license=Proprietary |
| 23 | Muse Spark 1.2 (xHigh) | meta | 0.0072 | license=Proprietary |
| 24 | Claude Opus 5.5 (Max) | anthropic | 0.0066 | license=Proprietary |
| 25 | Claude Fable 5 (High) | anthropic | 0.0061 | license=Proprietary |
| 26 | Gemini 3.7 Flash (High) | google | 0.0058 | license=Proprietary |
| 27 | Gemini 4 Carbon (High) | google | 0.0051 | license=Proprietary |
| 28 | Claude Sonnet 5 (High) | anthropic | 0.0051 | license=Proprietary |
| 29 | Gemini 4 Argon (High) | google | 0.0042 | license=Proprietary |
| 30 | Gemini 3.8 Flash (High) | google | 0.0041 | license=Proprietary |

---

### LMArena Agent·赞誉/抱怨表达

- **指标**：Arena agent score (越高越好)　|　**数据日期**：2026-11-04　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=agent_praise_complaint, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 score（Arena 原始打分尺度，可正可负，越高越好），rank 为榜单自身排名; 该 category 共有 58 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5.5 (Max) | anthropic | 0.4291 | license=Proprietary |
| 2 | Gemini 4 Carbon (High) | google | 0.4012 | license=Proprietary |
| 3 | GPT-6 Astra (Max) | openai | 0.3274 | license=Proprietary |
| 4 | Claude Sonnet 5.5 (Max) | anthropic | 0.2971 | license=Proprietary |
| 5 | Claude Fable 5.1 (Max) | anthropic | 0.2797 | license=Proprietary |
| 6 | GPT-6.1 Sol (Max) | openai | 0.2742 | license=Proprietary |
| 7 | Gemini 4 Argon (High) | google | 0.2287 | license=Proprietary |
| 8 | GPT-6.1 Terra (Max) | openai | 0.1732 | license=Proprietary |
| 9 | Muse Wonder Full (Max) | meta | 0.1626 | license=Proprietary |
| 10 | Claude Fable 5 (High) | anthropic | 0.1505 | license=Proprietary |
| 11 | Claude Opus 5 (Max) | anthropic | 0.1192 | license=Proprietary |
| 12 | GPT-6 Sol (Max) | openai | 0.1046 | license=Proprietary |
| 13 | Kimi K3.1 Pro (Max) | moonshot | 0.0846 | license=Kimi K3.1 Pro License |
| 14 | Hy4 | tencent | 0.0733 | license=Proprietary |
| 15 | GPT-5.6 Sol (xHigh) | openai | 0.0571 | license=Proprietary |
| 16 | Gemini 3.8 Flash (High) | google | 0.0526 | license=Proprietary |
| 17 | MiMo-V2.6-Pro | xiaomi | 0.0475 | license=MIT |
| 18 | GLM-5.3 (Max) | zai | 0.0437 | license=MIT |
| 19 | Grok 4.7 (xHigh) | xai | 0.0286 | license=Proprietary |
| 20 | GLM-5.2 (Max) | zai | 0.0232 | license=MIT |
| 21 | Muse Spark 1.3 (Max) | meta | 0.0215 | license=Proprietary |
| 22 | DeepSeek-V4.1-Flash-20261017 (Max) | deepseek | 0.0191 | license=MIT |
| 23 | Kimi K3 (Max) | moonshot | 0.0137 | license=Kimi K3 license |
| 24 | DeepSeek-V4-Pro (High, 20260813) | deepseek | 0.0073 | license=MIT |
| 25 | Qwen3.8-Max | alibaba | 0.0023 | license=Proprietary |
| 26 | Hy4 preview | tencent | 0.0021 | license=Apache 2.0 |
| 27 | Muse Wonder (Max) | meta | -0.0025 | license=Proprietary |
| 28 | MiMo-V2.6-Flash | xiaomi | -0.0048 | license=MIT |
| 29 | Claude Sonnet 5 (High) | anthropic | -0.0106 | license=Proprietary |
| 30 | GPT-6 Luna (Max) | openai | -0.0119 | license=Proprietary |

---

## 二、多模态理解与图像/视频生成（LMArena + 视觉榜）

### LMArena 视觉理解·综合

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 167 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5 (High) | anthropic | 1325.5775 | votes=15749；license=Proprietary；variance=12.13915668587086 |
| 2 | Claude Opus 5.5 (High) | anthropic | 1324.1482 | votes=4826；license=Proprietary；variance=25.02867265730082 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1320.6854 | votes=6344；license=Proprietary；variance=19.061912399120445 |
| 4 | Claude Opus 4.7 | anthropic | 1317.1665 | votes=23806；license=Proprietary；variance=11.128827699726962 |
| 5 | Claude Opus 5 (High) | anthropic | 1317.0608 | votes=19766；license=Proprietary；variance=10.730773232251416 |
| 6 | Gemini 3.8 Flash (High) | google | 1315.8861 | votes=7683；license=Proprietary；variance=17.268538461584438 |
| 7 | Claude Opus 4.6 (High) | anthropic | 1315.4615 | votes=22250；license=Proprietary；variance=10.41785213288031 |
| 8 | Claude Opus 4.7 (High) | anthropic | 1313.4874 | votes=22718；license=Proprietary；variance=10.983343891812861 |
| 9 | Gemini 3.7 Flash (High) | google | 1313.1887 | votes=7062；license=Proprietary；variance=18.393359963717497 |
| 10 | Qwen3.8-Max | alibaba | 1312.5238 | votes=9958；license=Proprietary；variance=14.294123353837577 |
| 11 | Claude Opus 4.6 | anthropic | 1312.1844 | votes=26784；license=Proprietary；variance=9.984064600581258 |
| 12 | Muse Spark 1.3 (Max) | meta | 1308.3962 | votes=7785；license=Proprietary；variance=16.869711633768986 |
| 13 | Gemini 3.5 Flash (High) | google | 1306.6363 | votes=15644；license=Proprietary；variance=11.200915399758154 |
| 14 | Gemini 3.5 Flash (Medium) | google | 1306.0254 | votes=15724；license=Proprietary；variance=11.225708841592803 |
| 15 | Muse Spark | meta | 1305.6182 | votes=5866；license=Proprietary；variance=21.222037562103118 |
| 16 | Gemini 3 Pro | google | 1304.6941 | votes=13619；license=Proprietary；variance=14.052496180766708 |
| 17 | Muse Spark 1.2 (xHigh) | meta | 1303.694 | votes=1945；license=Proprietary；variance=53.207842767083804 |
| 18 | Muse Spark 1.3 (xHigh) | meta | 1302.5566 | votes=7582；license=Proprietary；variance=17.404570720420946 |
| 19 | GPT-5.4 (High) | openai | 1300.7425 | votes=32402；license=Proprietary；variance=8.059667133143005 |
| 20 | Gemini 3.6 Flash (High) | google | 1296.8508 | votes=10604；license=Proprietary；variance=14.535124347173028 |
| 21 | Gemini 3.1 Pro Preview | google | 1296.4871 | votes=48690；license=Proprietary；variance=6.485923264770805 |
| 22 | GPT-5.5 | openai | 1295.8988 | votes=30436；license=Proprietary；variance=8.190481919629967 |
| 23 | GLM-5.3-Flash | zai | 1295.3113 | votes=32368；license=MIT；variance=7.7986346220975316 |
| 24 | Claude Opus 4.8 (High) | anthropic | 1295.0625 | votes=18370；license=Proprietary；variance=10.660945057821781 |
| 25 | GPT-5.5 (High) | openai | 1294.2408 | votes=28727；license=Proprietary；variance=8.38015455839381 |
| 26 | GPT-5.4 | openai | 1291.7276 | votes=22763；license=Proprietary；variance=10.668054176484976 |
| 27 | Muse Spark 1.1 | meta | 1291.2906 | votes=13659；license=Proprietary；variance=11.870843348429204 |
| 28 | Claude Opus 4.8 | anthropic | 1288.5 | votes=18889；license=Proprietary；variance=10.765384837424426 |
| 29 | Grok 4.5 | xai | 1288.1661 | votes=14290；license=Proprietary；variance=11.957222388574497 |
| 30 | GPT-6.1 Sol (Max) | openai | 1286.2479 | votes=3994；license=Proprietary；variance=28.435184173500712 |

---

### LMArena 视觉理解·英文

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision, category=english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 167 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5 (High) | anthropic | 1324.2172 | votes=6197；license=Proprietary；variance=23.15000590604618 |
| 2 | Claude Opus 4.6 (High) | anthropic | 1323.9744 | votes=9224；license=Proprietary；variance=19.456112625579014 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1321.554 | votes=1560；license=Proprietary；variance=69.78416495390822 |
| 4 | Claude Opus 4.7 | anthropic | 1321.4148 | votes=10022；license=Proprietary；variance=18.959405700968688 |
| 5 | Claude Opus 4.7 (High) | anthropic | 1320.0739 | votes=9692；license=Proprietary；variance=19.27380313016876 |
| 6 | Claude Opus 4.6 | anthropic | 1318.5612 | votes=11311；license=Proprietary；variance=17.880945093308714 |
| 7 | Gemini 3.8 Flash (High) | google | 1313.7349 | votes=2537；license=Proprietary；variance=44.743398265675104 |
| 8 | Claude Fable 5.1 (Max) | anthropic | 1313.3894 | votes=2224；license=Proprietary；variance=47.23224150735264 |
| 9 | Qwen3.8-Max | alibaba | 1311.4588 | votes=3284；license=Proprietary；variance=33.66202527378783 |
| 10 | Claude Opus 5 (High) | anthropic | 1310.8123 | votes=6887；license=Proprietary；variance=21.19329531654694 |
| 11 | Gemini 3.7 Flash (High) | google | 1309.2912 | votes=2407；license=Proprietary；variance=46.16984472133518 |
| 12 | Muse Spark | meta | 1304.2123 | votes=2428；license=Proprietary；variance=44.83892084445161 |
| 13 | Gemini 3.5 Flash (High) | google | 1304.1122 | votes=5591；license=Proprietary；variance=23.467953066115836 |
| 14 | Gemini 3.5 Flash (Medium) | google | 1298.8059 | votes=5554；license=Proprietary；variance=23.59072275305554 |
| 15 | GLM-5.3-Flash | zai | 1298.7919 | votes=9912；license=MIT；variance=16.291424477221003 |
| 16 | GPT-5.4 (High) | openai | 1298.6227 | votes=12692；license=Proprietary；variance=15.566914719885043 |
| 17 | Claude Sonnet 4.6 | anthropic | 1297.6863 | votes=11532；license=Proprietary；variance=17.67684043431086 |
| 18 | Muse Spark 1.3 (Max) | meta | 1296.803 | votes=2666；license=Proprietary；variance=42.21734148813817 |
| 19 | Muse Spark 1.3 (xHigh) | meta | 1294.075 | votes=2534；license=Proprietary；variance=44.515137851430296 |
| 20 | Claude Opus 4.8 | anthropic | 1293.7786 | votes=7331；license=Proprietary；variance=21.25099232009467 |
| 21 | Dola Seed 2.0 Pro | bytedance | 1293.7165 | votes=4042；license=Proprietary；variance=29.366733794781506 |
| 22 | GPT-5.5 (High) | openai | 1293.0175 | votes=11319；license=Proprietary；variance=16.26465749664346 |
| 23 | GPT-5.5 | openai | 1292.4139 | votes=11926；license=Proprietary；variance=15.975808182766363 |
| 24 | Gemini 3 Pro | google | 1291.5974 | votes=4709；license=Proprietary；variance=27.85081113940868 |
| 25 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1291.1591 | votes=1361；license=MIT；variance=74.93918422620328 |
| 26 | Muse Spark 1.1 | meta | 1291.0104 | votes=4551；license=Proprietary；variance=26.522316389022876 |
| 27 | GPT-5.4 | openai | 1290.7192 | votes=9572；license=Proprietary；variance=19.712686372722363 |
| 28 | Claude Opus 4.8 (High) | anthropic | 1290.6512 | votes=7231；license=Proprietary；variance=21.095717909761458 |
| 29 | Muse Spark 1.2 (xHigh) | meta | 1290.6071 | votes=694；license=Proprietary；variance=141.01169395533785 |
| 30 | Gemini 3.6 Flash (High) | google | 1287.2327 | votes=3641；license=Proprietary；variance=31.66149253699341 |

---

### LMArena 视觉理解·中文

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision, category=chinese, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 135 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 3.8 Flash (High) | google | 1407.7802 | votes=364；license=Proprietary；variance=264.13959917770256 |
| 2 | Claude Opus 5 (High) | anthropic | 1400.2976 | votes=1175；license=Proprietary；variance=95.19170763141855 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1395.562 | votes=356；license=Proprietary；variance=267.437759207456 |
| 4 | Gemini 3.7 Flash (High) | google | 1390.4835 | votes=401；license=Proprietary；variance=238.304518423373 |
| 5 | Claude Sonnet 5.5 (xHigh) | anthropic | 1384.0901 | votes=250；license=Proprietary；variance=365.6950117829162 |
| 6 | Claude Fable 5 (High) | anthropic | 1379.0409 | votes=843；license=Proprietary；variance=125.42126193927957 |
| 7 | Gemini 3.5 Flash (Medium) | google | 1375.7467 | votes=918；license=Proprietary；variance=113.0756615586188 |
| 8 | Claude Opus 5.5 (High) | anthropic | 1374.7354 | votes=233；license=Proprietary；variance=390.8356916929858 |
| 9 | Gemini 3.5 Flash (High) | google | 1372.1793 | votes=980；license=Proprietary；variance=111.04303974957074 |
| 10 | Claude Opus 4.7 | anthropic | 1372.093 | votes=1536；license=Proprietary；variance=77.27311006997043 |
| 11 | Gemini 3 Pro | google | 1369.9594 | votes=1687；license=Proprietary；variance=72.77671353738099 |
| 12 | Claude Opus 4.6 | anthropic | 1369.8641 | votes=1673；license=Proprietary；variance=74.61764668620387 |
| 13 | Muse Spark 1.3 (Max) | meta | 1365.0422 | votes=404；license=Proprietary；variance=229.13278680852332 |
| 14 | Claude Opus 4.6 (High) | anthropic | 1364.9484 | votes=1484；license=Proprietary；variance=80.04742189185721 |
| 15 | Gemini 3.1 Pro Preview | google | 1361.6747 | votes=3273；license=Proprietary；variance=43.206104533319575 |
| 16 | Muse Spark 1.3 (xHigh) | meta | 1361.4256 | votes=391；license=Proprietary；variance=244.6727563219267 |
| 17 | GLM-5.3-Flash | zai | 1360.5891 | votes=1422；license=MIT；variance=81.25065446804359 |
| 18 | GPT-5.5 | openai | 1358.684 | votes=1880；license=Proprietary；variance=66.77687592064044 |
| 19 | Gemini 3.6 Flash (High) | google | 1355.9751 | votes=633；license=Proprietary；variance=153.584999707319 |
| 20 | GPT-5.5 (High) | openai | 1355.3248 | votes=1709；license=Proprietary；variance=69.81541383874756 |
| 21 | Claude Opus 4.7 (High) | anthropic | 1354.4337 | votes=1386；license=Proprietary；variance=83.86516927275929 |
| 22 | Qwen3.8-Max | alibaba | 1353.7711 | votes=543；license=Proprietary；variance=173.3415099336166 |
| 23 | GPT-5.4 (High) | openai | 1353.1117 | votes=1937；license=Proprietary；variance=63.973722323832455 |
| 24 | Muse Spark 1.1 | meta | 1350.2945 | votes=827；license=Proprietary；variance=121.95849599949207 |
| 25 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1347.6306 | votes=225；license=MIT；variance=397.21199027238475 |
| 26 | Muse Spark | meta | 1346.7898 | votes=493；license=Proprietary；variance=203.2235984125995 |
| 27 | Kimi K2.6 | moonshot | 1346.4985 | votes=1026；license=Modified MIT；variance=106.41135401299506 |
| 28 | Claude Opus 4.8 | anthropic | 1344.4877 | votes=1137；license=Proprietary；variance=97.75140257763213 |
| 29 | GPT-6.1 Sol (Max) | openai | 1343.0745 | votes=180；license=Proprietary；variance=494.95308122630394 |
| 30 | MiMo-V2.6-Flash | xiaomi | 1342.4104 | votes=323；license=MIT；variance=300.2474465074549 |

---

### LMArena 视觉理解·OCR

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision, category=ocr, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 123 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5 (High) | anthropic | 1336.5594 | votes=11230；license=Proprietary；variance=12.943895532943293 |
| 2 | Claude Opus 5.5 (High) | anthropic | 1332.3993 | votes=3354；license=Proprietary；variance=32.507327912657146 |
| 3 | Gemini 3.8 Flash (High) | google | 1331.7648 | votes=5232；license=Proprietary；variance=21.41040605129491 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1327.9799 | votes=4359；license=Proprietary；variance=23.58735593842851 |
| 5 | Claude Opus 4.7 | anthropic | 1326.8774 | votes=17192；license=Proprietary；variance=11.3863896460746 |
| 6 | Claude Opus 4.6 | anthropic | 1326.0205 | votes=19369；license=Proprietary；variance=10.152074126370891 |
| 7 | Claude Opus 4.6 (High) | anthropic | 1325.5815 | votes=15877；license=Proprietary；variance=11.034711978548195 |
| 8 | Claude Opus 5 (High) | anthropic | 1325.4998 | votes=13641；license=Proprietary；variance=11.54584360696602 |
| 9 | Qwen3.8-Max | alibaba | 1322.17 | votes=6896；license=Proprietary；variance=16.42819430674139 |
| 10 | Gemini 3.7 Flash (High) | google | 1321.9715 | votes=4848；license=Proprietary；variance=22.540561301459558 |
| 11 | Claude Opus 4.7 (High) | anthropic | 1320.5698 | votes=16361；license=Proprietary；variance=11.254006952048003 |
| 12 | Muse Spark 1.3 (Max) | meta | 1318.2741 | votes=5379；license=Proprietary；variance=20.705857257017943 |
| 13 | Gemini 3.5 Flash (Medium) | google | 1316.04 | votes=10837；license=Proprietary；variance=12.200097008534037 |
| 14 | Muse Spark 1.2 (xHigh) | meta | 1311.3273 | votes=1339；license=Proprietary；variance=74.27911241046301 |
| 15 | GPT-5.4 (High) | openai | 1310.8423 | votes=22922；license=Proprietary；variance=7.922559267709517 |
| 16 | Gemini 3.5 Flash (High) | google | 1310.3524 | votes=10816；license=Proprietary；variance=12.092767273004743 |
| 17 | Gemini 3.6 Flash (High) | google | 1309.8388 | votes=7204；license=Proprietary；variance=16.401347965449578 |
| 18 | Gemini 3 Pro | google | 1309.6305 | votes=8314；license=Proprietary；variance=17.905747458760928 |
| 19 | Muse Spark 1.3 (xHigh) | meta | 1309.2145 | votes=5131；license=Proprietary；variance=21.65368108211414 |
| 20 | Muse Spark | meta | 1306.7029 | votes=4221；license=Proprietary；variance=25.612716606608103 |
| 21 | GPT-5.5 (High) | openai | 1305.0745 | votes=20064；license=Proprietary；variance=8.395998576417895 |
| 22 | Gemini 3.1 Pro Preview | google | 1304.5322 | votes=33843；license=Proprietary；variance=6.14237020828033 |
| 23 | GPT-5.5 | openai | 1303.7681 | votes=21456；license=Proprietary；variance=8.20800236692671 |
| 24 | Claude Opus 4.8 (High) | anthropic | 1303.7648 | votes=13057；license=Proprietary；variance=11.386222568827 |
| 25 | GLM-5.3-Flash | zai | 1303.5166 | votes=21874；license=MIT；variance=7.598091583770701 |
| 26 | Muse Spark 1.1 | meta | 1300.0119 | votes=9341；license=Proprietary；variance=13.203756271323876 |
| 27 | GPT-5.4 | openai | 1298.9094 | votes=16405；license=Proprietary；variance=11.210728411503323 |
| 28 | Claude Opus 4.8 | anthropic | 1298.5488 | votes=13315；license=Proprietary；variance=11.470131370733837 |
| 29 | Claude Sonnet 4.6 | anthropic | 1295.2166 | votes=19813；license=Proprietary；variance=9.766709160365101 |
| 30 | Claude Sonnet 5.5 (xHigh) | anthropic | 1294.6805 | votes=3017；license=Proprietary；variance=34.20016253336325 |

---

### LMArena 视觉理解·图表理解

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision, category=diagram, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 123 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 3.8 Flash (High) | google | 1353.8609 | votes=1956；license=Proprietary；variance=54.06735648168227 |
| 2 | Claude Opus 5.5 (High) | anthropic | 1353.8209 | votes=1183；license=Proprietary；variance=88.26435933309533 |
| 3 | Claude Fable 5 (High) | anthropic | 1353.1247 | votes=4211；license=Proprietary；variance=26.05805897246689 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1345.7503 | votes=1476；license=Proprietary；variance=67.30273115685335 |
| 5 | Claude Opus 5 (High) | anthropic | 1344.9356 | votes=5029；license=Proprietary；variance=22.72763186621305 |
| 6 | Claude Opus 4.6 | anthropic | 1338.9028 | votes=7221；license=Proprietary；variance=19.704125065898758 |
| 7 | Claude Opus 4.7 (High) | anthropic | 1335.8057 | votes=6237；license=Proprietary；variance=21.496732432627482 |
| 8 | Claude Opus 4.7 | anthropic | 1335.1311 | votes=6552；license=Proprietary；variance=20.855711421073803 |
| 9 | Muse Spark 1.3 (Max) | meta | 1334.656 | votes=1907；license=Proprietary；variance=53.77576916213034 |
| 10 | Claude Opus 4.6 (High) | anthropic | 1331.4026 | votes=5976；license=Proprietary；variance=21.683368137288657 |
| 11 | Gemini 3.7 Flash (High) | google | 1327.0449 | votes=1767；license=Proprietary；variance=58.2168583591781 |
| 12 | GPT-5.4 (High) | openai | 1324.936 | votes=8668；license=Proprietary；variance=15.986372233607732 |
| 13 | Gemini 3.5 Flash (Medium) | google | 1322.7172 | votes=4016；license=Proprietary；variance=26.688419443666284 |
| 14 | GPT-5.5 | openai | 1321.9985 | votes=8220；license=Proprietary；variance=16.285228176309833 |
| 15 | Qwen3.8-Max | alibaba | 1321.674 | votes=2487；license=Proprietary；variance=39.06255060402224 |
| 16 | GLM-5.3-Flash | zai | 1321.0707 | votes=7924；license=MIT；variance=15.908745554524211 |
| 17 | Gemini 3.5 Flash (High) | google | 1320.1064 | votes=4046；license=Proprietary；variance=26.572308572900987 |
| 18 | GPT-5.5 (High) | openai | 1317.4663 | votes=7668；license=Proprietary；variance=17.0666875008951 |
| 19 | Muse Spark 1.3 (xHigh) | meta | 1316.4275 | votes=1869；license=Proprietary；variance=55.20030971320998 |
| 20 | Claude Sonnet 5.5 (xHigh) | anthropic | 1315.5631 | votes=1035；license=Proprietary；variance=95.12911579900046 |
| 21 | GPT-5.4 | openai | 1315.3708 | votes=6201；license=Proprietary；variance=21.636453698277826 |
| 22 | Gemini 3.6 Flash (High) | google | 1313.9597 | votes=2689；license=Proprietary；variance=37.695502676346834 |
| 23 | Claude Opus 4.8 (High) | anthropic | 1313.9396 | votes=4897；license=Proprietary；variance=23.46083126517085 |
| 24 | Muse Spark 1.2 (xHigh) | meta | 1313.1131 | votes=540；license=Proprietary；variance=177.4203941632446 |
| 25 | GPT-6.1 Sol (Max) | openai | 1312.3649 | votes=973；license=Proprietary；variance=101.53475650899574 |
| 26 | Gemini 3.1 Pro Preview | google | 1311.2617 | votes=12784；license=Proprietary；variance=11.907292448432266 |
| 27 | Muse Spark | meta | 1309.1005 | votes=1597；license=Proprietary；variance=60.13227795999912 |
| 28 | GPT-5.6 Sol (xHigh) | openai | 1305.9574 | votes=3162；license=Proprietary；variance=32.663664242772484 |
| 29 | Claude Sonnet 4.6 | anthropic | 1305.0337 | votes=7619；license=Proprietary；variance=18.541594412659173 |
| 30 | Muse Spark 1.1 | meta | 1304.1934 | votes=3558；license=Proprietary；variance=28.80496635765774 |

---

### LMArena 视觉理解·作业题

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision, category=homework, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 119 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5 (High) | anthropic | 1361.715 | votes=1896；license=Proprietary；variance=52.38224166762157 |
| 2 | Claude Opus 5.5 (High) | anthropic | 1355.6856 | votes=683；license=Proprietary；variance=143.31003272187914 |
| 3 | GPT-6.1 Sol (Max) | openai | 1352.4698 | votes=628；license=Proprietary；variance=151.840058440459 |
| 4 | Gemini 3.8 Flash (High) | google | 1349.0533 | votes=1121；license=Proprietary；variance=84.95610810048414 |
| 5 | Claude Fable 5.1 (Max) | anthropic | 1338.0987 | votes=963；license=Proprietary；variance=95.2521997421211 |
| 6 | Claude Opus 4.7 (High) | anthropic | 1337.4637 | votes=3087；license=Proprietary；variance=34.64145502100789 |
| 7 | Claude Opus 4.6 (High) | anthropic | 1336.9533 | votes=2841；license=Proprietary；variance=36.51422062461134 |
| 8 | Claude Opus 4.8 (High) | anthropic | 1336.5506 | votes=2091；license=Proprietary；variance=47.1655768542185 |
| 9 | Claude Opus 5 (High) | anthropic | 1336.5201 | votes=2201；license=Proprietary；variance=45.24360917505845 |
| 10 | Qwen3.8-Max | alibaba | 1335.7662 | votes=903；license=Proprietary；variance=98.59027673854818 |
| 11 | GPT-5.4 (High) | openai | 1335.3857 | votes=4252；license=Proprietary；variance=25.962791414356747 |
| 12 | Claude Opus 4.7 | anthropic | 1334.3604 | votes=3246；license=Proprietary；variance=33.40148361797437 |
| 13 | GPT-6 Astra (Max) | openai | 1332.0032 | votes=778；license=Proprietary；variance=118.42493076486258 |
| 14 | GPT-5.5 (High) | openai | 1331.4579 | votes=3791；license=Proprietary；variance=28.166345271154483 |
| 15 | Claude Opus 4.8 | anthropic | 1328.4089 | votes=2244；license=Proprietary；variance=43.46688129075806 |
| 16 | Gemini 3.5 Flash (Medium) | google | 1327.4331 | votes=1807；license=Proprietary；variance=53.26140259063082 |
| 17 | Claude Opus 4.6 | anthropic | 1326.2493 | votes=3686；license=Proprietary；variance=30.36102094734127 |
| 18 | GPT-5.5 | openai | 1326.0027 | votes=3846；license=Proprietary；variance=28.09703044845281 |
| 19 | Gemini 3.7 Flash (High) | google | 1324.5568 | votes=939；license=Proprietary；variance=98.86710566101041 |
| 20 | GLM-5.3-Flash | zai | 1322.8366 | votes=4537；license=MIT；variance=24.14037169422192 |
| 21 | Gemini 3.5 Flash (High) | google | 1322.4502 | votes=1908；license=Proprietary；variance=50.805975960349606 |
| 22 | Claude Sonnet 5.5 (xHigh) | anthropic | 1321.7109 | votes=658；license=Proprietary；variance=140.50749122651249 |
| 23 | Gemini 3.6 Flash (High) | google | 1317.4163 | votes=1211；license=Proprietary；variance=75.61150157679482 |
| 24 | Gemini 3.1 Pro Preview | google | 1316.7489 | votes=6543；license=Proprietary；variance=17.494512465285034 |
| 25 | Gemini 3 Pro | google | 1314.6437 | votes=1776；license=Proprietary；variance=52.941385726471125 |
| 26 | Gemini 3 Flash | google | 1313.1058 | votes=5224；license=Proprietary；variance=19.846903159460105 |
| 27 | Claude Sonnet 4.6 | anthropic | 1310.7441 | votes=3689；license=Proprietary；variance=29.516091457482155 |
| 28 | Claude Sonnet 5 (High) | anthropic | 1309.9283 | votes=1646；license=Proprietary；variance=58.95327167734511 |
| 29 | Kimi K2.6 | moonshot | 1309.8128 | votes=2253；license=Modified MIT；variance=43.832870577715795 |
| 30 | Gemma 4 31B | google | 1309.7516 | votes=6725；license=Apache 2.0；variance=18.90599282477615 |

---

### LMArena 视觉理解·实体识别

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision, category=entity_recognition, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 52 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 3 Pro | google | 1345.9602 | votes=248；license=Proprietary；variance=338.23585593940805 |
| 2 | Gemini 3 Flash | google | 1335.1338 | votes=369；license=Proprietary；variance=229.81087087872254 |
| 3 | Gemini 3.1 Pro Preview | google | 1327.9871 | votes=400；license=Proprietary；variance=211.5879605689995 |
| 4 | Gemini 3 Flash (Minimal) | google | 1310.8915 | votes=324；license=Proprietary；variance=234.83382910271925 |
| 5 | Gemini 3.1 Flash-Lite Preview | google | 1306.6332 | votes=259；license=Proprietary；variance=290.40888854073654 |
| 6 | Grok 4 (0709) | xai | 1288.472 | votes=332；license=Proprietary；variance=316.83473839621746 |
| 7 | Kimi K2.5 (Thinking) | moonshot | 1283.7133 | votes=275；license=Modified MIT；variance=268.05906798051154 |
| 8 | Gemini 2.5 Pro | google | 1282.8091 | votes=915；license=Proprietary；variance=130.4852667058402 |
| 9 | Claude Opus 4.7 (High) | anthropic | 1276.7159 | votes=154；license=Proprietary；variance=428.88739263580135 |
| 10 | Grok 4.20 Beta (Reasoning, 0309) | xai | 1275.5545 | votes=173；license=Proprietary；variance=436.20225243898386 |
| 11 | GLM-5.3-Flash | zai | 1274.7656 | votes=57；license=MIT；variance=1441.888902812715 |
| 12 | Claude Opus 4.6 | anthropic | 1274.6143 | votes=190；license=Proprietary；variance=383.2724418283581 |
| 13 | Claude Opus 4.6 (High) | anthropic | 1270.0926 | votes=125；license=Proprietary；variance=565.396877928389 |
| 14 | Qwen3.5-397B-A17B | alibaba | 1264.5036 | votes=230；license=Apache 2.0；variance=341.8036245734341 |
| 15 | GPT-5 (High) | openai | 1262.5702 | votes=432；license=Proprietary；variance=239.96093095810107 |
| 16 | Grok 4.20 Multi-Agent Beta (0309) | xai | 1261.6572 | votes=170；license=Proprietary；variance=471.096582974141 |
| 17 | Gemini 2.5 Flash | google | 1251.3593 | votes=628；license=Proprietary；variance=149.82491281790487 |
| 18 | Grok 4.1 Fast (Reasoning) | xai | 1249.714 | votes=117；license=Proprietary；variance=669.0434611336938 |
| 19 | GPT-5.4 | openai | 1247.3368 | votes=137；license=Proprietary；variance=555.3572973594338 |
| 20 | Qwen3-VL-235B-A22B-Instruct | alibaba | 1245.5386 | votes=152；license=Apache 2.0；variance=457.04158949795846 |
| 21 | GPT-5.2 Chat (20260210) | openai | 1245.0589 | votes=138；license=Proprietary；variance=607.8968626473969 |
| 22 | ChatGPT-4o Latest (20250326) | openai | 1245.0102 | votes=296；license=Proprietary；variance=264.6895783700759 |
| 23 | GLM-5V-Turbo | zai | 1237.8444 | votes=244；license=Proprietary；variance=356.3287712742402 |
| 24 | o3 (2025-04-16) | openai | 1233.7618 | votes=493；license=Proprietary；variance=236.25799366188713 |
| 25 | GPT-5.2 (High) | openai | 1231.1369 | votes=168；license=Proprietary；variance=441.2293296696501 |
| 26 | GPT-5.1 (High) | openai | 1231.0988 | votes=112；license=Proprietary；variance=637.355211838965 |
| 27 | Gemma 4 31B | google | 1226.1532 | votes=374；license=Apache 2.0；variance=207.9587669472158 |
| 28 | GPT-5 mini (High) | openai | 1226.0555 | votes=282；license=Proprietary；variance=333.7022542298168 |
| 29 | Claude Opus 4.7 | anthropic | 1225.0795 | votes=156；license=Proprietary；variance=479.5123950915233 |
| 30 | GPT-5.5 (High) | openai | 1224.4779 | votes=138；license=Proprietary；variance=554.5647678664548 |

---

### LMArena 视觉理解·幽默

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision, category=humor, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 102 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Muse Spark | meta | 1344.4754 | votes=237；license=Proprietary；variance=411.536036998202 |
| 2 | Claude Fable 5 (High) | anthropic | 1342.898 | votes=643；license=Proprietary；variance=154.58372846868818 |
| 3 | Gemini 3 Pro | google | 1338.3222 | votes=611；license=Proprietary；variance=158.46002968158322 |
| 4 | Gemini 3.1 Pro Preview | google | 1323.4646 | votes=1982；license=Proprietary；variance=50.16233614231727 |
| 5 | Claude Fable 5.1 (Max) | anthropic | 1321.913 | votes=268；license=Proprietary；variance=335.29884689776856 |
| 6 | Gemini 3.5 Flash (Medium) | google | 1321.3878 | votes=641；license=Proprietary；variance=156.36399219883742 |
| 7 | Gemini 3.8 Flash (High) | google | 1318.2843 | votes=310；license=Proprietary；variance=305.3621970912521 |
| 8 | Gemini 3.5 Flash (High) | google | 1318.0373 | votes=674；license=Proprietary；variance=144.46586489591897 |
| 9 | Claude Opus 4.6 | anthropic | 1314.4526 | votes=1028；license=Proprietary；variance=97.81339439183378 |
| 10 | Claude Opus 4.6 (High) | anthropic | 1312.9722 | votes=865；license=Proprietary；variance=114.78535423421305 |
| 11 | Claude Opus 4.7 (High) | anthropic | 1308.8665 | votes=889；license=Proprietary；variance=113.13507365453377 |
| 12 | Claude Opus 4.7 | anthropic | 1306.805 | votes=922；license=Proprietary；variance=101.92628906611345 |
| 13 | Qwen3.8-Max | alibaba | 1306.0765 | votes=447；license=Proprietary；variance=215.35305885236852 |
| 14 | Gemini 3.7 Flash (High) | google | 1298.9765 | votes=300；license=Proprietary；variance=324.7317747882375 |
| 15 | Muse Spark 1.1 | meta | 1292.2391 | votes=646；license=Proprietary；variance=148.6797877116809 |
| 16 | GPT-5.5 (High) | openai | 1291.2574 | votes=1175；license=Proprietary；variance=81.6779498244932 |
| 17 | Gemini 3 Flash | google | 1290.7795 | votes=1437；license=Proprietary；variance=66.20915375845529 |
| 18 | Claude Opus 5 (High) | anthropic | 1289.5414 | votes=1010；license=Proprietary；variance=96.92382526358597 |
| 19 | GLM-5.3-Flash | zai | 1286.731 | votes=1350；license=MIT；variance=75.28767390407154 |
| 20 | GPT-5.4 (High) | openai | 1284.371 | votes=1242；license=Proprietary；variance=79.90835425455195 |
| 21 | Kimi K2.5 (Thinking) | moonshot | 1283.8034 | votes=1080；license=Modified MIT；variance=85.48824198898399 |
| 22 | Gemini 3.6 Flash (High) | google | 1283.7345 | votes=522；license=Proprietary；variance=186.0116802009646 |
| 23 | Claude Opus 4.8 (High) | anthropic | 1281.2145 | votes=765；license=Proprietary；variance=126.96615028713612 |
| 24 | Claude Opus 4.8 | anthropic | 1280.794 | votes=807；license=Proprietary；variance=123.0331499141949 |
| 25 | Kimi K2.6 | moonshot | 1279.7097 | votes=591；license=Modified MIT；variance=156.23622808308644 |
| 26 | Grok 4.20 Multi-Agent Beta (0309) | xai | 1279.0984 | votes=934；license=Proprietary；variance=104.60111428209417 |
| 27 | Gemma 4 31B | google | 1278.9496 | votes=1738；license=Apache 2.0；variance=54.07693349096037 |
| 28 | Gemini 3 Flash (Minimal) | google | 1278.2756 | votes=1390；license=Proprietary；variance=69.26970162181108 |
| 29 | Grok 4.20 Beta (Reasoning, 0309) | xai | 1278.0758 | votes=1003；license=Proprietary；variance=98.84102746686617 |
| 30 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1276.1941 | votes=194；license=MIT；variance=465.356735037836 |

---

### LMArena 视觉理解·图像描述

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision, category=captioning, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 34 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 3.1 Pro Preview | google | 1342.318 | votes=138；license=Proprietary；variance=603.7485118183201 |
| 2 | Gemini 3 Pro | google | 1325.4363 | votes=218；license=Proprietary；variance=327.1844823439333 |
| 3 | Gemini 2.5 Pro | google | 1303.2129 | votes=795；license=Proprietary；variance=133.60478176166342 |
| 4 | Gemma 4 26B A4B | google | 1294.7133 | votes=63；license=Apache 2.0；variance=1273.4548531474732 |
| 5 | Gemini 3 Flash | google | 1282.6072 | votes=190；license=Proprietary；variance=392.0808673874387 |
| 6 | Qwen3-VL-235B-A22B-Instruct | alibaba | 1281.512 | votes=146；license=Apache 2.0；variance=516.4520192723279 |
| 7 | Gemini 2.5 Flash | google | 1276.1337 | votes=581；license=Proprietary；variance=155.59797280125622 |
| 8 | GPT-5.2 (High) | openai | 1265.9528 | votes=94；license=Proprietary；variance=878.1128412288928 |
| 9 | Kimi K2.5 (Thinking) | moonshot | 1258.8392 | votes=124；license=Modified MIT；variance=608.1432950884151 |
| 10 | GLM-5V-Turbo | zai | 1255.2561 | votes=52；license=Proprietary；variance=1381.9836691665885 |
| 11 | Gemini 3.1 Flash-Lite Preview | google | 1252.1846 | votes=72；license=Proprietary；variance=1086.1987047523185 |
| 12 | GPT-5.1 (High) | openai | 1251.7521 | votes=101；license=Proprietary；variance=798.1922234897083 |
| 13 | Grok 4 (0709) | xai | 1245.3769 | votes=351；license=Proprietary；variance=298.73482467475577 |
| 14 | Gemini 3 Flash (Minimal) | google | 1242.0653 | votes=172；license=Proprietary；variance=479.1202449376096 |
| 15 | Qwen3.5-397B-A17B | alibaba | 1228.4786 | votes=78；license=Apache 2.0；variance=838.9152352466946 |
| 16 | ChatGPT-4o Latest (20250326) | openai | 1225.361 | votes=272；license=Proprietary；variance=329.790361850625 |
| 17 | GPT-5 mini (High) | openai | 1215.8501 | votes=282；license=Proprietary；variance=347.7292343561646 |
| 18 | Gemma 4 31B | google | 1215.7542 | votes=105；license=Apache 2.0；variance=759.6508169605357 |
| 19 | GPT-5 Chat | openai | 1212.5936 | votes=374；license=Proprietary；variance=261.8067348003565 |
| 20 | o3 (2025-04-16) | openai | 1210.536 | votes=539；license=Proprietary；variance=199.10011797033388 |
| 21 | GPT-4.1 (2025-04-14) | openai | 1207.6503 | votes=421；license=Proprietary；variance=251.7737432139172 |
| 22 | o4-mini (2025-04-16) | openai | 1204.0414 | votes=421；license=Proprietary；variance=230.30704146309287 |
| 23 | GPT-5 (High) | openai | 1202.8699 | votes=355；license=Proprietary；variance=268.2541224451887 |
| 24 | Gemini 2.5 Flash-Lite Preview (Thinking, 06-17) | google | 1184.0568 | votes=384；license=Proprietary；variance=259.6286107188779 |
| 25 | GPT-4.1 mini (2025-04-14) | openai | 1173.0835 | votes=393；license=Proprietary；variance=271.2985193412791 |
| 26 | GPT-5.2 | openai | 1168.6723 | votes=106；license=Proprietary；variance=790.9993367147398 |
| 27 | Qwen3.5-27B | alibaba | 1168.1606 | votes=61；license=Apache 2.0；variance=1713.4963472214765 |
| 28 | GPT-5.1 | openai | 1165.331 | votes=123；license=Proprietary；variance=621.8495153284991 |
| 29 | Mistral Small 3.1 24B Instruct (2503) | mistral | 1152.9671 | votes=258；license=Apache 2.0；variance=385.5763167367667 |
| 30 | Gemma 3 27B IT | google | 1151.352 | votes=258；license=Gemma；variance=388.4174215304304 |

---

### LMArena 视觉理解·视觉创意写作

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision, category=creative_writing_vision, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 106 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 3 Pro | google | 1342.4854 | votes=1096；license=Proprietary；variance=93.6547311306661 |
| 2 | Claude Fable 5 (High) | anthropic | 1340.1454 | votes=1258；license=Proprietary；variance=83.6262223000795 |
| 3 | Claude Opus 4.6 (High) | anthropic | 1331.9868 | votes=1403；license=Proprietary；variance=73.66502039997688 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1328.3269 | votes=641；license=Proprietary；variance=164.08805426289763 |
| 5 | Claude Opus 4.7 (High) | anthropic | 1326.8444 | votes=1450；license=Proprietary；variance=68.99275599080582 |
| 6 | Muse Spark | meta | 1326.3456 | votes=348；license=Proprietary；variance=277.17507529366804 |
| 7 | Gemini 3.1 Pro Preview | google | 1324.1381 | votes=3414；license=Proprietary；variance=31.374708699466428 |
| 8 | Gemini 3.7 Flash (High) | google | 1323.2805 | votes=683；license=Proprietary；variance=153.43994344966896 |
| 9 | Claude Opus 4.7 | anthropic | 1322.5419 | votes=1454；license=Proprietary；variance=69.80636054105302 |
| 10 | Claude Opus 4.6 | anthropic | 1319.8535 | votes=1729；license=Proprietary；variance=59.72428788312863 |
| 11 | Gemini 3.8 Flash (High) | google | 1318.5455 | votes=723；license=Proprietary；variance=143.70182826718298 |
| 12 | Claude Opus 5.5 (High) | anthropic | 1318.0058 | votes=426；license=Proprietary；variance=240.4912431549341 |
| 13 | Gemini 3 Flash | google | 1315.1248 | votes=2960；license=Proprietary；variance=37.61050640462696 |
| 14 | Qwen3.8-Max | alibaba | 1312.0456 | votes=744；license=Proprietary；variance=126.62165416268195 |
| 15 | Muse Spark 1.3 (Max) | meta | 1309.5446 | votes=693；license=Proprietary；variance=144.79406635540175 |
| 16 | Claude Opus 5 (High) | anthropic | 1308.2955 | votes=1811；license=Proprietary；variance=58.181036554577425 |
| 17 | GPT-5.5 (High) | openai | 1303.7486 | votes=2190；license=Proprietary；variance=47.11679471569741 |
| 18 | Claude Opus 4.8 (High) | anthropic | 1300.6833 | votes=1394；license=Proprietary；variance=72.99014336703314 |
| 19 | Gemini 3.5 Flash (Medium) | google | 1299.4886 | votes=1287；license=Proprietary；variance=79.16051141222805 |
| 20 | Gemini 3.5 Flash (High) | google | 1297.7421 | votes=1307；license=Proprietary；variance=78.72786056341981 |
| 21 | Gemini 3 Flash (Minimal) | google | 1295.9662 | votes=2481；license=Proprietary；variance=41.40539793939196 |
| 22 | Claude Opus 4.8 | anthropic | 1292.1711 | votes=1401；license=Proprietary；variance=73.33788065249519 |
| 23 | GPT-5.5 | openai | 1290.2773 | votes=2269；license=Proprietary；variance=44.02723663581574 |
| 24 | Grok 4.5 | xai | 1290.1737 | votes=1235；license=Proprietary；variance=83.98029008733617 |
| 25 | GPT-5.6 Sol (xHigh) | openai | 1286.1408 | votes=1156；license=Proprietary；variance=88.44949084366196 |
| 26 | Gemma 4 31B | google | 1285.9498 | votes=2875；license=Apache 2.0；variance=35.083617737244516 |
| 27 | GPT-6.1 Sol (Max) | openai | 1285.515 | votes=392；license=Proprietary；variance=257.5721220662485 |
| 28 | GPT-5.4 (High) | openai | 1285.2871 | votes=2263；license=Proprietary；variance=45.87670524802972 |
| 29 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1284.8103 | votes=369；license=MIT；variance=263.8108948927601 |
| 30 | Muse Spark 1.3 (xHigh) | meta | 1284.397 | votes=697；license=Proprietary；variance=143.2302387955481 |

---

### LMArena 视觉理解·创意写作

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-01-09　|　**⚠️ 陈旧**（距今 306 天，该榜疑似已停更）　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision, category=creative_writing, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 34 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | gemini-3-pro | google | 1390.6395 | votes=766；license=Proprietary；variance=128.22535226025525 |
| 2 | ernie-5.0-preview-1220 | baidu | 1336.0759 | votes=176；license=Proprietary；variance=528.3356841195734 |
| 3 | gemini-3-flash | google | 1306.364 | votes=217；license=Proprietary；variance=411.4198686208417 |
| 4 | gpt-5.1 | openai | 1291.2643 | votes=411；license=Proprietary；variance=228.1689222343578 |
| 5 | gemini-2.5-flash-preview-09-2025 | google | 1288.6398 | votes=555；license=Proprietary；variance=158.7417829752322 |
| 6 | gpt-5.1-high | openai | 1282.4076 | votes=385；license=Proprietary；variance=238.1191071303689 |
| 7 | gemini-2.5-pro | google | 1277.3618 | votes=2418；license=Proprietary；variance=49.81089794169208 |
| 8 | grok-4-0709 | xai | 1265.3412 | votes=1461；license=Proprietary；variance=68.68976030379199 |
| 9 | claude-opus-4-20250514 | anthropic | 1253.4277 | votes=192；license=Proprietary；variance=277.63340504645186 |
| 10 | gemini-2.5-flash | google | 1253.0548 | votes=1745；license=Proprietary；variance=56.907331355082775 |
| 11 | chatgpt-4o-latest-20250326 | openai | 1247.8428 | votes=1047；license=Proprietary；variance=85.56085553135385 |
| 12 | gpt-5-chat | openai | 1239.4803 | votes=1518；license=Proprietary；variance=64.43109389650418 |
| 13 | qwen3-vl-235b-a22b-thinking | alibaba | 1229.905 | votes=219；license=Apache 2.0；variance=379.6689152085402 |
| 14 | qwen3-vl-235b-a22b-instruct | alibaba | 1224.788 | votes=690；license=Apache 2.0；variance=125.30800259762144 |
| 15 | mistral-medium-2508 | mistral | 1223.0594 | votes=1365；license=Proprietary；variance=70.16443140032244 |
| 16 | gpt-4.1-2025-04-14 | openai | 1222.9033 | votes=1432；license=Proprietary；variance=68.79261433223171 |
| 17 | gemini-2.5-flash-lite-preview-09-2025-no-thinking | google | 1220.0984 | votes=565；license=Proprietary；variance=153.27824454665455 |
| 18 | gemini-2.0-flash-001 | google | 1205.2592 | votes=292；license=Proprietary；variance=287.78932808218514 |
| 19 | o3-2025-04-16 | openai | 1197.1886 | votes=1880；license=Proprietary；variance=51.91894139993967 |
| 20 | claude-sonnet-4-20250514 | anthropic | 1191.3322 | votes=156；license=Proprietary；variance=405.9884157702649 |
| 21 | gpt-5-high | openai | 1188.8296 | votes=1615；license=Proprietary；variance=61.943701331553854 |
| 22 | gemini-2.5-flash-lite-preview-06-17-thinking | google | 1188.35 | votes=1311；license=Proprietary；variance=76.67961111652627 |
| 23 | mistral-small-2506 | mistral | 1185.3067 | votes=442；license=Apache 2.0；variance=204.39213312939864 |
| 24 | qwen-vl-max-2025-08-13 | alibaba | 1183.4469 | votes=191；license=Proprietary；variance=465.5037203763859 |
| 25 | gemma-3-27b-it | google | 1182.1307 | votes=732；license=Gemma；variance=120.10830868454175 |
| 26 | gpt-5-mini-high | openai | 1181.311 | votes=1108；license=Proprietary；variance=85.9194625332727 |
| 27 | hunyuan-vision-1.5-thinking | tencent | 1175.7065 | votes=275；license=Proprietary；variance=334.7230019582457 |
| 28 | mistral-medium-2505 | mistral | 1168.6357 | votes=518；license=Proprietary；variance=157.93397027080243 |
| 29 | gpt-4.1-mini-2025-04-14 | openai | 1164.8895 | votes=1276；license=Proprietary；variance=79.60521239236623 |
| 30 | o4-mini-2025-04-16 | openai | 1161.1014 | votes=1414；license=Proprietary；variance=67.6767568400255 |

---

### LMArena 视觉理解·风格控制·综合

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision_style_control, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 167 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5 (High) | anthropic | 1309.4078 | votes=15749；license=Proprietary；variance=12.224737425686735 |
| 2 | Qwen3.8-Max | alibaba | 1299.533 | votes=9958；license=Proprietary；variance=14.34462457244151 |
| 3 | Claude Opus 4.7 | anthropic | 1298.7966 | votes=23806；license=Proprietary；variance=11.196886769655396 |
| 4 | Claude Opus 4.6 (High) | anthropic | 1298.6724 | votes=22250；license=Proprietary；variance=10.575491816192137 |
| 5 | Claude Opus 4.7 (High) | anthropic | 1297.9132 | votes=22718；license=Proprietary；variance=11.0781762450767 |
| 6 | Claude Opus 5.5 (High) | anthropic | 1295.6406 | votes=4826；license=Proprietary；variance=25.312052952321526 |
| 7 | Gemini 3.7 Flash (High) | google | 1294.0793 | votes=7062；license=Proprietary；variance=18.596218340965848 |
| 8 | Muse Spark | meta | 1293.9455 | votes=5866；license=Proprietary；variance=21.3734694643712 |
| 9 | Claude Opus 4.6 | anthropic | 1293.2264 | votes=26784；license=Proprietary；variance=10.155555196426128 |
| 10 | GPT-6.1 Sol (Max) | openai | 1292.7852 | votes=3994；license=Proprietary；variance=28.82452326358744 |
| 11 | Gemini 3.8 Flash (High) | google | 1292.5331 | votes=7683；license=Proprietary；variance=17.496700950457797 |
| 12 | Muse Spark 1.2 (xHigh) | meta | 1292.1507 | votes=1945；license=Proprietary；variance=53.274357036170905 |
| 13 | Muse Spark 1.3 (Max) | meta | 1290.4238 | votes=7785；license=Proprietary；variance=17.003092628654066 |
| 14 | Muse Spark 1.3 (xHigh) | meta | 1289.7701 | votes=7582；license=Proprietary；variance=17.571663502085627 |
| 15 | Gemini 3 Pro | google | 1289.2166 | votes=13619；license=Proprietary；variance=14.164121428213917 |
| 16 | Claude Fable 5.1 (Max) | anthropic | 1288.3759 | votes=6344；license=Proprietary；variance=19.209359824693042 |
| 17 | GPT-5.6 Sol (xHigh) | openai | 1287.7535 | votes=12571；license=Proprietary；variance=13.212137747297353 |
| 18 | Claude Opus 4.8 (High) | anthropic | 1286.2872 | votes=18370；license=Proprietary；variance=10.769859767789567 |
| 19 | Claude Opus 5 (High) | anthropic | 1285.1426 | votes=19766；license=Proprietary；variance=10.861771356867271 |
| 20 | GPT-6 Astra (Max) | openai | 1284.8173 | votes=5565；license=Proprietary；variance=21.775917326459965 |
| 21 | GPT-5.5 | openai | 1284.5874 | votes=30436；license=Proprietary；variance=8.291091901375317 |
| 22 | GPT-5.5 (High) | openai | 1282.9514 | votes=28727；license=Proprietary；variance=8.466357823212089 |
| 23 | GPT-5.4 (High) | openai | 1282.2234 | votes=32402；license=Proprietary；variance=8.279043533872736 |
| 24 | Gemini 3.5 Flash (Medium) | google | 1282.0574 | votes=15724；license=Proprietary；variance=11.278349727334957 |
| 25 | Grok 4.5 | xai | 1280.6885 | votes=14290；license=Proprietary；variance=12.079888607978601 |
| 26 | Gemini 3.1 Pro Preview | google | 1280.2899 | votes=48690；license=Proprietary；variance=6.541091894495813 |
| 27 | Gemini 3.5 Flash (High) | google | 1280.2261 | votes=15644；license=Proprietary；variance=11.3798295217244 |
| 28 | Gemini 3.6 Flash (High) | google | 1280.0478 | votes=10604；license=Proprietary；variance=14.648729861977614 |
| 29 | Muse Spark 1.1 | meta | 1278.772 | votes=13659；license=Proprietary；variance=12.077385953173104 |
| 30 | Claude Opus 4.8 | anthropic | 1278.731 | votes=18889；license=Proprietary；variance=10.850203131115583 |

---

### LMArena 视觉理解·风格控制·英文

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision_style_control, category=english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 167 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5 (High) | anthropic | 1304.488 | votes=6197；license=Proprietary；variance=23.249969995208346 |
| 2 | Claude Opus 4.7 (High) | anthropic | 1301.9535 | votes=9692；license=Proprietary；variance=19.48424222684313 |
| 3 | Claude Opus 4.7 | anthropic | 1301.2717 | votes=10022；license=Proprietary；variance=19.12053068284133 |
| 4 | Claude Opus 4.6 (High) | anthropic | 1301.181 | votes=9224；license=Proprietary；variance=19.730414396019388 |
| 5 | Claude Opus 4.6 | anthropic | 1295.1071 | votes=11311；license=Proprietary；variance=18.13634836983507 |
| 6 | Qwen3.8-Max | alibaba | 1294.9037 | votes=3284；license=Proprietary；variance=33.80650500973382 |
| 7 | Muse Spark | meta | 1290.2625 | votes=2428；license=Proprietary；variance=45.171940364151716 |
| 8 | GPT-6 Astra (Max) | openai | 1289.7445 | votes=1840；license=Proprietary；variance=58.23713475708632 |
| 9 | Claude Opus 5.5 (High) | anthropic | 1288.819 | votes=1560；license=Proprietary；variance=70.9835472198748 |
| 10 | Gemini 3.8 Flash (High) | google | 1288.7566 | votes=2537；license=Proprietary；variance=45.12468393874999 |
| 11 | Gemini 3.7 Flash (High) | google | 1288.329 | votes=2407；license=Proprietary；variance=46.59870321891081 |
| 12 | GPT-5.6 Sol (xHigh) | openai | 1287.8228 | votes=4267；license=Proprietary；variance=28.499015408713557 |
| 13 | GPT-6.1 Sol (Max) | openai | 1286.9585 | votes=1326；license=Proprietary；variance=80.4471358763446 |
| 14 | Claude Sonnet 4.6 | anthropic | 1282.1462 | votes=11532；license=Proprietary；variance=17.837718005779095 |
| 15 | Claude Opus 4.8 | anthropic | 1282.0083 | votes=7331；license=Proprietary；variance=21.53339150466059 |
| 16 | GPT-5.5 (High) | openai | 1281.6653 | votes=11319；license=Proprietary；variance=16.419837311169154 |
| 17 | GPT-5.5 | openai | 1281.1208 | votes=11926；license=Proprietary；variance=16.173941079402933 |
| 18 | Muse Spark 1.3 (xHigh) | meta | 1280.8649 | votes=2534；license=Proprietary；variance=44.85667564732233 |
| 19 | GPT-5.2 Chat (20260210) | openai | 1280.7791 | votes=6378；license=Proprietary；variance=22.10853392872196 |
| 20 | Claude Fable 5.1 (Max) | anthropic | 1279.6344 | votes=2224；license=Proprietary；variance=47.45036492490274 |
| 21 | Claude Opus 4.8 (High) | anthropic | 1279.619 | votes=7231；license=Proprietary；variance=21.279166874103872 |
| 22 | Muse Spark 1.3 (Max) | meta | 1279.4227 | votes=2666；license=Proprietary；variance=42.41492162931137 |
| 23 | GPT-5.4 (High) | openai | 1278.8184 | votes=12692；license=Proprietary；variance=15.981976882228095 |
| 24 | GPT-5.5 Instant | openai | 1278.4919 | votes=3325；license=Proprietary；variance=38.50177213300542 |
| 25 | Dola Seed 2.0 Pro | bytedance | 1277.8518 | votes=4042；license=Proprietary；variance=29.95863271115857 |
| 26 | GPT-5.4 | openai | 1277.4388 | votes=9572；license=Proprietary；variance=19.999468996405025 |
| 27 | Claude Opus 5 (High) | anthropic | 1277.2613 | votes=6887；license=Proprietary；variance=21.530911778375515 |
| 28 | Gemini 3.5 Flash (High) | google | 1276.9527 | votes=5591；license=Proprietary；variance=23.905706889928787 |
| 29 | Muse Spark 1.1 | meta | 1274.9947 | votes=4551；license=Proprietary；variance=26.868851886420305 |
| 30 | Gemini 3 Pro | google | 1274.6371 | votes=4709；license=Proprietary；variance=27.972756032865686 |

---

### LMArena 视觉理解·风格控制·中文

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision_style_control, category=chinese, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 135 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 3.8 Flash (High) | google | 1375.9779 | votes=364；license=Proprietary；variance=270.2769636252313 |
| 2 | Claude Sonnet 5.5 (xHigh) | anthropic | 1369.6286 | votes=250；license=Proprietary；variance=357.07320097783037 |
| 3 | Gemini 3.7 Flash (High) | google | 1364.351 | votes=401；license=Proprietary；variance=241.4770925584765 |
| 4 | Claude Opus 5 (High) | anthropic | 1362.7496 | votes=1175；license=Proprietary；variance=95.41104712651014 |
| 5 | Claude Fable 5 (High) | anthropic | 1361.1791 | votes=843；license=Proprietary；variance=126.56895531949131 |
| 6 | Claude Fable 5.1 (Max) | anthropic | 1355.1058 | votes=356；license=Proprietary；variance=269.31273434832804 |
| 7 | Claude Opus 4.6 (High) | anthropic | 1349.4187 | votes=1484；license=Proprietary；variance=81.75938380307906 |
| 8 | GPT-6.1 Sol (Max) | openai | 1348.8858 | votes=180；license=Proprietary；variance=514.6236782333602 |
| 9 | Muse Spark 1.3 (xHigh) | meta | 1347.8965 | votes=391；license=Proprietary；variance=241.56702085333026 |
| 10 | Claude Opus 5.5 (High) | anthropic | 1347.6026 | votes=233；license=Proprietary；variance=390.0293444529547 |
| 11 | Claude Opus 4.6 | anthropic | 1347.0597 | votes=1673；license=Proprietary；variance=76.14928001495083 |
| 12 | Claude Opus 4.7 | anthropic | 1347.0462 | votes=1536；license=Proprietary；variance=77.86436632923213 |
| 13 | Qwen3.8-Max | alibaba | 1346.0417 | votes=543；license=Proprietary；variance=171.53157182674383 |
| 14 | Gemini 3.5 Flash (Medium) | google | 1344.2513 | votes=918；license=Proprietary；variance=114.12067101907658 |
| 15 | Muse Spark 1.3 (Max) | meta | 1342.5247 | votes=404；license=Proprietary；variance=236.76780166685745 |
| 16 | Gemini 3 Pro | google | 1341.7008 | votes=1687；license=Proprietary；variance=74.90480571840764 |
| 17 | Gemini 3.5 Flash (High) | google | 1340.1719 | votes=980；license=Proprietary；variance=113.53421762176315 |
| 18 | Muse Spark 1.1 | meta | 1337.6398 | votes=827；license=Proprietary；variance=123.86628127974255 |
| 19 | Gemini 3.1 Pro Preview | google | 1336.7066 | votes=3273；license=Proprietary；variance=43.9536856902522 |
| 20 | GLM-5.3-Flash | zai | 1335.6335 | votes=1422；license=MIT；variance=81.34780376623146 |
| 21 | Claude Opus 4.7 (High) | anthropic | 1334.8308 | votes=1386；license=Proprietary；variance=85.38305132927702 |
| 22 | Muse Spark | meta | 1333.0555 | votes=493；license=Proprietary；variance=207.33926103642276 |
| 23 | Gemini 3.6 Flash (High) | google | 1332.4665 | votes=633；license=Proprietary；variance=154.38958346636096 |
| 24 | Claude Opus 4.8 | anthropic | 1332.2871 | votes=1137；license=Proprietary；variance=97.54211081264896 |
| 25 | GPT-6 Astra (Max) | openai | 1331.6931 | votes=345；license=Proprietary；variance=281.7382113266027 |
| 26 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1331.49 | votes=225；license=MIT；variance=420.65021658539007 |
| 27 | MiMo-V2.6-Flash | xiaomi | 1330.2427 | votes=323；license=MIT；variance=305.509176809289 |
| 28 | Claude Opus 4.8 (High) | anthropic | 1330.225 | votes=1038；license=Proprietary；variance=104.65651861184291 |
| 29 | GPT-5.5 | openai | 1328.5141 | votes=1880；license=Proprietary；variance=68.42620765808677 |
| 30 | Kimi K2.6 | moonshot | 1325.5215 | votes=1026；license=Modified MIT；variance=109.63146438218874 |

---

### LMArena 视觉理解·风格控制·OCR

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision_style_control, category=ocr, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 123 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5 (High) | anthropic | 1326.0887 | votes=11230；license=Proprietary；variance=13.071880490039604 |
| 2 | Qwen3.8-Max | alibaba | 1315.8902 | votes=6896；license=Proprietary；variance=16.44111632120562 |
| 3 | Gemini 3.8 Flash (High) | google | 1315.5225 | votes=5232；license=Proprietary；variance=21.59760984151094 |
| 4 | Claude Opus 4.7 | anthropic | 1314.2799 | votes=17192；license=Proprietary；variance=11.453670372595422 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1313.1694 | votes=15877；license=Proprietary；variance=11.188486719820308 |
| 6 | Claude Opus 5.5 (High) | anthropic | 1311.8033 | votes=3354；license=Proprietary；variance=32.828818670148095 |
| 7 | Claude Opus 4.6 | anthropic | 1311.2374 | votes=19369；license=Proprietary；variance=10.353324124781235 |
| 8 | Claude Opus 4.7 (High) | anthropic | 1310.7262 | votes=16361；license=Proprietary；variance=11.352102984560126 |
| 9 | Gemini 3.7 Flash (High) | google | 1308.3146 | votes=4848；license=Proprietary；variance=22.68017825395358 |
| 10 | Muse Spark 1.3 (Max) | meta | 1307.3911 | votes=5379；license=Proprietary；variance=20.860492433032093 |
| 11 | Muse Spark 1.2 (xHigh) | meta | 1305.425 | votes=1339；license=Proprietary；variance=74.3348033125202 |
| 12 | Claude Fable 5.1 (Max) | anthropic | 1303.4544 | votes=4359；license=Proprietary；variance=23.75389679318719 |
| 13 | Muse Spark | meta | 1302.6928 | votes=4221；license=Proprietary；variance=25.725122845818184 |
| 14 | Muse Spark 1.3 (xHigh) | meta | 1302.5077 | votes=5131；license=Proprietary；variance=21.76617370179215 |
| 15 | Gemini 3 Pro | google | 1302.2828 | votes=8314；license=Proprietary；variance=18.002993098763007 |
| 16 | GPT-6.1 Sol (Max) | openai | 1301.8602 | votes=2792；license=Proprietary；variance=37.514613221138156 |
| 17 | Claude Opus 5 (High) | anthropic | 1300.3385 | votes=13641；license=Proprietary；variance=11.66546099151732 |
| 18 | Claude Opus 4.8 (High) | anthropic | 1299.9952 | votes=13057；license=Proprietary；variance=11.493744036915414 |
| 19 | Gemini 3.6 Flash (High) | google | 1298.7549 | votes=7204；license=Proprietary；variance=16.557772170865388 |
| 20 | Gemini 3.5 Flash (Medium) | google | 1298.4594 | votes=10837；license=Proprietary；variance=12.252500876720397 |
| 21 | GPT-5.6 Sol (xHigh) | openai | 1298.3801 | votes=8506；license=Proprietary；variance=14.87539050599306 |
| 22 | GPT-5.4 (High) | openai | 1297.8231 | votes=22922；license=Proprietary；variance=8.21054000931609 |
| 23 | GPT-5.5 (High) | openai | 1297.6866 | votes=20064；license=Proprietary；variance=8.512850359652104 |
| 24 | GPT-6 Astra (Max) | openai | 1297.4927 | votes=3823；license=Proprietary；variance=27.979844671503113 |
| 25 | GPT-5.5 | openai | 1296.5421 | votes=21456；license=Proprietary；variance=8.361167372474343 |
| 26 | Gemini 3.1 Pro Preview | google | 1295.2303 | votes=33843；license=Proprietary；variance=6.22494534262631 |
| 27 | Muse Spark 1.1 | meta | 1293.491 | votes=9341；license=Proprietary；variance=13.438587479264369 |
| 28 | Claude Opus 4.8 | anthropic | 1293.1315 | votes=13315；license=Proprietary；variance=11.555312224102664 |
| 29 | Claude Sonnet 4.6 | anthropic | 1290.3151 | votes=19813；license=Proprietary；variance=9.915306977400334 |
| 30 | Gemini 3.5 Flash (High) | google | 1290.2588 | votes=10816；license=Proprietary；variance=12.241826006626455 |

---

### LMArena 视觉理解·风格控制·图表理解

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision_style_control, category=diagram, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 123 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5 (High) | anthropic | 1349.0798 | votes=4211；license=Proprietary；variance=26.25740277473925 |
| 2 | Gemini 3.8 Flash (High) | google | 1342.627 | votes=1956；license=Proprietary；variance=54.59102538240871 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1338.5161 | votes=1183；license=Proprietary；variance=88.06463714655256 |
| 4 | Claude Opus 4.7 (High) | anthropic | 1332.8571 | votes=6237；license=Proprietary；variance=21.73188020813278 |
| 5 | Claude Opus 4.7 | anthropic | 1330.2874 | votes=6552；license=Proprietary；variance=21.07802015405578 |
| 6 | Claude Opus 4.6 | anthropic | 1329.9664 | votes=7221；license=Proprietary；variance=20.12770394799148 |
| 7 | Muse Spark 1.3 (Max) | meta | 1327.8663 | votes=1907；license=Proprietary；variance=54.3976439477272 |
| 8 | GPT-6.1 Sol (Max) | openai | 1327.6203 | votes=973；license=Proprietary；variance=102.49795668123042 |
| 9 | Claude Fable 5.1 (Max) | anthropic | 1325.9625 | votes=1476；license=Proprietary；variance=67.40581050063656 |
| 10 | Claude Opus 5 (High) | anthropic | 1325.6288 | votes=5029；license=Proprietary；variance=23.10747539038867 |
| 11 | Claude Opus 4.6 (High) | anthropic | 1323.7148 | votes=5976；license=Proprietary；variance=22.057818651400783 |
| 12 | Qwen3.8-Max | alibaba | 1321.7005 | votes=2487；license=Proprietary；variance=39.214806846359316 |
| 13 | GPT-5.5 | openai | 1320.3697 | votes=8220；license=Proprietary；variance=16.597498471027702 |
| 14 | GPT-5.6 Sol (xHigh) | openai | 1319.1512 | votes=3162；license=Proprietary；variance=32.88884688461512 |
| 15 | GPT-5.4 (High) | openai | 1318.7462 | votes=8668；license=Proprietary；variance=16.699052605437704 |
| 16 | Gemini 3.7 Flash (High) | google | 1318.4652 | votes=1767；license=Proprietary；variance=58.91166136237086 |
| 17 | Claude Opus 4.8 (High) | anthropic | 1317.6372 | votes=4897；license=Proprietary；variance=23.604687775015506 |
| 18 | Muse Spark 1.3 (xHigh) | meta | 1316.0971 | votes=1869；license=Proprietary；variance=55.73364278459663 |
| 19 | GPT-5.5 (High) | openai | 1315.2308 | votes=7668；license=Proprietary；variance=17.385021452850438 |
| 20 | GPT-6 Astra (Max) | openai | 1313.8509 | votes=1341；license=Proprietary；variance=74.50432780275698 |
| 21 | Muse Spark 1.2 (xHigh) | meta | 1313.121 | votes=540；license=Proprietary；variance=178.5903386002311 |
| 22 | GPT-5.4 | openai | 1312.9161 | votes=6201；license=Proprietary；variance=22.27779542642438 |
| 23 | Muse Spark | meta | 1312.2047 | votes=1597；license=Proprietary；variance=60.47035522756176 |
| 24 | Gemini 3.5 Flash (Medium) | google | 1312.0427 | votes=4016；license=Proprietary；variance=26.880858378860736 |
| 25 | GLM-5.3-Flash | zai | 1310.3043 | votes=7924；license=MIT；variance=16.154603057076553 |
| 26 | GPT-5.5 Instant | openai | 1310.2116 | votes=2196；license=Proprietary；variance=51.111410182806594 |
| 27 | Gemini 3.6 Flash (High) | google | 1310.0181 | votes=2689；license=Proprietary；variance=38.25432385979798 |
| 28 | Gemini 3.1 Pro Preview | google | 1309.1662 | votes=12784；license=Proprietary；variance=12.057923440037975 |
| 29 | Claude Sonnet 5.5 (xHigh) | anthropic | 1307.0387 | votes=1035；license=Proprietary；variance=95.3661222842283 |
| 30 | Grok 4.5 | xai | 1306.9621 | votes=3656；license=Proprietary；variance=28.863060682336368 |

---

### LMArena 视觉理解·风格控制·作业题

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision_style_control, category=homework, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 119 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-6.1 Sol (Max) | openai | 1356.3825 | votes=628；license=Proprietary；variance=152.2689438991912 |
| 2 | Claude Fable 5 (High) | anthropic | 1352.4825 | votes=1896；license=Proprietary；variance=52.48654734130661 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1344.1279 | votes=683；license=Proprietary；variance=143.7666217383302 |
| 4 | GPT-6 Astra (Max) | openai | 1336.9311 | votes=778；license=Proprietary；variance=119.29851020365007 |
| 5 | Gemini 3.8 Flash (High) | google | 1336.5413 | votes=1121；license=Proprietary；variance=85.36523194115807 |
| 6 | GPT-5.5 (High) | openai | 1335.0703 | votes=3791；license=Proprietary；variance=28.54916811313363 |
| 7 | Qwen3.8-Max | alibaba | 1334.4397 | votes=903；license=Proprietary；variance=98.76360729362055 |
| 8 | Claude Opus 4.8 (High) | anthropic | 1331.2303 | votes=2091；license=Proprietary；variance=47.567313593734944 |
| 9 | Claude Opus 4.7 (High) | anthropic | 1330.6711 | votes=3087；license=Proprietary；variance=35.008133815832146 |
| 10 | GPT-5.5 | openai | 1329.4277 | votes=3846；license=Proprietary；variance=28.45453534557302 |
| 11 | GPT-5.4 (High) | openai | 1329.1241 | votes=4252；license=Proprietary；variance=26.532010435223867 |
| 12 | Claude Fable 5.1 (Max) | anthropic | 1327.003 | votes=963；license=Proprietary；variance=95.65913486730982 |
| 13 | Claude Opus 4.7 | anthropic | 1325.2207 | votes=3246；license=Proprietary；variance=33.67487028171129 |
| 14 | Claude Opus 4.6 (High) | anthropic | 1324.5015 | votes=2841；license=Proprietary；variance=37.326959625368644 |
| 15 | Claude Opus 5 (High) | anthropic | 1322.3262 | votes=2201；license=Proprietary；variance=45.88091351115499 |
| 16 | Claude Opus 4.8 | anthropic | 1321.354 | votes=2244；license=Proprietary；variance=43.84051272901527 |
| 17 | GPT-5.6 Terra (xHigh) | openai | 1318.8798 | votes=1559；license=Proprietary；variance=61.024531920352445 |
| 18 | Claude Sonnet 5.5 (xHigh) | anthropic | 1316.6385 | votes=658；license=Proprietary；variance=141.5528261460065 |
| 19 | GPT-5.6 Sol (xHigh) | openai | 1315.1099 | votes=1365；license=Proprietary；variance=68.55801187014858 |
| 20 | Gemini 3.5 Flash (Medium) | google | 1314.0053 | votes=1807；license=Proprietary；variance=53.7133376818964 |
| 21 | Gemini 3.7 Flash (High) | google | 1313.3086 | votes=939；license=Proprietary；variance=99.34215282336352 |
| 22 | GLM-5.3-Flash | zai | 1311.5158 | votes=4537；license=MIT；variance=24.358008654600656 |
| 23 | GPT-6 Sol (Max) | openai | 1311.4961 | votes=825；license=Proprietary；variance=114.11721030079251 |
| 24 | Claude Opus 4.6 | anthropic | 1311.3183 | votes=3686；license=Proprietary；variance=31.07522939892191 |
| 25 | Gemini 3.1 Pro Preview | google | 1310.8569 | votes=6543；license=Proprietary；variance=17.89846696668167 |
| 26 | Muse Spark 1.3 (xHigh) | meta | 1310.1535 | votes=1051；license=Proprietary；variance=91.63897421724266 |
| 27 | Grok 4.7 (xHigh) | xai | 1309.5569 | votes=878；license=Proprietary；variance=104.2851570631436 |
| 28 | Gemini 3 Flash | google | 1308.7597 | votes=5224；license=Proprietary；variance=20.07330419077492 |
| 29 | Gemini 3 Pro | google | 1308.566 | votes=1776；license=Proprietary；variance=53.422386821111814 |
| 30 | Gemini 3.6 Flash (High) | google | 1307.4645 | votes=1211；license=Proprietary；variance=75.91179434370204 |

---

### LMArena 视觉理解·风格控制·实体识别

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision_style_control, category=entity_recognition, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 52 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 3 Pro | google | 1289.7839 | votes=248；license=Proprietary；variance=343.499494243798 |
| 2 | Gemini 3 Flash | google | 1289.4383 | votes=369；license=Proprietary；variance=229.199172902581 |
| 3 | Gemini 3.1 Pro Preview | google | 1281.9395 | votes=400；license=Proprietary；variance=214.65509263097096 |
| 4 | Gemini 3 Flash (Minimal) | google | 1273.3914 | votes=324；license=Proprietary；variance=239.857591730776 |
| 5 | Gemini 3.1 Flash-Lite Preview | google | 1269.8239 | votes=259；license=Proprietary；variance=293.1123845291239 |
| 6 | GPT-5 (High) | openai | 1262.3602 | votes=432；license=Proprietary；variance=289.10274051862365 |
| 7 | Gemini 2.5 Pro | google | 1250.2065 | votes=915；license=Proprietary；variance=131.38593985321333 |
| 8 | Claude Opus 4.7 (High) | anthropic | 1241.1941 | votes=154；license=Proprietary；variance=422.1680133986578 |
| 9 | GPT-5.2 Chat (20260210) | openai | 1237.9789 | votes=138；license=Proprietary；variance=603.8264683807048 |
| 10 | Claude Opus 4.6 | anthropic | 1237.3926 | votes=190；license=Proprietary；variance=402.6553462253482 |
| 11 | Grok 4.20 Beta (Reasoning, 0309) | xai | 1236.4807 | votes=173；license=Proprietary；variance=442.44687537584366 |
| 12 | Grok 4 (0709) | xai | 1236.2759 | votes=332；license=Proprietary；variance=338.06892498859776 |
| 13 | Claude Opus 4.6 (High) | anthropic | 1233.8622 | votes=125；license=Proprietary；variance=576.3708406790556 |
| 14 | o3 (2025-04-16) | openai | 1231.8362 | votes=493；license=Proprietary；variance=261.38267429348036 |
| 15 | GLM-5.3-Flash | zai | 1231.3648 | votes=57；license=MIT；variance=1406.5842292710784 |
| 16 | Kimi K2.5 (Thinking) | moonshot | 1230.8423 | votes=275；license=Modified MIT；variance=276.9348567825969 |
| 17 | GPT-5.1 (High) | openai | 1227.4743 | votes=112；license=Proprietary；variance=638.5452155609679 |
| 18 | Grok 4.20 Multi-Agent Beta (0309) | xai | 1223.4741 | votes=170；license=Proprietary；variance=476.8339097641425 |
| 19 | Gemini 2.5 Flash | google | 1220.7104 | votes=628；license=Proprietary；variance=153.10503285517 |
| 20 | o4-mini (2025-04-16) | openai | 1220.4636 | votes=388；license=Proprietary；variance=295.87683815187506 |
| 21 | ChatGPT-4o Latest (20250326) | openai | 1217.9461 | votes=296；license=Proprietary；variance=263.05676451589244 |
| 22 | GPT-5.5 (High) | openai | 1217.9323 | votes=138；license=Proprietary；variance=557.5261861044438 |
| 23 | Grok 4.1 Fast (Reasoning) | xai | 1214.4666 | votes=117；license=Proprietary；variance=668.2678343092257 |
| 24 | GPT-5 mini (High) | openai | 1212.4335 | votes=282；license=Proprietary；variance=422.4629175475841 |
| 25 | GPT-5.4 | openai | 1211.5216 | votes=137；license=Proprietary；variance=562.0962585234121 |
| 26 | Qwen3.5-397B-A17B | alibaba | 1210.8364 | votes=230；license=Apache 2.0；variance=348.6398443343399 |
| 27 | GPT-5.5 | openai | 1210.305 | votes=128；license=Proprietary；variance=656.0022197324831 |
| 28 | Grok 4.3 | xai | 1208.8211 | votes=152；license=Proprietary；variance=496.4786640460831 |
| 29 | GPT-5.2 (High) | openai | 1200.0289 | votes=168；license=Proprietary；variance=458.16513197327623 |
| 30 | GPT-5.4 mini (High) | openai | 1198.5945 | votes=185；license=Proprietary；variance=426.97776425054843 |

---

### LMArena 视觉理解·风格控制·幽默

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision_style_control, category=humor, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 102 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5 (High) | anthropic | 1326.2355 | votes=643；license=Proprietary；variance=154.10165356551363 |
| 2 | Muse Spark | meta | 1323.8537 | votes=237；license=Proprietary；variance=416.17477760061803 |
| 3 | Gemini 3 Pro | google | 1316.7946 | votes=611；license=Proprietary；variance=160.72024487471975 |
| 4 | Gemini 3.1 Pro Preview | google | 1300.8809 | votes=1982；license=Proprietary；variance=50.41587823895218 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1296.9673 | votes=865；license=Proprietary；variance=115.94446044824744 |
| 6 | Claude Opus 4.6 | anthropic | 1295.2999 | votes=1028；license=Proprietary；variance=98.22467295238778 |
| 7 | Gemini 3.8 Flash (High) | google | 1294.9725 | votes=310；license=Proprietary；variance=310.40551135514545 |
| 8 | Gemini 3.5 Flash (Medium) | google | 1294.1705 | votes=641；license=Proprietary；variance=157.31232845526714 |
| 9 | Claude Fable 5.1 (Max) | anthropic | 1293.7987 | votes=268；license=Proprietary；variance=340.8216595331673 |
| 10 | Qwen3.8-Max | alibaba | 1291.7145 | votes=447；license=Proprietary；variance=212.82575501622324 |
| 11 | Claude Opus 4.7 (High) | anthropic | 1289.9531 | votes=889；license=Proprietary；variance=113.87098502398419 |
| 12 | Gemini 3.5 Flash (High) | google | 1289.8607 | votes=674；license=Proprietary；variance=145.55152554493418 |
| 13 | Claude Opus 4.7 | anthropic | 1287.6626 | votes=922；license=Proprietary；variance=102.46916174952317 |
| 14 | GPT-5.5 Instant | openai | 1287.1715 | votes=241；license=Proprietary；variance=412.0775289196 |
| 15 | GPT-6.1 Sol (Max) | openai | 1286.63 | votes=187；license=Proprietary；variance=501.54115332038026 |
| 16 | GPT-6 Astra (Max) | openai | 1282.9178 | votes=239；license=Proprietary；variance=405.8473521826331 |
| 17 | GPT-5.5 (High) | openai | 1280.3107 | votes=1175；license=Proprietary；variance=82.5952287686054 |
| 18 | Muse Spark 1.1 | meta | 1278.7706 | votes=646；license=Proprietary；variance=150.80638661844733 |
| 19 | Gemini 3.7 Flash (High) | google | 1277.6425 | votes=300；license=Proprietary；variance=323.5270450424745 |
| 20 | Claude Opus 4.8 (High) | anthropic | 1269.4928 | votes=765；license=Proprietary；variance=128.5671115060461 |
| 21 | Gemini 3 Flash | google | 1268.9599 | votes=1437；license=Proprietary；variance=66.33367637386523 |
| 22 | Claude Opus 4.8 | anthropic | 1267.2048 | votes=807；license=Proprietary；variance=123.3205488814095 |
| 23 | Gemini 3.5 Flash-Lite | google | 1266.2493 | votes=501；license=Proprietary；variance=192.61168725473888 |
| 24 | GLM-5.3-Flash | zai | 1264.553 | votes=1350；license=MIT；variance=75.91814253969922 |
| 25 | GPT-5.4 (High) | openai | 1264.5495 | votes=1242；license=Proprietary；variance=83.401796728796 |
| 26 | GPT-5.5 | openai | 1264.4579 | votes=1224；license=Proprietary；variance=78.41497102030635 |
| 27 | Gemini 3.6 Flash (High) | google | 1264.4254 | votes=522；license=Proprietary；variance=188.40860991835797 |
| 28 | GPT-5.1 | openai | 1264.062 | votes=376；license=Proprietary；variance=265.9058627546518 |
| 29 | Gemini 3 Flash (Minimal) | google | 1262.9918 | votes=1390；license=Proprietary；variance=68.90762023661298 |
| 30 | Grok 4.20 Multi-Agent Beta (0309) | xai | 1262.3956 | votes=934；license=Proprietary；variance=105.73676596481657 |

---

### LMArena 视觉理解·风格控制·图像描述

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision_style_control, category=captioning, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 34 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 3.1 Pro Preview | google | 1278.4898 | votes=138；license=Proprietary；variance=598.6965830658595 |
| 2 | Gemini 3 Pro | google | 1276.2986 | votes=218；license=Proprietary；variance=360.1352190121181 |
| 3 | GPT-5.2 (High) | openai | 1261.5144 | votes=94；license=Proprietary；variance=863.5879943466779 |
| 4 | Gemini 2.5 Pro | google | 1250.0835 | votes=795；license=Proprietary；variance=143.38141792791734 |
| 5 | GPT-5.1 (High) | openai | 1248.5488 | votes=101；license=Proprietary；variance=794.9056916647377 |
| 6 | Gemma 4 26B A4B | google | 1236.6075 | votes=63；license=Apache 2.0；variance=1329.7242148522157 |
| 7 | Gemini 3 Flash | google | 1234.7365 | votes=190；license=Proprietary；variance=400.06616385247014 |
| 8 | Gemini 3.1 Flash-Lite Preview | google | 1218.4354 | votes=72；license=Proprietary；variance=1072.9394211989857 |
| 9 | ChatGPT-4o Latest (20250326) | openai | 1214.6404 | votes=272；license=Proprietary；variance=334.60796721995814 |
| 10 | GPT-4.1 (2025-04-14) | openai | 1211.1216 | votes=421；license=Proprietary；variance=268.97469255227537 |
| 11 | Qwen3-VL-235B-A22B-Instruct | alibaba | 1210.9249 | votes=146；license=Apache 2.0；variance=539.9055095153084 |
| 12 | Gemini 3 Flash (Minimal) | google | 1210.6207 | votes=172；license=Proprietary；variance=482.4109563117855 |
| 13 | Gemini 2.5 Flash | google | 1210.2906 | votes=581；license=Proprietary；variance=173.2691064865902 |
| 14 | Kimi K2.5 (Thinking) | moonshot | 1199.1276 | votes=124；license=Modified MIT；variance=611.1218656542088 |
| 15 | GPT-5 (High) | openai | 1195.4202 | votes=355；license=Proprietary；variance=347.3465790352714 |
| 16 | GPT-5 Chat | openai | 1195.158 | votes=374；license=Proprietary；variance=269.105768966352 |
| 17 | GPT-4.1 mini (2025-04-14) | openai | 1192.468 | votes=393；license=Proprietary；variance=303.85832336826724 |
| 18 | o4-mini (2025-04-16) | openai | 1185.0978 | votes=421；license=Proprietary；variance=260.33948570228864 |
| 19 | o3 (2025-04-16) | openai | 1183.4586 | votes=539；license=Proprietary；variance=232.1720725123741 |
| 20 | Gemini 2.5 Flash-Lite Preview (Thinking, 06-17) | google | 1182.43 | votes=384；license=Proprietary；variance=282.6710540849325 |
| 21 | GPT-5 mini (High) | openai | 1173.739 | votes=282；license=Proprietary；variance=479.2370208595209 |
| 22 | Qwen3.5-397B-A17B | alibaba | 1172.6347 | votes=78；license=Apache 2.0；variance=854.6307325121882 |
| 23 | Grok 4 (0709) | xai | 1170.5921 | votes=351；license=Proprietary；variance=354.91863967165483 |
| 24 | GLM-5V-Turbo | zai | 1170.5739 | votes=52；license=Proprietary；variance=1439.1168760078165 |
| 25 | Gemma 4 31B | google | 1167.6746 | votes=105；license=Apache 2.0；variance=782.8744619490345 |
| 26 | GPT-5.2 | openai | 1166.443 | votes=106；license=Proprietary；variance=810.8197907599264 |
| 27 | GPT-5.1 | openai | 1162.6854 | votes=123；license=Proprietary；variance=607.9469969161254 |
| 28 | Gemini 2.0 Flash (001) | google | 1150.1291 | votes=106；license=Proprietary；variance=952.0472433814043 |
| 29 | Mistral Small 3.1 24B Instruct (2503) | mistral | 1133.0853 | votes=258；license=Apache 2.0；variance=395.36970002054886 |
| 30 | Mistral Medium 3.1 (2508) | mistral | 1129.2417 | votes=401；license=Proprietary；variance=248.98357772812008 |

---

### LMArena 视觉理解·风格控制·视觉创意写作

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision_style_control, category=creative_writing_vision, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 106 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 3 Pro | google | 1325.9204 | votes=1096；license=Proprietary；variance=94.66108836999463 |
| 2 | Claude Fable 5 (High) | anthropic | 1321.3144 | votes=1258；license=Proprietary；variance=82.31891329253143 |
| 3 | Claude Opus 4.6 (High) | anthropic | 1309.2227 | votes=1403；license=Proprietary；variance=73.50089341094443 |
| 4 | Gemini 3.7 Flash (High) | google | 1303.9828 | votes=683；license=Proprietary；variance=156.66712746208833 |
| 5 | Claude Opus 4.7 (High) | anthropic | 1303.3288 | votes=1450；license=Proprietary；variance=68.86770147970931 |
| 6 | Muse Spark | meta | 1302.5175 | votes=348；license=Proprietary；variance=283.28845081398174 |
| 7 | Gemini 3.1 Pro Preview | google | 1300.2407 | votes=3414；license=Proprietary；variance=31.424721354220225 |
| 8 | Claude Opus 4.7 | anthropic | 1299.3933 | votes=1454；license=Proprietary；variance=69.7913703445795 |
| 9 | Claude Opus 4.6 | anthropic | 1297.7481 | votes=1729；license=Proprietary；variance=58.93431836427935 |
| 10 | Gemini 3 Flash | google | 1296.9461 | votes=2960；license=Proprietary；variance=37.85037033235778 |
| 11 | GPT-6.1 Sol (Max) | openai | 1295.4127 | votes=392；license=Proprietary；variance=266.8074538047061 |
| 12 | Gemini 3.8 Flash (High) | google | 1293.8134 | votes=723；license=Proprietary；variance=145.21242947085014 |
| 13 | GPT-5.6 Sol (xHigh) | openai | 1291.6482 | votes=1156；license=Proprietary；variance=90.37580094429667 |
| 14 | GPT-6 Astra (Max) | openai | 1290.5629 | votes=550；license=Proprietary；variance=188.45974906253 |
| 15 | Claude Opus 4.8 (High) | anthropic | 1288.783 | votes=1394；license=Proprietary；variance=73.78896803467747 |
| 16 | Qwen3.8-Max | alibaba | 1288.4386 | votes=744；license=Proprietary；variance=127.85401878212555 |
| 17 | Claude Fable 5.1 (Max) | anthropic | 1287.673 | votes=641；license=Proprietary；variance=166.76365719140514 |
| 18 | Muse Spark 1.3 (Max) | meta | 1287.55 | votes=693；license=Proprietary；variance=145.08450764701456 |
| 19 | Gemini 3 Flash (Minimal) | google | 1285.2054 | votes=2481；license=Proprietary；variance=41.56216454670926 |
| 20 | Claude Opus 5.5 (High) | anthropic | 1283.0962 | votes=426；license=Proprietary；variance=242.4750467347654 |
| 21 | GPT-5.5 (High) | openai | 1282.9869 | votes=2190；license=Proprietary；variance=47.656692432491354 |
| 22 | Claude Opus 4.8 | anthropic | 1280.6707 | votes=1401；license=Proprietary；variance=72.87156239144618 |
| 23 | Grok 4.5 | xai | 1278.7042 | votes=1235；license=Proprietary；variance=83.83928100764315 |
| 24 | Gemini 3.5 Flash (Medium) | google | 1275.6651 | votes=1287；license=Proprietary；variance=79.90757677767253 |
| 25 | GPT-5.5 Instant | openai | 1272.0675 | votes=361；license=Proprietary；variance=262.47841322217494 |
| 26 | GPT-5.5 | openai | 1271.8885 | votes=2269；license=Proprietary；variance=44.533887172227104 |
| 27 | Gemini 3.5 Flash (High) | google | 1270.6206 | votes=1307；license=Proprietary；variance=80.65345284250706 |
| 28 | Claude Opus 5 (High) | anthropic | 1270.2694 | votes=1811；license=Proprietary；variance=60.039688502077816 |
| 29 | Muse Spark 1.3 (xHigh) | meta | 1268.6104 | votes=697；license=Proprietary；variance=145.8072628403884 |
| 30 | Claude Sonnet 4.6 | anthropic | 1266.7869 | votes=1692；license=Proprietary；variance=61.140741302318666 |

---

### LMArena 视觉理解·风格控制·创意写作

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-01-09　|　**⚠️ 陈旧**（距今 306 天，该榜疑似已停更）　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision_style_control, category=creative_writing, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 34 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | gemini-3-pro | google | 1372.8979 | votes=766；license=Proprietary；variance=132.15303295590607 |
| 2 | ernie-5.0-preview-1220 | baidu | 1304.9736 | votes=176；license=Proprietary；variance=522.9827388292383 |
| 3 | gemini-3-flash | google | 1289.103 | votes=217；license=Proprietary；variance=420.3962564688528 |
| 4 | gpt-5.1 | openai | 1284.6038 | votes=411；license=Proprietary；variance=225.86083406739368 |
| 5 | gpt-5.1-high | openai | 1268.7895 | votes=385；license=Proprietary；variance=239.85100957579652 |
| 6 | gemini-2.5-flash-preview-09-2025 | google | 1263.3857 | votes=555；license=Proprietary；variance=164.6983452765754 |
| 7 | gemini-2.5-pro | google | 1262.3873 | votes=2418；license=Proprietary；variance=50.25373551245191 |
| 8 | claude-opus-4-20250514 | anthropic | 1258.3774 | votes=192；license=Proprietary；variance=254.36233592614929 |
| 9 | chatgpt-4o-latest-20250326 | openai | 1249.2916 | votes=1047；license=Proprietary；variance=87.25593291443103 |
| 10 | grok-4-0709 | xai | 1236.8238 | votes=1461；license=Proprietary；variance=71.76396576402065 |
| 11 | gpt-4.1-2025-04-14 | openai | 1233.6965 | votes=1432；license=Proprietary；variance=70.54779947139195 |
| 12 | gpt-5-chat | openai | 1231.8171 | votes=1518；license=Proprietary；variance=65.55783326405334 |
| 13 | gemini-2.5-flash | google | 1230.8875 | votes=1745；license=Proprietary；variance=58.76997997284331 |
| 14 | qwen3-vl-235b-a22b-thinking | alibaba | 1217.58 | votes=219；license=Apache 2.0；variance=381.4353224439617 |
| 15 | gemini-2.0-flash-001 | google | 1209.1119 | votes=292；license=Proprietary；variance=291.36245892013136 |
| 16 | mistral-medium-2508 | mistral | 1204.115 | votes=1365；license=Proprietary；variance=73.38722348442016 |
| 17 | gemini-2.5-flash-lite-preview-09-2025-no-thinking | google | 1201.6286 | votes=565；license=Proprietary；variance=159.2771786030931 |
| 18 | claude-sonnet-4-20250514 | anthropic | 1194.5659 | votes=156；license=Proprietary；variance=396.4418670198132 |
| 19 | qwen3-vl-235b-a22b-instruct | alibaba | 1193.4976 | votes=690；license=Apache 2.0；variance=132.17097909219925 |
| 20 | o3-2025-04-16 | openai | 1191.8153 | votes=1880；license=Proprietary；variance=56.14736331657079 |
| 21 | gemini-2.5-flash-lite-preview-06-17-thinking | google | 1188.35 | votes=1311；license=Proprietary；variance=80.24679640151463 |
| 22 | gpt-4.1-mini-2025-04-14 | openai | 1187.3291 | votes=1276；license=Proprietary；variance=84.60129112819762 |
| 23 | mistral-small-2506 | mistral | 1186.8975 | votes=442；license=Apache 2.0；variance=206.61543419320247 |
| 24 | gpt-5-high | openai | 1175.6936 | votes=1615；license=Proprietary；variance=83.3670090467655 |
| 25 | gemma-3-27b-it | google | 1174.6046 | votes=732；license=Gemma；variance=125.72254022195004 |
| 26 | mistral-medium-2505 | mistral | 1165.6655 | votes=518；license=Proprietary；variance=161.04061280503015 |
| 27 | o4-mini-2025-04-16 | openai | 1163.6955 | votes=1414；license=Proprietary；variance=72.93350488294593 |
| 28 | qwen-vl-max-2025-08-13 | alibaba | 1159.3479 | votes=191；license=Proprietary；variance=483.4892186590644 |
| 29 | gpt-5-mini-high | openai | 1152.408 | votes=1108；license=Proprietary；variance=112.73972071497056 |
| 30 | hunyuan-vision-1.5-thinking | tencent | 1145.5545 | votes=275；license=Proprietary；variance=346.7109339625845 |

---

### LMArena 网页开发·综合

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=webdev, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 153 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5.5 (Max) | anthropic | 1814.3381 | votes=4132；license=Proprietary；variance=36.950226912162094 |
| 2 | Claude Sonnet 5.5 (xHigh) | anthropic | 1772.0232 | votes=5648；license=Proprietary；variance=26.94964954125233 |
| 3 | GPT-6 Astra (Max) | openai | 1769.8137 | votes=8364；license=Proprietary；variance=20.100427428750276 |
| 4 | Gemini 4 Carbon (High) | google | 1767.211 | votes=2240；license=Proprietary；variance=57.81387467740648 |
| 5 | Claude Fable 5.1 (Max) | anthropic | 1745.6544 | votes=9764；license=Proprietary；variance=16.877933410425367 |
| 6 | GPT-6.1 Sol (Max) | openai | 1741.8099 | votes=5342；license=Proprietary；variance=26.52433485829273 |
| 7 | Muse Wonder Full (Max) | meta | 1725.9857 | votes=2280；license=Proprietary；variance=49.2821209879246 |
| 8 | Claude Sonnet 5.5 (High) | anthropic | 1711.1712 | votes=7777；license=Proprietary；variance=18.83398984311484 |
| 9 | Claude Opus 5 (Max) | anthropic | 1691.3102 | votes=20288；license=Proprietary；variance=9.477012135971929 |
| 10 | Kimi K3.1 Pro (Max) | moonshot | 1683.9352 | votes=4595；license=Kimi K3.1 Pro License；variance=25.974645707913144 |
| 11 | Gemini 4 Argon (High) | google | 1682.7305 | votes=4702；license=Proprietary；variance=25.88499450312251 |
| 12 | GPT-6.1 Terra (Max) | openai | 1679.7512 | votes=3603；license=Proprietary；variance=32.44779270255366 |
| 13 | Qwen3.8-Max (0902) | alibaba | 1677.1138 | votes=22197；license=Proprietary；variance=10.274080638811967 |
| 14 | GPT-6 Sol (Max) | openai | 1674.4042 | votes=7096；license=Proprietary；variance=18.998904642174995 |
| 15 | Qwen3.8-Max | alibaba | 1671.4051 | votes=3438；license=Proprietary；variance=37.64897554611713 |
| 16 | DeepSeek-V4.1-Flash-20261017 (Max) | deepseek | 1665.1376 | votes=13670；license=MIT；variance=11.939865067445485 |
| 17 | Claude Opus 5 (High) | anthropic | 1657.359 | votes=28036；license=Proprietary；variance=7.075846412988829 |
| 18 | Kimi K3 (Max) | moonshot | 1656.5133 | votes=22846；license=Kimi K3 license；variance=8.415440437582264 |
| 19 | Muse Spark 1.3 (Max) | meta | 1653.5661 | votes=12103；license=Proprietary；variance=13.093182541557459 |
| 20 | Muse Wonder (Max) | meta | 1649.467 | votes=5018；license=Proprietary；variance=24.388441119168753 |
| 21 | Inkling 2 Small | thinky | 1647.7718 | votes=831；license=Proprietary；variance=116.0288879358676 |
| 22 | Grok 4.7 (xHigh) | xai | 1638.2773 | votes=8077；license=Proprietary；variance=16.610047892760456 |
| 23 | MiMo-V2.6-Flash | xiaomi | 1636.329 | votes=8904；license=MIT；variance=15.593526338462182 |
| 24 | Hy4 preview | tencent | 1631.2925 | votes=4781；license=Apache 2.0；variance=24.1683562655064 |
| 25 | Qwen3.8-Flash-Next | alibaba | 1625.1267 | votes=11274；license=qwen-community-1.0；variance=13.351251945595408 |
| 26 | Claude Fable 5 (High) | anthropic | 1624.9582 | votes=17608；license=Proprietary；variance=9.079998051426992 |
| 27 | MiMo-V2.6-Pro | xiaomi | 1623.5034 | votes=8647；license=MIT；variance=15.520129018046598 |
| 28 | GLM-5.3 (Max) | zai | 1620.6902 | votes=12658；license=MIT；variance=12.366530722921402 |
| 29 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1619.1412 | votes=3520；license=MIT；variance=31.13721405088667 |
| 30 | Muse Spark 1.3 (xHigh) | meta | 1618.0488 | votes=11618；license=Proprietary；variance=12.931094692424287 |

---

### LMArena 网页开发·网页开发

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=webdev, category=webdev, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 153 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5.5 (Max) | anthropic | 1814.3381 | votes=4132；license=Proprietary；variance=36.950226912162094 |
| 2 | Claude Sonnet 5.5 (xHigh) | anthropic | 1772.0232 | votes=5648；license=Proprietary；variance=26.94964954125233 |
| 3 | GPT-6 Astra (Max) | openai | 1769.8137 | votes=8364；license=Proprietary；variance=20.100427428750276 |
| 4 | Gemini 4 Carbon (High) | google | 1767.211 | votes=2240；license=Proprietary；variance=57.81387467740648 |
| 5 | Claude Fable 5.1 (Max) | anthropic | 1745.6544 | votes=9764；license=Proprietary；variance=16.877933410425367 |
| 6 | GPT-6.1 Sol (Max) | openai | 1741.8099 | votes=5342；license=Proprietary；variance=26.52433485829273 |
| 7 | Muse Wonder Full (Max) | meta | 1725.9857 | votes=2280；license=Proprietary；variance=49.2821209879246 |
| 8 | Claude Sonnet 5.5 (High) | anthropic | 1711.1712 | votes=7777；license=Proprietary；variance=18.83398984311484 |
| 9 | Claude Opus 5 (Max) | anthropic | 1691.3102 | votes=20288；license=Proprietary；variance=9.477012135971929 |
| 10 | Kimi K3.1 Pro (Max) | moonshot | 1683.9352 | votes=4595；license=Kimi K3.1 Pro License；variance=25.974645707913144 |
| 11 | Gemini 4 Argon (High) | google | 1682.7305 | votes=4702；license=Proprietary；variance=25.88499450312251 |
| 12 | GPT-6.1 Terra (Max) | openai | 1679.7512 | votes=3603；license=Proprietary；variance=32.44779270255366 |
| 13 | Qwen3.8-Max (0902) | alibaba | 1677.1138 | votes=22197；license=Proprietary；variance=10.274080638811967 |
| 14 | GPT-6 Sol (Max) | openai | 1674.4042 | votes=7096；license=Proprietary；variance=18.998904642174995 |
| 15 | Qwen3.8-Max | alibaba | 1671.4051 | votes=3438；license=Proprietary；variance=37.64897554611713 |
| 16 | DeepSeek-V4.1-Flash-20261017 (Max) | deepseek | 1665.1376 | votes=13670；license=MIT；variance=11.939865067445485 |
| 17 | Claude Opus 5 (High) | anthropic | 1657.359 | votes=28036；license=Proprietary；variance=7.075846412988829 |
| 18 | Kimi K3 (Max) | moonshot | 1656.5133 | votes=22846；license=Kimi K3 license；variance=8.415440437582264 |
| 19 | Muse Spark 1.3 (Max) | meta | 1653.5661 | votes=12103；license=Proprietary；variance=13.093182541557459 |
| 20 | Muse Wonder (Max) | meta | 1649.467 | votes=5018；license=Proprietary；variance=24.388441119168753 |
| 21 | Inkling 2 Small | thinky | 1647.7718 | votes=831；license=Proprietary；variance=116.0288879358676 |
| 22 | Grok 4.7 (xHigh) | xai | 1638.2773 | votes=8077；license=Proprietary；variance=16.610047892760456 |
| 23 | MiMo-V2.6-Flash | xiaomi | 1636.329 | votes=8904；license=MIT；variance=15.593526338462182 |
| 24 | Hy4 preview | tencent | 1631.2925 | votes=4781；license=Apache 2.0；variance=24.1683562655064 |
| 25 | Qwen3.8-Flash-Next | alibaba | 1625.1267 | votes=11274；license=qwen-community-1.0；variance=13.351251945595408 |
| 26 | Claude Fable 5 (High) | anthropic | 1624.9582 | votes=17608；license=Proprietary；variance=9.079998051426992 |
| 27 | MiMo-V2.6-Pro | xiaomi | 1623.5034 | votes=8647；license=MIT；variance=15.520129018046598 |
| 28 | GLM-5.3 (Max) | zai | 1620.6902 | votes=12658；license=MIT；variance=12.366530722921402 |
| 29 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1619.1412 | votes=3520；license=MIT；variance=31.13721405088667 |
| 30 | Muse Spark 1.3 (xHigh) | meta | 1618.0488 | votes=11618；license=Proprietary；variance=12.931094692424287 |

---

### LMArena 网页开发·网页开发·HTML

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=webdev, category=webdev-html, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 152 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-6.1 Sol (Max) | openai | 1794.1118 | votes=944；license=Proprietary；variance=151.99223308101207 |
| 2 | GPT-6 Astra (Max) | openai | 1786.0368 | votes=1611；license=Proprietary；variance=96.10041144534075 |
| 3 | Gemini 4 Carbon (High) | google | 1778.3778 | votes=238；license=Proprietary；variance=626.9799687651825 |
| 4 | Claude Sonnet 5.5 (xHigh) | anthropic | 1749.9899 | votes=771；license=Proprietary；variance=181.0891488685935 |
| 5 | GPT-6.1 Terra (Max) | openai | 1740.8696 | votes=614；license=Proprietary；variance=209.80785732735893 |
| 6 | Claude Opus 5.5 (Max) | anthropic | 1736.5925 | votes=195；license=Proprietary；variance=598.073369237451 |
| 7 | Muse Wonder Full (Max) | meta | 1727.1959 | votes=315；license=Proprietary；variance=374.8976718902335 |
| 8 | Claude Sonnet 5.5 (High) | anthropic | 1702.1995 | votes=1185；license=Proprietary；variance=106.637493096779 |
| 9 | DeepSeek-V4.1-Flash-20261017 (Max) | deepseek | 1693.9372 | votes=2310；license=MIT；variance=55.79100100849849 |
| 10 | Kimi K3.1 Pro (Max) | moonshot | 1686.3607 | votes=909；license=Kimi K3.1 Pro License；variance=132.2732500354739 |
| 11 | Claude Fable 5.1 (Max) | anthropic | 1684.4988 | votes=1161；license=Proprietary；variance=108.33670565361182 |
| 12 | GPT-6 Sol (Max) | openai | 1680.7685 | votes=1243；license=Proprietary；variance=100.80520359877752 |
| 13 | Claude Opus 5 (Max) | anthropic | 1678.7173 | votes=2613；license=Proprietary；variance=49.29508360468902 |
| 14 | Gemini 4 Argon (High) | google | 1671.1638 | votes=399；license=Proprietary；variance=287.7529904192202 |
| 15 | Muse Wonder (Max) | meta | 1668.5191 | votes=766；license=Proprietary；variance=139.08962257985104 |
| 16 | Qwen3.8-Max (0902) | alibaba | 1654.3481 | votes=4095；license=Proprietary；variance=34.235553326291935 |
| 17 | Muse Spark 1.3 (Max) | meta | 1650.7697 | votes=1677；license=Proprietary；variance=68.61674575844894 |
| 18 | Claude Fable 5 (High) | anthropic | 1650.1694 | votes=2470；license=Proprietary；variance=48.83268421952469 |
| 19 | Claude Opus 5 (High) | anthropic | 1648.7314 | votes=4046；license=Proprietary；variance=32.15736050542227 |
| 20 | Inkling 2 Small | thinky | 1640.1827 | votes=113；license=Proprietary；variance=908.8243761836026 |
| 21 | Kimi K3 (Max) | moonshot | 1639.1014 | votes=3237；license=Kimi K3 license；variance=39.283460804378436 |
| 22 | MiMo-V2.6-Flash | xiaomi | 1633.687 | votes=1448；license=MIT；variance=78.20430736263297 |
| 23 | Grok 4.7 (xHigh) | xai | 1631.3541 | votes=1360；license=Proprietary；variance=88.19046059226824 |
| 24 | Qwen3.8-Max | alibaba | 1624.5129 | votes=424；license=Proprietary；variance=287.72635882045097 |
| 25 | MiMo-V2.6-Pro | xiaomi | 1623.4412 | votes=1342；license=MIT；variance=84.29441159271173 |
| 26 | Hy4 preview | tencent | 1619.9895 | votes=706；license=Apache 2.0；variance=155.94130478165255 |
| 27 | Muse Spark 1.3 (xHigh) | meta | 1617.6909 | votes=1761；license=Proprietary；variance=64.49049496938682 |
| 28 | GPT-5.6 Sol (xHigh, Codex Harness) | openai | 1613.3115 | votes=2755；license=Proprietary；variance=41.9934256526107 |
| 29 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1613.1735 | votes=610；license=MIT；variance=176.58410464426944 |
| 30 | Gemini 3.8 Flash (High) | google | 1605.8578 | votes=2051；license=Proprietary；variance=56.420003322785874 |

---

### LMArena 网页开发·网页开发·React

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=webdev, category=webdev-react, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 137 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5.5 (Max) | anthropic | 1862.0045 | votes=2846；license=Proprietary；variance=57.47551588204627 |
| 2 | Claude Sonnet 5.5 (xHigh) | anthropic | 1820.0622 | votes=3636；license=Proprietary；variance=42.38498615324635 |
| 3 | Gemini 4 Carbon (High) | google | 1790.2393 | votes=1635；license=Proprietary；variance=82.13465352266577 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1790.0842 | votes=6532；license=Proprietary；variance=25.21086441832759 |
| 5 | GPT-6 Astra (Max) | openai | 1783.4854 | votes=5060；license=Proprietary；variance=30.64459638220616 |
| 6 | Claude Sonnet 5.5 (High) | anthropic | 1746.7611 | votes=5004；license=Proprietary；variance=28.09164276021837 |
| 7 | GPT-6.1 Sol (Max) | openai | 1744.8167 | votes=3355；license=Proprietary；variance=39.953526851678234 |
| 8 | Muse Wonder Full (Max) | meta | 1741.6646 | votes=1381；license=Proprietary；variance=81.76431481013219 |
| 9 | Claude Opus 5 (Max) | anthropic | 1713.7389 | votes=13138；license=Proprietary；variance=13.056491737815684 |
| 10 | Gemini 4 Argon (High) | google | 1701.7143 | votes=3186；license=Proprietary；variance=37.7948877755659 |
| 11 | Qwen3.8-Max (0902) | alibaba | 1696.3779 | votes=13655；license=Proprietary；variance=13.790188438809022 |
| 12 | Kimi K3.1 Pro (Max) | moonshot | 1694.1644 | votes=2909；license=Kimi K3.1 Pro License；variance=39.951234418874954 |
| 13 | Qwen3.8-Max | alibaba | 1681.566 | votes=2495；license=Proprietary；variance=52.50884410062681 |
| 14 | Claude Opus 5 (High) | anthropic | 1678.5348 | votes=18268；license=Proprietary；variance=9.853091916099231 |
| 15 | GPT-6 Sol (Max) | openai | 1676.587 | votes=4365；license=Proprietary；variance=28.889048889482417 |
| 16 | DeepSeek-V4.1-Flash-20261017 (Max) | deepseek | 1674.5754 | votes=8623；license=MIT；variance=15.922623040738495 |
| 17 | Kimi K3 (Max) | moonshot | 1671.5454 | votes=15004；license=Kimi K3 license；variance=11.534654795934024 |
| 18 | Muse Spark 1.3 (Max) | meta | 1666.9475 | votes=7800；license=Proprietary；variance=18.193006616330113 |
| 19 | GPT-6.1 Terra (Max) | openai | 1663.5837 | votes=2256；license=Proprietary；variance=50.06690720581204 |
| 20 | Grok 4.7 (xHigh) | xai | 1660.8953 | votes=4954；license=Proprietary；variance=24.953812138573237 |
| 21 | Inkling 2 Small | thinky | 1659.4442 | votes=533；license=Proprietary；variance=187.27982587465618 |
| 22 | Qwen3.8-Flash-Next | alibaba | 1653.6212 | votes=7142；license=qwen-community-1.0；variance=19.16187322720744 |
| 23 | Hy4 preview | tencent | 1652.7463 | votes=3079；license=Apache 2.0；variance=37.015038896518114 |
| 24 | MiMo-V2.6-Flash | xiaomi | 1651.0089 | votes=5542；license=MIT；variance=22.871482449712904 |
| 25 | Muse Wonder (Max) | meta | 1649.3298 | votes=3161；license=Proprietary；variance=37.81725221742738 |
| 26 | GLM-5.3 (Max) | zai | 1640.8867 | votes=8152；license=MIT；variance=17.44836263823155 |
| 27 | MiMo-V2.6-Pro | xiaomi | 1634.3014 | votes=5450；license=MIT；variance=22.425248056442918 |
| 28 | Claude Fable 5 (High) | anthropic | 1631.4243 | votes=12171；license=Proprietary；variance=12.125201867444773 |
| 29 | Grok 4.6 (High) | xai | 1631.2828 | votes=8212；license=Proprietary；variance=16.78145341975888 |
| 30 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1628.5212 | votes=2151；license=MIT；variance=50.63286943716827 |

---

### LMArena 网页开发·图生网页

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=webdev, category=image_to_webdev, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 64 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5.5 (Max) | anthropic | 1747.7217 | votes=1275；license=Proprietary；variance=94.33787548745882 |
| 2 | Claude Sonnet 5.5 (xHigh) | anthropic | 1744.5566 | votes=2456；license=Proprietary；variance=50.051232024964506 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1724.8958 | votes=3574；license=Proprietary；variance=35.65280951211081 |
| 4 | GPT-6 Astra (Max) | openai | 1718.1702 | votes=4104；license=Proprietary；variance=31.803404930670848 |
| 5 | GPT-6.1 Sol (Max) | openai | 1694.5157 | votes=2895；license=Proprietary；variance=41.803897866276614 |
| 6 | Claude Opus 5 (Max) | anthropic | 1663.6502 | votes=5299；license=Proprietary；variance=22.693587951347798 |
| 7 | GPT-6 Sol (Max) | openai | 1656.5239 | votes=3919；license=Proprietary；variance=29.33896726045158 |
| 8 | Muse Spark 1.3 (Max) | meta | 1637.3709 | votes=6916；license=Proprietary；variance=18.363538838219803 |
| 9 | Qwen3.8-Max (0902) | alibaba | 1636.1673 | votes=1154；license=Proprietary；variance=88.12856185048864 |
| 10 | Claude Fable 5 (High) | anthropic | 1621.295 | votes=6374；license=Proprietary；variance=18.92957819754732 |
| 11 | Qwen3.8-Max | alibaba | 1614.9133 | votes=4192；license=Proprietary；variance=26.09846338169365 |
| 12 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1607.4249 | votes=762；license=MIT；variance=128.70103903474742 |
| 13 | GPT-5.6 Sol (xHigh, Codex Harness) | openai | 1605.4801 | votes=5681；license=Proprietary；variance=20.397400040303108 |
| 14 | Grok 4.6 (High) | xai | 1605.0136 | votes=4119；license=Proprietary；variance=27.017446097219498 |
| 15 | Muse Spark 1.3 (xHigh) | meta | 1597.712 | votes=3521；license=Proprietary；variance=31.486090685428607 |
| 16 | MiMo-V2.6-Pro | xiaomi | 1597.3827 | votes=3842；license=MIT；variance=28.780451546739894 |
| 17 | Gemini 3.7 Flash (High) | google | 1596.0005 | votes=3276；license=Proprietary；variance=32.51464573523316 |
| 18 | MiMo-V2.6-Flash | xiaomi | 1593.1106 | votes=3457；license=MIT；variance=30.90104803589547 |
| 19 | Gemini 3.8 Flash (High) | google | 1591.2351 | votes=3445；license=Proprietary；variance=31.932172893876448 |
| 20 | Grok 4.7 (xHigh) | xai | 1585.8488 | votes=2052；license=Proprietary；variance=49.823407604986194 |
| 21 | Kimi K3 (Max) | moonshot | 1583.8472 | votes=4809；license=Kimi K3 license；variance=23.46062682291091 |
| 22 | GLM-5.3-Flash | zai | 1581.4438 | votes=8314；license=MIT；variance=16.461517714343415 |
| 23 | Claude Opus 4.7 (High) | anthropic | 1577.7047 | votes=6943；license=Proprietary；variance=21.81722557295104 |
| 24 | Qwen3.8-27B | alibaba | 1574.6762 | votes=8233；license=Apache 2.0；variance=15.891859948246465 |
| 25 | GPT-6 Luna (Max) | openai | 1566.8277 | votes=7938；license=Proprietary；variance=16.491851801063774 |
| 26 | Claude Opus 4.7 | anthropic | 1562.5258 | votes=7468；license=Proprietary；variance=20.736817944842116 |
| 27 | Grok 4.5 | xai | 1561.6037 | votes=4828；license=Proprietary；variance=22.372926626684315 |
| 28 | Step 5 Preview (High) | stepfun | 1549.6369 | votes=4509；license=Proprietary；variance=26.415547454951525 |
| 29 | Gemini 3.6 Flash (High) | google | 1545.468 | votes=1792；license=Proprietary；variance=53.571458317023506 |
| 30 | Claude Opus 4.6 (High) | anthropic | 1543.0487 | votes=7928；license=Proprietary；variance=20.81651473092843 |

---

### LMArena 图像编辑·综合

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=image_edit, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 63 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-Image-2.5 Sunburst | openai | 1517.4229 | votes=125387；license=Proprietary；variance=5.324207793256433 |
| 2 | GPT-Image-2.5 Flare | openai | 1483.0817 | votes=122435；license=Proprietary；variance=4.96073087314774 |
| 3 | GPT-Image-2.6 Sunburst (Medium) | openai | 1475.7722 | votes=3843；license=Proprietary；variance=26.33734461242678 |
| 4 | MAI-Image-2.7-Preview | microsoft-ai | 1467.1872 | votes=19682；license=Proprietary；variance=9.792193039522871 |
| 5 | GPT-Image-2.6 Flare (Medium) | openai | 1462.0184 | votes=3852；license=Proprietary；variance=25.628135372255446 |
| 6 | GPT-Image-2 (Medium) | openai | 1459.9196 | votes=368928；license=Proprietary；variance=2.2528638227087705 |
| 7 | Grok Imagine Image 2.0 | xai | 1438.3855 | votes=37184；license=Proprietary；variance=7.892584089957592 |
| 8 | Gemini Nano Banana 2.1 | google | 1427.1901 | votes=12864；license=Proprietary；variance=8.758352343906246 |
| 9 | MAI-Image-2.6 | microsoft-ai | 1426.5256 | votes=89086；license=Proprietary；variance=5.212518295337778 |
| 10 | Grok Imagine Image 2.0 (20260801) | xai | 1416.5054 | votes=127412；license=Proprietary；variance=4.368854877052349 |
| 11 | Krea 3 Ultra | krea | 1411.0803 | votes=2924；variance=30.78197549435296 |
| 12 | MAI-Image-2.5 | microsoft-ai | 1400.3515 | votes=190033；license=Proprietary；variance=3.5302124117375433 |
| 13 | Muse Image | meta | 1399.3101 | votes=204472；license=Proprietary；variance=3.524265238586495 |
| 14 | Seedream 5.0 Pro | bytedance | 1391.4432 | votes=353731；license=Proprietary；variance=2.499787593151655 |
| 15 | Grok Imagine Image (Quality, 20260519) | xai | 1390.7441 | votes=38200；license=Proprietary；variance=8.18485832414235 |
| 16 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1390.1619 | votes=706596；license=Proprietary；variance=1.5983260274487117 |
| 17 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1386.632 | votes=283171；license=Proprietary；variance=2.345793321768553 |
| 18 | ChatGPT Image Latest (High Fidelity, 20251216) | openai | 1386.3808 | votes=678721；license=Proprietary；variance=1.73894922798788 |
| 19 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1385.1949 | votes=540474；license=Proprietary；variance=2.110781870864597 |
| 20 | Reve 2.1 | reve | 1373.5377 | votes=20800；license=Proprietary；variance=9.52651489912205 |
| 21 | GPT-Image-1.5 (High Fidelity) | openai | 1367.9317 | votes=704630；license=Proprietary；variance=1.6643380935007661 |
| 22 | Qwen-Image-2.1 | alibaba | 1363.938 | votes=41522；license=qwen-research；variance=9.044103287061866 |
| 23 | Reve 2.0 | reve | 1358.23 | votes=19291；license=Proprietary；variance=10.881976585722184 |
| 24 | Ideogram 4.5 | ideogram | 1345.2943 | votes=100744；license=Proprietary；variance=4.5493041203888245 |
| 25 | UNI-1.1 Max | luma-ai | 1333.8866 | votes=43463；license=Proprietary；variance=6.179156280399186 |
| 26 | Grok Imagine Image | xai | 1328.504 | votes=860575；license=Proprietary；variance=1.4365761900585194 |
| 27 | UNI-1.1 | luma-ai | 1316.0905 | votes=248603；license=Proprietary；variance=2.5554122106070256 |
| 28 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1312.9549 | votes=65601；license=Proprietary；variance=5.785666810255611 |
| 29 | Seedream 4.5 | bytedance | 1302.5994 | votes=1406275；license=Proprietary；variance=1.1540610270127754 |
| 30 | Qwen-Image-2.0-Pro (2026-06-22) | alibaba | 1302.4974 | votes=56679；license=Proprietary；variance=5.6052910353192225 |

---

### LMArena 图像编辑·多图编辑

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=image_edit, category=multi_image_edit, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 46 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-Image-2.5 Sunburst | openai | 1523.6615 | votes=62687；license=Proprietary；variance=6.646850734303315 |
| 2 | GPT-Image-2.5 Flare | openai | 1475.0787 | votes=62046；license=Proprietary；variance=6.1136987688578515 |
| 3 | GPT-Image-2 (Medium) | openai | 1453.651 | votes=164664；license=Proprietary；variance=3.1489896704207934 |
| 4 | GPT-Image-2.6 Flare (Medium) | openai | 1438.8698 | votes=4384；license=Proprietary；variance=20.01967839380767 |
| 5 | Krea 3 Ultra | krea | 1432.1096 | votes=9219；variance=13.587347090107395 |
| 6 | Gemini Nano Banana 2.1 | google | 1431.1528 | votes=10178；license=Proprietary；variance=10.768512987721747 |
| 7 | Seedream 5.0 Pro | bytedance | 1412.634 | votes=113406；license=Proprietary；variance=3.5823037527012227 |
| 8 | Muse Image | meta | 1398.5571 | votes=127619；license=Proprietary；variance=4.089235132780127 |
| 9 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1370.2146 | votes=137916；license=Proprietary；variance=3.0072158931300548 |
| 10 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1365.2903 | votes=297970；license=Proprietary；variance=4.488500934387197 |
| 11 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1363.4204 | votes=289271；license=Proprietary；variance=2.4955889201138586 |
| 12 | ChatGPT Image Latest (High Fidelity, 20251216) | openai | 1350.3395 | votes=276203；license=Proprietary；variance=2.5189513810612816 |
| 13 | Reve 2.0 | reve | 1344.0097 | votes=10325；license=Proprietary；variance=13.061610871579385 |
| 14 | GPT-Image-1.5 (High Fidelity) | openai | 1341.9188 | votes=254156；license=Proprietary；variance=2.666646683048187 |
| 15 | Ideogram 4.5 | ideogram | 1334.0206 | votes=14019；license=Proprietary；variance=8.691510681955904 |
| 16 | UNI-1.1 Max | luma-ai | 1308.0041 | votes=21996；license=Proprietary；variance=7.291537763288325 |
| 17 | Seedream 4.5 | bytedance | 1289.9579 | votes=645309；license=Proprietary；variance=1.6843349821882598 |
| 18 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1289.3485 | votes=29393；license=Proprietary；variance=6.482409132502913 |
| 19 | Wan 2.7 Image Pro | alibaba | 1289.1842 | votes=18012；license=Proprietary；variance=7.32006340141451 |
| 20 | UNI-1.1 | luma-ai | 1287.0122 | votes=110838；license=Proprietary；variance=3.372775280876425 |
| 21 | Wan 2.7 Image | alibaba | 1279.8379 | votes=19343；license=Proprietary；variance=6.761783400628768 |
| 22 | Seedream 5.0 Lite | bytedance | 1266.4401 | votes=411774；license=Proprietary；variance=1.9581032428446166 |
| 23 | Reve v1.1 | reve | 1261.6224 | votes=271257；license=Proprietary；variance=3.6273857123394793 |
| 24 | Kling Image O1 | kling | 1253.0434 | votes=48522；license=Proprietary；variance=5.952205827283965 |
| 25 | FLUX.2 [max] | bfl | 1249.0028 | votes=146031；license=Proprietary；variance=4.497459930718403 |
| 26 | FLUX.2 [pro] | bfl | 1239.9357 | votes=275666；license=Proprietary；variance=2.483645003442449 |
| 27 | Gemini 2.5 Flash Image Preview (nano-banana) | google | 1234.9435 | votes=4734100；license=Proprietary；variance=1.405340615234141 |
| 28 | FLUX.2 [flex] | bfl | 1234.1389 | votes=134549；license=Proprietary；variance=4.674080340984498 |
| 29 | Reve v1 | reve | 1224.1908 | votes=552635；license=Proprietary；variance=19.17614835487977 |
| 30 | Wan 2.6 Image | alibaba | 1220.7413 | votes=250330；license=Proprietary；variance=2.7516422009452506 |

---

### LMArena 图像编辑·智能体式

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=image_edit, category=agentic, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 23 个模型，本表取 rank 最小的 23 个; 该榜仅 23 行，已全量收录（不足 30）

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-Image-2.5 Sunburst | openai | 1539.9749 | votes=6352；license=Proprietary；variance=39.85254917534317 |
| 2 | GPT-Image-2.5 Flare | openai | 1492.906 | votes=6176；license=Proprietary；variance=37.34934983930889 |
| 3 | MAI-Image-2.7-Preview | microsoft-ai | 1463.6021 | votes=1413；license=Proprietary；variance=101.08453162289807 |
| 4 | GPT-Image-2 (Medium) | openai | 1461.2491 | votes=5979；license=Proprietary；variance=36.115113659317274 |
| 5 | Grok Imagine Image 2.0 | xai | 1425.4708 | votes=1942；license=Proprietary；variance=71.91248915630214 |
| 6 | MAI-Image-2.6 | microsoft-ai | 1418.2644 | votes=3550；license=Proprietary；variance=46.15634573703764 |
| 7 | Grok Imagine Image 2.0 (20260801) | xai | 1412.5763 | votes=6790；license=Proprietary；variance=30.1895661122543 |
| 8 | Seedream 5.0 Pro | bytedance | 1410.4217 | votes=6433；license=Proprietary；variance=30.302181926675633 |
| 9 | ChatGPT Image Latest (High Fidelity, 20251216) | openai | 1405.3881 | votes=4750；license=Proprietary；variance=38.57095470342714 |
| 10 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1404.4066 | votes=5341；license=Proprietary；variance=35.41556984839859 |
| 11 | Muse Image | meta | 1387.9406 | votes=5490；license=Proprietary；variance=32.7244414775386 |
| 12 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1375.901 | votes=5213；license=Proprietary；variance=34.706180334168636 |
| 13 | Qwen-Image-2.1 | alibaba | 1361.3469 | votes=2093；license=qwen-research；variance=65.40998949189341 |
| 14 | GPT-Image-1.5 (High Fidelity) | openai | 1359.6159 | votes=4874；license=Proprietary；variance=36.993278769858925 |
| 15 | Grok Imagine Image | xai | 1313.7085 | votes=9163；license=Proprietary；variance=24.8648816424878 |
| 16 | Ideogram 4.5 | ideogram | 1300.3049 | votes=6572；license=Proprietary；variance=29.523510204218876 |
| 17 | UNI-1.1 | luma-ai | 1296.716 | votes=3179；license=Proprietary；variance=48.40950339327643 |
| 18 | Seedream 4.5 | bytedance | 1287.7943 | votes=10280；license=Proprietary；variance=24.09225242954927 |
| 19 | Seedream 5.0 Lite | bytedance | 1287.7913 | votes=6065；license=Proprietary；variance=31.97743587754743 |
| 20 | Gemini 2.5 Flash Image Preview (nano-banana) | google | 1286.5012 | votes=10958；license=Proprietary；variance=22.650931099593027 |
| 21 | Wan 2.5 Preview | alibaba | 1217.2434 | votes=517；license=Proprietary；variance=270.305893585675 |
| 22 | FLUX.2 [pro] | bfl | 1212.0563 | votes=4536；license=Proprietary；variance=43.54912443115047 |
| 23 | Wan 2.6 Image | alibaba | 1195.4004 | votes=4840；license=Proprietary；variance=42.992053204076946 |

---

### LMArena 图像编辑·多图编辑·智能体式

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=image_edit, category=multi_image_edit_agentic, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 17 个模型，本表取 rank 最小的 17 个; 该榜仅 17 行，已全量收录（不足 30）

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-Image-2.5 Sunburst | openai | 1545.0863 | votes=5678；license=Proprietary；variance=53.30072045589568 |
| 2 | GPT-Image-2 (Medium) | openai | 1491.2986 | votes=5353；license=Proprietary；variance=46.89275755164942 |
| 3 | GPT-Image-2.5 Flare | openai | 1481.8115 | votes=5565；license=Proprietary；variance=47.32899059127726 |
| 4 | Seedream 5.0 Pro | bytedance | 1424.8425 | votes=6406；license=Proprietary；variance=39.12702351686382 |
| 5 | Muse Image | meta | 1406.7495 | votes=4455；license=Proprietary；variance=43.54592107641936 |
| 6 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1391.6916 | votes=6070；license=Proprietary；variance=37.44423138690877 |
| 7 | Krea 3 Ultra | krea | 1387.0477 | votes=1005；variance=131.36201252971924 |
| 8 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1387.0461 | votes=4637；license=Proprietary；variance=43.63493603240769 |
| 9 | ChatGPT Image Latest (High Fidelity, 20251216) | openai | 1369.6413 | votes=4702；license=Proprietary；variance=43.81883798598515 |
| 10 | GPT-Image-1.5 (High Fidelity) | openai | 1359.459 | votes=4023；license=Proprietary；variance=46.81562737837413 |
| 11 | Ideogram 4.5 | ideogram | 1304.9998 | votes=939；license=Proprietary；variance=145.77905366900475 |
| 12 | UNI-1.1 | luma-ai | 1282.3867 | votes=2266；license=Proprietary；variance=67.09067972888356 |
| 13 | Seedream 4.5 | bytedance | 1280.3139 | votes=9843；license=Proprietary；variance=33.779342146973484 |
| 14 | Seedream 5.0 Lite | bytedance | 1249.9789 | votes=9815；license=Proprietary；variance=36.0615458195769 |
| 15 | Gemini 2.5 Flash Image Preview (nano-banana) | google | 1225.6283 | votes=9919；license=Proprietary；variance=34.56959637006376 |
| 16 | FLUX.2 [pro] | bfl | 1182.6114 | votes=3692；license=Proprietary；variance=58.90282085694027 |
| 17 | Wan 2.6 Image | alibaba | 1169.3393 | votes=3701；license=Proprietary；variance=59.65664688496422 |

---

### LMArena 文生图·综合

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_to_image, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 84 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-Image-2.5 Sunburst | openai | 1428.8761 | votes=60081；license=Proprietary；variance=6.655320864721251 |
| 2 | GPT-Image-2.6 Sunburst (Medium) | openai | 1408.8626 | votes=2972；license=Proprietary；variance=42.65953060959006 |
| 3 | GPT-Image-2.5 Flare | openai | 1401.7567 | votes=59106；license=Proprietary；variance=6.374492759872345 |
| 4 | GPT-Image-2.6 Flare (Medium) | openai | 1382.775 | votes=2796；license=Proprietary；variance=41.095202477490794 |
| 5 | GPT-Image-2 (Medium) | openai | 1382.1875 | votes=109042；license=Proprietary；variance=3.747428260877855 |
| 6 | MAI-Image-2.6 | microsoft-ai | 1329.6854 | votes=40495；license=Proprietary；variance=6.728389590899354 |
| 7 | Gemini Nano Banana 2.1 | google | 1325.2978 | votes=5242；license=Proprietary；variance=20.292657215476773 |
| 8 | Grok Imagine Image 2.0 | xai | 1317.9543 | votes=10832；license=Proprietary；variance=13.2830927793823 |
| 9 | Reve 2.1 | reve | 1300.2226 | votes=8238；license=Proprietary；variance=14.668862054492424 |
| 10 | Grok Imagine Image 2.0 (20260801) | xai | 1288.8855 | votes=33919；license=Proprietary；variance=6.849246992911026 |
| 11 | Muse Image | meta | 1268.1967 | votes=59930；license=Proprietary；variance=5.1276140533103005 |
| 12 | Reve 2.0 | reve | 1267.6821 | votes=15756；license=Proprietary；variance=9.972418851911588 |
| 13 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1257.1898 | votes=80662；license=Proprietary；variance=3.6993037855443482 |
| 14 | Qwen-Image-3.0-Pro | alibaba | 1254.0409 | votes=11406；license=Proprietary；variance=10.914961394300844 |
| 15 | MAI-Image-2.5 | microsoft-ai | 1253.0012 | votes=61217；license=Proprietary；variance=4.540862020619652 |
| 16 | Seedream 5.0 Pro | bytedance | 1250.0599 | votes=112585；license=Proprietary；variance=3.642902083401656 |
| 17 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1249.369 | votes=17790；license=Proprietary；variance=9.25918525418411 |
| 18 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1246.3096 | votes=191259；license=Proprietary；variance=2.275382502300773 |
| 19 | GPT-Image-1.5 (High Fidelity) | openai | 1236.3196 | votes=173799；license=Proprietary；variance=2.3675806612661106 |
| 20 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1231.805 | votes=86445；license=Proprietary；variance=6.202392890083599 |
| 21 | Qwen-Image-2.1 | alibaba | 1226.5449 | votes=19390；license=qwen-research；variance=9.468237973494203 |
| 22 | Ideogram 4.0 (Quality) | ideogram | 1199.3648 | votes=80646；license=Ideogram Open Model；variance=3.493343203881164 |
| 23 | Qwen-Image-2.0-Pro (2026-06-22) | alibaba | 1191.5433 | votes=13079；license=Proprietary；variance=8.906449954067048 |
| 24 | UNI-1.1 Max | luma-ai | 1188.7492 | votes=14080；license=Proprietary；variance=9.884263231393609 |
| 25 | MAI-Image-2 | microsoft-ai | 1183.3689 | votes=51436；license=Proprietary；variance=5.387897359036046 |
| 26 | UNI-1.1 | luma-ai | 1182.2531 | votes=60970；license=Proprietary；variance=4.298150851969181 |
| 27 | Grok Imagine Image | xai | 1168.9747 | votes=296187；license=Proprietary；variance=1.7289219220979088 |
| 28 | Recraft V4.1 Utility Pro | recraft | 1168.894 | votes=2624；license=Proprietary；variance=31.23473648145868 |
| 29 | Cosmos3-Super-Text2Image (Agentic) | nvidia | 1164.8595 | votes=10751；license=OpenMDW-1.1；variance=12.963520635954602 |
| 30 | FLUX.2 [max] | bfl | 1161.4667 | votes=123133；license=Proprietary；variance=3.210331219563853 |

---

### LMArena 文生图·艺术

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_to_image, category=art, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 84 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-Image-2.5 Sunburst | openai | 1411.7235 | votes=8671；license=Proprietary；variance=21.884718955912792 |
| 2 | GPT-Image-2.6 Sunburst (Medium) | openai | 1407.3879 | votes=410；license=Proprietary；variance=298.675726905261 |
| 3 | GPT-Image-2.5 Flare | openai | 1387.333 | votes=8496；license=Proprietary；variance=20.228397368064464 |
| 4 | GPT-Image-2.6 Flare (Medium) | openai | 1375.9729 | votes=421；license=Proprietary；variance=232.87178992859 |
| 5 | GPT-Image-2 (Medium) | openai | 1371.2223 | votes=14422；license=Proprietary；variance=12.303288251632692 |
| 6 | MAI-Image-2.6 | microsoft-ai | 1338.7598 | votes=5819；license=Proprietary；variance=21.376272904200214 |
| 7 | Grok Imagine Image 2.0 | xai | 1328.9072 | votes=1342；license=Proprietary；variance=68.37166053525901 |
| 8 | Reve 2.1 | reve | 1291.3555 | votes=1186；license=Proprietary；variance=72.05497815808427 |
| 9 | Grok Imagine Image 2.0 (20260801) | xai | 1280.4864 | votes=4562；license=Proprietary；variance=23.66231932642352 |
| 10 | MAI-Image-2.5 | microsoft-ai | 1276.9273 | votes=9113；license=Proprietary；variance=14.864969917442705 |
| 11 | Gemini Nano Banana 2.1 | google | 1276.6207 | votes=830；license=Proprietary；variance=105.79675495732477 |
| 12 | Seedream 5.0 Pro | bytedance | 1261.7163 | votes=15945；license=Proprietary；variance=12.190456164346074 |
| 13 | Muse Image | meta | 1258.0134 | votes=8426；license=Proprietary；variance=15.578481511272027 |
| 14 | Reve 2.0 | reve | 1256.9779 | votes=2151；license=Proprietary；variance=42.93203465545022 |
| 15 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1255.8254 | votes=2507；license=Proprietary；variance=35.908131090239415 |
| 16 | Qwen-Image-3.0-Pro | alibaba | 1254.2676 | votes=1671；license=Proprietary；variance=49.94842586165134 |
| 17 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1239.7495 | votes=11601；license=Proprietary；variance=12.057104735636788 |
| 18 | Qwen-Image-2.1 | alibaba | 1235.0313 | votes=2491；license=qwen-research；variance=36.07333154586823 |
| 19 | GPT-Image-1.5 (High Fidelity) | openai | 1224.9292 | votes=24643；license=Proprietary；variance=8.253359701299837 |
| 20 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1224.4897 | votes=27096；license=Proprietary；variance=7.791099798160771 |
| 21 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1216.9646 | votes=13146；license=Proprietary；variance=18.57020374904503 |
| 22 | Ideogram 4.0 (Quality) | ideogram | 1199.1206 | votes=11414；license=Ideogram Open Model；variance=12.319454462716703 |
| 23 | UNI-1.1 Max | luma-ai | 1192.2255 | votes=2024；license=Proprietary；variance=40.72185210561699 |
| 24 | Cosmos3-Super-Text2Image (Agentic) | nvidia | 1192.0428 | votes=1678；license=OpenMDW-1.1；variance=48.487469988705065 |
| 25 | UNI-1.1 | luma-ai | 1188.8081 | votes=8829；license=Proprietary；variance=14.116622807919176 |
| 26 | Qwen-Image-2.0-Pro (2026-06-22) | alibaba | 1179.4992 | votes=1901；license=Proprietary；variance=42.627935412445666 |
| 27 | Recraft V4.1 Utility Pro | recraft | 1178.5795 | votes=405；license=Proprietary；variance=198.4945452664531 |
| 28 | MAI-Image-2 | microsoft-ai | 1176.992 | votes=6408；license=Proprietary；variance=18.41035624852182 |
| 29 | Grok Imagine Image | xai | 1175.9293 | votes=39405；license=Proprietary；variance=6.605780317686776 |
| 30 | Cosmos3-Super-Text2Image | nvidia | 1175.9236 | votes=2574；license=OpenMDW-1.1；variance=33.31081146421586 |

---

### LMArena 文生图·写实

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_to_image, category=photorealistic, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 84 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-Image-2.5 Sunburst | openai | 1435.1145 | votes=20525；license=Proprietary；variance=15.802041766356101 |
| 2 | GPT-Image-2.5 Flare | openai | 1417.0879 | votes=19790；license=Proprietary；variance=15.203289456616737 |
| 3 | GPT-Image-2.6 Sunburst (Medium) | openai | 1409.2307 | votes=1060；license=Proprietary；variance=109.37263827730197 |
| 4 | GPT-Image-2.6 Flare (Medium) | openai | 1386.5657 | votes=981；license=Proprietary；variance=109.94891185066989 |
| 5 | GPT-Image-2 (Medium) | openai | 1378.9382 | votes=40533；license=Proprietary；variance=7.773049786481856 |
| 6 | Gemini Nano Banana 2.1 | google | 1336.4741 | votes=2014；license=Proprietary；variance=52.51495588940503 |
| 7 | MAI-Image-2.6 | microsoft-ai | 1330.467 | votes=14102；license=Proprietary；variance=13.22373468024456 |
| 8 | Grok Imagine Image 2.0 | xai | 1312.6434 | votes=3823；license=Proprietary；variance=27.04268444713582 |
| 9 | Reve 2.1 | reve | 1301.9777 | votes=3315；license=Proprietary；variance=29.957949528324804 |
| 10 | Grok Imagine Image 2.0 (20260801) | xai | 1298.9556 | votes=12027；license=Proprietary；variance=14.028511282121006 |
| 11 | Muse Image | meta | 1278.0257 | votes=21854；license=Proprietary；variance=9.661361232082838 |
| 12 | Reve 2.0 | reve | 1277.0106 | votes=6551；license=Proprietary；variance=18.38668045314916 |
| 13 | Seedream 5.0 Pro | bytedance | 1274.2159 | votes=42793；license=Proprietary；variance=7.622485873808847 |
| 14 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1261.4091 | votes=30807；license=Proprietary；variance=7.5910300454906015 |
| 15 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1260.3962 | votes=79831；license=Proprietary；variance=4.589387118569028 |
| 16 | Qwen-Image-3.0-Pro | alibaba | 1260.1829 | votes=4372；license=Proprietary；variance=24.61958397538365 |
| 17 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1258.6607 | votes=7441；license=Proprietary；variance=17.767933734649265 |
| 18 | MAI-Image-2.5 | microsoft-ai | 1250.7087 | votes=23660；license=Proprietary；variance=8.82022344367247 |
| 19 | GPT-Image-1.5 (High Fidelity) | openai | 1246.7631 | votes=68901；license=Proprietary；variance=5.100617074803681 |
| 20 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1241.1129 | votes=39139；license=Proprietary；variance=10.598120367158517 |
| 21 | Qwen-Image-2.1 | alibaba | 1229.5774 | votes=6811；license=qwen-research；variance=18.32911214443443 |
| 22 | Qwen-Image-2.0-Pro (2026-06-22) | alibaba | 1208.4023 | votes=5311；license=Proprietary；variance=19.294142233341148 |
| 23 | MAI-Image-2 | microsoft-ai | 1203.2342 | votes=20911；license=Proprietary；variance=10.848846132984612 |
| 24 | Ideogram 4.0 (Quality) | ideogram | 1200.9857 | votes=30848；license=Ideogram Open Model；variance=7.4969276883541704 |
| 25 | UNI-1.1 Max | luma-ai | 1187.5825 | votes=5922；license=Proprietary；variance=18.83338056620933 |
| 26 | UNI-1.1 | luma-ai | 1182.1944 | votes=23535；license=Proprietary；variance=8.010650343708784 |
| 27 | Recraft V4.1 Utility Pro | recraft | 1181.019 | votes=1020；license=Proprietary；variance=80.72391211974828 |
| 28 | Grok Imagine Image | xai | 1176.9501 | votes=119950；license=Proprietary；variance=3.6720106846293223 |
| 29 | Grok Imagine Image Pro | xai | 1170.2991 | votes=41388；license=Proprietary；variance=7.1137143315547 |
| 30 | Seedream 4.5 | bytedance | 1166.5984 | votes=131928；license=Proprietary；variance=3.6002136865374155 |

---

### LMArena 文生图·人像

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_to_image, category=portraits, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 84 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-Image-2.6 Sunburst (Medium) | openai | 1460.5134 | votes=440；license=Proprietary；variance=277.7067489482689 |
| 2 | GPT-Image-2.5 Sunburst | openai | 1459.7507 | votes=9610；license=Proprietary；variance=24.3936970315088 |
| 3 | GPT-Image-2.6 Flare (Medium) | openai | 1442.362 | votes=420；license=Proprietary；variance=290.383812724262 |
| 4 | GPT-Image-2.5 Flare | openai | 1439.5726 | votes=9211；license=Proprietary；variance=23.023748530112776 |
| 5 | GPT-Image-2 (Medium) | openai | 1425.0997 | votes=20135；license=Proprietary；variance=13.236612101072016 |
| 6 | MAI-Image-2.6 | microsoft-ai | 1342.7647 | votes=7134；license=Proprietary；variance=19.74247259464405 |
| 7 | Gemini Nano Banana 2.1 | google | 1336.1776 | votes=1041；license=Proprietary；variance=98.44890460525728 |
| 8 | Grok Imagine Image 2.0 | xai | 1332.5199 | votes=2159；license=Proprietary；variance=45.55133825102499 |
| 9 | Grok Imagine Image 2.0 (20260801) | xai | 1325.1189 | votes=6150；license=Proprietary；variance=21.28586361197923 |
| 10 | Reve 2.1 | reve | 1316.4428 | votes=1653；license=Proprietary；variance=56.43313587861951 |
| 11 | Muse Image | meta | 1289.3759 | votes=11032；license=Proprietary；variance=14.351380062265005 |
| 12 | Seedream 5.0 Pro | bytedance | 1287.6549 | votes=22097；license=Proprietary；variance=11.04841530338721 |
| 13 | Reve 2.0 | reve | 1281.8501 | votes=3241；license=Proprietary；variance=32.23949588948065 |
| 14 | Qwen-Image-3.0-Pro | alibaba | 1281.1626 | votes=2352；license=Proprietary；variance=41.6710441528862 |
| 15 | GPT-Image-1.5 (High Fidelity) | openai | 1258.9276 | votes=33613；license=Proprietary；variance=7.897225785739534 |
| 16 | Qwen-Image-2.1 | alibaba | 1255.8516 | votes=3676；license=qwen-research；variance=28.88389948780024 |
| 17 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1255.6183 | votes=42564；license=Proprietary；variance=6.779148904350161 |
| 18 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1254.8981 | votes=15899；license=Proprietary；variance=10.711183585140388 |
| 19 | MAI-Image-2.5 | microsoft-ai | 1254.8751 | votes=11787；license=Proprietary；variance=12.486139481036854 |
| 20 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1244.0402 | votes=3721；license=Proprietary；variance=27.45527814997322 |
| 21 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1231.8778 | votes=21893；license=Proprietary；variance=15.40793261736136 |
| 22 | Qwen-Image-2.0-Pro (2026-06-22) | alibaba | 1216.6491 | votes=2571；license=Proprietary；variance=34.484511211805874 |
| 23 | MAI-Image-2 | microsoft-ai | 1207.1809 | votes=11493；license=Proprietary；variance=15.157511088753598 |
| 24 | Ideogram 4.0 (Quality) | ideogram | 1194.1211 | votes=16431；license=Ideogram Open Model；variance=10.837681643191157 |
| 25 | Grok Imagine Image | xai | 1184.3534 | votes=65404；license=Proprietary；variance=5.457178109877475 |
| 26 | Cosmos3-Super-Text2Image (Agentic) | nvidia | 1183.1877 | votes=2652；license=OpenMDW-1.1；variance=33.95974414741664 |
| 27 | UNI-1.1 | luma-ai | 1175.4796 | votes=11874；license=Proprietary；variance=12.28060021268488 |
| 28 | Grok Imagine Image Pro | xai | 1171.8042 | votes=22462；license=Proprietary；variance=10.792680329065485 |
| 29 | Recraft V4.1 Utility Pro | recraft | 1167.3794 | votes=521；license=Proprietary；variance=156.63158471662558 |
| 30 | Seedream 4.5 | bytedance | 1166.7381 | votes=70829；license=Proprietary；variance=5.368629177337502 |

---

### LMArena 文生图·卡通

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_to_image, category=cartoon, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 84 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-Image-2.6 Sunburst (Medium) | openai | 1466.0035 | votes=1264；license=Proprietary；variance=112.43979790273472 |
| 2 | GPT-Image-2.5 Sunburst | openai | 1458.674 | votes=23164；license=Proprietary；variance=15.876322601655632 |
| 3 | GPT-Image-2.5 Flare | openai | 1428.2846 | votes=23223；license=Proprietary；variance=14.518140510867307 |
| 4 | GPT-Image-2.6 Flare (Medium) | openai | 1412.0524 | votes=1147；license=Proprietary；variance=101.04951356091962 |
| 5 | GPT-Image-2 (Medium) | openai | 1403.1906 | votes=43497；license=Proprietary；variance=7.9547989816824085 |
| 6 | Grok Imagine Image 2.0 | xai | 1352.938 | votes=3887；license=Proprietary；variance=27.884531394264293 |
| 7 | MAI-Image-2.6 | microsoft-ai | 1346.7189 | votes=15532；license=Proprietary；variance=12.811558009585692 |
| 8 | Gemini Nano Banana 2.1 | google | 1323.8329 | votes=1884；license=Proprietary；variance=53.42404477465547 |
| 9 | Reve 2.1 | reve | 1309.7235 | votes=3189；license=Proprietary；variance=31.044593693540115 |
| 10 | Grok Imagine Image 2.0 (20260801) | xai | 1303.2504 | votes=12351；license=Proprietary；variance=13.909023973121608 |
| 11 | Qwen-Image-3.0-Pro | alibaba | 1275.8757 | votes=4266；license=Proprietary；variance=25.087031035299297 |
| 12 | Reve 2.0 | reve | 1274.8114 | votes=5969；license=Proprietary；variance=20.14465854475348 |
| 13 | Muse Image | meta | 1274.6404 | votes=22216；license=Proprietary；variance=9.485590304692609 |
| 14 | MAI-Image-2.5 | microsoft-ai | 1268.5933 | votes=24133；license=Proprietary；variance=8.837916114535911 |
| 15 | Seedream 5.0 Pro | bytedance | 1263.2248 | votes=40888；license=Proprietary；variance=7.979360832064197 |
| 16 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1260.9093 | votes=30148；license=Proprietary；variance=7.6824369019986545 |
| 17 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1255.9281 | votes=6746；license=Proprietary；variance=18.376201977664135 |
| 18 | GPT-Image-1.5 (High Fidelity) | openai | 1243.851 | votes=67293；license=Proprietary；variance=5.203046727901859 |
| 19 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1243.816 | votes=76071；license=Proprietary；variance=4.860381178753456 |
| 20 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1237.1315 | votes=34876；license=Proprietary；variance=11.967660079402577 |
| 21 | Qwen-Image-2.1 | alibaba | 1234.2832 | votes=6739；license=qwen-research；variance=18.650693756202056 |
| 22 | UNI-1.1 Max | luma-ai | 1193.2819 | votes=5291；license=Proprietary；variance=19.847620815441594 |
| 23 | Ideogram 4.0 (Quality) | ideogram | 1192.4569 | votes=30804；license=Ideogram Open Model；variance=7.410518690833274 |
| 24 | UNI-1.1 | luma-ai | 1192.1067 | votes=22064；license=Proprietary；variance=8.620376122887697 |
| 25 | Qwen-Image-2.0-Pro (2026-06-22) | alibaba | 1188.1377 | votes=4904；license=Proprietary；variance=20.45725422981374 |
| 26 | Cosmos3-Super-Text2Image (Agentic) | nvidia | 1184.6369 | votes=4202；license=OpenMDW-1.1；variance=23.38755690708264 |
| 27 | MAI-Image-2 | microsoft-ai | 1180.3674 | votes=21190；license=Proprietary；variance=11.091320842231019 |
| 28 | Recraft V4.1 Utility Pro | recraft | 1177.0056 | votes=979；license=Proprietary；variance=88.5639983448541 |
| 29 | Cosmos3-Super-Text2Image | nvidia | 1175.5156 | votes=7066；license=OpenMDW-1.1；variance=17.385676120575493 |
| 30 | Grok Imagine Image | xai | 1173.752 | votes=119225；license=Proprietary；variance=3.796458075342963 |

---

### LMArena 文生图·3D 建模

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_to_image, category=3d_modeling, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 84 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-Image-2.5 Sunburst | openai | 1415.6755 | votes=5599；license=Proprietary；variance=30.902401366165776 |
| 2 | GPT-Image-2.6 Sunburst (Medium) | openai | 1401.7868 | votes=249；license=Proprietary；variance=515.4731501933238 |
| 3 | GPT-Image-2.5 Flare | openai | 1380.7394 | votes=5575；license=Proprietary；variance=28.71019518564934 |
| 4 | GPT-Image-2 (Medium) | openai | 1366.1097 | votes=10228；license=Proprietary；variance=16.848437756861745 |
| 5 | GPT-Image-2.6 Flare (Medium) | openai | 1360.4331 | votes=249；license=Proprietary；variance=447.19257576188977 |
| 6 | Gemini Nano Banana 2.1 | google | 1325.9785 | votes=464；license=Proprietary；variance=191.17742870746102 |
| 7 | MAI-Image-2.6 | microsoft-ai | 1323.3281 | votes=3414；license=Proprietary；variance=32.38034241341505 |
| 8 | Grok Imagine Image 2.0 | xai | 1292.9464 | votes=744；license=Proprietary；variance=133.6729830485865 |
| 9 | Reve 2.1 | reve | 1281.0123 | votes=774；license=Proprietary；variance=117.65603844165459 |
| 10 | Grok Imagine Image 2.0 (20260801) | xai | 1257.7584 | votes=2883；license=Proprietary；variance=34.381871450228154 |
| 11 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1255.3289 | votes=7456；license=Proprietary；variance=16.39264766423524 |
| 12 | MAI-Image-2.5 | microsoft-ai | 1251.3847 | votes=5681；license=Proprietary；variance=20.129008542956928 |
| 13 | Qwen-Image-3.0-Pro | alibaba | 1251.2022 | votes=902；license=Proprietary；variance=97.14483547850607 |
| 14 | Seedream 5.0 Pro | bytedance | 1246.2455 | votes=9702；license=Proprietary；variance=15.959190269476933 |
| 15 | Muse Image | meta | 1238.6454 | votes=5145；license=Proprietary；variance=21.949628308820166 |
| 16 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1232.4419 | votes=18296；license=Proprietary；variance=10.258634166206072 |
| 17 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1225.2715 | votes=1757；license=Proprietary；variance=49.568330619479696 |
| 18 | Reve 2.0 | reve | 1222.4117 | votes=1453；license=Proprietary；variance=58.892492220334525 |
| 19 | GPT-Image-1.5 (High Fidelity) | openai | 1217.7321 | votes=17593；license=Proprietary；variance=10.341330614691348 |
| 20 | Qwen-Image-2.1 | alibaba | 1213.5898 | votes=1467；license=qwen-research；variance=58.550062338901164 |
| 21 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1210.7542 | votes=8756；license=Proprietary；variance=21.904705000989413 |
| 22 | Qwen-Image-2.0-Pro (2026-06-22) | alibaba | 1195.3619 | votes=1261；license=Proprietary；variance=63.56524875549659 |
| 23 | MAI-Image-2 | microsoft-ai | 1179.5669 | votes=5005；license=Proprietary；variance=22.477476137680938 |
| 24 | Grok Imagine Image | xai | 1176.7373 | votes=28204；license=Proprietary；variance=7.988814809481568 |
| 25 | Cosmos3-Super-Text2Image | nvidia | 1175.8254 | votes=1530；license=OpenMDW-1.1；variance=56.04477033687642 |
| 26 | FLUX.2 [flex] | bfl | 1173.0762 | votes=15784；license=Proprietary；variance=12.691786470645159 |
| 27 | Cosmos3-Super-Text2Image (Agentic) | nvidia | 1172.8057 | votes=936；license=OpenMDW-1.1；variance=87.51359866837606 |
| 28 | UNI-1.1 Max | luma-ai | 1172.7103 | votes=1164；license=Proprietary；variance=71.5864089296826 |
| 29 | Ideogram 4.0 (Quality) | ideogram | 1170.2191 | votes=7046；license=Ideogram Open Model；variance=17.55039960515004 |
| 30 | UNI-1.1 | luma-ai | 1169.0176 | votes=5108；license=Proprietary；variance=20.00713972293141 |

---

### LMArena 文生图·商业设计

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_to_image, category=commercial_design, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 84 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-Image-2.5 Sunburst | openai | 1416.5644 | votes=19048；license=Proprietary；variance=15.449112213634587 |
| 2 | GPT-Image-2.6 Sunburst (Medium) | openai | 1394.6226 | votes=879；license=Proprietary；variance=122.37838184623925 |
| 3 | GPT-Image-2.5 Flare | openai | 1387.4125 | votes=18769；license=Proprietary；variance=14.180556994289983 |
| 4 | GPT-Image-2 (Medium) | openai | 1385.6229 | votes=39824；license=Proprietary；variance=7.772168995130297 |
| 5 | GPT-Image-2.6 Flare (Medium) | openai | 1373.5459 | votes=841；license=Proprietary；variance=115.45863421562535 |
| 6 | MAI-Image-2.6 | microsoft-ai | 1332.2506 | votes=12140；license=Proprietary；variance=14.10401726610473 |
| 7 | Gemini Nano Banana 2.1 | google | 1327.6538 | votes=1651；license=Proprietary；variance=57.04358572152107 |
| 8 | Grok Imagine Image 2.0 | xai | 1325.3667 | votes=2622；license=Proprietary；variance=35.67953328552562 |
| 9 | Reve 2.1 | reve | 1315.297 | votes=2957；license=Proprietary；variance=32.55902213155733 |
| 10 | Grok Imagine Image 2.0 (20260801) | xai | 1288.9618 | votes=10176；license=Proprietary；variance=14.59626186928728 |
| 11 | Reve 2.0 | reve | 1278.1546 | votes=6029；license=Proprietary；variance=19.46009168791877 |
| 12 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1266.8832 | votes=25800；license=Proprietary；variance=7.800172461378796 |
| 13 | MAI-Image-2.5 | microsoft-ai | 1259.2279 | votes=22284；license=Proprietary；variance=8.94061978584367 |
| 14 | Muse Image | meta | 1257.6592 | votes=18831；license=Proprietary；variance=9.987261972494581 |
| 15 | Qwen-Image-3.0-Pro | alibaba | 1255.4543 | votes=3631；license=Proprietary；variance=26.446718627637477 |
| 16 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1248.2467 | votes=6339；license=Proprietary；variance=18.847241316384434 |
| 17 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1245.4201 | votes=65264；license=Proprietary；variance=4.8181060322673925 |
| 18 | GPT-Image-1.5 (High Fidelity) | openai | 1237.7699 | votes=66216；license=Proprietary；variance=4.979662809512906 |
| 19 | Qwen-Image-2.1 | alibaba | 1237.2033 | votes=5375；license=qwen-research；variance=19.37313141877523 |
| 20 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1235.5337 | votes=27355；license=Proprietary；variance=11.746702663561454 |
| 21 | Seedream 5.0 Pro | bytedance | 1235.482 | votes=35667；license=Proprietary；variance=7.926624507446434 |
| 22 | Ideogram 4.0 (Quality) | ideogram | 1217.1013 | votes=25775；license=Ideogram Open Model；variance=7.829346661974185 |
| 23 | UNI-1.1 Max | luma-ai | 1197.1244 | votes=5425；license=Proprietary；variance=18.574766788771075 |
| 24 | Qwen-Image-2.0-Pro (2026-06-22) | alibaba | 1188.0484 | votes=4863；license=Proprietary；variance=19.383743993952667 |
| 25 | UNI-1.1 | luma-ai | 1183.8463 | votes=20798；license=Proprietary；variance=7.84990298102689 |
| 26 | Reve v1.5 | reve | 1182.6897 | votes=15457；license=Proprietary；variance=9.007434187268501 |
| 27 | MAI-Image-2 | microsoft-ai | 1176.1358 | votes=19937；license=Proprietary；variance=10.325960551770395 |
| 28 | Grok Imagine Image | xai | 1174.3544 | votes=105842；license=Proprietary；variance=3.8929599115944744 |
| 29 | FLUX.2 [flex] | bfl | 1172.3954 | votes=57795；license=Proprietary；variance=6.284444879018857 |
| 30 | Grok Imagine Image Pro | xai | 1167.5979 | votes=36637；license=Proprietary；variance=7.5288837937258 |

---

### LMArena 文生图·文字渲染

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_to_image, category=text_rendering, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 84 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-Image-2.5 Sunburst | openai | 1465.6543 | votes=18503；license=Proprietary；variance=16.642321007116998 |
| 2 | GPT-Image-2.5 Flare | openai | 1435.3369 | votes=18183；license=Proprietary；variance=15.440415289893469 |
| 3 | GPT-Image-2.6 Sunburst (Medium) | openai | 1432.9567 | votes=876；license=Proprietary；variance=136.80957114745186 |
| 4 | GPT-Image-2 (Medium) | openai | 1424.7248 | votes=38727；license=Proprietary；variance=8.77892132693055 |
| 5 | GPT-Image-2.6 Flare (Medium) | openai | 1402.9191 | votes=861；license=Proprietary；variance=122.49915133288555 |
| 6 | MAI-Image-2.6 | microsoft-ai | 1365.282 | votes=12381；license=Proprietary；variance=14.460854804396357 |
| 7 | Gemini Nano Banana 2.1 | google | 1360.5119 | votes=1581；license=Proprietary；variance=62.580795419730876 |
| 8 | Grok Imagine Image 2.0 | xai | 1349.9952 | votes=2814；license=Proprietary；variance=35.07785697677169 |
| 9 | Reve 2.1 | reve | 1339.2085 | votes=2739；license=Proprietary；variance=35.96766905329524 |
| 10 | Grok Imagine Image 2.0 (20260801) | xai | 1328.3785 | votes=10038；license=Proprietary；variance=15.385602614141662 |
| 11 | Reve 2.0 | reve | 1298.0922 | votes=5456；license=Proprietary；variance=21.966216229841514 |
| 12 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1293.6923 | votes=25003；license=Proprietary；variance=8.349199738347242 |
| 13 | Muse Image | meta | 1292.6145 | votes=18356；license=Proprietary；variance=10.485434938051228 |
| 14 | Qwen-Image-3.0-Pro | alibaba | 1281.5868 | votes=3610；license=Proprietary；variance=27.49929542908752 |
| 15 | MAI-Image-2.5 | microsoft-ai | 1280.6628 | votes=20836；license=Proprietary；variance=9.563892460440218 |
| 16 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1273.512 | votes=5814；license=Proprietary；variance=20.520492246607024 |
| 17 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1270.4141 | votes=61600；license=Proprietary；variance=5.3671327012220535 |
| 18 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1254.187 | votes=25700；license=Proprietary；variance=13.834562373831348 |
| 19 | Seedream 5.0 Pro | bytedance | 1253.9576 | votes=34929；license=Proprietary；variance=8.290357306576873 |
| 20 | GPT-Image-1.5 (High Fidelity) | openai | 1251.42 | votes=61637；license=Proprietary；variance=5.484511914179384 |
| 21 | Qwen-Image-2.1 | alibaba | 1250.4708 | votes=5431；license=qwen-research；variance=19.60892995353822 |
| 22 | Ideogram 4.0 (Quality) | ideogram | 1231.2767 | votes=24928；license=Ideogram Open Model；variance=8.22868556633935 |
| 23 | UNI-1.1 Max | luma-ai | 1218.3473 | votes=4788；license=Proprietary；variance=21.1175841539646 |
| 24 | UNI-1.1 | luma-ai | 1209.1325 | votes=19316；license=Proprietary；variance=8.654984166388843 |
| 25 | Qwen-Image-2.0-Pro (2026-06-22) | alibaba | 1202.3833 | votes=4367；license=Proprietary；variance=21.42355331047214 |
| 26 | Reve v1.5 | reve | 1186.7901 | votes=13597；license=Proprietary；variance=10.085754385874539 |
| 27 | Grok Imagine Image | xai | 1184.3063 | votes=102967；license=Proprietary；variance=4.12143002079803 |
| 28 | Grok Imagine Image Pro | xai | 1181.3153 | votes=34994；license=Proprietary；variance=8.065404062101285 |
| 29 | MAI-Image-2 | microsoft-ai | 1176.1976 | votes=19379；license=Proprietary；variance=10.835469418036396 |
| 30 | FLUX.2 [flex] | bfl | 1171.5586 | votes=52304；license=Proprietary；variance=6.8172827048119595 |

---

### LMArena 文生图·智能体式

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_to_image, category=agentic, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 27 个模型，本表取 rank 最小的 27 个; 该榜仅 27 行，已全量收录（不足 30）

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-Image-2.5 Sunburst | openai | 1397.9766 | votes=9971；license=Proprietary；variance=31.6748784704748 |
| 2 | GPT-Image-2.6 Sunburst (Medium) | openai | 1378.9301 | votes=212；license=Proprietary；variance=743.8293366755317 |
| 3 | GPT-Image-2.5 Flare | openai | 1364.4221 | votes=9968；license=Proprietary；variance=28.844751056474355 |
| 4 | GPT-Image-2 (Medium) | openai | 1339.5598 | votes=3367；license=Proprietary；variance=51.18013646400675 |
| 5 | MAI-Image-2.6 | microsoft-ai | 1319.1151 | votes=3467；license=Proprietary；variance=46.83566142787382 |
| 6 | Grok Imagine Image 2.0 | xai | 1288.6172 | votes=1625；license=Proprietary；variance=83.3796326044347 |
| 7 | Grok Imagine Image 2.0 (20260801) | xai | 1265.4273 | votes=4200；license=Proprietary；variance=39.5570981380595 |
| 8 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1257.4225 | votes=4285；license=Proprietary；variance=38.37637823734258 |
| 9 | Seedream 5.0 Pro | bytedance | 1239.687 | votes=4279；license=Proprietary；variance=37.82932825670213 |
| 10 | GPT-Image-1.5 (High Fidelity) | openai | 1237.6603 | votes=1214；license=Proprietary；variance=106.05996686265722 |
| 11 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1237.1238 | votes=3673；license=Proprietary；variance=41.299299026989864 |
| 12 | Muse Image | meta | 1233.0306 | votes=3861；license=Proprietary；variance=39.98404240545512 |
| 13 | Qwen-Image-2.1 | alibaba | 1231.3375 | votes=2162；license=qwen-research；variance=62.347668803295456 |
| 14 | Grok Imagine Image | xai | 1169.5065 | votes=5446；license=Proprietary；variance=32.31418198841679 |
| 15 | Krea 2 Medium | krea | 1165.7727 | votes=4013；license=Proprietary；variance=40.392658681144724 |
| 16 | Krea 2 Turbo | krea | 1164.2452 | votes=3482；license=krea-2-community-license；variance=45.000202787353835 |
| 17 | Seedream 4.5 | bytedance | 1162.989 | votes=5612；license=Proprietary；variance=30.576085425573858 |
| 18 | Wan 2.6 | alibaba | 1146.3995 | votes=5058；license=Proprietary；variance=34.58624320411682 |
| 19 | Ideogram 4.0 (Quality) | ideogram | 1143.0198 | votes=4087；license=Ideogram Open Model；variance=40.08616550956104 |
| 20 | Seedream 5.0 Lite | bytedance | 1142.9623 | votes=4039；license=Proprietary；variance=40.34104707826028 |
| 21 | Krea 2 Large | krea | 1141.7811 | votes=3295；license=Proprietary；variance=47.23163566936032 |
| 22 | Gemini 2.5 Flash Image Preview (nano-banana) | google | 1138.7108 | votes=5473；license=Proprietary；variance=31.80871534766078 |
| 23 | FLUX.2 [pro] | bfl | 1136.7925 | votes=3051；license=Proprietary；variance=50.267602454592485 |
| 24 | UNI-1.1 | luma-ai | 1134.5219 | votes=2580；license=Proprietary；variance=57.30371268285206 |
| 25 | Wan 2.5 Preview | alibaba | 1130.8437 | votes=3341；license=Proprietary；variance=46.792329496680175 |
| 26 | Recraft V4 | recraft | 1118.0038 | votes=4082；license=Proprietary；variance=40.60361078374959 |
| 27 | HiDream-O1-Image | hidream | 1111.3028 | votes=2943；license=MIT；variance=52.22622563515681 |

---

### LMArena 文生图·英文

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2025-02-11　|　**⚠️ 陈旧**（距今 638 天，该榜疑似已停更）　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_to_image, category=english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 8 个模型，本表取 rank 最小的 8 个; 该榜仅 8 行，已全量收录（不足 30）; 注意：该 category 数据日期停留在 2025-02-11，疑似停止更新，非当前最新榜单

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | imagen-3.0-generate-002 | google | 1114.9262 | votes=20572；license=Proprietary；variance=4.426479631514409 |
| 2 | flux-1.1-pro | bfl | 1054.773 | votes=21595；license=Proprietary；variance=3.9865943761798275 |
| 3 | recraft-v3 | recraft | 1033.8613 | votes=23395；license=Proprietary；variance=3.24185958189169 |
| 4 | ideogram-v2 | ideogram | 1033.148 | votes=23251；license=Proprietary；variance=2.7921726973408263 |
| 5 | photon | luma-ai | 1025.3358 | votes=18265；license=Proprietary；variance=4.546724380113553 |
| 6 | flux-1-dev-fp8 | bfl | 1004.5273 | votes=23487；license=Open；variance=2.4919637908603938 |
| 7 | dall-e-3 | openai | 978 | votes=22242；license=Proprietary；variance=3.6420116919469483 |
| 8 | stable-diffusion-v35-large | Stability AI | 972.2015 | votes=20253；license=Open；variance=3.892386311592151 |

---

### LMArena 文生图·中文

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2025-01-24　|　**⚠️ 陈旧**（距今 656 天，该榜疑似已停更）　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_to_image, category=chinese, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 8 个模型，本表取 rank 最小的 8 个; 该榜仅 8 行，已全量收录（不足 30）; 注意：该 category 数据日期停留在 2025-01-24，疑似停止更新，非当前最新榜单

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | recraft-v3 | recraft | 1028.9756 | votes=292；license=Proprietary；variance=286.5824788211997 |
| 2 | photon | luma-ai | 1024.6109 | votes=236；license=Proprietary；variance=339.65591676120823 |
| 3 | ideogram-v2 | ideogram | 983.0663 | votes=286；license=Proprietary；variance=267.42752594158054 |
| 4 | dall-e-3 | openai | 978 | votes=296；license=Proprietary；variance=191.9855105862951 |
| 5 | imagen-3.0-generate-002 | google | 775.3685 | votes=54；license=Proprietary；variance=972.1796320156797 |
| 6 | flux-1-dev-fp8 | bfl | 720.7161 | votes=342；license=Open；variance=153.79220895226948 |
| 7 | flux-1.1-pro | bfl | 719.9027 | votes=277；license=Proprietary；variance=195.7244608680894 |
| 8 | stable-diffusion-v35-large | Stability AI | 719.2348 | votes=327；license=Open；variance=198.09702168027624 |

---

### LMArena 文生图·俄语

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2025-01-24　|　**⚠️ 陈旧**（距今 656 天，该榜疑似已停更）　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_to_image, category=russian, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 8 个模型，本表取 rank 最小的 8 个; 该榜仅 8 行，已全量收录（不足 30）; 注意：该 category 数据日期停留在 2025-01-24，疑似停止更新，非当前最新榜单

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | dall-e-3 | openai | 978 | votes=778；license=Proprietary；variance=115.99163995025292 |
| 2 | photon | luma-ai | 960.6995 | votes=754；license=Proprietary；variance=111.58291104828308 |
| 3 | recraft-v3 | recraft | 941.8876 | votes=816；license=Proprietary；variance=131.9710911356837 |
| 4 | ideogram-v2 | ideogram | 933.7022 | votes=785；license=Proprietary；variance=99.83903262111046 |
| 5 | imagen-3.0-generate-002 | google | 904.5431 | votes=160；license=Proprietary；variance=374.1826366353657 |
| 6 | flux-1.1-pro | bfl | 685.8832 | votes=791；license=Proprietary；variance=78.03540570286458 |
| 7 | stable-diffusion-v35-large | Stability AI | 663.8313 | votes=985；license=Open；variance=67.15554553892976 |
| 8 | flux-1-dev-fp8 | bfl | 658.0872 | votes=819；license=Open；variance=73.19911453338241 |

---

### LMArena 文生视频·综合

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_to_video, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 50 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini Omni 1.2 Flash | google | 1541.4082 | votes=1742；license=Proprietary；variance=62.52973575756126 |
| 2 | Gemini Omni 1.1 Flash | google | 1513.5769 | votes=1803；license=Proprietary；variance=60.82238567374341 |
| 3 | gemini-omni-flash | google | 1509.4552 | votes=46396；license=Proprietary；variance=17.965799882483196 |
| 4 | FLUX 3 Video | bfl | 1490.5456 | votes=1321；license=Proprietary；variance=74.84307199743935 |
| 5 | Grok Imagine Video 1.5 | xai | 1486.285 | votes=1260；license=Proprietary；variance=89.00687296729467 |
| 6 | Dreamina Seedance 2.0 (720p) | bytedance | 1481.3095 | votes=72038；license=Proprietary；variance=15.001341195169969 |
| 7 | Dreamina Seedance 2.5 (720p) | bytedance | 1480.3814 | votes=25044；license=Proprietary；variance=15.147838850180408 |
| 8 | Wan 3.0 | alibaba | 1477.2844 | votes=3080；license=Proprietary；variance=34.61641522579843 |
| 9 | SkyReels V4 | skyreel | 1457.6697 | votes=1074；license=Proprietary；variance=86.40276516934252 |
| 10 | Muse Video | meta | 1456.8505 | votes=2241；license=Proprietary；variance=54.92430433709671 |
| 11 | MiniMax H3 | minimax | 1456.5795 | votes=28943；license=minimax-h3-community-license-agreement；variance=16.097766406451463 |
| 12 | HappyHorse 1.0 | aorizon | 1428.4681 | votes=23006；license=Proprietary；variance=40.45208575146156 |
| 13 | Sora 2 Pro | openai | 1367.4381 | votes=56208；license=Proprietary；variance=11.2443002518771 |
| 14 | Veo 3.1 (Audio) | google | 1363.0559 | votes=13819；license=Proprietary；variance=53.72041593526637 |
| 15 | Veo 3.1 (Audio, 1080p) | google | 1362.6131 | votes=25760；license=Proprietary；variance=26.97547710027427 |
| 16 | Veo 3.1 Fast (Audio) | google | 1361.3505 | votes=40389；license=Proprietary；variance=28.24713994281408 |
| 17 | Veo 3.1 Fast (Audio, 1080p) | google | 1357.0653 | votes=26595；license=Proprietary；variance=25.359394043290116 |
| 18 | Veo 3 Fast (Audio) | google | 1347.4452 | votes=25288；license=Proprietary；variance=33.06636223404851 |
| 19 | Sora 2 | openai | 1342.6376 | votes=74271；license=Proprietary；variance=9.47947740006123 |
| 20 | Grok Imagine Video (720p) | xai | 1341.4759 | votes=190307；license=Proprietary；variance=9.78309553459854 |
| 21 | Veo 3 (Audio) | google | 1340.5445 | votes=19041；license=Proprietary；variance=41.30963741739563 |
| 22 | Wan 2.7 | alibaba | 1337.4577 | votes=48201；license=Proprietary；variance=12.502883580631574 |
| 23 | Wan 2.6 | alibaba | 1323.6715 | votes=75458；license=Proprietary；variance=12.784473956463396 |
| 24 | Seedance 1.5 Pro | bytedance | 1255.782 | votes=78309；license=Proprietary；variance=11.380856033627984 |
| 25 | Veo 3 | google | 1254.632 | votes=15026；license=Proprietary；variance=32.730621033022906 |
| 26 | Veo 3 Fast | google | 1250.5645 | votes=15316；license=Proprietary；variance=35.830269301322 |
| 27 | Wan 2.5 Preview | alibaba | 1244.0593 | votes=43432；license=Proprietary；variance=19.244793474183318 |
| 28 | PixVerse V5.6 | — | 1237.8868 | votes=33421；license=Proprietary；variance=28.473781345254118 |
| 29 | Runway Gen-4.5 | runway | 1222.7002 | votes=65833；license=Proprietary；variance=17.090588242008913 |
| 30 | Kling 2.5 Turbo (1080p) | kling | 1219.554 | votes=2111；license=Proprietary；variance=79.17818171923903 |

---

### LMArena 图生视频·综合

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=image_to_video, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 50 个模型，本表取 rank 最小的 30 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini Omni 1.2 Flash | google | 1502.4404 | votes=2745；license=Proprietary；variance=34.83810751143705 |
| 2 | MiniMax H3 | minimax | 1493.1333 | votes=121819；license=minimax-h3-community-license-agreement；variance=7.200460508227549 |
| 3 | Dreamina Seedance 2.5 (720p) | bytedance | 1488.1573 | votes=42856；license=Proprietary；variance=12.319967253001753 |
| 4 | Gemini Omni 1.1 Flash | google | 1486.4719 | votes=3776；license=Proprietary；variance=31.0890777886483 |
| 5 | Wan 3.0 | alibaba | 1480.8818 | votes=3480；license=Proprietary；variance=30.172658582341114 |
| 6 | Dreamina Seedance 2.0 (720p) | bytedance | 1478.529 | votes=148872；license=Proprietary；variance=11.78619325512392 |
| 7 | SkyReels V4 | skyreel | 1475.9043 | votes=1584；license=Proprietary；variance=62.31546396112738 |
| 8 | gemini-omni-flash | google | 1463.1537 | votes=136811；license=Proprietary；variance=7.488720172154872 |
| 9 | HiDream-O1-Video-1.0 | hidream | 1455.1053 | votes=25279；license=Proprietary；variance=12.626644446668724 |
| 10 | Grok Imagine Video 1.5 (720p) | xai | 1453.8954 | votes=198242；license=Proprietary；variance=4.8010940408674445 |
| 11 | FLUX 3 Video (20260811) | bfl | 1451.0753 | votes=84740；license=Proprietary；variance=6.723566053712797 |
| 12 | HappyHorse 1.0 | aorizon | 1443.2432 | votes=73990；license=Proprietary；variance=27.226464799022583 |
| 13 | Wan 2.7 | alibaba | 1428.2325 | votes=109715；license=Proprietary；variance=6.869499808202933 |
| 14 | Grok Imagine Video (720p) | xai | 1411.6134 | votes=628186；license=Proprietary；variance=4.2689851579709694 |
| 15 | Veo 3.1 (Audio) | google | 1398.5634 | votes=25283；license=Proprietary；variance=28.4087288516858 |
| 16 | Veo 3.1 (Audio, 1080p) | google | 1388.6696 | votes=55154；license=Proprietary；variance=18.64947912196556 |
| 17 | Veo 3.1 Fast (Audio) | google | 1385.8292 | votes=102935；license=Proprietary；variance=20.204030173227213 |
| 18 | Grok Imagine Video (480p) | xai | 1384.9994 | votes=19906；license=Proprietary；variance=17.959094791021773 |
| 19 | Veo 3.1 Fast (Audio, 1080p) | google | 1372.3258 | votes=56496；license=Proprietary；variance=22.63592623371025 |
| 20 | Vidu Q3 Pro | shengshu | 1363.074 | votes=38707；license=Proprietary；variance=18.961457919557454 |
| 21 | Kling 3.0 Pro | kling | 1353.3633 | votes=264958；license=Proprietary；variance=7.02359682536005 |
| 22 | Veo 3 (Audio) | google | 1331.7065 | votes=32406；license=Proprietary；variance=33.615900335271185 |
| 23 | Veo 3 Fast (Audio) | google | 1327.3227 | votes=41245；license=Proprietary；variance=23.07201854868563 |
| 24 | Wan 2.5 Preview | alibaba | 1321.9403 | votes=17107；license=Proprietary；variance=27.61070316035164 |
| 25 | Wan 2.6 | alibaba | 1308.9853 | votes=143569；license=Proprietary；variance=11.274971550034344 |
| 26 | Seedance 1.5 Pro | bytedance | 1306.7964 | votes=254439；license=Proprietary；variance=14.136657242464173 |
| 27 | PixVerse V5.6 | — | 1298.885 | votes=131286；license=Proprietary；variance=13.597165478468934 |
| 28 | Kling 2.6 Pro | kling | 1293.9856 | votes=210002；license=Proprietary；variance=15.09809985730577 |
| 29 | Kling 2.5 Turbo (1080p) | kling | 1276.2586 | votes=3801；license=Proprietary；variance=40.938342811533666 |
| 30 | Seedance 1.0 Pro | bytedance | 1273.9112 | votes=34026；license=Proprietary；variance=15.761472116838286 |

---

### LMArena 视频编辑·综合

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-06　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=video_edit, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 11 个模型，本表取 rank 最小的 11 个; 该榜仅 11 行，已全量收录（不足 30）

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Wan 3.0 | alibaba | 1423.1459 | votes=2081；license=Proprietary；variance=48.41624602473921 |
| 2 | Dreamina Seedance 2.5 (720p) | bytedance | 1417.2683 | votes=5049；license=Proprietary；variance=36.81365125004159 |
| 3 | Gemini Omni 1.2 Flash | google | 1394.8854 | votes=1197；license=Proprietary；variance=67.38748626344785 |
| 4 | MiniMax H3 | minimax | 1384.4552 | votes=8073；license=minimax-h3-community-license-agreement；variance=21.88199990346832 |
| 5 | gemini-omni-flash | google | 1375.2827 | votes=4916；license=Proprietary；variance=32.28226291406272 |
| 6 | Dreamina Seedance 2.0 (720p) | bytedance | 1369.9634 | votes=7285；license=Proprietary；variance=28.78129047846296 |
| 7 | HappyHorse 1.0 | aorizon | 1305.9914 | votes=3281；license=Proprietary；variance=45.81467473945477 |
| 8 | Kling O3 Pro | kling | 1263.3159 | votes=14386；license=Proprietary；variance=15.920097950848795 |
| 9 | Grok Imagine Video | xai | 1249.079 | votes=18761；license=Proprietary；variance=20.67196850495138 |
| 10 | Kling O1 Pro | kling | 1190.456 | votes=17648；license=Proprietary；variance=16.50870956038999 |
| 11 | Runway Gen-4 Aleph | runway | 1181.3621 | votes=10212；license=Proprietary；variance=18.00556801715396 |

---

### OpenVLM Leaderboard（OpenCompass）·综合榜

- **指标**：Avg Score（19 个多模态基准的平均分，越高越好）　|　**数据日期**：2025/04/16　|　**⚠️ 陈旧**（距今 574 天，该榜疑似已停更）　|　**来源**：[OpenVLM Leaderboard (OpenCompass / VLMEvalKit)](https://huggingface.co/spaces/opencompass/open_vlm_leaderboard)
- **口径/说明**：交叉参考（非 LMArena）。Space: https://huggingface.co/spaces/opencompass/open_vlm_leaderboard；Gradio 4.44.1，端点 POST /call/filter_df（SSE 流式返回 DataframeData），参数 fields=[Avg Score, Avg Rank, 19 个基准]、model_size/model_type 全选。Method 列为模型名（原为 HTML 链接，已剥离标签保留文本）；organization 该榜未提供，写 null。该榜共 285 个模型，本表取 Rank 1-30。Eval Date 取值区间：2024/05/15 ~ 2025/04/16。注意：该榜为静态评测榜，更新频率低于 LMArena。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | InternVL3-78B | — | 81.3 | Param (B)=78.4；Language Model=Qwen2.5-72B；Vision Model=InternViT-6B-v2.5 |
| 2 | InternVL2.5-78B-MPO | — | 80.3 | Param (B)=78.0；Language Model=Qwen-2.5-72B；Vision Model=InternViT-6B-v2.5 |
| 3 | InternVL3-38B | — | 79.9 | Param (B)=38.4；Language Model=Qwen2.5-32B；Vision Model=InternViT-6B-v2.5 |
| 4 | Step-1o | — | 79.9 | Param (B)=nan |
| 5 | GPT-4.1-20250414 | — | 78.8 | Param (B)=nan |
| 6 | InternVL2.5-38B-MPO | — | 78.3 | Param (B)=38.0；Language Model=Qwen-2.5-32B；Vision Model=InternViT-6B-v2.5 |
| 7 | Qwen2.5-VL-72B | — | 78.1 | Param (B)=73.4；Language Model=Qwen2.5-72B；Vision Model=QwenViT |
| 8 | Ovis2-34B | — | 77.5 | Param (B)=34.9；Language Model=Qwen2.5-32B；Vision Model=AIMv2-1B |
| 9 | GLM-4v-Plus-20250111 | — | 77.4 | Param (B)=nan |
| 10 | InternVL3-14B | — | 77 | Param (B)=15.1；Language Model=Qwen2.5-14B；Vision Model=InternViT-300M-v2.5 |
| 11 | InternVL2.5-26B-MPO | — | 76.4 | Param (B)=26.0；Language Model=InternLM2.5-20B；Vision Model=InternViT-6B-v2.5 |
| 12 | Qwen2-VL-72B | — | 76.2 | Param (B)=73.4；Language Model=Qwen2-72B；Vision Model=QwenViT |
| 13 | InternVL3-8B | — | 75.8 | Param (B)=7.94；Language Model=Qwen2.5-7B；Vision Model=InternViT-300M-v2.5 |
| 14 | Qwen-VL-Max-0809 | — | 75.8 | Param (B)=72.0；Language Model=Qwen2-72B；Vision Model=QwenViT |
| 15 | InternVL2-Llama3-76B | — | 75.7 | Param (B)=76.0；Language Model=Llama-3-70B-Instruct；Vision Model=InternViT-6B |
| 16 | Ovis2-16B | — | 75.6 | Param (B)=16.2；Language Model=Qwen2.5-14B；Vision Model=AIMv2 Huge |
| 17 | GPT-4o (0513, detail-high) | — | 75.5 | Param (B)=nan |
| 18 | HunYuan-Standard-Vision | — | 75.4 | Param (B)=nan |
| 19 | Taiyi | — | 75.3 | Param (B)=nan |
| 20 | GPT-4o (0806, detail-high) | — | 75.1 | Param (B)=nan |
| 21 | InternVL2.5-8B-MPO | — | 74.4 | Param (B)=8.0；Language Model=InternLM2.5-7B；Vision Model=InternViT-300M-v2.5 |
| 22 | BailingMM-Pro-0120 | — | 74.1 | Param (B)=81.0；Language Model=Bailing-80B；Vision Model=SigLIP-400M |
| 23 | Ovis2-8B | — | 73.8 | Param (B)=8.94；Language Model=Qwen2.5-7B；Vision Model=AIMv2 Huge |
| 24 | Ovis1.6-Gemma2-27B | — | 73.2 | Param (B)=28.9；Language Model=Gemma2-27B；Vision Model=SigLIP-400M |
| 25 | GPT-4.1-mini-20250414 | — | 72.8 | Param (B)=nan |
| 26 | abab7-preview | — | 72.8 | Param (B)=nan |
| 27 | Qwen2.5-VL-7B | — | 72.7 | Param (B)=8.29；Language Model=Qwen2.5-7B；Vision Model=QwenViT |
| 28 | Kimi-VL-A3B-Instruct | — | 72.6 | Param (B)=16.4；Language Model=Moonlight-16B-A3B；Vision Model=MoonViT |
| 29 | GPT-4o (0513, detail-low) | — | 72.1 | Param (B)=nan |
| 30 | MUG-U-7B | — | 72 | Param (B)=7.0 |

---

## 三、代码与软件工程能力

### SWE-Arena 编码 Agent 竞技场（Elo）

- **指标**：Elo Score（Bradley-Terry 竞技场评分，无量纲）　|　**数据日期**：2026-10-29　|　**来源**：[SWE-Arena Agent Arena](https://huggingface.co/datasets/SWE-Arena/leaderboard_data)
- **口径/说明**：数据取自仓库根目录 agent_arena.json（HF datasets-server 未为该 repo 建视图，故直接读 raw 文件）。该榜按『编码 Agent/CLI 产品』排名，而非底层模型；Provider 填入 organization 字段。**该榜上就只有 8 个 Agent**（源文件共 8 条记录，已逐条核对），不足 30 个，故为全量收录；rank 直接采用源数据 Rank 列（经查为 1..8 唯一无并列）。raw 文件本身不含时间戳，as_of 取自该 HF 仓库最近更新时间 2026-10-29（最近一次 commit 为 'Add agent_arena.json'）。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini CLI | Google | 1018.07 | website=https://github.com/google-gemini/gemini-cli；win_rate=1；bradley_terry=0.93 |
| 2 | Qwen Code | Alibaba | 1016 | website=https://github.com/QwenLM/qwen-code；win_rate=1；bradley_terry=0.03 |
| 3 | Cursor | Cursor | 1015.26 | website=https://cursor.com；win_rate=1；bradley_terry=0.03 |
| 4 | OpenAI Codex | OpenAI | 1009.15 | website=https://github.com/openai/codex；win_rate=0.6；bradley_terry=0.01 |
| 5 | Claude Code | Anthropic | 1004.49 | website=https://github.com/anthropics/claude-code；win_rate=0.5；bradley_terry=0.01 |
| 6 | MiniMax CLI | MiniMax AI | 998.82 | website=https://github.com/MiniMax-AI/cli；win_rate=0.5；bradley_terry=0.01 |
| 7 | Grok CLI | Superagent | 969.47 | website=https://github.com/superagent-ai/grok-cli；win_rate=0；bradley_terry=0 |
| 8 | Kimi Code | Moonshot AI | 968.74 | website=https://www.kimi.com/code；win_rate=0；bradley_terry=0 |

---

### SWE-Arena 代码模型竞技场（Elo）

- **指标**：Elo Score（Bradley-Terry 竞技场评分，无量纲）　|　**数据日期**：2026-10-29　|　**来源**：[SWE-Arena Model Arena](https://huggingface.co/datasets/SWE-Arena/leaderboard_data)
- **口径/说明**：agent_arena.json 的模型侧对应榜，仓库共 23 条记录，全部收录（不足 30 个，故为全量）。**rank 语义说明（重要）**：源数据的 `Rank` 列**不是唯一名次**，而是含并列的分组名次 —— 实测分布为 {1:7, 8:1, 9:12, 21:1, 22:2}（7 个模型并列第 1，12 个并列第 9），故源 Rank 最大值只到 22 而非 23。本表的 `rank` 字段已按**榜单文件自身的展示顺序**重新编号为 1..23；该文件顺序经校验与 Elo 严格非递增一致，即等价于 Elo 降序。源数据的原始并列名次保留在 `extra.source_rank`，未作任何篡改。**可信度提示**：该榜样本量仅 23 条、并列严重、Elo 区间极窄（996~1002，跨度 6 分），区分度很低，不宜作为模型代码能力的强证据，仅供参考。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | MiMo-V2-Flash | Xiaomi | 1002 | source_rank=1；win_rate=1.0；bradley_terry=0.0 |
| 2 | Qwen-Plus | Qwen | 1002 | source_rank=1；win_rate=1.0；bradley_terry=0.0 |
| 3 | Grok Code Fast 1 | xAI | 1002 | source_rank=1；win_rate=1.0；bradley_terry=0.0 |
| 4 | Llama 3.1 70B Instruct | Meta | 1002 | source_rank=1；win_rate=1.0；bradley_terry=0.0 |
| 5 | o3 Mini High | OpenAI | 1002 | source_rank=1；win_rate=1.0；bradley_terry=0.0 |
| 6 | DeepSeek V3.1 Terminus | DeepSeek | 1002 | source_rank=1；win_rate=1.0；bradley_terry=0.0 |
| 7 | Qwen-Turbo | Qwen | 1002 | source_rank=1；win_rate=1.0；bradley_terry=0.0 |
| 8 | Qwen VL Max | Qwen | 1000.01 | source_rank=8；win_rate=1.0；bradley_terry=0.0 |
| 9 | Qwen3 8B | Qwen | 998 | source_rank=9；win_rate=0.0；bradley_terry=0.0 |
| 10 | Gemini 2.5 Pro | Google | 998 | source_rank=9；win_rate=0.0；bradley_terry=0.0 |
| 11 | Gemini 2.5 Flash Lite | Google | 998 | source_rank=9；win_rate=0.0；bradley_terry=0.0 |
| 12 | Nemotron Nano 9B V2 | NVIDIA | 998 | source_rank=9；win_rate=0.0；bradley_terry=0.0 |
| 13 | GLM 4.5 | Z.AI | 998 | source_rank=9；win_rate=0.0；bradley_terry=0.0 |
| 14 | Ministral 8B | Mistral | 998 | source_rank=9；win_rate=0.0；bradley_terry=0.0 |
| 15 | GPT-5.1-Codex-Max | OpenAI | 998 | source_rank=9；win_rate=0.0；bradley_terry=0.0 |
| 16 | Sonar Deep Research | Perplexity | 998 | source_rank=9；win_rate=0.0；bradley_terry=0.0 |
| 17 | GPT-5 Pro | OpenAI | 998 | source_rank=9；win_rate=0.0；bradley_terry=0.0 |
| 18 | Mixtral 8x22B Instruct | Mistral | 998 | source_rank=9；win_rate=0.0；bradley_terry=0.0 |
| 19 | Claude Haiku 4.5 | Anthropic | 998 | source_rank=9；win_rate=0.0；bradley_terry=0.0 |
| 20 | GPT-4.1 | OpenAI | 998 | source_rank=9；win_rate=0.0；bradley_terry=0.0 |
| 21 | GPT-5.1-Codex | OpenAI | 997.99 | source_rank=21；win_rate=0.0；bradley_terry=0.0 |
| 22 | GLM 4.7 | Z.AI | 996 | source_rank=22；win_rate=0.0；bradley_terry=0.0 |
| 23 | Ministral 3 14B 2512 | Mistral | 996 | source_rank=22；win_rate=0.0；bradley_terry=0.0 |

---

### BigCodeBench 代码生成·代码补全（Complete）

- **指标**：solve rate (%) — 任务通过率，越高越好　|　**数据日期**：2025-04-14　|　**⚠️ 陈旧**（距今 576 天，该榜疑似已停更）　|　**来源**：[BigCodeBench Leaderboard](https://huggingface.co/spaces/bigcode/bigcodebench-leaderboard)
- **口径/说明**：数据表 bigcode/bigcodebench-results（config=default, split=train，源表 202 行，其中 complete 非空 154 行）。按 complete 列（Complete 代码补全 设定）降序取 Top30。'complete' 与 'instruct' 是两种评测设定，同一模型两个值均保留在 extra。榜上最新提交日期 2025-04-14。**停更警告**：提供该数据的 Space bigcode/bigcodebench-leaderboard 最后更新 2025-02-04，底层 results 表最后一条提交为 2025-04-14，此后无新增，已实质停更（距本次抓取 2026-11-07 约 19 个月）。organization 列源数据未提供，记为 null。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini-Exp-1206 | — | 62.4 | setting=Complete；submission_date=2024-12-06 |
| 2 | DeepSeek-V3 | — | 62.2 | setting=Complete；size_b=671.0；submission_date=2024-12-26 |
| 3 | Llama-4-Maverick | — | 61.4 | setting=Complete；size_b=109.0；submission_date=2025-04-05 |
| 4 | GPT-4o-2024-05-13 | — | 61.1 | setting=Complete；submission_date=2024-05-13 |
| 5 | Quasar-Alpha | — | 60.6 | setting=Complete；submission_date=2025-04-02 |
| 6 | Gemini-2.0-Flash-Exp | — | 59.9 | setting=Complete；submission_date=2025-02-05 |
| 7 | DeepSeek-Coder-V2-Instruct | — | 59.7 | setting=Complete；size_b=236.0；submission_date=2024-06-17 |
| 8 | DeepSeek-V2-Chat (2024-06-28) | — | 59.4 | setting=Complete；size_b=236.0；submission_date=2024-06-28 |
| 9 | GPT-4.1-Mini-2025-04-14 | — | 59.3 | setting=Complete；submission_date=2025-04-14 |
| 10 | Gemini-Exp-1114 | — | 59.3 | setting=Complete；submission_date=2024-11-14 |
| 11 | Claude-3.5-Haiku-20241022 | — | 59 | setting=Complete；submission_date=2024-10-22 |
| 12 | GPT-4o-2024-11-20 | — | 58.9 | setting=Complete；submission_date=2024-11-20 |
| 13 | Claude-3.5-Sonnet-20240620 | — | 58.6 | setting=Complete；submission_date=2024-06-20 |
| 14 | GPT-4-Turbo-2024-04-09 | — | 58.2 | setting=Complete；submission_date=2024-04-09 |
| 15 | Gemini-Exp-1121 | — | 58.1 | setting=Complete；submission_date=2024-11-21 |
| 16 | Qwen2.5-Coder-32B-Instruct | — | 58 | setting=Complete；size_b=32.0；submission_date=2024-09-19 |
| 17 | Llama-3.3-70B-Instruct | — | 57.5 | setting=Complete；size_b=70.0；submission_date=2024-12-19 |
| 18 | Gemini-1.5-Pro-API-0514 | — | 57.5 | setting=Complete；submission_date=2024-05-14 |
| 19 | Claude-3.5-Sonnet-20241022 | — | 57.5 | setting=Complete；submission_date=2024-10-22 |
| 20 | GPT-4o-mini-2024-07-18 | — | 57.4 | setting=Complete；submission_date=2024-07-18 |
| 21 | Claude-3-Opus-20240229 | — | 57.4 | setting=Complete；submission_date=2024-02-29 |
| 22 | GPT-4-0613 | — | 57.2 | setting=Complete；submission_date=2024-06-13 |
| 23 | Athene-V2-Chat | — | 56.8 | setting=Complete；size_b=72.0；submission_date=2024-11-14 |
| 24 | Qwen2.5-Coder-14B-Instruct | — | 56.7 | setting=Complete；size_b=14.0；submission_date=2024-09-19 |
| 25 | Athene-V2-Agent | — | 56.1 | setting=Complete；size_b=72.0；submission_date=2024-11-14 |
| 26 | Qwen2.5-72B-Instruct | — | 55.9 | setting=Complete；size_b=72.0；submission_date=2024-09-19 |
| 27 | Hermes-2-Theta-Llama-3-70B | — | 55.6 | setting=Complete；size_b=70.0；submission_date=2024-06-24 |
| 28 | Phi-4 | — | 55.4 | setting=Complete；size_b=14.7；submission_date=2024-12-13 |
| 29 | Gemini-1.5-Flash-API-0514 | — | 55.1 | setting=Complete；submission_date=2024-05-14 |
| 30 | DeepSeek-R1-Distill-Qwen-32B | — | 54.9 | setting=Complete；size_b=32.0；submission_date=2025-01-20 |

---

### BigCodeBench 代码生成·指令式（Instruct）

- **指标**：solve rate (%) — 任务通过率，越高越好　|　**数据日期**：2025-04-14　|　**⚠️ 陈旧**（距今 576 天，该榜疑似已停更）　|　**来源**：[BigCodeBench Leaderboard](https://huggingface.co/spaces/bigcode/bigcodebench-leaderboard)
- **口径/说明**：数据表 bigcode/bigcodebench-results（config=default, split=train，源表 202 行，其中 instruct 非空 126 行）。按 instruct 列（Instruct 指令式 设定）降序取 Top30。'complete' 与 'instruct' 是两种评测设定，同一模型两个值均保留在 extra。榜上最新提交日期 2025-04-14。**停更警告**：提供该数据的 Space bigcode/bigcodebench-leaderboard 最后更新 2025-02-04，底层 results 表最后一条提交为 2025-04-14，此后无新增，已实质停更（距本次抓取 2026-11-07 约 19 个月）。organization 列源数据未提供，记为 null。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-4o-2024-05-13 | — | 51.1 | setting=Instruct；submission_date=2024-05-13 |
| 2 | DeepSeek-V3 | — | 50 | setting=Instruct；size_b=671.0；submission_date=2024-12-26 |
| 3 | Llama-4-Maverick | — | 49.7 | setting=Instruct；size_b=109.0；submission_date=2025-04-05 |
| 4 | Quasar-Alpha | — | 49.6 | setting=Instruct；submission_date=2025-04-02 |
| 5 | Gemini-Exp-1114 | — | 49.2 | setting=Instruct；submission_date=2024-11-14 |
| 6 | Qwen2.5-Coder-32B-Instruct | — | 49 | setting=Instruct；size_b=32.0；submission_date=2024-09-19 |
| 7 | DeepSeek-V2-Chat (2024-06-28) | — | 48.9 | setting=Instruct；size_b=236.0；submission_date=2024-06-28 |
| 8 | GPT-4.1-Mini-2025-04-14 | — | 48.9 | setting=Instruct；submission_date=2025-04-14 |
| 9 | DeepSeek-V2.5-1210 | — | 48.6 | setting=Instruct；size_b=236.0；submission_date=2024-12-10 |
| 10 | GPT-4-Turbo-2024-04-09 | — | 48.2 | setting=Instruct；submission_date=2024-04-09 |
| 11 | DeepSeek-Coder-V2-Instruct | — | 48.2 | setting=Instruct；size_b=236.0；submission_date=2024-06-17 |
| 12 | Qwen2.5-Coder-14B-Instruct | — | 48.2 | setting=Instruct；size_b=14.0；submission_date=2024-09-19 |
| 13 | GPT-4o-2024-11-20 | — | 48 | setting=Instruct；submission_date=2024-11-20 |
| 14 | Athene-V2-Chat | — | 47.2 | setting=Instruct；size_b=72.0；submission_date=2024-11-14 |
| 15 | Gemini-Exp-1206 | — | 47 | setting=Instruct；submission_date=2024-12-06 |
| 16 | Llama-3.3-70B-Instruct | — | 46.9 | setting=Instruct；size_b=70.0；submission_date=2024-12-19 |
| 17 | Claude-3.5-Sonnet-20240620 | — | 46.8 | setting=Instruct；submission_date=2024-06-20 |
| 18 | Athene-V2-Agent | — | 46.2 | setting=Instruct；size_b=72.0；submission_date=2024-11-14 |
| 19 | GPT-4o-mini-2024-07-18 | — | 46.1 | setting=Instruct；submission_date=2024-07-18 |
| 20 | Llama-3.1-70B-Instruct | — | 46.1 | setting=Instruct；size_b=70.0；submission_date=2024-07-23 |
| 21 | Claude-3.5-Haiku-20241022 | — | 46.1 | setting=Instruct；submission_date=2024-10-22 |
| 22 | GPT-4-0613 | — | 46 | setting=Instruct；submission_date=2024-06-13 |
| 23 | Gemini-2.0-Flash-Exp | — | 45.9 | setting=Instruct；submission_date=2025-02-05 |
| 24 | Qwen2.5-72B-Instruct | — | 45.8 | setting=Instruct；size_b=72.0；submission_date=2024-09-19 |
| 25 | Hermes-2-Theta-Llama-3-70B | — | 45.6 | setting=Instruct；size_b=70.0；submission_date=2024-06-24 |
| 26 | Claude-3-Opus-20240229 | — | 45.5 | setting=Instruct；submission_date=2024-02-29 |
| 27 | Phi-4 | — | 45.5 | setting=Instruct；size_b=14.7；submission_date=2024-12-13 |
| 28 | Gemini-Exp-1121 | — | 45.4 | setting=Instruct；submission_date=2024-11-21 |
| 29 | Mistral-Small-24B-Instruct-2501 | — | 45.3 | setting=Instruct；size_b=24.0；submission_date=2025-01-31 |
| 30 | Sky-T1-32B-Flash | — | 45.1 | setting=Instruct；size_b=32.0；submission_date=2025-01-12 |

---

### BigCodeBench 模型 Elo 总分榜

- **指标**：Elo rating（Bradley-Terry 拟合评分；含 95% 置信区间）　|　**数据日期**：2025-02-04　|　**⚠️ 陈旧**（距今 645 天，该榜疑似已停更）　|　**来源**：[BigCodeBench Leaderboard (Elo)](https://huggingface.co/datasets/bigcode/bigcodebench-elo)
- **口径/说明**：数据表 bigcode/bigcodebench-elo，config=default, split=benchmark_tie（111 行），按 rating 降序取 Top30。score 取源数据 rating_rounded，置信区间放在 extra。**停更警告**：提供该数据的 Space bigcode/bigcodebench-leaderboard 最后更新 2025-02-04，已停更（距本次抓取 2026-11-07 超过 21 个月），榜单不再接收新模型。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | DeepSeek-V3-Chat | — | 2802.81 | rating_raw=2802.8063572589163；ci_lower=2676.1794731376053；ci_upper=2932.5130863310915 |
| 2 | GPT-4o-2024-05-13 | — | 2797.45 | rating_raw=2797.448710767752；ci_lower=2675.349276101762；ci_upper=2943.371520060642 |
| 3 | Gemini-Exp-1114 | — | 2588.47 | rating_raw=2588.468691404191；ci_lower=2475.3466165217756；ci_upper=2708.117199822954 |
| 4 | DeepSeek-V2-Chat (2024-06-28) | — | 2555.22 | rating_raw=2555.2245621320753；ci_lower=2443.8890460226517；ci_upper=2674.9569586308253 |
| 5 | Gemini-Exp-1206 | — | 2537.26 | rating_raw=2537.2565325997857；ci_lower=2399.162291586093；ci_upper=2671.8000318033173 |
| 6 | DeepSeek-Coder-V2-Instruct | — | 2535.36 | rating_raw=2535.355122526941；ci_lower=2408.5985287675035；ci_upper=2646.6124615113736 |
| 7 | Qwen2.5-Coder-32B-Instruct | — | 2412.71 | rating_raw=2412.705632244665；ci_lower=2319.1599637748864；ci_upper=2543.814501852526 |
| 8 | GPT-4o-2024-11-20 | — | 2393.56 | rating_raw=2393.559972214529；ci_lower=2307.6745594774534；ci_upper=2488.754875546013 |
| 9 | GPT-4-Turbo-2024-04-09 | — | 2371.96 | rating_raw=2371.9580806018184；ci_lower=2275.108788712345；ci_upper=2470.3480114791773 |
| 10 | Claude-3.5-Sonnet-20240620 | — | 2297.4 | rating_raw=2297.4013663409964；ci_lower=2212.559535948698；ci_upper=2395.6327614133056 |
| 11 | Gemini-2.0-Flash-Exp | — | 2293.59 | rating_raw=2293.5872543655187；ci_lower=2184.267253311602；ci_upper=2417.4526210775743 |
| 12 | Claude-3.5-Haiku-20241022 | — | 2262.74 | rating_raw=2262.7417935540425；ci_lower=2167.337934795985；ci_upper=2359.3114052493975 |
| 13 | Llama-3.3-70B-Instruct | — | 2213.45 | rating_raw=2213.450621266057；ci_lower=2132.012648678862；ci_upper=2299.697168290357 |
| 14 | Athene-V2-Chat | — | 2158.11 | rating_raw=2158.111034464814；ci_lower=2062.9044473061244；ci_upper=2265.4901746156406 |
| 15 | GPT-4o-mini-2024-07-18 | — | 2112.44 | rating_raw=2112.4380152587837；ci_lower=2036.0387209945764；ci_upper=2200.3860775648504 |
| 16 | Codestral-2501 | — | 2081.32 | rating_raw=2081.3152434814383；ci_lower=1997.8963564643977；ci_upper=2167.483318894616 |
| 17 | Athene-V2-Agent | — | 2079.27 | rating_raw=2079.2656568034304；ci_lower=1985.2876382336542；ci_upper=2163.182645050531 |
| 18 | Gemini-Exp-1121 | — | 2060.25 | rating_raw=2060.245589207856；ci_lower=1975.5260898100246；ci_upper=2153.9168138654477 |
| 19 | GPT-4-0613 | — | 2052.2 | rating_raw=2052.1993324912055；ci_lower=1962.1467194281668；ci_upper=2134.0603550210626 |
| 20 | DeepSeek-V2.5-1210 | — | 2036.62 | rating_raw=2036.6243862043825；ci_lower=1898.2761138055212；ci_upper=2158.1117415631015 |
| 21 | Llama-3.1-70B-Instruct | — | 1990.28 | rating_raw=1990.2826536152556；ci_lower=1907.4897757550666；ci_upper=2086.2184035521627 |
| 22 | Claude-3.5-Sonnet-20241022 | — | 1989.34 | rating_raw=1989.3350110592235；ci_lower=1900.6930482927469；ci_upper=2081.1152062405563 |
| 23 | Claude-3-Opus-20240229 | — | 1976.97 | rating_raw=1976.97256215165；ci_lower=1899.1903618092963；ci_upper=2059.607494581301 |
| 24 | Qwen2.5-72B-Instruct | — | 1973.76 | rating_raw=1973.756414892215；ci_lower=1906.1312969680089；ci_upper=2046.4294405820558 |
| 25 | Hermes-2-Theta-Llama-3-70B | — | 1947.66 | rating_raw=1947.6587343711649；ci_lower=1873.161725180139；ci_upper=2031.6659821860312 |
| 26 | Gemini-1.5-Pro-API-0514 | — | 1945.7 | rating_raw=1945.6980939074563；ci_lower=1848.5558746324043；ci_upper=2031.1415601125689 |
| 27 | Phi-4 | — | 1901.92 | rating_raw=1901.9162970828825；ci_lower=1819.1809726279373；ci_upper=1970.5851394882238 |
| 28 | Gemini-1.5-Flash-API-0514 | — | 1776.6 | rating_raw=1776.5979506362403；ci_lower=1706.0351120615062；ci_upper=1851.272721258537 |
| 29 | Llama-3-70B-Instruct | — | 1749.88 | rating_raw=1749.882699752248；ci_lower=1680.9304592223466；ci_upper=1820.8753411505104 |
| 30 | Llama-3-70B-Synthia-v3.5 | — | 1687.38 | rating_raw=1687.383296753435；ci_lower=1608.7498653817704；ci_upper=1761.6472062296841 |

---

### BigCode 模型榜（HumanEval + MultiPL-E 多语言）

- **指标**：Win Rate (%) — 相对基线模型的胜率，越高越好　|　**数据日期**：2024-11-11　|　**⚠️ 陈旧**（距今 730 天，该榜疑似已停更）　|　**来源**：[Big Code Models Leaderboard](https://huggingface.co/spaces/bigcode/bigcode-models-leaderboard)
- **口径/说明**：数据取自 Space 仓库内静态文件 data/code_eval_board.csv（共 60 个模型），按 Win Rate 降序取 Top30；Average score 及各语言分数放 extra。评分影像：仅覆盖开放权重代码模型，且以 HumanEval/MultiPL-E 为口径。**停更警告**：Space 最后更新 2024-11-11，已停更（距本次抓取 2026-11-07 约 24 个月）；榜上最新模型为 2024 年的 Qwen2.5-Coder 系列。organization 列源数据未提供，记为 null（可从 model_url 的 owner 推断）。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen2.5-Coder-32B-Instruct | — | 59.17 | average_score=63.38；size_b=32.0；seq_length=32768.0 |
| 2 | Qwen2.5-Coder-32B | — | 56.67 | average_score=55.07；size_b=32.0；seq_length=32768.0 |
| 3 | OpenCodeInterpreter-DS-33B | — | 56.25 | average_score=53.32；size_b=33.0；seq_length=16384.0 |
| 4 | Nxcode-CQ-7B-orpo | — | 55.92 | average_score=55.24；size_b=7.0；seq_length=65536.0 |
| 5 | CodeQwen1.5-7B-Chat | — | 55.67 | average_score=54.95；size_b=7.0；seq_length=65536.0 |
| 6 | CodeFuse-DeepSeek-33b | — | 54.67 | average_score=51.69；size_b=33.0；seq_length=16384.0 |
| 7 | DeepSeek-Coder-33b-instruct | — | 52.25 | average_score=49.99；size_b=33.0；seq_length=16384.0 |
| 8 | Artigenz-Coder-DS-6.7B | — | 51.67 | average_score=48.19；size_b=6.7；seq_length=16384.0 |
| 9 | DeepSeek-Coder-7b-instruct | — | 50.58 | average_score=48.17；size_b=6.7；seq_length=16384.0 |
| 10 | OpenCodeInterpreter-DS-6.7B | — | 49.75 | average_score=47.14；size_b=6.7；seq_length=16384.0 |
| 11 | Phind-CodeLlama-34B-v2 | — | 49.42 | average_score=48.7；size_b=34.0；seq_length=16384.0 |
| 12 | Phind-CodeLlama-34B-v1 | — | 48.15 | average_score=46.9；size_b=34.0；seq_length=16384.0 |
| 13 | Phind-CodeLlama-34B-Python-v1 | — | 46.65 | average_score=45.25；size_b=34.0；seq_length=16384.0 |
| 14 | CodeQwen1.5-7B | — | 45.17 | average_score=40.47；size_b=7.0；seq_length=65536.0 |
| 15 | CodeLlama-70b-Instruct | — | 43.58 | average_score=42.64；size_b=70.0；seq_length=2048.0 |
| 16 | WizardCoder-Python-34B-V1.0 | — | 43.58 | average_score=41.95；size_b=34.0；seq_length=16384.0 |
| 17 | CodeLlama-70b | — | 43.21 | average_score=39.93；size_b=70.0；seq_length=16384.0 |
| 18 | DeepSeek-Coder-33b-base | — | 42.75 | average_score=38.07；size_b=33.0；seq_length=16384.0 |
| 19 | CodeLlama-70b-Python | — | 42.33 | average_score=39.61；size_b=70.0；seq_length=2048.0 |
| 20 | StarCoder2-15B | — | 39.92 | average_score=34.85；size_b=15.0；seq_length=16384.0 |
| 21 | CodeLlama-34b-Instruct | — | 38.65 | average_score=35.09；size_b=34.0；seq_length=16384.0 |
| 22 | WizardCoder-Python-13B-V1.0 | — | 38.35 | average_score=35.94；size_b=13.0；seq_length=16384.0 |
| 23 | DeepSeek-Coder-7b-base | — | 38.33 | average_score=33.54；size_b=6.7；seq_length=16384.0 |
| 24 | CodeLlama-34b | — | 37.81 | average_score=33.89；size_b=34.0；seq_length=16384.0 |
| 25 | CodeLlama-34b-Python | — | 36.96 | average_score=33.87；size_b=34.0；seq_length=16384.0 |
| 26 | WizardCoder-15B-V1.0 | — | 35.31 | average_score=32.07；size_b=15.0；seq_length=8192.0 |
| 27 | CodeLlama-13b-Instruct | — | 34.35 | average_score=31.29；size_b=13.0；seq_length=16384.0 |
| 28 | CodeGemma-7B | — | 33.83 | average_score=30.6；size_b=7.0；seq_length=8192.0 |
| 29 | CodeLlama-13b | — | 32.27 | average_score=28.35；size_b=13.0；seq_length=16384.0 |
| 30 | CodeLlama-13b-Python | — | 30.19 | average_score=28.67；size_b=13.0；seq_length=16384.0 |

---

### Terminal-Bench 2.0（终端 Agent 任务解决率）

- **指标**：score (0-1) — Terminal-Bench 2.0 任务解决率（89 个任务）　|　**数据日期**：2026-11-03　|　**来源**：[Red Hat Coding Agent Leaderboard](https://huggingface.co/spaces/red-hat-emerging-technologies/coding-agent-leaderboard)
- **口径/说明**：来源为 Red Hat Coding Agent Leaderboard 的 results.csv，其中 'Terminal Bench 2.0' 分组直接评测 terminal-bench/terminal-bench-2（89 tasks）。**注意**：原候选来源 harborframework/terminal-bench-2-leaderboard 取数失败（见 failed_sources），此为独立的第三方实测榜，**不是同一个榜单**，请勿与 tbench.ai 官方榜互相印证。**本表仅 2 条公开记录**：该榜当前只对 Qwen3.6-35B-A3B-NVFP4 一个模型跑了 Terminal-Bench 2.0，且分别在 OpenCode 与 Pi 两个 harness 下各一条；并非取数遗漏或分页截断（源 CSV 该分组实际就只有 2 行，已核验）。因此本表**不足以代表终端 Agent 的完整排名**。 榜单以其自身 metrics.score 降序排名（榜单未给 rank 字段，由本脚本按分数降序编号）。同一模型在不同 harness（Claude Code / OpenCode / Pi / OpenClaw / Codex / Qwen Code）下成绩不同，故按 (benchmark, harness, model) 三元组并列展示，harness 记录在 extra。**行数已核验非漏取**：results.csv 共 96 条数据行，按 benchmark.name 分组计数为 {'SWE-Bench Pro -- Ansible': 30, 'SWE-Bench Verified': 30, 'RH SWE-Bench': 11, 'ITBench AA': 10, 'Shellbench': 7, 'RH SWE-Bench v1.1': 6, 'Terminal Bench 2.0': 2}；本表对应分组共 2 条，已全量收录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.6-35B-A3B-NVFP4 | — | 0.36 | harness=Pi；benchmark=Terminal Bench 2.0；n_tasks=89.0 |
| 2 | Qwen3.6-35B-A3B-NVFP4 | — | 0.303 | harness=OpenCode；benchmark=Terminal Bench 2.0；n_tasks=89.0 |

---

### SWE-Bench Verified（真实 GitHub issue 修复，第三方 harness 实测）

- **指标**：score (0-1) — SWE-Bench Verified 解决率（500 个任务）　|　**数据日期**：2026-11-03　|　**来源**：[Red Hat Coding Agent Leaderboard](https://huggingface.co/spaces/red-hat-emerging-technologies/coding-agent-leaderboard)
- **口径/说明**：来源为 Red Hat Coding Agent Leaderboard 的 results.csv 中 'SWE-Bench Verified' 分组（benchmark repo = SWE-bench/SWE-bench_Verified，500 tasks）。这是第三方 harness 复现榜，与 nvidia/official 榜口径可能不同，请勿直接与官方 SWE-bench 榜数值比较。 榜单以其自身 metrics.score 降序排名（榜单未给 rank 字段，由本脚本按分数降序编号）。同一模型在不同 harness（Claude Code / OpenCode / Pi / OpenClaw / Codex / Qwen Code）下成绩不同，故按 (benchmark, harness, model) 三元组并列展示，harness 记录在 extra。**行数已核验非漏取**：results.csv 共 96 条数据行，按 benchmark.name 分组计数为 {'SWE-Bench Pro -- Ansible': 30, 'SWE-Bench Verified': 30, 'RH SWE-Bench': 11, 'ITBench AA': 10, 'Shellbench': 7, 'RH SWE-Bench v1.1': 6, 'Terminal Bench 2.0': 2}；本表对应分组共 30 条，已全量收录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.8-27B | — | 0.94 | harness=OpenCode；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 2 | Qwen3.8-27B-FP8 | — | 0.936 | harness=OpenCode；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 3 | Opus 4.8 | — | 0.868 | harness=Claude Code；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 4 | Qwen3.8-27B | — | 0.868 | harness=Claude Code；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 5 | Opus 4.8 | — | 0.834 | harness=OpenCode；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 6 | Qwen3.8-27B-FP8 | — | 0.822 | harness=Claude Code；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 7 | GPT 5.5 - high | — | 0.798 | harness=Codex；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 8 | Sonnet 4.6 | — | 0.796 | harness=Claude Code；benchmark=SWE-Bench Verified |
| 9 | Qwen3.6-27B-FP8 | — | 0.694 | harness=Pi；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 10 | Qwen3.6-27B-FP8 | — | 0.694 | harness=Claude Code；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 11 | Qwen3.8-27B-FP8 | — | 0.66 | harness=Pi；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 12 | Qwen3.6-35B-A3B-NVFP4 | — | 0.65 | harness=Pi；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 13 | Qwen3.6-27B-FP8 | — | 0.642 | harness=OpenCode；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 14 | Qwen3.6-35B-A3B-NVFP4 | — | 0.638 | harness=Qwen Code；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 15 | Qwen3.6-35B-A3B-NVFP4 | — | 0.632 | harness=Claude Code；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 16 | Qwen3.8-27B | — | 0.632 | harness=Pi；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 17 | Gemma4-31B-FP8 | — | 0.612 | harness=Claude Code；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 18 | Gemma4-31B-FP8 | — | 0.606 | harness=OpenCode；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 19 | Qwen3.6-35B-A3B-NVFP4 | — | 0.588 | harness=OpenClaw；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 20 | Gemma4-31B-FP8 | — | 0.574 | harness=Pi；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 21 | Qwen3.6-35B-A3B-NVFP4 | — | 0.548 | harness=OpenCode；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 22 | Nemotron-3-Super-120B-NVFP4 | — | 0.498 | harness=Pi；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 23 | Nemotron-3-Super-120B-NVFP4 | — | 0.472 | harness=Claude Code；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 24 | Nemotron-3-Super-120B-NVFP4 | — | 0.41 | harness=OpenCode；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 25 | GPT-OSS-120B | — | 0.376 | harness=Claude Code；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 26 | GPT-OSS-120B | — | 0.326 | harness=OpenCode；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 27 | Mistral-Small-4-119B-2603-NVFP4 | — | 0.318 | harness=OpenCode；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 28 | GPT-OSS-120B | — | 0.234 | harness=Pi；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 29 | Mistral-Small-4-119B-2603-NVFP4 | — | 0.232 | harness=Pi；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 30 | Mistral-Small-4-119B-2603-NVFP4 | — | 0.118 | harness=Claude Code；benchmark=SWE-Bench Verified；n_tasks=500.0 |

---

### SWE-Bench Pro — Ansible 子集（长上下文真实工程任务）

- **指标**：score (0-1) — SWE-Bench Pro (Ansible, 96 tasks) 解决率　|　**数据日期**：2026-11-03　|　**来源**：[Red Hat Coding Agent Leaderboard](https://huggingface.co/spaces/red-hat-emerging-technologies/coding-agent-leaderboard)
- **口径/说明**：来源为 Red Hat Coding Agent Leaderboard 的 results.csv 中 'SWE-Bench Pro -- Ansible' 分组（ScaleAI/SWE-bench_Pro 的 Ansible 子集，96 tasks）。 榜单以其自身 metrics.score 降序排名（榜单未给 rank 字段，由本脚本按分数降序编号）。同一模型在不同 harness（Claude Code / OpenCode / Pi / OpenClaw / Codex / Qwen Code）下成绩不同，故按 (benchmark, harness, model) 三元组并列展示，harness 记录在 extra。**行数已核验非漏取**：results.csv 共 96 条数据行，按 benchmark.name 分组计数为 {'SWE-Bench Pro -- Ansible': 30, 'SWE-Bench Verified': 30, 'RH SWE-Bench': 11, 'ITBench AA': 10, 'Shellbench': 7, 'RH SWE-Bench v1.1': 6, 'Terminal Bench 2.0': 2}；本表对应分组共 30 条，已全量收录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.8-27B | — | 0.896 | harness=OpenCode；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 2 | Qwen3.8-27B-FP8 | — | 0.875 | harness=OpenCode；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 3 | Qwen3.8-27B | — | 0.865 | harness=Claude Code；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 4 | Qwen3.8-27B-FP8 | — | 0.823 | harness=Claude Code；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 5 | Opus 4.8 | — | 0.781 | harness=OpenCode；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 6 | Qwen3.8-27B-FP8 | — | 0.76 | harness=Pi；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 7 | Qwen3.8-27B | — | 0.708 | harness=Pi；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 8 | Opus 4.8 | — | 0.698 | harness=Claude Code；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 9 | GPT 5.5 - high | — | 0.604 | harness=Codex；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 10 | Qwen3.6-27B-FP8 | — | 0.573 | harness=OpenCode；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 11 | Qwen3.6-27B-FP8 | — | 0.521 | harness=Claude Code；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 12 | Sonnet 4.6 | — | 0.5 | harness=Claude Code；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 13 | Qwen3.6-27B-FP8 | — | 0.49 | harness=Pi；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 14 | Qwen3.6-35B-A3B-NVFP4 | — | 0.479 | harness=Pi；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 15 | Gemma4-31B-FP8 | — | 0.469 | harness=Pi；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 16 | Qwen3.6-35B-A3B-NVFP4 | — | 0.458 | harness=Claude Code；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 17 | Qwen3.6-35B-A3B-NVFP4 | — | 0.438 | harness=Qwen Code；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 18 | Nemotron-3-Super-120B-NVFP4 | — | 0.432 | harness=Claude Code；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 19 | Gemma4-31B-FP8 | — | 0.417 | harness=Claude Code；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 20 | Gemma4-31B-FP8 | — | 0.417 | harness=OpenCode；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 21 | Qwen3.6-35B-A3B-NVFP4 | — | 0.406 | harness=OpenClaw；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 22 | Mistral-Small-4-119B-2603-NVFP4 | — | 0.385 | harness=OpenCode；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 23 | GPT-OSS-120B | — | 0.375 | harness=Claude Code；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 24 | Nemotron-3-Super-120B-NVFP4 | — | 0.375 | harness=Pi；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 25 | Qwen3.6-35B-A3B-NVFP4 | — | 0.375 | harness=OpenCode；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 26 | Mistral-Small-4-119B-2603-NVFP4 | — | 0.333 | harness=Pi；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 27 | GPT-OSS-120B | — | 0.333 | harness=OpenCode；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 28 | Nemotron-3-Super-120B-NVFP4 | — | 0.323 | harness=OpenCode；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 29 | GPT-OSS-120B | — | 0.292 | harness=Pi；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 30 | Mistral-Small-4-119B-2603-NVFP4 | — | 0.26 | harness=Claude Code；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |

---

### CWE-bench v2（安全漏洞修复，公开 100 题）

- **指标**：pass@1 (%) — 单次尝试修复率（pass@4 见 extra）　|　**数据日期**：2026-11-03　|　**来源**：[CWE-bench Leaderboard](https://huggingface.co/spaces/collinear-ai/cwe-bench-leaderboard)
- **口径/说明**：来源为静态 Space 仓库内 results.json（benchmark=CWE-bench v2 (public 100)，tasks=100，rollouts_per_task=4，updated=2026-11-03）。**该榜上就只有 11 个模型**（results.json 的 models 数组共 11 项，已逐条核对，非分页遗漏），不足 30 个，故为全量收录；rank 由本脚本按 pass1 降序编号（源数据未给 rank 字段）。**命名提示**：这是『用大模型修复 CWE 安全漏洞』的评测，属于 AI 安全/代码安全能力，不是通用代码生成能力，引用时请勿与 SWE-bench/代码生成榜混为一谈。organization 源数据未提供，记为 null。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon | — | 67.75 | pass4=81.0；cost_usd=3.92；rollouts=400 |
| 2 | Claude Opus 5.5 | — | 67.25 | pass4=78.0；cost_usd=1.83；rollouts=400 |
| 3 | Muse Wonder | — | 64.75 | pass4=79.0；cost_usd=2.54；rollouts=400 |
| 4 | GPT-6 Astra | — | 63.75 | pass4=70.0；cost_usd=3.86；rollouts=400 |
| 5 | DeepSeek V4.1 Flash (1017) | — | 57 | pass4=72.0；cost_usd=0.04；rollouts=400 |
| 6 | Grok 4.7 | — | 55.5 | pass4=74.0；cost_usd=2.86；rollouts=400 |
| 7 | Hy4 Preview | — | 52 | pass4=68.0；cost_usd=0.42；rollouts=400 |
| 8 | Mistral Large 4 | — | 46.25 | pass4=59.0；cost_usd=0.36；rollouts=400 |
| 9 | Qwen 3.8 Max (0902) | — | 45 | pass4=62.0；cost_usd=2.05；rollouts=400 |
| 10 | GLM 5.3 | — | 44 | pass4=65.0；cost_usd=0.6；rollouts=400 |
| 11 | Kimi K3.1 Pro | — | 41.5 | pass4=63.0；cost_usd=0.92；rollouts=400 |

---

## 四、语音识别与语音合成

### 语音识别·英文主榜（平均 WER）

- **指标**：Average WER (%)，越低越好　|　**数据日期**：2026-11-06　|　**来源**：[Open ASR Leaderboard](https://huggingface.co/spaces/hf-audio/open_asr_leaderboard)
- **口径/说明**：version_id=latest；show_llm=false；show_proprietary=true；max_size=33.7。榜单共 63 行，取榜面 rank 顺序前 30。rank 取自榜单 Rank 列。score = Average WER (%)，越低越好。extra 中 rtfx/size_b/n_languages/各数据集 WER 列均直接取自榜单；NA/NaN 记为 null。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | zoom/scribe_v2.1_pro | zoom | 4.28 | — |
| 2 | OtterAI/speech-v3.1 | OtterAI | 4.51 | — |
| 3 | microsoft/azure-speech-09-2026 | microsoft | 4.89 | — |
| 4 | p99lab/audrey-0.7 | p99lab | 5.01 | — |
| 5 | modulate/multilingual | modulate | 5.11 | rank_delta=▲1 |
| 6 | elevenlabs/scribe_v2 | elevenlabs | 5.16 | rank_delta=▼1 |
| 7 | reson8/resonant-1 | reson8 | 5.18 | — |
| 8 | sophea/asr-k1 | sophea | 5.27 | — |
| 9 | nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B | nvidia | 5.35 | rtfx=462.09；size_b=33.69 |
| 10 | assemblyai/universal-3-5-pro | assemblyai | 5.37 | rank_delta=▲1 |
| 11 | Qwen/Qwen3-ASR-1.7B-hf | Qwen | 5.42 | rank_delta=▼1；rtfx=819.3；size_b=2.04 |
| 12 | smallestai/pulse | smallestai | 5.74 | — |
| 13 | ibm-granite/granite-speech-5.0-2b | ibm-granite | 5.75 | rtfx=544.52；size_b=2.31 |
| 14 | CohereLabs/cohere-transcribe-03-2026 | CohereLabs | 5.77 | rtfx=902.46；size_b=2.0 |
| 15 | sprag/symphony | sprag | 5.9 | rank_delta=▲4 |
| 16 | HojoAI/Hojo-ASR-V1 | HojoAI | 5.92 | rank_delta=▼1；rtfx=72.37；size_b=5.18 |
| 17 | TheStageAI/thewhisper-large-v3-turbo | TheStageAI | 5.94 | rank_delta=▼1；rtfx=1176.77；size_b=0.8 |
| 18 | Edge0/ARK-ASR-0.6B | Edge0 | 5.97 | rank_delta=▼1；rtfx=660.66；size_b=1.15 |
| 19 | Edge0/ARK-ASR-3B | Edge0 | 5.97 | rank_delta=▲5；rtfx=479.11；size_b=3.75 |
| 20 | openai/gpt-transcribe | openai | 5.99 | rank_delta=▼2 |
| 21 | gladia/solaria-3 | gladia | 6 | rank_delta=▼1 |
| 22 | nvidia/parakeet-tdt-0.6b-v2 (fast-gpu-asr) | nvidia | 6.01 | rank_delta=▼1；rtfx=16942.54；size_b=0.6 |
| 23 | nvidia/canary-qwen-2.5b | nvidia | 6.01 | rtfx=861.56；size_b=2.5 |
| 24 | nvidia/parakeet-tdt-0.6b-v2 | nvidia | 6.03 | rank_delta=▲1；rtfx=5987.89；size_b=0.6 |
| 25 | bosonai/higgs-audio-v3-stt | bosonai | 6.04 | rank_delta=▲3；rtfx=109.95；size_b=2.68 |
| 26 | ibm-granite/granite-speech-4.1-2b | ibm-granite | 6.05 | rank_delta=▲4；rtfx=544.94；size_b=2.0 |
| 27 | ibm-granite/granite-speech-5.0-470m-turboctc-nc | ibm-granite | 6.08 | rtfx=20831.46；size_b=0.47 |
| 28 | nvidia/parakeet-tdt-0.6b-v3 (fast-gpu-asr) | nvidia | 6.1 | rank_delta=▼2；rtfx=14125.69；size_b=0.6 |
| 29 | ibm-granite/granite-speech-4.1-2b-nar | ibm-granite | 6.17 | rank_delta=▲5；rtfx=2069.53；size_b=2.0 |
| 30 | nvidia/parakeet-tdt-0.6b-v3 | nvidia | 6.19 | rank_delta=▲1；rtfx=6132.34；size_b=0.6 |

---

### 语音识别·多语言榜（Language averages）

- **指标**：Average WER (%)，越低越好（仅覆盖 9/9 语言的模型有均值）　|　**数据日期**：2026-11-06　|　**来源**：[Open ASR Leaderboard (Multilingual)](https://huggingface.co/spaces/hf-audio/open_asr_leaderboard)
- **⚠️ 注意**：本表有 **23/30** 行在来源榜单上**无指标/无名次**，已与有名次的行分开列出（下方第二张表不构成排名）
- **口径/说明**：端点 /_render_multilingual_combined（zoom="Language averages"，version_id=latest，show_proprietary=true），并另取 9 个单语言榜（每语言一次调用）用于补全排名。**口径说明（重要）**：合并视图仅在模型覆盖全部 9 种语言时才给出 Average WER —— latest 版本 51 行中仅 7 行覆盖 9/9 且有均值/名次，其余 44 行均值与名次均为空（NaN/—），若直接取「榜面前 30」等于按覆盖度而非准确率排序。因此本表 rank 采用：先按合并榜真实名次（1-7），再按覆盖语言数、并以德语榜名次作确定性次序补足到 30 行；即 rank 为**本表展示序号**，非单一榜单原始名次，各行原始名次见 extra.combined_board_rank 与 extra.lang_ranks。score = 合并榜 Average WER (%)，仅有均值的行有值，其余为 null（不自行计算跨语言平均，避免自造指标）；extra.wer_by_lang / extra.lang_ranks 为各单语言榜的真实 WER 与真实名次。单语言榜行数：de=43, fr=42, it=41, es=42, pt=42, hi=33, nl=38, hy=17, en=31。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | elevenlabs/scribe_v2 | elevenlabs | 4.04 | coverage=9/9；lang_ranks={'de': 2, 'fr': 2, 'it': 2, 'es': 2, 'pt': 1, 'hi': 3, 'nl': 2, 'hy': 1, 'en': 2}；wer_by_lang={'de': 2.28, 'fr': 3.28, 'it': 2.51, 'es': 2.32, 'pt': 2.9, 'hi': 8.45, 'nl': 3.26, 'hy': 5.41, 'en': 5.93} |
| 2 | openai/gpt-transcribe | openai | 5.23 | coverage=9/9；lang_ranks={'de': 12, 'fr': 16, 'it': 11, 'es': 9, 'pt': 6, 'hi': 4, 'nl': 10, 'hy': 11, 'en': 11}；wer_by_lang={'de': 2.84, 'fr': 4.82, 'it': 3.48, 'es': 2.74, 'pt': 3.74, 'hi': 8.59, 'nl': 4.32, 'hy': 9.72, 'en': 6.8} |
| 3 | facebook/omniASR-LLM-7B-v2 | facebook | 7.25 | coverage=9/9；lang_ranks={'de': 28, 'fr': 19, 'it': 12, 'es': 20, 'pt': 21, 'hi': 15, 'nl': 32, 'hy': 3, 'en': 26}；wer_by_lang={'de': 4.39, 'fr': 5.25, 'it': 3.61, 'es': 3.38, 'pt': 5.18, 'hi': 14.83, 'nl': 12.34, 'hy': 6.82, 'en': 9.45} |
| 4 | facebook/omniASR-CTC-7B-v2 | facebook | 9.03 | coverage=9/9；lang_ranks={'de': 30, 'fr': 32, 'it': 21, 'es': 32, 'pt': 30, 'hi': 24, 'nl': 23, 'hy': 7, 'en': 31}；wer_by_lang={'de': 5.95, 'fr': 7.57, 'it': 4.67, 'es': 4.43, 'pt': 6.5, 'hi': 22.56, 'nl': 7.32, 'hy': 8.96, 'en': 13.27} |
| 5 | assemblyai/universal-3-5-pro | assemblyai | 9.49 | coverage=9/9；lang_ranks={'de': 3, 'fr': 7, 'it': 7, 'es': 4, 'pt': 3, 'hi': 11, 'nl': 3, 'hy': 15, 'en': 8}；wer_by_lang={'de': 2.42, 'fr': 3.92, 'it': 3.24, 'es': 2.51, 'pt': 3.45, 'hi': 12.45, 'nl': 3.38, 'hy': 47.8, 'en': 6.21} |
| 6 | modulate/multilingual | modulate | 12.04 | coverage=9/9；lang_ranks={'de': 15, 'fr': 9, 'it': 6, 'es': 12, 'pt': 15, 'hi': 29, 'nl': 7, 'hy': 17, 'en': 3}；wer_by_lang={'de': 3.14, 'fr': 4.03, 'it': 3.04, 'es': 2.82, 'pt': 4.9, 'hi': 29.62, 'nl': 4.2, 'hy': 50.64, 'en': 5.96} |
| 7 | openai/whisper-large-v3 | openai | 12.86 | coverage=9/9；lang_ranks={'de': 21, 'fr': 26, 'it': 19, 'es': 19, 'pt': 19, 'hi': 30, 'nl': 11, 'hy': 16, 'en': 21}；wer_by_lang={'de': 4.0, 'fr': 6.24, 'it': 4.51, 'es': 3.35, 'pt': 4.94, 'hi': 29.86, 'nl': 4.43, 'hy': 50.14, 'en': 8.24} |

**以下 23 行在来源榜单上无均值/无名次**（仅按来源的覆盖度等次序列出，**不构成排名**，请勿当作第 8 名之后的名次）：

| 模型 | 机构 | 分数 | 备注 |
|---|---|---|---|
| microsoft/azure-speech-09-2026 | microsoft | — | coverage=8/9；lang_ranks={'de': 1, 'fr': 1, 'it': 1, 'es': 1, 'pt': 2, 'hi': 7, 'nl': 1, 'en': 1}；wer_by_lang={'de': 1.78, 'fr': 3.1, 'it': 2.26, 'es': 2.17, 'pt': 2.94, 'hi': 9.14, 'nl': 2.9, 'en': 5.55} |
| mistralai/Voxtral-Small-24B-2507 | mistralai | — | coverage=8/9；lang_ranks={'de': 6, 'fr': 6, 'it': 10, 'es': 5, 'pt': 7, 'hi': 23, 'nl': 4, 'en': 20}；wer_by_lang={'de': 2.58, 'fr': 3.91, 'it': 3.42, 'es': 2.6, 'pt': 3.77, 'hi': 22.26, 'nl': 4.04, 'en': 7.44} |
| sprag/symphony | sprag | — | coverage=8/9；lang_ranks={'de': 7, 'fr': 5, 'it': 13, 'es': 13, 'pt': 13, 'hi': 10, 'nl': 18, 'en': 12}；wer_by_lang={'de': 2.63, 'fr': 3.89, 'it': 3.66, 'es': 2.85, 'pt': 4.22, 'hi': 11.62, 'nl': 6.34, 'en': 6.85} |
| nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B | nvidia | — | coverage=8/9；lang_ranks={'de': 11, 'fr': 8, 'it': 14, 'es': 11, 'pt': 12, 'hi': 8, 'nl': 16, 'en': 6}；wer_by_lang={'de': 2.79, 'fr': 3.96, 'it': 3.68, 'es': 2.82, 'pt': 4.08, 'hi': 9.6, 'nl': 5.88, 'en': 6.13} |
| Qwen/Qwen3-ASR-1.7B-hf | Qwen | — | coverage=8/9；lang_ranks={'de': 18, 'fr': 23, 'it': 31, 'es': 25, 'pt': 25, 'hi': 12, 'nl': 27, 'en': 7}；wer_by_lang={'de': 3.88, 'fr': 5.63, 'it': 5.42, 'es': 3.7, 'pt': 6.16, 'hi': 12.74, 'nl': 7.89, 'en': 6.15} |
| mistralai/Voxtral-Mini-3B-2507 | mistralai | — | coverage=8/9；lang_ranks={'de': 25, 'fr': 24, 'it': 26, 'es': 28, 'pt': 16, 'hi': 26, 'nl': 17, 'en': 22}；wer_by_lang={'de': 4.27, 'fr': 5.93, 'it': 5.03, 'es': 3.91, 'pt': 4.9, 'hi': 25.26, 'nl': 6.21, 'en': 8.32} |
| meta/muse-voice-transcribe | meta | — | coverage=8/9；lang_ranks={'de': 27, 'fr': 28, 'it': 25, 'es': 23, 'pt': 17, 'hi': 2, 'nl': 19, 'en': 15}；wer_by_lang={'de': 4.32, 'fr': 6.81, 'it': 4.98, 'es': 3.64, 'pt': 4.9, 'hi': 7.16, 'nl': 6.37, 'en': 7.0} |
| facebook/omniASR-LLM-3B-v2 | facebook | — | coverage=8/9；lang_ranks={'de': 29, 'fr': 30, 'it': 27, 'es': 29, 'pt': 32, 'hi': 17, 'nl': 21, 'hy': 4}；wer_by_lang={'de': 5.54, 'fr': 6.93, 'it': 5.03, 'es': 4.0, 'pt': 7.06, 'hi': 15.48, 'nl': 7.06, 'hy': 6.98} |
| openai/whisper-large-v3-turbo | openai | — | coverage=8/9；lang_ranks={'de': 31, 'fr': 27, 'it': 32, 'es': 27, 'pt': 14, 'hi': 33, 'nl': 15, 'en': 25}；wer_by_lang={'de': 6.12, 'fr': 6.74, 'it': 5.43, 'es': 3.85, 'pt': 4.62, 'hi': 41.55, 'nl': 5.69, 'en': 8.75} |
| facebook/omniASR-CTC-3B-v2 | facebook | — | coverage=8/9；lang_ranks={'de': 32, 'fr': 34, 'it': 28, 'es': 33, 'pt': 31, 'hi': 25, 'nl': 26, 'hy': 9}；wer_by_lang={'de': 6.15, 'fr': 8.12, 'it': 5.12, 'es': 4.53, 'pt': 6.52, 'hi': 24.86, 'nl': 7.56, 'hy': 9.3} |
| facebook/omniASR-LLM-1B-v2 | facebook | — | coverage=8/9；lang_ranks={'de': 33, 'fr': 31, 'it': 24, 'es': 31, 'pt': 34, 'hi': 16, 'nl': 28, 'hy': 5}；wer_by_lang={'de': 6.24, 'fr': 7.02, 'it': 4.9, 'es': 4.3, 'pt': 7.26, 'hi': 15.36, 'nl': 8.03, 'hy': 7.46} |
| mistralai/Voxtral-Mini-4B-Realtime-2602 | mistralai | — | coverage=8/9；lang_ranks={'de': 34, 'fr': 33, 'it': 33, 'es': 30, 'pt': 26, 'hi': 27, 'nl': 29, 'en': 28}；wer_by_lang={'de': 6.34, 'fr': 7.8, 'it': 6.44, 'es': 4.19, 'pt': 6.22, 'hi': 25.38, 'nl': 9.18, 'en': 9.72} |
| Qwen/Qwen3-ASR-0.6B-hf | Qwen | — | coverage=8/9；lang_ranks={'de': 36, 'fr': 35, 'it': 39, 'es': 38, 'pt': 41, 'hi': 20, 'nl': 33, 'en': 18}；wer_by_lang={'de': 6.65, 'fr': 8.74, 'it': 9.1, 'es': 5.72, 'pt': 10.0, 'hi': 18.57, 'nl': 13.5, 'en': 7.07} |
| google/gemma-4-E4B-it | google | — | coverage=8/9；lang_ranks={'de': 37, 'fr': 39, 'it': 37, 'es': 40, 'pt': 37, 'hi': 14, 'nl': 31, 'en': 30}；wer_by_lang={'de': 7.59, 'fr': 10.32, 'it': 8.72, 'es': 6.3, 'pt': 8.62, 'hi': 14.31, 'nl': 11.36, 'en': 13.2} |
| facebook/omniASR-CTC-1B-v2 | facebook | — | coverage=8/9；lang_ranks={'de': 39, 'fr': 38, 'it': 34, 'es': 37, 'pt': 39, 'hi': 28, 'nl': 30, 'hy': 12}；wer_by_lang={'de': 8.4, 'fr': 10.29, 'it': 6.49, 'es': 5.6, 'pt': 8.96, 'hi': 25.4, 'nl': 9.8, 'hy': 13.33} |
| nvidia/nemotron-3.5-asr-streaming-0.6b | nvidia | — | coverage=8/9；lang_ranks={'de': 40, 'fr': 36, 'it': 38, 'es': 35, 'pt': 36, 'hi': 13, 'nl': 34, 'en': 29}；wer_by_lang={'de': 8.94, 'fr': 9.41, 'it': 8.78, 'es': 5.44, 'pt': 8.25, 'hi': 14.18, 'nl': 14.43, 'en': 11.09} |
| facebook/omniASR-LLM-300M-v2 | facebook | — | coverage=8/9；lang_ranks={'de': 41, 'fr': 37, 'it': 35, 'es': 39, 'pt': 40, 'hi': 19, 'nl': 38, 'hy': 10}；wer_by_lang={'de': 9.04, 'fr': 10.04, 'it': 7.01, 'es': 5.84, 'pt': 9.52, 'hi': 18.28, 'nl': 22.66, 'hy': 9.65} |
| microsoft/VibeVoice-ASR-HF | microsoft | — | coverage=8/9；lang_ranks={'de': 42, 'fr': 41, 'it': 41, 'es': 41, 'pt': 35, 'hi': 32, 'nl': 36, 'en': 27}；wer_by_lang={'de': 14.12, 'fr': 14.03, 'it': 12.23, 'es': 6.59, 'pt': 7.78, 'hi': 39.94, 'nl': 16.37, 'en': 9.54} |
| facebook/omniASR-CTC-300M-v2 | facebook | — | coverage=8/9；lang_ranks={'de': 43, 'fr': 42, 'it': 40, 'es': 42, 'pt': 42, 'hi': 31, 'nl': 37, 'hy': 14}；wer_by_lang={'de': 16.4, 'fr': 18.58, 'it': 11.59, 'es': 9.98, 'pt': 14.34, 'hi': 37.58, 'nl': 18.31, 'hy': 23.05} |
| reson8/resonant-1 | reson8 | — | coverage=7/9；lang_ranks={'de': 9, 'fr': 11, 'it': 4, 'es': 7, 'pt': 5, 'nl': 8, 'en': 4}；wer_by_lang={'de': 2.76, 'fr': 4.1, 'it': 2.97, 'es': 2.64, 'pt': 3.48, 'nl': 4.24, 'en': 5.99} |
| speechmatics/enhanced | speechmatics | — | coverage=7/9；lang_ranks={'de': 10, 'fr': 17, 'it': 30, 'es': 8, 'pt': 20, 'hi': 18, 'nl': 14}；wer_by_lang={'de': 2.78, 'fr': 4.9, 'it': 5.42, 'es': 2.73, 'pt': 4.96, 'hi': 16.64, 'nl': 5.3} |
| TheStageAI/thewhisper-large-v3-turbo | TheStageAI | — | coverage=7/9；lang_ranks={'de': 13, 'fr': 14, 'it': 9, 'es': 14, 'pt': 9, 'nl': 5, 'en': 10}；wer_by_lang={'de': 3.04, 'fr': 4.41, 'it': 3.34, 'es': 2.86, 'pt': 3.85, 'nl': 4.17, 'en': 6.74} |
| CohereLabs/cohere-transcribe-03-2026 | CohereLabs | — | coverage=7/9；lang_ranks={'de': 14, 'fr': 10, 'it': 5, 'es': 10, 'pt': 23, 'nl': 6, 'en': 9}；wer_by_lang={'de': 3.1, 'fr': 4.03, 'it': 2.99, 'es': 2.81, 'pt': 6.0, 'nl': 4.17, 'en': 6.72} |

---

### 语音合成·英文主榜（TTS，平均 WER）

- **指标**：Average WER (%)，越低越好（附 UTMOS ↑）　|　**数据日期**：2026-11-03　|　**来源**：[Open TTS Leaderboard](https://huggingface.co/spaces/hf-audio/open_tts_leaderboard)
- **口径/说明**：端点 /_refresh_leaderboard，version=latest；语言=🇬🇧 English；datasets=Seed-TTS + CV3-Eval + MiniMax；clone(声音克隆)=false；max_size=35.3。榜单共 37 行，取榜面 rank 顺序前 30。rank 取自榜单 Rank 列。score = Average WER (%)，越低越好（TTS 榜按其自身排序）；extra 含 RTFx/UTMOS(en)/Size/License/语言数/克隆与批量推理支持。支持标记 ✅ 记为 true，破折号记为 false。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | inclusionAI/Ming-3.0-tts-0.5B | inclusionAI | 0.66 | average_rtfx=1.17；utmos_en=4.28；size_b=1.48 |
| 2 | hexgrad/Kokoro-82M | hexgrad | 0.69 | average_rtfx=73.96；utmos_en=4.51；size_b=0.08 |
| 3 | sahilmahendrakar/Paradee-8M-v1.0 | sahilmahendrakar | 0.71 | average_rtfx=6.7；utmos_en=4.39；size_b=0.01 |
| 4 | gradium/phonon-31m-en | gradium | 0.73 | average_rtfx=4.16；utmos_en=4.45；size_b=0.04 |
| 5 | gradium/phonon-40m-en | gradium | 0.74 | average_rtfx=3.48；utmos_en=4.45；size_b=0.05 |
| 6 | Supertone/supertonic-3 | Supertone | 0.74 | average_rtfx=56.73；utmos_en=4.45；size_b=0.1 |
| 7 | fishaudio/s2-pro | fishaudio | 0.76 | average_rtfx=0.4；utmos_en=4.44；size_b=4.95 |
| 8 | LiquidAI/LFM3-Audio-2B | LiquidAI | 0.8 | average_rtfx=14.69；utmos_en=4.45；size_b=2.05 |
| 9 | FunAudioLLM/Fun-CosyVoice3-0.5B-2512 (RL) | FunAudioLLM | 0.82 | average_rtfx=2.85；utmos_en=4.2；size_b=0.11 |
| 10 | kyutai/pocket-tts | kyutai | 0.83 | average_rtfx=9.13；utmos_en=4.36；size_b=0.1 |
| 11 | Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice | Qwen | 0.85 | average_rtfx=14.06；utmos_en=4.42；size_b=1.92 |
| 12 | ResembleAI/chatterbox (ChatterboxTTS) | ResembleAI | 0.89 | average_rtfx=2.22；utmos_en=4.4；size_b=0.8 |
| 13 | LiquidAI/LFM2.5-Audio-1.5B | LiquidAI | 0.93 | average_rtfx=1.92；utmos_en=4.34；size_b=1.53 |
| 14 | microsoft/VibeVoice-Realtime-0.5B | microsoft | 0.94 | average_rtfx=2.69；utmos_en=4.46；size_b=1.36 |
| 15 | BreezeBlue/Breeze-TTS-2 | BreezeBlue | 1.04 | average_rtfx=3.3；utmos_en=3.9；size_b=3.47 |
| 16 | k2-fsa/OmniVoice | k2-fsa | 1.09 | average_rtfx=40.99；utmos_en=4.37；size_b=0.81 |
| 17 | nvidia/magpie_tts_multilingual_357m | nvidia | 1.15 | average_rtfx=13.17；utmos_en=4.46；size_b=0.31 |
| 18 | maya-research/maya2-native | maya-research | 1.16 | average_rtfx=106.12；utmos_en=4.14；size_b=2.03 |
| 19 | facebook/seamless-m4t-v2-large | facebook | 1.17 | average_rtfx=172.3；utmos_en=3.99；size_b=1.67 |
| 20 | bosonai/higgs-tts-2-3b-base | bosonai | 1.21 | average_rtfx=17.82；utmos_en=4.36；size_b=5.38 |
| 21 | owensong/Inflect-Micro-v2 | owensong | 1.28 | average_rtfx=91.23；utmos_en=4.4；size_b=0.01 |
| 22 | microsoft/speecht5_tts | microsoft | 1.3 | average_rtfx=119.07；utmos_en=4.26；size_b=0.14 |
| 23 | tencent/AuK | tencent | 1.32 | average_rtfx=6.79；utmos_en=3.87；size_b=1.53 |
| 24 | IndexTeam/IndexTTS-2.5 | IndexTeam | 1.33 | average_rtfx=2.33；utmos_en=3.68；size_b=1.67 |
| 25 | fishaudio/drama-3 | fishaudio | 1.4 | average_rtfx=24.36；utmos_en=4.45；size_b=35.0 |
| 26 | OpenMOSS-Team/MOSS-TTS | OpenMOSS-Team | 1.5 | average_rtfx=3.19；utmos_en=4.25；size_b=8.49 |
| 27 | tencent/AuK-Flash | tencent | 1.55 | average_rtfx=40.64；utmos_en=3.95；size_b=1.53 |
| 28 | Qwen/Qwen3-Omni-30B-A3B-Instruct | Qwen | 1.62 | average_rtfx=11.99；utmos_en=4.44；size_b=35.26 |
| 29 | mistralai/Voxtral-4B-TTS-2603 | mistralai | 1.64 | average_rtfx=45.84；utmos_en=4.28；size_b=4.0 |
| 30 | bosonai/higgs-tts-3-4b | bosonai | 1.93 | average_rtfx=63.55；utmos_en=4.4；size_b=4.65 |

---

## 五、嵌入检索、工具调用与其他专项能力

### 文本嵌入/检索（MTEB 英文任务均值）

- **指标**：Mean task score (0-100)　|　**数据日期**：2026-11-07　|　**来源**：[MTEB / MMTEB Leaderboard](https://huggingface.co/datasets/mteb/results)
- **口径/说明**：聚合口径（可复现）：数据源 dataset mteb/results（8,926,278 行，10 列），经 datasets-server parquet 端点下载 4 个分片后合并。筛选条件：is_public==True 且 score 非空；**剔除速度类任务**（task_name 匹配 GPU/CPU/Speed/Throughput，如 GPUSpeedTask、CPUSpeedTask）——这些任务的 score 是吞吐量(最高约 76860)而非 0–1 质量分，若不剔除会主导均值；并进一步只保留 score 落在 [-0.5, 1.5] 内的记录（剔除越界的非质量指标）。语言过滤：task 的语言列表中包含 'eng-Latn'（英文任务）。算法：对每个模型，取该模型在全部英文任务上的 score 求算术平均（每个 task_name 一行，按 task_name 去重后取均值）；要求该模型覆盖 ≥100 个不同英文任务才进入排名。共 1014 个英文任务参与。分值为 0–100 折算（原始均值 ×100）。注意：这是本任务自算的聚合口径，非 MTEB 官方榜单页面数值，与官网 MMTEB/English v2 分栏不保证逐一一致。列 organization 由 model_name 的命名空间推导。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | BAAI/bge-m3 | BAAI | 77.75 | n_tasks=216；scope=eng-Latn tasks |
| 2 | infly/inf-retriever-v1 | infly | 67.74 | n_tasks=109；scope=eng-Latn tasks |
| 3 | DataScience-UIBK/uibk-embedding-v1 | DataScience-UIBK | 67.69 | n_tasks=107；scope=eng-Latn tasks |
| 4 | jinaai/jina-embeddings-v4 | jinaai | 65.85 | n_tasks=138；scope=eng-Latn tasks |
| 5 | KaLM-Embedding/KaLM-embedding-multilingual-mini-instruct-v2.5 | KaLM-Embedding | 65.44 | n_tasks=107；scope=eng-Latn tasks |
| 6 | BAAI/bge-small-en | BAAI | 63.12 | n_tasks=117；scope=eng-Latn tasks |
| 7 | LCO-Embedding/LCO-Embedding-Omni-7B | LCO-Embedding | 62.27 | n_tasks=370；scope=eng-Latn tasks |
| 8 | microsoft/harrier-oss-v1-0.6b | microsoft | 62.16 | n_tasks=143；scope=eng-Latn tasks |
| 9 | mongodb/voyage-multimodal-3 | mongodb | 61.38 | n_tasks=166；scope=eng-Latn tasks |
| 10 | dnotitia/DNA-VL-STEER-2B | dnotitia | 60.75 | n_tasks=132；scope=eng-Latn tasks |
| 11 | ibm-granite/granite-embedding-english-r2 | ibm-granite | 60.74 | n_tasks=121；scope=eng-Latn tasks |
| 12 | LCO-Embedding/LCO-Embedding-Omni-3B | LCO-Embedding | 60.39 | n_tasks=369；scope=eng-Latn tasks |
| 13 | openai/text-embedding-ada-002 | openai | 59.64 | n_tasks=108；scope=eng-Latn tasks |
| 14 | microsoft/harrier-oss-v1-270m | microsoft | 59.48 | n_tasks=138；scope=eng-Latn tasks |
| 15 | BAAI/bge-large-en | BAAI | 59.18 | n_tasks=143；scope=eng-Latn tasks |
| 16 | infly/inf-retriever-v1-1.5b | infly | 59.12 | n_tasks=111；scope=eng-Latn tasks |
| 17 | ibm-granite/granite-embedding-small-english-r2 | ibm-granite | 58.76 | n_tasks=125；scope=eng-Latn tasks |
| 18 | Qwen/Qwen3-VL-Embedding-2B | Qwen | 58.76 | n_tasks=130；scope=eng-Latn tasks |
| 19 | Haon-Chen/e5-omni-7B | Haon-Chen | 58.43 | n_tasks=299；scope=eng-Latn tasks |
| 20 | BAAI/bge-base-en | BAAI | 57.83 | n_tasks=135；scope=eng-Latn tasks |
| 21 | QuanSun/EVA02-CLIP-bigE-14-plus | QuanSun | 56.08 | n_tasks=132；scope=eng-Latn tasks |
| 22 | laion/CLIP-ViT-bigG-14-laion2B-39B-b160k | laion | 56.07 | n_tasks=136；scope=eng-Latn tasks |
| 23 | Alibaba-NLP/gte-base-en-v1.5 | Alibaba-NLP | 55.93 | n_tasks=105；scope=eng-Latn tasks |
| 24 | Qwen/Qwen3-Embedding-8B | Qwen | 55.48 | n_tasks=239；scope=eng-Latn tasks |
| 25 | laion/CLIP-ViT-H-14-laion2B-s32B-b79K | laion | 55.28 | n_tasks=132；scope=eng-Latn tasks |
| 26 | laion/CLIP-ViT-L-14-DataComp.XL-s13B-b90K | laion | 55.17 | n_tasks=132；scope=eng-Latn tasks |
| 27 | QuanSun/EVA02-CLIP-bigE-14 | QuanSun | 55.06 | n_tasks=132；scope=eng-Latn tasks |
| 28 | google/siglip-large-patch16-256 | google | 55.02 | n_tasks=132；scope=eng-Latn tasks |
| 29 | laion/CLIP-ViT-g-14-laion2B-s34B-b88K | laion | 54.9 | n_tasks=132；scope=eng-Latn tasks |
| 30 | encord-team/ebind-audio-vision | encord-team | 54.36 | n_tasks=182；scope=eng-Latn tasks |

---

### 文本检索（MTEB Retrieval 任务均值）

- **指标**：Mean retrieval score (0-100)　|　**数据日期**：2026-11-07　|　**来源**：[MTEB / MMTEB Leaderboard](https://huggingface.co/datasets/mteb/results)
- **口径/说明**：聚合口径（可复现）：数据源 dataset mteb/results 全量 8,926,278 行；筛选 is_public==True 且 score 非空、**剔除速度类任务**（GPU/CPU/Speed/Throughput）并只保留 score∈[-0.5,1.5]，且 task_name 含 'Retrieval'（检索类任务，覆盖全部语言）；算法：对每个模型在全部检索任务上的 score 求算术平均（按 task_name 去重），要求覆盖 ≥20 个不同检索任务才进入排名；共 465 个检索任务参与。分值为 0–100 折算（原始均值 ×100）。本表为自算聚合口径，非 MTEB 官方页面数值。注：另有『多语言任务（language 字段 >1 种语言）』切片，但该切片以语言识别类任务（NordicLangClassification / IndicLangClassification 等）为绝对主体，不构成有意义的检索能力排名，故未单独出表。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | google/gemini-embedding-001 | google | 86.45 | n_tasks=40；scope=Retrieval tasks (all languages) |
| 2 | tencent/KaLM-Embedding-Gemma3-12B-2511 | tencent | 85.88 | n_tasks=21；scope=Retrieval tasks (all languages) |
| 3 | Octen/Octen-Embedding-8B | Octen | 85.6 | n_tasks=31；scope=Retrieval tasks (all languages) |
| 4 | nvidia/llama-embed-nemotron-8b | nvidia | 83.99 | n_tasks=23；scope=Retrieval tasks (all languages) |
| 5 | Qwen/Qwen3-Embedding-8B | Qwen | 82.11 | n_tasks=113；scope=Retrieval tasks (all languages) |
| 6 | mongodb/voyage-3-large | mongodb | 80.13 | n_tasks=21；scope=Retrieval tasks (all languages) |
| 7 | codefuse-ai/F2LLM-v2-14B | codefuse-ai | 77.79 | n_tasks=138；scope=Retrieval tasks (all languages) |
| 8 | Qwen/Qwen3-Embedding-4B | Qwen | 77.42 | n_tasks=105；scope=Retrieval tasks (all languages) |
| 9 | google/embeddinggemma-2 | google | 77.41 | n_tasks=48；scope=Retrieval tasks (all languages) |
| 10 | codefuse-ai/F2LLM-v2-8B | codefuse-ai | 76.92 | n_tasks=138；scope=Retrieval tasks (all languages) |
| 11 | mongodb/voyage-multilingual-2 | mongodb | 76.26 | n_tasks=23；scope=Retrieval tasks (all languages) |
| 12 | ICT-TIME-and-Querit/ICT-TIME-and-Querit-embedding-v1 | ICT-TIME-and-Querit | 76.24 | n_tasks=45；scope=Retrieval tasks (all languages) |
| 13 | mongodb/voyage-3 | mongodb | 75.98 | n_tasks=46；scope=Retrieval tasks (all languages) |
| 14 | mongodb/voyage-3.5 | mongodb | 75.35 | n_tasks=28；scope=Retrieval tasks (all languages) |
| 15 | codefuse-ai/F2LLM-v2-4B | codefuse-ai | 75.21 | n_tasks=138；scope=Retrieval tasks (all languages) |
| 16 | BidirLM/BidirLM-1B-Embedding | BidirLM | 75.05 | n_tasks=23；scope=Retrieval tasks (all languages) |
| 17 | jinaai/jina-embeddings-v5-text-small | jinaai | 74.81 | n_tasks=105；scope=Retrieval tasks (all languages) |
| 18 | ai-sage/Giga-Embeddings-instruct-10B-A1.8B-0826 | ai-sage | 74.79 | n_tasks=23；scope=Retrieval tasks (all languages) |
| 19 | ICT-TIME-and-Querit/BOOM_4B_v1 | ICT-TIME-and-Querit | 74.48 | n_tasks=69；scope=Retrieval tasks (all languages) |
| 20 | Cohere/Cohere-embed-multilingual-v3.0 | Cohere | 74.15 | n_tasks=66；scope=Retrieval tasks (all languages) |
| 21 | BidirLM/BidirLM-1.7B-Embedding | BidirLM | 74.02 | n_tasks=23；scope=Retrieval tasks (all languages) |
| 22 | jinaai/jina-embeddings-v5-text-nano | jinaai | 73.61 | n_tasks=62；scope=Retrieval tasks (all languages) |
| 23 | lightonai/GTE-ModernColBERT-v1 | lightonai | 73.31 | n_tasks=20；scope=Retrieval tasks (all languages) |
| 24 | lightonai/mLateOn | lightonai | 73.3 | n_tasks=21；scope=Retrieval tasks (all languages) |
| 25 | Lajavaness/bilingual-embedding-large | Lajavaness | 73.13 | n_tasks=63；scope=Retrieval tasks (all languages) |
| 26 | microsoft/harrier-oss-v1-0.6b | microsoft | 73.13 | n_tasks=74；scope=Retrieval tasks (all languages) |
| 27 | codefuse-ai/F2LLM-v2-1.7B | codefuse-ai | 72.52 | n_tasks=138；scope=Retrieval tasks (all languages) |
| 28 | intfloat/multilingual-e5-large-instruct | intfloat | 72.51 | n_tasks=118；scope=Retrieval tasks (all languages) |
| 29 | OrdalieTech/Solon-embeddings-large-0.1 | OrdalieTech | 72.28 | n_tasks=68；scope=Retrieval tasks (all languages) |
| 30 | infly/inf-retriever-v1 | infly | 72.02 | n_tasks=112；scope=Retrieval tasks (all languages) |

---

### 表格机器学习（TabArena Elo）

- **指标**：Elo (pairwise rating)　|　**数据日期**：2026-11-06　|　**来源**：[TabArena Leaderboard](https://huggingface.co/spaces/TabArena/leaderboard)
- **口径/说明**：来源：Space 仓库内公开 CSV data/entrants_models/imputation_yes/splits_all/tasks_all/datasets_all/website_leaderboard.csv（Space lastModified 2026-11-06，现役榜）。口径：entrants=models（仅基础模型，不含 open/llm/api 组合池），imputation=yes，splits=all，tasks=all，datasets=all。排名按 Elo 降序自行编号（榜单自身另有 Rank 列，该列含义为平均排名而非本表顺序）。Elo 是对参与模型两两比较得出的评分，因此不同 entrants 池不可直接横向比较。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Kumo-Tabular (default) | NVIDIA | 1938 | elo_95ci=+139/-91；improvability_pct=4.56；type=Foundation Model |
| 2 | LimiX-2 (default) | Stable AI & Tsinghua University | 1928 | elo_95ci=+116/-73；improvability_pct=3.47；type=Foundation Model |
| 3 | Kumo-Tabular-Medium (default) | NVIDIA | 1879 | elo_95ci=+94/-71；improvability_pct=6.047；type=Foundation Model |
| 4 | TabPFN-3.5 (default) | Prior Labs | 1842 | elo_95ci=+87/-59；improvability_pct=7.681；type=Foundation Model |
| 5 | Kumo-Tabular-Small (default) | NVIDIA | 1779 | elo_95ci=+68/-52；improvability_pct=9.03；type=Foundation Model |
| 6 | TabFM (default) | Google Research | 1769 | elo_95ci=+95/-93；improvability_pct=6.697；type=Foundation Model |
| 7 | Causilo (default) | Nums AI | 1763 | elo_95ci=+70/-45；improvability_pct=9.198；type=Foundation Model |
| 8 | TabPFN-3.5-Fast (default) | Prior Labs | 1758 | elo_95ci=+79/-52；improvability_pct=9.084；type=Foundation Model |
| 9 | Mitra-v2 (default) | Amazon | 1748 | elo_95ci=+83/-63；improvability_pct=8.489；type=Foundation Model |
| 10 | EXAONE-Tabular (default) | LG AI Research | 1730 | elo_95ci=+61/-45；improvability_pct=9.788；type=Foundation Model |
| 11 | TabAbax (default) | TabAbax | 1658 | elo_95ci=+71/-56；improvability_pct=11.263；type=Foundation Model |
| 12 | TabPFN-3 (default) | Prior Labs | 1617 | elo_95ci=+56/-45；improvability_pct=11.816；type=Foundation Model |
| 13 | Xiaomi-TabLDM (default) | Xiaomi | 1578 | elo_95ci=+56/-54；improvability_pct=12.297；type=Foundation Model |
| 14 | TabPFN-2.6 (default) | Prior Labs | 1572 | elo_95ci=+48/-36；improvability_pct=13.079；type=Foundation Model |
| 15 | RealTabPFN-2.5 (tuned + ensembled) | Prior Labs | 1556 | elo_95ci=+53/-42；improvability_pct=12.8；type=Foundation Model |
| 16 | TabICLv2 (default) | Inria | 1556 | elo_95ci=+53/-50；improvability_pct=12.571；type=Foundation Model |
| 17 | Seldon (default) | Neuralk-AI | 1550 | elo_95ci=+117/-117；improvability_pct=9.35；type=Foundation Model |
| 18 | RealTabPFN-2.5 (tuned) | Prior Labs | 1523 | elo_95ci=+48/-41；improvability_pct=13.468；type=Foundation Model |
| 19 | Seldon-Mini (default) | Neuralk-AI | 1517 | elo_95ci=+94/-105；improvability_pct=12.195；type=Foundation Model |
| 20 | TabDPT-1.3 (default) | Layer 6 AI | 1512 | elo_95ci=+57/-40；improvability_pct=14.304；type=Foundation Model |
| 21 | TabM-A (tuned + ensembled) | Yandex Research | 1508 | elo_95ci=+34/-30；improvability_pct=14.852；type=Neural Network |
| 22 | RealTabPFN-2.5 (default) | Prior Labs | 1495 | elo_95ci=+48/-38；improvability_pct=14.027；type=Foundation Model |
| 23 | FTFM (default) | University of Technology Nuremberg | 1480 | elo_95ci=+91/-95；improvability_pct=13.466；type=Foundation Model |
| 24 | RealMLP (tuned + ensembled) | University of Stuttgart & Inria | 1473 | elo_95ci=+43/-42；improvability_pct=15.158；type=Neural Network |
| 25 | TabDPT-Turbo (default) | Layer 6 AI | 1430 | elo_95ci=+49/-44；improvability_pct=16.175；type=Foundation Model |
| 26 | TabDPT (tuned + ensembled) | Layer 6 AI | 1428 | elo_95ci=+52/-46；improvability_pct=16.029；type=Foundation Model |
| 27 | TabM (tuned + ensembled) | Yandex Research | 1421 | elo_95ci=+42/-36；improvability_pct=16.279；type=Neural Network |
| 28 | MLP-A (tuned + ensembled) | Yandex Research | 1421 | elo_95ci=+32/-31；improvability_pct=16.403；type=Neural Network |
| 29 | TabM-A (tuned) | Yandex Research | 1413 | elo_95ci=+37/-32；improvability_pct=16.462；type=Neural Network |
| 30 | LightGBM (tuned + ensembled) | Microsoft | 1407 | elo_95ci=+27/-26；improvability_pct=17.195；type=Tree-based |

---

### 自然语言推理 NLI（OpenNLI 综合 skill 分）

- **指标**：Skill score (calibrated, 0-100)　|　**数据日期**：2026-11-06　|　**来源**：[OpenNLI Leaderboard](https://huggingface.co/spaces/dleemiller/open-nli-leaderboard)
- **口径/说明**：来源：静态 Space 的 data/board.json（edition 0.2.7，updated=2026-11-06，现役榜）。口径：44 个数据集（sets）覆盖 4 大类 ['NLI', 'Reasoning', 'Grounding', 'Domain']；skill_method=brier_calibrated，即对原始准确率做校准后的 skill 分数（overall 字段）。排名按 overall 降序自行编号（该榜页面未提供显式 rank 字段）。污染处理规则：flagged cells: min(raw, mean(z-score, kNN-3) imputation from clean cells); sets with < 8 clean models dropped。榜单全部 52 个模型，本表收录前 30 个。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | AbsoluteZero-nli-4b | dleemiller | 83.72 | arch=Qwen3.5；params_approx=4205766656；dataset_mean=83.94 |
| 2 | finecat-nli-v2-xl | dleemiller | 82.63 | arch=ModernBERT；params_approx=1031269123；dataset_mean=82.78 |
| 3 | finecat-nli-ultra-l | dleemiller | 82.13 | arch=UltraBERT；params_approx=377540611；dataset_mean=82.3 |
| 4 | finecat-nli-dbv3-l | dleemiller | 81.99 | arch=DeBERTa-v3；params_approx=435064835；dataset_mean=82.12 |
| 5 | finecat-nli-v2-l | dleemiller | 81.82 | arch=ModernBERT；params_approx=395834371；dataset_mean=82.0 |
| 6 | finecat-nli-ultra-m | dleemiller | 79.6 | arch=UltraBERT；params_approx=151034883；dataset_mean=79.74 |
| 7 | finecat-nli-v2-m | dleemiller | 79.42 | arch=ModernBERT；params_approx=149607171；dataset_mean=79.63 |
| 8 | finecat-nli-dbv3-m | dleemiller | 79.38 | arch=DeBERTa-v3；params_approx=184424451；dataset_mean=79.53 |
| 9 | pplx-decider-flash-v1.2 | perplexity-ai | 77.79 | arch=Qwen3.5；params_approx=4539265536；dataset_mean=77.89 |
| 10 | d3-mini | vllm-sr | 77.71 | arch=Qwen3.5；params_approx=4539265536；dataset_mean=77.55 |
| 11 | finecat-nli-v2-s | dleemiller | 76.93 | arch=ModernBERT；params_approx=68408835；dataset_mean=77.14 |
| 12 | finecat-nli-dbv3-s | dleemiller | 76.64 | arch=DeBERTa-v3；params_approx=70831107；dataset_mean=76.79 |
| 13 | finecat-nli-l | dleemiller | 72.94 | arch=ModernBERT；params_approx=395834371；dataset_mean=73.13 |
| 14 | deberta-base-long-nli | tasksource | 72.84 | arch=DeBERTa-v3；params_approx=184424451；dataset_mean=72.61 |
| 15 | ModernBERT-large-nli | tasksource | 72.52 | arch=ModernBERT；params_approx=395834371；dataset_mean=72.49 |
| 16 | finecat-nli-v2-xs | dleemiller | 72.33 | arch=ModernBERT；params_approx=32032131；dataset_mean=72.61 |
| 17 | d1-3B | LiquidAI | 70.4 | arch=LFM2.5；params_approx=3123483888；dataset_mean=70.84 |
| 18 | finecat-nli-v2-xxs | dleemiller | 68.84 | arch=ModernBERT；params_approx=16864003；dataset_mean=69.21 |
| 19 | ModernCE-large-nli | dleemiller | 67.84 | arch=ModernBERT；params_approx=395834371；dataset_mean=68.28 |
| 20 | finecat-nli-m | dleemiller | 67.79 | arch=ModernBERT；params_approx=149607171；dataset_mean=68.04 |
| 21 | UltraBERT-150M-nli | tasksource | 67.68 | arch=UltraBERT；params_approx=151034883；dataset_mean=67.33 |
| 22 | DeBERTa-v3-large-mnli-fever-anli-ling-wanli | MoritzLaurer | 67.67 | arch=DeBERTa-v3；params_approx=435065347；dataset_mean=67.89 |
| 23 | ModernBERT-base-nli | tasksource | 67.23 | arch=ModernBERT；params_approx=149607171；dataset_mean=67.34 |
| 24 | deberta-small-long-nli | tasksource | 64.72 | arch=DeBERTa-v3；params_approx=141897219；dataset_mean=64.67 |
| 25 | deberta-v3-large-tasksource-nli | sileod | 63.44 | arch=DeBERTa-v3；params_approx=435065347；dataset_mean=63.52 |
| 26 | albert-xxlarge-v2-snli_mnli_fever_anli_R1_R2_R3-nli | ynie | 62.76 | arch=ALBERT；params_approx=222607875；dataset_mean=63.16 |
| 27 | ModernCE-base-nli | dleemiller | 62.73 | arch=ModernBERT；params_approx=149607171；dataset_mean=63.2 |
| 28 | deberta-v3-base-tasksource-nli | sileod | 62.13 | arch=DeBERTa-v3；params_approx=184424963；dataset_mean=62.4 |
| 29 | DeBERTa-v3-base-mnli-fever-anli | MoritzLaurer | 61.61 | arch=DeBERTa-v3；params_approx=184424963；dataset_mean=62.11 |
| 30 | deberta-v3-xsmall-tasksource-nli | sileod | 61.42 | arch=DeBERTa-v3；params_approx=70831107；dataset_mean=61.38 |

---

### 视频生成（VBench 文生视频总分）

- **指标**：Total Score (%)　|　**数据日期**：2026-10-19　|　**来源**：[VBench Leaderboard](https://huggingface.co/spaces/Vchitect/VBench_Leaderboard)
- **口径/说明**：来源：Space 的 Gradio 接口 POST https://vchitect-vbench-leaderboard.hf.space/run/get_baseline_df（无参数），返回 Dataframe；排名按该表 Total Score 降序自行编号（榜单页面按字母序展示，无显式 rank 列）。as_of 取本表收录行中最大的 Date 字段（榜内模型提交/评测日期），即 2026-10-19。现役榜：Space lastModified 2026-04-01，但表内存在 2026 年提交记录，仍接受新提交。认证等级含义：🥇 Gold=建模与评测均由 VBench 团队完成；🥈 Silver=合作方采样、VBench 团队评测；🥉 Bronze=模型方自行采样、VBench 团队评测。该表为 VBench 1.0 文生视频（T2V）主榜，含 16 个细粒度维度列，本表仅保留总分及少量汇总列于 extra。本表收录 30 行（榜单全表 74 行）。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | HiDream-O1-Video | HiDream.ai | 89.74 | certification=🥈 Silver；sampled_by=HiDream.ai；evaluated_by=VBench Team |
| 2 | Vivy-R-Vision-3B | User Upload | 89.69 | certification=🥈 Silver；sampled_by=User Upload；evaluated_by=VBench Team |
| 3 | IPOW | IPOW | 88.26 | certification=🥈 Silver；sampled_by=IPOW；evaluated_by=VBench Team |
| 4 | Vidu Q1 (2025-04-17) | ShengShu Team | 87.41 | certification=🥈 Silver；sampled_by=ShengShu Team；evaluated_by=VBench Team |
| 5 | IPOC (2025-04-14) | IPOC Team | 86.57 | certification=🥈 Silver；sampled_by=IPOC Team；evaluated_by=VBench Team |
| 6 | JT3.5 | JiuTianCV | 86.47 | certification=🥈 Silver；sampled_by=JiuTianCV；evaluated_by=VBench Team |
| 7 | Wan2.1 (2025-02-24) | Wan Team | 86.22 | certification=🥈 Silver；sampled_by=Wan Team；evaluated_by=VBench Team |
| 8 | IPOC | IPOC Team | 85.71 | certification=🥈 Silver；sampled_by=IPOC Team；evaluated_by=VBench Team |
| 9 | MiracleVision V5 | MVV Team | 85.23 | certification=🥈 Silver；sampled_by=MVV Team；evaluated_by=VBench Team |
| 10 | Veo 3 | VBench Team | 85.06 | certification=🥇 Gold；sampled_by=VBench Team；evaluated_by=VBench Team |
| 11 | LanDiff | LanDiff Team | 84.87 | certification=🥈 Silver；sampled_by=LanDiff Team；evaluated_by=VBench Team |
| 12 | Wan2.1 | Wan Team | 84.7 | certification=🥈 Silver；sampled_by=Wan Team；evaluated_by=VBench Team |
| 13 | Open-Sora-2.0 (2025-03-18) | Open-Sora Team | 84.34 | certification=🥈 Silver；sampled_by=Open-Sora Team；evaluated_by=VBench Team |
| 14 | Sora | VBench Team | 84.28 | certification=🥇 Gold；sampled_by=VBench Team；evaluated_by=VBench Team |
| 15 | CausVid(2025-01-02 5s) | CausVid Team | 84.27 | certification=🥈 Silver；sampled_by=CausVid Team；evaluated_by=VBench Team |
| 16 | Wan2.1-T2V-1.3B | Wan Team | 84.26 | certification=🥈 Silver；sampled_by=Wan Team；evaluated_by=VBench Team |
| 17 | Wan2.2-T2V-A14B (Qwen prompt-optimized) | VBench Team | 84.23 | certification=🥇 Gold；sampled_by=VBench Team；evaluated_by=VBench Team |
| 18 | CausVid | CausVid Team | 83.88 | certification=🥈 Silver；sampled_by=CausVid Team；evaluated_by=VBench Team |
| 19 | Wan2.1-T2V-14B | VBench Team | 83.69 | certification=🥇 Gold；sampled_by=VBench Team；evaluated_by=VBench Team |
| 20 | Luma | VBench Team | 83.61 | certification=🥇 Gold；sampled_by=VBench Team；evaluated_by=VBench Team |
| 21 | Hunyuan Video (2025-05-22) | VBench Team | 83.43 | certification=🥇 Gold；sampled_by=VBench Team；evaluated_by=VBench Team |
| 22 | EasyAnimateV5.1 | EasyAnimate Team | 83.42 | certification=🥈 Silver；sampled_by=EasyAnimate Team；evaluated_by=VBench Team |
| 23 | MiniMax-Video-01 | VBench Team | 83.41 | certification=🥇 Gold；sampled_by=VBench Team；evaluated_by=VBench Team |
| 24 | Kling 1.6 | VBench Team | 83.4 | certification=🥇 Gold；sampled_by=VBench Team；evaluated_by=VBench Team |
| 25 | STIV (Apple) | Apple Team | 83.35 | certification=🥈 Silver；sampled_by=Apple Team；evaluated_by=VBench Team |
| 26 | Wan2.1-T2V-1.3B (2025-05-03) | VBench Team | 83.31 | certification=🥇 Gold；sampled_by=VBench Team；evaluated_by=VBench Team |
| 27 | AccVideo | AccVideo Team | 83.28 | certification=🥈 Silver；sampled_by=AccVideo Team；evaluated_by=VBench Team |
| 28 | HunyuanVideo (Open-Source Version) | VBench Team | 83.24 | certification=🥇 Gold；sampled_by=VBench Team；evaluated_by=VBench Team |
| 29 | Wan2.2-T2V-A14B (w/o prompt-optimized) | VBench Team | 82.61 | certification=🥇 Gold；sampled_by=VBench Team；evaluated_by=VBench Team |
| 30 | Gen-3 (2024-07) | VBench Team | 82.32 | certification=🥇 Gold；sampled_by=VBench Team；evaluated_by=VBench Team |

---

## 六、LLM Stats 第二数据源（30 张跨榜综合榜 + 40 张单基准实测榜）

### LLM Stats 综合榜 · 代码与软件工程

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=code，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 28 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 code-bench。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.2 | anthropic | 50.74 | model_id=claude-fable-5-2；open_weight=False；min_input_price=8 |
| 2 | Claude Opus 5.5 | anthropic | 48.8 | model_id=claude-opus-5-5；open_weight=False；min_input_price=4 |
| 3 | Claude Sonnet 5.5 | anthropic | 47.07 | model_id=claude-sonnet-5-5；open_weight=False；min_input_price=2 |
| 4 | Gemini 4 Carbon | google | 46.43 | model_id=gemini-4-carbon；open_weight=False |
| 5 | Claude Mythos 5.2 | anthropic | 45.14 | model_id=claude-mythos-5-2；open_weight=False；min_input_price=8 |
| 6 | GPT-6 Astra | openai | 45.11 | model_id=gpt-6-astra；open_weight=False；min_input_price=10 |
| 7 | Claude Mythos Preview | anthropic | 43.23 | model_id=claude-mythos-preview；open_weight=False |
| 8 | Claude Fable 5 | anthropic | 43.02 | model_id=claude-fable-5；open_weight=False；min_input_price=10 |
| 9 | Muse Wonder Full | meta | 42.98 | model_id=muse-wonder-full-1.0；open_weight=False |
| 10 | Gemini 4 Argon | google | 42.26 | model_id=gemini-4-argon；open_weight=False；min_input_price=2 |
| 11 | Kimi K3.1 Pro | moonshotai | 41.73 | model_id=kimi-k3.1-pro；open_weight=True；min_input_price=2 |
| 12 | GPT-5.6 Sol | openai | 41.63 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5 |
| 13 | Muse Wonder | meta | 40.43 | model_id=muse-wonder-1.0；open_weight=False；min_input_price=4 |
| 14 | DeepSeek-V4.1-Flash | deepseek | 40.08 | model_id=deepseek-v4.1-flash；open_weight=True；min_input_price=0.22 |
| 15 | Kimi K3 | moonshotai | 39.97 | model_id=kimi-k3；open_weight=True；min_input_price=2.85 |
| 16 | DeepSeek-V4.1-Flash-1017 | deepseek | 39.78 | model_id=deepseek-v4.1-flash-1017；open_weight=True；min_input_price=0.3 |
| 17 | GLM-5.3 | zai-org | 39.11 | model_id=glm-5.3；open_weight=True；min_input_price=1.2 |
| 18 | Muse Spark 1.3 | meta | 38.98 | model_id=muse-spark-1.3；open_weight=False；min_input_price=0.1 |
| 19 | GPT-6.1 Sol | openai | 38.81 | model_id=gpt-6.1-sol；open_weight=False；min_input_price=2 |
| 20 | Claude Opus 5 | anthropic | 38.78 | model_id=claude-opus-5；open_weight=False；min_input_price=5 |
| 21 | Claude Opus 4.8 | anthropic | 38.43 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5 |
| 22 | Claude Haiku 5.5 | anthropic | 38.4 | model_id=claude-haiku-5-5；open_weight=False；min_input_price=0.1 |
| 23 | MiMo-V2.6-Pro | xiaomi | 38.34 | model_id=mimo-v2.6-pro；open_weight=True；min_input_price=0.435 |
| 24 | GPT-5.6 Terra | openai | 38.29 | model_id=gpt-5.6-terra；open_weight=False；min_input_price=2 |
| 25 | DeepSeek-V4-Pro-0813 | deepseek | 38.13 | model_id=deepseek-v4-pro-0813；open_weight=True；min_input_price=1.3 |
| 26 | MiniMax M3.1 Flash | minimax | 38.03 | model_id=minimax-m3.1-flash；open_weight=False；min_input_price=0.15 |
| 27 | LongCat-2.5 | meituan | 38.03 | model_id=longcat-2.5；open_weight=False；min_input_price=0.3 |
| 28 | SWE-2 | cognition | 37.99 | model_id=swe-2；open_weight=False |

---

### LLM Stats 综合榜 · 数学

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=math，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Mythos Preview | anthropic | 47.31 | model_id=claude-mythos-preview；open_weight=False |
| 2 | Claude Fable 5.2 | anthropic | 46.8 | model_id=claude-fable-5-2；open_weight=False；min_input_price=8 |
| 3 | Claude Fable 5.1 | anthropic | 43.84 | model_id=claude-fable-5-1；open_weight=False；min_input_price=10 |
| 4 | Claude Opus 5 | anthropic | 42.99 | model_id=claude-opus-5；open_weight=False；min_input_price=5 |
| 5 | Qwen3.7 Max | qwen | 42.68 | model_id=qwen3.7-max；open_weight=False；min_input_price=1.25 |
| 6 | Gemini 3.1 Pro | google | 42.56 | model_id=gemini-3.1-pro-preview；open_weight=False；min_input_price=2 |
| 7 | Claude Opus 5.5 | anthropic | 42.15 | model_id=claude-opus-5-5；open_weight=False；min_input_price=4 |
| 8 | Kimi K3 | moonshotai | 41.95 | model_id=kimi-k3；open_weight=True；min_input_price=2.85 |
| 9 | Claude Fable 5 | anthropic | 41.82 | model_id=claude-fable-5；open_weight=False；min_input_price=10 |
| 10 | GLM-5.3 | zai-org | 41.7 | model_id=glm-5.3；open_weight=True；min_input_price=1.2 |
| 11 | Grok-4 Heavy | xai | 41.65 | model_id=grok-4-heavy；open_weight=False |
| 12 | GLM-5.2 | zai-org | 41.38 | model_id=glm-5.2；open_weight=True；min_input_price=0.75 |
| 13 | Muse Spark 1.1 | meta | 41.13 | model_id=muse-spark-1.1；open_weight=False；min_input_price=1.25 |
| 14 | Claude Opus 4.6 | anthropic | 40.47 | model_id=claude-opus-4-6；open_weight=False；min_input_price=5 |
| 15 | DeepSeek-V4-Pro-Max | deepseek | 40.16 | model_id=deepseek-v4-pro-max；open_weight=True；min_input_price=1.3 |
| 16 | Muse Spark | meta | 40.08 | model_id=muse-spark；open_weight=False |
| 17 | Claude Opus 4.8 | anthropic | 39.8 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5 |
| 18 | Seed 2.1 Pro | bytedance | 39.64 | model_id=seed-2.1-pro；open_weight=False |
| 19 | Claude Opus 4.7 | anthropic | 39.43 | model_id=claude-opus-4-7；open_weight=False；min_input_price=5 |
| 20 | Qwen3.7-Plus | qwen | 39.37 | model_id=qwen3.7-plus；open_weight=False |
| 21 | DeepSeek-V4-Flash-Max | deepseek | 39.15 | model_id=deepseek-v4-flash-max；open_weight=True；min_input_price=0.09 |
| 22 | Seed 2.1 Turbo | bytedance | 38.9 | model_id=seed-2.1-turbo；open_weight=False |
| 23 | Qwen3.6 Plus | qwen | 38.83 | model_id=qwen3.6-plus；open_weight=False；min_input_price=0.5 |
| 24 | GPT-5.2 Pro | openai | 38.5 | model_id=gpt-5.2-pro-2025-12-11；open_weight=False |
| 25 | Kimi K3.1 Pro | moonshotai | 38.46 | model_id=kimi-k3.1-pro；open_weight=True；min_input_price=2 |
| 26 | GPT-5.5 | openai | 38.44 | model_id=gpt-5.5；open_weight=False；min_input_price=5 |
| 27 | Hy4 preview | tencent | 38.29 | model_id=hy4-preview；open_weight=True |
| 28 | DeepSeek-V4-Pro-0813 | deepseek | 38.27 | model_id=deepseek-v4-pro-0813；open_weight=True；min_input_price=1.3 |
| 29 | Claude Sonnet 5.5 | anthropic | 37.96 | model_id=claude-sonnet-5-5；open_weight=False；min_input_price=2 |
| 30 | Sakana Namazu | sakana | 37.78 | model_id=sakana-namazu；open_weight=False；min_input_price=0.95 |

---

### LLM Stats 综合榜 · 推理

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=reasoning，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.2 | anthropic | 60.25 | model_id=claude-fable-5-2；open_weight=False；min_input_price=8 |
| 2 | Claude Opus 5.5 | anthropic | 57.6 | model_id=claude-opus-5-5；open_weight=False；min_input_price=4 |
| 3 | Claude Sonnet 5.5 | anthropic | 55.63 | model_id=claude-sonnet-5-5；open_weight=False；min_input_price=2 |
| 4 | GPT-6 Astra | openai | 55.39 | model_id=gpt-6-astra；open_weight=False；min_input_price=10 |
| 5 | Claude Mythos Preview | anthropic | 54.67 | model_id=claude-mythos-preview；open_weight=False |
| 6 | Kimi K3.1 Pro | moonshotai | 53.91 | model_id=kimi-k3.1-pro；open_weight=True；min_input_price=2 |
| 7 | Gemini 4 Carbon | google | 53.48 | model_id=gemini-4-carbon；open_weight=False |
| 8 | Claude Mythos 5.2 | anthropic | 53.32 | model_id=claude-mythos-5-2；open_weight=False；min_input_price=8 |
| 9 | Claude Opus 5 | anthropic | 52.59 | model_id=claude-opus-5；open_weight=False；min_input_price=5 |
| 10 | Gemini 4 Argon | google | 51.32 | model_id=gemini-4-argon；open_weight=False；min_input_price=2 |
| 11 | GPT-5.6 Sol | openai | 51.16 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5 |
| 12 | GPT-6.1 Sol | openai | 50.29 | model_id=gpt-6.1-sol；open_weight=False；min_input_price=2 |
| 13 | Kimi K3 | moonshotai | 50.24 | model_id=kimi-k3；open_weight=True；min_input_price=2.85 |
| 14 | Muse Spark 1.3 | meta | 50.09 | model_id=muse-spark-1.3；open_weight=False；min_input_price=0.1 |
| 15 | Claude Fable 5 | anthropic | 50.04 | model_id=claude-fable-5；open_weight=False；min_input_price=10 |
| 16 | GLM-5.3 | zai-org | 49.79 | model_id=glm-5.3；open_weight=True；min_input_price=1.2 |
| 17 | Claude Fable 5.1 | anthropic | 49.56 | model_id=claude-fable-5-1；open_weight=False；min_input_price=10 |
| 18 | Claude Opus 4.8 | anthropic | 49.22 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5 |
| 19 | Qwen3.8 Max | qwen | 49.13 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 20 | Hy4 preview | tencent | 48.87 | model_id=hy4-preview；open_weight=True |
| 21 | Muse Spark 1.1 | meta | 48.64 | model_id=muse-spark-1.1；open_weight=False；min_input_price=1.25 |
| 22 | GPT-6.1 Terra | openai | 48.34 | model_id=gpt-6.1-terra；open_weight=False；min_input_price=1 |
| 23 | LongCat-2.5 | meituan | 48.04 | model_id=longcat-2.5；open_weight=False；min_input_price=0.3 |
| 24 | Qwen3.8-Flash-Next | qwen | 48.01 | model_id=qwen3.8-flash-next；open_weight=True |
| 25 | Qwen3.8 Flash | qwen | 47.93 | model_id=qwen3.8-flash；open_weight=False；min_input_price=0.15 |
| 26 | Inkling 2 Small | thinking-machines | 47.84 | model_id=inkling-2-small；open_weight=False；min_input_price=0.3 |
| 27 | DeepSeek-V4.1-Flash-1017 | deepseek | 47.74 | model_id=deepseek-v4.1-flash-1017；open_weight=True；min_input_price=0.3 |
| 28 | DeepSeek-V4-Pro-0813 | deepseek | 47.2 | model_id=deepseek-v4-pro-0813；open_weight=True；min_input_price=1.3 |
| 29 | GLM-5.3-Flash | zai-org | 47.12 | model_id=glm-5.3-flash；open_weight=True；min_input_price=0.15 |
| 30 | DeepSeek-V4.1-Flash | deepseek | 46.95 | model_id=deepseek-v4.1-flash；open_weight=True；min_input_price=0.22 |

---

### LLM Stats 综合榜 · 通用能力

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=general，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 28 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-text。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.2 | anthropic | 61.25 | model_id=claude-fable-5-2；open_weight=False；min_input_price=8 |
| 2 | Claude Mythos 5.2 | anthropic | 59.62 | model_id=claude-mythos-5-2；open_weight=False；min_input_price=8 |
| 3 | Claude Opus 5.5 | anthropic | 58.9 | model_id=claude-opus-5-5；open_weight=False；min_input_price=4 |
| 4 | Gemini 4 Carbon | google | 57.48 | model_id=gemini-4-carbon；open_weight=False |
| 5 | Claude Sonnet 5.5 | anthropic | 57.16 | model_id=claude-sonnet-5-5；open_weight=False；min_input_price=2 |
| 6 | GPT-6 Astra | openai | 56.84 | model_id=gpt-6-astra；open_weight=False；min_input_price=10 |
| 7 | Kimi K3.1 Pro | moonshotai | 55.15 | model_id=kimi-k3.1-pro；open_weight=True；min_input_price=2 |
| 8 | Claude Mythos Preview | anthropic | 53.85 | model_id=claude-mythos-preview；open_weight=False |
| 9 | Gemini 4 Argon | google | 53.81 | model_id=gemini-4-argon；open_weight=False；min_input_price=2 |
| 10 | GPT-6.1 Sol | openai | 53.07 | model_id=gpt-6.1-sol；open_weight=False；min_input_price=2 |
| 11 | Claude Opus 5 | anthropic | 52.99 | model_id=claude-opus-5；open_weight=False；min_input_price=5 |
| 12 | Muse Wonder Full | meta | 52.75 | model_id=muse-wonder-full-1.0；open_weight=False |
| 13 | Claude Fable 5 | anthropic | 52.42 | model_id=claude-fable-5；open_weight=False；min_input_price=10 |
| 14 | GPT-5.6 Sol | openai | 52.36 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5 |
| 15 | Claude Fable 5.1 | anthropic | 52.16 | model_id=claude-fable-5-1；open_weight=False；min_input_price=10 |
| 16 | Muse Spark 1.3 | meta | 51.93 | model_id=muse-spark-1.3；open_weight=False；min_input_price=0.1 |
| 17 | Kimi K3 | moonshotai | 51.17 | model_id=kimi-k3；open_weight=True；min_input_price=2.85 |
| 18 | DeepSeek-V4.1-Flash-1017 | deepseek | 50.67 | model_id=deepseek-v4.1-flash-1017；open_weight=True；min_input_price=0.3 |
| 19 | Qwen3.8 Max | qwen | 50.3 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 20 | GLM-5.3 | zai-org | 50.23 | model_id=glm-5.3；open_weight=True；min_input_price=1.2 |
| 21 | LongCat-2.5 | meituan | 49.74 | model_id=longcat-2.5；open_weight=False；min_input_price=0.3 |
| 22 | Muse Wonder | meta | 49.62 | model_id=muse-wonder-1.0；open_weight=False；min_input_price=4 |
| 23 | Claude Opus 4.8 | anthropic | 49.3 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5 |
| 24 | DeepSeek-V4-Pro-0813 | deepseek | 49.27 | model_id=deepseek-v4-pro-0813；open_weight=True；min_input_price=1.3 |
| 25 | DeepSeek-V4.1-Flash | deepseek | 49.18 | model_id=deepseek-v4.1-flash；open_weight=True；min_input_price=0.22 |
| 26 | Claude Haiku 5.5 | anthropic | 49.13 | model_id=claude-haiku-5-5；open_weight=False；min_input_price=0.1 |
| 27 | Hy4 preview | tencent | 48.86 | model_id=hy4-preview；open_weight=True |
| 28 | GPT-5.6 Terra | openai | 48.68 | model_id=gpt-5.6-terra；open_weight=False；min_input_price=2 |

---

### LLM Stats 综合榜 · 对话

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=chat，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-text。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | LFM3-1.7B | liquid | 34.07 | model_id=lfm3-1.7b；open_weight=True |
| 2 | Nova 2 Omni | amazon | 31.67 | model_id=nova-2-omni；open_weight=False |
| 3 | Nova 2 Pro | amazon | 29.89 | model_id=nova-2-pro；open_weight=False |
| 4 | Qwen3.5-397B-A17B | qwen | 29.31 | model_id=qwen3.5-397b-a17b；open_weight=True；min_input_price=0.45 |
| 5 | Nova 2 Lite | amazon | 28.92 | model_id=nova-2-lite；open_weight=False；min_input_price=0.3 |
| 6 | Qwen3.5-27B | qwen | 28.63 | model_id=qwen3.5-27b；open_weight=True；min_input_price=0.26 |
| 7 | Muse Glimmer-30B | meta | 28.63 | model_id=muse-glimmer-30b；open_weight=True；min_input_price=0.3 |
| 8 | Qwen3 Max Thinking | qwen | 28.55 | model_id=qwen3-max-thinking；open_weight=False；min_input_price=1.2 |
| 9 | Qwen3.7-Plus | qwen | 27.77 | model_id=qwen3.7-plus；open_weight=False |
| 10 | Claude 3.7 Sonnet | anthropic | 27.71 | model_id=claude-3-7-sonnet-20250219；open_weight=False |
| 11 | Qwen3.5-122B-A10B | qwen | 27.68 | model_id=qwen3.5-122b-a10b；open_weight=True；min_input_price=0.29 |
| 12 | LongCat-Flash-Thinking-2601 | meituan | 27.21 | model_id=longcat-flash-thinking-2601；open_weight=True |
| 13 | Qwen3.7 Max | qwen | 26.76 | model_id=qwen3.7-max；open_weight=False；min_input_price=1.25 |
| 14 | Qwen3.6 Plus | qwen | 26.72 | model_id=qwen3.6-plus；open_weight=False；min_input_price=0.5 |
| 15 | Claude Sonnet 4.5 | anthropic | 26.7 | model_id=claude-sonnet-4-5-20250929；open_weight=False；min_input_price=3 |
| 16 | GPT-5 | openai | 26.66 | model_id=gpt-5-2025-08-07；open_weight=False |
| 17 | Claude Opus 4.1 | anthropic | 25.2 | model_id=claude-opus-4-1-20250805；open_weight=False |
| 18 | Seed 1.8 | bytedance | 25.15 | model_id=seed-1.8；open_weight=False；min_input_price=0.25 |
| 19 | LongCat-Flash-Thinking | meituan | 24.57 | model_id=longcat-flash-thinking；open_weight=True |
| 20 | Nemotron 3 Ultra (550B A55B) | nvidia | 24.33 | model_id=nemotron-3-ultra-550b-a55b；open_weight=True；min_input_price=0.5 |
| 21 | o3 | openai | 24.15 | model_id=o3-2025-04-16；open_weight=False |
| 22 | Qwen3.5-35B-A3B | qwen | 24.08 | model_id=qwen3.5-35b-a3b；open_weight=True；min_input_price=0.14 |
| 23 | Ling 3.0 Flash | inclusionai | 23.95 | model_id=ling-3.0-flash；open_weight=False；min_input_price=0.06 |
| 24 | Claude Opus 4 | anthropic | 23.81 | model_id=claude-opus-4-20250514；open_weight=False |
| 25 | GPT-5.1 Thinking | openai | 23.5 | model_id=gpt-5.1-thinking-2025-11-12；open_weight=False |
| 26 | GPT-5.1 Instant | openai | 23.46 | model_id=gpt-5.1-instant-2025-11-12；open_weight=False；min_input_price=1.25 |
| 27 | GPT-5.1 | openai | 23.42 | model_id=gpt-5.1-2025-11-13；open_weight=False；min_input_price=1.25 |
| 28 | Nova Pro | amazon | 23.17 | model_id=nova-pro；open_weight=False |
| 29 | Llama 3.3 70B Instruct | meta | 23.09 | model_id=llama-3.3-70b-instruct；open_weight=True；min_input_price=0.1 |
| 30 | Qwen3.5-9B | qwen | 22.88 | model_id=qwen3.5-9b；open_weight=True；min_input_price=0.1 |

---

### LLM Stats 综合榜 · 长上下文

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=long_context，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-text。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Muse Spark 1.3 | meta | 31.67 | model_id=muse-spark-1.3；open_weight=False；min_input_price=0.1 |
| 2 | GPT-5.6 Sol | openai | 30.81 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5 |
| 3 | Gemini 3.7 Flash | google | 29.65 | model_id=gemini-3.7-flash；open_weight=False；min_input_price=0.75 |
| 4 | Beam 1.0 | reflection | 29.25 | model_id=beam-1.0-501b-a23b；open_weight=True；min_input_price=0.4 |
| 5 | Gemini 4 Argon | google | 28.63 | model_id=gemini-4-argon；open_weight=False；min_input_price=2 |
| 6 | Qwen3.8 Max | qwen | 27.78 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 7 | Seed 2.1 Pro | bytedance | 27.58 | model_id=seed-2.1-pro；open_weight=False |
| 8 | Seed 2.1 Turbo | bytedance | 27.4 | model_id=seed-2.1-turbo；open_weight=False |
| 9 | Solar Mini 4 | upstage | 26.52 | model_id=solar-mini4；open_weight=False；min_input_price=0.1 |
| 10 | Qwen3.7-Plus | qwen | 25.87 | model_id=qwen3.7-plus；open_weight=False |
| 11 | Gemini 4 Carbon | google | 25.81 | model_id=gemini-4-carbon；open_weight=False |
| 12 | GPT-5.6 Terra | openai | 25.34 | model_id=gpt-5.6-terra；open_weight=False；min_input_price=2 |
| 13 | Muse Glimmer-30B | meta | 24.97 | model_id=muse-glimmer-30b；open_weight=True；min_input_price=0.3 |
| 14 | Gemini 3.8 Flash | google | 24.73 | model_id=gemini-3.8-flash；open_weight=False；min_input_price=0.75 |
| 15 | Claude Opus 4.6 | anthropic | 23.87 | model_id=claude-opus-4-6；open_weight=False；min_input_price=5 |
| 16 | Qwen3.6 Plus | qwen | 23.48 | model_id=qwen3.6-plus；open_weight=False；min_input_price=0.5 |
| 17 | Mercury 3 | inceptionlabs | 22.94 | model_id=mercury-3；open_weight=False；min_input_price=0.1 |
| 18 | Kimi K2.5 | moonshotai | 22.88 | model_id=kimi-k2.5；open_weight=True |
| 19 | Qwen3.5-397B-A17B | qwen | 22.55 | model_id=qwen3.5-397b-a17b；open_weight=True；min_input_price=0.45 |
| 20 | MiniMax M1 40K | minimax | 21.85 | model_id=minimax-m1-40k；open_weight=True |
| 21 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 21.38 | model_id=nemotron-3.5-super-vl-120b-a12b；open_weight=True；min_input_price=0.2 |
| 22 | K2 Horizon 375B-A23B | ifm | 21.18 | model_id=k2-horizon-375b-a23b；open_weight=True |
| 23 | Qwen3.5-122B-A10B | qwen | 21.12 | model_id=qwen3.5-122b-a10b；open_weight=True；min_input_price=0.29 |
| 24 | GPT-5.6 Luna | openai | 20.44 | model_id=gpt-5.6-luna；open_weight=False；min_input_price=0.2 |
| 25 | GPT-5.5 | openai | 20.3 | model_id=gpt-5.5；open_weight=False；min_input_price=5 |
| 26 | Qwen3.5-27B | qwen | 20.21 | model_id=qwen3.5-27b；open_weight=True；min_input_price=0.26 |
| 27 | Hy3 | tencent | 20.14 | model_id=hy3；open_weight=True；min_input_price=0.14 |
| 28 | Claude Opus 4.8 | anthropic | 19.83 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5 |
| 29 | MiniCPM-SALA | openbmb | 19.75 | model_id=minicpm-sala；open_weight=True |
| 30 | MiniMax M1 80K | minimax | 19.5 | model_id=minimax-m1-80k；open_weight=True |

---

### LLM Stats 综合榜 · 指令遵循

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=instruction_following，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-text。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.8 Max | qwen | 32.32 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 2 | Inkling-Small | thinking-machines | 31.05 | model_id=inkling-small；open_weight=True；min_input_price=0.3 |
| 3 | Qwen3.7-Plus | qwen | 30.36 | model_id=qwen3.7-plus；open_weight=False |
| 4 | LFM3-1.7B | liquid | 29.9 | model_id=lfm3-1.7b；open_weight=True |
| 5 | Nemotron 3 Ultra (550B A55B) | nvidia | 29.89 | model_id=nemotron-3-ultra-550b-a55b；open_weight=True；min_input_price=0.5 |
| 6 | Qwen3.7 Max | qwen | 29.77 | model_id=qwen3.7-max；open_weight=False；min_input_price=1.25 |
| 7 | Qwen3.5-27B | qwen | 29.08 | model_id=qwen3.5-27b；open_weight=True；min_input_price=0.26 |
| 8 | Qwen3.8-Flash-Next | qwen | 28.95 | model_id=qwen3.8-flash-next；open_weight=True |
| 9 | Qwen3.8 Flash | qwen | 28.9 | model_id=qwen3.8-flash；open_weight=False；min_input_price=0.15 |
| 10 | Hermes 3 70B | nous-research | 28.13 | model_id=hermes-3-70b；open_weight=True；min_input_price=0.7 |
| 11 | Nova 2 Pro | amazon | 27.38 | model_id=nova-2-pro；open_weight=False |
| 12 | Qwen3.5-122B-A10B | qwen | 26.93 | model_id=qwen3.5-122b-a10b；open_weight=True；min_input_price=0.29 |
| 13 | Inkling | thinking-machines | 26.67 | model_id=inkling；open_weight=True；min_input_price=0.95 |
| 14 | Qwen3.5-397B-A17B | qwen | 26.53 | model_id=qwen3.5-397b-a17b；open_weight=True；min_input_price=0.45 |
| 15 | o3-mini | openai | 26.4 | model_id=o3-mini；open_weight=False |
| 16 | Qwen3.6 Plus | qwen | 26.34 | model_id=qwen3.6-plus；open_weight=False；min_input_price=0.5 |
| 17 | Beam 1.0 | reflection | 26 | model_id=beam-1.0-501b-a23b；open_weight=True；min_input_price=0.4 |
| 18 | Qwen3.8-27B | qwen | 25.36 | model_id=qwen3.8-27b；open_weight=True；min_input_price=0.4 |
| 19 | Ling 3.0 Flash | inclusionai | 25.25 | model_id=ling-3.0-flash；open_weight=False；min_input_price=0.06 |
| 20 | IBM Granite 4.2 8B | ibm | 24.74 | model_id=granite-4.2-8b；open_weight=True；min_input_price=0.06 |
| 21 | Claude 3.7 Sonnet | anthropic | 24.44 | model_id=claude-3-7-sonnet-20250219；open_weight=False |
| 22 | Nemotron Labs Dory 1.0 (4B) | nvidia | 23.62 | model_id=nemotron-labs-dory-1.0-4b；open_weight=True |
| 23 | Qwen3 Max Thinking | qwen | 23.35 | model_id=qwen3-max-thinking；open_weight=False；min_input_price=1.2 |
| 24 | Nova Pro | amazon | 23.17 | model_id=nova-pro；open_weight=False |
| 25 | Llama 3.3 70B Instruct | meta | 23.09 | model_id=llama-3.3-70b-instruct；open_weight=True；min_input_price=0.1 |
| 26 | IBM Granite 4.2 30B | ibm | 23.02 | model_id=granite-4.2-30b；open_weight=True；min_input_price=0.16 |
| 27 | Muse Glimmer-30B | meta | 22.44 | model_id=muse-glimmer-30b；open_weight=True；min_input_price=0.3 |
| 28 | Qwen3-235B-A22B-Thinking-2507 | qwen | 22.02 | model_id=qwen3-235b-a22b-thinking-2507；open_weight=True |
| 29 | Mercury 3 | inceptionlabs | 21.87 | model_id=mercury-3；open_weight=False；min_input_price=0.1 |
| 30 | Gemma 3 27B | google | 21.36 | model_id=gemma-3-27b-it；open_weight=True；min_input_price=0.08 |

---

### LLM Stats 综合榜 · 写作

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=writing，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-text。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3-235B-A22B-Thinking-2507 | qwen | 27.75 | model_id=qwen3-235b-a22b-thinking-2507；open_weight=True |
| 2 | Qwen3 235B A22B | qwen | 26.07 | model_id=qwen3-235b-a22b；open_weight=True |
| 3 | Qwen3-235B-A22B-Instruct-2507 | qwen | 24.67 | model_id=qwen3-235b-a22b-instruct-2507；open_weight=True；min_input_price=0.09 |
| 4 | Qwen3 32B | qwen | 24.48 | model_id=qwen3-32b；open_weight=True；min_input_price=0.08 |
| 5 | MiMo-V2-Flash | xiaomi | 24.22 | model_id=mimo-v2-flash；open_weight=True |
| 6 | Qwen3 VL 235B A22B Instruct | qwen | 23.98 | model_id=qwen3-vl-235b-a22b-instruct；open_weight=True；min_input_price=0.2 |
| 7 | Qwen3-Next-80B-A3B-Instruct | qwen | 23.62 | model_id=qwen3-next-80b-a3b-instruct；open_weight=True；min_input_price=0.09 |
| 8 | Qwen3 30B A3B | qwen | 21.73 | model_id=qwen3-30b-a3b；open_weight=True；min_input_price=0.1 |
| 9 | Qwen3 VL 235B A22B Thinking | qwen | 21.46 | model_id=qwen3-vl-235b-a22b-thinking；open_weight=True |
| 10 | GPT-5 | openai | 21.05 | model_id=gpt-5-2025-08-07；open_weight=False |
| 11 | Llama-3.3 Nemotron Super 49B v1 | nvidia | 20.56 | model_id=llama-3.3-nemotron-super-49b-v1；open_weight=True |
| 12 | Qwen2.5 72B Instruct | qwen | 19.56 | model_id=qwen-2.5-72b-instruct；open_weight=True；min_input_price=0.36 |
| 13 | Mistral Small 3 24B Instruct | mistral | 19.48 | model_id=mistral-small-24b-instruct-2501；open_weight=True；min_input_price=0.05 |
| 14 | o3-mini | openai | 18.98 | model_id=o3-mini；open_weight=False |
| 15 | Grok-4.1 Thinking | xai | 18.88 | model_id=grok-4.1-thinking-2025-11-17；open_weight=False |
| 16 | Phi 4 Reasoning Plus | microsoft | 17.48 | model_id=phi-4-reasoning-plus；open_weight=True |
| 17 | Qwen3 14B | qwen | 17.32 | model_id=qwen3-14b；open_weight=True；min_input_price=0.12 |
| 18 | o3 | openai | 17.03 | model_id=o3-2025-04-16；open_weight=False |
| 19 | Nemotron 3 Super (120B A12B) | nvidia | 16.89 | model_id=nemotron-3-super-120b-a12b；open_weight=True；min_input_price=0.085 |
| 20 | Qwen3 VL 32B Instruct | qwen | 16.73 | model_id=qwen3-vl-32b-instruct；open_weight=True |
| 21 | Qwen3 VL 32B Thinking | qwen | 16.7 | model_id=qwen3-vl-32b-thinking；open_weight=True |
| 22 | DeepSeek-V2.5 | deepseek | 16.02 | model_id=deepseek-v2.5；open_weight=True |
| 23 | Sarvam-105B | sarvamai | 15.7 | model_id=sarvam-105b；open_weight=True |
| 24 | Phi 4 | microsoft | 15.6 | model_id=phi-4；open_weight=True；min_input_price=0.07 |
| 25 | Mistral Medium 3.5 | mistral | 15.23 | model_id=mistral-medium-3-5；open_weight=True；min_input_price=1.5 |
| 26 | Grok-4.1 | xai | 15.04 | model_id=grok-4.1-2025-11-17；open_weight=False |
| 27 | Granite 3.3 8B Instruct | ibm | 14.77 | model_id=granite-3.3-8b-instruct；open_weight=True |
| 28 | Granite 3.3 8B Base | ibm | 14.74 | model_id=granite-3.3-8b-base；open_weight=True |
| 29 | Phi 4 Reasoning | microsoft | 14.69 | model_id=phi-4-reasoning；open_weight=True |
| 30 | IBM Granite 4.2 30B | ibm | 14.54 | model_id=granite-4.2-30b；open_weight=True；min_input_price=0.16 |

---

### LLM Stats 综合榜 · Agent

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=agents，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 28 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.2 | anthropic | 47.12 | model_id=claude-fable-5-2；open_weight=False；min_input_price=8 |
| 2 | Claude Mythos 5.2 | anthropic | 44.62 | model_id=claude-mythos-5-2；open_weight=False；min_input_price=8 |
| 3 | Claude Opus 5.5 | anthropic | 44.49 | model_id=claude-opus-5-5；open_weight=False；min_input_price=4 |
| 4 | Gemini 4 Carbon | google | 44.41 | model_id=gemini-4-carbon；open_weight=False |
| 5 | GPT-6 Astra | openai | 43.33 | model_id=gpt-6-astra；open_weight=False；min_input_price=10 |
| 6 | Claude Sonnet 5.5 | anthropic | 42.7 | model_id=claude-sonnet-5-5；open_weight=False；min_input_price=2 |
| 7 | Kimi K3.1 Pro | moonshotai | 40.88 | model_id=kimi-k3.1-pro；open_weight=True；min_input_price=2 |
| 8 | Muse Wonder Full | meta | 40.86 | model_id=muse-wonder-full-1.0；open_weight=False |
| 9 | Gemini 4 Argon | google | 40.53 | model_id=gemini-4-argon；open_weight=False；min_input_price=2 |
| 10 | DeepSeek-V4.1-Flash-1017 | deepseek | 38.66 | model_id=deepseek-v4.1-flash-1017；open_weight=True；min_input_price=0.3 |
| 11 | GPT-5.6 Sol | openai | 38.23 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5 |
| 12 | Claude Fable 5 | anthropic | 38.05 | model_id=claude-fable-5；open_weight=False；min_input_price=10 |
| 13 | Muse Wonder | meta | 37.81 | model_id=muse-wonder-1.0；open_weight=False；min_input_price=4 |
| 14 | GPT-6.1 Terra | openai | 37.74 | model_id=gpt-6.1-terra；open_weight=False；min_input_price=1 |
| 15 | DeepSeek-V4.1-Flash | deepseek | 37.72 | model_id=deepseek-v4.1-flash；open_weight=True；min_input_price=0.22 |
| 16 | Claude Opus 5 | anthropic | 37.66 | model_id=claude-opus-5；open_weight=False；min_input_price=5 |
| 17 | Claude Fable 5.1 | anthropic | 37.65 | model_id=claude-fable-5-1；open_weight=False；min_input_price=10 |
| 18 | Muse Spark 1.3 | meta | 37.64 | model_id=muse-spark-1.3；open_weight=False；min_input_price=0.1 |
| 19 | GPT-6.1 Sol | openai | 37.56 | model_id=gpt-6.1-sol；open_weight=False；min_input_price=2 |
| 20 | Kimi K3 | moonshotai | 36.89 | model_id=kimi-k3；open_weight=True；min_input_price=2.85 |
| 21 | GLM-5.3 | zai-org | 36.4 | model_id=glm-5.3；open_weight=True；min_input_price=1.2 |
| 22 | LongCat-2.5 | meituan | 35.79 | model_id=longcat-2.5；open_weight=False；min_input_price=0.3 |
| 23 | Claude Mythos Preview | anthropic | 35.77 | model_id=claude-mythos-preview；open_weight=False |
| 24 | MiMo-V2.6-Pro | xiaomi | 35.69 | model_id=mimo-v2.6-pro；open_weight=True；min_input_price=0.435 |
| 25 | Qwen3.8 Max | qwen | 35.42 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 26 | MiniMax M3.1 Flash | minimax | 35.42 | model_id=minimax-m3.1-flash；open_weight=False；min_input_price=0.15 |
| 27 | SWE-2 | cognition | 35.09 | model_id=swe-2；open_weight=False |
| 28 | GPT-5.6 Terra | openai | 35.03 | model_id=gpt-5.6-terra；open_weight=False；min_input_price=2 |

---

### LLM Stats 综合榜 · 工具调用

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=tool_calling，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Mythos 5.2 | anthropic | 38.01 | model_id=claude-mythos-5-2；open_weight=False；min_input_price=8 |
| 2 | Claude Fable 5.2 | anthropic | 37.12 | model_id=claude-fable-5-2；open_weight=False；min_input_price=8 |
| 3 | Claude Sonnet 5.5 | anthropic | 35.11 | model_id=claude-sonnet-5-5；open_weight=False；min_input_price=2 |
| 4 | GPT-6 Astra | openai | 34.87 | model_id=gpt-6-astra；open_weight=False；min_input_price=10 |
| 5 | Gemini 4 Carbon | google | 34.31 | model_id=gemini-4-carbon；open_weight=False |
| 6 | Claude Opus 5.5 | anthropic | 33.36 | model_id=claude-opus-5-5；open_weight=False；min_input_price=4 |
| 7 | GPT-6.1 Terra | openai | 32.36 | model_id=gpt-6.1-terra；open_weight=False；min_input_price=1 |
| 8 | DeepSeek-V4.1-Flash | deepseek | 31.88 | model_id=deepseek-v4.1-flash；open_weight=True；min_input_price=0.22 |
| 9 | Gemini 4 Argon | google | 31.38 | model_id=gemini-4-argon；open_weight=False；min_input_price=2 |
| 10 | DeepSeek-V4.1-Flash-1017 | deepseek | 31.04 | model_id=deepseek-v4.1-flash-1017；open_weight=True；min_input_price=0.3 |
| 11 | Llama 3.1 405B Instruct | meta | 30.82 | model_id=llama-3.1-405b-instruct；open_weight=True |
| 12 | Muse Spark 1.3 | meta | 30.63 | model_id=muse-spark-1.3；open_weight=False；min_input_price=0.1 |
| 13 | Mistral Large 4 | mistral | 30.62 | model_id=mistral-large-4；open_weight=True；min_input_price=0.7 |
| 14 | Kimi K3 | moonshotai | 30.62 | model_id=kimi-k3；open_weight=True；min_input_price=2.85 |
| 15 | GLM-5.3 | zai-org | 30.34 | model_id=glm-5.3；open_weight=True；min_input_price=1.2 |
| 16 | Qwen3.8-Flash-Next | qwen | 29.97 | model_id=qwen3.8-flash-next；open_weight=True |
| 17 | Qwen3.8 Flash | qwen | 29.9 | model_id=qwen3.8-flash；open_weight=False；min_input_price=0.15 |
| 18 | LongCat-2.5 | meituan | 29.89 | model_id=longcat-2.5；open_weight=False；min_input_price=0.3 |
| 19 | Claude Mythos Preview | anthropic | 29.72 | model_id=claude-mythos-preview；open_weight=False |
| 20 | Gemini 3.5 Flash | google | 29.64 | model_id=gemini-3.5-flash；open_weight=False；min_input_price=1.5 |
| 21 | Kimi K3.1 Pro | moonshotai | 29.61 | model_id=kimi-k3.1-pro；open_weight=True；min_input_price=2 |
| 22 | Muse Spark 1.1 | meta | 29.57 | model_id=muse-spark-1.1；open_weight=False；min_input_price=1.25 |
| 23 | MiMo-V2.6-Pro | xiaomi | 29.54 | model_id=mimo-v2.6-pro；open_weight=True；min_input_price=0.435 |
| 24 | GLM-5.3-Flash | zai-org | 29.14 | model_id=glm-5.3-flash；open_weight=True；min_input_price=0.15 |
| 25 | Qwen3.8 Max | qwen | 29.13 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 26 | GPT-5.6 Sol | openai | 28.85 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5 |
| 27 | Hy4 preview | tencent | 28.66 | model_id=hy4-preview；open_weight=True |
| 28 | Inkling 2 Small | thinking-machines | 28.31 | model_id=inkling-2-small；open_weight=False；min_input_price=0.3 |
| 29 | Claude Mythos 5.1 | anthropic | 28.11 | model_id=claude-mythos-5-1；open_weight=False |
| 30 | Claude Opus 4.8 | anthropic | 27.82 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5 |

---

### LLM Stats 综合榜 · 视觉理解

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=vision，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-media。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.2 | anthropic | 48.07 | model_id=claude-fable-5-2；open_weight=False；min_input_price=8 |
| 2 | Claude Opus 5.5 | anthropic | 41.53 | model_id=claude-opus-5-5；open_weight=False；min_input_price=4 |
| 3 | Claude Fable 5.1 | anthropic | 41.14 | model_id=claude-fable-5-1；open_weight=False；min_input_price=10 |
| 4 | GPT-6 Astra | openai | 40.99 | model_id=gpt-6-astra；open_weight=False；min_input_price=10 |
| 5 | Kimi K3.1 Pro | moonshotai | 40.18 | model_id=kimi-k3.1-pro；open_weight=True；min_input_price=2 |
| 6 | Claude Mythos Preview | anthropic | 39.54 | model_id=claude-mythos-preview；open_weight=False |
| 7 | Claude Opus 5 | anthropic | 37.96 | model_id=claude-opus-5；open_weight=False；min_input_price=5 |
| 8 | Claude Sonnet 5.5 | anthropic | 37.73 | model_id=claude-sonnet-5-5；open_weight=False；min_input_price=2 |
| 9 | Qwen3.8 Max | qwen | 37.46 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 10 | Claude Opus 4.8 | anthropic | 36.97 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5 |
| 11 | Kimi K3 | moonshotai | 35.87 | model_id=kimi-k3；open_weight=True；min_input_price=2.85 |
| 12 | GPT-6.1 Sol | openai | 35.78 | model_id=gpt-6.1-sol；open_weight=False；min_input_price=2 |
| 13 | Gemini 4 Argon | google | 35.75 | model_id=gemini-4-argon；open_weight=False；min_input_price=2 |
| 14 | Claude Fable 5 | anthropic | 35.68 | model_id=claude-fable-5；open_weight=False；min_input_price=10 |
| 15 | GPT-5.5 | openai | 35.34 | model_id=gpt-5.5；open_weight=False；min_input_price=5 |
| 16 | Gemini 4 Carbon | google | 35.19 | model_id=gemini-4-carbon；open_weight=False |
| 17 | Muse Spark 1.1 | meta | 34.64 | model_id=muse-spark-1.1；open_weight=False；min_input_price=1.25 |
| 18 | GLM-5.3 | zai-org | 34.51 | model_id=glm-5.3；open_weight=True；min_input_price=1.2 |
| 19 | Seed 2.1 Pro | bytedance | 34.11 | model_id=seed-2.1-pro；open_weight=False |
| 20 | Qwen3.8-Flash-Next | qwen | 33.71 | model_id=qwen3.8-flash-next；open_weight=True |
| 21 | Qwen3.8 Flash | qwen | 33.68 | model_id=qwen3.8-flash；open_weight=False；min_input_price=0.15 |
| 22 | GPT-5.6 Sol | openai | 33.64 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5 |
| 23 | Gemini 3.8 Flash | google | 33.57 | model_id=gemini-3.8-flash；open_weight=False；min_input_price=0.75 |
| 24 | Claude Sonnet 5 | anthropic | 33.51 | model_id=claude-sonnet-5；open_weight=False；min_input_price=2 |
| 25 | Claude Opus 4.7 | anthropic | 33.51 | model_id=claude-opus-4-7；open_weight=False；min_input_price=5 |
| 26 | DeepSeek-V4-Pro-0813 | deepseek | 33.26 | model_id=deepseek-v4-pro-0813；open_weight=True；min_input_price=1.3 |
| 27 | Qwen3.8-27B | qwen | 32.76 | model_id=qwen3.8-27b；open_weight=True；min_input_price=0.4 |
| 28 | Gemini 3.6 Flash | google | 32.49 | model_id=gemini-3.6-flash；open_weight=False；min_input_price=1.5 |
| 29 | LongCat-2.5 | meituan | 32.37 | model_id=longcat-2.5；open_weight=False；min_input_price=0.3 |
| 30 | DeepSeek-V4.1-Flash-1017 | deepseek | 32.19 | model_id=deepseek-v4.1-flash-1017；open_weight=True；min_input_price=0.3 |

---

### LLM Stats 综合榜 · 多模态

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=multimodal，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-media。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.2 | anthropic | 44.49 | model_id=claude-fable-5-2；open_weight=False；min_input_price=8 |
| 2 | Claude Opus 5.5 | anthropic | 40.95 | model_id=claude-opus-5-5；open_weight=False；min_input_price=4 |
| 3 | Kimi K3.1 Pro | moonshotai | 40.41 | model_id=kimi-k3.1-pro；open_weight=True；min_input_price=2 |
| 4 | GPT-6 Astra | openai | 38.5 | model_id=gpt-6-astra；open_weight=False；min_input_price=10 |
| 5 | Qwen3.8 Max | qwen | 38.1 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 6 | Claude Sonnet 5.5 | anthropic | 37.39 | model_id=claude-sonnet-5-5；open_weight=False；min_input_price=2 |
| 7 | Seed 2.1 Pro | bytedance | 36.73 | model_id=seed-2.1-pro；open_weight=False |
| 8 | Claude Mythos Preview | anthropic | 36.56 | model_id=claude-mythos-preview；open_weight=False |
| 9 | Kimi K3 | moonshotai | 36.54 | model_id=kimi-k3；open_weight=True；min_input_price=2.85 |
| 10 | Gemini 4 Carbon | google | 36.42 | model_id=gemini-4-carbon；open_weight=False |
| 11 | Claude Opus 4.8 | anthropic | 35.91 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5 |
| 12 | Qwen3.8-27B | qwen | 35.86 | model_id=qwen3.8-27b；open_weight=True；min_input_price=0.4 |
| 13 | Gemini 4 Argon | google | 35.61 | model_id=gemini-4-argon；open_weight=False；min_input_price=2 |
| 14 | GPT-6.1 Sol | openai | 35.36 | model_id=gpt-6.1-sol；open_weight=False；min_input_price=2 |
| 15 | LongCat-2.5 | meituan | 34.76 | model_id=longcat-2.5；open_weight=False；min_input_price=0.3 |
| 16 | Qwen3.8-Flash-Next | qwen | 34.73 | model_id=qwen3.8-flash-next；open_weight=True |
| 17 | Qwen3.8 Flash | qwen | 34.71 | model_id=qwen3.8-flash；open_weight=False；min_input_price=0.15 |
| 18 | DeepSeek-V4.1-Flash-1017 | deepseek | 34.54 | model_id=deepseek-v4.1-flash-1017；open_weight=True；min_input_price=0.3 |
| 19 | Qwen3.7-Plus | qwen | 34.4 | model_id=qwen3.7-plus；open_weight=False |
| 20 | Gemini 3.8 Flash | google | 34.38 | model_id=gemini-3.8-flash；open_weight=False；min_input_price=0.75 |
| 21 | GPT-5.6 Sol | openai | 33.79 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5 |
| 22 | Gemini 3.6 Flash | google | 33.33 | model_id=gemini-3.6-flash；open_weight=False；min_input_price=1.5 |
| 23 | Gemini 3.7 Flash | google | 32.82 | model_id=gemini-3.7-flash；open_weight=False；min_input_price=0.75 |
| 24 | Muse Spark Open | meta | 32.75 | model_id=muse-spark-open；open_weight=True；min_input_price=1.25 |
| 25 | Seed 2.1 Turbo | bytedance | 32.41 | model_id=seed-2.1-turbo；open_weight=False |
| 26 | Muse Spark 1.1 | meta | 32.13 | model_id=muse-spark-1.1；open_weight=False；min_input_price=1.25 |
| 27 | Claude Fable 5.1 | anthropic | 32.01 | model_id=claude-fable-5-1；open_weight=False；min_input_price=10 |
| 28 | DeepSeek-V4.1-Flash | deepseek | 31.97 | model_id=deepseek-v4.1-flash；open_weight=True；min_input_price=0.22 |
| 29 | Claude Mythos 5.2 | anthropic | 31.71 | model_id=claude-mythos-5-2；open_weight=False；min_input_price=8 |
| 30 | Muse Spark | meta | 31.67 | model_id=muse-spark；open_weight=False |

---

### LLM Stats 综合榜 · 语音

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=audio，方法=trueskill，经 MCP 获取）。原始返回 8 条，按模型名去重后 8 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 audio-bench。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.8 Omni Flash | qwen | 15.49 | model_id=qwen3.8-omni-flash；open_weight=False |
| 2 | Nova 2 Omni | amazon | 12.77 | model_id=nova-2-omni；open_weight=False |
| 3 | Inkling | thinking-machines | 12.19 | model_id=inkling；open_weight=True；min_input_price=0.95 |
| 4 | Gemini 2.0 Flash | google | 8.79 | model_id=gemini-2.0-flash；open_weight=False |
| 5 | Inkling-Small | thinking-machines | 8.68 | model_id=inkling-small；open_weight=True；min_input_price=0.3 |
| 6 | Gemma 4 12B | google | 4.52 | model_id=gemma-4-12b-it；open_weight=True |
| 7 | Gemini 2.0 Flash-Lite | google | -2.5 | model_id=gemini-2.0-flash-lite；open_weight=False |
| 8 | Qwen2.5-Omni-7B | qwen | -2.54 | model_id=qwen2.5-omni-7b；open_weight=True |

---

### LLM Stats 综合榜 · 金融

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=finance，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.7 Max | qwen | 40.92 | model_id=qwen3.7-max；open_weight=False；min_input_price=1.25 |
| 2 | Qwen3.5-397B-A17B | qwen | 38.87 | model_id=qwen3.5-397b-a17b；open_weight=True；min_input_price=0.45 |
| 3 | Qwen3.6 Plus | qwen | 37.1 | model_id=qwen3.6-plus；open_weight=False；min_input_price=0.5 |
| 4 | Qwen3.7-Plus | qwen | 37.04 | model_id=qwen3.7-plus；open_weight=False |
| 5 | Ling 3.0 Flash Fin | inclusionai | 36.72 | model_id=ling-3.0-flash-fin；open_weight=False；min_input_price=0.06 |
| 6 | Sakana Namazu | sakana | 36.34 | model_id=sakana-namazu；open_weight=False；min_input_price=0.95 |
| 7 | Seed 2.1 Pro | bytedance | 35.69 | model_id=seed-2.1-pro；open_weight=False |
| 8 | Qwen3.5-122B-A10B | qwen | 35.12 | model_id=qwen3.5-122b-a10b；open_weight=True；min_input_price=0.29 |
| 9 | Qwen3.5-27B | qwen | 33.81 | model_id=qwen3.5-27b；open_weight=True；min_input_price=0.26 |
| 10 | MiniMax M2.1 | minimax | 33.38 | model_id=minimax-m2.1；open_weight=True；min_input_price=0.3 |
| 11 | Qwen3-235B-A22B-Thinking-2507 | qwen | 33.19 | model_id=qwen3-235b-a22b-thinking-2507；open_weight=True |
| 12 | Seed 1.8 | bytedance | 32.77 | model_id=seed-1.8；open_weight=False；min_input_price=0.25 |
| 13 | Qwen3 Max Thinking | qwen | 32.73 | model_id=qwen3-max-thinking；open_weight=False；min_input_price=1.2 |
| 14 | Qwen3.6-27B | qwen | 32.35 | model_id=qwen3.6-27b；open_weight=True；min_input_price=0.32 |
| 15 | Qwen3 VL 235B A22B Thinking | qwen | 32.03 | model_id=qwen3-vl-235b-a22b-thinking；open_weight=True |
| 16 | DeepSeek-V4-Pro-Max | deepseek | 31.99 | model_id=deepseek-v4-pro-max；open_weight=True；min_input_price=1.3 |
| 17 | Claude Opus 4.7 | anthropic | 31.59 | model_id=claude-opus-4-7；open_weight=False；min_input_price=5 |
| 18 | Kimi K2.5 | moonshotai | 31.36 | model_id=kimi-k2.5；open_weight=True |
| 19 | GLM-4.5 | zai-org | 31.33 | model_id=glm-4.5；open_weight=True |
| 20 | Qwen3.5-35B-A3B | qwen | 31.21 | model_id=qwen3.5-35b-a3b；open_weight=True；min_input_price=0.14 |
| 21 | ERNIE 5.0 | baidu | 30.76 | model_id=ernie-5.0；open_weight=False |
| 22 | Seed 2.1 Turbo | bytedance | 30.74 | model_id=seed-2.1-turbo；open_weight=False |
| 23 | Gemini 3.5 Flash | google | 30.24 | model_id=gemini-3.5-flash；open_weight=False；min_input_price=1.5 |
| 24 | Claude Sonnet 4.6 | anthropic | 29.97 | model_id=claude-sonnet-4-6；open_weight=False；min_input_price=3 |
| 25 | Muse Spark 1.1 | meta | 29.57 | model_id=muse-spark-1.1；open_weight=False；min_input_price=1.25 |
| 26 | GPT-5.5 | openai | 29.47 | model_id=gpt-5.5；open_weight=False；min_input_price=5 |
| 27 | GPT-5 | openai | 29.36 | model_id=gpt-5-2025-08-07；open_weight=False |
| 28 | Qwen3.6-35B-A3B | qwen | 29.32 | model_id=qwen3.6-35b-a3b；open_weight=True；min_input_price=0.1 |
| 29 | MAI-Thinking-1 | microsoft | 29.18 | model_id=mai-thinking-1；open_weight=False |
| 30 | DeepSeek-V4-Flash-0423 | deepseek | 29.11 | model_id=deepseek-v4-flash-0423；open_weight=True；min_input_price=0.09 |

---

### LLM Stats 综合榜 · 法律

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=legal，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.7 Max | qwen | 44.51 | model_id=qwen3.7-max；open_weight=False；min_input_price=1.25 |
| 2 | Qwen3.7-Plus | qwen | 41.32 | model_id=qwen3.7-plus；open_weight=False |
| 3 | Qwen3.6 Plus | qwen | 40.95 | model_id=qwen3.6-plus；open_weight=False；min_input_price=0.5 |
| 4 | Qwen3.5-397B-A17B | qwen | 38.87 | model_id=qwen3.5-397b-a17b；open_weight=True；min_input_price=0.45 |
| 5 | Sakana Namazu | sakana | 36.34 | model_id=sakana-namazu；open_weight=False；min_input_price=0.95 |
| 6 | Seed 2.1 Pro | bytedance | 35.53 | model_id=seed-2.1-pro；open_weight=False |
| 7 | Qwen3.5-122B-A10B | qwen | 35.12 | model_id=qwen3.5-122b-a10b；open_weight=True；min_input_price=0.29 |
| 8 | Qwen3.5-27B | qwen | 33.81 | model_id=qwen3.5-27b；open_weight=True；min_input_price=0.26 |
| 9 | Nemotron 3 Ultra (550B A55B) | nvidia | 33.57 | model_id=nemotron-3-ultra-550b-a55b；open_weight=True；min_input_price=0.5 |
| 10 | MiniMax M2.1 | minimax | 33.38 | model_id=minimax-m2.1；open_weight=True；min_input_price=0.3 |
| 11 | Qwen3-235B-A22B-Thinking-2507 | qwen | 33.31 | model_id=qwen3-235b-a22b-thinking-2507；open_weight=True |
| 12 | Seed 1.8 | bytedance | 32.77 | model_id=seed-1.8；open_weight=False；min_input_price=0.25 |
| 13 | Qwen3 Max Thinking | qwen | 32.73 | model_id=qwen3-max-thinking；open_weight=False；min_input_price=1.2 |
| 14 | Seed 2.1 Turbo | bytedance | 32.38 | model_id=seed-2.1-turbo；open_weight=False |
| 15 | Qwen3.6-27B | qwen | 32.35 | model_id=qwen3.6-27b；open_weight=True；min_input_price=0.32 |
| 16 | DeepSeek-V4-Pro-Max | deepseek | 31.99 | model_id=deepseek-v4-pro-max；open_weight=True；min_input_price=1.3 |
| 17 | Qwen3 VL 235B A22B Thinking | qwen | 31.84 | model_id=qwen3-vl-235b-a22b-thinking；open_weight=True |
| 18 | Kimi K2.5 | moonshotai | 31.36 | model_id=kimi-k2.5；open_weight=True |
| 19 | Qwen3.5-35B-A3B | qwen | 31.21 | model_id=qwen3.5-35b-a3b；open_weight=True；min_input_price=0.14 |
| 20 | ERNIE 5.0 | baidu | 30.76 | model_id=ernie-5.0；open_weight=False |
| 21 | GPT-5 | openai | 29.36 | model_id=gpt-5-2025-08-07；open_weight=False |
| 22 | Qwen3.6-35B-A3B | qwen | 29.32 | model_id=qwen3.6-35b-a3b；open_weight=True；min_input_price=0.1 |
| 23 | DeepSeek-V4-Flash-0423 | deepseek | 29.11 | model_id=deepseek-v4-flash-0423；open_weight=True；min_input_price=0.09 |
| 24 | Solar Pro 4 | upstage | 28.59 | model_id=solar-pro4；open_weight=False；min_input_price=0.3 |
| 25 | DeepSeek-V4-Flash-Max | deepseek | 28.08 | model_id=deepseek-v4-flash-max；open_weight=True；min_input_price=0.09 |
| 26 | Qwen3-235B-A22B-Instruct-2507 | qwen | 27.75 | model_id=qwen3-235b-a22b-instruct-2507；open_weight=True；min_input_price=0.09 |
| 27 | Nemotron 3 Super (120B A12B) | nvidia | 27.14 | model_id=nemotron-3-super-120b-a12b；open_weight=True；min_input_price=0.085 |
| 28 | Qwen3 VL 32B Thinking | qwen | 27.06 | model_id=qwen3-vl-32b-thinking；open_weight=True |
| 29 | Qwen3 VL 235B A22B Instruct | qwen | 26.9 | model_id=qwen3-vl-235b-a22b-instruct；open_weight=True；min_input_price=0.2 |
| 30 | o1 | openai | 26.83 | model_id=o1-2024-12-17；open_weight=False |

---

### LLM Stats 综合榜 · 医疗健康

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=healthcare，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.7 Max | qwen | 44.84 | model_id=qwen3.7-max；open_weight=False；min_input_price=1.25 |
| 2 | Qwen3.7-Plus | qwen | 42.13 | model_id=qwen3.7-plus；open_weight=False |
| 3 | Qwen3.6 Plus | qwen | 42.03 | model_id=qwen3.6-plus；open_weight=False；min_input_price=0.5 |
| 4 | Qwen3.5-397B-A17B | qwen | 39.21 | model_id=qwen3.5-397b-a17b；open_weight=True；min_input_price=0.45 |
| 5 | Claude Sonnet 5.5 | anthropic | 38.28 | model_id=claude-sonnet-5-5；open_weight=False；min_input_price=2 |
| 6 | Qwen3.5-122B-A10B | qwen | 38.19 | model_id=qwen3.5-122b-a10b；open_weight=True；min_input_price=0.29 |
| 7 | Muse Spark | meta | 36.9 | model_id=muse-spark；open_weight=False |
| 8 | Sakana Namazu | sakana | 36.34 | model_id=sakana-namazu；open_weight=False；min_input_price=0.95 |
| 9 | Claude Fable 5.2 | anthropic | 36.24 | model_id=claude-fable-5-2；open_weight=False；min_input_price=8 |
| 10 | Qwen3.6-27B | qwen | 36.13 | model_id=qwen3.6-27b；open_weight=True；min_input_price=0.32 |
| 11 | Kimi K2.5 | moonshotai | 35.78 | model_id=kimi-k2.5；open_weight=True |
| 12 | Gemini 3 Pro | google | 35.27 | model_id=gemini-3-pro-preview；open_weight=False |
| 13 | Qwen3.5-27B | qwen | 35.26 | model_id=qwen3.5-27b；open_weight=True；min_input_price=0.26 |
| 14 | Seed 1.8 | bytedance | 35.07 | model_id=seed-1.8；open_weight=False；min_input_price=0.25 |
| 15 | Nemotron 3 Ultra (550B A55B) | nvidia | 34.56 | model_id=nemotron-3-ultra-550b-a55b；open_weight=True；min_input_price=0.5 |
| 16 | GPT-6.1 Sol | openai | 34.33 | model_id=gpt-6.1-sol；open_weight=False；min_input_price=2 |
| 17 | Qwen3.6-35B-A3B | qwen | 33.39 | model_id=qwen3.6-35b-a3b；open_weight=True；min_input_price=0.1 |
| 18 | MiniMax M2.1 | minimax | 33.38 | model_id=minimax-m2.1；open_weight=True；min_input_price=0.3 |
| 19 | Qwen3 Max Thinking | qwen | 32.98 | model_id=qwen3-max-thinking；open_weight=False；min_input_price=1.2 |
| 20 | GPT-5 | openai | 32.41 | model_id=gpt-5-2025-08-07；open_weight=False |
| 21 | GPT-5.6 Sol | openai | 32.28 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5 |
| 22 | Seed 2.1 Pro | bytedance | 32.28 | model_id=seed-2.1-pro；open_weight=False |
| 23 | Qwen3-235B-A22B-Thinking-2507 | qwen | 32.16 | model_id=qwen3-235b-a22b-thinking-2507；open_weight=True |
| 24 | Claude Opus 5.5 | anthropic | 32.06 | model_id=claude-opus-5-5；open_weight=False；min_input_price=4 |
| 25 | Qwen3.5-35B-A3B | qwen | 32.04 | model_id=qwen3.5-35b-a3b；open_weight=True；min_input_price=0.14 |
| 26 | DeepSeek-V4-Pro-Max | deepseek | 31.99 | model_id=deepseek-v4-pro-max；open_weight=True；min_input_price=1.3 |
| 27 | GPT-5.2 | openai | 31.96 | model_id=gpt-5.2-2025-12-11；open_weight=False；min_input_price=1.75 |
| 28 | Qwen3 VL 235B A22B Thinking | qwen | 31.89 | model_id=qwen3-vl-235b-a22b-thinking；open_weight=True |
| 29 | Gemini 3 Flash | google | 31.5 | model_id=gemini-3-flash-preview；open_weight=False；min_input_price=0.5 |
| 30 | Claude Haiku 5.5 | anthropic | 31.46 | model_id=claude-haiku-5-5；open_weight=False；min_input_price=0.1 |

---

### LLM Stats 综合榜 · 科学

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=science，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Mythos 5.2 | anthropic | 26.89 | model_id=claude-mythos-5-2；open_weight=False；min_input_price=8 |
| 2 | GPT-6 Astra | openai | 20.61 | model_id=gpt-6-astra；open_weight=False；min_input_price=10 |
| 3 | Nemotron 3 Ultra (550B A55B) | nvidia | 20.2 | model_id=nemotron-3-ultra-550b-a55b；open_weight=True；min_input_price=0.5 |
| 4 | Claude Sonnet 5.5 | anthropic | 18.92 | model_id=claude-sonnet-5-5；open_weight=False；min_input_price=2 |
| 5 | Claude Opus 5 | anthropic | 18.75 | model_id=claude-opus-5；open_weight=False；min_input_price=5 |
| 6 | Claude Opus 5.5 | anthropic | 18.35 | model_id=claude-opus-5-5；open_weight=False；min_input_price=4 |
| 7 | Grok 4.5 | xai | 18.2 | model_id=grok-4.5；open_weight=False；min_input_price=2 |
| 8 | K2 Horizon 375B-A23B | ifm | 18.18 | model_id=k2-horizon-375b-a23b；open_weight=True |
| 9 | GPT-5.6 Sol | openai | 17.93 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5 |
| 10 | Seed 2.1 Turbo | bytedance | 17.34 | model_id=seed-2.1-turbo；open_weight=False |
| 11 | Mercury 3 | inceptionlabs | 15.87 | model_id=mercury-3；open_weight=False；min_input_price=0.1 |
| 12 | Muse Spark | meta | 15.49 | model_id=muse-spark；open_weight=False |
| 13 | Muse Spark Open | meta | 14.77 | model_id=muse-spark-open；open_weight=True；min_input_price=1.25 |
| 14 | K2 Horizon 32B | ifm | 14.41 | model_id=k2-horizon-32b；open_weight=True |
| 15 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 13.89 | model_id=nemotron-3.5-super-vl-120b-a12b；open_weight=True；min_input_price=0.2 |
| 16 | K2 Horizon MoVA 36B-A4B | ifm | 13.74 | model_id=k2-horizon-mova-36b-a4b；open_weight=True |
| 17 | Seed 2.1 Pro | bytedance | 12.41 | model_id=seed-2.1-pro；open_weight=False |
| 18 | Kimi K3.1 Pro | moonshotai | 11.53 | model_id=kimi-k3.1-pro；open_weight=True；min_input_price=2 |
| 19 | Beam 1.0 | reflection | 11.45 | model_id=beam-1.0-501b-a23b；open_weight=True；min_input_price=0.4 |
| 20 | GPT-5.5 Pro | openai | 10.98 | model_id=gpt-5.5-pro；open_weight=False |
| 21 | GPT-5.6 Terra | openai | 10.82 | model_id=gpt-5.6-terra；open_weight=False；min_input_price=2 |
| 22 | Hy3 | tencent | 9.77 | model_id=hy3；open_weight=True；min_input_price=0.14 |
| 23 | Gemini 4 Argon | google | 9.29 | model_id=gemini-4-argon；open_weight=False；min_input_price=2 |
| 24 | Claude Haiku 5.5 | anthropic | 9.28 | model_id=claude-haiku-5-5；open_weight=False；min_input_price=0.1 |
| 25 | Hy4 preview | tencent | 9.07 | model_id=hy4-preview；open_weight=True |
| 26 | Inkling | thinking-machines | 8.08 | model_id=inkling；open_weight=True；min_input_price=0.95 |
| 27 | Gemini 3.8 Flash | google | 7.73 | model_id=gemini-3.8-flash；open_weight=False；min_input_price=0.75 |
| 28 | GPT-5.5 | openai | 6.11 | model_id=gpt-5.5；open_weight=False；min_input_price=5 |
| 29 | Nemotron 3.5 Lightning (30B A3B) | nvidia | 5.21 | model_id=nemotron-3.5-lightning-30b-a3b；open_weight=True；min_input_price=0.08 |
| 30 | GPT-Rosalind | openai | 4.4 | model_id=gpt-rosalind-research；open_weight=False；min_input_price=5 |

---

### LLM Stats 综合榜 · 知识

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=knowledge，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 28 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Nemotron 3 Ultra (550B A55B) | nvidia | 23.69 | model_id=nemotron-3-ultra-550b-a55b；open_weight=True；min_input_price=0.5 |
| 2 | Muse Wonder Full | meta | 21.26 | model_id=muse-wonder-full；open_weight=False |
| 3 | Gemini 4 Argon | google | 20.53 | model_id=gemini-4-argon；open_weight=False；min_input_price=2 |
| 4 | Gemini 3.8 Flash | google | 18.22 | model_id=gemini-3.8-flash；open_weight=False；min_input_price=0.75 |
| 5 | Grok 4.5 | xai | 18.2 | model_id=grok-4.5；open_weight=False；min_input_price=2 |
| 6 | Kimi K3.1 Pro | moonshotai | 18.18 | model_id=kimi-k3.1-pro；open_weight=True；min_input_price=2 |
| 7 | K2 Horizon 375B-A23B | ifm | 18.18 | model_id=k2-horizon-375b-a23b；open_weight=True |
| 8 | Seed 2.1 Pro | bytedance | 17.54 | model_id=seed-2.1-pro；open_weight=False |
| 9 | Gemini 3.7 Flash | google | 16.2 | model_id=gemini-3.7-flash；open_weight=False；min_input_price=0.75 |
| 10 | Grok 4.7 | xai | 15.95 | model_id=grok-4.7；open_weight=False；min_input_price=2 |
| 11 | Mercury 3 | inceptionlabs | 15.87 | model_id=mercury-3；open_weight=False；min_input_price=0.1 |
| 12 | Muse Wonder | meta | 15.56 | model_id=muse-wonder；open_weight=False |
| 13 | Hy4 preview | tencent | 15.49 | model_id=hy4-preview；open_weight=True |
| 14 | Muse Spark Open | meta | 14.77 | model_id=muse-spark-open；open_weight=True；min_input_price=1.25 |
| 15 | K2 Horizon 32B | ifm | 14.41 | model_id=k2-horizon-32b；open_weight=True |
| 16 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 13.89 | model_id=nemotron-3.5-super-vl-120b-a12b；open_weight=True；min_input_price=0.2 |
| 17 | K2 Horizon MoVA 36B-A4B | ifm | 13.74 | model_id=k2-horizon-mova-36b-a4b；open_weight=True |
| 18 | Seed 2.1 Turbo | bytedance | 12.58 | model_id=seed-2.1-turbo；open_weight=False |
| 19 | Mistral Large 4 | mistral | 11.58 | model_id=mistral-large-4；open_weight=True；min_input_price=0.7 |
| 20 | IBM Granite 4.2 30B | ibm | 11.54 | model_id=granite-4.2-30b；open_weight=True；min_input_price=0.16 |
| 21 | Beam 1.0 | reflection | 11.45 | model_id=beam-1.0-501b-a23b；open_weight=True；min_input_price=0.4 |
| 22 | LongCat-2.5 | meituan | 8.46 | model_id=longcat-2.5；open_weight=False；min_input_price=0.3 |
| 23 | Inkling | thinking-machines | 8.08 | model_id=inkling；open_weight=True；min_input_price=0.95 |
| 24 | IBM Granite 4.2 8B | ibm | 6.19 | model_id=granite-4.2-8b；open_weight=True；min_input_price=0.06 |
| 25 | Nemotron 3.5 Lightning (30B A3B) | nvidia | 5.21 | model_id=nemotron-3.5-lightning-30b-a3b；open_weight=True；min_input_price=0.08 |
| 26 | Seed 1.8 | bytedance | 4.51 | model_id=seed-1.8；open_weight=False；min_input_price=0.25 |
| 27 | Hy3 | tencent | 4.45 | model_id=hy3；open_weight=True；min_input_price=0.14 |
| 28 | MiMo-V2.6-Pro | xiaomi | 4.25 | model_id=mimo-v2.6-pro；open_weight=True；min_input_price=0.435 |

---

### LLM Stats 综合榜 · 安全与对齐

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=safety，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon | google | 32.65 | model_id=gemini-4-carbon；open_weight=False |
| 2 | GPT-6 Astra | openai | 30.54 | model_id=gpt-6-astra；open_weight=False；min_input_price=10 |
| 3 | GPT-5.6 Sol | openai | 27.28 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5 |
| 4 | MiMo-V2.6-Pro | xiaomi | 24.33 | model_id=mimo-v2.6-pro；open_weight=True；min_input_price=0.435 |
| 5 | Kimi K3.1 Pro | moonshotai | 23.53 | model_id=kimi-k3.1-pro；open_weight=True；min_input_price=2 |
| 6 | GPT-6 Cyber | openai | 23.38 | model_id=gpt-6-cyber；open_weight=False；min_input_price=20 |
| 7 | DeepSeek-V4.1-Flash | deepseek | 22.98 | model_id=deepseek-v4.1-flash；open_weight=True；min_input_price=0.22 |
| 8 | Claude Fable 5 | anthropic | 22.37 | model_id=claude-fable-5；open_weight=False；min_input_price=10 |
| 9 | GLM-5.3 | zai-org | 21.95 | model_id=glm-5.3；open_weight=True；min_input_price=1.2 |
| 10 | GPT-5.6 Terra | openai | 21.85 | model_id=gpt-5.6-terra；open_weight=False；min_input_price=2 |
| 11 | Claude Mythos Preview | anthropic | 19.79 | model_id=claude-mythos-preview；open_weight=False |
| 12 | Gemini 3.8 Flash Cyber | google | 18.66 | model_id=gemini-3.8-flash-cyber；open_weight=False |
| 13 | DeepSeek-V4-Pro-0813 | deepseek | 17.79 | model_id=deepseek-v4-pro-0813；open_weight=True；min_input_price=1.3 |
| 14 | Gemini 3.5 Flash Cyber | google | 16.66 | model_id=gemini-3.5-flash-cyber；open_weight=False |
| 15 | GPT-5.6 Luna | openai | 15.23 | model_id=gpt-5.6-luna；open_weight=False；min_input_price=0.2 |
| 16 | Gemini 4 Argon | google | 15.09 | model_id=gemini-4-argon；open_weight=False；min_input_price=2 |
| 17 | Mistral Large 4 | mistral | 14.59 | model_id=mistral-large-4；open_weight=True；min_input_price=0.7 |
| 18 | MiniMax M3.1 Flash | minimax | 14.51 | model_id=minimax-m3.1-flash；open_weight=False；min_input_price=0.15 |
| 19 | MiMo-V2.6-Flash | xiaomi | 14.27 | model_id=mimo-v2.6-flash；open_weight=True；min_input_price=0.14 |
| 20 | Qwen3.8 Omni Flash | qwen | 13.8 | model_id=qwen3.8-omni-flash；open_weight=False |
| 21 | Gemini 1.5 Pro | google | 13.8 | model_id=gemini-1.5-pro；open_weight=False |
| 22 | GPT-5.5 | openai | 12.39 | model_id=gpt-5.5；open_weight=False；min_input_price=5 |
| 23 | LFM2.5-VL-3B | liquid | 12.05 | model_id=lfm-2.5-vl-3b；open_weight=True |
| 24 | LFM3-VL-2B | liquid | 12.05 | model_id=lfm3-vl-2b；open_weight=True |
| 25 | GPT-5.3 Codex | openai | 11.46 | model_id=gpt-5.3-codex；open_weight=False；min_input_price=1.75 |
| 26 | Grok 4.7 | xai | 11.32 | model_id=grok-4.7；open_weight=False；min_input_price=2 |
| 27 | Claude Opus 4.8 | anthropic | 10.22 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5 |
| 28 | Gemini 1.5 Flash | google | 9.89 | model_id=gemini-1.5-flash；open_weight=False |
| 29 | Inkling | thinking-machines | 9.89 | model_id=inkling；open_weight=True；min_input_price=0.95 |
| 30 | Granite 3.3 8B Base | ibm | 9.56 | model_id=granite-3.3-8b-base；open_weight=True |

---

### LLM Stats 综合榜 · 检索与联网

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=search，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-text。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Kimi K3.1 Pro | moonshotai | 33.95 | model_id=kimi-k3.1-pro；open_weight=True；min_input_price=2 |
| 2 | Kimi K3 | moonshotai | 33.77 | model_id=kimi-k3；open_weight=True；min_input_price=2.85 |
| 3 | LongCat-2.5 | meituan | 32.69 | model_id=longcat-2.5；open_weight=False；min_input_price=0.3 |
| 4 | GPT-6 Astra | openai | 31.56 | model_id=gpt-6-astra；open_weight=False；min_input_price=10 |
| 5 | Claude Opus 5 | anthropic | 29.75 | model_id=claude-opus-5；open_weight=False；min_input_price=5 |
| 6 | GPT-5.6 Sol | openai | 28.97 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5 |
| 7 | Inkling 2 Small | thinking-machines | 28.25 | model_id=inkling-2-small；open_weight=False；min_input_price=0.3 |
| 8 | GPT-5.5 Pro | openai | 27.57 | model_id=gpt-5.5-pro；open_weight=False |
| 9 | Claude Opus 4.8 | anthropic | 27.18 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5 |
| 10 | GPT-5.6 Terra | openai | 26.92 | model_id=gpt-5.6-terra；open_weight=False；min_input_price=2 |
| 11 | Hy4 preview | tencent | 26.87 | model_id=hy4-preview；open_weight=True |
| 12 | Claude Mythos Preview | anthropic | 26.3 | model_id=claude-mythos-preview；open_weight=False |
| 13 | Kimi K2.6 | moonshotai | 26.28 | model_id=kimi-k2.6；open_weight=True；min_input_price=0.75 |
| 14 | Claude Opus 4.6 | anthropic | 25.47 | model_id=claude-opus-4-6；open_weight=False；min_input_price=5 |
| 15 | Hy3 | tencent | 25.44 | model_id=hy3；open_weight=True；min_input_price=0.14 |
| 16 | Seed 2.1 Pro | bytedance | 25.12 | model_id=seed-2.1-pro；open_weight=False |
| 17 | Gemini 3.1 Pro | google | 24.56 | model_id=gemini-3.1-pro-preview；open_weight=False；min_input_price=2 |
| 18 | Seed 2.1 Turbo | bytedance | 24 | model_id=seed-2.1-turbo；open_weight=False |
| 19 | Claude Sonnet 5 | anthropic | 23.46 | model_id=claude-sonnet-5；open_weight=False；min_input_price=2 |
| 20 | Mistral Large 4 | mistral | 22.94 | model_id=mistral-large-4；open_weight=True；min_input_price=0.7 |
| 21 | Qwen3.8 Max | qwen | 22.45 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 22 | GPT-5.5 | openai | 22.41 | model_id=gpt-5.5；open_weight=False；min_input_price=5 |
| 23 | MiniMax M3 | minimax | 21.55 | model_id=minimax-m3；open_weight=True；min_input_price=0.28 |
| 24 | Kimi K2.5 | moonshotai | 21.43 | model_id=kimi-k2.5；open_weight=True |
| 25 | DeepSeek-V4-Pro-Max | deepseek | 19.91 | model_id=deepseek-v4-pro-max；open_weight=True；min_input_price=1.3 |
| 26 | GPT-5.6 Luna | openai | 19.42 | model_id=gpt-5.6-luna；open_weight=False；min_input_price=0.2 |
| 27 | GPT-5.4 | openai | 18.93 | model_id=gpt-5.4；open_weight=False；min_input_price=2.5 |
| 28 | Muse Spark 1.3 | meta | 18.82 | model_id=muse-spark-1.3；open_weight=False；min_input_price=0.1 |
| 29 | GLM-5.1 | zai-org | 18.59 | model_id=glm-5.1；open_weight=True；min_input_price=1.05 |
| 30 | Claude Opus 4.7 | anthropic | 18.45 | model_id=claude-opus-4-7；open_weight=False；min_input_price=5 |

---

### LLM Stats 综合榜 · 空间推理

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=spatial_reasoning，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-media。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-6 Astra | openai | 36.55 | model_id=gpt-6-astra；open_weight=False；min_input_price=10 |
| 2 | Qwen3.8 Max | qwen | 32.99 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 3 | Qwen3.8-Flash-Next | qwen | 31.69 | model_id=qwen3.8-flash-next；open_weight=True |
| 4 | Qwen3.8 Flash | qwen | 31.67 | model_id=qwen3.8-flash；open_weight=False；min_input_price=0.15 |
| 5 | Qwen3.7-Plus | qwen | 30.67 | model_id=qwen3.7-plus；open_weight=False |
| 6 | Seed 2.1 Pro | bytedance | 28.8 | model_id=seed-2.1-pro；open_weight=False |
| 7 | GPT-5.6 Sol | openai | 28.62 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5 |
| 8 | Claude Opus 4.8 | anthropic | 28.16 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5 |
| 9 | GPT-5.5 | openai | 28.15 | model_id=gpt-5.5；open_weight=False；min_input_price=5 |
| 10 | Gemini 4 Argon | google | 27.97 | model_id=gemini-4-argon；open_weight=False；min_input_price=2 |
| 11 | Qwen3.6-27B | qwen | 27.93 | model_id=qwen3.6-27b；open_weight=True；min_input_price=0.32 |
| 12 | Qwen3.6 Plus | qwen | 27.79 | model_id=qwen3.6-plus；open_weight=False；min_input_price=0.5 |
| 13 | Claude Opus 4.6 | anthropic | 27.04 | model_id=claude-opus-4-6；open_weight=False；min_input_price=5 |
| 14 | Gemini 4 Carbon | google | 26.95 | model_id=gemini-4-carbon；open_weight=False |
| 15 | Qwen3.5-122B-A10B | qwen | 26.48 | model_id=qwen3.5-122b-a10b；open_weight=True；min_input_price=0.29 |
| 16 | GPT-5.2 | openai | 26.37 | model_id=gpt-5.2-2025-12-11；open_weight=False；min_input_price=1.75 |
| 17 | Qwen3.5-27B | qwen | 26.11 | model_id=qwen3.5-27b；open_weight=True；min_input_price=0.26 |
| 18 | Seed 2.1 Turbo | bytedance | 26.08 | model_id=seed-2.1-turbo；open_weight=False |
| 19 | Seed 1.8 | bytedance | 25.86 | model_id=seed-1.8；open_weight=False；min_input_price=0.25 |
| 20 | Muse Spark | meta | 25.72 | model_id=muse-spark；open_weight=False |
| 21 | GPT-5.4 | openai | 25.52 | model_id=gpt-5.4；open_weight=False；min_input_price=2.5 |
| 22 | Qwen3.7 Max | qwen | 25.22 | model_id=qwen3.7-max；open_weight=False；min_input_price=1.25 |
| 23 | Gemini 3.1 Pro | google | 25.12 | model_id=gemini-3.1-pro-preview；open_weight=False；min_input_price=2 |
| 24 | Qwen3.8-27B | qwen | 24.66 | model_id=qwen3.8-27b；open_weight=True；min_input_price=0.4 |
| 25 | Qwen3.5-35B-A3B | qwen | 24.29 | model_id=qwen3.5-35b-a3b；open_weight=True；min_input_price=0.14 |
| 26 | GPT-5.2 Pro | openai | 23.94 | model_id=gpt-5.2-pro-2025-12-11；open_weight=False |
| 27 | Qwen3.6-35B-A3B | qwen | 23.67 | model_id=qwen3.6-35b-a3b；open_weight=True；min_input_price=0.1 |
| 28 | GPT-5.6 Terra | openai | 22.97 | model_id=gpt-5.6-terra；open_weight=False；min_input_price=2 |
| 29 | Gemini 3.5 Flash | google | 22.63 | model_id=gemini-3.5-flash；open_weight=False；min_input_price=1.5 |
| 30 | Qwen3 VL 235B A22B Thinking | qwen | 22.05 | model_id=qwen3-vl-235b-a22b-thinking；open_weight=True |

---

### LLM Stats 综合榜 · 视频理解

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=video，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-media。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Seed 2.1 Pro | bytedance | 34.29 | model_id=seed-2.1-pro；open_weight=False |
| 2 | Qwen3.5-122B-A10B | qwen | 30.63 | model_id=qwen3.5-122b-a10b；open_weight=True；min_input_price=0.29 |
| 3 | GLM-5.3-Flash | zai-org | 30.47 | model_id=glm-5.3-flash；open_weight=True；min_input_price=0.15 |
| 4 | Seed 2.1 Turbo | bytedance | 27.62 | model_id=seed-2.1-turbo；open_weight=False |
| 5 | Qwen3.6-27B | qwen | 26.72 | model_id=qwen3.6-27b；open_weight=True；min_input_price=0.32 |
| 6 | Seed 1.8 | bytedance | 26.27 | model_id=seed-1.8；open_weight=False；min_input_price=0.25 |
| 7 | Qwen3.5-27B | qwen | 26.03 | model_id=qwen3.5-27b；open_weight=True；min_input_price=0.26 |
| 8 | Qwen3.7-Plus | qwen | 25.26 | model_id=qwen3.7-plus；open_weight=False |
| 9 | Qwen3.8 Max | qwen | 24.44 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 10 | Qwen3.6-35B-A3B | qwen | 23.88 | model_id=qwen3.6-35b-a3b；open_weight=True；min_input_price=0.1 |
| 11 | Qwen3.5-35B-A3B | qwen | 22.88 | model_id=qwen3.5-35b-a3b；open_weight=True；min_input_price=0.14 |
| 12 | Qwen3.6 Plus | qwen | 21.89 | model_id=qwen3.6-plus；open_weight=False；min_input_price=0.5 |
| 13 | Kimi K2.5 | moonshotai | 21.82 | model_id=kimi-k2.5；open_weight=True |
| 14 | Qwen3 VL 235B A22B Instruct | qwen | 20.4 | model_id=qwen3-vl-235b-a22b-instruct；open_weight=True；min_input_price=0.2 |
| 15 | Qwen3 VL 32B Thinking | qwen | 18.5 | model_id=qwen3-vl-32b-thinking；open_weight=True |
| 16 | Qwen3 VL 30B A3B Instruct | qwen | 18.17 | model_id=qwen3-vl-30b-a3b-instruct；open_weight=True；min_input_price=0.15 |
| 17 | Qwen3 VL 235B A22B Thinking | qwen | 17.77 | model_id=qwen3-vl-235b-a22b-thinking；open_weight=True |
| 18 | GPT-5 | openai | 16.22 | model_id=gpt-5-2025-08-07；open_weight=False |
| 19 | Qwen2-VL-72B-Instruct | qwen | 16.11 | model_id=qwen2-vl-72b；open_weight=True |
| 20 | Qwen3 VL 30B A3B Thinking | qwen | 15.12 | model_id=qwen3-vl-30b-a3b-thinking；open_weight=True |
| 21 | Qwen3 VL 32B Instruct | qwen | 15.09 | model_id=qwen3-vl-32b-instruct；open_weight=True |
| 22 | Qwen2.5 VL 72B Instruct | qwen | 13.91 | model_id=qwen2.5-vl-72b；open_weight=True |
| 23 | Seed 2.0 Mini | bytedance | 12.76 | model_id=seed-2.0-mini；open_weight=False；min_input_price=0.1 |
| 24 | Qwen2.5-Omni-7B | qwen | 10.69 | model_id=qwen2.5-omni-7b；open_weight=True |
| 25 | MiMo-V2.5 | xiaomi | 9.8 | model_id=mimo-v2.5；open_weight=True；min_input_price=0.168 |
| 26 | Qwen2.5 VL 32B Instruct | qwen | 9.77 | model_id=qwen2.5-vl-32b；open_weight=True |
| 27 | Nova 2 Lite | amazon | 9.72 | model_id=nova-2-lite；open_weight=False；min_input_price=0.3 |
| 28 | Qwen3 VL 8B Thinking | qwen | 8.27 | model_id=qwen3-vl-8b-thinking；open_weight=True |
| 29 | Qwen3 VL 4B Thinking | qwen | 7.98 | model_id=qwen3-vl-4b-thinking；open_weight=True |
| 30 | Qwen2.5 VL 7B Instruct | qwen | 6.33 | model_id=qwen2.5-vl-7b；open_weight=True |

---

### LLM Stats 综合榜 · 生物学

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=biology，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 3.1 Pro | google | 41.51 | model_id=gemini-3.1-pro-preview；open_weight=False；min_input_price=2 |
| 2 | GPT-6 Astra | openai | 40.81 | model_id=gpt-6-astra；open_weight=False；min_input_price=10 |
| 3 | GPT-5.6 Sol | openai | 39.77 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5 |
| 4 | Claude Mythos Preview | anthropic | 39.74 | model_id=claude-mythos-preview；open_weight=False |
| 5 | Claude Opus 4.7 | anthropic | 38.24 | model_id=claude-opus-4-7；open_weight=False；min_input_price=5 |
| 6 | GPT-5.5 | openai | 37.81 | model_id=gpt-5.5；open_weight=False；min_input_price=5 |
| 7 | Claude Opus 4.8 | anthropic | 37.71 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5 |
| 8 | Qwen3.7 Max | qwen | 37.4 | model_id=qwen3.7-max；open_weight=False；min_input_price=1.25 |
| 9 | Kimi K3 | moonshotai | 37.27 | model_id=kimi-k3；open_weight=True；min_input_price=2.85 |
| 10 | GPT-5.2 Pro | openai | 36.75 | model_id=gpt-5.2-pro-2025-12-11；open_weight=False |
| 11 | Inkling 2 Small | thinking-machines | 36.38 | model_id=inkling-2-small；open_weight=False；min_input_price=0.3 |
| 12 | Grok 4.5 | xai | 36.25 | model_id=grok-4.5；open_weight=False；min_input_price=2 |
| 13 | GPT-5.6 Terra | openai | 35.91 | model_id=gpt-5.6-terra；open_weight=False；min_input_price=2 |
| 14 | Kimi K3.1 Pro | moonshotai | 35.64 | model_id=kimi-k3.1-pro；open_weight=True；min_input_price=2 |
| 15 | Muse Spark Open | meta | 35.54 | model_id=muse-spark-open；open_weight=True；min_input_price=1.25 |
| 16 | GPT-5.4 | openai | 35.45 | model_id=gpt-5.4；open_weight=False；min_input_price=2.5 |
| 17 | Mistral Large 4 | mistral | 35.42 | model_id=mistral-large-4；open_weight=True；min_input_price=0.7 |
| 18 | Kimi K2.6 | moonshotai | 35.32 | model_id=kimi-k2.6；open_weight=True；min_input_price=0.75 |
| 19 | Qwen3.8 Max | qwen | 35 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 20 | Qwen3.7-Plus | qwen | 34.75 | model_id=qwen3.7-plus；open_weight=False |
| 21 | GPT-5.2 | openai | 34.56 | model_id=gpt-5.2-2025-12-11；open_weight=False；min_input_price=1.75 |
| 22 | Beam 1.0 | reflection | 34.55 | model_id=beam-1.0-501b-a23b；open_weight=True；min_input_price=0.4 |
| 23 | GPT-5.6 Luna | openai | 34.3 | model_id=gpt-5.6-luna；open_weight=False；min_input_price=0.2 |
| 24 | Seed 2.1 Pro | bytedance | 34.16 | model_id=seed-2.1-pro；open_weight=False |
| 25 | Gemini 3 Pro | google | 34.06 | model_id=gemini-3-pro-preview；open_weight=False |
| 26 | Qwen3.8-Flash-Next | qwen | 33.84 | model_id=qwen3.8-flash-next；open_weight=True |
| 27 | Qwen3.8 Flash | qwen | 33.65 | model_id=qwen3.8-flash；open_weight=False；min_input_price=0.15 |
| 28 | Claude Opus 4.6 | anthropic | 33.44 | model_id=claude-opus-4-6；open_weight=False；min_input_price=5 |
| 29 | Claude Mythos 5.2 | anthropic | 33.27 | model_id=claude-mythos-5-2；open_weight=False；min_input_price=8 |
| 30 | GLM-5.2 | zai-org | 33.04 | model_id=glm-5.2；open_weight=True；min_input_price=0.75 |

---

### LLM Stats 综合榜 · 物理学

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=physics，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 3.1 Pro | google | 41.51 | model_id=gemini-3.1-pro-preview；open_weight=False；min_input_price=2 |
| 2 | Qwen3.7 Max | qwen | 41.33 | model_id=qwen3.7-max；open_weight=False；min_input_price=1.25 |
| 3 | GPT-6 Astra | openai | 40.81 | model_id=gpt-6-astra；open_weight=False；min_input_price=10 |
| 4 | GPT-5.6 Sol | openai | 39.77 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5 |
| 5 | Claude Mythos Preview | anthropic | 39.74 | model_id=claude-mythos-preview；open_weight=False |
| 6 | Gemini 3 Pro | google | 39.37 | model_id=gemini-3-pro-preview；open_weight=False |
| 7 | Qwen3.7-Plus | qwen | 38.34 | model_id=qwen3.7-plus；open_weight=False |
| 8 | Kimi K3.1 Pro | moonshotai | 38.32 | model_id=kimi-k3.1-pro；open_weight=True；min_input_price=2 |
| 9 | Claude Opus 4.7 | anthropic | 38.24 | model_id=claude-opus-4-7；open_weight=False；min_input_price=5 |
| 10 | GPT-5.5 | openai | 37.81 | model_id=gpt-5.5；open_weight=False；min_input_price=5 |
| 11 | Claude Opus 4.8 | anthropic | 37.71 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5 |
| 12 | Qwen3.6 Plus | qwen | 37.58 | model_id=qwen3.6-plus；open_weight=False；min_input_price=0.5 |
| 13 | Kimi K3 | moonshotai | 37.27 | model_id=kimi-k3；open_weight=True；min_input_price=2.85 |
| 14 | Seed 2.1 Pro | bytedance | 37.26 | model_id=seed-2.1-pro；open_weight=False |
| 15 | Gemini 3 Flash | google | 36.76 | model_id=gemini-3-flash-preview；open_weight=False；min_input_price=0.5 |
| 16 | GPT-5.2 Pro | openai | 36.75 | model_id=gpt-5.2-pro-2025-12-11；open_weight=False |
| 17 | Inkling 2 Small | thinking-machines | 36.38 | model_id=inkling-2-small；open_weight=False；min_input_price=0.3 |
| 18 | Grok 4.5 | xai | 36.25 | model_id=grok-4.5；open_weight=False；min_input_price=2 |
| 19 | GPT-5.6 Terra | openai | 35.91 | model_id=gpt-5.6-terra；open_weight=False；min_input_price=2 |
| 20 | Muse Spark Open | meta | 35.54 | model_id=muse-spark-open；open_weight=True；min_input_price=1.25 |
| 21 | GPT-5.4 | openai | 35.45 | model_id=gpt-5.4；open_weight=False；min_input_price=2.5 |
| 22 | Mistral Large 4 | mistral | 35.42 | model_id=mistral-large-4；open_weight=True；min_input_price=0.7 |
| 23 | Kimi K2.6 | moonshotai | 35.32 | model_id=kimi-k2.6；open_weight=True；min_input_price=0.75 |
| 24 | Qwen3.8 Max | qwen | 35 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 25 | Qwen3.5-397B-A17B | qwen | 34.97 | model_id=qwen3.5-397b-a17b；open_weight=True；min_input_price=0.45 |
| 26 | GPT-5.2 | openai | 34.56 | model_id=gpt-5.2-2025-12-11；open_weight=False；min_input_price=1.75 |
| 27 | Beam 1.0 | reflection | 34.55 | model_id=beam-1.0-501b-a23b；open_weight=True；min_input_price=0.4 |
| 28 | Hy4 preview | tencent | 34.48 | model_id=hy4-preview；open_weight=True |
| 29 | GPT-5.6 Luna | openai | 34.3 | model_id=gpt-5.6-luna；open_weight=False；min_input_price=0.2 |
| 30 | Seed 2.1 Turbo | bytedance | 34.04 | model_id=seed-2.1-turbo；open_weight=False |

---

### LLM Stats 综合榜 · 结构化输出

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=structured_output，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | LFM3-1.7B | liquid | 34.35 | model_id=lfm3-1.7b；open_weight=True |
| 2 | Qwen3.6 Plus | qwen | 33.17 | model_id=qwen3.6-plus；open_weight=False；min_input_price=0.5 |
| 3 | Qwen3.7-Plus | qwen | 32.41 | model_id=qwen3.7-plus；open_weight=False |
| 4 | Qwen3.5-397B-A17B | qwen | 28.71 | model_id=qwen3.5-397b-a17b；open_weight=True；min_input_price=0.45 |
| 5 | MiniMax M3 | minimax | 28.7 | model_id=minimax-m3；open_weight=True；min_input_price=0.28 |
| 6 | Qwen3.5-122B-A10B | qwen | 27.78 | model_id=qwen3.5-122b-a10b；open_weight=True；min_input_price=0.29 |
| 7 | Beam 1.0 | reflection | 27.65 | model_id=beam-1.0-501b-a23b；open_weight=True；min_input_price=0.4 |
| 8 | Qwen3.7 Max | qwen | 26.76 | model_id=qwen3.7-max；open_weight=False；min_input_price=1.25 |
| 9 | Qwen3.5-27B | qwen | 26.45 | model_id=qwen3.5-27b；open_weight=True；min_input_price=0.26 |
| 10 | Qwen3.8 Max | qwen | 26.23 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 11 | Qwen3.6-35B-A3B | qwen | 25.99 | model_id=qwen3.6-35b-a3b；open_weight=True；min_input_price=0.1 |
| 12 | Qwen3 Max Thinking | qwen | 25.94 | model_id=qwen3-max-thinking；open_weight=False；min_input_price=1.2 |
| 13 | Ling 3.0 Flash | inclusionai | 24.51 | model_id=ling-3.0-flash；open_weight=False；min_input_price=0.06 |
| 14 | Qwen3.5-35B-A3B | qwen | 24.46 | model_id=qwen3.5-35b-a3b；open_weight=True；min_input_price=0.14 |
| 15 | Claude 3.7 Sonnet | anthropic | 24.44 | model_id=claude-3-7-sonnet-20250219；open_weight=False |
| 16 | Qwen3 VL 235B A22B Thinking | qwen | 24.36 | model_id=qwen3-vl-235b-a22b-thinking；open_weight=True |
| 17 | Qwen3-235B-A22B-Thinking-2507 | qwen | 24.36 | model_id=qwen3-235b-a22b-thinking-2507；open_weight=True |
| 18 | Qwen3.8-27B | qwen | 24.02 | model_id=qwen3.8-27b；open_weight=True；min_input_price=0.4 |
| 19 | GLM-4.5 | zai-org | 23.71 | model_id=glm-4.5；open_weight=True |
| 20 | MAI-Thinking-1 | microsoft | 23.54 | model_id=mai-thinking-1；open_weight=False |
| 21 | Qwen3-Next-80B-A3B-Thinking | qwen | 23.27 | model_id=qwen3-next-80b-a3b-thinking；open_weight=True |
| 22 | Nova Pro | amazon | 23.17 | model_id=nova-pro；open_weight=False |
| 23 | Llama 3.3 70B Instruct | meta | 23.09 | model_id=llama-3.3-70b-instruct；open_weight=True；min_input_price=0.1 |
| 24 | Qwen3 VL 32B Thinking | qwen | 22.45 | model_id=qwen3-vl-32b-thinking；open_weight=True |
| 25 | o3-mini | openai | 22.43 | model_id=o3-mini；open_weight=False |
| 26 | Nemotron 3 Ultra (550B A55B) | nvidia | 22.25 | model_id=nemotron-3-ultra-550b-a55b；open_weight=True；min_input_price=0.5 |
| 27 | GLM-4.5-Air | zai-org | 22.16 | model_id=glm-4.5-air；open_weight=True |
| 28 | Kimi K2.5 | moonshotai | 22.01 | model_id=kimi-k2.5；open_weight=True |
| 29 | Qwen3.5-9B | qwen | 21.84 | model_id=qwen3.5-9b；open_weight=True；min_input_price=0.1 |
| 30 | Qwen3 VL 235B A22B Instruct | qwen | 21.67 | model_id=qwen3-vl-235b-a22b-instruct；open_weight=True；min_input_price=0.2 |

---

### LLM Stats 综合榜 · 创造力

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=creativity，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-text。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3-235B-A22B-Thinking-2507 | qwen | 27.75 | model_id=qwen3-235b-a22b-thinking-2507；open_weight=True |
| 2 | Qwen3 235B A22B | qwen | 26.07 | model_id=qwen3-235b-a22b；open_weight=True |
| 3 | Qwen3-235B-A22B-Instruct-2507 | qwen | 24.67 | model_id=qwen3-235b-a22b-instruct-2507；open_weight=True；min_input_price=0.09 |
| 4 | Qwen3 32B | qwen | 24.48 | model_id=qwen3-32b；open_weight=True；min_input_price=0.08 |
| 5 | MiMo-V2-Flash | xiaomi | 24.22 | model_id=mimo-v2-flash；open_weight=True |
| 6 | Qwen3 VL 235B A22B Instruct | qwen | 23.98 | model_id=qwen3-vl-235b-a22b-instruct；open_weight=True；min_input_price=0.2 |
| 7 | Qwen3-Next-80B-A3B-Instruct | qwen | 23.62 | model_id=qwen3-next-80b-a3b-instruct；open_weight=True；min_input_price=0.09 |
| 8 | Qwen2.5 72B Instruct | qwen | 23.58 | model_id=qwen-2.5-72b-instruct；open_weight=True；min_input_price=0.36 |
| 9 | Llama-3.3 Nemotron Super 49B v1 | nvidia | 23.32 | model_id=llama-3.3-nemotron-super-49b-v1；open_weight=True |
| 10 | Hermes 3 70B | nous-research | 23.27 | model_id=hermes-3-70b；open_weight=True；min_input_price=0.7 |
| 11 | Qwen3 30B A3B | qwen | 21.73 | model_id=qwen3-30b-a3b；open_weight=True；min_input_price=0.1 |
| 12 | Hermes 3 405B | nous-research | 21.61 | model_id=hermes-3-405b；open_weight=True；min_input_price=1 |
| 13 | Qwen3 VL 235B A22B Thinking | qwen | 21.46 | model_id=qwen3-vl-235b-a22b-thinking；open_weight=True |
| 14 | DeepSeek-V2.5 | deepseek | 19.6 | model_id=deepseek-v2.5；open_weight=True |
| 15 | Grok-4.1 Thinking | xai | 18.88 | model_id=grok-4.1-thinking-2025-11-17；open_weight=False |
| 16 | Mistral Small 3 24B Instruct | mistral | 18.14 | model_id=mistral-small-24b-instruct-2501；open_weight=True；min_input_price=0.05 |
| 17 | Qwen3 14B | qwen | 17.9 | model_id=qwen3-14b；open_weight=True；min_input_price=0.12 |
| 18 | Phi 4 Reasoning Plus | microsoft | 17.48 | model_id=phi-4-reasoning-plus；open_weight=True |
| 19 | Nemotron 3 Super (120B A12B) | nvidia | 16.89 | model_id=nemotron-3-super-120b-a12b；open_weight=True；min_input_price=0.085 |
| 20 | Qwen3 VL 32B Instruct | qwen | 16.73 | model_id=qwen3-vl-32b-instruct；open_weight=True |
| 21 | Qwen3 VL 32B Thinking | qwen | 16.7 | model_id=qwen3-vl-32b-thinking；open_weight=True |
| 22 | Qwen2.5 7B Instruct | qwen | 16.15 | model_id=qwen-2.5-7b-instruct；open_weight=True |
| 23 | Sarvam-105B | sarvamai | 15.7 | model_id=sarvam-105b；open_weight=True |
| 24 | Phi 4 | microsoft | 15.6 | model_id=phi-4；open_weight=True；min_input_price=0.07 |
| 25 | Granite 3.3 8B Instruct | ibm | 15.2 | model_id=granite-3.3-8b-instruct；open_weight=True |
| 26 | Granite 3.3 8B Base | ibm | 15.17 | model_id=granite-3.3-8b-base；open_weight=True |
| 27 | Grok-4.1 | xai | 15.04 | model_id=grok-4.1-2025-11-17；open_weight=False |
| 28 | Phi 4 Reasoning | microsoft | 14.69 | model_id=phi-4-reasoning；open_weight=True |
| 29 | IBM Granite 4.2 30B | ibm | 14.54 | model_id=granite-4.2-30b；open_weight=True；min_input_price=0.16 |
| 30 | Ministral 8B Instruct | mistral | 14.15 | model_id=ministral-8b-instruct-2410；open_weight=True |

---

### LLM Stats 综合榜 · 经济学

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=economics，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.7 Max | qwen | 28.47 | model_id=qwen3.7-max；open_weight=False；min_input_price=1.25 |
| 2 | Qwen3.6 Plus | qwen | 27.02 | model_id=qwen3.6-plus；open_weight=False；min_input_price=0.5 |
| 3 | Qwen3.7-Plus | qwen | 25.69 | model_id=qwen3.7-plus；open_weight=False |
| 4 | Seed 2.1 Pro | bytedance | 24.54 | model_id=seed-2.1-pro；open_weight=False |
| 5 | Qwen3.5-397B-A17B | qwen | 23.5 | model_id=qwen3.5-397b-a17b；open_weight=True；min_input_price=0.45 |
| 6 | Seed 2.1 Turbo | bytedance | 22.55 | model_id=seed-2.1-turbo；open_weight=False |
| 7 | Qwen3 Max Thinking | qwen | 21.66 | model_id=qwen3-max-thinking；open_weight=False；min_input_price=1.2 |
| 8 | Qwen3.5-122B-A10B | qwen | 20.81 | model_id=qwen3.5-122b-a10b；open_weight=True；min_input_price=0.29 |
| 9 | Qwen3.6-27B | qwen | 20 | model_id=qwen3.6-27b；open_weight=True；min_input_price=0.32 |
| 10 | Qwen3.5-27B | qwen | 19.22 | model_id=qwen3.5-27b；open_weight=True；min_input_price=0.26 |
| 11 | Qwen3 Max | qwen | 18.46 | model_id=qwen3-max；open_weight=False；min_input_price=1.2 |
| 12 | Qwen3-235B-A22B-Thinking-2507 | qwen | 17.72 | model_id=qwen3-235b-a22b-thinking-2507；open_weight=True |
| 13 | Seed 1.8 | bytedance | 17 | model_id=seed-1.8；open_weight=False；min_input_price=0.25 |
| 14 | Nova Pro | amazon | 16.53 | model_id=nova-pro；open_weight=False |
| 15 | Qwen3.6-35B-A3B | qwen | 16.28 | model_id=qwen3.6-35b-a3b；open_weight=True；min_input_price=0.1 |
| 16 | Qwen3 VL 235B A22B Thinking | qwen | 15.57 | model_id=qwen3-vl-235b-a22b-thinking；open_weight=True |
| 17 | Qwen3.5-35B-A3B | qwen | 14.86 | model_id=qwen3.5-35b-a3b；open_weight=True；min_input_price=0.14 |
| 18 | Qwen3-235B-A22B-Instruct-2507 | qwen | 14.16 | model_id=qwen3-235b-a22b-instruct-2507；open_weight=True；min_input_price=0.09 |
| 19 | Seed 2.0 Mini | bytedance | 13.46 | model_id=seed-2.0-mini；open_weight=False；min_input_price=0.1 |
| 20 | Qwen3-Next-80B-A3B-Thinking | qwen | 12.76 | model_id=qwen3-next-80b-a3b-thinking；open_weight=True |
| 21 | Qwen3 VL 235B A22B Instruct | qwen | 12.06 | model_id=qwen3-vl-235b-a22b-instruct；open_weight=True；min_input_price=0.2 |
| 22 | Qwen3 VL 32B Thinking | qwen | 11.35 | model_id=qwen3-vl-32b-thinking；open_weight=True |
| 23 | Qwen3-Next-80B-A3B-Instruct | qwen | 10.64 | model_id=qwen3-next-80b-a3b-instruct；open_weight=True；min_input_price=0.09 |
| 24 | Qwen3.5-9B | qwen | 9.91 | model_id=qwen3.5-9b；open_weight=True；min_input_price=0.1 |
| 25 | Nova Lite | amazon | 9.37 | model_id=nova-lite；open_weight=False |
| 26 | Kimi K2-Instruct-0905 | moonshotai | 9.23 | model_id=kimi-k2-instruct-0905；open_weight=True |
| 27 | Kimi K2 Instruct | moonshotai | 9.17 | model_id=kimi-k2-instruct；open_weight=True |
| 28 | Qwen3 VL 30B A3B Thinking | qwen | 8.46 | model_id=qwen3-vl-30b-a3b-thinking；open_weight=True |
| 29 | Qwen3 VL 32B Instruct | qwen | 7.66 | model_id=qwen3-vl-32b-instruct；open_weight=True |
| 30 | Qwen3 VL 30B A3B Instruct | qwen | 6.84 | model_id=qwen3-vl-30b-a3b-instruct；open_weight=True；min_input_price=0.15 |

---

### LLM Stats 综合榜 · 图像转文字（OCR/VQA）

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=image_to_text，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-media。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.7-Plus | qwen | 31.58 | model_id=qwen3.7-plus；open_weight=False |
| 2 | Kimi K2.5 | moonshotai | 28.44 | model_id=kimi-k2.5；open_weight=True |
| 3 | Seed 1.8 | bytedance | 28.42 | model_id=seed-1.8；open_weight=False；min_input_price=0.25 |
| 4 | Qwen3 VL 235B A22B Instruct | qwen | 27.99 | model_id=qwen3-vl-235b-a22b-instruct；open_weight=True；min_input_price=0.2 |
| 5 | Qwen3.5-122B-A10B | qwen | 27.17 | model_id=qwen3.5-122b-a10b；open_weight=True；min_input_price=0.29 |
| 6 | Seed 2.1 Pro | bytedance | 26.91 | model_id=seed-2.1-pro；open_weight=False |
| 7 | Qwen3 VL 32B Thinking | qwen | 26.58 | model_id=qwen3-vl-32b-thinking；open_weight=True |
| 8 | Qwen3 VL 235B A22B Thinking | qwen | 26.32 | model_id=qwen3-vl-235b-a22b-thinking；open_weight=True |
| 9 | GLM-5V-Turbo | zai-org | 25.62 | model_id=glm-5v-turbo；open_weight=False |
| 10 | Qwen3 VL 8B Instruct | qwen | 25.24 | model_id=qwen3-vl-8b-instruct；open_weight=True |
| 11 | Qwen3 VL 32B Instruct | qwen | 24.97 | model_id=qwen3-vl-32b-instruct；open_weight=True |
| 12 | Qwen2.5 VL 7B Instruct | qwen | 23.79 | model_id=qwen2.5-vl-7b；open_weight=True |
| 13 | LFM3-VL-2B | liquid | 23.78 | model_id=lfm3-vl-2b；open_weight=True |
| 14 | Seed 2.1 Turbo | bytedance | 23.51 | model_id=seed-2.1-turbo；open_weight=False |
| 15 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 23.49 | model_id=nemotron-3.5-super-vl-120b-a12b；open_weight=True；min_input_price=0.2 |
| 16 | Muse Spark Open | meta | 23.4 | model_id=muse-spark-open；open_weight=True；min_input_price=1.25 |
| 17 | Nova 2 Pro | amazon | 22.95 | model_id=nova-2-pro；open_weight=False |
| 18 | Muse Spark | meta | 22.44 | model_id=muse-spark；open_weight=False |
| 19 | Qwen2-VL-72B-Instruct | qwen | 22.34 | model_id=qwen2-vl-72b；open_weight=True |
| 20 | Qwen2.5 VL 72B Instruct | qwen | 22.12 | model_id=qwen2.5-vl-72b；open_weight=True |
| 21 | Qwen3.5-35B-A3B | qwen | 21.92 | model_id=qwen3.5-35b-a3b；open_weight=True；min_input_price=0.14 |
| 22 | Seed 2.0 Mini | bytedance | 21.6 | model_id=seed-2.0-mini；open_weight=False；min_input_price=0.1 |
| 23 | Qwen3.5-27B | qwen | 21.2 | model_id=qwen3.5-27b；open_weight=True；min_input_price=0.26 |
| 24 | Qwen3 VL 30B A3B Instruct | qwen | 21.16 | model_id=qwen3-vl-30b-a3b-instruct；open_weight=True；min_input_price=0.15 |
| 25 | Qwen2.5-Omni-7B | qwen | 20.78 | model_id=qwen2.5-omni-7b；open_weight=True |
| 26 | Claude 3.5 Sonnet | anthropic | 20.62 | model_id=claude-3-5-sonnet-20241022；open_weight=False |
| 27 | Qwen3.6-27B | qwen | 19.93 | model_id=qwen3.6-27b；open_weight=True；min_input_price=0.32 |
| 28 | Qwen3 VL 4B Instruct | qwen | 19.57 | model_id=qwen3-vl-4b-instruct；open_weight=True |
| 29 | Mistral Small 3.2 24B Instruct | mistral | 19.52 | model_id=mistral-small-3.2-24b-instruct-2506；open_weight=True；min_input_price=0.075 |
| 30 | Qwen3 VL 8B Thinking | qwen | 18.99 | model_id=qwen3-vl-8b-thinking；open_weight=True |

---

### LLM Stats 综合榜 · 视觉定位

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=grounding，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-media。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-6 Astra | openai | 26.47 | model_id=gpt-6-astra；open_weight=False；min_input_price=10 |
| 2 | Claude Opus 4.8 | anthropic | 24.9 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5 |
| 3 | GPT-5.2 | openai | 23.46 | model_id=gpt-5.2-2025-12-11；open_weight=False；min_input_price=1.75 |
| 4 | Qwen3.6-27B | qwen | 22.38 | model_id=qwen3.6-27b；open_weight=True；min_input_price=0.32 |
| 5 | Qwen3.8 Max | qwen | 22.19 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 6 | Gemini 2.5 Pro Preview 06-05 | google | 22.16 | model_id=gemini-2.5-pro-preview-06-05；open_weight=False |
| 7 | Muse Spark | meta | 21.05 | model_id=muse-spark；open_weight=False |
| 8 | Qwen3 VL 235B A22B Thinking | qwen | 20.68 | model_id=qwen3-vl-235b-a22b-thinking；open_weight=True |
| 9 | Qwen3.6 Plus | qwen | 20.64 | model_id=qwen3.6-plus；open_weight=False；min_input_price=0.5 |
| 10 | Seed 1.8 | bytedance | 20.48 | model_id=seed-1.8；open_weight=False；min_input_price=0.25 |
| 11 | Gemini 2.5 Flash | google | 20.29 | model_id=gemini-2.5-flash；open_weight=False；min_input_price=0.3 |
| 12 | Qwen3.5-122B-A10B | qwen | 20.05 | model_id=qwen3.5-122b-a10b；open_weight=True；min_input_price=0.29 |
| 13 | Qwen3.7-Plus | qwen | 19.99 | model_id=qwen3.7-plus；open_weight=False |
| 14 | Muse Glimmer-30B | meta | 18.99 | model_id=muse-glimmer-30b；open_weight=True；min_input_price=0.3 |
| 15 | Gemini 2.5 Flash-Lite | google | 18.55 | model_id=gemini-2.5-flash-lite；open_weight=True |
| 16 | Gemini 3 Pro | google | 18.5 | model_id=gemini-3-pro-preview；open_weight=False |
| 17 | Qwen3.5-27B | qwen | 18.28 | model_id=qwen3.5-27b；open_weight=True；min_input_price=0.26 |
| 18 | Gemini 2.0 Flash-Lite | google | 17.01 | model_id=gemini-2.0-flash-lite；open_weight=False |
| 19 | Gemini 2.0 Flash | google | 16.99 | model_id=gemini-2.0-flash；open_weight=False |
| 20 | Qwen3 VL 32B Instruct | qwen | 15.96 | model_id=qwen3-vl-32b-instruct；open_weight=True |
| 21 | Qwen3.6-35B-A3B | qwen | 15.95 | model_id=qwen3.6-35b-a3b；open_weight=True；min_input_price=0.1 |
| 22 | Qwen3 VL 235B A22B Instruct | qwen | 15.69 | model_id=qwen3-vl-235b-a22b-instruct；open_weight=True；min_input_price=0.2 |
| 23 | Gemma 3 12B | google | 15.56 | model_id=gemma-3-12b-it；open_weight=True；min_input_price=0.05 |
| 24 | Gemini 3 Flash | google | 14.97 | model_id=gemini-3-flash-preview；open_weight=False；min_input_price=0.5 |
| 25 | Qwen3.5-35B-A3B | qwen | 14.17 | model_id=qwen3.5-35b-a3b；open_weight=True；min_input_price=0.14 |
| 26 | Gemma 3 27B | google | 14.16 | model_id=gemma-3-27b-it；open_weight=True；min_input_price=0.08 |
| 27 | Qwen3 VL 30B A3B Instruct | qwen | 13.86 | model_id=qwen3-vl-30b-a3b-instruct；open_weight=True；min_input_price=0.15 |
| 28 | Qwen3 VL 32B Thinking | qwen | 13.81 | model_id=qwen3-vl-32b-thinking；open_weight=True |
| 29 | Qwen3 VL 30B A3B Thinking | qwen | 12.46 | model_id=qwen3-vl-30b-a3b-thinking；open_weight=True |
| 30 | Qwen3 VL 4B Instruct | qwen | 11.64 | model_id=qwen3-vl-4b-instruct；open_weight=True |

---

### LLM Stats 综合榜 · 前端开发

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=frontend_development，方法=trueskill，经 MCP 获取）。原始返回 30 条，按模型名去重后 30 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 code-bench。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5 | anthropic | 36.37 | model_id=claude-fable-5；open_weight=False；min_input_price=10 |
| 2 | Claude Mythos Preview | anthropic | 35.16 | model_id=claude-mythos-preview；open_weight=False |
| 3 | Ember-1 | fireworks | 34.11 | model_id=ember-1；open_weight=False；min_input_price=3 |
| 4 | Claude Opus 4.8 | anthropic | 33.2 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5 |
| 5 | Claude Opus 4.7 | anthropic | 32.4 | model_id=claude-opus-4-7；open_weight=False；min_input_price=5 |
| 6 | Claude Sonnet 5 | anthropic | 31.68 | model_id=claude-sonnet-5；open_weight=False；min_input_price=2 |
| 7 | Inkling 2 Small | thinking-machines | 31 | model_id=inkling-2-small；open_weight=False；min_input_price=0.3 |
| 8 | Beam 1.0 | reflection | 30.36 | model_id=beam-1.0-501b-a23b；open_weight=True；min_input_price=0.4 |
| 9 | Claude Opus 4.5 | anthropic | 29.76 | model_id=claude-opus-4-5-20251101；open_weight=False |
| 10 | Claude Opus 4.6 | anthropic | 29.18 | model_id=claude-opus-4-6；open_weight=False；min_input_price=5 |
| 11 | Gemini 3.1 Pro | google | 28.73 | model_id=gemini-3.1-pro-preview；open_weight=False；min_input_price=2 |
| 12 | DeepSeek-V4-Pro-Max | deepseek | 28.62 | model_id=deepseek-v4-pro-max；open_weight=True；min_input_price=1.3 |
| 13 | MiniMax M3 | minimax | 28.2 | model_id=minimax-m3；open_weight=True；min_input_price=0.28 |
| 14 | Qwen3.7 Max | qwen | 27.69 | model_id=qwen3.7-max；open_weight=False；min_input_price=1.25 |
| 15 | MiniMax M2.5 | minimax | 27.45 | model_id=minimax-m2.5；open_weight=True；min_input_price=0.3 |
| 16 | Kimi K2.6 | moonshotai | 27.32 | model_id=kimi-k2.6；open_weight=True；min_input_price=0.75 |
| 17 | Inkling-Small | thinking-machines | 27.19 | model_id=inkling-small；open_weight=True；min_input_price=0.3 |
| 18 | GPT-5.2 | openai | 26.97 | model_id=gpt-5.2-2025-12-11；open_weight=False；min_input_price=1.75 |
| 19 | Claude Sonnet 4.6 | anthropic | 26.51 | model_id=claude-sonnet-4-6；open_weight=False；min_input_price=3 |
| 20 | DeepSeek-V4-Flash-Max | deepseek | 26.05 | model_id=deepseek-v4-flash-max；open_weight=True；min_input_price=0.09 |
| 21 | MiMo-V2.5-Pro | xiaomi | 25.59 | model_id=mimo-v2.5-pro；open_weight=True；min_input_price=0.435 |
| 22 | Qwen3.6 Plus | qwen | 25.14 | model_id=qwen3.6-plus；open_weight=False；min_input_price=0.5 |
| 23 | DeepSeek-V4-Flash-0423 | deepseek | 24.69 | model_id=deepseek-v4-flash-0423；open_weight=True；min_input_price=0.09 |
| 24 | MiMo-V2-Pro | xiaomi | 24.58 | model_id=mimo-v2-pro；open_weight=False |
| 25 | Hy3 | tencent | 24.42 | model_id=hy3；open_weight=True；min_input_price=0.14 |
| 26 | Gemini 3 Flash | google | 24.25 | model_id=gemini-3-flash-preview；open_weight=False；min_input_price=0.5 |
| 27 | GLM-5 | zai-org | 24.15 | model_id=glm-5；open_weight=True；min_input_price=1 |
| 28 | Qwen3.7-Plus | qwen | 23.72 | model_id=qwen3.7-plus；open_weight=False |
| 29 | Mistral Medium 3.5 | mistral | 23.47 | model_id=mistral-medium-3-5；open_weight=True；min_input_price=1.5 |
| 30 | Inkling | thinking-machines | 23.3 | model_id=inkling；open_weight=True；min_input_price=0.95 |

---

### LLM Stats 基准榜 · SWE-Bench Verified

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=swe-bench-verified，全站 372 条，本次取回 200 条，按模型名去重后 66 个模型，本表取前 30）。与 HF 官方榜 official_swe-bench-swe-bench-verified 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5 | anthropic | 95 | model_id=claude-fable-5；raw_score=0.95；max_score=1.0 |
| 2 | Claude Mythos Preview | anthropic | 93.9 | model_id=claude-mythos-preview；raw_score=0.939；max_score=1.0 |
| 3 | Ember-1 | fireworks | 92.2 | model_id=ember-1；raw_score=0.922；max_score=1.0 |
| 4 | Claude Opus 4.8 | anthropic | 88.6 | model_id=claude-opus-4-8；raw_score=0.886；max_score=1.0 |
| 5 | Claude Opus 4.7 | anthropic | 87.6 | model_id=claude-opus-4-7；raw_score=0.876；max_score=1.0 |
| 6 | Claude Sonnet 5 | anthropic | 85.2 | model_id=claude-sonnet-5；raw_score=0.852；max_score=1.0 |
| 7 | Inkling 2 Small | thinking-machines | 82.2 | model_id=inkling-2-small；raw_score=0.822；max_score=1.0 |
| 8 | Beam 1.0 | reflection | 81.6 | model_id=beam-1.0-501b-a23b；raw_score=0.816；max_score=1.0 |
| 9 | Claude Opus 4.5 | anthropic | 80.9 | model_id=claude-opus-4-5-20251101；raw_score=0.809；max_score=1.0 |
| 10 | Claude Opus 4.6 | anthropic | 80.8 | model_id=claude-opus-4-6；raw_score=0.808；max_score=1.0 |
| 11 | Gemini 3.1 Pro | google | 80.6 | model_id=gemini-3.1-pro-preview；raw_score=0.806；max_score=1.0 |
| 12 | DeepSeek-V4-Pro-Max | deepseek | 80.6 | model_id=deepseek-v4-pro-max；raw_score=0.806；max_score=1.0 |
| 13 | MiniMax M3 | minimax | 80.5 | model_id=minimax-m3；raw_score=0.805；max_score=1.0 |
| 14 | Qwen3.7 Max | qwen | 80.4 | model_id=qwen3.7-max；raw_score=0.804；max_score=1.0 |
| 15 | Inkling-Small | thinking-machines | 80.2 | model_id=inkling-small；raw_score=0.802；max_score=1.0 |
| 16 | Kimi K2.6 | moonshotai | 80.2 | model_id=kimi-k2.6；raw_score=0.802；max_score=1.0 |
| 17 | MiniMax M2.5 | minimax | 80.2 | model_id=minimax-m2.5；raw_score=0.802；max_score=1.0 |
| 18 | GPT-5.2 | openai | 80 | model_id=gpt-5.2-2025-12-11；raw_score=0.8；max_score=1.0 |
| 19 | Claude Sonnet 4.6 | anthropic | 79.6 | model_id=claude-sonnet-4-6；raw_score=0.796；max_score=1.0 |
| 20 | DeepSeek-V4-Flash-Max | deepseek | 79 | model_id=deepseek-v4-flash-max；raw_score=0.79；max_score=1.0 |
| 21 | MiMo-V2.5-Pro | xiaomi | 78.9 | model_id=mimo-v2.5-pro；raw_score=0.789；max_score=1.0 |
| 22 | Qwen3.6 Plus | qwen | 78.8 | model_id=qwen3.6-plus；raw_score=0.788；max_score=1.0 |
| 23 | DeepSeek-V4-Flash-0423 | deepseek | 78.6 | model_id=deepseek-v4-flash-0423；raw_score=0.786；max_score=1.0 |
| 24 | Hy3 | tencent | 78 | model_id=hy3；raw_score=0.78；max_score=1.0 |
| 25 | MiMo-V2-Pro | xiaomi | 78 | model_id=mimo-v2-pro；raw_score=0.78；max_score=1.0 |
| 26 | Gemini 3 Flash | google | 78 | model_id=gemini-3-flash-preview；raw_score=0.78；max_score=1.0 |
| 27 | GLM-5 | zai-org | 77.8 | model_id=glm-5；raw_score=0.778；max_score=1.0 |
| 28 | Qwen3.7-Plus | qwen | 77.7 | model_id=qwen3.7-plus；raw_score=0.777；max_score=1.0 |
| 29 | Inkling | thinking-machines | 77.6 | model_id=inkling；raw_score=0.776；max_score=1.0 |
| 30 | Mistral Medium 3.5 | mistral | 77.6 | model_id=mistral-medium-3-5；raw_score=0.776；max_score=1.0 |

---

### LLM Stats 基准榜 · SWE-Bench Pro

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=swe-bench-pro，全站 192 条，本次取回 192 条，按模型名去重后 64 个模型，本表取前 30）。与 HF 官方榜 scaleai-swe-bench-pro 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.2 | anthropic | 93 | model_id=claude-fable-5-2；raw_score=0.93；max_score=1.0 |
| 2 | Claude Opus 5.5 | anthropic | 89.9 | model_id=claude-opus-5-5；raw_score=0.899；max_score=1.0 |
| 3 | Claude Sonnet 5.5 | anthropic | 81.3 | model_id=claude-sonnet-5-5；raw_score=0.813；max_score=1.0 |
| 4 | Claude Fable 5 | anthropic | 80 | model_id=claude-fable-5；raw_score=0.8；max_score=1.0 |
| 5 | Claude Mythos Preview | anthropic | 77.8 | model_id=claude-mythos-preview；raw_score=0.778；max_score=1.0 |
| 6 | Claude Opus 4.8 | anthropic | 69.2 | model_id=claude-opus-4-8；raw_score=0.692；max_score=1.0 |
| 7 | Qwen3.8 Max | qwen | 67.7 | model_id=qwen3.8-max；raw_score=0.677；max_score=1.0 |
| 8 | Beam 1.0 | reflection | 66.1 | model_id=beam-1.0-501b-a23b；raw_score=0.661；max_score=1.0 |
| 9 | Hy4 preview | tencent | 65.7 | model_id=hy4-preview；raw_score=0.657；max_score=1.0 |
| 10 | Claude Haiku 5.5 | anthropic | 64.8 | model_id=claude-haiku-5-5；raw_score=0.648；max_score=1.0 |
| 11 | Grok 4.5 | xai | 64.7 | model_id=grok-4.5；raw_score=0.647；max_score=1.0 |
| 12 | GPT-5.6 Sol | openai | 64.6 | model_id=gpt-5.6-sol；raw_score=0.646；max_score=1.0 |
| 13 | Claude Opus 4.7 | anthropic | 64.3 | model_id=claude-opus-4-7；raw_score=0.643；max_score=1.0 |
| 14 | GPT-5.6 Terra | openai | 63.4 | model_id=gpt-5.6-terra；raw_score=0.634；max_score=1.0 |
| 15 | Claude Sonnet 5 | anthropic | 63.2 | model_id=claude-sonnet-5；raw_score=0.632；max_score=1.0 |
| 16 | GPT-5.6 Luna | openai | 62.7 | model_id=gpt-5.6-luna；raw_score=0.627；max_score=1.0 |
| 17 | Qwen3.8 Flash | qwen | 62.5 | model_id=qwen3.8-flash；raw_score=0.625；max_score=1.0 |
| 18 | Qwen3.8-Flash-Next | qwen | 62.5 | model_id=qwen3.8-flash-next；raw_score=0.625；max_score=1.0 |
| 19 | GLM-5.2 | zai-org | 62.1 | model_id=glm-5.2；raw_score=0.621；max_score=1.0 |
| 20 | Qwen3.8-27B | qwen | 61.7 | model_id=qwen3.8-27b；raw_score=0.617；max_score=1.0 |
| 21 | Muse Spark 1.1 | meta | 61.5 | model_id=muse-spark-1.1；raw_score=0.615；max_score=1.0 |
| 22 | Qwen3.7 Max | qwen | 60.6 | model_id=qwen3.7-max；raw_score=0.606；max_score=1.0 |
| 23 | Laguna S 2.1 | poolside | 59.4 | model_id=laguna-s-2.1；raw_score=0.594；max_score=1.0 |
| 24 | MiniMax M3 | minimax | 59 | model_id=minimax-m3；raw_score=0.59；max_score=1.0 |
| 25 | Gemini 3.6 Flash | google | 58.7 | model_id=gemini-3.6-flash；raw_score=0.587；max_score=1.0 |
| 26 | GPT-5.5 | openai | 58.6 | model_id=gpt-5.5；raw_score=0.586；max_score=1.0 |
| 27 | Kimi K2.6 | moonshotai | 58.6 | model_id=kimi-k2.6；raw_score=0.586；max_score=1.0 |
| 28 | GLM-5.1 | zai-org | 58.4 | model_id=glm-5.1；raw_score=0.584；max_score=1.0 |
| 29 | Hy3 | tencent | 57.9 | model_id=hy3；raw_score=0.579；max_score=1.0 |
| 30 | GPT-5.4 | openai | 57.7 | model_id=gpt-5.4；raw_score=0.577；max_score=1.0 |

---

### LLM Stats 基准榜 · SWE-Bench Multilingual

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=swe-bench-multilingual，全站 104 条，本次取回 104 条，按模型名去重后 51 个模型，本表取前 30）。与 HF 官方榜 swe-bench-multilingual 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.2 | anthropic | 96.6 | model_id=claude-fable-5-2；raw_score=0.966；max_score=1.0 |
| 2 | Claude Opus 5.5 | anthropic | 93.9 | model_id=claude-opus-5-5；raw_score=0.939；max_score=1.0 |
| 3 | Claude Sonnet 5.5 | anthropic | 90.3 | model_id=claude-sonnet-5-5；raw_score=0.903；max_score=1.0 |
| 4 | Claude Mythos Preview | anthropic | 87.3 | model_id=claude-mythos-preview；raw_score=0.873；max_score=1.0 |
| 5 | Claude Opus 4.8 | anthropic | 84.4 | model_id=claude-opus-4-8；raw_score=0.844；max_score=1.0 |
| 6 | Claude Haiku 5.5 | anthropic | 83.7 | model_id=claude-haiku-5-5；raw_score=0.837；max_score=1.0 |
| 7 | Hy4 preview | tencent | 82.9 | model_id=hy4-preview；raw_score=0.829；max_score=1.0 |
| 8 | Qwen3.8 Flash | qwen | 81 | model_id=qwen3.8-flash；raw_score=0.81；max_score=1.0 |
| 9 | Qwen3.8-Flash-Next | qwen | 81 | model_id=qwen3.8-flash-next；raw_score=0.81；max_score=1.0 |
| 10 | Laguna S 2.1 | poolside | 78.5 | model_id=laguna-s-2.1；raw_score=0.785；max_score=1.0 |
| 11 | Beam 1.0 | reflection | 78.3 | model_id=beam-1.0-501b-a23b；raw_score=0.783；max_score=1.0 |
| 12 | Claude Sonnet 5 | anthropic | 78.3 | model_id=claude-sonnet-5；raw_score=0.783；max_score=1.0 |
| 13 | Qwen3.7 Max | qwen | 78.3 | model_id=qwen3.7-max；raw_score=0.783；max_score=1.0 |
| 14 | Claude Opus 4.6 | anthropic | 77.83 | model_id=claude-opus-4-6；raw_score=0.7783；max_score=1.0 |
| 15 | Kimi K2.6 | moonshotai | 76.7 | model_id=kimi-k2.6；raw_score=0.767；max_score=1.0 |
| 16 | MiniMax M2.7 | minimax | 76.5 | model_id=minimax-m2.7；raw_score=0.765；max_score=1.0 |
| 17 | DeepSeek-V4-Pro-Max | deepseek | 76.2 | model_id=deepseek-v4-pro-max；raw_score=0.762；max_score=1.0 |
| 18 | Hy3 | tencent | 75.8 | model_id=hy3；raw_score=0.758；max_score=1.0 |
| 19 | Qwen3.7-Plus | qwen | 75.8 | model_id=qwen3.7-plus；raw_score=0.758；max_score=1.0 |
| 20 | Qwen3.6 Plus | qwen | 73.8 | model_id=qwen3.6-plus；raw_score=0.738；max_score=1.0 |
| 21 | DeepSeek-V4-Flash-Max | deepseek | 73.3 | model_id=deepseek-v4-flash-max；raw_score=0.733；max_score=1.0 |
| 22 | Kimi K2.5 | moonshotai | 73 | model_id=kimi-k2.5；raw_score=0.73；max_score=1.0 |
| 23 | MiniMax M2.1 | minimax | 72.5 | model_id=minimax-m2.1；raw_score=0.725；max_score=1.0 |
| 24 | Ling 3.0 Flash | inclusionai | 72.4 | model_id=ling-3.0-flash；raw_score=0.724；max_score=1.0 |
| 25 | MiMo-V2-Pro | xiaomi | 71.7 | model_id=mimo-v2-pro；raw_score=0.717；max_score=1.0 |
| 26 | MiMo-V2-Flash | xiaomi | 71.7 | model_id=mimo-v2-flash；raw_score=0.717；max_score=1.0 |
| 27 | Qwen3.6-27B | qwen | 71.3 | model_id=qwen3.6-27b；raw_score=0.713；max_score=1.0 |
| 28 | DeepSeek-V4-Flash-0423 | deepseek | 70.2 | model_id=deepseek-v4-flash-0423；raw_score=0.702；max_score=1.0 |
| 29 | DeepSeek-V3.2 | deepseek | 70.2 | model_id=deepseek-v3.2；raw_score=0.702；max_score=1.0 |
| 30 | Qwen3.5-397B-A17B | qwen | 69.3 | model_id=qwen3.5-397b-a17b；raw_score=0.693；max_score=1.0 |

---

### LLM Stats 基准榜 · Terminal-Bench 2.1

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=terminal-bench-2.1，全站 220 条，本次取回 200 条，按模型名去重后 50 个模型，本表取前 30）。与 HF 官方榜 harborframework-terminal-bench-2-1 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | SWE-2 | cognition | 92.8 | model_id=swe-2；raw_score=0.928；max_score=1.0 |
| 2 | DeepSeek-V4.1-Flash | deepseek | 90.6 | model_id=deepseek-v4.1-flash；raw_score=0.9059999999999999；max_score=1.0 |
| 3 | MiMo-V2.6-Pro | xiaomi | 89.9 | model_id=mimo-v2.6-pro；raw_score=0.899；max_score=1.0 |
| 4 | Gemini 3.8 Flash | google | 89.4 | model_id=gemini-3.8-flash；raw_score=0.894；max_score=1.0 |
| 5 | Muse Spark 1.3 | meta | 88.8 | model_id=muse-spark-1.3；raw_score=0.888；max_score=1.0 |
| 6 | GPT-5.6 Sol | openai | 88.8 | model_id=gpt-5.6-sol；raw_score=0.888；max_score=1.0 |
| 7 | LongCat-2.5 | meituan | 88.4 | model_id=longcat-2.5；raw_score=0.884；max_score=1.0 |
| 8 | Kimi K3 | moonshotai | 88.3 | model_id=kimi-k3；raw_score=0.883；max_score=1.0 |
| 9 | GLM-5.3 | zai-org | 88.2 | model_id=glm-5.3；raw_score=0.882；max_score=1.0 |
| 10 | DeepSeek-V4-Pro-0813 | deepseek | 87.9 | model_id=deepseek-v4-pro-0813；raw_score=0.879；max_score=1.0 |
| 11 | MiMo-V2.6-Flash | xiaomi | 87.6 | model_id=mimo-v2.6-flash；raw_score=0.876；max_score=1.0 |
| 12 | GPT-5.6 Terra | openai | 87.4 | model_id=gpt-5.6-terra；raw_score=0.874；max_score=1.0 |
| 13 | Qwen3.8 Max | qwen | 86.6 | model_id=qwen3.8-max；raw_score=0.866；max_score=1.0 |
| 14 | Gemini 3.7 Flash | google | 85.8 | model_id=gemini-3.7-flash；raw_score=0.858；max_score=1.0 |
| 15 | Hy4 preview | tencent | 85.4 | model_id=hy4-preview；raw_score=0.854；max_score=1.0 |
| 16 | GPT-5.6 Luna | openai | 84.7 | model_id=gpt-5.6-luna；raw_score=0.847；max_score=1.0 |
| 17 | GLM-5.3-Flash | zai-org | 84.3 | model_id=glm-5.3-flash；raw_score=0.843；max_score=1.0 |
| 18 | Claude Fable 5 | anthropic | 84.3 | model_id=claude-fable-5；raw_score=0.843；max_score=1.0 |
| 19 | DeepSeek-V4-Flash-Vision-Exp | deepseek | 83.9 | model_id=deepseek-v4-flash-vision-exp；raw_score=0.839；max_score=1.0 |
| 20 | Grok 4.5 | xai | 83.3 | model_id=grok-4.5；raw_score=0.833；max_score=1.0 |
| 21 | Muse Spark 1.2 | meta | 82.9 | model_id=muse-spark-1.2；raw_score=0.829；max_score=1.0 |
| 22 | DeepSeek-V4-Flash-0731 | deepseek | 82.7 | model_id=deepseek-v4-flash-0731；raw_score=0.827；max_score=1.0 |
| 23 | GLM-5.2 | zai-org | 82.7 | model_id=glm-5.2；raw_score=0.827；max_score=1.0 |
| 24 | Ember-1 | fireworks | 82 | model_id=ember-1；raw_score=0.82；max_score=1.0 |
| 25 | Beam 1.0 | reflection | 80.1 | model_id=beam-1.0-501b-a23b；raw_score=0.801；max_score=1.0 |
| 26 | Muse Spark 1.1 | meta | 80 | model_id=muse-spark-1.1；raw_score=0.8；max_score=1.0 |
| 27 | Gemini 3.6 Flash | google | 78 | model_id=gemini-3.6-flash；raw_score=0.78；max_score=1.0 |
| 28 | Muse Spark Open | meta | 76.4 | model_id=muse-spark-open；raw_score=0.764；max_score=1.0 |
| 29 | Qwen3.8-27B | qwen | 73 | model_id=qwen3.8-27b；raw_score=0.73；max_score=1.0 |
| 30 | Hy3 | tencent | 71.7 | model_id=hy3；raw_score=0.717；max_score=1.0 |

---

### LLM Stats 基准榜 · DeepSWE 1.1

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=deepswe-1.1，全站 108 条，本次取回 108 条，按模型名去重后 52 个模型，本表取前 30）。与 HF 官方榜 datacurve-deep-swe 同族。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Muse Wonder Full | meta | 79 | model_id=muse-wonder-full-1.0；raw_score=0.79；max_score=1.0 |
| 2 | Muse Wonder | meta | 78.8 | model_id=muse-wonder-1.0；raw_score=0.788；max_score=1.0 |
| 3 | Gemini 4 Argon | google | 77.9 | model_id=gemini-4-argon；raw_score=0.779；max_score=1.0 |
| 4 | DeepSeek-V4.1-Flash-1017 | deepseek | 77 | model_id=deepseek-v4.1-flash-1017；raw_score=0.77；max_score=1.0 |
| 5 | Muse Spark 1.3 | meta | 75.4 | model_id=muse-spark-1.3；raw_score=0.754；max_score=1.0 |
| 6 | GPT-6.1 Sol | openai | 75.22 | model_id=gpt-6.1-sol；raw_score=0.7522；max_score=1.0 |
| 7 | Ember-1 | fireworks | 75.2 | model_id=ember-1；raw_score=0.752；max_score=1.0 |
| 8 | Claude Fable 5.2 | anthropic | 74.3 | model_id=claude-fable-5-2；raw_score=0.743；max_score=1.0 |
| 9 | Claude Opus 5.5 | anthropic | 74.2 | model_id=claude-opus-5-5；raw_score=0.742；max_score=1.0 |
| 10 | DeepSeek-V4.1-Flash | deepseek | 74.2 | model_id=deepseek-v4.1-flash；raw_score=0.742；max_score=1.0 |
| 11 | GPT-6 Astra | openai | 74.1 | model_id=gpt-6-astra；raw_score=0.741；max_score=1.0 |
| 12 | MiniMax M3.1 Flash | minimax | 73.7 | model_id=minimax-m3.1-flash；raw_score=0.737；max_score=1.0 |
| 13 | Gemini 3.8 Flash | google | 73.7 | model_id=gemini-3.8-flash；raw_score=0.737；max_score=1.0 |
| 14 | SWE-2 | cognition | 73 | model_id=swe-2；raw_score=0.73；max_score=1.0 |
| 15 | GPT-5.6 Sol | openai | 73 | model_id=gpt-5.6-sol；raw_score=0.73；max_score=1.0 |
| 16 | MiMo-V2.6-Pro | xiaomi | 71.9 | model_id=mimo-v2.6-pro；raw_score=0.719；max_score=1.0 |
| 17 | Claude Sonnet 5.5 | anthropic | 71 | model_id=claude-sonnet-5-5；raw_score=0.71；max_score=1.0 |
| 18 | Grok 4.7 | xai | 71 | model_id=grok-4.7；raw_score=0.71；max_score=1.0 |
| 19 | GPT-5.6 Terra | openai | 70 | model_id=gpt-5.6-terra；raw_score=0.7；max_score=1.0 |
| 20 | Claude Fable 5 | anthropic | 70 | model_id=claude-fable-5；raw_score=0.7；max_score=1.0 |
| 21 | Kimi K3 | moonshotai | 69 | model_id=kimi-k3；raw_score=0.69；max_score=1.0 |
| 22 | GPT-6 Sol | openai | 68.8 | model_id=gpt-6-sol；raw_score=0.688；max_score=1.0 |
| 23 | Claude Opus 5 | anthropic | 68.8 | model_id=claude-opus-5；raw_score=0.688；max_score=1.0 |
| 24 | MiMo-V2.6-Flash | xiaomi | 67.9 | model_id=mimo-v2.6-flash；raw_score=0.679；max_score=1.0 |
| 25 | GPT-5.6 Luna | openai | 67 | model_id=gpt-5.6-luna；raw_score=0.67；max_score=1.0 |
| 26 | GPT-5.5 | openai | 67 | model_id=gpt-5.5；raw_score=0.67；max_score=1.0 |
| 27 | GLM-5.3 | zai-org | 66.9 | model_id=glm-5.3；raw_score=0.669；max_score=1.0 |
| 28 | GPT-6 Luna | openai | 66.6 | model_id=gpt-6-luna；raw_score=0.666；max_score=1.0 |
| 29 | Grok 4.6 | xai | 65.9 | model_id=grok-4.6；raw_score=0.659；max_score=1.0 |
| 30 | Gemini 3.7 Flash | google | 65.3 | model_id=gemini-3.7-flash；raw_score=0.653；max_score=1.0 |

---

### LLM Stats 基准榜 · LiveCodeBench v6

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=livecodebench-v6，全站 138 条，本次取回 138 条，按模型名去重后 69 个模型，本表取前 30）。HF 侧无同基准榜（补充）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.8 Flash | qwen | 91.9 | model_id=qwen3.8-flash；raw_score=0.919；max_score=1.0 |
| 2 | Qwen3.8-Flash-Next | qwen | 91.9 | model_id=qwen3.8-flash-next；raw_score=0.919；max_score=1.0 |
| 3 | Qwen3.7 Max | qwen | 91.6 | model_id=qwen3.7-max；raw_score=0.916；max_score=1.0 |
| 4 | Sakana Namazu | sakana | 90.33 | model_id=sakana-namazu；raw_score=0.9033；max_score=1.0 |
| 5 | Qwen3.8-27B | qwen | 90.3 | model_id=qwen3.8-27b；raw_score=0.903；max_score=1.0 |
| 6 | Qwen3.7-Plus | qwen | 89.6 | model_id=qwen3.7-plus；raw_score=0.896；max_score=1.0 |
| 7 | Kimi K2.6 | moonshotai | 89.6 | model_id=kimi-k2.6；raw_score=0.896；max_score=1.0 |
| 8 | Nemotron 3 Ultra (550B A55B) | nvidia | 89 | model_id=nemotron-3-ultra-550b-a55b；raw_score=0.89；max_score=1.0 |
| 9 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 88.22 | model_id=nemotron-3.5-super-vl-120b-a12b；raw_score=0.8822；max_score=1.0 |
| 10 | Seed 2.0 Pro | bytedance | 87.8 | model_id=seed-2.0-pro；raw_score=0.878；max_score=1.0 |
| 11 | MAI-Thinking-1 | microsoft | 87.7 | model_id=mai-thinking-1；raw_score=0.877；max_score=1.0 |
| 12 | Qwen3.6 Plus | qwen | 87.1 | model_id=qwen3.6-plus；raw_score=0.871；max_score=1.0 |
| 13 | Step-3.5-Flash | stepfun | 86.4 | model_id=step-3.5-flash；raw_score=0.864；max_score=1.0 |
| 14 | Qwen3 Max Thinking | qwen | 85.9 | model_id=qwen3-max-thinking；raw_score=0.859；max_score=1.0 |
| 15 | Kimi K2.5 | moonshotai | 85 | model_id=kimi-k2.5；raw_score=0.85；max_score=1.0 |
| 16 | GLM-4.7 | zai-org | 84.9 | model_id=glm-4.7；raw_score=0.849；max_score=1.0 |
| 17 | Qwen3.6-27B | qwen | 83.9 | model_id=qwen3.6-27b；raw_score=0.839；max_score=1.0 |
| 18 | Qwen3.5-397B-A17B | qwen | 83.6 | model_id=qwen3.5-397b-a17b；raw_score=0.836；max_score=1.0 |
| 19 | Kimi K2-Thinking-0905 | moonshotai | 83.1 | model_id=kimi-k2-thinking-0905；raw_score=0.831；max_score=1.0 |
| 20 | Ling 3.0 Flash | inclusionai | 82.8 | model_id=ling-3.0-flash；raw_score=0.828；max_score=1.0 |
| 21 | GLM-4.6 | zai-org | 82.8 | model_id=glm-4.6；raw_score=0.828；max_score=1.0 |
| 22 | GPT OSS 120B High | openai | 81.9 | model_id=gpt-oss-120b-high；raw_score=0.819；max_score=1.0 |
| 23 | Seed 2.0 Lite | bytedance | 81.7 | model_id=seed-2.0-lite；raw_score=0.817；max_score=1.0 |
| 24 | EXAONE 4.5 33B | lg | 81.4 | model_id=exaone-4.5-33b；raw_score=0.814；max_score=1.0 |
| 25 | Qwen3.5-27B | qwen | 80.7 | model_id=qwen3.5-27b；raw_score=0.807；max_score=1.0 |
| 26 | K-EXAONE-236B-A23B | lg | 80.7 | model_id=k-exaone-236b-a23b；raw_score=0.807；max_score=1.0 |
| 27 | MiMo-V2-Flash | xiaomi | 80.6 | model_id=mimo-v2-flash；raw_score=0.806；max_score=1.0 |
| 28 | Qwen3.6-35B-A3B | qwen | 80.4 | model_id=qwen3.6-35b-a3b；raw_score=0.804；max_score=1.0 |
| 29 | Gemma 4 31B | google | 80 | model_id=gemma-4-31b-it；raw_score=0.8；max_score=1.0 |
| 30 | Seed 1.8 | bytedance | 79.5 | model_id=seed-1.8；raw_score=0.795；max_score=1.0 |

---

### LLM Stats 基准榜 · HumanEval

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=humaneval，全站 132 条，本次取回 132 条，按模型名去重后 65 个模型，本表取前 30）。HF 侧无同基准榜（补充）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | MiniCPM-SALA | openbmb | 95.12 | model_id=minicpm-sala；raw_score=0.9512；max_score=1.0 |
| 2 | Kimi K2 0905 | moonshotai | 94.5 | model_id=kimi-k2-0905；raw_score=0.945；max_score=1.0 |
| 3 | Claude 3.5 Sonnet | anthropic | 93.7 | model_id=claude-3-5-sonnet-20241022；raw_score=0.937；max_score=1.0 |
| 4 | GPT-5 | openai | 93.4 | model_id=gpt-5-2025-08-07；raw_score=0.934；max_score=1.0 |
| 5 | Kimi K2 Instruct | moonshotai | 93.3 | model_id=kimi-k2-instruct；raw_score=0.933；max_score=1.0 |
| 6 | Qwen2.5-Coder 32B Instruct | qwen | 92.7 | model_id=qwen-2.5-coder-32b-instruct；raw_score=0.927；max_score=1.0 |
| 7 | o1-mini | openai | 92.4 | model_id=o1-mini；raw_score=0.924；max_score=1.0 |
| 8 | Sarvam-30B | sarvamai | 92.1 | model_id=sarvam-30b；raw_score=0.921；max_score=1.0 |
| 9 | Mistral Large 2 | mistral | 92 | model_id=mistral-large-2-2407；raw_score=0.92；max_score=1.0 |
| 10 | Qwen2.5 VL 32B Instruct | qwen | 91.5 | model_id=qwen2.5-vl-32b；raw_score=0.915；max_score=1.0 |
| 11 | GPT-4o | openai | 90.2 | model_id=gpt-4o-2024-05-13；raw_score=0.902；max_score=1.0 |
| 12 | Granite 3.3 8B Instruct | ibm | 89.73 | model_id=granite-3.3-8b-instruct；raw_score=0.8973；max_score=1.0 |
| 13 | Granite 3.3 8B Base | ibm | 89.73 | model_id=granite-3.3-8b-base；raw_score=0.8973；max_score=1.0 |
| 14 | Gemini Diffusion | google | 89.6 | model_id=gemini-diffusion；raw_score=0.896；max_score=1.0 |
| 15 | Llama 3.1 405B Instruct | meta | 89 | model_id=llama-3.1-405b-instruct；raw_score=0.89；max_score=1.0 |
| 16 | DeepSeek-V2.5 | deepseek | 89 | model_id=deepseek-v2.5；raw_score=0.89；max_score=1.0 |
| 17 | Nova Pro | amazon | 89 | model_id=nova-pro；raw_score=0.89；max_score=1.0 |
| 18 | Mistral Small 3.1 24B Instruct | mistral | 88.41 | model_id=mistral-small-3.1-24b-instruct-2503；raw_score=0.8841；max_score=1.0 |
| 19 | LongCat-Flash-Chat | meituan | 88.41 | model_id=longcat-flash-chat；raw_score=0.8841；max_score=1.0 |
| 20 | Qwen2.5-Coder 7B Instruct | qwen | 88.4 | model_id=qwen-2.5-coder-7b-instruct；raw_score=0.884；max_score=1.0 |
| 21 | Grok-2 | xai | 88.4 | model_id=grok-2；raw_score=0.884；max_score=1.0 |
| 22 | Qwen2.5 32B Instruct | qwen | 88.4 | model_id=qwen-2.5-32b-instruct；raw_score=0.884；max_score=1.0 |
| 23 | Llama 3.3 70B Instruct | meta | 88.4 | model_id=llama-3.3-70b-instruct；raw_score=0.884；max_score=1.0 |
| 24 | o1 | openai | 88.1 | model_id=o1-2024-12-17；raw_score=0.881；max_score=1.0 |
| 25 | Claude 3.5 Haiku | anthropic | 88.1 | model_id=claude-3-5-haiku-20241022；raw_score=0.881；max_score=1.0 |
| 26 | GPT-4.5 | openai | 88 | model_id=gpt-4.5；raw_score=0.88；max_score=1.0 |
| 27 | Gemma 3 27B | google | 87.8 | model_id=gemma-3-27b-it；raw_score=0.878；max_score=1.0 |
| 28 | GPT-4o mini | openai | 87.2 | model_id=gpt-4o-mini-2024-07-18；raw_score=0.872；max_score=1.0 |
| 29 | GPT-4 Turbo | openai | 87.1 | model_id=gpt-4-turbo-2024-04-09；raw_score=0.871；max_score=1.0 |
| 30 | Qwen2.5 72B Instruct | qwen | 86.6 | model_id=qwen-2.5-72b-instruct；raw_score=0.866；max_score=1.0 |

---

### LLM Stats 基准榜 · GPQA

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=gpqa，全站 1325 条，本次取回 200 条，按模型名去重后 40 个模型，本表取前 30）。与 HF 官方榜 idavidrein-gpqa 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-6 Astra | openai | 96 | model_id=gpt-6-astra；raw_score=0.96；max_score=1.0 |
| 2 | GPT-5.6 Sol | openai | 94.6 | model_id=gpt-5.6-sol；raw_score=0.946；max_score=1.0 |
| 3 | Claude Mythos Preview | anthropic | 94.6 | model_id=claude-mythos-preview；raw_score=0.946；max_score=1.0 |
| 4 | Gemini 3.1 Pro | google | 94.3 | model_id=gemini-3.1-pro-preview；raw_score=0.943；max_score=1.0 |
| 5 | Kimi K3.1 Pro | moonshotai | 94.2 | model_id=kimi-k3.1-pro；raw_score=0.942；max_score=1.0 |
| 6 | Claude Opus 4.7 | anthropic | 94.2 | model_id=claude-opus-4-7；raw_score=0.942；max_score=1.0 |
| 7 | Claude Opus 4.8 | anthropic | 93.6 | model_id=claude-opus-4-8；raw_score=0.936；max_score=1.0 |
| 8 | GPT-5.5 | openai | 93.6 | model_id=gpt-5.5；raw_score=0.936；max_score=1.0 |
| 9 | Kimi K3 | moonshotai | 93.5 | model_id=kimi-k3；raw_score=0.935；max_score=1.0 |
| 10 | GPT-5.2 Pro | openai | 93.2 | model_id=gpt-5.2-pro-2025-12-11；raw_score=0.932；max_score=1.0 |
| 11 | Inkling 2 Small | thinking-machines | 93 | model_id=inkling-2-small；raw_score=0.93；max_score=1.0 |
| 12 | Grok 4.5 | xai | 93 | model_id=grok-4.5；raw_score=0.93；max_score=1.0 |
| 13 | GPT-5.6 Terra | openai | 92.9 | model_id=gpt-5.6-terra；raw_score=0.929；max_score=1.0 |
| 14 | GPT-5.4 | openai | 92.8 | model_id=gpt-5.4；raw_score=0.928；max_score=1.0 |
| 15 | Qwen3.8 Max | qwen | 92.6 | model_id=qwen3.8-max；raw_score=0.926；max_score=1.0 |
| 16 | Qwen3.7 Max | qwen | 92.4 | model_id=qwen3.7-max；raw_score=0.924；max_score=1.0 |
| 17 | GPT-5.2 | openai | 92.4 | model_id=gpt-5.2-2025-12-11；raw_score=0.924；max_score=1.0 |
| 18 | Hy4 preview | tencent | 92.3 | model_id=hy4-preview；raw_score=0.923；max_score=1.0 |
| 19 | GPT-5.6 Luna | openai | 92.3 | model_id=gpt-5.6-luna；raw_score=0.923；max_score=1.0 |
| 20 | Gemini 3 Pro | google | 91.9 | model_id=gemini-3-pro-preview；raw_score=0.919；max_score=1.0 |
| 21 | Qwen3.8 Flash | qwen | 91.7 | model_id=qwen3.8-flash；raw_score=0.917；max_score=1.0 |
| 22 | Qwen3.8-Flash-Next | qwen | 91.7 | model_id=qwen3.8-flash-next；raw_score=0.917；max_score=1.0 |
| 23 | Claude Opus 4.6 | anthropic | 91.3 | model_id=claude-opus-4-6；raw_score=0.913；max_score=1.0 |
| 24 | GLM-5.2 | zai-org | 91.2 | model_id=glm-5.2；raw_score=0.912；max_score=1.0 |
| 25 | DeepSeek-V4.1-Flash | deepseek | 90.9 | model_id=deepseek-v4.1-flash；raw_score=0.909；max_score=1.0 |
| 26 | Beam 1.0 | reflection | 90.6 | model_id=beam-1.0-501b-a23b；raw_score=0.906；max_score=1.0 |
| 27 | Kimi K2.6 | moonshotai | 90.5 | model_id=kimi-k2.6；raw_score=0.905；max_score=1.0 |
| 28 | Particle-1 | particle-ai | 90.4 | model_id=particle-1；raw_score=0.904；max_score=1.0 |
| 29 | Hy3 | tencent | 90.4 | model_id=hy3；raw_score=0.904；max_score=1.0 |
| 30 | Qwen3.6 Plus | qwen | 90.4 | model_id=qwen3.6-plus；raw_score=0.904；max_score=1.0 |

---

### LLM Stats 基准榜 · MMLU-Pro

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=mmlu-pro，全站 994 条，本次取回 200 条，按模型名去重后 28 个模型，本表取前 28）。与 HF 官方榜 tiger-lab-mmlu-pro 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Sakana Namazu | sakana | 90.33 | model_id=sakana-namazu；raw_score=0.9033；max_score=1.0 |
| 2 | Qwen3.7 Max | qwen | 89.6 | model_id=qwen3.7-max；raw_score=0.896；max_score=1.0 |
| 3 | Qwen3.7-Plus | qwen | 88.5 | model_id=qwen3.7-plus；raw_score=0.885；max_score=1.0 |
| 4 | Qwen3.6 Plus | qwen | 88.5 | model_id=qwen3.6-plus；raw_score=0.885；max_score=1.0 |
| 5 | MiniMax M2.1 | minimax | 88 | model_id=minimax-m2.1；raw_score=0.88；max_score=1.0 |
| 6 | Qwen3.5-397B-A17B | qwen | 87.8 | model_id=qwen3.5-397b-a17b；raw_score=0.878；max_score=1.0 |
| 7 | DeepSeek-V4-Pro-Max | deepseek | 87.5 | model_id=deepseek-v4-pro-max；raw_score=0.875；max_score=1.0 |
| 8 | Kimi K2.5 | moonshotai | 87.1 | model_id=kimi-k2.5；raw_score=0.871；max_score=1.0 |
| 9 | ERNIE 5.0 | baidu | 87 | model_id=ernie-5.0；raw_score=0.87；max_score=1.0 |
| 10 | Nemotron 3 Ultra (550B A55B) | nvidia | 86.8 | model_id=nemotron-3-ultra-550b-a55b；raw_score=0.868；max_score=1.0 |
| 11 | Qwen3.5-122B-A10B | qwen | 86.7 | model_id=qwen3.5-122b-a10b；raw_score=0.867；max_score=1.0 |
| 12 | DeepSeek-V4-Flash-0423 | deepseek | 86.4 | model_id=deepseek-v4-flash-0423；raw_score=0.864；max_score=1.0 |
| 13 | Solar Pro 4 | upstage | 86.3 | model_id=solar-pro4；raw_score=0.863；max_score=1.0 |
| 14 | Qwen3.6-27B | qwen | 86.2 | model_id=qwen3.6-27b；raw_score=0.862；max_score=1.0 |
| 15 | DeepSeek-V4-Flash-Max | deepseek | 86.2 | model_id=deepseek-v4-flash-max；raw_score=0.862；max_score=1.0 |
| 16 | Qwen3.5-27B | qwen | 86.1 | model_id=qwen3.5-27b；raw_score=0.861；max_score=1.0 |
| 17 | Qwen3 Max Thinking | qwen | 85.7 | model_id=qwen3-max-thinking；raw_score=0.857；max_score=1.0 |
| 18 | Qwen3.5-35B-A3B | qwen | 85.3 | model_id=qwen3.5-35b-a3b；raw_score=0.853；max_score=1.0 |
| 19 | Qwen3.6-35B-A3B | qwen | 85.2 | model_id=qwen3.6-35b-a3b；raw_score=0.852；max_score=1.0 |
| 20 | Gemma 4 31B | google | 85.2 | model_id=gemma-4-31b-it；raw_score=0.852；max_score=1.0 |
| 21 | MAI-Thinking-1 | microsoft | 85 | model_id=mai-thinking-1；raw_score=0.85；max_score=1.0 |
| 22 | DeepSeek-R1-0528 | deepseek | 85 | model_id=deepseek-r1-0528；raw_score=0.85；max_score=1.0 |
| 23 | DeepSeek-V3.2-Exp | deepseek | 85 | model_id=deepseek-v3.2-exp；raw_score=0.85；max_score=1.0 |
| 24 | DeepSeek-V3.2 | deepseek | 85 | model_id=deepseek-v3.2；raw_score=0.85；max_score=1.0 |
| 25 | Seed 1.8 | bytedance | 84.9 | model_id=seed-1.8；raw_score=0.849；max_score=1.0 |
| 26 | MiMo-V2-Flash | xiaomi | 84.9 | model_id=mimo-v2-flash；raw_score=0.849；max_score=1.0 |
| 27 | Kimi K2-Thinking-0905 | moonshotai | 84.6 | model_id=kimi-k2-thinking-0905；raw_score=0.846；max_score=1.0 |
| 28 | GLM-4.5 | zai-org | 84.6 | model_id=glm-4.5；raw_score=0.846；max_score=1.0 |

---

### LLM Stats 基准榜 · MMLU

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=mmlu，全站 728 条，本次取回 200 条，按模型名去重后 28 个模型，本表取前 28）。HF 侧无同基准榜（补充）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-5 | openai | 92.5 | model_id=gpt-5-2025-08-07；raw_score=0.925；max_score=1.0 |
| 2 | Seed 1.8 | bytedance | 92.3 | model_id=seed-1.8；raw_score=0.923；max_score=1.0 |
| 3 | o1 | openai | 91.8 | model_id=o1-2024-12-17；raw_score=0.918；max_score=1.0 |
| 4 | o1-preview | openai | 90.8 | model_id=o1-preview；raw_score=0.908；max_score=1.0 |
| 5 | GPT-4.5 | openai | 90.8 | model_id=gpt-4.5；raw_score=0.908；max_score=1.0 |
| 6 | Sarvam-105B | sarvamai | 90.6 | model_id=sarvam-105b；raw_score=0.906；max_score=1.0 |
| 7 | Qwen3 VL 235B A22B Thinking | qwen | 90.6 | model_id=qwen3-vl-235b-a22b-thinking；raw_score=0.906；max_score=1.0 |
| 8 | Claude 3.5 Sonnet | anthropic | 90.4 | model_id=claude-3-5-sonnet-20241022；raw_score=0.904；max_score=1.0 |
| 9 | Kimi K2 0905 | moonshotai | 90.2 | model_id=kimi-k2-0905；raw_score=0.902；max_score=1.0 |
| 10 | GPT-4.1 | openai | 90.2 | model_id=gpt-4.1-2025-04-14；raw_score=0.902；max_score=1.0 |
| 11 | GPT OSS 120B | openai | 90 | model_id=gpt-oss-120b；raw_score=0.9；max_score=1.0 |
| 12 | LongCat-Flash-Chat | meituan | 89.71 | model_id=longcat-flash-chat；raw_score=0.8971；max_score=1.0 |
| 13 | Kimi K2 Instruct | moonshotai | 89.5 | model_id=kimi-k2-instruct；raw_score=0.895；max_score=1.0 |
| 14 | Kimi K2-Instruct-0905 | moonshotai | 89.5 | model_id=kimi-k2-instruct-0905；raw_score=0.895；max_score=1.0 |
| 15 | MiMo-V2.5-Pro | xiaomi | 89.4 | model_id=mimo-v2.5-pro；raw_score=0.894；max_score=1.0 |
| 16 | Qwen3 VL 235B A22B Instruct | qwen | 88.8 | model_id=qwen3-vl-235b-a22b-instruct；raw_score=0.888；max_score=1.0 |
| 17 | Qwen3 VL 32B Thinking | qwen | 88.7 | model_id=qwen3-vl-32b-thinking；raw_score=0.887；max_score=1.0 |
| 18 | GPT-4o | openai | 88.7 | model_id=gpt-4o-2024-05-13；raw_score=0.887；max_score=1.0 |
| 19 | DeepSeek-V3 | deepseek | 88.5 | model_id=deepseek-v3；raw_score=0.885；max_score=1.0 |
| 20 | Qwen3 235B A22B | qwen | 87.81 | model_id=qwen3-235b-a22b；raw_score=0.8781；max_score=1.0 |
| 21 | Kimi K2 Base | moonshotai | 87.8 | model_id=kimi-k2-base；raw_score=0.878；max_score=1.0 |
| 22 | Qwen3 VL 30B A3B Thinking | qwen | 87.6 | model_id=qwen3-vl-30b-a3b-thinking；raw_score=0.876；max_score=1.0 |
| 23 | Grok-2 | xai | 87.5 | model_id=grok-2；raw_score=0.875；max_score=1.0 |
| 24 | GPT-4.1 mini | openai | 87.5 | model_id=gpt-4.1-mini-2025-04-14；raw_score=0.875；max_score=1.0 |
| 25 | Kimi-k1.5 | moonshotai | 87.4 | model_id=kimi-k1.5；raw_score=0.874；max_score=1.0 |
| 26 | Llama 3.1 405B Instruct | meta | 87.3 | model_id=llama-3.1-405b-instruct；raw_score=0.873；max_score=1.0 |
| 27 | o3-mini | openai | 86.9 | model_id=o3-mini；raw_score=0.869；max_score=1.0 |
| 28 | Claude 3 Opus | anthropic | 86.8 | model_id=claude-3-opus-20240229；raw_score=0.868；max_score=1.0 |

---

### LLM Stats 基准榜 · AIME 2025

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=aime-2025，全站 246 条，本次取回 200 条，按模型名去重后 97 个模型，本表取前 30）。HF 侧为 MathArena 口径，可交叉。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Kimi K2-Thinking-0905 | moonshotai | 100 | model_id=kimi-k2-thinking-0905；raw_score=1.0；max_score=1.0 |
| 2 | Grok-4 Heavy | xai | 100 | model_id=grok-4-heavy；raw_score=1.0；max_score=1.0 |
| 3 | GPT-5.2 Pro | openai | 100 | model_id=gpt-5.2-pro-2025-12-11；raw_score=1.0；max_score=1.0 |
| 4 | GPT-5.2 | openai | 100 | model_id=gpt-5.2-2025-12-11；raw_score=1.0；max_score=1.0 |
| 5 | Gemini 3 Pro | google | 100 | model_id=gemini-3-pro-preview；raw_score=1.0；max_score=1.0 |
| 6 | Claude Opus 4.6 | anthropic | 99.79 | model_id=claude-opus-4-6；raw_score=0.9979；max_score=1.0 |
| 7 | Gemini 3 Flash | google | 99.7 | model_id=gemini-3-flash-preview；raw_score=0.997；max_score=1.0 |
| 8 | GPT-5.1 High | openai | 99.6 | model_id=gpt-5.1-high-2025-11-12；raw_score=0.996；max_score=1.0 |
| 9 | LongCat-Flash-Thinking-2601 | meituan | 99.6 | model_id=longcat-flash-thinking-2601；raw_score=0.996；max_score=1.0 |
| 10 | Nemotron 3 Nano (30B A3B) | nvidia | 99.2 | model_id=nemotron-3-nano-30b-a3b；raw_score=0.992；max_score=1.0 |
| 11 | GPT OSS 20B High | openai | 98.7 | model_id=gpt-oss-20b-high；raw_score=0.987；max_score=1.0 |
| 12 | GPT-5.1 Medium | openai | 98.4 | model_id=gpt-5.1-medium-2025-11-12；raw_score=0.984；max_score=1.0 |
| 13 | Seed 2.0 Pro | bytedance | 98.3 | model_id=seed-2.0-pro；raw_score=0.983；max_score=1.0 |
| 14 | Step-3.5-Flash | stepfun | 97.3 | model_id=step-3.5-flash；raw_score=0.973；max_score=1.0 |
| 15 | MAI-Thinking-1 | microsoft | 97 | model_id=mai-thinking-1；raw_score=0.97；max_score=1.0 |
| 16 | Sarvam-30B | sarvamai | 96.7 | model_id=sarvam-30b；raw_score=0.967；max_score=1.0 |
| 17 | Sarvam-105B | sarvamai | 96.7 | model_id=sarvam-105b；raw_score=0.967；max_score=1.0 |
| 18 | GPT-5.1 Codex High | openai | 96.7 | model_id=gpt-5.1-codex-high；raw_score=0.967；max_score=1.0 |
| 19 | Kimi K2.5 | moonshotai | 96.1 | model_id=kimi-k2.5；raw_score=0.961；max_score=1.0 |
| 20 | DeepSeek-V3.2-Speciale | deepseek | 96 | model_id=deepseek-v3.2-speciale；raw_score=0.96；max_score=1.0 |
| 21 | GLM-4.7 | zai-org | 95.7 | model_id=glm-4.7；raw_score=0.957；max_score=1.0 |
| 22 | GPT-5 High | openai | 94.6 | model_id=gpt-5-high-2025-08-07；raw_score=0.946；max_score=1.0 |
| 23 | GPT-5 | openai | 94.6 | model_id=gpt-5-2025-08-07；raw_score=0.946；max_score=1.0 |
| 24 | Seed 1.8 | bytedance | 94.3 | model_id=seed-1.8；raw_score=0.943；max_score=1.0 |
| 25 | MiMo-V2-Flash | xiaomi | 94.1 | model_id=mimo-v2-flash；raw_score=0.941；max_score=1.0 |
| 26 | GPT-5.1 Thinking | openai | 94 | model_id=gpt-5.1-thinking-2025-11-12；raw_score=0.94；max_score=1.0 |
| 27 | GPT-5.1 | openai | 94 | model_id=gpt-5.1-2025-11-13；raw_score=0.94；max_score=1.0 |
| 28 | GPT-5.1 Instant | openai | 94 | model_id=gpt-5.1-instant-2025-11-12；raw_score=0.94；max_score=1.0 |
| 29 | GLM-4.6 | zai-org | 93.9 | model_id=glm-4.6；raw_score=0.939；max_score=1.0 |
| 30 | Grok-3 | xai | 93.3 | model_id=grok-3；raw_score=0.933；max_score=1.0 |

---

### LLM Stats 基准榜 · AIME 2026

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=aime-2026，全站 56 条，本次取回 56 条，按模型名去重后 28 个模型，本表取前 28）。与 HF 官方榜 matharena-aime-2026 同赛事。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GLM-5.2 | zai-org | 99.2 | model_id=glm-5.2；raw_score=0.992；max_score=1.0 |
| 2 | Beam 1.0 | reflection | 97.7 | model_id=beam-1.0-501b-a23b；raw_score=0.977；max_score=1.0 |
| 3 | Inkling | thinking-machines | 97.1 | model_id=inkling；raw_score=0.971；max_score=1.0 |
| 4 | Sakana Namazu | sakana | 96.67 | model_id=sakana-namazu；raw_score=0.9667；max_score=1.0 |
| 5 | Kimi K2.6 | moonshotai | 96.4 | model_id=kimi-k2.6；raw_score=0.964；max_score=1.0 |
| 6 | Inkling-Small | thinking-machines | 95.5 | model_id=inkling-small；raw_score=0.955；max_score=1.0 |
| 7 | Solar Pro 4 | upstage | 95.3 | model_id=solar-pro4；raw_score=0.953；max_score=1.0 |
| 8 | GLM-5.1 | zai-org | 95.3 | model_id=glm-5.1；raw_score=0.953；max_score=1.0 |
| 9 | Qwen3.6 Plus | qwen | 95.3 | model_id=qwen3.6-plus；raw_score=0.953；max_score=1.0 |
| 10 | Muse Glimmer-30B | meta | 94.7 | model_id=muse-glimmer-30b；raw_score=0.947；max_score=1.0 |
| 11 | MAI-Thinking-1 | microsoft | 94.5 | model_id=mai-thinking-1；raw_score=0.945；max_score=1.0 |
| 12 | Seed 2.0 Pro | bytedance | 94.2 | model_id=seed-2.0-pro；raw_score=0.942；max_score=1.0 |
| 13 | Qwen3.6-27B | qwen | 94.1 | model_id=qwen3.6-27b；raw_score=0.941；max_score=1.0 |
| 14 | Qwen3 Max Thinking | qwen | 93.3 | model_id=qwen3-max-thinking；raw_score=0.933；max_score=1.0 |
| 15 | Ling 3.0 Flash | inclusionai | 93.2 | model_id=ling-3.0-flash；raw_score=0.932；max_score=1.0 |
| 16 | Qwen3.6-35B-A3B | qwen | 92.7 | model_id=qwen3.6-35b-a3b；raw_score=0.927；max_score=1.0 |
| 17 | EXAONE 4.5 33B | lg | 92.6 | model_id=exaone-4.5-33b；raw_score=0.926；max_score=1.0 |
| 18 | MAI-Code-1-Flash | microsoft | 92.5 | model_id=mai-code-1-flash；raw_score=0.925；max_score=1.0 |
| 19 | Qwen3.5-397B-A17B | qwen | 91.3 | model_id=qwen3.5-397b-a17b；raw_score=0.913；max_score=1.0 |
| 20 | Gemma 4 31B | google | 89.2 | model_id=gemma-4-31b-it；raw_score=0.892；max_score=1.0 |
| 21 | Gemma 4 26B-A4B | google | 88.3 | model_id=gemma-4-26b-a4b-it；raw_score=0.883；max_score=1.0 |
| 22 | Seed 2.0 Lite | bytedance | 88.3 | model_id=seed-2.0-lite；raw_score=0.883；max_score=1.0 |
| 23 | Seed 2.0 Mini | bytedance | 86.7 | model_id=seed-2.0-mini；raw_score=0.867；max_score=1.0 |
| 24 | Gemma 4 12B | google | 77.5 | model_id=gemma-4-12b-it；raw_score=0.775；max_score=1.0 |
| 25 | DiffusionGemma 26B-A4B | google | 69.1 | model_id=diffusiongemma-26b-a4b-it；raw_score=0.691；max_score=1.0 |
| 26 | K2 Horizon 0.9B | ifm | 48.5 | model_id=k2-horizon-0.9b；raw_score=0.485；max_score=1.0 |
| 27 | Gemma 4 E4B | google | 42.5 | model_id=gemma-4-e4b-it；raw_score=0.425；max_score=1.0 |
| 28 | Gemma 4 E2B | google | 37.5 | model_id=gemma-4-e2b-it；raw_score=0.375；max_score=1.0 |

---

### LLM Stats 基准榜 · Humanity's Last Exam

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=humanity's-last-exam，全站 354 条，本次取回 200 条，按模型名去重后 67 个模型，本表取前 30）。与 HF 官方榜 cais-hle 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.2 | anthropic | 73.2 | model_id=claude-fable-5-2；raw_score=0.732；max_score=1.0 |
| 2 | Claude Fable 5.1 | anthropic | 65 | model_id=claude-fable-5-1；raw_score=0.65；max_score=1.0 |
| 3 | Claude Opus 5 | anthropic | 64.7 | model_id=claude-opus-5；raw_score=0.647；max_score=1.0 |
| 4 | Claude Mythos Preview | anthropic | 64.7 | model_id=claude-mythos-preview；raw_score=0.647；max_score=1.0 |
| 5 | Claude Fable 5 | anthropic | 64.5 | model_id=claude-fable-5；raw_score=0.645；max_score=1.0 |
| 6 | GLM-5.3 | zai-org | 62.5 | model_id=glm-5.3；raw_score=0.625；max_score=1.0 |
| 7 | Muse Spark 1.1 | meta | 62.1 | model_id=muse-spark-1.1；raw_score=0.621；max_score=1.0 |
| 8 | DeepSeek-V4-Pro-0813 | deepseek | 60 | model_id=deepseek-v4-pro-0813；raw_score=0.6；max_score=1.0 |
| 9 | Muse Spark | meta | 58.4 | model_id=muse-spark；raw_score=0.584；max_score=1.0 |
| 10 | Claude Opus 4.8 | anthropic | 57.9 | model_id=claude-opus-4-8；raw_score=0.579；max_score=1.0 |
| 11 | Claude Sonnet 5 | anthropic | 57.4 | model_id=claude-sonnet-5；raw_score=0.574；max_score=1.0 |
| 12 | GPT-5.5 Pro | openai | 57.2 | model_id=gpt-5.5-pro；raw_score=0.572；max_score=1.0 |
| 13 | Kimi K3 | moonshotai | 56 | model_id=kimi-k3；raw_score=0.56；max_score=1.0 |
| 14 | Seed 2.1 Pro | bytedance | 55.7 | model_id=seed-2.1-pro；raw_score=0.557；max_score=1.0 |
| 15 | GLM-5.3-Flash | zai-org | 55.3 | model_id=glm-5.3-flash；raw_score=0.553；max_score=1.0 |
| 16 | GLM-5.2 | zai-org | 54.7 | model_id=glm-5.2；raw_score=0.547；max_score=1.0 |
| 17 | Claude Opus 4.7 | anthropic | 54.7 | model_id=claude-opus-4-7；raw_score=0.547；max_score=1.0 |
| 18 | Seed 2.1 Turbo | bytedance | 54.6 | model_id=seed-2.1-turbo；raw_score=0.546；max_score=1.0 |
| 19 | Claude Opus 4.6 | anthropic | 53.1 | model_id=claude-opus-4-6；raw_score=0.531；max_score=1.0 |
| 20 | GLM-5.1 | zai-org | 52.3 | model_id=glm-5.1；raw_score=0.523；max_score=1.0 |
| 21 | GPT-5.5 | openai | 52.2 | model_id=gpt-5.5；raw_score=0.522；max_score=1.0 |
| 22 | Gemini 3.1 Pro | google | 51.4 | model_id=gemini-3.1-pro-preview；raw_score=0.514；max_score=1.0 |
| 23 | Kimi K3.1 Pro | moonshotai | 51.1 | model_id=kimi-k3.1-pro；raw_score=0.511；max_score=1.0 |
| 24 | Kimi K2-Thinking-0905 | moonshotai | 51 | model_id=kimi-k2-thinking-0905；raw_score=0.51；max_score=1.0 |
| 25 | Grok-4 Heavy | xai | 50.7 | model_id=grok-4-heavy；raw_score=0.507；max_score=1.0 |
| 26 | Kimi K2.5 | moonshotai | 50.2 | model_id=kimi-k2.5；raw_score=0.502；max_score=1.0 |
| 27 | Claude Sonnet 4.6 | anthropic | 49 | model_id=claude-sonnet-4-6；raw_score=0.49；max_score=1.0 |
| 28 | Qwen3.5-27B | qwen | 48.5 | model_id=qwen3.5-27b；raw_score=0.485；max_score=1.0 |
| 29 | DeepSeek-V4-Pro-Max | deepseek | 48.2 | model_id=deepseek-v4-pro-max；raw_score=0.482；max_score=1.0 |
| 30 | Qwen3.5-122B-A10B | qwen | 47.5 | model_id=qwen3.5-122b-a10b；raw_score=0.475；max_score=1.0 |

---

### LLM Stats 基准榜 · MMMU-Pro

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=mmmu-pro，全站 304 条，本次取回 200 条，按模型名去重后 50 个模型，本表取前 30）。与 HF 官方榜 mmmu-mmmu-pro 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-6.1 Sol | openai | 85.95 | model_id=gpt-6.1-sol；raw_score=0.8595；max_score=1.0 |
| 2 | Kimi K3.1 Pro | moonshotai | 84.1 | model_id=kimi-k3.1-pro；raw_score=0.841；max_score=1.0 |
| 3 | Gemini 3.5 Flash | google | 83.6 | model_id=gemini-3.5-flash；raw_score=0.836；max_score=1.0 |
| 4 | GPT-5.5 | openai | 83.2 | model_id=gpt-5.5；raw_score=0.832；max_score=1.0 |
| 5 | GPT-5.6 Sol | openai | 83 | model_id=gpt-5.6-sol；raw_score=0.83；max_score=1.0 |
| 6 | Seed 2.1 Pro | bytedance | 82.7 | model_id=seed-2.1-pro；raw_score=0.827；max_score=1.0 |
| 7 | Qwen3.8 Max | qwen | 82.3 | model_id=qwen3.8-max；raw_score=0.823；max_score=1.0 |
| 8 | Seed 2.1 Turbo | bytedance | 82.2 | model_id=seed-2.1-turbo；raw_score=0.822；max_score=1.0 |
| 9 | Inkling 2 Small | thinking-machines | 81.6 | model_id=inkling-2-small；raw_score=0.816；max_score=1.0 |
| 10 | Kimi K3 | moonshotai | 81.6 | model_id=kimi-k3；raw_score=0.816；max_score=1.0 |
| 11 | GPT-5.4 | openai | 81.2 | model_id=gpt-5.4；raw_score=0.812；max_score=1.0 |
| 12 | Gemini 3 Flash | google | 81.2 | model_id=gemini-3-flash-preview；raw_score=0.812；max_score=1.0 |
| 13 | Gemini 3 Pro | google | 81 | model_id=gemini-3-pro-preview；raw_score=0.81；max_score=1.0 |
| 14 | GPT-5.6 Terra | openai | 80.7 | model_id=gpt-5.6-terra；raw_score=0.807；max_score=1.0 |
| 15 | Gemini 3.1 Pro | google | 80.5 | model_id=gemini-3.1-pro-preview；raw_score=0.805；max_score=1.0 |
| 16 | Muse Spark | meta | 80.4 | model_id=muse-spark；raw_score=0.804；max_score=1.0 |
| 17 | Kimi K2.6 | moonshotai | 80.1 | model_id=kimi-k2.6；raw_score=0.801；max_score=1.0 |
| 18 | GPT-5.2 | openai | 79.5 | model_id=gpt-5.2-2025-12-11；raw_score=0.795；max_score=1.0 |
| 19 | Qwen3.7-Plus | qwen | 79 | model_id=qwen3.7-plus；raw_score=0.79；max_score=1.0 |
| 20 | Qwen3.6 Plus | qwen | 78.8 | model_id=qwen3.6-plus；raw_score=0.788；max_score=1.0 |
| 21 | Kimi K2.5 | moonshotai | 78.5 | model_id=kimi-k2.5；raw_score=0.785；max_score=1.0 |
| 22 | GPT-5.6 Luna | openai | 78.4 | model_id=gpt-5.6-luna；raw_score=0.784；max_score=1.0 |
| 23 | GPT-5 | openai | 78.4 | model_id=gpt-5-2025-08-07；raw_score=0.784；max_score=1.0 |
| 24 | MiniMax M3 | minimax | 78.1 | model_id=minimax-m3；raw_score=0.781；max_score=1.0 |
| 25 | MiMo-V2.5 | xiaomi | 77.9 | model_id=mimo-v2.5；raw_score=0.779；max_score=1.0 |
| 26 | Claude Opus 4.6 | anthropic | 77.3 | model_id=claude-opus-4-6；raw_score=0.773；max_score=1.0 |
| 27 | Qwen3.5-122B-A10B | qwen | 76.9 | model_id=qwen3.5-122b-a10b；raw_score=0.769；max_score=1.0 |
| 28 | Gemma 4 31B | google | 76.9 | model_id=gemma-4-31b-it；raw_score=0.769；max_score=1.0 |
| 29 | Gemini 3.1 Flash-Lite | google | 76.8 | model_id=gemini-3.1-flash-lite-preview；raw_score=0.768；max_score=1.0 |
| 30 | GPT-5.4 mini | openai | 76.6 | model_id=gpt-5.4-mini；raw_score=0.766；max_score=1.0 |

---

### LLM Stats 基准榜 · MATH

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=math，全站 142 条，本次取回 142 条，按模型名去重后 68 个模型，本表取前 30）。HF 侧无同基准榜（补充）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | o3-mini | openai | 97.9 | model_id=o3-mini；raw_score=0.979；max_score=1.0 |
| 2 | o1 | openai | 96.4 | model_id=o1-2024-12-17；raw_score=0.964；max_score=1.0 |
| 3 | Mistral Large 3 | mistral | 90.4 | model_id=mistral-large-3-2509；raw_score=0.904；max_score=1.0 |
| 4 | MiniStral 3 (14B Instruct 2512) | mistral | 90.4 | model_id=ministral-3-14b-instruct-2512；raw_score=0.904；max_score=1.0 |
| 5 | Gemini 2.0 Flash | google | 89.7 | model_id=gemini-2.0-flash；raw_score=0.897；max_score=1.0 |
| 6 | Kimi K2 0905 | moonshotai | 89.1 | model_id=kimi-k2-0905；raw_score=0.891；max_score=1.0 |
| 7 | Gemma 3 27B | google | 89 | model_id=gemma-3-27b-it；raw_score=0.89；max_score=1.0 |
| 8 | Gemini 2.0 Flash-Lite | google | 86.8 | model_id=gemini-2.0-flash-lite；raw_score=0.868；max_score=1.0 |
| 9 | Gemini 1.5 Pro | google | 86.5 | model_id=gemini-1.5-pro；raw_score=0.865；max_score=1.0 |
| 10 | MiMo-V2.5-Pro | xiaomi | 86.2 | model_id=mimo-v2.5-pro；raw_score=0.862；max_score=1.0 |
| 11 | o1-preview | openai | 85.5 | model_id=o1-preview；raw_score=0.855；max_score=1.0 |
| 12 | GPT-5 | openai | 84.7 | model_id=gpt-5-2025-08-07；raw_score=0.847；max_score=1.0 |
| 13 | Gemma 3 12B | google | 83.8 | model_id=gemma-3-12b-it；raw_score=0.838；max_score=1.0 |
| 14 | Qwen2.5 72B Instruct | qwen | 83.1 | model_id=qwen-2.5-72b-instruct；raw_score=0.831；max_score=1.0 |
| 15 | Qwen2.5 32B Instruct | qwen | 83.1 | model_id=qwen-2.5-32b-instruct；raw_score=0.831；max_score=1.0 |
| 16 | Qwen2.5 VL 32B Instruct | qwen | 82.2 | model_id=qwen2.5-vl-32b；raw_score=0.822；max_score=1.0 |
| 17 | Phi 4 | microsoft | 80.4 | model_id=phi-4；raw_score=0.804；max_score=1.0 |
| 18 | Qwen2.5 14B Instruct | qwen | 80 | model_id=qwen-2.5-14b-instruct；raw_score=0.8；max_score=1.0 |
| 19 | Claude 3.5 Sonnet | anthropic | 78.3 | model_id=claude-3-5-sonnet-20241022；raw_score=0.783；max_score=1.0 |
| 20 | Gemini 1.5 Flash | google | 77.9 | model_id=gemini-1.5-flash；raw_score=0.779；max_score=1.0 |
| 21 | Llama 3.3 70B Instruct | meta | 77 | model_id=llama-3.3-70b-instruct；raw_score=0.77；max_score=1.0 |
| 22 | GPT-4o | openai | 76.6 | model_id=gpt-4o-2024-05-13；raw_score=0.766；max_score=1.0 |
| 23 | Nova Pro | amazon | 76.6 | model_id=nova-pro；raw_score=0.766；max_score=1.0 |
| 24 | Grok-2 | xai | 76.1 | model_id=grok-2；raw_score=0.761；max_score=1.0 |
| 25 | Gemma 3 4B | google | 75.6 | model_id=gemma-3-4b-it；raw_score=0.756；max_score=1.0 |
| 26 | Qwen2.5 7B Instruct | qwen | 75.5 | model_id=qwen-2.5-7b-instruct；raw_score=0.755；max_score=1.0 |
| 27 | DeepSeek-V2.5 | deepseek | 74.7 | model_id=deepseek-v2.5；raw_score=0.747；max_score=1.0 |
| 28 | Llama 3.1 405B Instruct | meta | 73.8 | model_id=llama-3.1-405b-instruct；raw_score=0.738；max_score=1.0 |
| 29 | Nova Lite | amazon | 73.3 | model_id=nova-lite；raw_score=0.733；max_score=1.0 |
| 30 | Grok-2 mini | xai | 73 | model_id=grok-2-mini；raw_score=0.73；max_score=1.0 |

---

### LLM Stats 基准榜 · BFCL v4（函数调用）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=bfcl-v4，全站 48 条，本次取回 48 条，按模型名去重后 24 个模型，本表取前 24）。★补缺口：HF 侧无含分数的函数调用官方榜。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.7 Max | qwen | 75 | model_id=qwen3.7-max；raw_score=0.75；max_score=1.0 |
| 2 | Ling 3.0 Flash | inclusionai | 73 | model_id=ling-3.0-flash；raw_score=0.73；max_score=1.0 |
| 3 | Qwen3.7-Plus | qwen | 72.9 | model_id=qwen3.7-plus；raw_score=0.729；max_score=1.0 |
| 4 | Qwen3.5-397B-A17B | qwen | 72.9 | model_id=qwen3.5-397b-a17b；raw_score=0.729；max_score=1.0 |
| 5 | Qwen3.5-122B-A10B | qwen | 72.2 | model_id=qwen3.5-122b-a10b；raw_score=0.722；max_score=1.0 |
| 6 | LFM3-1.7B | liquid | 71.39 | model_id=lfm3-1.7b；raw_score=0.7139；max_score=1.0 |
| 7 | Qwen3.5-27B | qwen | 68.5 | model_id=qwen3.5-27b；raw_score=0.685；max_score=1.0 |
| 8 | Qwen3 Max Thinking | qwen | 67.7 | model_id=qwen3-max-thinking；raw_score=0.677；max_score=1.0 |
| 9 | Qwen3.5-35B-A3B | qwen | 67.3 | model_id=qwen3.5-35b-a3b；raw_score=0.673；max_score=1.0 |
| 10 | Qwen3.5-9B | qwen | 66.1 | model_id=qwen3.5-9b；raw_score=0.661；max_score=1.0 |
| 11 | K2 Horizon 3.7B | ifm | 64.6 | model_id=k2-horizon-3.7b；raw_score=0.646；max_score=1.0 |
| 12 | Nova 2 Pro | amazon | 61.6 | model_id=nova-2-pro；raw_score=0.616；max_score=1.0 |
| 13 | IBM Granite 4.2 30B | ibm | 61.39 | model_id=granite-4.2-30b；raw_score=0.6139；max_score=1.0 |
| 14 | Nova 2 Lite | amazon | 60.3 | model_id=nova-2-lite；raw_score=0.603；max_score=1.0 |
| 15 | Nova 2 Omni | amazon | 58.3 | model_id=nova-2-omni；raw_score=0.583；max_score=1.0 |
| 16 | Seed 1.8 | bytedance | 57.2 | model_id=seed-1.8；raw_score=0.572；max_score=1.0 |
| 17 | LFM2.5-2.6B | liquid | 56.88 | model_id=lfm-2.5-2.6b；raw_score=0.5688；max_score=1.0 |
| 18 | IBM Granite 4.2 3B | ibm | 52.41 | model_id=granite-4.2-3b；raw_score=0.5241；max_score=1.0 |
| 19 | IBM Granite 4.2 8B | ibm | 52.39 | model_id=granite-4.2-8b；raw_score=0.5239；max_score=1.0 |
| 20 | Qwen3.5-4B | qwen | 50.3 | model_id=qwen3.5-4b；raw_score=0.503；max_score=1.0 |
| 21 | Qwen3.5-2B | qwen | 43.6 | model_id=qwen3.5-2b；raw_score=0.436；max_score=1.0 |
| 22 | LFM2.5-VL-3B | liquid | 32.5 | model_id=lfm-2.5-vl-3b；raw_score=0.325；max_score=1.0 |
| 23 | K2 Horizon 0.9B | ifm | 28 | model_id=k2-horizon-0.9b；raw_score=0.28；max_score=1.0 |
| 24 | Qwen3.5-0.8B | qwen | 25.3 | model_id=qwen3.5-0.8b；raw_score=0.253；max_score=1.0 |

---

### LLM Stats 基准榜 · tau2-bench Retail

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=tau2-retail，全站 84 条，本次取回 84 条，按模型名去重后 28 个模型，本表取前 28）。★补缺口：工具调用 Agent 真实场景。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 4.6 | anthropic | 91.9 | model_id=claude-opus-4-6；raw_score=0.919；max_score=1.0 |
| 2 | Claude Sonnet 4.6 | anthropic | 91.7 | model_id=claude-sonnet-4-6；raw_score=0.917；max_score=1.0 |
| 3 | Claude Opus 4.5 | anthropic | 88.9 | model_id=claude-opus-4-5-20251101；raw_score=0.889；max_score=1.0 |
| 4 | LongCat-Flash-Thinking-2601 | meituan | 88.6 | model_id=longcat-flash-thinking-2601；raw_score=0.886；max_score=1.0 |
| 5 | Muse Glimmer-30B | meta | 87.1 | model_id=muse-glimmer-30b；raw_score=0.871；max_score=1.0 |
| 6 | Claude Haiku 4.5 | anthropic | 83.2 | model_id=claude-haiku-4-5-20251001；raw_score=0.832；max_score=1.0 |
| 7 | GPT-5.2 | openai | 82 | model_id=gpt-5.2-2025-12-11；raw_score=0.82；max_score=1.0 |
| 8 | GPT-5 | openai | 81.1 | model_id=gpt-5-2025-08-07；raw_score=0.811；max_score=1.0 |
| 9 | o3 | openai | 80.2 | model_id=o3-2025-04-16；raw_score=0.802；max_score=1.0 |
| 10 | Nova 2 Omni | amazon | 78.3 | model_id=nova-2-omni；raw_score=0.783；max_score=1.0 |
| 11 | EXAONE 4.5 33B | lg | 77.9 | model_id=exaone-4.5-33b；raw_score=0.779；max_score=1.0 |
| 12 | GPT-5.1 Thinking | openai | 77.9 | model_id=gpt-5.1-thinking-2025-11-12；raw_score=0.779；max_score=1.0 |
| 13 | GPT-5.1 | openai | 77.9 | model_id=gpt-5.1-2025-11-13；raw_score=0.779；max_score=1.0 |
| 14 | GPT-5.1 Instant | openai | 77.9 | model_id=gpt-5.1-instant-2025-11-12；raw_score=0.779；max_score=1.0 |
| 15 | Nova 2 Pro | amazon | 77.7 | model_id=nova-2-pro；raw_score=0.777；max_score=1.0 |
| 16 | Nova 2 Lite | amazon | 76.5 | model_id=nova-2-lite；raw_score=0.765；max_score=1.0 |
| 17 | LongCat-Flash-Lite | meituan | 73.1 | model_id=longcat-flash-lite；raw_score=0.731；max_score=1.0 |
| 18 | Qwen3-235B-A22B-Thinking-2507 | qwen | 71.9 | model_id=qwen3-235b-a22b-thinking-2507；raw_score=0.719；max_score=1.0 |
| 19 | LongCat-Flash-Thinking | meituan | 71.5 | model_id=longcat-flash-thinking；raw_score=0.715；max_score=1.0 |
| 20 | Qwen3-235B-A22B-Instruct-2507 | qwen | 71.3 | model_id=qwen3-235b-a22b-instruct-2507；raw_score=0.713；max_score=1.0 |
| 21 | LongCat-Flash-Chat | meituan | 71.27 | model_id=longcat-flash-chat；raw_score=0.7127；max_score=1.0 |
| 22 | Kimi K2 Instruct | moonshotai | 70.6 | model_id=kimi-k2-instruct；raw_score=0.706；max_score=1.0 |
| 23 | Kimi K2-Instruct-0905 | moonshotai | 70.6 | model_id=kimi-k2-instruct-0905；raw_score=0.706；max_score=1.0 |
| 24 | Qwen3-Next-80B-A3B-Thinking | qwen | 67.8 | model_id=qwen3-next-80b-a3b-thinking；raw_score=0.678；max_score=1.0 |
| 25 | GPT-4o | openai | 63.4 | model_id=gpt-4o-2024-08-06；raw_score=0.634；max_score=1.0 |
| 26 | Nemotron 3 Super (120B A12B) | nvidia | 62.83 | model_id=nemotron-3-super-120b-a12b；raw_score=0.6283；max_score=1.0 |
| 27 | Qwen3-Next-80B-A3B-Instruct | qwen | 57.3 | model_id=qwen3-next-80b-a3b-instruct；raw_score=0.573；max_score=1.0 |
| 28 | Nemotron 3 Nano (30B A3B) | nvidia | 56.9 | model_id=nemotron-3-nano-30b-a3b；raw_score=0.569；max_score=1.0 |

---

### LLM Stats 基准榜 · tau3-bench Banking

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=tau3-banking，全站 63 条，本次取回 63 条，按模型名去重后 21 个模型，本表取前 21）。★补缺口：金融域工具调用 Agent。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Ling 3.0 Flash Fin | inclusionai | 41 | model_id=ling-3.0-flash-fin；raw_score=0.41；max_score=1.0 |
| 2 | Inkling 2 Small | thinking-machines | 40.4 | model_id=inkling-2-small；raw_score=0.404；max_score=1.0 |
| 3 | Beam 1.0 | reflection | 36.1 | model_id=beam-1.0-501b-a23b；raw_score=0.361；max_score=1.0 |
| 4 | K2 Horizon 375B-A23B | ifm | 34 | model_id=k2-horizon-375b-a23b；raw_score=0.34；max_score=1.0 |
| 5 | Grok 4.5 | xai | 33 | model_id=grok-4.5；raw_score=0.33；max_score=1.0 |
| 6 | Mercury 3 | inceptionlabs | 30.24 | model_id=mercury-3；raw_score=0.3024；max_score=1.0 |
| 7 | Ling 3.0 Flash | inclusionai | 28 | model_id=ling-3.0-flash；raw_score=0.28；max_score=1.0 |
| 8 | K2 Horizon MoVA 36B-A4B | ifm | 26.8 | model_id=k2-horizon-mova-36b-a4b；raw_score=0.268；max_score=1.0 |
| 9 | K2 Horizon 7B | ifm | 25.8 | model_id=k2-horizon-7b；raw_score=0.258；max_score=1.0 |
| 10 | K2 Horizon 32B | ifm | 24.1 | model_id=k2-horizon-32b；raw_score=0.241；max_score=1.0 |
| 11 | Inkling | thinking-machines | 23.7 | model_id=inkling；raw_score=0.237；max_score=1.0 |
| 12 | Muse Glimmer-30B | meta | 23.5 | model_id=muse-glimmer-30b；raw_score=0.235；max_score=1.0 |
| 13 | Solar Pro 4 | upstage | 23 | model_id=solar-pro4；raw_score=0.23；max_score=1.0 |
| 14 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 18.88 | model_id=nemotron-3.5-super-vl-120b-a12b；raw_score=0.1888；max_score=1.0 |
| 15 | K2 Horizon 3.7B | ifm | 17.7 | model_id=k2-horizon-3.7b；raw_score=0.177；max_score=1.0 |
| 16 | Nemotron 3.5 Bolt (74B A9B 24GB) | nvidia | 17.01 | model_id=nemotron-3.5-bolt-74b-a9b-24gb；raw_score=0.1701；max_score=1.0 |
| 17 | Inkling-Small | thinking-machines | 15.5 | model_id=inkling-small；raw_score=0.155；max_score=1.0 |
| 18 | Mistral Medium 3.5 | mistral | 13.4 | model_id=mistral-medium-3-5；raw_score=0.134；max_score=1.0 |
| 19 | Nemotron Labs Dory 1.0 (4B) | nvidia | 12.89 | model_id=nemotron-labs-dory-1.0-4b；raw_score=0.1289；max_score=1.0 |
| 20 | Nemotron 3.5 Lightning (30B A3B) | nvidia | 9.28 | model_id=nemotron-3.5-lightning-30b-a3b；raw_score=0.0928；max_score=1.0 |
| 21 | LFM2.5-2.6B | liquid | 5.67 | model_id=lfm-2.5-2.6b；raw_score=0.0567；max_score=1.0 |

---

### LLM Stats 基准榜 · Arena-Hard v2

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=arena-hard-v2，全站 76 条，本次取回 76 条，按模型名去重后 19 个模型，本表取前 19）。与 HF LMArena 偏好榜口径互补。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | MiMo-V2-Flash | xiaomi | 86.2 | model_id=mimo-v2-flash；raw_score=0.862；max_score=1.0 |
| 2 | Qwen3-Next-80B-A3B-Instruct | qwen | 82.7 | model_id=qwen3-next-80b-a3b-instruct；raw_score=0.827；max_score=1.0 |
| 3 | Qwen3-235B-A22B-Thinking-2507 | qwen | 79.7 | model_id=qwen3-235b-a22b-thinking-2507；raw_score=0.797；max_score=1.0 |
| 4 | Qwen3-235B-A22B-Instruct-2507 | qwen | 79.2 | model_id=qwen3-235b-a22b-instruct-2507；raw_score=0.792；max_score=1.0 |
| 5 | Qwen3 VL 235B A22B Instruct | qwen | 77.4 | model_id=qwen3-vl-235b-a22b-instruct；raw_score=0.774；max_score=1.0 |
| 6 | Nemotron 3 Super (120B A12B) | nvidia | 73.88 | model_id=nemotron-3-super-120b-a12b；raw_score=0.7388；max_score=1.0 |
| 7 | Sarvam-105B | sarvamai | 71 | model_id=sarvam-105b；raw_score=0.71；max_score=1.0 |
| 8 | IBM Granite 4.2 30B | ibm | 67.93 | model_id=granite-4.2-30b；raw_score=0.6793；max_score=1.0 |
| 9 | Nemotron 3 Nano (30B A3B) | nvidia | 67.7 | model_id=nemotron-3-nano-30b-a3b；raw_score=0.677；max_score=1.0 |
| 10 | IBM Granite 4.2 8B | ibm | 65.19 | model_id=granite-4.2-8b；raw_score=0.6519；max_score=1.0 |
| 11 | Qwen3 VL 32B Instruct | qwen | 64.7 | model_id=qwen3-vl-32b-instruct；raw_score=0.647；max_score=1.0 |
| 12 | Qwen3-Next-80B-A3B-Thinking | qwen | 62.3 | model_id=qwen3-next-80b-a3b-thinking；raw_score=0.623；max_score=1.0 |
| 13 | Qwen3 VL 32B Thinking | qwen | 60.5 | model_id=qwen3-vl-32b-thinking；raw_score=0.605；max_score=1.0 |
| 14 | Qwen3 VL 30B A3B Instruct | qwen | 58.5 | model_id=qwen3-vl-30b-a3b-instruct；raw_score=0.585；max_score=1.0 |
| 15 | Qwen3 VL 30B A3B Thinking | qwen | 56.7 | model_id=qwen3-vl-30b-a3b-thinking；raw_score=0.567；max_score=1.0 |
| 16 | Qwen3 VL 8B Thinking | qwen | 51.1 | model_id=qwen3-vl-8b-thinking；raw_score=0.511；max_score=1.0 |
| 17 | Sarvam-30B | sarvamai | 49 | model_id=sarvam-30b；raw_score=0.49；max_score=1.0 |
| 18 | Qwen3 VL 4B Thinking | qwen | 36.8 | model_id=qwen3-vl-4b-thinking；raw_score=0.368；max_score=1.0 |
| 19 | IBM Granite 4.2 3B | ibm | 34.96 | model_id=granite-4.2-3b；raw_score=0.3496；max_score=1.0 |

---

### LLM Stats 基准榜 · ARC-AGI v2

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=arc-agi-v2，全站 57 条，本次取回 57 条，按模型名去重后 19 个模型，本表取前 19）。HF 侧无同基准榜（补充）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-6 Astra | openai | 95 | model_id=gpt-6-astra；raw_score=0.95；max_score=1.0 |
| 2 | GPT-5.5 | openai | 85 | model_id=gpt-5.5；raw_score=0.85；max_score=1.0 |
| 3 | Gemini 3.1 Pro | google | 77.1 | model_id=gemini-3.1-pro-preview；raw_score=0.771；max_score=1.0 |
| 4 | GPT-5.4 | openai | 73.3 | model_id=gpt-5.4；raw_score=0.733；max_score=1.0 |
| 5 | Gemini 3.5 Flash | google | 72.1 | model_id=gemini-3.5-flash；raw_score=0.721；max_score=1.0 |
| 6 | Claude Opus 4.6 | anthropic | 68.8 | model_id=claude-opus-4-6；raw_score=0.688；max_score=1.0 |
| 7 | Claude Sonnet 4.6 | anthropic | 58.3 | model_id=claude-sonnet-4-6；raw_score=0.583；max_score=1.0 |
| 8 | GPT-5.2 Pro | openai | 54.2 | model_id=gpt-5.2-pro-2025-12-11；raw_score=0.542；max_score=1.0 |
| 9 | GPT-5.2 | openai | 52.9 | model_id=gpt-5.2-2025-12-11；raw_score=0.529；max_score=1.0 |
| 10 | Muse Spark | meta | 42.5 | model_id=muse-spark；raw_score=0.425；max_score=1.0 |
| 11 | Inkling-Small | thinking-machines | 40.1 | model_id=inkling-small；raw_score=0.401；max_score=1.0 |
| 12 | Claude Opus 4.5 | anthropic | 37.6 | model_id=claude-opus-4-5-20251101；raw_score=0.376；max_score=1.0 |
| 13 | Gemini 3 Flash | google | 33.6 | model_id=gemini-3-flash-preview；raw_score=0.336；max_score=1.0 |
| 14 | Gemini 3 Pro | google | 31.1 | model_id=gemini-3-pro-preview；raw_score=0.311；max_score=1.0 |
| 15 | Grok-4 | xai | 15.9 | model_id=grok-4；raw_score=0.159；max_score=1.0 |
| 16 | Claude Opus 4 | anthropic | 8.6 | model_id=claude-opus-4-20250514；raw_score=0.086；max_score=1.0 |
| 17 | o3 | openai | 6.5 | model_id=o3-2025-04-16；raw_score=0.065；max_score=1.0 |
| 18 | Gemini 2.5 Pro | google | 4.9 | model_id=gemini-2.5-pro；raw_score=0.049；max_score=1.0 |
| 19 | Seed 2.0 Mini | bytedance | 1.5 | model_id=seed-2.0-mini；raw_score=0.015；max_score=1.0 |

---

### LLM Stats 基准榜 · Toolathlon（工具编排）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=toolathlon，全站 126 条，本次取回 126 条，按模型名去重后 41 个模型，本表取前 30）。与 HF 官方榜 hkust-nlp-toolathlon 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GLM-5.3-Flash | zai-org | 78.4 | model_id=glm-5.3-flash；raw_score=0.784；max_score=1.0 |
| 2 | Muse Spark 1.1 | meta | 75.6 | model_id=muse-spark-1.1；raw_score=0.756；max_score=1.0 |
| 3 | Hy4 preview | tencent | 74.1 | model_id=hy4-preview；raw_score=0.741；max_score=1.0 |
| 4 | DeepSeek-V4-Pro-0813 | deepseek | 74.1 | model_id=deepseek-v4-pro-0813；raw_score=0.741；max_score=1.0 |
| 5 | Qwen3.8 Flash | qwen | 73.5 | model_id=qwen3.8-flash；raw_score=0.735；max_score=1.0 |
| 6 | Qwen3.8-Flash-Next | qwen | 73.5 | model_id=qwen3.8-flash-next；raw_score=0.735；max_score=1.0 |
| 7 | Kimi K3 | moonshotai | 73.2 | model_id=kimi-k3；raw_score=0.732；max_score=1.0 |
| 8 | GLM-5.3 | zai-org | 73 | model_id=glm-5.3；raw_score=0.73；max_score=1.0 |
| 9 | Qwen3.8 Max | qwen | 72.5 | model_id=qwen3.8-max；raw_score=0.725；max_score=1.0 |
| 10 | DeepSeek-V4-Flash-0731 | deepseek | 70.3 | model_id=deepseek-v4-flash-0731；raw_score=0.703；max_score=1.0 |
| 11 | Claude Opus 4.8 | anthropic | 59.9 | model_id=claude-opus-4-8；raw_score=0.599；max_score=1.0 |
| 12 | GPT-5.6 Sol | openai | 58 | model_id=gpt-5.6-sol；raw_score=0.58；max_score=1.0 |
| 13 | Gemini 3.5 Flash | google | 56.5 | model_id=gemini-3.5-flash；raw_score=0.565；max_score=1.0 |
| 14 | GPT-5.5 | openai | 55.6 | model_id=gpt-5.5；raw_score=0.556；max_score=1.0 |
| 15 | GPT-5.4 | openai | 54.6 | model_id=gpt-5.4；raw_score=0.546；max_score=1.0 |
| 16 | Inkling-Small | thinking-machines | 54.4 | model_id=inkling-small；raw_score=0.544；max_score=1.0 |
| 17 | Claude Sonnet 5 | anthropic | 54.3 | model_id=claude-sonnet-5；raw_score=0.543；max_score=1.0 |
| 18 | GPT-5.6 Luna | openai | 53.4 | model_id=gpt-5.6-luna；raw_score=0.534；max_score=1.0 |
| 19 | GPT-5.6 Terra | openai | 53.1 | model_id=gpt-5.6-terra；raw_score=0.531；max_score=1.0 |
| 20 | DeepSeek-V4-Pro-Max | deepseek | 51.8 | model_id=deepseek-v4-pro-max；raw_score=0.518；max_score=1.0 |
| 21 | Seed 2.1 Pro | bytedance | 50.6 | model_id=seed-2.1-pro；raw_score=0.506；max_score=1.0 |
| 22 | Kimi K2.6 | moonshotai | 50 | model_id=kimi-k2.6；raw_score=0.5；max_score=1.0 |
| 23 | Laguna S 2.1 | poolside | 49.7 | model_id=laguna-s-2.1；raw_score=0.497；max_score=1.0 |
| 24 | Gemini 3 Flash | google | 49.4 | model_id=gemini-3-flash-preview；raw_score=0.494；max_score=1.0 |
| 25 | Seed 2.1 Turbo | bytedance | 49.1 | model_id=seed-2.1-turbo；raw_score=0.491；max_score=1.0 |
| 26 | Hy3 | tencent | 48.5 | model_id=hy3；raw_score=0.485；max_score=1.0 |
| 27 | GLM-5.2 | zai-org | 48.2 | model_id=glm-5.2；raw_score=0.482；max_score=1.0 |
| 28 | DeepSeek-V4-Flash-Max | deepseek | 47.8 | model_id=deepseek-v4-flash-max；raw_score=0.478；max_score=1.0 |
| 29 | GPT-5.2 | openai | 46.3 | model_id=gpt-5.2-2025-12-11；raw_score=0.463；max_score=1.0 |
| 30 | MiniMax M2.7 | minimax | 46.3 | model_id=minimax-m2.7；raw_score=0.463；max_score=1.0 |

---

### LLM Stats 基准榜 · Terminal-Bench 2.0

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=terminal-bench-2，全站 212 条，本次取回 200 条，按模型名去重后 49 个模型，本表取前 30）。与 HF 官方榜 harborframework-terminal-bench-2-0 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-5.5 | openai | 82.7 | model_id=gpt-5.5；raw_score=0.827；max_score=1.0 |
| 2 | Claude Mythos Preview | anthropic | 82 | model_id=claude-mythos-preview；raw_score=0.82；max_score=1.0 |
| 3 | Claude Sonnet 5 | anthropic | 80.4 | model_id=claude-sonnet-5；raw_score=0.804；max_score=1.0 |
| 4 | GPT-5.3 Codex | openai | 77.3 | model_id=gpt-5.3-codex；raw_score=0.773；max_score=1.0 |
| 5 | Gemini 3.5 Flash | google | 76.2 | model_id=gemini-3.5-flash；raw_score=0.762；max_score=1.0 |
| 6 | GPT-5.4 | openai | 75.1 | model_id=gpt-5.4；raw_score=0.751；max_score=1.0 |
| 7 | Claude Opus 4.8 | anthropic | 74.6 | model_id=claude-opus-4-8；raw_score=0.746；max_score=1.0 |
| 8 | Qwen3.7-Plus | qwen | 70.3 | model_id=qwen3.7-plus；raw_score=0.703；max_score=1.0 |
| 9 | Qwen3.7 Max | qwen | 69.7 | model_id=qwen3.7-max；raw_score=0.697；max_score=1.0 |
| 10 | Claude Opus 4.7 | anthropic | 69.4 | model_id=claude-opus-4-7；raw_score=0.694；max_score=1.0 |
| 11 | GLM-5.1 | zai-org | 69 | model_id=glm-5.1；raw_score=0.69；max_score=1.0 |
| 12 | Gemini 3.1 Pro | google | 68.5 | model_id=gemini-3.1-pro-preview；raw_score=0.685；max_score=1.0 |
| 13 | MiMo-V2.5-Pro | xiaomi | 68.4 | model_id=mimo-v2.5-pro；raw_score=0.684；max_score=1.0 |
| 14 | DeepSeek-V4-Pro-Max | deepseek | 67.9 | model_id=deepseek-v4-pro-max；raw_score=0.679；max_score=1.0 |
| 15 | Kimi K2.6 | moonshotai | 66.7 | model_id=kimi-k2.6；raw_score=0.667；max_score=1.0 |
| 16 | MiMo-V2.5 | xiaomi | 65.8 | model_id=mimo-v2.5；raw_score=0.658；max_score=1.0 |
| 17 | Claude Opus 4.6 | anthropic | 65.4 | model_id=claude-opus-4-6；raw_score=0.654；max_score=1.0 |
| 18 | GPT-5.2 Codex | openai | 64 | model_id=gpt-5.2-codex；raw_score=0.64；max_score=1.0 |
| 19 | Qwen3.6 Plus | qwen | 61.6 | model_id=qwen3.6-plus；raw_score=0.616；max_score=1.0 |
| 20 | GPT-5.4 mini | openai | 60 | model_id=gpt-5.4-mini；raw_score=0.6；max_score=1.0 |
| 21 | Qwen3.6-27B | qwen | 59.3 | model_id=qwen3.6-27b；raw_score=0.593；max_score=1.0 |
| 22 | Claude Opus 4.5 | anthropic | 59.3 | model_id=claude-opus-4-5-20251101；raw_score=0.593；max_score=1.0 |
| 23 | Claude Sonnet 4.6 | anthropic | 59.1 | model_id=claude-sonnet-4-6；raw_score=0.591；max_score=1.0 |
| 24 | Muse Spark | meta | 59 | model_id=muse-spark；raw_score=0.59；max_score=1.0 |
| 25 | MiMo-V2-Pro | xiaomi | 57.1 | model_id=mimo-v2-pro；raw_score=0.571；max_score=1.0 |
| 26 | MiniMax M2.7 | minimax | 57 | model_id=minimax-m2.7；raw_score=0.57；max_score=1.0 |
| 27 | DeepSeek-V4-Flash-Max | deepseek | 56.9 | model_id=deepseek-v4-flash-max；raw_score=0.569；max_score=1.0 |
| 28 | DeepSeek-V4-Flash-0423 | deepseek | 56.6 | model_id=deepseek-v4-flash-0423；raw_score=0.566；max_score=1.0 |
| 29 | GLM-5 | zai-org | 56.2 | model_id=glm-5；raw_score=0.562；max_score=1.0 |
| 30 | MAI-Code-1-Flash | microsoft | 54.8 | model_id=mai-code-1-flash；raw_score=0.548；max_score=1.0 |

---

### LLM Stats 基准榜 · ScreenSpot Pro（GUI 定位）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=screenspot-pro，全站 108 条，本次取回 108 条，按模型名去重后 27 个模型，本表取前 27）。与 HF 官方榜 likaixin-screenspot-pro 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-6 Astra | openai | 92.7 | model_id=gpt-6-astra；raw_score=0.927；max_score=1.0 |
| 2 | Claude Opus 4.8 | anthropic | 87.9 | model_id=claude-opus-4-8；raw_score=0.879；max_score=1.0 |
| 3 | GPT-5.2 | openai | 86.3 | model_id=gpt-5.2-2025-12-11；raw_score=0.863；max_score=1.0 |
| 4 | Qwen3.8 Max | qwen | 84.5 | model_id=qwen3.8-max；raw_score=0.845；max_score=1.0 |
| 5 | Muse Spark | meta | 84.1 | model_id=muse-spark；raw_score=0.841；max_score=1.0 |
| 6 | Qwen3.7-Plus | qwen | 79 | model_id=qwen3.7-plus；raw_score=0.79；max_score=1.0 |
| 7 | Muse Glimmer-30B | meta | 75.4 | model_id=muse-glimmer-30b；raw_score=0.754；max_score=1.0 |
| 8 | Gemini 3 Pro | google | 72.7 | model_id=gemini-3-pro-preview；raw_score=0.727；max_score=1.0 |
| 9 | Qwen3.5-122B-A10B | qwen | 70.4 | model_id=qwen3.5-122b-a10b；raw_score=0.704；max_score=1.0 |
| 10 | Qwen3.5-27B | qwen | 70.3 | model_id=qwen3.5-27b；raw_score=0.703；max_score=1.0 |
| 11 | Gemini 3 Flash | google | 69.1 | model_id=gemini-3-flash-preview；raw_score=0.691；max_score=1.0 |
| 12 | Qwen3.5-35B-A3B | qwen | 68.6 | model_id=qwen3.5-35b-a3b；raw_score=0.686；max_score=1.0 |
| 13 | Qwen3.6 Plus | qwen | 68.2 | model_id=qwen3.6-plus；raw_score=0.682；max_score=1.0 |
| 14 | Qwen3 VL 235B A22B Instruct | qwen | 62 | model_id=qwen3-vl-235b-a22b-instruct；raw_score=0.62；max_score=1.0 |
| 15 | Qwen3 VL 235B A22B Thinking | qwen | 61.8 | model_id=qwen3-vl-235b-a22b-thinking；raw_score=0.618；max_score=1.0 |
| 16 | Qwen3 VL 30B A3B Instruct | qwen | 60.5 | model_id=qwen3-vl-30b-a3b-instruct；raw_score=0.605；max_score=1.0 |
| 17 | Qwen3 VL 4B Instruct | qwen | 59.5 | model_id=qwen3-vl-4b-instruct；raw_score=0.595；max_score=1.0 |
| 18 | Qwen3 VL 32B Instruct | qwen | 57.9 | model_id=qwen3-vl-32b-instruct；raw_score=0.579；max_score=1.0 |
| 19 | Qwen3 VL 30B A3B Thinking | qwen | 57.3 | model_id=qwen3-vl-30b-a3b-thinking；raw_score=0.573；max_score=1.0 |
| 20 | Qwen3 VL 32B Thinking | qwen | 57.1 | model_id=qwen3-vl-32b-thinking；raw_score=0.571；max_score=1.0 |
| 21 | LFM3-VL-2B | liquid | 55.5 | model_id=lfm3-vl-2b；raw_score=0.555；max_score=1.0 |
| 22 | Qwen3 VL 8B Instruct | qwen | 54.6 | model_id=qwen3-vl-8b-instruct；raw_score=0.546；max_score=1.0 |
| 23 | Qwen3 VL 4B Thinking | qwen | 49.2 | model_id=qwen3-vl-4b-thinking；raw_score=0.492；max_score=1.0 |
| 24 | Qwen3 VL 8B Thinking | qwen | 46.6 | model_id=qwen3-vl-8b-thinking；raw_score=0.466；max_score=1.0 |
| 25 | Qwen2.5 VL 72B Instruct | qwen | 43.6 | model_id=qwen2.5-vl-72b；raw_score=0.436；max_score=1.0 |
| 26 | Qwen2.5 VL 32B Instruct | qwen | 39.4 | model_id=qwen2.5-vl-32b；raw_score=0.394；max_score=1.0 |
| 27 | Qwen2.5 VL 7B Instruct | qwen | 29 | model_id=qwen2.5-vl-7b；raw_score=0.29；max_score=1.0 |

---

### LLM Stats 基准榜 · GSM8K

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=gsm8k，全站 96 条，本次取回 96 条，按模型名去重后 47 个模型，本表取前 30）。与 HF 官方榜 openai-gsm8k 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | MiMo-V2.5-Pro | xiaomi | 99.6 | model_id=mimo-v2.5-pro；raw_score=0.996；max_score=1.0 |
| 2 | Kimi K2 Instruct | moonshotai | 97.3 | model_id=kimi-k2-instruct；raw_score=0.973；max_score=1.0 |
| 3 | o1 | openai | 97.1 | model_id=o1-2024-12-17；raw_score=0.971；max_score=1.0 |
| 4 | GPT-4.5 | openai | 97 | model_id=gpt-4.5；raw_score=0.97；max_score=1.0 |
| 5 | Llama 3.1 405B Instruct | meta | 96.8 | model_id=llama-3.1-405b-instruct；raw_score=0.968；max_score=1.0 |
| 6 | Claude 3.5 Sonnet | anthropic | 96.4 | model_id=claude-3-5-sonnet-20241022；raw_score=0.964；max_score=1.0 |
| 7 | Qwen2.5 32B Instruct | qwen | 95.9 | model_id=qwen-2.5-32b-instruct；raw_score=0.959；max_score=1.0 |
| 8 | Gemma 3 27B | google | 95.9 | model_id=gemma-3-27b-it；raw_score=0.959；max_score=1.0 |
| 9 | Qwen2.5 72B Instruct | qwen | 95.8 | model_id=qwen-2.5-72b-instruct；raw_score=0.958；max_score=1.0 |
| 10 | DeepSeek-V2.5 | deepseek | 95.1 | model_id=deepseek-v2.5；raw_score=0.951；max_score=1.0 |
| 11 | Claude 3 Opus | anthropic | 95 | model_id=claude-3-opus-20240229；raw_score=0.95；max_score=1.0 |
| 12 | Qwen2.5 14B Instruct | qwen | 94.8 | model_id=qwen-2.5-14b-instruct；raw_score=0.948；max_score=1.0 |
| 13 | Nova Pro | amazon | 94.8 | model_id=nova-pro；raw_score=0.948；max_score=1.0 |
| 14 | Nova Lite | amazon | 94.5 | model_id=nova-lite；raw_score=0.945；max_score=1.0 |
| 15 | Gemma 3 12B | google | 94.4 | model_id=gemma-3-12b-it；raw_score=0.944；max_score=1.0 |
| 16 | Qwen3 235B A22B | qwen | 94.39 | model_id=qwen3-235b-a22b；raw_score=0.9439；max_score=1.0 |
| 17 | Mistral Large 2 | mistral | 93 | model_id=mistral-large-2-2407；raw_score=0.93；max_score=1.0 |
| 18 | Claude 3 Sonnet | anthropic | 92.3 | model_id=claude-3-sonnet-20240229；raw_score=0.923；max_score=1.0 |
| 19 | Nova Micro | amazon | 92.3 | model_id=nova-micro；raw_score=0.923；max_score=1.0 |
| 20 | Kimi K2 Base | moonshotai | 92.1 | model_id=kimi-k2-base；raw_score=0.921；max_score=1.0 |
| 21 | Qwen2.5 7B Instruct | qwen | 91.6 | model_id=qwen-2.5-7b-instruct；raw_score=0.916；max_score=1.0 |
| 22 | Llama 3.1 Nemotron 70B Instruct | nvidia | 91.43 | model_id=llama-3.1-nemotron-70b-instruct；raw_score=0.9143；max_score=1.0 |
| 23 | Qwen2.5-Coder 32B Instruct | qwen | 91.1 | model_id=qwen-2.5-coder-32b-instruct；raw_score=0.911；max_score=1.0 |
| 24 | Qwen2 72B Instruct | qwen | 91.1 | model_id=qwen2-72b-instruct；raw_score=0.911；max_score=1.0 |
| 25 | Gemini 1.5 Pro | google | 90.8 | model_id=gemini-1.5-pro；raw_score=0.908；max_score=1.0 |
| 26 | Grok-1.5 | xai | 90 | model_id=grok-1.5；raw_score=0.9；max_score=1.0 |
| 27 | Gemma 3 4B | google | 89.2 | model_id=gemma-3-4b-it；raw_score=0.892；max_score=1.0 |
| 28 | Claude 3 Haiku | anthropic | 88.9 | model_id=claude-3-haiku-20240307；raw_score=0.889；max_score=1.0 |
| 29 | Qwen2.5-Omni-7B | qwen | 88.7 | model_id=qwen2.5-omni-7b；raw_score=0.887；max_score=1.0 |
| 30 | Phi-3.5-MoE-instruct | microsoft | 88.7 | model_id=phi-3.5-moe-instruct；raw_score=0.887；max_score=1.0 |

---

### LLM Stats 基准榜 · MMMU

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=mmmu，全站 330 条，本次取回 200 条，按模型名去重后 40 个模型，本表取前 30）。与 HF MMMU-Pro 同族（不同拆分）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.6 Plus | qwen | 86 | model_id=qwen3.6-plus；raw_score=0.86；max_score=1.0 |
| 2 | GPT-5.1 Thinking | openai | 85.4 | model_id=gpt-5.1-thinking-2025-11-12；raw_score=0.854；max_score=1.0 |
| 3 | GPT-5.1 | openai | 85.4 | model_id=gpt-5.1-2025-11-13；raw_score=0.854；max_score=1.0 |
| 4 | GPT-5.1 Instant | openai | 85.4 | model_id=gpt-5.1-instant-2025-11-12；raw_score=0.854；max_score=1.0 |
| 5 | GPT-5 | openai | 84.2 | model_id=gpt-5-2025-08-07；raw_score=0.842；max_score=1.0 |
| 6 | Qwen3.5-122B-A10B | qwen | 83.9 | model_id=qwen3.5-122b-a10b；raw_score=0.839；max_score=1.0 |
| 7 | Seed 1.8 | bytedance | 83.4 | model_id=seed-1.8；raw_score=0.834；max_score=1.0 |
| 8 | Qwen3.6-27B | qwen | 82.9 | model_id=qwen3.6-27b；raw_score=0.829；max_score=1.0 |
| 9 | o3 | openai | 82.9 | model_id=o3-2025-04-16；raw_score=0.829；max_score=1.0 |
| 10 | Qwen3.5-27B | qwen | 82.3 | model_id=qwen3.5-27b；raw_score=0.823；max_score=1.0 |
| 11 | Gemini 2.5 Pro Preview 06-05 | google | 82 | model_id=gemini-2.5-pro-preview-06-05；raw_score=0.82；max_score=1.0 |
| 12 | Qwen3.6-35B-A3B | qwen | 81.7 | model_id=qwen3.6-35b-a3b；raw_score=0.817；max_score=1.0 |
| 13 | o4-mini | openai | 81.6 | model_id=o4-mini；raw_score=0.816；max_score=1.0 |
| 14 | Qwen3.5-35B-A3B | qwen | 81.4 | model_id=qwen3.5-35b-a3b；raw_score=0.814；max_score=1.0 |
| 15 | Seed 2.0 Mini | bytedance | 79.7 | model_id=seed-2.0-mini；raw_score=0.797；max_score=1.0 |
| 16 | Gemini 2.5 Flash | google | 79.7 | model_id=gemini-2.5-flash；raw_score=0.797；max_score=1.0 |
| 17 | Gemini 2.5 Pro | google | 79.6 | model_id=gemini-2.5-pro；raw_score=0.796；max_score=1.0 |
| 18 | EXAONE 4.5 33B | lg | 78.7 | model_id=exaone-4.5-33b；raw_score=0.787；max_score=1.0 |
| 19 | Step3-VL-10B | stepfun | 78.1 | model_id=step3-vl-10b；raw_score=0.781；max_score=1.0 |
| 20 | Grok-3 | xai | 78 | model_id=grok-3；raw_score=0.78；max_score=1.0 |
| 21 | o1 | openai | 77.6 | model_id=o1-2024-12-17；raw_score=0.776；max_score=1.0 |
| 22 | Gemini 2.0 Flash Thinking | google | 75.4 | model_id=gemini-2.0-flash-thinking；raw_score=0.754；max_score=1.0 |
| 23 | GPT-4.5 | openai | 75.2 | model_id=gpt-4.5；raw_score=0.752；max_score=1.0 |
| 24 | Command A+ | cohere | 75.1 | model_id=command-a-plus-05-2026；raw_score=0.751；max_score=1.0 |
| 25 | Claude 3.7 Sonnet | anthropic | 75 | model_id=claude-3-7-sonnet-20250219；raw_score=0.75；max_score=1.0 |
| 26 | GPT-4.1 | openai | 74.8 | model_id=gpt-4.1-2025-04-14；raw_score=0.748；max_score=1.0 |
| 27 | Claude Sonnet 4 | anthropic | 74.4 | model_id=claude-sonnet-4-20250514；raw_score=0.744；max_score=1.0 |
| 28 | Llama 4 Maverick | meta | 73.4 | model_id=llama-4-maverick；raw_score=0.734；max_score=1.0 |
| 29 | Gemini 2.5 Flash-Lite | google | 72.9 | model_id=gemini-2.5-flash-lite；raw_score=0.729；max_score=1.0 |
| 30 | GPT-4.1 mini | openai | 72.7 | model_id=gpt-4.1-mini-2025-04-14；raw_score=0.727；max_score=1.0 |

---

### LLM Stats 基准榜 · BrowseComp（联网检索）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=browsecomp，全站 225 条，本次取回 200 条，按模型名去重后 66 个模型，本表取前 30）。★补缺口：HF 侧只有 Search 偏好榜，无客观检索分。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Kimi K3.1 Pro | moonshotai | 92.1 | model_id=kimi-k3.1-pro；raw_score=0.921；max_score=1.0 |
| 2 | LongCat-2.5 | meituan | 91.9 | model_id=longcat-2.5；raw_score=0.919；max_score=1.0 |
| 3 | GPT-6 Astra | openai | 91.5 | model_id=gpt-6-astra；raw_score=0.915；max_score=1.0 |
| 4 | Kimi K3 | moonshotai | 91.2 | model_id=kimi-k3；raw_score=0.912；max_score=1.0 |
| 5 | Claude Opus 5 | anthropic | 90.8 | model_id=claude-opus-5；raw_score=0.908；max_score=1.0 |
| 6 | GPT-5.6 Sol | openai | 90.4 | model_id=gpt-5.6-sol；raw_score=0.904；max_score=1.0 |
| 7 | Inkling 2 Small | thinking-machines | 90.2 | model_id=inkling-2-small；raw_score=0.902；max_score=1.0 |
| 8 | GPT-5.5 Pro | openai | 90.1 | model_id=gpt-5.5-pro；raw_score=0.901；max_score=1.0 |
| 9 | GPT-5.6 Terra | openai | 87.5 | model_id=gpt-5.6-terra；raw_score=0.875；max_score=1.0 |
| 10 | Claude Mythos Preview | anthropic | 86.9 | model_id=claude-mythos-preview；raw_score=0.869；max_score=1.0 |
| 11 | Kimi K2.6 | moonshotai | 86.3 | model_id=kimi-k2.6；raw_score=0.863；max_score=1.0 |
| 12 | Seed 2.1 Pro | bytedance | 86.2 | model_id=seed-2.1-pro；raw_score=0.862；max_score=1.0 |
| 13 | Gemini 3.1 Pro | google | 85.9 | model_id=gemini-3.1-pro-preview；raw_score=0.859；max_score=1.0 |
| 14 | Seed 2.1 Turbo | bytedance | 84.9 | model_id=seed-2.1-turbo；raw_score=0.849；max_score=1.0 |
| 15 | Claude Sonnet 5 | anthropic | 84.7 | model_id=claude-sonnet-5；raw_score=0.847；max_score=1.0 |
| 16 | Mistral Large 4 | mistral | 84.5 | model_id=mistral-large-4；raw_score=0.845；max_score=1.0 |
| 17 | GPT-5.5 | openai | 84.4 | model_id=gpt-5.5；raw_score=0.844；max_score=1.0 |
| 18 | Claude Opus 4.8 | anthropic | 84.3 | model_id=claude-opus-4-8；raw_score=0.843；max_score=1.0 |
| 19 | Hy3 | tencent | 84.2 | model_id=hy3；raw_score=0.842；max_score=1.0 |
| 20 | Claude Opus 4.6 | anthropic | 84 | model_id=claude-opus-4-6；raw_score=0.84；max_score=1.0 |
| 21 | MiniMax M3 | minimax | 83.52 | model_id=minimax-m3；raw_score=0.8352；max_score=1.0 |
| 22 | DeepSeek-V4-Pro-Max | deepseek | 83.4 | model_id=deepseek-v4-pro-max；raw_score=0.834；max_score=1.0 |
| 23 | GPT-5.6 Luna | openai | 83.3 | model_id=gpt-5.6-luna；raw_score=0.833；max_score=1.0 |
| 24 | GPT-5.4 | openai | 82.7 | model_id=gpt-5.4；raw_score=0.827；max_score=1.0 |
| 25 | GLM-5.1 | zai-org | 79.3 | model_id=glm-5.1；raw_score=0.793；max_score=1.0 |
| 26 | Claude Opus 4.7 | anthropic | 79.3 | model_id=claude-opus-4-7；raw_score=0.793；max_score=1.0 |
| 27 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 78 | model_id=nemotron-3.5-super-vl-120b-a12b；raw_score=0.78；max_score=1.0 |
| 28 | GPT-5.2 Pro | openai | 77.9 | model_id=gpt-5.2-pro-2025-12-11；raw_score=0.779；max_score=1.0 |
| 29 | Inkling-Small | thinking-machines | 77.4 | model_id=inkling-small；raw_score=0.774；max_score=1.0 |
| 30 | Seed 2.0 Pro | bytedance | 77.3 | model_id=seed-2.0-pro；raw_score=0.773；max_score=1.0 |

---

### LLM Stats 基准榜 · MCP Atlas（MCP 工具生态）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=mcp-atlas，全站 168 条，本次取回 168 条，按模型名去重后 42 个模型，本表取前 30）。★补缺口：MCP 工具调用专榜，HF 侧无。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Muse Spark Open | meta | 89.2 | model_id=muse-spark-open；raw_score=0.892；max_score=1.0 |
| 2 | Muse Spark 1.1 | meta | 88.1 | model_id=muse-spark-1.1；raw_score=0.881；max_score=1.0 |
| 3 | Inkling 2 Small | thinking-machines | 85 | model_id=inkling-2-small；raw_score=0.85；max_score=1.0 |
| 4 | Kimi K3 | moonshotai | 84.2 | model_id=kimi-k3；raw_score=0.842；max_score=1.0 |
| 5 | Seed 2.1 Pro | bytedance | 83.8 | model_id=seed-2.1-pro；raw_score=0.838；max_score=1.0 |
| 6 | Hy4 preview | tencent | 83.7 | model_id=hy4-preview；raw_score=0.837；max_score=1.0 |
| 7 | Gemini 3.5 Flash | google | 83.6 | model_id=gemini-3.5-flash；raw_score=0.836；max_score=1.0 |
| 8 | LongCat-2.5 | meituan | 83.1 | model_id=longcat-2.5；raw_score=0.831；max_score=1.0 |
| 9 | Claude Opus 4.8 | anthropic | 82.2 | model_id=claude-opus-4-8；raw_score=0.822；max_score=1.0 |
| 10 | Beam 1.0 | reflection | 80.8 | model_id=beam-1.0-501b-a23b；raw_score=0.808；max_score=1.0 |
| 11 | Seed 2.1 Turbo | bytedance | 80.3 | model_id=seed-2.1-turbo；raw_score=0.803；max_score=1.0 |
| 12 | Inkling-Small | thinking-machines | 79.6 | model_id=inkling-small；raw_score=0.796；max_score=1.0 |
| 13 | Hy3 | tencent | 79.1 | model_id=hy3；raw_score=0.791；max_score=1.0 |
| 14 | Claude Opus 4.7 | anthropic | 77.3 | model_id=claude-opus-4-7；raw_score=0.773；max_score=1.0 |
| 15 | GLM-5.2 | zai-org | 76.8 | model_id=glm-5.2；raw_score=0.768；max_score=1.0 |
| 16 | Qwen3.7 Max | qwen | 76.4 | model_id=qwen3.7-max；raw_score=0.764；max_score=1.0 |
| 17 | Inkling | thinking-machines | 76 | model_id=inkling；raw_score=0.76；max_score=1.0 |
| 18 | Kimi K2.7 Code | moonshotai | 76 | model_id=kimi-k2.7-code；raw_score=0.76；max_score=1.0 |
| 19 | Muse Glimmer-30B | meta | 75.5 | model_id=muse-glimmer-30b；raw_score=0.755；max_score=1.0 |
| 20 | GPT-5.5 | openai | 75.3 | model_id=gpt-5.5；raw_score=0.753；max_score=1.0 |
| 21 | MiniMax M3 | minimax | 74.2 | model_id=minimax-m3；raw_score=0.742；max_score=1.0 |
| 22 | Qwen3.6 Plus | qwen | 74.1 | model_id=qwen3.6-plus；raw_score=0.741；max_score=1.0 |
| 23 | DeepSeek-V4-Pro-Max | deepseek | 73.6 | model_id=deepseek-v4-pro-max；raw_score=0.736；max_score=1.0 |
| 24 | Qwen3.7-Plus | qwen | 73.2 | model_id=qwen3.7-plus；raw_score=0.732；max_score=1.0 |
| 25 | GLM-5.1 | zai-org | 71.8 | model_id=glm-5.1；raw_score=0.718；max_score=1.0 |
| 26 | Gemini 3.1 Pro | google | 69.2 | model_id=gemini-3.1-pro-preview；raw_score=0.692；max_score=1.0 |
| 27 | DeepSeek-V4-Flash-Max | deepseek | 69 | model_id=deepseek-v4-flash-max；raw_score=0.69；max_score=1.0 |
| 28 | GLM-5 | zai-org | 67.8 | model_id=glm-5；raw_score=0.678；max_score=1.0 |
| 29 | DeepSeek-V4-Flash-0423 | deepseek | 67.4 | model_id=deepseek-v4-flash-0423；raw_score=0.674；max_score=1.0 |
| 30 | GPT-5.4 | openai | 67.2 | model_id=gpt-5.4；raw_score=0.672；max_score=1.0 |

---

### LLM Stats 基准榜 · OSWorld-Verified（GUI Agent）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=osworld-verified，全站 112 条，本次取回 112 条，按模型名去重后 28 个模型，本表取前 28）。★补缺口：整机 GUI 操作 Agent。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.8 Max | qwen | 86.1 | model_id=qwen3.8-max；raw_score=0.861；max_score=1.0 |
| 2 | Claude Fable 5 | anthropic | 85 | model_id=claude-fable-5；raw_score=0.85；max_score=1.0 |
| 3 | Qwen3.8-27B | qwen | 84.3 | model_id=qwen3.8-27b；raw_score=0.843；max_score=1.0 |
| 4 | Claude Opus 4.8 | anthropic | 83.4 | model_id=claude-opus-4-8；raw_score=0.834；max_score=1.0 |
| 5 | Gemini 3.6 Flash | google | 83 | model_id=gemini-3.6-flash；raw_score=0.83；max_score=1.0 |
| 6 | MiMo-V2.6-Pro | xiaomi | 82 | model_id=mimo-v2.6-pro；raw_score=0.82；max_score=1.0 |
| 7 | Claude Sonnet 5 | anthropic | 81.2 | model_id=claude-sonnet-5；raw_score=0.812；max_score=1.0 |
| 8 | MiMo-V2.6-Flash | xiaomi | 80.8 | model_id=mimo-v2.6-flash；raw_score=0.808；max_score=1.0 |
| 9 | Muse Spark 1.1 | meta | 80.8 | model_id=muse-spark-1.1；raw_score=0.808；max_score=1.0 |
| 10 | Muse Spark Open | meta | 80.4 | model_id=muse-spark-open；raw_score=0.804；max_score=1.0 |
| 11 | Claude Mythos Preview | anthropic | 79.6 | model_id=claude-mythos-preview；raw_score=0.796；max_score=1.0 |
| 12 | GPT-5.5 | openai | 78.7 | model_id=gpt-5.5；raw_score=0.787；max_score=1.0 |
| 13 | Gemini 3.5 Flash | google | 78.4 | model_id=gemini-3.5-flash；raw_score=0.784；max_score=1.0 |
| 14 | Claude Opus 4.7 | anthropic | 78 | model_id=claude-opus-4-7；raw_score=0.78；max_score=1.0 |
| 15 | GPT-5.4 | openai | 75 | model_id=gpt-5.4；raw_score=0.75；max_score=1.0 |
| 16 | Gemini 3.5 Flash-Lite | google | 74 | model_id=gemini-3.5-flash-lite；raw_score=0.74；max_score=1.0 |
| 17 | Qwen3.7-Plus | qwen | 73.3 | model_id=qwen3.7-plus；raw_score=0.733；max_score=1.0 |
| 18 | Kimi K2.6 | moonshotai | 73.1 | model_id=kimi-k2.6；raw_score=0.731；max_score=1.0 |
| 19 | GPT-5.4 mini | openai | 72.1 | model_id=gpt-5.4-mini；raw_score=0.721；max_score=1.0 |
| 20 | MiniMax M3 | minimax | 70.06 | model_id=minimax-m3；raw_score=0.7006；max_score=1.0 |
| 21 | Muse Glimmer-30B | meta | 65.9 | model_id=muse-glimmer-30b；raw_score=0.659；max_score=1.0 |
| 22 | GPT-5.3 Codex | openai | 64.7 | model_id=gpt-5.3-codex；raw_score=0.647；max_score=1.0 |
| 23 | Qwen3.6 Plus | qwen | 62.5 | model_id=qwen3.6-plus；raw_score=0.625；max_score=1.0 |
| 24 | Qwen3.5-122B-A10B | qwen | 58 | model_id=qwen3.5-122b-a10b；raw_score=0.58；max_score=1.0 |
| 25 | Qwen3.5-27B | qwen | 56.2 | model_id=qwen3.5-27b；raw_score=0.562；max_score=1.0 |
| 26 | Qwen3.5-35B-A3B | qwen | 54.5 | model_id=qwen3.5-35b-a3b；raw_score=0.545；max_score=1.0 |
| 27 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 51.14 | model_id=nemotron-3.5-super-vl-120b-a12b；raw_score=0.5114；max_score=1.0 |
| 28 | GPT-5.4 nano | openai | 39 | model_id=gpt-5.4-nano；raw_score=0.39；max_score=1.0 |

---

### LLM Stats 基准榜 · tau2-bench Telecom

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=tau2-telecom，全站 111 条，本次取回 111 条，按模型名去重后 37 个模型，本表取前 30）。tau2 家族补充（retail/airline/telecom 三域）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | LongCat-Flash-Thinking-2601 | meituan | 99.3 | model_id=longcat-flash-thinking-2601；raw_score=0.993；max_score=1.0 |
| 2 | Claude Opus 4.6 | anthropic | 99.3 | model_id=claude-opus-4-6；raw_score=0.993；max_score=1.0 |
| 3 | GPT-5.4 | openai | 98.9 | model_id=gpt-5.4；raw_score=0.989；max_score=1.0 |
| 4 | GPT-5.2 | openai | 98.7 | model_id=gpt-5.2-2025-12-11；raw_score=0.987；max_score=1.0 |
| 5 | Claude Opus 4.5 | anthropic | 98.2 | model_id=claude-opus-4-5-20251101；raw_score=0.982；max_score=1.0 |
| 6 | GPT-5.5 | openai | 98 | model_id=gpt-5.5；raw_score=0.98；max_score=1.0 |
| 7 | Claude Sonnet 4.6 | anthropic | 97.9 | model_id=claude-sonnet-4-6；raw_score=0.979；max_score=1.0 |
| 8 | MiMo-V2-Pro | xiaomi | 96.8 | model_id=mimo-v2-pro；raw_score=0.968；max_score=1.0 |
| 9 | GPT-5 | openai | 96.7 | model_id=gpt-5-2025-08-07；raw_score=0.967；max_score=1.0 |
| 10 | GPT-5.1 Thinking | openai | 95.6 | model_id=gpt-5.1-thinking-2025-11-12；raw_score=0.956；max_score=1.0 |
| 11 | GPT-5.1 | openai | 95.6 | model_id=gpt-5.1-2025-11-13；raw_score=0.956；max_score=1.0 |
| 12 | GPT-5.1 Instant | openai | 95.6 | model_id=gpt-5.1-instant-2025-11-12；raw_score=0.956；max_score=1.0 |
| 13 | Muse Glimmer-30B | meta | 94.1 | model_id=muse-glimmer-30b；raw_score=0.941；max_score=1.0 |
| 14 | GPT-5.4 mini | openai | 93.4 | model_id=gpt-5.4-mini；raw_score=0.934；max_score=1.0 |
| 15 | Nova 2 Pro | amazon | 92.7 | model_id=nova-2-pro；raw_score=0.927；max_score=1.0 |
| 16 | GPT-5.4 nano | openai | 92.5 | model_id=gpt-5.4-nano；raw_score=0.925；max_score=1.0 |
| 17 | Muse Spark | meta | 91.5 | model_id=muse-spark；raw_score=0.915；max_score=1.0 |
| 18 | MiniMax M2.1 | minimax | 87 | model_id=minimax-m2.1；raw_score=0.87；max_score=1.0 |
| 19 | MiniMax M2 | minimax | 87 | model_id=minimax-m2；raw_score=0.87；max_score=1.0 |
| 20 | Command A+ | cohere | 85 | model_id=command-a-plus-05-2026；raw_score=0.85；max_score=1.0 |
| 21 | LongCat-Flash-Thinking | meituan | 83.1 | model_id=longcat-flash-thinking；raw_score=0.831；max_score=1.0 |
| 22 | Claude Haiku 4.5 | anthropic | 83 | model_id=claude-haiku-4-5-20251001；raw_score=0.83；max_score=1.0 |
| 23 | Nova 2 Omni | amazon | 80 | model_id=nova-2-omni；raw_score=0.8；max_score=1.0 |
| 24 | Nova 2 Lite | amazon | 76 | model_id=nova-2-lite；raw_score=0.76；max_score=1.0 |
| 25 | LongCat-Flash-Chat | meituan | 73.68 | model_id=longcat-flash-chat；raw_score=0.7368；max_score=1.0 |
| 26 | EXAONE 4.5 33B | lg | 73 | model_id=exaone-4.5-33b；raw_score=0.73；max_score=1.0 |
| 27 | LongCat-Flash-Lite | meituan | 72.8 | model_id=longcat-flash-lite；raw_score=0.728；max_score=1.0 |
| 28 | MAI-Code-1-Flash | microsoft | 71.7 | model_id=mai-code-1-flash；raw_score=0.717；max_score=1.0 |
| 29 | Kimi K2 Instruct | moonshotai | 65.8 | model_id=kimi-k2-instruct；raw_score=0.658；max_score=1.0 |
| 30 | Kimi K2-Instruct-0905 | moonshotai | 65.8 | model_id=kimi-k2-instruct-0905；raw_score=0.658；max_score=1.0 |

---

### LLM Stats 基准榜 · SciCode（科学计算代码）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=scicode，全站 222 条，本次取回 200 条，按模型名去重后 34 个模型，本表取前 30）。★补缺口：科研代码生成。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Mistral Large 4 | mistral | 91.8 | model_id=mistral-large-4；raw_score=0.918；max_score=1.0 |
| 2 | Seed 2.1 Pro | bytedance | 59.8 | model_id=seed-2.1-pro；raw_score=0.598；max_score=1.0 |
| 3 | Gemini 3.1 Pro | google | 59 | model_id=gemini-3.1-pro-preview；raw_score=0.59；max_score=1.0 |
| 4 | Muse Spark Open | meta | 58.5 | model_id=muse-spark-open；raw_score=0.585；max_score=1.0 |
| 5 | Seed 2.1 Turbo | bytedance | 57.8 | model_id=seed-2.1-turbo；raw_score=0.578；max_score=1.0 |
| 6 | Qwen3.7 Max | qwen | 53.5 | model_id=qwen3.7-max；raw_score=0.535；max_score=1.0 |
| 7 | Kimi K2.6 | moonshotai | 52.2 | model_id=kimi-k2.6；raw_score=0.522；max_score=1.0 |
| 8 | Qwen3.7-Plus | qwen | 51.3 | model_id=qwen3.7-plus；raw_score=0.513；max_score=1.0 |
| 9 | Beam 1.0 | reflection | 49.2 | model_id=beam-1.0-501b-a23b；raw_score=0.492；max_score=1.0 |
| 10 | Inkling-Small | thinking-machines | 48.7 | model_id=inkling-small；raw_score=0.487；max_score=1.0 |
| 11 | Kimi K2.5 | moonshotai | 48.7 | model_id=kimi-k2.5；raw_score=0.487；max_score=1.0 |
| 12 | Solar Mini 4 | upstage | 47.6 | model_id=solar-mini4；raw_score=0.476；max_score=1.0 |
| 13 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 47.13 | model_id=nemotron-3.5-super-vl-120b-a12b；raw_score=0.4713；max_score=1.0 |
| 14 | Kimi K2-Thinking-0905 | moonshotai | 44.8 | model_id=kimi-k2-thinking-0905；raw_score=0.448；max_score=1.0 |
| 15 | Nemotron 3 Ultra (550B A55B) | nvidia | 44.6 | model_id=nemotron-3-ultra-550b-a55b；raw_score=0.446；max_score=1.0 |
| 16 | Muse Glimmer-30B | meta | 43.6 | model_id=muse-glimmer-30b；raw_score=0.436；max_score=1.0 |
| 17 | K2 Horizon 375B-A23B | ifm | 42.7 | model_id=k2-horizon-375b-a23b；raw_score=0.427；max_score=1.0 |
| 18 | Nemotron 3 Super (120B A12B) | nvidia | 42.05 | model_id=nemotron-3-super-120b-a12b；raw_score=0.4205；max_score=1.0 |
| 19 | GLM-4.5 | zai-org | 41.7 | model_id=glm-4.5；raw_score=0.417；max_score=1.0 |
| 20 | Nemotron 3.5 Bolt (74B A9B 24GB) | nvidia | 41.02 | model_id=nemotron-3.5-bolt-74b-a9b-24gb；raw_score=0.4102；max_score=1.0 |
| 21 | MiniMax M2.1 | minimax | 39 | model_id=minimax-m2.1；raw_score=0.39；max_score=1.0 |
| 22 | K2 Horizon MoVA 36B-A4B | ifm | 38.9 | model_id=k2-horizon-mova-36b-a4b；raw_score=0.389；max_score=1.0 |
| 23 | IBM Granite 4.2 30B | ibm | 38.76 | model_id=granite-4.2-30b；raw_score=0.3876；max_score=1.0 |
| 24 | North Mini Code 1.0 | cohere | 38.2 | model_id=north-mini-code-1.0；raw_score=0.382；max_score=1.0 |
| 25 | Command A+ | cohere | 38 | model_id=command-a-plus-05-2026；raw_score=0.38；max_score=1.0 |
| 26 | Mercury 2 | inceptionlabs | 38 | model_id=mercury-2；raw_score=0.38；max_score=1.0 |
| 27 | K2 Horizon 32B | ifm | 37.9 | model_id=k2-horizon-32b；raw_score=0.379；max_score=1.0 |
| 28 | GLM-4.5-Air | zai-org | 37.3 | model_id=glm-4.5-air；raw_score=0.373；max_score=1.0 |
| 29 | IBM Granite 4.2 8B | ibm | 36.09 | model_id=granite-4.2-8b；raw_score=0.3609；max_score=1.0 |
| 30 | MiniMax M2 | minimax | 36 | model_id=minimax-m2；raw_score=0.36；max_score=1.0 |

---

### LLM Stats 基准榜 · Aider-Polyglot（多语言代码编辑）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=aider-polyglot，全站 44 条，本次取回 44 条，按模型名去重后 22 个模型，本表取前 22）。HF 侧无同基准榜（补充）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-5 | openai | 88 | model_id=gpt-5-2025-08-07；raw_score=0.88；max_score=1.0 |
| 2 | Gemini 2.5 Pro Preview 06-05 | google | 82.2 | model_id=gemini-2.5-pro-preview-06-05；raw_score=0.822；max_score=1.0 |
| 3 | o3 | openai | 81.3 | model_id=o3-2025-04-16；raw_score=0.813；max_score=1.0 |
| 4 | Gemini 2.5 Pro | google | 76.5 | model_id=gemini-2.5-pro；raw_score=0.765；max_score=1.0 |
| 5 | DeepSeek-V3.2-Exp | deepseek | 74.5 | model_id=deepseek-v3.2-exp；raw_score=0.745；max_score=1.0 |
| 6 | DeepSeek-R1-0528 | deepseek | 71.6 | model_id=deepseek-r1-0528；raw_score=0.716；max_score=1.0 |
| 7 | o4-mini | openai | 68.9 | model_id=o4-mini；raw_score=0.689；max_score=1.0 |
| 8 | DeepSeek-V3.1 | deepseek | 68.4 | model_id=deepseek-v3.1；raw_score=0.684；max_score=1.0 |
| 9 | o3-mini | openai | 66.7 | model_id=o3-mini；raw_score=0.667；max_score=1.0 |
| 10 | Gemini 2.5 Flash | google | 61.9 | model_id=gemini-2.5-flash；raw_score=0.619；max_score=1.0 |
| 11 | Qwen3-Coder 480B A35B Instruct | qwen | 61.8 | model_id=qwen3-coder-480b-a35b-instruct；raw_score=0.618；max_score=1.0 |
| 12 | Kimi K2 Instruct | moonshotai | 60 | model_id=kimi-k2-instruct；raw_score=0.6；max_score=1.0 |
| 13 | Kimi K2-Instruct-0905 | moonshotai | 60 | model_id=kimi-k2-instruct-0905；raw_score=0.6；max_score=1.0 |
| 14 | Qwen3-235B-A22B-Instruct-2507 | qwen | 57.3 | model_id=qwen3-235b-a22b-instruct-2507；raw_score=0.573；max_score=1.0 |
| 15 | GPT-4.1 | openai | 51.6 | model_id=gpt-4.1-2025-04-14；raw_score=0.516；max_score=1.0 |
| 16 | Qwen3-Next-80B-A3B-Instruct | qwen | 49.8 | model_id=qwen3-next-80b-a3b-instruct；raw_score=0.498；max_score=1.0 |
| 17 | DeepSeek-V3 | deepseek | 49.6 | model_id=deepseek-v3；raw_score=0.496；max_score=1.0 |
| 18 | Magistral Medium | mistral | 47.1 | model_id=magistral-medium；raw_score=0.471；max_score=1.0 |
| 19 | GPT-4.1 mini | openai | 34.7 | model_id=gpt-4.1-mini-2025-04-14；raw_score=0.347；max_score=1.0 |
| 20 | GPT-4o | openai | 30.7 | model_id=gpt-4o-2024-08-06；raw_score=0.307；max_score=1.0 |
| 21 | Gemini 2.5 Flash-Lite | google | 26.7 | model_id=gemini-2.5-flash-lite；raw_score=0.267；max_score=1.0 |
| 22 | GPT-4.1 nano | openai | 9.8 | model_id=gpt-4.1-nano-2025-04-14；raw_score=0.098；max_score=1.0 |

---

### LLM Stats 基准榜 · SuperGPQA（跨学科专家题）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=supergpqa，全站 333 条，本次取回 200 条，按模型名去重后 23 个模型，本表取前 23）。比 GPQA 更广的学科覆盖。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.7 Max | qwen | 73.6 | model_id=qwen3.7-max；raw_score=0.736；max_score=1.0 |
| 2 | Qwen3.6 Plus | qwen | 71.6 | model_id=qwen3.6-plus；raw_score=0.716；max_score=1.0 |
| 3 | Qwen3.7-Plus | qwen | 71.4 | model_id=qwen3.7-plus；raw_score=0.714；max_score=1.0 |
| 4 | Seed 2.1 Pro | bytedance | 70.8 | model_id=seed-2.1-pro；raw_score=0.708；max_score=1.0 |
| 5 | Qwen3.5-397B-A17B | qwen | 70.4 | model_id=qwen3.5-397b-a17b；raw_score=0.704；max_score=1.0 |
| 6 | Seed 2.1 Turbo | bytedance | 67.4 | model_id=seed-2.1-turbo；raw_score=0.674；max_score=1.0 |
| 7 | Qwen3 Max Thinking | qwen | 67.3 | model_id=qwen3-max-thinking；raw_score=0.673；max_score=1.0 |
| 8 | Qwen3.5-122B-A10B | qwen | 67.1 | model_id=qwen3.5-122b-a10b；raw_score=0.671；max_score=1.0 |
| 9 | Qwen3.6-27B | qwen | 66 | model_id=qwen3.6-27b；raw_score=0.66；max_score=1.0 |
| 10 | Qwen3.5-27B | qwen | 65.6 | model_id=qwen3.5-27b；raw_score=0.656；max_score=1.0 |
| 11 | Qwen3 Max | qwen | 65.1 | model_id=qwen3-max；raw_score=0.651；max_score=1.0 |
| 12 | Qwen3-235B-A22B-Thinking-2507 | qwen | 64.9 | model_id=qwen3-235b-a22b-thinking-2507；raw_score=0.649；max_score=1.0 |
| 13 | Seed 1.8 | bytedance | 64.8 | model_id=seed-1.8；raw_score=0.648；max_score=1.0 |
| 14 | Qwen3.6-35B-A3B | qwen | 64.7 | model_id=qwen3.6-35b-a3b；raw_score=0.647；max_score=1.0 |
| 15 | Qwen3 VL 235B A22B Thinking | qwen | 64.3 | model_id=qwen3-vl-235b-a22b-thinking；raw_score=0.643；max_score=1.0 |
| 16 | Qwen3.5-35B-A3B | qwen | 63.4 | model_id=qwen3.5-35b-a3b；raw_score=0.634；max_score=1.0 |
| 17 | Qwen3-235B-A22B-Instruct-2507 | qwen | 62.6 | model_id=qwen3-235b-a22b-instruct-2507；raw_score=0.626；max_score=1.0 |
| 18 | Seed 2.0 Mini | bytedance | 61.6 | model_id=seed-2.0-mini；raw_score=0.616；max_score=1.0 |
| 19 | Qwen3-Next-80B-A3B-Thinking | qwen | 60.8 | model_id=qwen3-next-80b-a3b-thinking；raw_score=0.608；max_score=1.0 |
| 20 | Qwen3 VL 235B A22B Instruct | qwen | 60.4 | model_id=qwen3-vl-235b-a22b-instruct；raw_score=0.604；max_score=1.0 |
| 21 | Qwen3 VL 32B Thinking | qwen | 59 | model_id=qwen3-vl-32b-thinking；raw_score=0.59；max_score=1.0 |
| 22 | Qwen3-Next-80B-A3B-Instruct | qwen | 58.8 | model_id=qwen3-next-80b-a3b-instruct；raw_score=0.588；max_score=1.0 |
| 23 | Qwen3.5-9B | qwen | 58.2 | model_id=qwen3.5-9b；raw_score=0.582；max_score=1.0 |

---

### LLM Stats 基准榜 · MMLU-Redux

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=mmlu-redux，全站 200 条，本次取回 200 条，按模型名去重后 48 个模型，本表取前 30）。MMLU 数据修正版（对照 mmlu）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.7 Max | qwen | 95 | model_id=qwen3.7-max；raw_score=0.95；max_score=1.0 |
| 2 | Qwen3.5-397B-A17B | qwen | 94.9 | model_id=qwen3.5-397b-a17b；raw_score=0.949；max_score=1.0 |
| 3 | Qwen3.7-Plus | qwen | 94.5 | model_id=qwen3.7-plus；raw_score=0.945；max_score=1.0 |
| 4 | Qwen3.6 Plus | qwen | 94.5 | model_id=qwen3.6-plus；raw_score=0.945；max_score=1.0 |
| 5 | Kimi K2-Thinking-0905 | moonshotai | 94.4 | model_id=kimi-k2-thinking-0905；raw_score=0.944；max_score=1.0 |
| 6 | Qwen3.5-122B-A10B | qwen | 94 | model_id=qwen3.5-122b-a10b；raw_score=0.94；max_score=1.0 |
| 7 | Qwen3-235B-A22B-Thinking-2507 | qwen | 93.8 | model_id=qwen3-235b-a22b-thinking-2507；raw_score=0.938；max_score=1.0 |
| 8 | Qwen3 VL 235B A22B Thinking | qwen | 93.7 | model_id=qwen3-vl-235b-a22b-thinking；raw_score=0.937；max_score=1.0 |
| 9 | Qwen3.6-27B | qwen | 93.5 | model_id=qwen3.6-27b；raw_score=0.935；max_score=1.0 |
| 10 | DeepSeek-R1-0528 | deepseek | 93.4 | model_id=deepseek-r1-0528；raw_score=0.934；max_score=1.0 |
| 11 | Qwen3.6-35B-A3B | qwen | 93.3 | model_id=qwen3.6-35b-a3b；raw_score=0.933；max_score=1.0 |
| 12 | Qwen3.5-35B-A3B | qwen | 93.3 | model_id=qwen3.5-35b-a3b；raw_score=0.933；max_score=1.0 |
| 13 | Qwen3.5-27B | qwen | 93.2 | model_id=qwen3.5-27b；raw_score=0.932；max_score=1.0 |
| 14 | Qwen3-235B-A22B-Instruct-2507 | qwen | 93.1 | model_id=qwen3-235b-a22b-instruct-2507；raw_score=0.931；max_score=1.0 |
| 15 | Qwen3 Max Thinking | qwen | 92.8 | model_id=qwen3-max-thinking；raw_score=0.928；max_score=1.0 |
| 16 | MiMo-V2.5-Pro | xiaomi | 92.8 | model_id=mimo-v2.5-pro；raw_score=0.928；max_score=1.0 |
| 17 | Kimi K2 Instruct | moonshotai | 92.7 | model_id=kimi-k2-instruct；raw_score=0.927；max_score=1.0 |
| 18 | Kimi K2-Instruct-0905 | moonshotai | 92.7 | model_id=kimi-k2-instruct-0905；raw_score=0.927；max_score=1.0 |
| 19 | Qwen3-Next-80B-A3B-Thinking | qwen | 92.5 | model_id=qwen3-next-80b-a3b-thinking；raw_score=0.925；max_score=1.0 |
| 20 | Qwen3 VL 235B A22B Instruct | qwen | 92.2 | model_id=qwen3-vl-235b-a22b-instruct；raw_score=0.922；max_score=1.0 |
| 21 | Qwen3 VL 32B Thinking | qwen | 91.9 | model_id=qwen3-vl-32b-thinking；raw_score=0.919；max_score=1.0 |
| 22 | DeepSeek-V3.1 | deepseek | 91.8 | model_id=deepseek-v3.1；raw_score=0.918；max_score=1.0 |
| 23 | Qwen3.5-9B | qwen | 91.1 | model_id=qwen3.5-9b；raw_score=0.911；max_score=1.0 |
| 24 | Qwen3 VL 30B A3B Thinking | qwen | 90.9 | model_id=qwen3-vl-30b-a3b-thinking；raw_score=0.909；max_score=1.0 |
| 25 | Qwen3-Next-80B-A3B-Instruct | qwen | 90.9 | model_id=qwen3-next-80b-a3b-instruct；raw_score=0.909；max_score=1.0 |
| 26 | Qwen3 VL 32B Instruct | qwen | 89.8 | model_id=qwen3-vl-32b-instruct；raw_score=0.898；max_score=1.0 |
| 27 | LongCat-Flash-Thinking | meituan | 89.3 | model_id=longcat-flash-thinking；raw_score=0.893；max_score=1.0 |
| 28 | DeepSeek-V3 | deepseek | 89.1 | model_id=deepseek-v3；raw_score=0.891；max_score=1.0 |
| 29 | Qwen3.5-4B | qwen | 88.8 | model_id=qwen3.5-4b；raw_score=0.888；max_score=1.0 |
| 30 | Qwen3 VL 8B Thinking | qwen | 88.8 | model_id=qwen3-vl-8b-thinking；raw_score=0.888；max_score=1.0 |

---

### LLM Stats 基准榜 · AIME 2024

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=aime-2024，全站 108 条，本次取回 108 条，按模型名去重后 52 个模型，本表取前 30）。与 AIME 2025/2026 构成时间序列。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Grok-3 Mini | xai | 95.8 | model_id=grok-3-mini；raw_score=0.958；max_score=1.0 |
| 2 | o4-mini | openai | 93.4 | model_id=o4-mini；raw_score=0.934；max_score=1.0 |
| 3 | Grok-3 | xai | 93.3 | model_id=grok-3；raw_score=0.933；max_score=1.0 |
| 4 | LongCat-Flash-Thinking | meituan | 93.3 | model_id=longcat-flash-thinking；raw_score=0.933；max_score=1.0 |
| 5 | Gemini 2.5 Pro | google | 92 | model_id=gemini-2.5-pro；raw_score=0.92；max_score=1.0 |
| 6 | o3 | openai | 91.6 | model_id=o3-2025-04-16；raw_score=0.916；max_score=1.0 |
| 7 | DeepSeek-R1-0528 | deepseek | 91.4 | model_id=deepseek-r1-0528；raw_score=0.914；max_score=1.0 |
| 8 | GLM-4.5 | zai-org | 91 | model_id=glm-4.5；raw_score=0.91；max_score=1.0 |
| 9 | Ministral 3 (14B Reasoning 2512) | mistral | 89.8 | model_id=ministral-14b-latest；raw_score=0.898；max_score=1.0 |
| 10 | GLM-4.5-Air | zai-org | 89.4 | model_id=glm-4.5-air；raw_score=0.894；max_score=1.0 |
| 11 | Gemini 2.5 Flash | google | 88 | model_id=gemini-2.5-flash；raw_score=0.88；max_score=1.0 |
| 12 | o3-mini | openai | 87.3 | model_id=o3-mini；raw_score=0.873；max_score=1.0 |
| 13 | DeepSeek R1 Zero | deepseek | 86.7 | model_id=deepseek-r1-zero；raw_score=0.867；max_score=1.0 |
| 14 | DeepSeek R1 Distill Llama 70B | deepseek | 86.7 | model_id=deepseek-r1-distill-llama-70b；raw_score=0.867；max_score=1.0 |
| 15 | o1-pro | openai | 86 | model_id=o1-pro；raw_score=0.86；max_score=1.0 |
| 16 | MiniMax M1 80K | minimax | 86 | model_id=minimax-m1-80k；raw_score=0.86；max_score=1.0 |
| 17 | Qwen3 235B A22B | qwen | 85.7 | model_id=qwen3-235b-a22b；raw_score=0.857；max_score=1.0 |
| 18 | MiniCPM-SALA | openbmb | 83.75 | model_id=minicpm-sala；raw_score=0.8375；max_score=1.0 |
| 19 | MiniMax M1 40K | minimax | 83.3 | model_id=minimax-m1-40k；raw_score=0.833；max_score=1.0 |
| 20 | DeepSeek R1 Distill Qwen 7B | deepseek | 83.3 | model_id=deepseek-r1-distill-qwen-7b；raw_score=0.833；max_score=1.0 |
| 21 | DeepSeek R1 Distill Qwen 32B | deepseek | 83.3 | model_id=deepseek-r1-distill-qwen-32b；raw_score=0.833；max_score=1.0 |
| 22 | Qwen3 32B | qwen | 81.4 | model_id=qwen3-32b；raw_score=0.814；max_score=1.0 |
| 23 | Phi 4 Reasoning Plus | microsoft | 81.3 | model_id=phi-4-reasoning-plus；raw_score=0.813；max_score=1.0 |
| 24 | Granite 3.3 8B Instruct | ibm | 81.2 | model_id=granite-3.3-8b-instruct；raw_score=0.812；max_score=1.0 |
| 25 | Granite 3.3 8B Base | ibm | 81.2 | model_id=granite-3.3-8b-base；raw_score=0.812；max_score=1.0 |
| 26 | Qwen3 30B A3B | qwen | 80.4 | model_id=qwen3-30b-a3b；raw_score=0.804；max_score=1.0 |
| 27 | DeepSeek R1 Distill Qwen 14B | deepseek | 80 | model_id=deepseek-r1-distill-qwen-14b；raw_score=0.8；max_score=1.0 |
| 28 | DeepSeek R1 Distill Llama 8B | deepseek | 80 | model_id=deepseek-r1-distill-llama-8b；raw_score=0.8；max_score=1.0 |
| 29 | Claude 3.7 Sonnet | anthropic | 80 | model_id=claude-3-7-sonnet-20250219；raw_score=0.8；max_score=1.0 |
| 30 | QwQ-32B | qwen | 79.5 | model_id=qwq-32b；raw_score=0.795；max_score=1.0 |

---

### LLM Stats 基准榜 · LiveBench（动态更新）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=livebench，全站 114 条，本次取回 114 条，按模型名去重后 38 个模型，本表取前 30）。抗污染动态基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | o3-mini | openai | 84.6 | model_id=o3-mini；raw_score=0.846；max_score=1.0 |
| 2 | GPT-5.5 | openai | 80.71 | model_id=gpt-5.5；raw_score=0.8071；max_score=1.0 |
| 3 | GPT-5.4 | openai | 80.28 | model_id=gpt-5.4；raw_score=0.8028；max_score=1.0 |
| 4 | Gemini 3.1 Pro | google | 79.93 | model_id=gemini-3.1-pro-preview；raw_score=0.7993；max_score=1.0 |
| 5 | Claude Fable 5 | anthropic | 78.31 | model_id=claude-fable-5；raw_score=0.7831；max_score=1.0 |
| 6 | Claude Opus 4.8 | anthropic | 77.22 | model_id=claude-opus-4-8；raw_score=0.7722；max_score=1.0 |
| 7 | Qwen3 235B A22B | qwen | 77.1 | model_id=qwen3-235b-a22b；raw_score=0.771；max_score=1.0 |
| 8 | Claude Opus 4.7 | anthropic | 76.91 | model_id=claude-opus-4-7；raw_score=0.7691；max_score=1.0 |
| 9 | Kimi K2 Instruct | moonshotai | 76.4 | model_id=kimi-k2-instruct；raw_score=0.764；max_score=1.0 |
| 10 | Kimi K2-Instruct-0905 | moonshotai | 76.4 | model_id=kimi-k2-instruct-0905；raw_score=0.764；max_score=1.0 |
| 11 | Claude Opus 4.6 | anthropic | 76.33 | model_id=claude-opus-4-6；raw_score=0.7633；max_score=1.0 |
| 12 | Claude Opus 4.5 | anthropic | 75.96 | model_id=claude-opus-4-5-20251101；raw_score=0.7596；max_score=1.0 |
| 13 | Claude Sonnet 4.6 | anthropic | 75.47 | model_id=claude-sonnet-4-6；raw_score=0.7547；max_score=1.0 |
| 14 | Gemini 3.5 Flash | google | 75.02 | model_id=gemini-3.5-flash；raw_score=0.7502；max_score=1.0 |
| 15 | Qwen3 32B | qwen | 74.9 | model_id=qwen3-32b；raw_score=0.749；max_score=1.0 |
| 16 | GPT-5.2 | openai | 74.84 | model_id=gpt-5.2-2025-12-11；raw_score=0.7484；max_score=1.0 |
| 17 | GPT-5.2 Codex | openai | 74.3 | model_id=gpt-5.2-codex；raw_score=0.743；max_score=1.0 |
| 18 | Qwen3 30B A3B | qwen | 74.3 | model_id=qwen3-30b-a3b；raw_score=0.743；max_score=1.0 |
| 19 | Qwen3.7 Max | qwen | 74.29 | model_id=qwen3.7-max；raw_score=0.7429；max_score=1.0 |
| 20 | DeepSeek-V4-Pro-Max | deepseek | 73.58 | model_id=deepseek-v4-pro-max；raw_score=0.7358；max_score=1.0 |
| 21 | Gemini 3 Pro | google | 73.39 | model_id=gemini-3-pro-preview；raw_score=0.7339；max_score=1.0 |
| 22 | QwQ-32B | qwen | 73.1 | model_id=qwq-32b；raw_score=0.731；max_score=1.0 |
| 23 | GPT-5.3 Codex | openai | 72.76 | model_id=gpt-5.3-codex；raw_score=0.7276；max_score=1.0 |
| 24 | Gemini 3 Flash | google | 72.4 | model_id=gemini-3-flash-preview；raw_score=0.724；max_score=1.0 |
| 25 | Kimi K2.6 | moonshotai | 72.17 | model_id=kimi-k2.6；raw_score=0.7217；max_score=1.0 |
| 26 | GPT-5.1 High | openai | 72.04 | model_id=gpt-5.1-high-2025-11-12；raw_score=0.7204；max_score=1.0 |
| 27 | Kimi K2.7 Code | moonshotai | 71.89 | model_id=kimi-k2.7-code；raw_score=0.7189；max_score=1.0 |
| 28 | Qwen3.6 Plus | qwen | 70.85 | model_id=qwen3.6-plus；raw_score=0.7085；max_score=1.0 |
| 29 | GLM-5.1 | zai-org | 70.18 | model_id=glm-5.1；raw_score=0.7018；max_score=1.0 |
| 30 | GPT-5.4 nano | openai | 70.13 | model_id=gpt-5.4-nano；raw_score=0.7013；max_score=1.0 |

---

### LLM Stats 基准榜 · SimpleQA（事实性）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=simpleqa，全站 141 条，本次取回 141 条，按模型名去重后 44 个模型，本表取前 30）。★补缺口：短事实问答准确率。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | DeepSeek-V3.2-Exp | deepseek | 97.1 | model_id=deepseek-v3.2-exp；raw_score=0.971；max_score=1.0 |
| 2 | Grok 4 Fast | xai | 95 | model_id=grok-4-fast；raw_score=0.95；max_score=1.0 |
| 3 | DeepSeek-V3.1 | deepseek | 93.4 | model_id=deepseek-v3.1；raw_score=0.934；max_score=1.0 |
| 4 | DeepSeek-R1-0528 | deepseek | 92.3 | model_id=deepseek-r1-0528；raw_score=0.923；max_score=1.0 |
| 5 | ERNIE 5.0 | baidu | 75 | model_id=ernie-5.0；raw_score=0.75；max_score=1.0 |
| 6 | Gemini 3 Pro | google | 72.1 | model_id=gemini-3-pro-preview；raw_score=0.721；max_score=1.0 |
| 7 | Gemini 3 Flash | google | 68.7 | model_id=gemini-3-flash-preview；raw_score=0.687；max_score=1.0 |
| 8 | GPT-4.5 | openai | 62.5 | model_id=gpt-4.5；raw_score=0.625；max_score=1.0 |
| 9 | DeepSeek-V4-Pro-Max | deepseek | 57.9 | model_id=deepseek-v4-pro-max；raw_score=0.579；max_score=1.0 |
| 10 | Qwen3 VL 32B Thinking | qwen | 55.4 | model_id=qwen3-vl-32b-thinking；raw_score=0.554；max_score=1.0 |
| 11 | Qwen3-235B-A22B-Instruct-2507 | qwen | 54.3 | model_id=qwen3-235b-a22b-instruct-2507；raw_score=0.543；max_score=1.0 |
| 12 | Gemini 2.5 Pro Preview 06-05 | google | 54 | model_id=gemini-2.5-pro-preview-06-05；raw_score=0.54；max_score=1.0 |
| 13 | Qwen3 VL 235B A22B Instruct | qwen | 51.9 | model_id=qwen3-vl-235b-a22b-instruct；raw_score=0.519；max_score=1.0 |
| 14 | Gemini 2.5 Pro | google | 50.8 | model_id=gemini-2.5-pro；raw_score=0.508；max_score=1.0 |
| 15 | Qwen3 VL 8B Thinking | qwen | 49.6 | model_id=qwen3-vl-8b-thinking；raw_score=0.496；max_score=1.0 |
| 16 | Qwen3 VL 4B Instruct | qwen | 48 | model_id=qwen3-vl-4b-instruct；raw_score=0.48；max_score=1.0 |
| 17 | o1 | openai | 47 | model_id=o1-2024-12-17；raw_score=0.47；max_score=1.0 |
| 18 | Qwen3 VL 235B A22B Thinking | qwen | 44.4 | model_id=qwen3-vl-235b-a22b-thinking；raw_score=0.444；max_score=1.0 |
| 19 | Gemini 3.1 Flash-Lite | google | 43.3 | model_id=gemini-3.1-flash-lite-preview；raw_score=0.433；max_score=1.0 |
| 20 | o1-preview | openai | 42.4 | model_id=o1-preview；raw_score=0.424；max_score=1.0 |
| 21 | GPT-4o | openai | 38.2 | model_id=gpt-4o-2024-08-06；raw_score=0.382；max_score=1.0 |
| 22 | Kimi K2 Base | moonshotai | 35.3 | model_id=kimi-k2-base；raw_score=0.353；max_score=1.0 |
| 23 | DeepSeek-V4-Flash-Max | deepseek | 34.1 | model_id=deepseek-v4-flash-max；raw_score=0.341；max_score=1.0 |
| 24 | Kimi K2 Instruct | moonshotai | 31 | model_id=kimi-k2-instruct；raw_score=0.31；max_score=1.0 |
| 25 | Kimi K2-Instruct-0905 | moonshotai | 31 | model_id=kimi-k2-instruct-0905；raw_score=0.31；max_score=1.0 |
| 26 | DeepSeek-V4-Flash-0423 | deepseek | 28.9 | model_id=deepseek-v4-flash-0423；raw_score=0.289；max_score=1.0 |
| 27 | Qwen3 VL 30B A3B Instruct | qwen | 27 | model_id=qwen3-vl-30b-a3b-instruct；raw_score=0.27；max_score=1.0 |
| 28 | Gemini 2.5 Flash | google | 26.9 | model_id=gemini-2.5-flash；raw_score=0.269；max_score=1.0 |
| 29 | DeepSeek-V3 | deepseek | 24.9 | model_id=deepseek-v3；raw_score=0.249；max_score=1.0 |
| 30 | Qwen3 VL 30B A3B Thinking | qwen | 23.9 | model_id=qwen3-vl-30b-a3b-thinking；raw_score=0.239；max_score=1.0 |

---

### LLM Stats 基准榜 · IFEval（指令遵循）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=ifeval，全站 284 条，本次取回 200 条，按模型名去重后 50 个模型，本表取前 30）。★补缺口：可验证指令遵循（HF 侧仅偏好切片）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | LFM3-1.7B | liquid | 96.66 | model_id=lfm3-1.7b；raw_score=0.9666；max_score=1.0 |
| 2 | Qwen3.5-27B | qwen | 95 | model_id=qwen3.5-27b；raw_score=0.95；max_score=1.0 |
| 3 | Qwen3.7-Plus | qwen | 94.6 | model_id=qwen3.7-plus；raw_score=0.946；max_score=1.0 |
| 4 | Qwen3.7 Max | qwen | 94.3 | model_id=qwen3.7-max；raw_score=0.943；max_score=1.0 |
| 5 | Qwen3.6 Plus | qwen | 94.3 | model_id=qwen3.6-plus；raw_score=0.943；max_score=1.0 |
| 6 | o3-mini | openai | 93.9 | model_id=o3-mini；raw_score=0.939；max_score=1.0 |
| 7 | Qwen3 Max Thinking | qwen | 93.4 | model_id=qwen3-max-thinking；raw_score=0.934；max_score=1.0 |
| 8 | Qwen3.5-122B-A10B | qwen | 93.4 | model_id=qwen3.5-122b-a10b；raw_score=0.934；max_score=1.0 |
| 9 | Claude 3.7 Sonnet | anthropic | 93.2 | model_id=claude-3-7-sonnet-20250219；raw_score=0.932；max_score=1.0 |
| 10 | Qwen3.5-397B-A17B | qwen | 92.6 | model_id=qwen3.5-397b-a17b；raw_score=0.926；max_score=1.0 |
| 11 | Llama 3.3 70B Instruct | meta | 92.1 | model_id=llama-3.3-70b-instruct；raw_score=0.921；max_score=1.0 |
| 12 | Nova Pro | amazon | 92.1 | model_id=nova-pro；raw_score=0.921；max_score=1.0 |
| 13 | Qwen3.5-35B-A3B | qwen | 91.9 | model_id=qwen3.5-35b-a3b；raw_score=0.919；max_score=1.0 |
| 14 | Qwen3.5-9B | qwen | 91.5 | model_id=qwen3.5-9b；raw_score=0.915；max_score=1.0 |
| 15 | Gemma 3 27B | google | 90.4 | model_id=gemma-3-27b-it；raw_score=0.904；max_score=1.0 |
| 16 | Nemotron Nano 9B v2 | nvidia | 90.3 | model_id=nvidia-nemotron-nano-9b-v2；raw_score=0.903；max_score=1.0 |
| 17 | Gemma 3 4B | google | 90.2 | model_id=gemma-3-4b-it；raw_score=0.902；max_score=1.0 |
| 18 | Kimi K2 Instruct | moonshotai | 89.8 | model_id=kimi-k2-instruct；raw_score=0.898；max_score=1.0 |
| 19 | Qwen3.5-4B | qwen | 89.8 | model_id=qwen3.5-4b；raw_score=0.898；max_score=1.0 |
| 20 | Kimi K2-Instruct-0905 | moonshotai | 89.8 | model_id=kimi-k2-instruct-0905；raw_score=0.898；max_score=1.0 |
| 21 | Nova Lite | amazon | 89.7 | model_id=nova-lite；raw_score=0.897；max_score=1.0 |
| 22 | LongCat-Flash-Chat | meituan | 89.65 | model_id=longcat-flash-chat；raw_score=0.8965；max_score=1.0 |
| 23 | EXAONE 4.5 33B | lg | 89.6 | model_id=exaone-4.5-33b；raw_score=0.896；max_score=1.0 |
| 24 | Llama 3.1 Nemotron Ultra 253B v1 | nvidia | 89.45 | model_id=llama-3.1-nemotron-ultra-253b-v1；raw_score=0.8945；max_score=1.0 |
| 25 | Qwen3-Next-80B-A3B-Thinking | qwen | 88.9 | model_id=qwen3-next-80b-a3b-thinking；raw_score=0.889；max_score=1.0 |
| 26 | Gemma 3 12B | google | 88.9 | model_id=gemma-3-12b-it；raw_score=0.889；max_score=1.0 |
| 27 | Qwen3-235B-A22B-Instruct-2507 | qwen | 88.7 | model_id=qwen3-235b-a22b-instruct-2507；raw_score=0.887；max_score=1.0 |
| 28 | Llama 3.1 405B Instruct | meta | 88.6 | model_id=llama-3.1-405b-instruct；raw_score=0.886；max_score=1.0 |
| 29 | Qwen3 VL 235B A22B Thinking | qwen | 88.2 | model_id=qwen3-vl-235b-a22b-thinking；raw_score=0.882；max_score=1.0 |
| 30 | GPT-4.5 | openai | 88.2 | model_id=gpt-4.5；raw_score=0.882；max_score=1.0 |

---

### LLM Stats 基准榜 · CharXiv-R（图表推理）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=charxiv-r，全站 192 条，本次取回 192 条，按模型名去重后 64 个模型，本表取前 30）。★补缺口：论文图表理解。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Mythos Preview | anthropic | 93.2 | model_id=claude-mythos-preview；raw_score=0.932；max_score=1.0 |
| 2 | Kimi K3 | moonshotai | 91.3 | model_id=kimi-k3；raw_score=0.913；max_score=1.0 |
| 3 | Claude Opus 4.7 | anthropic | 91 | model_id=claude-opus-4-7；raw_score=0.91；max_score=1.0 |
| 4 | Qwen3.8 Flash | qwen | 90.6 | model_id=qwen3.8-flash；raw_score=0.906；max_score=1.0 |
| 5 | Qwen3.8-Flash-Next | qwen | 90.6 | model_id=qwen3.8-flash-next；raw_score=0.906；max_score=1.0 |
| 6 | LongCat-2.5 | meituan | 90.2 | model_id=longcat-2.5；raw_score=0.902；max_score=1.0 |
| 7 | Qwen3.8-27B | qwen | 90.2 | model_id=qwen3.8-27b；raw_score=0.902；max_score=1.0 |
| 8 | Claude Opus 4.8 | anthropic | 89.9 | model_id=claude-opus-4-8；raw_score=0.899；max_score=1.0 |
| 9 | GLM-5.3-Flash | zai-org | 89.4 | model_id=glm-5.3-flash；raw_score=0.894；max_score=1.0 |
| 10 | Gemini 3.6 Flash | google | 89.4 | model_id=gemini-3.6-flash；raw_score=0.894；max_score=1.0 |
| 11 | Kimi K3.1 Pro | moonshotai | 89 | model_id=kimi-k3.1-pro；raw_score=0.89；max_score=1.0 |
| 12 | Gemini 3.7 Flash | google | 88.7 | model_id=gemini-3.7-flash；raw_score=0.887；max_score=1.0 |
| 13 | Muse Spark 1.1 | meta | 88.4 | model_id=muse-spark-1.1；raw_score=0.884；max_score=1.0 |
| 14 | Claude Sonnet 5 | anthropic | 88.3 | model_id=claude-sonnet-5；raw_score=0.883；max_score=1.0 |
| 15 | Kimi K2.6 | moonshotai | 86.7 | model_id=kimi-k2.6；raw_score=0.867；max_score=1.0 |
| 16 | Seed 2.1 Pro | bytedance | 86.4 | model_id=seed-2.1-pro；raw_score=0.864；max_score=1.0 |
| 17 | Muse Spark | meta | 86.4 | model_id=muse-spark；raw_score=0.864；max_score=1.0 |
| 18 | Gemini 3.8 Flash | google | 86.2 | model_id=gemini-3.8-flash；raw_score=0.862；max_score=1.0 |
| 19 | Qwen3.7-Plus | qwen | 85.9 | model_id=qwen3.7-plus；raw_score=0.859；max_score=1.0 |
| 20 | Inkling 2 Small | thinking-machines | 85.6 | model_id=inkling-2-small；raw_score=0.856；max_score=1.0 |
| 21 | Gemini 3.5 Flash | google | 84.2 | model_id=gemini-3.5-flash；raw_score=0.842；max_score=1.0 |
| 22 | Seed 2.1 Turbo | bytedance | 83.6 | model_id=seed-2.1-turbo；raw_score=0.836；max_score=1.0 |
| 23 | MiniMax M3.1 Flash | minimax | 82.5 | model_id=minimax-m3.1-flash；raw_score=0.825；max_score=1.0 |
| 24 | GPT-5.2 | openai | 82.1 | model_id=gpt-5.2-2025-12-11；raw_score=0.821；max_score=1.0 |
| 25 | GPT-5.5 Instant | openai | 81.6 | model_id=gpt-5.5-instant；raw_score=0.816；max_score=1.0 |
| 26 | Qwen3.6 Plus | qwen | 81.5 | model_id=qwen3.6-plus；raw_score=0.815；max_score=1.0 |
| 27 | Gemini 3 Pro | google | 81.4 | model_id=gemini-3-pro-preview；raw_score=0.814；max_score=1.0 |
| 28 | GPT-5 | openai | 81.1 | model_id=gpt-5-2025-08-07；raw_score=0.811；max_score=1.0 |
| 29 | MiMo-V2.5 | xiaomi | 81 | model_id=mimo-v2.5；raw_score=0.81；max_score=1.0 |
| 30 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 80.82 | model_id=nemotron-3.5-super-vl-120b-a12b；raw_score=0.8082；max_score=1.0 |

---

### LLM Stats 基准榜 · AA-LCR（长上下文推理）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=aa-lcr，全站 64 条，本次取回 64 条，按模型名去重后 32 个模型，本表取前 30）。★补缺口：长上下文客观评测。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Solar Mini 4 | upstage | 83.3 | model_id=solar-mini4；raw_score=0.833；max_score=1.0 |
| 2 | Muse Glimmer-30B | meta | 80 | model_id=muse-glimmer-30b；raw_score=0.8；max_score=1.0 |
| 3 | Beam 1.0 | reflection | 78.2 | model_id=beam-1.0-501b-a23b；raw_score=0.782；max_score=1.0 |
| 4 | Mercury 3 | inceptionlabs | 77.67 | model_id=mercury-3；raw_score=0.7767；max_score=1.0 |
| 5 | K2 Horizon 375B-A23B | ifm | 76 | model_id=k2-horizon-375b-a23b；raw_score=0.76；max_score=1.0 |
| 6 | Hy3 | tencent | 73.4 | model_id=hy3；raw_score=0.734；max_score=1.0 |
| 7 | Mistral Small 4 | mistral | 71.2 | model_id=mistral-small-latest；raw_score=0.712；max_score=1.0 |
| 8 | Nemotron Labs Dory 1.0 (4B) | nvidia | 71 | model_id=nemotron-labs-dory-1.0-4b；raw_score=0.71；max_score=1.0 |
| 9 | Solar Pro 4 | upstage | 71 | model_id=solar-pro4；raw_score=0.71；max_score=1.0 |
| 10 | Kimi K2.5 | moonshotai | 70 | model_id=kimi-k2.5；raw_score=0.7；max_score=1.0 |
| 11 | Qwen3 Max Thinking | qwen | 68.7 | model_id=qwen3-max-thinking；raw_score=0.687；max_score=1.0 |
| 12 | Qwen3.5-397B-A17B | qwen | 68.7 | model_id=qwen3.5-397b-a17b；raw_score=0.687；max_score=1.0 |
| 13 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 68.62 | model_id=nemotron-3.5-super-vl-120b-a12b；raw_score=0.6862；max_score=1.0 |
| 14 | Qwen3.6 Plus | qwen | 68.3 | model_id=qwen3.6-plus；raw_score=0.683；max_score=1.0 |
| 15 | K2 Horizon 7B | ifm | 68 | model_id=k2-horizon-7b；raw_score=0.68；max_score=1.0 |
| 16 | K2 Horizon 32B | ifm | 68 | model_id=k2-horizon-32b；raw_score=0.68；max_score=1.0 |
| 17 | Qwen3.5-122B-A10B | qwen | 66.9 | model_id=qwen3.5-122b-a10b；raw_score=0.669；max_score=1.0 |
| 18 | K2 Horizon MoVA 36B-A4B | ifm | 66.3 | model_id=k2-horizon-mova-36b-a4b；raw_score=0.663；max_score=1.0 |
| 19 | Qwen3.5-27B | qwen | 66.1 | model_id=qwen3.5-27b；raw_score=0.661；max_score=1.0 |
| 20 | Nemotron 3 Ultra (550B A55B) | nvidia | 65.4 | model_id=nemotron-3-ultra-550b-a55b；raw_score=0.654；max_score=1.0 |
| 21 | Ling 3.0 Flash | inclusionai | 65.1 | model_id=ling-3.0-flash；raw_score=0.651；max_score=1.0 |
| 22 | Nemotron 3.5 Bolt (74B A9B 24GB) | nvidia | 64.06 | model_id=nemotron-3.5-bolt-74b-a9b-24gb；raw_score=0.6406；max_score=1.0 |
| 23 | Qwen3.5-9B | qwen | 63 | model_id=qwen3.5-9b；raw_score=0.63；max_score=1.0 |
| 24 | MiniMax M2.1 | minimax | 62 | model_id=minimax-m2.1；raw_score=0.62；max_score=1.0 |
| 25 | Qwen3.5-35B-A3B | qwen | 58.5 | model_id=qwen3.5-35b-a3b；raw_score=0.585；max_score=1.0 |
| 26 | Nemotron 3 Super (120B A12B) | nvidia | 58.31 | model_id=nemotron-3-super-120b-a12b；raw_score=0.5831；max_score=1.0 |
| 27 | Qwen3.5-4B | qwen | 57 | model_id=qwen3.5-4b；raw_score=0.57；max_score=1.0 |
| 28 | LFM3-1.7B | liquid | 52.83 | model_id=lfm3-1.7b；raw_score=0.5283；max_score=1.0 |
| 29 | Nemotron 3.5 Lightning (30B A3B) | nvidia | 52 | model_id=nemotron-3.5-lightning-30b-a3b；raw_score=0.52；max_score=1.0 |
| 30 | EXAONE 4.5 33B | lg | 50.6 | model_id=exaone-4.5-33b；raw_score=0.506；max_score=1.0 |

---

### LLM Stats 基准榜 · Finance Agent v2（金融 Agent）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-11　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=finance-agent-v2，全站 84 条，本次取回 84 条，按模型名去重后 28 个模型，本表取前 28）。★金融域 Agent 专榜。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Ling 3.0 Flash Fin | inclusionai | 59.81 | model_id=ling-3.0-flash-fin；raw_score=0.5981；max_score=1.0 |
| 2 | Gemini 3.5 Flash | google | 57.86 | model_id=gemini-3.5-flash；raw_score=0.5786；max_score=1.0 |
| 3 | Muse Spark 1.1 | meta | 57.2 | model_id=muse-spark-1.1；raw_score=0.572；max_score=1.0 |
| 4 | Claude Fable 5 | anthropic | 56.31 | model_id=claude-fable-5；raw_score=0.5631；max_score=1.0 |
| 5 | Mistral Large 4 | mistral | 54.7 | model_id=mistral-large-4；raw_score=0.547；max_score=1.0 |
| 6 | Claude Opus 4.8 | anthropic | 53.92 | model_id=claude-opus-4-8；raw_score=0.5392；max_score=1.0 |
| 7 | GPT-5.5 | openai | 51.76 | model_id=gpt-5.5；raw_score=0.5176；max_score=1.0 |
| 8 | Claude Opus 4.7 | anthropic | 51.51 | model_id=claude-opus-4-7；raw_score=0.5151；max_score=1.0 |
| 9 | Claude Sonnet 4.6 | anthropic | 51.03 | model_id=claude-sonnet-4-6；raw_score=0.5103；max_score=1.0 |
| 10 | Qwen3.7 Max | qwen | 48.35 | model_id=qwen3.7-max；raw_score=0.4835；max_score=1.0 |
| 11 | MiniMax M3 | minimax | 48.27 | model_id=minimax-m3；raw_score=0.4827；max_score=1.0 |
| 12 | GPT-5.4 mini | openai | 45.36 | model_id=gpt-5.4-mini；raw_score=0.4536；max_score=1.0 |
| 13 | Kimi K2.6 | moonshotai | 44.87 | model_id=kimi-k2.6；raw_score=0.4487；max_score=1.0 |
| 14 | GLM-5.1 | zai-org | 44.79 | model_id=glm-5.1；raw_score=0.4479；max_score=1.0 |
| 15 | Gemini 3.1 Pro | google | 42.98 | model_id=gemini-3.1-pro-preview；raw_score=0.4298；max_score=1.0 |
| 16 | Gemini 3 Flash | google | 42.55 | model_id=gemini-3-flash-preview；raw_score=0.4255；max_score=1.0 |
| 17 | MiMo-V2.5-Pro | xiaomi | 41.5 | model_id=mimo-v2.5-pro；raw_score=0.415；max_score=1.0 |
| 18 | Qwen3.6 Plus | qwen | 40.85 | model_id=qwen3.6-plus；raw_score=0.4085；max_score=1.0 |
| 19 | Qwen3.7-Plus | qwen | 38.22 | model_id=qwen3.7-plus；raw_score=0.3822；max_score=1.0 |
| 20 | GPT-5.4 nano | openai | 38.22 | model_id=gpt-5.4-nano；raw_score=0.3822；max_score=1.0 |
| 21 | Grok 4.3 | xai | 37.71 | model_id=grok-4.3；raw_score=0.3771；max_score=1.0 |
| 22 | Nemotron 3 Ultra (550B A55B) | nvidia | 37.53 | model_id=nemotron-3-ultra-550b-a55b；raw_score=0.3753；max_score=1.0 |
| 23 | MiMo-V2.5 | xiaomi | 36.73 | model_id=mimo-v2.5；raw_score=0.3673；max_score=1.0 |
| 24 | Mistral Medium 3.5 | mistral | 32.1 | model_id=mistral-medium-3-5；raw_score=0.321；max_score=1.0 |
| 25 | Claude Haiku 4.5 | anthropic | 31.01 | model_id=claude-haiku-4-5-20251001；raw_score=0.3101；max_score=1.0 |
| 26 | Gemini 3.1 Flash-Lite | google | 29.99 | model_id=gemini-3.1-flash-lite-preview；raw_score=0.2999；max_score=1.0 |
| 27 | Grok-4.20 Beta Reasoning | xai | 28.49 | model_id=grok-4.20-beta-0309-reasoning；raw_score=0.2849；max_score=1.0 |
| 28 | MiniMax M2.7 | minimax | 27.89 | model_id=minimax-m2.7；raw_score=0.2789；max_score=1.0 |

---

## 附录 A：未能取数的来源

| 分组 | 来源 | 链接 | 原因 |
|---|---|---|---|
| code-bench | SWE-rebench Leaderboard (HF dataset) | https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard | 该 HF dataset 只包含评测任务本身（instance_id/problem_statement/patch/FAIL_TO_PASS），不含模型 resolved rate 排名；README 指向 https://swe-rebench.com/leaderboard 的网站榜单，HF 上无对应的分数数据集。故不使用，也不以任何其他榜单冒充。 |
| code-bench | Terminal-Bench 2.0 Leaderboard (HF dataset) | https://huggingface.co/datasets/harborframework/terminal-bench-2-leaderboard | 该 dataset 只有 submissions/ 目录（原始 job 结果与 metadata.yaml），HF 上无聚合榜单文件；且 datasets-server 未为其建视图（HTTP 501）。README 顶部标注『SUBMISSIONS CLOSED』，新提交流程未公布。因此 Terminal-Bench 2.0 的模型得分改用下方红帽编码 Agent 榜中已实测发布的 Terminal Bench 2.0 条目（不同来源，已在表中单独标注），不混充。 |
| misc-bench | VBench Leaderboard (T2V Quality 子榜) | https://huggingface.co/spaces/Vchitect/VBench_Leaderboard | 该子榜仅 10 行（不足 30），且无 Date 列，内容为 Sora/Gen-2/Pika/LaVie 等 2023–2024 年早期模型，属历史遗留子表，不构成可交付 Top30，故未单独出表。 |
| misc-bench | Berkeley Function Calling Leaderboard (BFCL) 排行榜数据 | https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard | 该 HF dataset 只含**测试题目**（BFCL_v3_*.json、possible_answer/、multi_turn_func_doc/ 等），不含任何模型的得分/排名字段；datasets-server /splits 返回 500，/info 亦 500。榜单得分数据托管在 gorilla.cs.berkeley.edu 网页（非 HF 数据集），本任务只取 HF 公开数据，故记为取不到。 |
| misc-bench | GAIA Leaderboard | https://huggingface.co/spaces/gaia-benchmark/leaderboard | Gradio /gradio_api/info 可用，但端点只有 /refresh、/add_new_eval、/_check_login_status；README 标注 hf_oauth: true（需登录态），排行榜表格通过需鉴权的读取路径加载，公开无 token 调用取不到榜单行数据。另：Space lastModified 2026-05-03。 |
| misc-bench | galileo-ai/agent-leaderboard (Agent 能力) | https://huggingface.co/datasets/galileo-ai/agent-leaderboard | 该 dataset 的 15 个 config 全部是**评测题目集**（conversation/tools/n_turns 等字段，无分数列），并非排行榜得分表；无法据此产出 Top30 排名。 |
| misc-bench | hf-vision/object_detection_leaderboard（目标检测） | https://huggingface.co/spaces/hf-vision/object_detection_leaderboard | Gradio 端点仅 /request_model（用于提交模型请求），无返回排行榜数据的端点；榜单表格是页面内嵌的静态 HTML，/info 与 /gradio_api/info 均无对应数据端点。另：Space lastModified 2024-07-16，已停更。 |
| misc-bench | Real-TSF/TIME-leaderboard（时序预测） | https://huggingface.co/spaces/Real-TSF/TIME-leaderboard | Space 为 Docker SDK，公开域名 time-benchmark-time-1-0-leaderboard.hf.space 与 real-tsf-time-1-0-leaderboard.hf.space 的 /、/info、/gradio_api/info 均返回 404，无公开取数入口。 |
| misc-bench | vbench_leaderboard_submission (VBench 原始 CSV 数据) | https://huggingface.co/datasets/Vchitect/vbench_leaderboard_submission | 该 dataset 需鉴权（API 与 resolve 路径均返回 401 Unauthorized），无私有 token 无法下载。已改用同内容的公开 Gradio 端点 /run/get_baseline_df 取数（本表数据即来自该端点）。 |
| official-bench | ChrisHayduk/nanofold-public | https://huggingface.co/api/datasets/ChrisHayduk/nanofold-public/leaderboard | 排行榜为空（尚无 .eval_results 条目） |
| official-bench | Menlo/asimov-locomotion-bench | https://huggingface.co/api/datasets/Menlo/asimov-locomotion-bench/leaderboard | 排行榜为空（尚无 .eval_results 条目） |
| official-bench | SWE-bench/SWE-bench_Multimodal | https://huggingface.co/api/datasets/SWE-bench/SWE-bench_Multimodal/leaderboard | 排行榜为空（尚无 .eval_results 条目） |
| official-bench | mercor/ACE | https://huggingface.co/api/datasets/mercor/ACE/leaderboard | 排行榜为空（尚无 .eval_results 条目） |
| official-bench | multimodalart/decision-index-vision-leaderboard | https://huggingface.co/api/datasets/multimodalart/decision-index-vision-leaderboard/leaderboard | 排行榜为空（尚无 .eval_results 条目） |
| official-bench | tiiuae/PBench | https://huggingface.co/api/datasets/tiiuae/PBench/leaderboard | 排行榜为空（尚无 .eval_results 条目） |

## 附录 B：数据校验告警（原样保留，未修正）

- arena-media.json/arena_image_edit_agentic: 仅 23 行（<30）
- arena-media.json/arena_image_edit_multi_image_edit_agentic: 仅 17 行（<30）
- arena-media.json/arena_text_to_image_agentic: 仅 27 行（<30）
- arena-media.json/arena_text_to_image_english: 仅 8 行（<30）
- arena-media.json/arena_text_to_image_chinese: 仅 8 行（<30）
- arena-media.json/arena_text_to_image_russian: 仅 8 行（<30）
- arena-media.json/arena_video_edit_overall: 仅 11 行（<30）
- audio-bench.json/asr_multilingual: 23/30 行 score 为空（该行在来源榜单上无指标名次，请核对是否应保留）
- code-bench.json/swe_arena_agent: 仅 8 行（<30）
- code-bench.json/swe_arena_model: 仅 23 行（<30）
- code-bench.json/rh_terminal_bench_2: 仅 2 行（<30）
- code-bench.json/cwe_bench_v2: 仅 11 行（<30）
- llm-stats.json/llmstats_rank_code: 仅 28 行（<30）
- llm-stats.json/llmstats_rank_general: 仅 28 行（<30）
- llm-stats.json/llmstats_rank_agents: 仅 28 行（<30）
- llm-stats.json/llmstats_rank_audio: 仅 8 行（<30）
- llm-stats.json/llmstats_rank_knowledge: 仅 28 行（<30）
- llm-stats.json/llmstats_bench_mmlu_pro: 仅 28 行（<30）
- llm-stats.json/llmstats_bench_mmlu: 仅 28 行（<30）
- llm-stats.json/llmstats_bench_aime_2026: 仅 28 行（<30）
- llm-stats.json/llmstats_bench_bfcl_v4: 仅 24 行（<30）
- llm-stats.json/llmstats_bench_tau2_retail: 仅 28 行（<30）
- llm-stats.json/llmstats_bench_tau3_banking: 仅 21 行（<30）
- llm-stats.json/llmstats_bench_arena_hard_v2: 仅 19 行（<30）
- llm-stats.json/llmstats_bench_arc_agi_v2: 仅 19 行（<30）
- llm-stats.json/llmstats_bench_screenspot_pro: 仅 27 行（<30）
- llm-stats.json/llmstats_bench_osworld_verified: 仅 28 行（<30）
- llm-stats.json/llmstats_bench_aider_polyglot: 仅 22 行（<30）
- llm-stats.json/llmstats_bench_supergpqa: 仅 23 行（<30）
- llm-stats.json/llmstats_bench_finance_agent_v2: 仅 28 行（<30）
- official-bench.json/official_artpark-iisc-vaani-benchmark-v1-0: 仅 11 行（<30）
- official-bench.json/official_delores-lin-mdpbench: 仅 16 行（<30）
- official-bench.json/official_futurema-evasionbench: 仅 5 行（<30）
- official-bench.json/official_intelligencelab-long-horizon-terminal-bench: 仅 9 行（<30）
- official-bench.json/official_internscience-researchclawbench: 仅 7 行（<30）
- official-bench.json/official_lexam-benchmark-lexam: 仅 10 行（<30）
- official-bench.json/official_liquidai-ifstruct-v1-0: 仅 6 行（<30）
- official-bench.json/official_localllama-typed-decisions: 仅 9 行（<30）
- official-bench.json/official_mme-benchmarks-video-mme-v2: 仅 5 行（<30）
- official-bench.json/official_mmmu-mmmu-pro: 仅 13 行（<30）
- official-bench.json/official_matharena-hmmt-feb-2026: 仅 25 行（<30）
- official-bench.json/official_paddlepaddle-real5-omnidocbench: 仅 18 行（<30）
- official-bench.json/official_vclab-polyu-omnicompass: 仅 26 行（<30）
- official-bench.json/official_vlabench-vlabench-primitive-ft-lerobot-video: 仅 1 行（<30）
- official-bench.json/official_actava-chi-bench: 仅 3 行（<30）
- official-bench.json/official_agents-last-exam-agents-last-exam: 仅 9 行（<30）
- official-bench.json/official_allenai-olmocr-bench: 仅 24 行（<30）
- official-bench.json/official_benchflow-skillsbench: 仅 12 行（<30）
- official-bench.json/official_claw-eval-claw-eval: 仅 21 行（<30）
- official-bench.json/official_collinear-ai-cwe-bench: 仅 4 行（<30）
- official-bench.json/official_collinear-ai-yc-bench: 仅 10 行（<30）
- official-bench.json/official_crosbylegal-redlinebench: 仅 15 行（<30）
- official-bench.json/official_facebook-mmi: 仅 5 行（<30）
- official-bench.json/official_google-physical-engineerings-last-exam: 仅 7 行（<30）
- official-bench.json/official_harborframework-terminal-bench: 仅 16 行（<30）
- official-bench.json/official_harborframework-terminal-bench-science: 仅 9 行（<30）
- official-bench.json/official_harness-hub-safeagents-judge-bench: 仅 2 行（<30）
- official-bench.json/official_hkust-nlp-toolathlon: 仅 18 行（<30）
- official-bench.json/official_hongzhuyi-vdebench: 仅 16 行（<30）
- official-bench.json/official_internlm-wildclawbench: 仅 23 行（<30）
- official-bench.json/official_joelniklaus-lexam-hard: 仅 12 行（<30）
- official-bench.json/official_llamaindex-extractbench: 仅 12 行（<30）
- official-bench.json/official_meituan-longcat-wbench: 仅 8 行（<30）
- official-bench.json/official_mercor-apex-v1-extended: 仅 2 行（<30）
- official-bench.json/official_mercor-apex-agents: 仅 14 行（<30）
- official-bench.json/official_mteb-bright: 仅 2 行（<30）
- official-bench.json/official_mteb-arguana: 仅 4 行（<30）
- official-bench.json/official_multimodalart-decision-index-leaderboard: 仅 1 行（<30）
- official-bench.json/official_openai-gsm8k: 仅 28 行（<30）
