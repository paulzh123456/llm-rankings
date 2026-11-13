# 大模型能力分类排行榜（Top 30）· HF + LLM Stats + OpenRouter 三数据源

> 汇总生成时间：**2026-11-13 23:01（UTC+8）**　|　共 **287** 张榜单、**38544** 条模型条目
> **有效数据基础：最近 3 个月（截止 2026-08-13）**　|　全量库 **319** 张 / **39660** 条；窗口外 **32** 张（见附录 C，未删除、可切「全部」找回）

## 说明（必读）

1. **数据来自 3 个独立数据源**：① HF：Hugging Face 站内的官方基准与权威榜单（Space / 配套 dataset，第〇～五章）；② LLM Stats：LLM Stats（https://llm-stats.com，经 Stats API 获取）的跨榜 TrueSkill 综合榜与单基准实测榜（第六章）；③ OpenRouter：OpenRouter（https://openrouter.ai）模型目录，及其聚合的第三方评测 —— Artificial Analysis 三指数与 Design Arena Elo（属第三方口径，非 OpenRouter 自评测，第七章）。各源口径独立，可互相交叉验证（见「多源对照」章节）。
2. **排名一律采用榜单自身的 rank/行序**，未按分数自行重排；不同榜单之间**不可横向比较**（指标口径、评测集、时间点都不同）。
3. **分数列统一展示精度**（按表判定，与 UI 完全一致）：默认 **1 位小数**；**价格类表**用自适应小数（USD/1M 可低到 `0.006`，固定 1 位会把低价截成 `0.0`）；**整表分数都落在 0–1 的表**用 **3 位小数**（如 Agent IPS 分 `0.191`，用 1 位会压成一片相同数字、看不出差别）。名次 / 条数 / 票数 / CI / 参数 / 相对 Δ 仍为整数或原语义；**未做任何单位换算**，完整原始精度见 `csv/` 导出。`—` 表示来源未提供该字段。
4. **以下为已明示的精度例外**（其余一律 1 位）：① **Spearman ρ** 保留 3 位（统计量，1 位会失真）；② **备注列**只按白名单格式化三个键 —— `variance` 2 位、`raw_score` 3 位、`completion_price` 价格自适应档，其余键（license / date / url / modalities 等）**原样不动**，避免把非数值字段当数字处理。
4. 每类榜单取前 30 名；**原始榜单不足 30 个模型的**，全量收录并在该表「口径/说明」中写明实际数量。
5. 部分榜单已停更（HF 上仍可访问但不再更新），其「数据日期」即为最后更新日，请谨慎引用。
6. **时间窗口（有效数据基础）**：本报告按**表级 `as_of`** 只呈现最近 3 个月（截止 2026-08-13）内更新过的榜单；窗口外的 32 张表不参与任何统计与排序，但**未被删除**——逐张列在附录 C，用 `--window-months 0`（或 `all`）可生成全量口径报告。窗口是派生视图，raw/ 与 csv/ 始终全量。

## 数据源总览

| 来源 | 表数 | 条目数 | 数据日期 | 链接 |
|---|---:|---:|---|---|
| LMArena Leaderboard | 139 | 30903 | 2026-11-09 ~ 2026-11-12 | https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset |
| LLM Stats（单基准实测） | 40 | 2387 | 2026-11-13 | https://llm-stats.com/benchmarks |
| OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena） | 32 | 2038 | 2026-11-13 | https://openrouter.ai/models |
| LLM Stats（TrueSkill 跨基准综合） | 30 | 1395 | 2026-11-12 ~ 2026-11-13 | https://llm-stats.com/leaderboards |
| MTEB / MMTEB Leaderboard | 2 | 629 | 2026-11-07 | https://huggingface.co/datasets/mteb/results |
| TabArena Leaderboard | 1 | 108 | 2026-11-06 | https://huggingface.co/spaces/TabArena/leaderboard |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 106 | 2026-09-21 | https://huggingface.co/datasets/Idavidrein/gpqa |
| VBench Leaderboard | 1 | 74 | 2026-10-19 | https://huggingface.co/spaces/Vchitect/VBench_Leaderboard |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 68 | 2026-08-16 | https://huggingface.co/datasets/SWE-bench/SWE-bench_Verified |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 67 | 2026-11-09 | https://huggingface.co/datasets/MBZUAI/longshot-bench |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 65 | 2026-10-07 | https://huggingface.co/datasets/hf-audio/open-asr-leaderboard |
| Red Hat Coding Agent Leaderboard | 3 | 62 | 2026-11-03 | https://huggingface.co/spaces/red-hat-emerging-technologies/coding-agent-leaderboard |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 56 | 2026-09-22 | https://huggingface.co/datasets/ScaleAI/SWE-bench_Pro |
| OpenNLI Leaderboard | 1 | 53 | 2026-11-09 | https://huggingface.co/spaces/dleemiller/open-nli-leaderboard |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 39 | 2026-09-14 | https://huggingface.co/datasets/harborframework/terminal-bench-2.1 |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 38 | 2026-10-19 | https://huggingface.co/datasets/MathArena/aime_2026 |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 35 | 2026-08-17 | https://huggingface.co/datasets/SWE-bench/SWE-bench_Multilingual |
| Open ASR Leaderboard | 1 | 30 | 2026-11-06 | https://huggingface.co/spaces/hf-audio/open_asr_leaderboard |
| Open ASR Leaderboard (Multilingual) | 1 | 30 | 2026-11-06 | https://huggingface.co/spaces/hf-audio/open_asr_leaderboard |
| Open TTS Leaderboard | 1 | 30 | 2026-11-03 | https://huggingface.co/spaces/hf-audio/open_tts_leaderboard |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 26 | 2026-10-19 | https://huggingface.co/datasets/MathArena/hmmt_feb_2026 |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 26 | 2026-11-10 | https://huggingface.co/datasets/VCLab-PolyU/OmniCompass |
| SWE-Arena Model Arena | 1 | 23 | 2026-10-29 | https://huggingface.co/datasets/SWE-Arena/leaderboard_data |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 23 | 2026-08-15 | https://huggingface.co/datasets/internlm/WildClawBench |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 19 | 2026-10-07 | https://huggingface.co/datasets/Delores-Lin/MDPBench |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 18 | 2026-11-02 | https://huggingface.co/datasets/PaddlePaddle/Real5-OmniDocBench |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 18 | 2026-11-12 | https://huggingface.co/datasets/harness-hub/safeagents-judge-bench |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 18 | 2026-08-31 | https://huggingface.co/datasets/hkust-nlp/Toolathlon |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 16 | 2026-11-05 | https://huggingface.co/datasets/hongzhuyi/VDEBench |
| CWE-bench Leaderboard | 1 | 13 | 2026-11-12 | https://huggingface.co/spaces/collinear-ai/cwe-bench-leaderboard |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 13 | 2026-10-05 | https://huggingface.co/datasets/MMMU/MMMU_Pro |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 12 | 2026-09-11 | https://huggingface.co/datasets/joelniklaus/LEXam-hard |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 12 | 2026-10-21 | https://huggingface.co/datasets/llamaindex/ExtractBench |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 11 | 2026-10-30 | https://huggingface.co/datasets/ARTPARK-IISc/Vaani-Benchmark-V1.0 |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 10 | 2026-10-22 | https://huggingface.co/datasets/facebook/mmi |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 10 | 2026-09-14 | https://huggingface.co/datasets/harborframework/terminal-bench-science |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 9 | 2026-10-11 | https://huggingface.co/datasets/IntelligenceLab/Long-Horizon-Terminal-Bench |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 9 | 2026-11-10 | https://huggingface.co/datasets/LocalLLaMA/typed-decisions |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 9 | 2026-10-22 | https://huggingface.co/datasets/agents-last-exam/agents-last-exam |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 9 | 2026-11-12 | https://huggingface.co/datasets/google/physical-engineerings-last-exam |
| SWE-Arena Agent Arena | 1 | 8 | 2026-10-29 | https://huggingface.co/datasets/SWE-Arena/leaderboard_data |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 8 | 2026-10-30 | https://huggingface.co/datasets/meituan-longcat/WBench |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 4 | 2026-11-07 | https://huggingface.co/datasets/collinear-ai/cwe-bench |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 3 | 2026-10-26 | https://huggingface.co/datasets/actava/chi-bench |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 2 | 2026-11-12 | https://huggingface.co/datasets/harborframework/terminal-bench |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 1 | 2026-08-18 | https://huggingface.co/datasets/SWE-bench/SWE-bench_Multimodal |
| HF 官方基准排行榜（eval_results 自动聚合） | 1 | 1 | 2026-11-12 | https://huggingface.co/datasets/multimodalart/decision-index-leaderboard |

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
| 文本对话 · 综合 | Gemini 4 Carbon (High) (1538.3) | Gemini 4 Argon (High) (1530.2) | Claude Opus 5.5 (High) (1513.0) | 2026-11-09 |
| 文本对话 · 综合（风格控制） | Gemini 4 Carbon (High) (1526.2) | Gemini 4 Argon (High) (1521.7) | Muse Wonder (Max) (1510.9) | 2026-11-11 |
| 文本 · 编程 | Gemini 4 Carbon (High) (1563.4) | Claude Opus 5.5 (High) (1542.2) | Gemini 4 Argon (High) (1540.0) | 2026-11-09 |
| 文本 · 数学 | Gemini 4 Argon (High) (1538.3) | Claude Opus 5 (High) (1532.2) | Claude Fable 5.1 (Max) (1530.8) | 2026-11-09 |
| 文本 · 中文 | Gemini 4 Carbon (High) (1614.1) | Gemini 4 Argon (High) (1606.0) | Claude Fable 5.1 (Max) (1580.4) | 2026-11-09 |
| 文本 · 难题(Hard Prompts) | Gemini 4 Carbon (High) (1550.5) | Gemini 4 Argon (High) (1543.2) | Claude Opus 5.5 (High) (1530.9) | 2026-11-09 |
| 文本 · 指令遵循 | Gemini 4 Carbon (High) (1539.6) | Gemini 4 Argon (High) (1537.2) | Claude Opus 5.5 (High) (1535.7) | 2026-11-09 |
| 文本 · 多轮对话 | Gemini 4 Carbon (High) (1568.3) | Gemini 4 Argon (High) (1548.5) | Claude Opus 4.6 (High) (1512.1) | 2026-11-09 |
| Agent 能力（IPS 分） | Claude Fable 5.2 (Max) (0.304) | Claude Opus 5.5 (Max) (0.195) | Gemini 4 Carbon (High) (0.170) | 2026-11-11 |
| 搜索/联网 | Qwen3.8-Max (1259.8) | GPT-5.6 Sol (xHigh) (1257.8) | Claude Opus 4.6 (Search) (1251.7) | 2026-11-09 |
| 文档处理 | Claude Fable 5.1 (Max) (1514.8) | Claude Opus 5 (High) (1508.7) | Claude Opus 4.6 (High) (1507.6) | 2026-11-09 |
| 网页开发 | Claude Fable 5.2 (xHigh) (1837.8) | Claude Opus 5.5 (Max) (1814.7) | Claude Sonnet 5.5 (xHigh) (1772.3) | 2026-11-11 |
| 视觉理解 · 综合 | Claude Fable 5 (High) (1325.6) | Claude Opus 5.5 (High) (1323.8) | Claude Fable 5.1 (Max) (1321.6) | 2026-11-09 |
| 视觉 · OCR | Claude Fable 5 (High) (1337.1) | Claude Opus 5.5 (High) (1332.4) | Gemini 3.8 Flash (High) (1331.9) | 2026-11-09 |
| 图像编辑 | GPT-Image-2.5 Sunburst (1518.6) | GPT-Image-2.5 Flare (1484.0) | GPT-Image-2.6 Sunburst (Medium) (1476.5) | 2026-11-12 |
| 文生图 | GPT-Image-2.5 Sunburst (1428.7) | GPT-Image-2.6 Sunburst (Medium) (1405.6) | GPT-Image-2.5 Flare (1398.2) | 2026-11-12 |
| 文生视频 | Gemini Omni 1.2 Flash (1540.1) | Gemini Omni 1.1 Flash (1513.0) | gemini-omni-flash (1509.4) | 2026-11-09 |
| 图生视频 | Gemini Omni 1.2 Flash (1503.0) | Dreamina Seedance 2.5 (720p) (1494.1) | MiniMax H3 (1493.4) | 2026-11-09 |
| 语音识别（英文主榜，WER 越低越好） | zoom/scribe_v2.1_pro (4.3) | OtterAI/speech-v3.1 (4.5) | microsoft/azure-speech-09-2026 (4.9) | 2026-11-06 |
| 语音合成 | inclusionAI/Ming-3.0-tts-0.5B (0.7) | hexgrad/Kokoro-82M (0.7) | sahilmahendrakar/Paradee-8M-v1.0 (0.7) | 2026-11-03 |
| 文本嵌入（MTEB 英文均值） | BAAI/bge-m3 (77.8) | codefuse-ai/F2LLM-1.7B (69.8) | infly/inf-retriever-v1 (67.7) | 2026-11-07 |
| 文本检索（MTEB Retrieval） | google/gemini-embedding-001 (86.5) | tencent/KaLM-Embedding-Gemma3-12B-2511 (85.9) | Octen/Octen-Embedding-8B (85.6) | 2026-11-07 |
| 代码 · SWE-Bench Verified | Qwen3.8-27B (0.940) | Qwen3.8-27B-FP8 (0.936) | Opus 4.8 (0.868) | 2026-11-03 |
| 代码 · SWE-Arena Agent | Gemini CLI (1018.1) | Qwen Code (1016.0) | Cursor (1015.3) | 2026-10-29 |
| 视频生成质量（VBench T2V） | HiDream-O1-Video (89.7) | Vivy-R-Vision-3B (89.7) | IPOW (88.3) | 2026-10-19 |
| 表格 ML（TabArena） | Kumo-Tabular (default) (1971.0) | LimiX-2 (default) (1959.0) | Kumo-Tabular-Medium (default) (1909.0) | 2026-11-06 |
| 自然语言推理（NLI） | AbsoluteZero-nli-4b (83.7) | finecat-nli-v2-xl (82.6) | AbsoluteZero-nli-2b (82.6) | 2026-11-09 |
| LLM Stats 综合 · 代码与软件工程 | Claude Fable 5.2 (49.9) | Claude Opus 5.5 (48.0) | Claude Sonnet 5.5 (46.2) | 2026-11-12 |
| LLM Stats 综合 · 数学 | Claude Mythos Preview (47.3) | Claude Fable 5.2 (46.8) | Claude Fable 5.1 (43.8) | 2026-11-13 |
| LLM Stats 综合 · 推理 | Claude Fable 5.2 (60.3) | Claude Opus 5.5 (57.7) | Claude Sonnet 5.5 (55.7) | 2026-11-12 |
| LLM Stats 综合 · Agent | Claude Fable 5.2 (46.5) | Claude Mythos 5.2 (44.1) | Claude Opus 5.5 (43.8) | 2026-11-13 |
| LLM Stats · BFCL v4（函数调用，补 HF 缺口） | Qwen3.7 Max (75.0) | Ling 3.0 Flash (73.0) | Qwen3.7-Plus (72.9) | 2026-11-13 |
| LLM Stats · tau3-bench 金融工具调用 | Ling 3.0 Flash Fin (41.0) | Inkling 2 Small (40.4) | Beam 1.0 (36.1) | 2026-11-13 |
| LLM Stats · Finance Agent v2（金融 Agent） | Ling 3.0 Flash Fin (59.8) | Gemini 3.5 Flash (57.9) | Muse Spark 1.1 (57.2) | 2026-11-13 |
| LLM Stats · BrowseComp（联网检索客观分） | Kimi K3.1 Pro (92.1) | LongCat-2.5 (91.9) | GPT-6 Astra (91.5) | 2026-11-13 |
| LLM Stats · IFEval（指令遵循客观分） | LFM3-1.7B (96.7) | Qwen3.5-27B (95.0) | Qwen3.7-Plus (94.6) | 2026-11-13 |
| LLM Stats · OSWorld（GUI Agent） | Qwen3.8 Max (86.1) | Claude Fable 5 (85.0) | Qwen3.8-27B (84.3) | 2026-11-13 |
| OpenRouter 聚合 · Artificial Analysis 智能指数 | anthropic/claude-fable-5.2 (64.6) | google/gemini-4-carbon (60.0) | anthropic/claude-opus-5.5 (59.1) | 2026-11-13 |

（速览覆盖 38/38 个维度；未收录的维度见「附录 A」或下文各章节。）

## 多源对照：Hugging Face × LLM Stats × OpenRouter

> **三源覆盖度（全量口径，不受上方时间窗口约束）**：HF **1846** 个模型 / LLM Stats **387** 个 / OpenRouter **367** 个模型（470 条目录条目）。两源共有 HF∩LS **253**、HF∩OR **196**、LS∩OR **166**、三源共同 **147** 个。
>
> **本章只对「同一基准」的 HF × LLM Stats 配对计算 ρ**（下表 15 组）。OpenRouter 侧是 Artificial Analysis 三指数 + Design Arena + 价格目录，与 HF 侧没有同一基准可配对——跨基准算 ρ 属伪结论，故不纳入；跨源并列属性见界面「多源对照」页（同一模型在三源的表现并列展示，不合成排名）。**模型名匹配是启发式归一化，未匹配 ≠ 该源没有该模型。**

> 两个独立数据源在同一基准上的名次一致性。**ρ 越接近 1 越一致**；ρ 低通常来自口径不同（人类偏好 vs 跨榜综合）或版本差异，不代表谁错。
> 模型名按「去 owner 前缀 / 去括号 / 忽略大小写与符号」归一化后匹配。

| 对照基准 | HF 模型数 | LLM Stats 模型数 | 共同模型 | Spearman ρ | 数据日期（HF / LS） |
|---|---:|---:|---:|---:|---|
| SWE-Bench Verified | 66 | 122 | 27 | 0.907 | 2026-08-16 / 2026-11-13 |
| SWE-Bench Pro | 55 | 64 | 23 | 1.000 | 2026-09-22 / 2026-11-13 |
| SWE-Bench Multilingual | 35 | 50 | 14 | 0.956 | 2026-08-17 / 2026-11-13 |
| Terminal-Bench 2.1 | 39 | 56 | 15 | 0.996 | 2026-09-14 / 2026-11-13 |
| GPQA | 104 | 254 | 33 | 0.987 | 2026-09-21 / 2026-11-13 |
| AIME 2026 | 38 | 28 | 11 | 0.945 | 2026-10-19 / 2026-11-13 |
| MMMU-Pro | 13 | 76 | 7 | 1.000 | 2026-10-05 / 2026-11-13 |
| 编程能力（偏好 vs 综合，口径不同） | 360 | 47 | 30 | 0.393 | 2026-11-09 / 2026-11-12 |
| Toolathlon（工具编排） | 18 | 40 | 7 | 0.714 | 2026-08-31 / 2026-11-13 |

### SWE-Bench Verified

- HF 榜：代码与软件工程·SWE-bench/SWE-bench_Verified（66 个模型，2026-08-16）
- LLM Stats 榜：LLM Stats 基准榜 · SWE-Bench Verified（122 个模型，2026-11-13）
- 共同模型：27 个；Spearman ρ = 0.907

| 模型 | HF 名次 | HF 分数 | LLM Stats 名次 | LLM Stats 分数 | Δ名次 |
|---|---:|---:|---:|---:|---:|
| MiniMaxAI/MiniMax-M3 | 7 | 80.5 | 13 | 80.5 | -6 |
| moonshotai/Kimi-K2.6 | 8 | 80.2 | 16 | 80.2 | -8 |
| thinkingmachines/Inkling-Small | 9 | 80.2 | 15 | 80.2 | -6 |
| deepseek-ai/DeepSeek-V4-Flash | 10 | 79.0 | 23 | 78.6 | -13 |
| XiaomiMiMo/MiMo-V2.5-Pro | 12 | 78.9 | 21 | 78.9 | -9 |
| tencent/Hy3 | 14 | 78.0 | 24 | 78.0 | -10 |
| zai-org/GLM-5 | 15 | 77.8 | 27 | 77.8 | -12 |
| thinkingmachines/Inkling | 17 | 77.6 | 29 | 77.6 | -12 |
| Qwen/Qwen3.6-27B | 18 | 77.2 | 32 | 77.2 | -14 |
| Qwen/Qwen3.5-397B-A17B | 19 | 76.4 | 35 | 76.4 | -16 |
| meta-models/Muse-Glimmer-30B | 20 | 76.0 | 40 | 76.0 | -20 |
| MiniMaxAI/MiniMax-M2.5 | 21 | 75.8 | 17 | 80.2 | +4 |
| stepfun-ai/Step-3.5-Flash | 26 | 74.4 | 46 | 74.4 | -20 |
| MiniMaxAI/MiniMax-M2.1 | 29 | 74.0 | 83 | 67.0 | -54 |
| zai-org/GLM-4.7 | 31 | 73.8 | 47 | 73.8 | -16 |
| XiaomiMiMo/MiMo-V2-Flash | 32 | 73.4 | 51 | 73.4 | -19 |
| Qwen/Qwen3.6-35B-A3B | 33 | 73.4 | 52 | 73.4 | -19 |
| Qwen/Qwen3.5-27B | 34 | 72.4 | 60 | 72.4 | -26 |
| Qwen/Qwen3.5-122B-A10B | 36 | 72.0 | 61 | 72.0 | -25 |
| moonshotai/Kimi-K2-Thinking | 38 | 71.3 | 63 | 71.3 | -25 |
| poolside/Laguna-XS-2.1 | 40 | 70.9 | 65 | 70.9 | -25 |
| moonshotai/Kimi-K2.5 | 41 | 70.8 | 33 | 76.8 | +8 |
| MiniMaxAI/MiniMax-M2 | 47 | 69.4 | 75 | 69.4 | -28 |
| CohereLabs/North-Mini-Code-1.0 | 50 | 67.6 | 81 | 67.6 | -31 |
| zai-org/GLM-4.5 | 52 | 64.2 | 88 | 64.2 | -36 |
| zai-org/GLM-4.7-Flash | 61 | 59.2 | 95 | 59.2 | -34 |
| zai-org/GLM-4.5-Air | 62 | 57.6 | 96 | 57.6 | -34 |

### SWE-Bench Pro

- HF 榜：代码与软件工程·ScaleAI/SWE-bench_Pro（55 个模型，2026-09-22）
- LLM Stats 榜：LLM Stats 基准榜 · SWE-Bench Pro（64 个模型，2026-11-13）
- 共同模型：23 个；Spearman ρ = 1.000

| 模型 | HF 名次 | HF 分数 | LLM Stats 名次 | LLM Stats 分数 | Δ名次 |
|---|---:|---:|---:|---:|---:|
| tencent/Hy4-preview | 6 | 65.7 | 9 | 65.7 | -3 |
| Qwen/Qwen3.8-Flash-Next | 9 | 62.5 | 18 | 62.5 | -9 |
| zai-org/GLM-5.2 | 11 | 62.1 | 19 | 62.1 | -8 |
| Qwen/Qwen3.8-27B | 12 | 61.7 | 20 | 61.7 | -8 |
| poolside/Laguna-S-2.1 | 19 | 59.4 | 23 | 59.4 | -4 |
| MiniMaxAI/MiniMax-M3 | 20 | 59.0 | 24 | 59.0 | -4 |
| moonshotai/Kimi-K2.6 | 21 | 58.6 | 27 | 58.6 | -6 |
| zai-org/GLM-5.1 | 22 | 58.4 | 28 | 58.4 | -6 |
| tencent/Hy3 | 24 | 57.9 | 29 | 57.9 | -5 |
| XiaomiMiMo/MiMo-V2.5-Pro | 25 | 57.2 | 33 | 57.2 | -8 |
| inclusionAI/Ling-3.0-flash | 26 | 56.6 | 36 | 56.6 | -10 |
| stepfun-ai/Step-3.7-Flash | 27 | 56.3 | 39 | 56.3 | -12 |
| MiniMaxAI/MiniMax-M2.7 | 28 | 56.2 | 40 | 56.2 | -12 |
| XiaomiMiMo/MiMo-V2.5 | 29 | 56.1 | 41 | 56.1 | -12 |
| thinkingmachines/Inkling-Small | 30 | 55.9 | 42 | 55.9 | -12 |
| MiniMaxAI/MiniMax-M2.5 | 31 | 55.4 | 43 | 55.4 | -12 |
| Qwen/Qwen3.6-27B | 35 | 53.5 | 49 | 53.5 | -14 |
| deepseek-ai/DeepSeek-V4-Flash | 36 | 52.6 | 54 | 52.3 | -18 |
| meta-models/Muse-Glimmer-30B | 38 | 51.2 | 56 | 51.2 | -18 |
| moonshotai/Kimi-K2.5 | 39 | 50.7 | 58 | 50.7 | -19 |
| Qwen/Qwen3.6-35B-A3B | 41 | 49.5 | 59 | 49.5 | -18 |
| poolside/Laguna-XS-2.1 | 43 | 47.6 | 60 | 47.6 | -17 |
| CohereLabs/North-Mini-Code-1.0 | 49 | 40.2 | 62 | 40.2 | -13 |

### SWE-Bench Multilingual

- HF 榜：代码与软件工程·SWE-bench/SWE-bench_Multilingual（35 个模型，2026-08-17）
- LLM Stats 榜：LLM Stats 基准榜 · SWE-Bench Multilingual（50 个模型，2026-11-13）
- 共同模型：14 个；Spearman ρ = 0.956

| 模型 | HF 名次 | HF 分数 | LLM Stats 名次 | LLM Stats 分数 | Δ名次 |
|---|---:|---:|---:|---:|---:|
| tencent/Hy4-preview | 2 | 82.9 | 7 | 82.9 | -5 |
| Qwen/Qwen3.8-Flash-Next | 5 | 81.0 | 9 | 81.0 | -4 |
| moonshotai/Kimi-K2.6 | 10 | 76.7 | 15 | 76.7 | -5 |
| MiniMaxAI/MiniMax-M2.7 | 11 | 76.5 | 16 | 76.5 | -5 |
| tencent/Hy3 | 13 | 75.8 | 18 | 75.8 | -5 |
| deepseek-ai/DeepSeek-V4-Flash | 16 | 73.3 | 28 | 70.2 | -12 |
| moonshotai/Kimi-K2.5 | 17 | 73.0 | 22 | 73.0 | -5 |
| inclusionAI/Ling-3.0-flash | 18 | 72.4 | 24 | 72.4 | -6 |
| XiaomiMiMo/MiMo-V2-Flash | 19 | 71.7 | 26 | 71.7 | -7 |
| Qwen/Qwen3.6-27B | 21 | 71.3 | 27 | 71.3 | -6 |
| Qwen/Qwen3.5-397B-A17B | 22 | 69.3 | 30 | 69.3 | -8 |
| Qwen/Qwen3.6-35B-A3B | 26 | 67.2 | 33 | 67.2 | -7 |
| poolside/Laguna-XS-2.1 | 28 | 63.1 | 37 | 63.1 | -9 |
| moonshotai/Kimi-K2-Instruct | 32 | 47.3 | 44 | 47.3 | -12 |

### Terminal-Bench 2.1

- HF 榜：终端与技能 Agent·harborframework/terminal-bench-2.1（39 个模型，2026-09-14）
- LLM Stats 榜：LLM Stats 基准榜 · Terminal-Bench 2.1（56 个模型，2026-11-13）
- 共同模型：15 个；Spearman ρ = 0.996

| 模型 | HF 名次 | HF 分数 | LLM Stats 名次 | LLM Stats 分数 | Δ名次 |
|---|---:|---:|---:|---:|---:|
| deepseek-ai/DeepSeek-V4.1-Flash | 1 | 90.6 | 2 | 90.6 | -1 |
| zai-org/GLM-5.3 | 3 | 88.2 | 10 | 88.2 | -7 |
| deepseek-ai/DeepSeek-V4-Pro-0813 | 4 | 87.9 | 11 | 87.9 | -7 |
| tencent/Hy4-preview | 8 | 85.4 | 16 | 85.4 | -8 |
| zai-org/GLM-5.3-Flash | 9 | 84.3 | 18 | 84.3 | -9 |
| deepseek-ai/DeepSeek-V4-Flash-Vision-Exp | 11 | 83.9 | 20 | 83.9 | -9 |
| zai-org/GLM-5.2 | 12 | 82.7 | 24 | 82.7 | -12 |
| deepseek-ai/DeepSeek-V4-Flash-0731 | 13 | 82.7 | 23 | 82.7 | -10 |
| Qwen/Qwen3.8-27B | 23 | 73.0 | 30 | 73.0 | -7 |
| tencent/Hy3 | 24 | 71.7 | 31 | 71.7 | -7 |
| poolside/Laguna-S-2.1 | 26 | 70.2 | 34 | 70.2 | -8 |
| thinkingmachines/Inkling-Small | 28 | 64.7 | 38 | 64.7 | -10 |
| thinkingmachines/Inkling | 30 | 63.8 | 39 | 63.8 | -9 |
| stepfun-ai/Step-3.7-Flash | 32 | 59.5 | 42 | 59.5 | -10 |
| meta-models/Muse-Glimmer-30B | 36 | 51.7 | 48 | 51.7 | -12 |

### GPQA

- HF 榜：科学与知识·Idavidrein/gpqa（104 个模型，2026-09-21）
- LLM Stats 榜：LLM Stats 基准榜 · GPQA（254 个模型，2026-11-13）
- 共同模型：33 个；Spearman ρ = 0.987

| 模型 | HF 名次 | HF 分数 | LLM Stats 名次 | LLM Stats 分数 | Δ名次 |
|---|---:|---:|---:|---:|---:|
| moonshotai/Kimi-K3.1-Pro | 2 | 94.2 | 5 | 94.2 | -3 |
| moonshotai/Kimi-K3 | 3 | 93.5 | 9 | 93.5 | -6 |
| thinkingmachines/Inkling-2-Small | 5 | 93.0 | 11 | 93.0 | -6 |
| tencent/Hy4-preview | 8 | 92.3 | 18 | 92.3 | -10 |
| Qwen/Qwen3.8-Flash-Next | 9 | 91.7 | 22 | 91.7 | -13 |
| zai-org/GLM-5.2 | 10 | 91.2 | 24 | 91.2 | -14 |
| deepseek-ai/DeepSeek-V4.1-Flash | 12 | 90.9 | 25 | 90.9 | -13 |
| moonshotai/Kimi-K2.6 | 14 | 90.5 | 27 | 90.5 | -13 |
| tencent/Hy3 | 15 | 90.4 | 29 | 90.4 | -14 |
| thinkingmachines/Inkling-Small | 19 | 89.5 | 36 | 89.5 | -17 |
| Qwen/Qwen3.8-27B | 21 | 89.2 | 39 | 89.2 | -18 |
| Qwen/Qwen3.5-397B-A17B | 25 | 88.4 | 44 | 88.4 | -19 |
| deepseek-ai/DeepSeek-V4-Flash | 29 | 88.1 | 56 | 87.4 | -27 |
| Qwen/Qwen3.6-27B | 32 | 87.8 | 52 | 87.8 | -20 |
| moonshotai/Kimi-K2.5 | 33 | 87.6 | 53 | 87.6 | -20 |
| Qwen/Qwen3.5-122B-A10B | 38 | 86.6 | 62 | 86.6 | -24 |
| zai-org/GLM-5.1 | 42 | 86.2 | 65 | 86.2 | -23 |
| Qwen/Qwen3.6-35B-A3B | 45 | 86.0 | 66 | 86.0 | -21 |
| zai-org/GLM-4.7 | 47 | 85.7 | 67 | 85.7 | -20 |
| Qwen/Qwen3.5-27B | 49 | 85.5 | 71 | 85.5 | -22 |
| moonshotai/Kimi-K2-Thinking | 53 | 84.5 | 77 | 84.5 | -24 |
| meta-models/Muse-Glimmer-30B | 58 | 83.5 | 84 | 83.5 | -26 |
| XiaomiMiMo/MiMo-V2-Flash | 59 | 83.3 | 83 | 83.7 | -24 |
| openai/gpt-oss-120b | 64 | 80.9 | 108 | 80.1 | -44 |
| MiniMaxAI/MiniMax-M2.1 | 65 | 80.8 | 102 | 81.0 | -37 |
| meituan-longcat/LongCat-Flash-Thinking-2601 | 66 | 80.5 | 107 | 80.5 | -41 |
| LGAI-EXAONE/EXAONE-4.5-33B | 67 | 80.5 | 106 | 80.5 | -39 |
| zai-org/GLM-4.7-Flash | 74 | 75.2 | 127 | 75.2 | -53 |
| openai/gpt-oss-20b | 76 | 74.2 | 146 | 71.5 | -70 |
| zai-org/GLM-4.5-Air | 80 | 71.7 | 130 | 75.0 | -50 |
| deepseek-ai/DeepSeek-R1 | 81 | 71.5 | 100 | 81.0 | -19 |
| XiaomiMiMo/MiMo-V2.5-Pro | 84 | 66.7 | 165 | 66.7 | -81 |
| deepseek-ai/DeepSeek-V3 | 87 | 58.2 | 187 | 59.1 | -100 |

### AIME 2026

- HF 榜：数学·MathArena/aime_2026（38 个模型，2026-10-19）
- LLM Stats 榜：LLM Stats 基准榜 · AIME 2026（28 个模型，2026-11-13）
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
| Qwen/Qwen3.5-397B-A17B | 20 | 93.3 | 19 | 91.3 | +1 |
| inclusionAI/Ling-3.0-flash | 23 | 93.2 | 15 | 93.2 | +8 |
| Qwen/Qwen3.6-35B-A3B | 24 | 92.7 | 16 | 92.7 | +8 |
| LGAI-EXAONE/EXAONE-4.5-33B | 25 | 92.6 | 17 | 92.6 | +8 |

### MMMU-Pro

- HF 榜：视觉与视频·MMMU/MMMU_Pro（13 个模型，2026-10-05）
- LLM Stats 榜：LLM Stats 基准榜 · MMMU-Pro（76 个模型，2026-11-13）
- 共同模型：7 个；Spearman ρ = 1.000

| 模型 | HF 名次 | HF 分数 | LLM Stats 名次 | LLM Stats 分数 | Δ名次 |
|---|---:|---:|---:|---:|---:|
| moonshotai/Kimi-K3.1-Pro | 1 | 90.0 | 2 | 84.1 | -1 |
| moonshotai/Kimi-K2.6 | 3 | 79.4 | 17 | 80.1 | -14 |
| moonshotai/Kimi-K2.5 | 4 | 78.5 | 21 | 78.5 | -17 |
| Qwen/Qwen3.6-27B | 6 | 75.8 | 33 | 75.8 | -27 |
| Qwen/Qwen3.6-35B-A3B | 7 | 75.3 | 35 | 75.3 | -28 |
| Qwen/Qwen3.5-27B | 8 | 75.0 | 37 | 75.0 | -29 |
| Qwen/Qwen2.5-VL-7B-Instruct | 10 | 34.3 | 73 | 38.3 | -63 |

### 编程能力（偏好 vs 综合，口径不同）

- HF 榜：LMArena 文本·主榜·编程(Coding)（360 个模型，2026-11-09）
- LLM Stats 榜：LLM Stats 综合榜 · 代码与软件工程（47 个模型，2026-11-12）
- 共同模型：30 个；Spearman ρ = 0.393

| 模型 | HF 名次 | HF 分数 | LLM Stats 名次 | LLM Stats 分数 | Δ名次 |
|---|---:|---:|---:|---:|---:|
| Gemini 4 Carbon (High) | 1 | 1563.4 | 4 | 45.6 | -3 |
| Claude Opus 5.5 (High) | 2 | 1542.2 | 2 | 48.0 | +0 |
| Gemini 4 Argon (High) | 3 | 1540.0 | 10 | 41.4 | -7 |
| MiMo-V2.6-Pro | 5 | 1533.1 | 24 | 37.2 | -19 |
| Claude Opus 5 (High) | 7 | 1531.1 | 21 | 37.5 | -14 |
| Claude Fable 5.1 (Max) | 9 | 1527.0 | 38 | 34.5 | -29 |
| Claude Fable 5 (High) | 11 | 1518.6 | 8 | 41.9 | +3 |
| Muse Wonder (Max) | 12 | 1517.4 | 13 | 39.3 | -1 |
| Claude Opus 4.7 | 13 | 1515.3 | 39 | 34.1 | -26 |
| Gemini 3.8 Flash (High) | 14 | 1510.6 | 44 | 32.8 | -30 |
| Muse Spark 1.3 (Max) | 16 | 1507.9 | 22 | 37.5 | -6 |
| Kimi K3 (Max) | 18 | 1505.5 | 14 | 38.7 | +4 |
| DeepSeek-V4.1-Flash-20260910 (Max) | 20 | 1503.4 | 16 | 38.6 | +4 |
| Qwen3.8-Max | 22 | 1502.6 | 31 | 36.0 | -9 |
| Claude Sonnet 5.5 (xHigh) | 25 | 1500.2 | 3 | 46.2 | +22 |
| GLM-5.3 (Max) | 26 | 1499.0 | 19 | 37.8 | +7 |
| GPT-5.6 Sol (xHigh) | 32 | 1495.2 | 12 | 40.4 | +20 |
| GPT-6 Astra (Max) | 33 | 1494.4 | 6 | 44.1 | +27 |
| Kimi K2.6 | 38 | 1488.9 | 48 | 32.4 | -10 |
| Claude Opus 4.8 | 44 | 1486.4 | 20 | 37.6 | +24 |
| GPT-6.1 Sol (Max) | 45 | 1486.0 | 17 | 38.0 | +28 |
| GPT-5.6 Terra (xHigh) | 47 | 1485.6 | 25 | 37.0 | +22 |
| Claude Sonnet 5 (High) | 51 | 1483.2 | 43 | 32.9 | +8 |
| GPT-5.5 | 52 | 1482.6 | 37 | 34.5 | +15 |
| Kimi K3.1 Pro (Max) | 60 | 1476.7 | 11 | 40.9 | +49 |
| DeepSeek-V4-Pro (High, 20260813) | 75 | 1467.3 | 28 | 36.7 | +47 |
| Mistral Large 4 | 90 | 1456.8 | 35 | 34.8 | +55 |
| Inkling 2 Small | 91 | 1456.6 | 30 | 36.1 | +61 |
| Claude Haiku 5.5 (High) | 96 | 1454.1 | 23 | 37.5 | +73 |
| Grok 4.7 (xHigh) | 148 | 1425.0 | 41 | 33.2 | +107 |

### Toolathlon（工具编排）

- HF 榜：终端与技能 Agent·hkust-nlp/Toolathlon（18 个模型，2026-08-31）
- LLM Stats 榜：LLM Stats 基准榜 · Toolathlon（工具编排）（40 个模型，2026-11-13）
- 共同模型：7 个；Spearman ρ = 0.714

| 模型 | HF 名次 | HF 分数 | LLM Stats 名次 | LLM Stats 分数 | Δ名次 |
|---|---:|---:|---:|---:|---:|
| moonshotai/Kimi-K3 | 2 | 76.5 | 7 | 73.2 | -5 |
| deepseek-ai/DeepSeek-V4-Pro-0813 | 5 | 74.1 | 4 | 74.1 | +1 |
| tencent/Hy4-preview | 6 | 74.1 | 3 | 74.1 | +3 |
| Qwen/Qwen3.8-Flash-Next | 8 | 73.5 | 6 | 73.5 | +2 |
| zai-org/GLM-5.3 | 9 | 73.0 | 8 | 73.0 | +1 |
| deepseek-ai/DeepSeek-V4-Flash-0731 | 13 | 70.3 | 31 | 43.5 | -18 |
| poolside/Laguna-S-2.1 | 16 | 49.7 | 23 | 49.7 | -7 |

## 目录

- **〇、HF 官方基准实测榜（32 个官方基准 · eval_results 实测 · 含数学/知识/Agent/文档）**（32 张表）
  - 综合/其他·ARTPARK-IISc/Vaani-Benchmark-V1.0（11 条）
  - 文档与 OCR·Delores-Lin/MDPBench（19 条）
  - 科学与知识·Idavidrein/gpqa（106 条）
  - 终端与技能 Agent·IntelligenceLab/Long-Horizon-Terminal-Bench（9 条）
  - 决策与安全·LocalLLaMA/typed-decisions（9 条）
  - 综合/其他·MBZUAI/longshot-bench（67 条）
  - 视觉与视频·MMMU/MMMU_Pro（13 条）
  - 数学·MathArena/aime_2026（38 条）
  - 数学·MathArena/hmmt_feb_2026（26 条）
  - 文档与 OCR·PaddlePaddle/Real5-OmniDocBench（18 条）
  - 代码与软件工程·SWE-bench/SWE-bench_Multilingual（35 条）
  - 代码与软件工程·SWE-bench/SWE-bench_Multimodal（1 条）
  - 代码与软件工程·SWE-bench/SWE-bench_Verified（68 条）
  - 代码与软件工程·ScaleAI/SWE-bench_Pro（56 条）
  - 视觉与视频·VCLab-PolyU/OmniCompass（26 条）
  - 长程 Agent·actava/chi-bench（3 条）
  - 长程 Agent·agents-last-exam/agents-last-exam（9 条）
  - 代码与软件工程·collinear-ai/cwe-bench（4 条）
  - 视觉与视频·facebook/mmi（10 条）
  - 科学与知识·google/physical-engineerings-last-exam（9 条）
  - 终端与技能 Agent·harborframework/terminal-bench（2 条）
  - 终端与技能 Agent·harborframework/terminal-bench-2.1（39 条）
  - 终端与技能 Agent·harborframework/terminal-bench-science（10 条）
  - 决策与安全·harness-hub/safeagents-judge-bench（18 条）
  - 语音识别·hf-audio/open-asr-leaderboard（65 条）
  - 终端与技能 Agent·hkust-nlp/Toolathlon（18 条）
  - 综合/其他·hongzhuyi/VDEBench（16 条）
  - 视觉与视频·internlm/WildClawBench（23 条）
  - 法律·joelniklaus/LEXam-hard（12 条）
  - 文档与 OCR·llamaindex/ExtractBench（12 条）
  - 视觉与视频·meituan-longcat/WBench（8 条）
  - 决策与安全·multimodalart/decision-index-leaderboard（1 条）
- **一、文本对话与知识推理（LMArena 人类偏好）**（98 张表）
  - LMArena 文本·风格控制·综合(Overall)（421 条）
  - LMArena 文本·风格控制·英语(English)（421 条）
  - LMArena 文本·风格控制·中文(Chinese)（395 条）
  - LMArena 文本·风格控制·编程(Coding)（416 条）
  - LMArena 文本·风格控制·数学(Math)（404 条）
  - LMArena 文本·风格控制·创意写作(Creative Writing)（419 条）
  - LMArena 文本·风格控制·指令遵循(Instruction Following)（421 条）
  - LMArena 文本·风格控制·多轮对话(Multi-Turn)（419 条）
  - LMArena 文本·风格控制·长查询(Longer Query)（399 条）
  - LMArena 文本·风格控制·难题(Hard Prompts)（421 条）
  - LMArena 文本·风格控制·难题·英文(Hard Prompts English)（419 条）
  - LMArena 文本·风格控制·专家级(Expert)（371 条）
  - LMArena 文本·风格控制·去并列(Exclude Ties)（421 条）
  - LMArena 文本·风格控制·非英语(Non-English)（421 条）
  - LMArena 文本·风格控制·法语(French)（301 条）
  - LMArena 文本·风格控制·德语(German)（320 条）
  - LMArena 文本·风格控制·日语(Japanese)（288 条）
  - LMArena 文本·风格控制·韩语(Korean)（289 条）
  - LMArena 文本·风格控制·波兰语(Polish)（243 条）
  - LMArena 文本·风格控制·俄语(Russian)（385 条）
  - LMArena 文本·风格控制·西班牙语(Spanish)（304 条）
  - LMArena 文本·风格控制·行业·商业/管理/金融运营（414 条）
  - LMArena 文本·风格控制·行业·娱乐/体育/传媒（419 条）
  - LMArena 文本·风格控制·行业·法律与政府（393 条）
  - LMArena 文本·风格控制·行业·生命/物理/社会科学（419 条）
  - LMArena 文本·风格控制·行业·数学（402 条）
  - LMArena 文本·风格控制·行业·医疗健康（391 条）
  - LMArena 文本·风格控制·行业·软件与 IT 服务（421 条）
  - LMArena 文本·风格控制·行业·写作/文学/语言（420 条）
  - LMArena 文本·事实性·综合(Overall)（190 条）
  - LMArena 文本·事实性·英语(English)（185 条）
  - LMArena 文本·事实性·中文(Chinese)（121 条）
  - LMArena 文本·事实性·编程(Coding)（170 条）
  - LMArena 文本·事实性·数学(Math)（121 条）
  - LMArena 文本·事实性·创意写作(Creative Writing)（156 条）
  - LMArena 文本·事实性·指令遵循(Instruction Following)（175 条）
  - LMArena 文本·事实性·多轮对话(Multi-Turn)（157 条）
  - LMArena 文本·事实性·长查询(Longer Query)（175 条）
  - LMArena 文本·事实性·难题(Hard Prompts)（188 条）
  - LMArena 文本·事实性·难题·英文(Hard Prompts English)（173 条）
  - LMArena 文本·事实性·专家级(Expert)（129 条）
  - LMArena 文本·事实性·去并列(Exclude Ties)（189 条）
  - LMArena 文本·事实性·非英语(Non-English)（188 条）
  - LMArena 文本·事实性·法语(French)（94 条）
  - LMArena 文本·事实性·德语(German)（55 条）
  - LMArena 文本·事实性·日语(Japanese)（52 条）
  - LMArena 文本·事实性·韩语(Korean)（51 条）
  - LMArena 文本·事实性·波兰语(Polish)（70 条）
  - LMArena 文本·事实性·俄语(Russian)（143 条）
  - LMArena 文本·事实性·西班牙语(Spanish)（98 条）
  - LMArena 文本·事实性·行业·商业/管理/金融运营（162 条）
  - LMArena 文本·事实性·行业·娱乐/体育/传媒（165 条）
  - LMArena 文本·事实性·行业·法律与政府（131 条）
  - LMArena 文本·事实性·行业·生命/物理/社会科学（153 条）
  - LMArena 文本·事实性·行业·数学（116 条）
  - LMArena 文本·事实性·行业·医疗健康（127 条）
  - LMArena 文本·事实性·行业·软件与 IT 服务（178 条）
  - LMArena 文本·事实性·行业·写作/文学/语言（170 条）
  - LMArena 文档处理·综合(Overall)（46 条）
  - LMArena 文档·风格控制·综合(Overall)（46 条）
  - LMArena 搜索/联网·综合(Overall)（42 条）
  - LMArena 搜索·事实性·综合(Overall)（40 条）
  - LMArena 搜索·风格控制·综合(Overall)（42 条）
  - LMArena Agent 综合能力（59 条）
  - LMArena Agent·Shell/环境操作可靠性（59 条）
  - LMArena Agent·任务结果明确性（59 条）
  - LMArena Agent·可操控性（59 条）
  - LMArena Agent·工具调用幻觉（59 条）
  - LMArena Agent·赞誉/抱怨表达（59 条）
  - LMArena 文本·综合(Overall)（421 条）
  - LMArena 文本·主榜·英语(English)（421 条）
  - LMArena 文本·主榜·中文(Chinese)（395 条）
  - LMArena 文本·主榜·编程(Coding)（416 条）
  - LMArena 文本·主榜·数学(Math)（404 条）
  - LMArena 文本·主榜·创意写作(Creative Writing)（419 条）
  - LMArena 文本·主榜·指令遵循(Instruction Following)（421 条）
  - LMArena 文本·主榜·多轮对话(Multi-Turn)（419 条）
  - LMArena 文本·主榜·长查询(Longer Query)（399 条）
  - LMArena 文本·主榜·难题(Hard Prompts)（421 条）
  - LMArena 文本·主榜·难题·英文(Hard Prompts English)（419 条）
  - LMArena 文本·主榜·专家级(Expert)（371 条）
  - LMArena 文本·主榜·去并列(Exclude Ties)（421 条）
  - LMArena 文本·主榜·非英语(Non-English)（421 条）
  - LMArena 文本·主榜·法语(French)（301 条）
  - LMArena 文本·主榜·德语(German)（320 条）
  - LMArena 文本·主榜·日语(Japanese)（288 条）
  - LMArena 文本·主榜·韩语(Korean)（289 条）
  - LMArena 文本·主榜·波兰语(Polish)（244 条）
  - LMArena 文本·主榜·俄语(Russian)（385 条）
  - LMArena 文本·主榜·西班牙语(Spanish)（303 条）
  - LMArena 文本·主榜·行业·商业/管理/金融运营（414 条）
  - LMArena 文本·主榜·行业·娱乐/体育/传媒（419 条）
  - LMArena 文本·主榜·行业·法律与政府（393 条）
  - LMArena 文本·主榜·行业·生命/物理/社会科学（419 条）
  - LMArena 文本·主榜·行业·数学（401 条）
  - LMArena 文本·主榜·行业·医疗健康（390 条）
  - LMArena 文本·主榜·行业·软件与 IT 服务（421 条）
  - LMArena 文本·主榜·行业·写作/文学/语言（420 条）
- **二、多模态理解与图像/视频生成（LMArena + 视觉榜）**（41 张表）
  - LMArena 视觉理解·综合（167 条）
  - LMArena 视觉理解·英文（167 条）
  - LMArena 视觉理解·中文（135 条）
  - LMArena 视觉理解·OCR（123 条）
  - LMArena 视觉理解·图表理解（123 条）
  - LMArena 视觉理解·作业题（118 条）
  - LMArena 视觉理解·实体识别（52 条）
  - LMArena 视觉理解·幽默（102 条）
  - LMArena 视觉理解·图像描述（34 条）
  - LMArena 视觉理解·视觉创意写作（106 条）
  - LMArena 视觉理解·风格控制·综合（167 条）
  - LMArena 视觉理解·风格控制·英文（167 条）
  - LMArena 视觉理解·风格控制·中文（135 条）
  - LMArena 视觉理解·风格控制·OCR（123 条）
  - LMArena 视觉理解·风格控制·图表理解（123 条）
  - LMArena 视觉理解·风格控制·作业题（118 条）
  - LMArena 视觉理解·风格控制·实体识别（52 条）
  - LMArena 视觉理解·风格控制·幽默（102 条）
  - LMArena 视觉理解·风格控制·图像描述（34 条）
  - LMArena 视觉理解·风格控制·视觉创意写作（106 条）
  - LMArena 网页开发·综合（156 条）
  - LMArena 网页开发·网页开发（156 条）
  - LMArena 网页开发·网页开发·HTML（155 条）
  - LMArena 网页开发·网页开发·React（140 条）
  - LMArena 网页开发·图生网页（65 条）
  - LMArena 图像编辑·综合（64 条）
  - LMArena 图像编辑·多图编辑（47 条）
  - LMArena 图像编辑·智能体式（24 条）
  - LMArena 图像编辑·多图编辑·智能体式（18 条）
  - LMArena 文生图·综合（85 条）
  - LMArena 文生图·艺术（85 条）
  - LMArena 文生图·写实（85 条）
  - LMArena 文生图·人像（85 条）
  - LMArena 文生图·卡通（85 条）
  - LMArena 文生图·3D 建模（85 条）
  - LMArena 文生图·商业设计（85 条）
  - LMArena 文生图·文字渲染（85 条）
  - LMArena 文生图·智能体式（28 条）
  - LMArena 文生视频·综合（50 条）
  - LMArena 图生视频·综合（50 条）
  - LMArena 视频编辑·综合（12 条）
- **三、代码与软件工程能力**（6 张表）
  - SWE-Arena 编码 Agent 竞技场（Elo）（8 条）
  - SWE-Arena 代码模型竞技场（Elo）（23 条）
  - Terminal-Bench 2.0（终端 Agent 任务解决率）（2 条）
  - SWE-Bench Verified（真实 GitHub issue 修复，第三方 harness 实测）（30 条）
  - SWE-Bench Pro — Ansible 子集（长上下文真实工程任务）（30 条）
  - CWE-bench v2（安全漏洞修复，公开 100 题）（13 条）
- **四、语音识别与语音合成**（3 张表）
  - 语音识别·英文主榜（平均 WER）（30 条）
  - 语音识别·多语言榜（Language averages）（30 条）
  - 语音合成·英文主榜（TTS，平均 WER）（30 条）
- **五、嵌入检索、工具调用与其他专项能力**（5 张表）
  - 文本嵌入/检索（MTEB 英文任务均值）（257 条）
  - 文本检索（MTEB Retrieval 任务均值）（372 条）
  - 表格机器学习（TabArena Elo）（108 条）
  - 自然语言推理 NLI（OpenNLI 综合 skill 分）（53 条）
  - 视频生成（VBench 文生视频总分）（74 条）
- **六、LLM Stats 第二数据源（30 张跨榜综合榜 + 40 张单基准实测榜）**（70 张表）
  - LLM Stats 综合榜 · 代码与软件工程（48 条）
  - LLM Stats 综合榜 · 数学（50 条）
  - LLM Stats 综合榜 · 推理（50 条）
  - LLM Stats 综合榜 · 通用能力（48 条）
  - LLM Stats 综合榜 · 对话（50 条）
  - LLM Stats 综合榜 · 长上下文（50 条）
  - LLM Stats 综合榜 · 指令遵循（50 条）
  - LLM Stats 综合榜 · 写作（49 条）
  - LLM Stats 综合榜 · Agent（48 条）
  - LLM Stats 综合榜 · 工具调用（50 条）
  - LLM Stats 综合榜 · 视觉理解（49 条）
  - LLM Stats 综合榜 · 多模态（49 条）
  - LLM Stats 综合榜 · 语音（8 条）
  - LLM Stats 综合榜 · 金融（50 条）
  - LLM Stats 综合榜 · 法律（49 条）
  - LLM Stats 综合榜 · 医疗健康（50 条）
  - LLM Stats 综合榜 · 科学（39 条）
  - LLM Stats 综合榜 · 知识（37 条）
  - LLM Stats 综合榜 · 安全与对齐（50 条）
  - LLM Stats 综合榜 · 检索与联网（50 条）
  - LLM Stats 综合榜 · 空间推理（50 条）
  - LLM Stats 综合榜 · 视频理解（35 条）
  - LLM Stats 综合榜 · 生物学（50 条）
  - LLM Stats 综合榜 · 物理学（50 条）
  - LLM Stats 综合榜 · 结构化输出（50 条）
  - LLM Stats 综合榜 · 创造力（49 条）
  - LLM Stats 综合榜 · 经济学（40 条）
  - LLM Stats 综合榜 · 图像转文字（OCR/VQA）（50 条）
  - LLM Stats 综合榜 · 视觉定位（47 条）
  - LLM Stats 综合榜 · 前端开发（50 条）
  - LLM Stats 基准榜 · SWE-Bench Verified（123 条）
  - LLM Stats 基准榜 · SWE-Bench Pro（64 条）
  - LLM Stats 基准榜 · SWE-Bench Multilingual（51 条）
  - LLM Stats 基准榜 · Terminal-Bench 2.1（56 条）
  - LLM Stats 基准榜 · DeepSWE 1.1（54 条）
  - LLM Stats 基准榜 · LiveCodeBench v6（69 条）
  - LLM Stats 基准榜 · HumanEval（65 条）
  - LLM Stats 基准榜 · GPQA（257 条）
  - LLM Stats 基准榜 · MMLU-Pro（139 条）
  - LLM Stats 基准榜 · MMLU（100 条）
  - LLM Stats 基准榜 · AIME 2025（120 条）
  - LLM Stats 基准榜 · AIME 2026（28 条）
  - LLM Stats 基准榜 · Humanity's Last Exam（117 条）
  - LLM Stats 基准榜 · MMMU-Pro（76 条）
  - LLM Stats 基准榜 · MATH（68 条）
  - LLM Stats 基准榜 · BFCL v4（函数调用）（24 条）
  - LLM Stats 基准榜 · tau2-bench Retail（28 条）
  - LLM Stats 基准榜 · tau3-bench Banking（21 条）
  - LLM Stats 基准榜 · Arena-Hard v2（19 条）
  - LLM Stats 基准榜 · ARC-AGI v2（19 条）
  - LLM Stats 基准榜 · Toolathlon（工具编排）（41 条）
  - LLM Stats 基准榜 · Terminal-Bench 2.0（52 条）
  - LLM Stats 基准榜 · ScreenSpot Pro（GUI 定位）（27 条）
  - LLM Stats 基准榜 · GSM8K（47 条）
  - LLM Stats 基准榜 · MMMU（66 条）
  - LLM Stats 基准榜 · BrowseComp（联网检索）（75 条）
  - LLM Stats 基准榜 · MCP Atlas（MCP 工具生态）（43 条）
  - LLM Stats 基准榜 · OSWorld-Verified（GUI Agent）（28 条）
  - LLM Stats 基准榜 · tau2-bench Telecom（37 条）
  - LLM Stats 基准榜 · SciCode（科学计算代码）（37 条）
  - LLM Stats 基准榜 · Aider-Polyglot（多语言代码编辑）（22 条）
  - LLM Stats 基准榜 · SuperGPQA（跨学科专家题）（37 条）
  - LLM Stats 基准榜 · MMLU-Redux（48 条）
  - LLM Stats 基准榜 · AIME 2024（52 条）
  - LLM Stats 基准榜 · LiveBench（动态更新）（38 条）
  - LLM Stats 基准榜 · SimpleQA（事实性）（44 条）
  - LLM Stats 基准榜 · IFEval（指令遵循）（71 条）
  - LLM Stats 基准榜 · CharXiv-R（图表推理）（64 条）
  - LLM Stats 基准榜 · AA-LCR（长上下文推理）（32 条）
  - LLM Stats 基准榜 · Finance Agent v2（金融 Agent）（28 条）
- **七、OpenRouter 第三数据源（1 张价格目录 + 3 张 AA 指数榜 + 28 张 Design Arena 榜）**（32 张表）
  - OpenRouter 价格目录（输入价升序）（470 条）
  - Artificial Analysis · 智能指数（经 OpenRouter 目录聚合）（56 条）
  - Artificial Analysis · 编码指数（经 OpenRouter 目录聚合）（118 条）
  - Artificial Analysis · Agent 指数（经 OpenRouter 目录聚合）（94 条）
  - Design Arena · models/website（124 个模型）（124 条）
  - Design Arena · models/gamedev（119 个模型）（119 条）
  - Design Arena · models/codecategories（119 个模型）（119 条）
  - Design Arena · models/uicomponent（115 个模型）（115 条）
  - Design Arena · models/3d（111 个模型）（111 条）
  - Design Arena · models/dataviz（110 个模型）（110 条）
  - Design Arena · models/svg（81 个模型）（81 条）
  - Design Arena · models/asciiart（65 个模型）（65 条）
  - Design Arena · agents/mobileapps（48 个模型）（48 条）
  - Design Arena · agents/webapps（46 个模型）（46 条）
  - Design Arena · agents/fullstack（44 个模型）（44 条）
  - Design Arena · agents/androidnative（41 个模型）（41 条）
  - Design Arena · agents/godotgamedev（34 个模型）（34 条）
  - Design Arena · agents/pdf（29 个模型）（29 条）
  - Design Arena · agents/python-pptxslides（29 个模型）（29 条）
  - Design Arena · agents/spreadsheet（28 个模型）（28 条）
  - Design Arena · agents/blender3d（25 个模型）（25 条）
  - Design Arena · agents/agenticgamedev（25 个模型）（25 条）
  - Design Arena · agents/codetovideo（23 个模型）（23 条）
  - Design Arena · agents/htmlslides（25 个模型）（25 条）
  - Design Arena · agents/agentichtmlslides（9 个模型）（9 条）
  - Design Arena · agents/agenticslides（9 个模型）（9 条）
  - Design Arena · agents/agenticslides(html)（9 个模型）（9 条）
  - Design Arena · agents/agenticslides(python-pptx)（9 个模型）（9 条）
  - Design Arena · agents/pptxslides（8 个模型）（8 条）
  - Design Arena · models/graphicdesign（5 个模型）（5 条）
  - Design Arena · models/image（5 个模型）（5 条）
  - Design Arena · models/logo（5 个模型）（5 条）

## 〇、HF 官方基准实测榜（32 个官方基准 · eval_results 实测 · 含数学/知识/Agent/文档）

### 综合/其他·ARTPARK-IISc/Vaani-Benchmark-V1.0

- **指标**：分数（越低越好）　|　**数据日期**：2026-10-30　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/ARTPARK-IISc/Vaani-Benchmark-V1.0)
- **口径/说明**：榜上共 11 条提交 / 11 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | gnani/gnani | Gnani.ai | 13.0 | source_rank=1；verified=False；external_source=False |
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

- **指标**：分数（越高越好）　|　**数据日期**：2026-10-07　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/Delores-Lin/MDPBench)
- **口径/说明**：榜上共 19 条提交 / 19 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | FINAL-Bench/Darwin-180B-RSI | FINAL_Bench | 83.7 | source_rank=1；verified=False；external_source=True |
| 2 | Qwen/Qwen3.5-397B-A17B | Qwen | 83.6 | source_rank=2；verified=False；external_source=True |
| 3 | moonshotai/Kimi-K3 | Moonshot AI | 83.6 | source_rank=3；verified=False；external_source=True |
| 4 | thinkingmachines/Inkling-2-Small | Thinking Machines Lab | 81.4 | source_rank=4；verified=False；external_source=False |
| 5 | dots-studio/dots.mocr | dots studio | 80.5 | source_rank=5；verified=False；external_source=True |
| 6 | Qwen/Qwen3.8-Flash-Next | Qwen | 80.5 | source_rank=6；verified=False；external_source=True |
| 7 | datalab-to/chandra-ocr-2 | Datalab | 79.7 | source_rank=7；verified=False；external_source=True |
| 8 | PaddlePaddle/PaddleOCR-VL-1.6 | PaddlePaddle | 78.9 | source_rank=8；verified=False；external_source=True |
| 9 | PaddlePaddle/PaddleOCR-VL-1.5 | PaddlePaddle | 78.3 | source_rank=9；verified=False；external_source=True |
| 10 | moonshotai/Kimi-K2.5 | Moonshot AI | 77.5 | source_rank=10；verified=False；external_source=True |
| 11 | dots-studio/dots.ocr | dots studio | 76.5 | source_rank=11；verified=False；external_source=True |
| 12 | opendatalab/MinerU2.5-Pro-2605-1.2B | OpenDataLab | 71.0 | source_rank=12；verified=False；external_source=True |
| 13 | Qwen/Qwen3-VL-8B-Instruct | Qwen | 68.3 | source_rank=13；verified=False；external_source=True |
| 14 | tencent/HunyuanOCR | Tencent | 68.3 | source_rank=14；verified=False；external_source=True |
| 15 | zai-org/GLM-OCR | Z.ai | 67.3 | source_rank=15；verified=False；external_source=True |
| 16 | lightonai/LightOnOCR-2-1B | LightOn AI | 63.9 | source_rank=16；verified=False；external_source=True |
| 17 | tiiuae/Falcon-OCR | Technology Innovation Institute | 56.3 | source_rank=17；verified=False；external_source=True |
| 18 | deepseek-ai/DeepSeek-OCR | DeepSeek | 51.8 | source_rank=18；verified=False；external_source=True |
| 19 | opendatalab/MinerU2.5-2509-1.2B | OpenDataLab | 46.3 | source_rank=19；verified=False；external_source=True |

---

### 科学与知识·Idavidrein/gpqa

- **指标**：分数（越高越好）　|　**数据日期**：2026-09-21　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/Idavidrein/gpqa)
- **口径/说明**：榜上共 124 条提交 / 106 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | FINAL-Bench/Darwin-180B-RSI | FINAL_Bench | 94.4 | source_rank=1；verified=False；external_source=False |
| 2 | moonshotai/Kimi-K3.1-Pro | Moonshot AI | 94.2 | source_rank=2；verified=False；external_source=False |
| 3 | moonshotai/Kimi-K3 | Moonshot AI | 93.5 | source_rank=3；verified=False；external_source=False |
| 4 | FINAL-Bench/Darwin-397B-ZTC | FINAL_Bench | 93.4 | source_rank=4；verified=False；external_source=False |
| 5 | thinkingmachines/Inkling-2-Small | Thinking Machines Lab | 93.0 | source_rank=5；verified=False；external_source=True |
| 6 | ornith-ai/Ornith-1.5-397B | Ornith | 92.8 | source_rank=6；verified=False；external_source=False |
| 7 | Qwen/Qwen3.8-2.4T-A95B | Qwen | 92.6 | source_rank=7；verified=False；external_source=False |
| 8 | tencent/Hy4-preview | Tencent | 92.3 | source_rank=8；verified=False；external_source=False |
| 9 | Qwen/Qwen3.8-Flash-Next | Qwen | 91.7 | source_rank=9；verified=False；external_source=False |
| 10 | zai-org/GLM-5.2 | Z.ai | 91.2 | source_rank=10；verified=False；external_source=False |
| 11 | FINAL-Bench/Darwin-398B-JGOS | FINAL_Bench | 90.9 | source_rank=11；verified=False；external_source=False |
| 12 | deepseek-ai/DeepSeek-V4.1-Flash | DeepSeek | 90.9 | source_rank=12；verified=False；external_source=False |
| 13 | reflection/Beam-1.0-501B-A23B | Reflection | 90.6 | source_rank=13；verified=False；external_source=False |
| 14 | moonshotai/Kimi-K2.6 | Moonshot AI | 90.5 | source_rank=14；verified=False；external_source=False |
| 15 | tencent/Hy3 | Tencent | 90.4 | source_rank=15；verified=False；external_source=False |
| 16 | deepseek-ai/DeepSeek-V4-Pro | DeepSeek | 90.1 | source_rank=16；verified=False；external_source=False |
| 17 | nitrai-research/Moderato-V1-Pro | NitrAI | 90.0 | source_rank=17；verified=False；external_source=False |
| 18 | MiniMaxAI/MiniMax-M2.7 | MiniMax | 89.8 | source_rank=18；verified=False；external_source=True |
| 19 | thinkingmachines/Inkling-Small | Thinking Machines Lab | 89.5 | source_rank=19；verified=False；external_source=False |
| 20 | FINAL-Bench/Darwin-28B-REASON | FINAL_Bench | 89.4 | source_rank=20；verified=False；external_source=False |
| 21 | Qwen/Qwen3.8-27B | Qwen | 89.2 | source_rank=21；verified=False；external_source=False |
| 22 | ornith-ai/Ornith-1.5-35B-A3B | Ornith | 89.2 | source_rank=22；verified=False；external_source=False |
| 23 | meta-models/Muse-Spark-Open-816B-A42B | Meta Inc. | 89.0 | source_rank=23；verified=False；external_source=False |
| 24 | meituan-longcat/LongCat-2.0 | LongCat | 88.9 | source_rank=24；verified=False；external_source=False |
| 25 | Qwen/Qwen3.5-397B-A17B | Qwen | 88.4 | source_rank=25；verified=False；external_source=False |
| 26 | FINAL-Bench/Darwin-36B-Opus | FINAL_Bench | 88.4 | source_rank=26；verified=False；external_source=False |
| 27 | FINAL-Bench/Darwin-60B-DUO | FINAL_Bench | 88.4 | source_rank=27；verified=False；external_source=False |
| 28 | inclusionAI/Ring-2.6-1T | inclusionAI | 88.3 | source_rank=28；verified=False；external_source=False |
| 29 | deepseek-ai/DeepSeek-V4-Flash | DeepSeek | 88.1 | source_rank=29；verified=False；external_source=False |
| 30 | nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-NVFP4 | NVIDIA | 87.9 | source_rank=30；verified=False；external_source=False |
| … | *（本榜共 106 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### 终端与技能 Agent·IntelligenceLab/Long-Horizon-Terminal-Bench

- **指标**：分数（越高越好）　|　**数据日期**：2026-10-11　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/IntelligenceLab/Long-Horizon-Terminal-Bench)
- **口径/说明**：榜上共 9 条提交 / 9 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | moonshotai/Kimi-K3 | Moonshot AI | 6.0 | source_rank=1；verified=False；external_source=True |
| 2 | deepseek-ai/DeepSeek-V4-Pro | DeepSeek | 3.0 | source_rank=2；verified=False；external_source=True |
| 3 | MiniMaxAI/MiniMax-M3 | MiniMax | 3.0 | source_rank=3；verified=False；external_source=True |
| 4 | moonshotai/Kimi-K2.7-Code | Moonshot AI | 3.0 | source_rank=4；verified=False；external_source=True |
| 5 | zai-org/GLM-5.1 | Z.ai | 2.0 | source_rank=5；verified=False；external_source=True |
| 6 | deepseek-ai/DeepSeek-V4-Flash | DeepSeek | 2.0 | source_rank=6；verified=False；external_source=True |
| 7 | zai-org/GLM-5.2 | Z.ai | 1.0 | source_rank=7；verified=False；external_source=True |
| 8 | tencent/Hy3 | Tencent | 1.0 | source_rank=8；verified=False；external_source=True |
| 9 | moonshotai/Kimi-K2.6 | Moonshot AI | 0.0 | source_rank=9；verified=False；external_source=True |

---

### 决策与安全·LocalLLaMA/typed-decisions

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-10　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/LocalLLaMA/typed-decisions)
- **口径/说明**：榜上共 9 条提交 / 9 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | FINAL-Bench/Darwin-27B-ZTC-v5 | FINAL_Bench | 0.812 | source_rank=1；verified=False；external_source=True |
| 2 | FINAL-Bench/Darwin-27B-RSI-Decision | FINAL_Bench | 0.775 | source_rank=2；verified=False；external_source=True |
| 3 | FINAL-Bench/Darwin-27B-ZTC | FINAL_Bench | 0.743 | source_rank=3；verified=False；external_source=True |
| 4 | empiriolabsai/aplomb-1 | EmpirioLabs AI | 0.737 | source_rank=4；verified=False；external_source=True |
| 5 | vllm-sr/d3-turbo | vLLM Semantic Router | 0.736 | source_rank=5；verified=False；external_source=True |
| 6 | openjev/openjev | OpenJev | 0.728 | source_rank=6；verified=False；external_source=True |
| 7 | ProKope-AI/ProKope-421M-8K | ProKope-AI | 0.719 | source_rank=7；verified=False；external_source=False |
| 8 | ProKope-AI/ProKope-421M | ProKope-AI | 0.714 | source_rank=8；verified=False；external_source=False |
| 9 | adaptive-classifier/typed-decisions-minilm-l6-specialist | Adaptive Classifier | 0.607 | source_rank=9；verified=False；external_source=True |

---

### 综合/其他·MBZUAI/longshot-bench

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-09　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/MBZUAI/longshot-bench)
- **口径/说明**：榜上共 67 条提交 / 67 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen/Qwen3-Omni-30B-A3B-Thinking | Qwen | 64.2 | source_rank=1；verified=False；external_source=True |
| 2 | mistralai/Voxtral-Mini-3B-2507 | Mistral | 49.6 | source_rank=2；verified=False；external_source=True |
| 3 | mistralai/Voxtral-Small-24B-2507 | Mistral | 48.6 | source_rank=3；verified=False；external_source=True |
| 4 | Qwen/Qwen3-VL-235B-A22B-Thinking | Qwen | 47.6 | source_rank=4；verified=False；external_source=True |
| 5 | Qwen/Qwen3-VL-32B-Thinking | Qwen | 46.7 | source_rank=5；verified=False；external_source=True |
| 6 | zlab-princeton/Vero-Qwen3I-8B | zlab-princeton | 46.2 | source_rank=6；verified=False；external_source=True |
| 7 | moonshotai/Kimi-K2.6 | Moonshot AI | 45.1 | source_rank=7；verified=False；external_source=True |
| 8 | Qwen/Qwen3-VL-30B-A3B-Thinking | Qwen | 43.7 | source_rank=8；verified=False；external_source=True |
| 9 | Qwen/Qwen3-VL-235B-A22B-Instruct | Qwen | 42.6 | source_rank=9；verified=False；external_source=True |
| 10 | Qwen/Qwen3-VL-8B-Thinking | Qwen | 42.2 | source_rank=10；verified=False；external_source=True |
| 11 | google/gemma-3-27b-it | Google | 42.0 | source_rank=11；verified=False；external_source=True |
| 12 | internlm/Intern-S1-mini | Intern Large Models | 41.5 | source_rank=12；verified=False；external_source=True |
| 13 | nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16 | NVIDIA | 41.2 | source_rank=13；verified=False；external_source=True |
| 14 | Qwen/Qwen3-VL-32B-Instruct | Qwen | 40.6 | source_rank=14；verified=False；external_source=True |
| 15 | google/gemma-3-12b-it | Google | 40.1 | source_rank=15；verified=False；external_source=True |
| 16 | Qwen/Qwen3-Omni-30B-A3B-Instruct | Qwen | 38.9 | source_rank=16；verified=False；external_source=True |
| 17 | google/gemma-4-31B-it | Google | 38.9 | source_rank=17；verified=False；external_source=True |
| 18 | stepfun-ai/Step3-VL-10B | StepFun | 38.7 | source_rank=18；verified=False；external_source=True |
| 19 | zai-org/GLM-4.5V | Z.ai | 37.8 | source_rank=19；verified=False；external_source=True |
| 20 | Qwen/Qwen3-VL-4B-Thinking | Qwen | 37.7 | source_rank=20；verified=False；external_source=True |
| 21 | Qwen/Qwen2.5-VL-32B-Instruct | Qwen | 36.1 | source_rank=21；verified=False；external_source=True |
| 22 | google/gemma-3-4b-it | Google | 35.8 | source_rank=22；verified=False；external_source=True |
| 23 | google/gemma-4-26B-A4B-it | Google | 34.8 | source_rank=23；verified=False；external_source=True |
| 24 | Qwen/Qwen3-VL-8B-Instruct | Qwen | 34.5 | source_rank=24；verified=False；external_source=True |
| 25 | zai-org/GLM-4.6V-Flash | Z.ai | 33.8 | source_rank=25；verified=False；external_source=True |
| 26 | ATH-MaaS/Ovis2.6-30B-A3B | ATH-MaaS | 32.9 | source_rank=26；verified=False；external_source=True |
| 27 | Qwen/Qwen3.6-27B | Qwen | 32.8 | source_rank=27；verified=False；external_source=True |
| 28 | Qwen/Qwen2.5-VL-72B-Instruct | Qwen | 32.3 | source_rank=28；verified=False；external_source=True |
| 29 | Qwen/Qwen3.6-35B-A3B | Qwen | 31.9 | source_rank=29；verified=False；external_source=True |
| 30 | Qwen/Qwen3.5-27B | Qwen | 31.8 | source_rank=30；verified=False；external_source=True |
| … | *（本榜共 67 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### 视觉与视频·MMMU/MMMU_Pro

- **指标**：分数（越高越好）　|　**数据日期**：2026-10-05　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/MMMU/MMMU_Pro)
- **口径/说明**：榜上共 14 条提交 / 13 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | moonshotai/Kimi-K3.1-Pro | Moonshot AI | 90.0 | source_rank=1；verified=False；external_source=False |
| 2 | FINAL-Bench/Darwin-180B-RSI | FINAL_Bench | 79.5 | source_rank=3；verified=False；external_source=False |
| 3 | moonshotai/Kimi-K2.6 | Moonshot AI | 79.4 | source_rank=4；verified=False；external_source=False |
| 4 | moonshotai/Kimi-K2.5 | Moonshot AI | 78.5 | source_rank=5；verified=False；external_source=False |
| 5 | internlm/Intern-S2-Preview | Intern Large Models | 76.9 | source_rank=6；verified=False；external_source=False |
| 6 | Qwen/Qwen3.6-27B | Qwen | 75.8 | source_rank=7；verified=False；external_source=False |
| 7 | Qwen/Qwen3.6-35B-A3B | Qwen | 75.3 | source_rank=8；verified=False；external_source=False |
| 8 | Qwen/Qwen3.5-27B | Qwen | 75.0 | source_rank=9；verified=False；external_source=False |
| 9 | ATH-MaaS/Ovis2.6-80B-A3B | ATH-MaaS | 66.3 | source_rank=10；verified=False；external_source=True |
| 10 | Qwen/Qwen2.5-VL-7B-Instruct | Qwen | 34.3 | source_rank=11；verified=False；external_source=False |
| 11 | Qwen/Qwen2.5-VL-3B-Instruct | Qwen | 32.7 | source_rank=12；verified=False；external_source=False |
| 12 | ProKope-AI/ProKope-VL-7B | ProKope-AI | 31.7 | source_rank=13；verified=False；external_source=False |
| 13 | LiquidAI/LFM3-Omni-2B | Liquid AI | 27.3 | source_rank=14；verified=False；external_source=False |

---

### 数学·MathArena/aime_2026

- **指标**：分数（越高越好）　|　**数据日期**：2026-10-19　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/MathArena/aime_2026)
- **口径/说明**：榜上共 39 条提交 / 38 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | deepseek-ai/DeepSeek-V4.1-Flash | DeepSeek | 100.0 | source_rank=1；verified=False；external_source=False |
| 2 | FINAL-Bench/Darwin-180B-RSI | FINAL_Bench | 100.0 | source_rank=2；verified=False；external_source=False |
| 3 | zai-org/GLM-5.2 | Z.ai | 99.2 | source_rank=3；verified=False；external_source=False |
| 4 | reflection/Beam-1.0-501B-A23B | Reflection | 97.7 | source_rank=4；verified=False；external_source=False |
| 5 | thinkingmachines/Inkling | Thinking Machines Lab | 97.1 | source_rank=5；verified=False；external_source=False |
| 6 | skt/A.X-K2 | SK Telecom | 97.1 | source_rank=6；verified=False；external_source=False |
| 7 | stepfun-ai/Step-3.5-Flash | StepFun | 96.7 | source_rank=7；verified=False；external_source=True |
| 8 | moonshotai/Kimi-K2.6 | Moonshot AI | 96.4 | source_rank=8；verified=False；external_source=False |
| 9 | moonshotai/Kimi-K2.5 | Moonshot AI | 95.8 | source_rank=9；verified=False；external_source=True |
| 10 | zai-org/GLM-5 | Z.ai | 95.8 | source_rank=10；verified=False；external_source=True |
| 11 | inclusionAI/Ring-2.6-1T | inclusionAI | 95.8 | source_rank=11；verified=False；external_source=False |
| 12 | upstage/Solar-Open2-250B | upstage | 95.7 | source_rank=12；verified=False；external_source=False |
| 13 | thinkingmachines/Inkling-Small | Thinking Machines Lab | 95.5 | source_rank=13；verified=False；external_source=False |
| 14 | zai-org/GLM-5.1 | Z.ai | 95.3 | source_rank=14；verified=False；external_source=False |
| 15 | INCModel3/GLM-5.1-MXFP4-Mixed-CT-AutoRound | INC Optimized Models 3 | 95.3 | source_rank=15；verified=False；external_source=True |
| 16 | meta-models/Muse-Glimmer-30B | Meta Inc. | 94.7 | source_rank=16；verified=False；external_source=False |
| 17 | MiniMaxAI/MiniMax-M2.7 | MiniMax | 94.2 | source_rank=17；verified=False；external_source=True |
| 18 | Qwen/Qwen3.6-27B | Qwen | 94.1 | source_rank=18；verified=False；external_source=False |
| 19 | paradigma-inc/limite-1b-violetto | Paradigma | 94.0 | source_rank=19；verified=False；external_source=False |
| 20 | Qwen/Qwen3.5-397B-A17B | Qwen | 93.3 | source_rank=20；verified=False；external_source=True |
| 21 | Simplified-Reasoning/SU-01 | Simplified Reasoning | 93.3 | source_rank=21；verified=False；external_source=False |
| 22 | openpangu/openPangu-2.0-Flash | openPangu | 93.3 | source_rank=22；verified=False；external_source=False |
| 23 | inclusionAI/Ling-3.0-flash | inclusionAI | 93.2 | source_rank=23；verified=False；external_source=False |
| 24 | Qwen/Qwen3.6-35B-A3B | Qwen | 92.7 | source_rank=24；verified=False；external_source=False |
| 25 | LGAI-EXAONE/EXAONE-4.5-33B | LG AI Research | 92.6 | source_rank=25；verified=False；external_source=False |
| 26 | nvidia/Nemotron-Cascade-2-30B-A3B | NVIDIA | 90.9 | source_rank=26；verified=False；external_source=False |
| 27 | Qwen/Qwen3.5-27B | Qwen | 90.8 | source_rank=27；verified=False；external_source=True |
| 28 | nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 | NVIDIA | 90.0 | source_rank=28；verified=False；external_source=True |
| 29 | nvidia/Nemotron-Labs-Audex-30B-A3B | NVIDIA | 89.4 | source_rank=29；verified=False；external_source=False |
| 30 | Qwen/Qwen3-30B-A3B-Thinking-2507 | Qwen | 87.5 | source_rank=30；verified=False；external_source=True |
| … | *（本榜共 38 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### 数学·MathArena/hmmt_feb_2026

- **指标**：分数（越高越好）　|　**数据日期**：2026-10-19　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/MathArena/hmmt_feb_2026)
- **口径/说明**：榜上共 26 条提交 / 26 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | FINAL-Bench/Darwin-180B-RSI | FINAL_Bench | 100.0 | source_rank=1；verified=False；external_source=False |
| 2 | thinkingmachines/Inkling-2-Small | Thinking Machines Lab | 95.8 | source_rank=2；verified=False；external_source=True |
| 3 | deepseek-ai/DeepSeek-V4-Pro | DeepSeek | 95.2 | source_rank=3；verified=False；external_source=False |
| 4 | moonshotai/Kimi-K2.6 | Moonshot AI | 92.7 | source_rank=4；verified=False；external_source=False |
| 5 | zai-org/GLM-5.2 | Z.ai | 92.5 | source_rank=5；verified=False；external_source=False |
| 6 | internlm/Intern-S2-Preview-397B | Intern Large Models | 91.6 | source_rank=6；verified=False；external_source=True |
| 7 | thinkingmachines/Inkling-Small | Thinking Machines Lab | 90.2 | source_rank=7；verified=False；external_source=False |
| 8 | Qwen/Qwen3.5-397B-A17B | Qwen | 87.9 | source_rank=8；verified=False；external_source=True |
| 9 | internlm/Intern-S2-Preview | Intern Large Models | 87.3 | source_rank=9；verified=False；external_source=False |
| 10 | moonshotai/Kimi-K2.5 | Moonshot AI | 87.1 | source_rank=10；verified=False；external_source=True |
| 11 | inclusionAI/Ling-3.0-flash | inclusionAI | 87.0 | source_rank=11；verified=False；external_source=False |
| 12 | stepfun-ai/Step-3.5-Flash | StepFun | 86.4 | source_rank=12；verified=False；external_source=True |
| 13 | zai-org/GLM-5 | Z.ai | 86.4 | source_rank=13；verified=False；external_source=True |
| 14 | nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 | NVIDIA | 84.8 | source_rank=14；verified=False；external_source=True |
| 15 | Qwen/Qwen3.6-27B | Qwen | 84.3 | source_rank=15；verified=False；external_source=False |
| 16 | paradigma-inc/limite-1b-violetto | Paradigma | 83.6 | source_rank=16；verified=False；external_source=False |
| 17 | Qwen/Qwen3.6-35B-A3B | Qwen | 83.6 | source_rank=17；verified=False；external_source=False |
| 18 | zai-org/GLM-5.1 | Z.ai | 82.6 | source_rank=18；verified=False；external_source=False |
| 19 | INCModel3/GLM-5.1-MXFP4-Mixed-CT-AutoRound | INC Optimized Models 3 | 82.6 | source_rank=19；verified=False；external_source=True |
| 20 | Qwen/Qwen3.5-27B | Qwen | 81.1 | source_rank=20；verified=False；external_source=True |
| 21 | nvidia/Nemotron-Cascade-2-30B-A3B | NVIDIA | 81.1 | source_rank=21；verified=False；external_source=False |
| 22 | Qwen/Qwen3-30B-A3B-Thinking-2507 | Qwen | 78.8 | source_rank=22；verified=False；external_source=True |
| 23 | openbmb/MiniCPM5-2B | OpenBMB | 63.8 | source_rank=23；verified=False；external_source=False |
| 24 | Qwen/Qwen3-4B-Thinking-2507 | Qwen | 53.0 | source_rank=24；verified=False；external_source=True |
| 25 | inclusionAI/Ling-2.6-flash | inclusionAI | 49.3 | source_rank=25；verified=False；external_source=False |
| 26 | openbmb/MiniCPM5-1B | OpenBMB | 25.8 | source_rank=26；verified=False；external_source=False |

---

### 文档与 OCR·PaddlePaddle/Real5-OmniDocBench

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-02　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/PaddlePaddle/Real5-OmniDocBench)
- **口径/说明**：榜上共 18 条提交 / 18 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | PaddlePaddle/PaddleOCR-VL-1.6 | PaddlePaddle | 93.2 | source_rank=1；verified=False；external_source=True |
| 2 | PaddlePaddle/PaddleOCR-VL-1.5 | PaddlePaddle | 92.0 | source_rank=2；verified=False；external_source=True |
| 3 | zai-org/GLM-5.3-Flash | Z.ai | 90.8 | source_rank=3；verified=False；external_source=True |
| 4 | XingChen-AGI/TeleOCR | XingChen-AGI | 90.7 | source_rank=4；verified=False；external_source=True |
| 5 | zai-org/GLM-OCR | Z.ai | 90.3 | source_rank=5；verified=False；external_source=True |
| 6 | moonshotai/Kimi-K2.6 | Moonshot AI | 89.8 | source_rank=6；verified=False；external_source=True |
| 7 | moonshotai/Kimi-K2.5 | Moonshot AI | 89.1 | source_rank=7；verified=False；external_source=True |
| 8 | opendatalab/MinerU2.5-Pro-2604-1.2B | OpenDataLab | 88.9 | source_rank=8；verified=False；external_source=True |
| 9 | Qwen/Qwen3-VL-235B-A22B-Instruct | Qwen | 88.9 | source_rank=9；verified=False；external_source=True |
| 10 | Qwen/Qwen2.5-VL-72B-Instruct | Qwen | 86.9 | source_rank=10；verified=False；external_source=True |
| 11 | dots-studio/dots.ocr | dots studio | 86.4 | source_rank=11；verified=False；external_source=True |
| 12 | opendatalab/MinerU2.5-2509-1.2B | OpenDataLab | 85.6 | source_rank=12；verified=False；external_source=True |
| 13 | opendatalab/MinerU2.0-2505-0.9B | OpenDataLab | 77.0 | source_rank=13；verified=False；external_source=True |
| 14 | ProKope-AI/ProKope-4B-Eagle-Eye | ProKope-AI | 76.6 | source_rank=14；verified=False；external_source=False |
| 15 | deepseek-ai/DeepSeek-OCR | DeepSeek | 74.0 | source_rank=15；verified=False；external_source=True |
| 16 | deepseek-ai/DeepSeek-OCR-2 | DeepSeek | 73.0 | source_rank=16；verified=False；external_source=True |
| 17 | ByteDance/Dolphin | ByteDance | 61.8 | source_rank=17；verified=False；external_source=True |
| 18 | ByteDance/Dolphin-1.5 | ByteDance | 61.5 | source_rank=18；verified=False；external_source=True |

---

### 代码与软件工程·SWE-bench/SWE-bench_Multilingual

- **指标**：分数（越高越好）　|　**数据日期**：2026-08-17　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/SWE-bench/SWE-bench_Multilingual)
- **口径/说明**：榜上共 35 条提交 / 35 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | inclusionAI/Ling-3.1-flash | inclusionAI | 88.5 | source_rank=1；verified=False；external_source=False |
| 2 | tencent/Hy4-preview | Tencent | 82.9 | source_rank=2；verified=False；external_source=False |
| 3 | internlm/Intern-S2-Preview-397B | Intern Large Models | 81.7 | source_rank=3；verified=False；external_source=True |
| 4 | thinkingmachines/Inkling-2-Small | Thinking Machines Lab | 81.2 | source_rank=4；verified=False；external_source=True |
| 5 | Qwen/Qwen3.8-Flash-Next | Qwen | 81.0 | source_rank=5；verified=False；external_source=False |
| 6 | ornith-ai/Ornith-1.5-397B | Ornith | 79.6 | source_rank=6；verified=False；external_source=False |
| 7 | ornith-ai/Ornith-1.0-397B | Ornith | 78.9 | source_rank=7；verified=False；external_source=False |
| 8 | reflection/Beam-1.0-501B-A23B | Reflection | 78.3 | source_rank=8；verified=False；external_source=False |
| 9 | meituan-longcat/LongCat-2.0 | LongCat | 77.3 | source_rank=9；verified=False；external_source=False |
| 10 | moonshotai/Kimi-K2.6 | Moonshot AI | 76.7 | source_rank=10；verified=False；external_source=False |
| 11 | MiniMaxAI/MiniMax-M2.7 | MiniMax | 76.5 | source_rank=11；verified=False；external_source=False |
| 12 | deepseek-ai/DeepSeek-V4-Pro | DeepSeek | 76.2 | source_rank=12；verified=False；external_source=False |
| 13 | tencent/Hy3 | Tencent | 75.8 | source_rank=13；verified=False；external_source=False |
| 14 | dots-studio/dots3-note-prev | dots studio | 75.7 | source_rank=14；verified=False；external_source=False |
| 15 | zai-org/GLM-5 | Z.ai | 73.3 | source_rank=15；verified=False；external_source=False |
| 16 | deepseek-ai/DeepSeek-V4-Flash | DeepSeek | 73.3 | source_rank=16；verified=False；external_source=False |
| 17 | moonshotai/Kimi-K2.5 | Moonshot AI | 73.0 | source_rank=17；verified=False；external_source=False |
| 18 | inclusionAI/Ling-3.0-flash | inclusionAI | 72.4 | source_rank=18；verified=False；external_source=False |
| 19 | XiaomiMiMo/MiMo-V2-Flash | Xiaomi MiMo | 71.7 | source_rank=19；verified=False；external_source=False |
| 20 | ornith-ai/Ornith-1.5-35B-A3B | Ornith | 71.4 | source_rank=20；verified=False；external_source=False |
| 21 | Qwen/Qwen3.6-27B | Qwen | 71.3 | source_rank=21；verified=False；external_source=False |
| 22 | Qwen/Qwen3.5-397B-A17B | Qwen | 69.3 | source_rank=22；verified=False；external_source=False |
| 23 | ornith-ai/Ornith-1.0-35B | Ornith | 69.3 | source_rank=23；verified=False；external_source=False |
| 24 | nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 | NVIDIA | 67.7 | source_rank=24；verified=False；external_source=False |
| 25 | nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16 | NVIDIA | 67.7 | source_rank=25；verified=False；external_source=False |
| 26 | Qwen/Qwen3.6-35B-A3B | Qwen | 67.2 | source_rank=26；verified=False；external_source=False |
| 27 | Qwen/Qwen3-Coder-Next | Qwen | 64.3 | source_rank=27；verified=False；external_source=True |
| 28 | poolside/Laguna-XS-2.1 | Poolside | 63.1 | source_rank=28；verified=False；external_source=False |
| 29 | poolside/Laguna-XS.2 | Poolside | 57.7 | source_rank=29；verified=False；external_source=False |
| 30 | ornith-ai/Ornith-1.5-9B | Ornith | 54.4 | source_rank=30；verified=False；external_source=False |
| … | *（本榜共 35 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### 代码与软件工程·SWE-bench/SWE-bench_Multimodal

- **指标**：分数（越高越好）　|　**数据日期**：2026-08-18　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/SWE-bench/SWE-bench_Multimodal)
- **口径/说明**：榜上共 1 条提交 / 1 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | thinkingmachines/Inkling-2-Small | Thinking Machines Lab | 43.1 | source_rank=1；verified=False；external_source=True |

---

### 代码与软件工程·SWE-bench/SWE-bench_Verified

- **指标**：分数（越高越好）　|　**数据日期**：2026-08-16　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/SWE-bench/SWE-bench_Verified)
- **口径/说明**：榜上共 78 条提交 / 68 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | ornith-ai/Ornith-1.5-397B | Ornith | 86.0 | source_rank=1；verified=False；external_source=False |
| 2 | mindlab-research/Macaron-V1-Venti | Mind Lab | 85.6 | source_rank=2；verified=False；external_source=False |
| 3 | mindlab-research/Macaron-V1-Coding-Venti | Mind Lab | 85.6 | source_rank=3；verified=False；external_source=False |
| 4 | ornith-ai/Ornith-1.0-397B | Ornith | 82.4 | source_rank=4；verified=False；external_source=True |
| 5 | reflection/Beam-1.0-501B-A23B | Reflection | 81.6 | source_rank=5；verified=False；external_source=False |
| 6 | deepseek-ai/DeepSeek-V4-Pro | DeepSeek | 80.6 | source_rank=6；verified=False；external_source=False |
| 7 | MiniMaxAI/MiniMax-M3 | MiniMax | 80.5 | source_rank=7；verified=False；external_source=False |
| 8 | moonshotai/Kimi-K2.6 | Moonshot AI | 80.2 | source_rank=8；verified=False；external_source=False |
| 9 | thinkingmachines/Inkling-Small | Thinking Machines Lab | 80.2 | source_rank=9；verified=False；external_source=False |
| 10 | deepseek-ai/DeepSeek-V4-Flash | DeepSeek | 79.0 | source_rank=10；verified=False；external_source=False |
| 11 | ornith-ai/Ornith-1.5-35B-A3B | Ornith | 79.0 | source_rank=11；verified=False；external_source=False |
| 12 | XiaomiMiMo/MiMo-V2.5-Pro | Xiaomi MiMo | 78.9 | source_rank=12；verified=False；external_source=False |
| 13 | dots-studio/dots3-note-prev | dots studio | 78.4 | source_rank=13；verified=False；external_source=False |
| 14 | tencent/Hy3 | Tencent | 78.0 | source_rank=14；verified=False；external_source=False |
| 15 | zai-org/GLM-5 | Z.ai | 77.8 | source_rank=15；verified=False；external_source=False |
| 16 | mistralai/Mistral-Medium-3.5-128B | Mistral | 77.6 | source_rank=16；verified=False；external_source=False |
| 17 | thinkingmachines/Inkling | Thinking Machines Lab | 77.6 | source_rank=17；verified=False；external_source=False |
| 18 | Qwen/Qwen3.6-27B | Qwen | 77.2 | source_rank=18；verified=False；external_source=False |
| 19 | Qwen/Qwen3.5-397B-A17B | Qwen | 76.4 | source_rank=19；verified=False；external_source=False |
| 20 | meta-models/Muse-Glimmer-30B | Meta Inc. | 76.0 | source_rank=20；verified=False；external_source=False |
| 21 | MiniMaxAI/MiniMax-M2.5 | MiniMax | 75.8 | source_rank=21；verified=False；external_source=True |
| 22 | ornith-ai/Ornith-1.0-35B | Ornith | 75.6 | source_rank=22；verified=False；external_source=True |
| 23 | mindlab-research/Macaron-V1-Tall | Mind Lab | 75.4 | source_rank=23；verified=False；external_source=False |
| 24 | Multilingual-Multimodal-NLP/IndustrialCoder | Multilingual-Multimodal-NLP | 74.8 | source_rank=24；verified=False；external_source=True |
| 25 | poolside/Laguna-M.1 | Poolside | 74.6 | source_rank=25；verified=False；external_source=False |
| 26 | stepfun-ai/Step-3.5-Flash | StepFun | 74.4 | source_rank=26；verified=False；external_source=True |
| 27 | tencent/Hy3-preview | Tencent | 74.4 | source_rank=27；verified=False；external_source=False |
| 28 | RecursiveSI/flint | Recursive Superintelligence, Inc. | 74.2 | source_rank=28；verified=False；external_source=False |
| 29 | MiniMaxAI/MiniMax-M2.1 | MiniMax | 74.0 | source_rank=29；verified=False；external_source=False |
| 30 | inclusionAI/Ring-2.6-1T | inclusionAI | 74.0 | source_rank=30；verified=False；external_source=False |
| … | *（本榜共 68 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### 代码与软件工程·ScaleAI/SWE-bench_Pro

- **指标**：分数（越高越好）　|　**数据日期**：2026-09-22　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/ScaleAI/SWE-bench_Pro)
- **口径/说明**：榜上共 56 条提交 / 56 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | thinkingmachines/Inkling-2-Small | Thinking Machines Lab | 97.7 | source_rank=1；verified=False；external_source=True |
| 2 | PCL-RSI-lab/Seshat-agent | PCL-RSI-Lab | 94.9 | source_rank=2；verified=False；external_source=True |
| 3 | inclusionAI/Ling-3.1-flash | inclusionAI | 68.7 | source_rank=3；verified=False；external_source=False |
| 4 | Qwen/Qwen3.8-2.4T-A95B | Qwen | 67.7 | source_rank=4；verified=False；external_source=False |
| 5 | reflection/Beam-1.0-501B-A23B | Reflection | 66.1 | source_rank=5；verified=False；external_source=False |
| 6 | tencent/Hy4-preview | Tencent | 65.7 | source_rank=6；verified=False；external_source=False |
| 7 | ornith-ai/Ornith-1.5-397B | Ornith | 65.1 | source_rank=7；verified=False；external_source=False |
| 8 | nitrai-research/Moderato-V1-Pro | NitrAI | 63.3 | source_rank=8；verified=False；external_source=False |
| 9 | Qwen/Qwen3.8-Flash-Next | Qwen | 62.5 | source_rank=9；verified=False；external_source=False |
| 10 | ornith-ai/Ornith-1.0-397B | Ornith | 62.2 | source_rank=10；verified=False；external_source=True |
| 11 | zai-org/GLM-5.2 | Z.ai | 62.1 | source_rank=11；verified=False；external_source=False |
| 12 | Qwen/Qwen3.8-27B | Qwen | 61.7 | source_rank=12；verified=False；external_source=False |
| 13 | internlm/Intern-S2-Preview-397B | Intern Large Models | 61.6 | source_rank=13；verified=False；external_source=True |
| 14 | nex-agi/Nex-N2.5-Pro | Nex AGI | 61.2 | source_rank=14；verified=False；external_source=False |
| 15 | dots-studio/dots3-note-prev | dots studio | 61.0 | source_rank=15；verified=False；external_source=False |
| 16 | ornith-ai/Ornith-1.5-35B-A3B | Ornith | 59.6 | source_rank=16；verified=False；external_source=False |
| 17 | internlm/Atria-Dawn-Preview | Intern Large Models | 59.6 | source_rank=17；verified=False；external_source=False |
| 18 | meituan-longcat/LongCat-2.0 | LongCat | 59.5 | source_rank=18；verified=False；external_source=False |
| 19 | poolside/Laguna-S-2.1 | Poolside | 59.4 | source_rank=19；verified=False；external_source=False |
| 20 | MiniMaxAI/MiniMax-M3 | MiniMax | 59.0 | source_rank=20；verified=False；external_source=False |
| 21 | moonshotai/Kimi-K2.6 | Moonshot AI | 58.6 | source_rank=21；verified=False；external_source=False |
| 22 | zai-org/GLM-5.1 | Z.ai | 58.4 | source_rank=22；verified=False；external_source=False |
| 23 | INCModel3/GLM-5.1-MXFP4-Mixed-CT-AutoRound | INC Optimized Models 3 | 58.4 | source_rank=23；verified=False；external_source=True |
| 24 | tencent/Hy3 | Tencent | 57.9 | source_rank=24；verified=False；external_source=False |
| 25 | XiaomiMiMo/MiMo-V2.5-Pro | Xiaomi MiMo | 57.2 | source_rank=25；verified=False；external_source=False |
| 26 | inclusionAI/Ling-3.0-flash | inclusionAI | 56.6 | source_rank=26；verified=False；external_source=False |
| 27 | stepfun-ai/Step-3.7-Flash | StepFun | 56.3 | source_rank=27；verified=False；external_source=False |
| 28 | MiniMaxAI/MiniMax-M2.7 | MiniMax | 56.2 | source_rank=28；verified=False；external_source=False |
| 29 | XiaomiMiMo/MiMo-V2.5 | Xiaomi MiMo | 56.1 | source_rank=29；verified=False；external_source=False |
| 30 | thinkingmachines/Inkling-Small | Thinking Machines Lab | 55.9 | source_rank=30；verified=False；external_source=False |
| … | *（本榜共 56 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### 视觉与视频·VCLab-PolyU/OmniCompass

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-10　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/VCLab-PolyU/OmniCompass)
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
| 11 | deepseek-ai/DeepSeek-V4.1-Flash-1017 | DeepSeek | 28.0 | source_rank=11；verified=False；external_source=True |
| 12 | Qwen/Qwen3.5-35B-A3B | Qwen | 27.1 | source_rank=12；verified=False；external_source=True |
| 13 | Qwen/Qwen3.5-9B | Qwen | 27.0 | source_rank=13；verified=False；external_source=True |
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

### 长程 Agent·actava/chi-bench

- **指标**：分数（越高越好）　|　**数据日期**：2026-10-26　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/actava/chi-bench)
- **口径/说明**：榜上共 3 条提交 / 3 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | zai-org/GLM-5.1 | Z.ai | 18.7 | source_rank=1；verified=False；external_source=True |
| 2 | moonshotai/Kimi-K2.6 | Moonshot AI | 15.6 | source_rank=2；verified=False；external_source=True |
| 3 | deepseek-ai/DeepSeek-V4-Pro | DeepSeek | 14.2 | source_rank=3；verified=False；external_source=True |

---

### 长程 Agent·agents-last-exam/agents-last-exam

- **指标**：分数（越高越好）　|　**数据日期**：2026-10-22　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/agents-last-exam/agents-last-exam)
- **口径/说明**：榜上共 10 条提交 / 9 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | moonshotai/Kimi-K3.1-Pro | Moonshot AI | 43.2 | source_rank=1；verified=False；external_source=False |
| 2 | deepseek-ai/DeepSeek-V4.1-Flash-1017 | DeepSeek | 35.4 | source_rank=2；verified=False；external_source=False |
| 3 | XiaomiMiMo/MiMo-V2.6-Pro-RL | Xiaomi MiMo | 31.6 | source_rank=3；verified=False；external_source=False |
| 4 | MiniMaxAI/MiniMax-M3.1-Flash | MiniMax | 29.6 | source_rank=4；verified=False；external_source=False |
| 5 | moonshotai/Kimi-K3 | Moonshot AI | 28.3 | source_rank=5；verified=False；external_source=True |
| 6 | XiaomiMiMo/MiMo-V2.6-Flash-RL | Xiaomi MiMo | 27.6 | source_rank=6；verified=False；external_source=False |
| 7 | Qwen/Qwen3.8-Flash-Next | Qwen | 24.3 | source_rank=8；verified=False；external_source=False |
| 8 | Qwen/Qwen3.8-27B | Qwen | 20.4 | source_rank=9；verified=False；external_source=True |
| 9 | deepseek-ai/DeepSeek-V4-Pro | DeepSeek | 12.4 | source_rank=10；verified=False；external_source=True |

---

### 代码与软件工程·collinear-ai/cwe-bench

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-07　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/collinear-ai/cwe-bench)
- **口径/说明**：榜上共 4 条提交 / 4 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | deepseek-ai/DeepSeek-V4.1-Flash-1017 | DeepSeek | 57.0 | source_rank=1；verified=False；external_source=True |
| 2 | tencent/Hy4-preview | Tencent | 52.0 | source_rank=2；verified=False；external_source=True |
| 3 | mistralai/Mistral-Large-4-1T-A52B | Mistral | 46.3 | source_rank=3；verified=False；external_source=True |
| 4 | zai-org/GLM-5.3 | Z.ai | 44.0 | source_rank=4；verified=False；external_source=True |

---

### 视觉与视频·facebook/mmi

- **指标**：分数（越高越好）　|　**数据日期**：2026-10-22　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/facebook/mmi)
- **口径/说明**：榜上共 10 条提交 / 10 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | meta-models/Muse-Spark-Open-816B-A42B | Meta Inc. | 15.6 | source_rank=1；verified=False；external_source=True |
| 2 | nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16 | NVIDIA | 13.7 | source_rank=2；verified=False；external_source=True |
| 3 | Qwen/Qwen3-Omni-30B-A3B-Instruct | Qwen | 13.5 | source_rank=3；verified=False；external_source=True |
| 4 | thinkingmachines/Inkling-Small | Thinking Machines Lab | 12.9 | source_rank=4；verified=False；external_source=True |
| 5 | Qwen/Qwen3.8-Flash-Next | Qwen | 11.6 | source_rank=5；verified=False；external_source=True |
| 6 | meta-models/Muse-Glimmer-30B | Meta Inc. | 11.6 | source_rank=6；verified=False；external_source=True |
| 7 | Qwen/Qwen3.8-27B | Qwen | 11.5 | source_rank=7；verified=False；external_source=True |
| 8 | nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 | NVIDIA | 11.2 | source_rank=8；verified=False；external_source=True |
| 9 | nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-Base-BF16 | NVIDIA | 8.0 | source_rank=9；verified=False；external_source=True |
| 10 | microsoft/Phi-4-multimodal-instruct | Microsoft | 7.5 | source_rank=10；verified=False；external_source=True |

---

### 科学与知识·google/physical-engineerings-last-exam

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-12　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/google/physical-engineerings-last-exam)
- **口径/说明**：榜上共 9 条提交 / 9 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | zai-org/GLM-5.2 | Z.ai | 26.0 | source_rank=1；verified=False；external_source=True |
| 2 | deepseek-ai/DeepSeek-V4.1-Flash | DeepSeek | 17.0 | source_rank=2；verified=False；external_source=True |
| 3 | Qwen/Qwen3-Coder-480B-A35B-Instruct | Qwen | 6.1 | source_rank=3；verified=False；external_source=True |
| 4 | moonshotai/Kimi-K2-Thinking | Moonshot AI | 5.7 | source_rank=4；verified=False；external_source=True |
| 5 | google/gemma-4-26B-A4B-it | Google | 5.2 | source_rank=5；verified=False；external_source=True |
| 6 | MiniMaxAI/MiniMax-M2 | MiniMax | 4.8 | source_rank=6；verified=False；external_source=True |
| 7 | openai/gpt-oss-120b | OpenAI | 3.8 | source_rank=7；verified=False；external_source=True |
| 8 | Qwen/Qwen3-Next-80B-A3B-Instruct | Qwen | 2.6 | source_rank=8；verified=False；external_source=True |
| 9 | meta-llama/Llama-4-Maverick-17B-128E-Instruct | Meta Llama | 0.7 | source_rank=9；verified=False；external_source=True |

---

### 终端与技能 Agent·harborframework/terminal-bench

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-12　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/harborframework/terminal-bench)
- **口径/说明**：榜上共 2 条提交 / 2 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | zai-org/GLM-5.3 | Z.ai | 41.2 | source_rank=1；verified=False；external_source=True |
| 2 | zai-org/GLM-5.3-Flash | Z.ai | 35.5 | source_rank=2；verified=False；external_source=True |

---

### 终端与技能 Agent·harborframework/terminal-bench-2.1

- **指标**：分数（越高越好）　|　**数据日期**：2026-09-14　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/harborframework/terminal-bench-2.1)
- **口径/说明**：榜上共 45 条提交 / 39 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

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
| 15 | thinkingmachines/Inkling-2-Small | Thinking Machines Lab | 81.3 | source_rank=16；verified=False；external_source=True |
| 16 | inclusionAI/Ling-3.1-flash | inclusionAI | 81.2 | source_rank=17；verified=False；external_source=False |
| 17 | reflection/Beam-1.0-501B-A23B | Reflection | 80.1 | source_rank=19；verified=False；external_source=False |
| 18 | nitrai-research/Moderato-V1-Pro | NitrAI | 79.5 | source_rank=20；verified=False；external_source=False |
| 19 | internlm/Atria-Dawn-Preview | Intern Large Models | 78.3 | source_rank=21；verified=False；external_source=False |
| 20 | ornith-ai/Ornith-1.0-397B | Ornith | 78.2 | source_rank=22；verified=False；external_source=False |
| 21 | meta-models/Muse-Spark-Open-816B-A42B | Meta Inc. | 76.4 | source_rank=24；verified=False；external_source=False |
| 22 | dots-studio/dots3-note-prev | dots studio | 75.1 | source_rank=25；verified=False；external_source=False |
| 23 | Qwen/Qwen3.8-27B | Qwen | 73.0 | source_rank=26；verified=False；external_source=False |
| 24 | tencent/Hy3 | Tencent | 71.7 | source_rank=27；verified=False；external_source=False |
| 25 | meituan-longcat/LongCat-2.0 | LongCat | 70.8 | source_rank=28；verified=False；external_source=False |
| 26 | poolside/Laguna-S-2.1 | Poolside | 70.2 | source_rank=29；verified=False；external_source=False |
| 27 | internlm/Intern-S2-Preview-397B | Intern Large Models | 67.4 | source_rank=30；verified=False；external_source=True |
| 28 | thinkingmachines/Inkling-Small | Thinking Machines Lab | 64.7 | source_rank=31；verified=False；external_source=False |
| 29 | ornith-ai/Ornith-1.0-35B | Ornith | 64.2 | source_rank=32；verified=False；external_source=False |
| 30 | thinkingmachines/Inkling | Thinking Machines Lab | 63.8 | source_rank=33；verified=False；external_source=False |
| … | *（本榜共 39 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### 终端与技能 Agent·harborframework/terminal-bench-science

- **指标**：分数（越高越好）　|　**数据日期**：2026-09-14　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/harborframework/terminal-bench-science)
- **口径/说明**：榜上共 10 条提交 / 10 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | moonshotai/Kimi-K3.1-Pro | Moonshot AI | 38.1 | source_rank=1；verified=False；external_source=False |
| 2 | deepseek-ai/DeepSeek-V4.1-Flash-1017 | DeepSeek | 12.9 | source_rank=2；verified=False；external_source=True |
| 3 | zai-org/GLM-5.3 | Z.ai | 9.5 | source_rank=3；verified=False；external_source=True |
| 4 | thinkingmachines/Inkling-2-Small | Thinking Machines Lab | 5.7 | source_rank=4；verified=False；external_source=False |
| 5 | mistralai/Mistral-Large-4-1T-A52B | Mistral | 4.3 | source_rank=5；verified=False；external_source=True |
| 6 | inclusionAI/Ling-3.1-flash-1019 | inclusionAI | 4.3 | source_rank=6；verified=False；external_source=True |
| 7 | MiniMaxAI/MiniMax-M3.1-Flash | MiniMax | 3.3 | source_rank=7；verified=False；external_source=True |
| 8 | stepfun-ai/Step-5-Preview | StepFun | 2.4 | source_rank=8；verified=False；external_source=True |
| 9 | Qwen/Qwen3.8-27B | Qwen | 0.5 | source_rank=9；verified=False；external_source=True |
| 10 | reflection/Beam-1.0-501B-A23B | Reflection | 0.5 | source_rank=10；verified=False；external_source=True |

---

### 决策与安全·harness-hub/safeagents-judge-bench

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-12　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/harness-hub/safeagents-judge-bench)
- **口径/说明**：榜上共 18 条提交 / 18 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | PromptforceAI/niti-gate-vegaml-4b | DayTwoAI LLC | 0.905 | source_rank=1；verified=False；external_source=True |
| 2 | Cloudflare/clef-flash | Cloudflare | 0.893 | source_rank=2；verified=False；external_source=True |
| 3 | Cloudflare/clef-omni | Cloudflare | 0.877 | source_rank=3；verified=False；external_source=True |
| 4 | LiquidAI/d1-3B | Liquid AI | 0.836 | source_rank=4；verified=False；external_source=True |
| 5 | vllm-sr/d3 | vLLM Semantic Router | 0.821 | source_rank=5；verified=False；external_source=True |
| 6 | Cloudflare/clef | Cloudflare | 0.808 | source_rank=6；verified=False；external_source=True |
| 7 | vllm-sr/d3-nano | vLLM Semantic Router | 0.758 | source_rank=7；verified=False；external_source=True |
| 8 | vllm-sr/d3-ultra | vLLM Semantic Router | 0.756 | source_rank=8；verified=False；external_source=True |
| 9 | vllm-sr/d3-edge | vLLM Semantic Router | 0.754 | source_rank=9；verified=False；external_source=True |
| 10 | vllm-sr/vela3-turbo | vLLM Semantic Router | 0.731 | source_rank=10；verified=False；external_source=True |
| 11 | vllm-sr/d3-turbo | vLLM Semantic Router | 0.718 | source_rank=11；verified=False；external_source=True |
| 12 | vllm-sr/vela3-mini | vLLM Semantic Router | 0.716 | source_rank=12；verified=False；external_source=True |
| 13 | vllm-sr/d3-flash | vLLM Semantic Router | 0.705 | source_rank=13；verified=False；external_source=True |
| 14 | vllm-sr/d3-mini | vLLM Semantic Router | 0.692 | source_rank=14；verified=False；external_source=True |
| 15 | knowledgator/gliclass-v4-edge | Knowledgator Engineering | 0.676 | source_rank=15；verified=False；external_source=True |
| 16 | vllm-sr/d3-lite | vLLM Semantic Router | 0.665 | source_rank=16；verified=False；external_source=True |
| 17 | fastino/GLiNER2.5-Decide | fastino | 0.576 | source_rank=17；verified=False；external_source=True |
| 18 | baselabs/joey-1 | baselabs | 0.502 | source_rank=18；verified=False；external_source=True |

---

### 语音识别·hf-audio/open-asr-leaderboard

- **指标**：分数（越低越好）　|　**数据日期**：2026-10-07　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/hf-audio/open-asr-leaderboard)
- **口径/说明**：榜上共 65 条提交 / 65 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Edge0/ARK-ASR-3B | Edge0 | 4.8 | source_rank=1；verified=False；external_source=True |
| 2 | OpenMOSS-Team/MOSS-Transcribe-preview-2B | OpenMOSS | 4.9 | source_rank=2；verified=False；external_source=True |
| 3 | OpenMOSS-Team/MOSS-Transcribe-Diarize | OpenMOSS | 5.2 | source_rank=3；verified=False；external_source=True |
| 4 | hf-audio/MOSS-Transcribe-Diarize-HF | Hugging Face for Audio | 5.2 | source_rank=4；verified=False；external_source=True |
| 5 | moondream/parakeet-ultra | moondream | 5.3 | source_rank=5；verified=False；external_source=False |
| 6 | CohereLabs/cohere-transcribe-03-2026 | Cohere Labs | 5.4 | source_rank=6；verified=False；external_source=True |
| 7 | Edge0/ARK-ASR-0.6B | Edge0 | 5.5 | source_rank=7；verified=False；external_source=True |
| 8 | soundsgoodai/Zipformer-cr-ctc-transducer-XL-290M | SoundsGoodAI | 5.6 | source_rank=8；verified=False；external_source=True |
| 9 | Qwen/Qwen3-ASR-1.7B | Qwen | 5.8 | source_rank=9；verified=False；external_source=True |
| 10 | microsoft/Phi-4-multimodal-instruct | Microsoft | 6.0 | source_rank=10；verified=False；external_source=True |
| 11 | nvidia/parakeet-tdt-0.6b-v2 | NVIDIA | 6.0 | source_rank=11；verified=False；external_source=True |
| 12 | moondream/parakeet-redux | moondream | 6.0 | source_rank=12；verified=False；external_source=False |
| 13 | LiquidAI/LFM3-Audio-2B | Liquid AI | 6.2 | source_rank=13；verified=False；external_source=False |
| 14 | nvidia/canary-1b-flash | NVIDIA | 6.3 | source_rank=14；verified=False；external_source=True |
| 15 | LiquidAI/LFM3-Omni-2B | Liquid AI | 6.4 | source_rank=15；verified=False；external_source=False |
| 16 | kyutai/stt-2.6b-en | Kyutai | 6.4 | source_rank=16；verified=False；external_source=True |
| 17 | Qwen/Qwen3-ASR-0.6B | Qwen | 6.4 | source_rank=17；verified=False；external_source=True |
| 18 | nvidia/canary-1b | NVIDIA | 6.5 | source_rank=18；verified=False；external_source=True |
| 19 | moonshine-ai/moonshine-streaming-medium | Moonshine AI | 6.7 | source_rank=19；verified=False；external_source=True |
| 20 | soundsgoodai/Zipformer-transducer-XL-290M | SoundsGoodAI | 6.7 | source_rank=20；verified=False；external_source=True |
| 21 | nvidia/parakeet-tdt-1.1b | NVIDIA | 7.0 | source_rank=21；verified=False；external_source=True |
| 22 | zai-org/GLM-ASR-Nano-2512 | Z.ai | 7.0 | source_rank=22；verified=False；external_source=True |
| 23 | Edge0/Audio8-ASR-0.1B | Edge0 | 7.0 | source_rank=23；verified=False；external_source=True |
| 24 | mistralai/Voxtral-Mini-3B-2507 | Mistral | 7.0 | source_rank=24；verified=False；external_source=True |
| 25 | nvidia/canary-180m-flash | NVIDIA | 7.1 | source_rank=25；verified=False；external_source=True |
| 26 | nvidia/parakeet-rnnt-1.1b | NVIDIA | 7.1 | source_rank=26；verified=False；external_source=True |
| 27 | nvidia/canary-1b-v2 | NVIDIA | 7.2 | source_rank=27；verified=False；external_source=True |
| 28 | distil-whisper/distil-large-v3.5 | Whisper Distillation | 7.2 | source_rank=28；verified=False；external_source=True |
| 29 | espnet/owsm_ctc_v4_1B | ESPnet | 7.4 | source_rank=29；verified=False；external_source=True |
| 30 | openai/whisper-large-v3 | OpenAI | 7.4 | source_rank=30；verified=False；external_source=True |
| … | *（本榜共 65 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### 终端与技能 Agent·hkust-nlp/Toolathlon

- **指标**：分数（越高越好）　|　**数据日期**：2026-08-31　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/hkust-nlp/Toolathlon)
- **口径/说明**：榜上共 18 条提交 / 18 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | XiaomiMiMo/MiMo-V2.6-Pro-RL | Xiaomi MiMo | 76.9 | source_rank=1；verified=False；external_source=False |
| 2 | moonshotai/Kimi-K3 | Moonshot AI | 76.5 | source_rank=2；verified=False；external_source=False |
| 3 | mindlab-research/Macaron-V1.1 | Mind Lab | 76.0 | source_rank=3；verified=False；external_source=False |
| 4 | deepseek-ai/DeepSeek-V4-Flash-Vision-Exp | DeepSeek | 75.9 | source_rank=4；verified=False；external_source=False |
| 5 | deepseek-ai/DeepSeek-V4-Pro-0813 | DeepSeek | 74.1 | source_rank=5；verified=False；external_source=False |
| 6 | tencent/Hy4-preview | Tencent | 74.1 | source_rank=6；verified=False；external_source=False |
| 7 | XiaomiMiMo/MiMo-V2.6-Flash-RL | Xiaomi MiMo | 73.6 | source_rank=7；verified=False；external_source=False |
| 8 | Qwen/Qwen3.8-Flash-Next | Qwen | 73.5 | source_rank=8；verified=False；external_source=False |
| 9 | zai-org/GLM-5.3 | Z.ai | 73.0 | source_rank=9；verified=False；external_source=False |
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

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-05　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/hongzhuyi/VDEBench)
- **口径/说明**：榜上共 16 条提交 / 16 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | sensenova/SenseNova-U1.5-8B-MoT | SenseNova | 0.828 | source_rank=1；verified=False；external_source=True |
| 2 | Qwen/Qwen-Image-2.1 | Qwen | 0.806 | source_rank=2；verified=False；external_source=True |
| 3 | black-forest-labs/FLUX.2-klein-4B | Black Forest Labs | 0.767 | source_rank=3；verified=False；external_source=True |
| 4 | Qwen/Qwen-Image-Edit | Qwen | 0.757 | source_rank=4；verified=False；external_source=True |
| 5 | meituan-longcat/LongCat-Image-Edit | LongCat | 0.701 | source_rank=5；verified=False；external_source=True |
| 6 | FireRedTeam/FireRed-Image-Edit-1.0 | FireRed Team | 0.690 | source_rank=6；verified=False；external_source=True |
| 7 | Qwen/Qwen-Image-Edit-2511 | Qwen | 0.656 | source_rank=7；verified=False；external_source=True |
| 8 | stepfun-ai/Step1X-Edit-v1p2 | StepFun | 0.638 | source_rank=8；verified=False；external_source=True |
| 9 | FireRedTeam/FireRed-Image-Edit-1.1 | FireRed Team | 0.638 | source_rank=9；verified=False；external_source=True |
| 10 | meituan-longcat/LongCat-Image-Edit-Turbo | LongCat | 0.627 | source_rank=10；verified=False；external_source=True |
| 11 | Qwen/Qwen-Image-Edit-2509 | Qwen | 0.618 | source_rank=11；verified=False；external_source=True |
| 12 | OmniGen2/OmniGen2 | OmniGen | 0.565 | source_rank=12；verified=False；external_source=True |
| 13 | HiDream-ai/HiDream-O1-Image | HiDream.ai | 0.510 | source_rank=13；verified=False；external_source=True |
| 14 | stepfun-ai/Step1X-Edit | StepFun | 0.482 | source_rank=14；verified=False；external_source=True |
| 15 | zai-org/GLM-Image | Z.ai | 0.459 | source_rank=15；verified=False；external_source=True |
| 16 | black-forest-labs/FLUX.1-Kontext-dev | Black Forest Labs | 0.423 | source_rank=16；verified=False；external_source=True |

---

### 视觉与视频·internlm/WildClawBench

- **指标**：分数（越高越好）　|　**数据日期**：2026-08-15　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/internlm/WildClawBench)
- **口径/说明**：榜上共 52 条提交 / 23 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen/Qwen3.8-2.4T-A95B | Qwen | 708.0 | source_rank=1；verified=False；external_source=True |
| 2 | moonshotai/Kimi-K2.7-Code | Moonshot AI | 674.0 | source_rank=2；verified=False；external_source=True |
| 3 | deepseek-ai/DeepSeek-V4-Pro | DeepSeek | 605.0 | source_rank=3；verified=False；external_source=True |
| 4 | MiniMaxAI/MiniMax-M2.7 | MiniMax | 551.0 | source_rank=4；verified=False；external_source=True |
| 5 | MiniMaxAI/MiniMax-M2.5 | MiniMax | 542.0 | source_rank=5；verified=False；external_source=True |
| 6 | internlm/Intern-S2-Preview-397B | Intern Large Models | 541.0 | source_rank=6；verified=False；external_source=True |
| 7 | Qwen/Qwen3.8-27B | Qwen | 516.0 | source_rank=7；verified=False；external_source=True |
| 8 | zai-org/GLM-5.1 | Z.ai | 515.0 | source_rank=8；verified=False；external_source=True |
| 9 | moonshotai/Kimi-K3 | Moonshot AI | 488.0 | source_rank=9；verified=False；external_source=True |
| 10 | Qwen/Qwen3.5-397B-A17B | Qwen | 459.0 | source_rank=10；verified=False；external_source=True |
| 11 | XiaomiMiMo/MiMo-V2.5-Pro | Xiaomi MiMo | 451.0 | source_rank=11；verified=False；external_source=True |
| 12 | zai-org/GLM-5.2 | Z.ai | 442.0 | source_rank=12；verified=False；external_source=True |
| 13 | stepfun-ai/Step-3.5-Flash | StepFun | 430.0 | source_rank=13；verified=False；external_source=True |
| 14 | Qwen/Qwen3.6-27B | Qwen | 421.0 | source_rank=14；verified=False；external_source=True |
| 15 | moonshotai/Kimi-K2.5 | Moonshot AI | 406.0 | source_rank=15；verified=False；external_source=True |
| 16 | zai-org/GLM-5 | Z.ai | 373.0 | source_rank=16；verified=False；external_source=True |
| 17 | dots-studio/dots3-note-prev | dots studio | 61.7 | source_rank=17；verified=False；external_source=False |
| 18 | tencent/Hy3 | Tencent | 53.6 | source_rank=21；verified=False；external_source=False |
| 19 | nex-agi/Nex-N2-Pro | Nex AGI | 53.5 | source_rank=22；verified=False；external_source=True |
| 20 | nitrai-research/Moderato-V1-Pro | NitrAI | 52.2 | source_rank=23；verified=False；external_source=False |
| 21 | meta-models/Muse-Glimmer-30B | Meta Inc. | 47.6 | source_rank=26；verified=False；external_source=False |
| 22 | openpangu/openPangu-2.0-Flash | openPangu | 41.5 | source_rank=33；verified=False；external_source=False |
| 23 | internlm/Intern-S2-Preview | Intern Large Models | 39.2 | source_rank=35；verified=False；external_source=True |

---

### 法律·joelniklaus/LEXam-hard

- **指标**：分数（越高越好）　|　**数据日期**：2026-09-11　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/joelniklaus/LEXam-hard)
- **口径/说明**：榜上共 12 条提交 / 12 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | FINAL-Bench/Darwin-180B-RSI | FINAL_Bench | 45.7 | source_rank=1；verified=False；external_source=False |
| 2 | thinkingmachines/Inkling | Thinking Machines Lab | 40.8 | source_rank=2；verified=False；external_source=True |
| 3 | deepseek-ai/DeepSeek-V4-Pro | DeepSeek | 38.9 | source_rank=3；verified=False；external_source=True |
| 4 | deepseek-ai/DeepSeek-V4-Flash | DeepSeek | 38.2 | source_rank=4；verified=False；external_source=True |
| 5 | openai/gpt-oss-120b | OpenAI | 37.5 | source_rank=5；verified=False；external_source=True |
| 6 | zai-org/GLM-5.2 | Z.ai | 37.5 | source_rank=6；verified=False；external_source=True |
| 7 | MiniMaxAI/MiniMax-M3 | MiniMax | 37.1 | source_rank=7；verified=False；external_source=True |
| 8 | nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-NVFP4 | NVIDIA | 36.7 | source_rank=8；verified=False；external_source=True |
| 9 | moonshotai/Kimi-K2.6 | Moonshot AI | 36.2 | source_rank=9；verified=False；external_source=True |
| 10 | mistralai/Mistral-Medium-3.5-128B | Mistral | 31.9 | source_rank=10；verified=False；external_source=True |
| 11 | moonshotai/Kimi-K3 | Moonshot AI | 29.5 | source_rank=11；verified=False；external_source=True |
| 12 | swiss-ai/Apertus-v1.5-70B | Swiss AI Initiative | 24.4 | source_rank=12；verified=False；external_source=True |

---

### 文档与 OCR·llamaindex/ExtractBench

- **指标**：分数（越高越好）　|　**数据日期**：2026-10-21　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/llamaindex/ExtractBench)
- **口径/说明**：榜上共 12 条提交 / 12 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | FINAL-Bench/Darwin-180B-RSI-R3 | FINAL_Bench | 90.3 | source_rank=1；verified=False；external_source=True |
| 2 | Qwen/Qwen3.8-Flash-Next | Qwen | 89.9 | source_rank=2；verified=False；external_source=True |
| 3 | Qwen/Qwen3.8-27B | Qwen | 89.8 | source_rank=3；verified=False；external_source=True |
| 4 | nitrai-research/Moderato-V1-Pro | NitrAI | 88.7 | source_rank=4；verified=False；external_source=False |
| 5 | Qwen/Qwen3.6-35B-A3B | Qwen | 88.1 | source_rank=5；verified=False；external_source=True |
| 6 | deepseek-ai/DeepSeek-V4.1-Flash | DeepSeek | 87.1 | source_rank=6；verified=False；external_source=True |
| 7 | moonshotai/Kimi-K3 | Moonshot AI | 83.2 | source_rank=7；verified=False；external_source=True |
| 8 | zai-org/GLM-5.3-Flash | Z.ai | 80.8 | source_rank=8；verified=False；external_source=True |
| 9 | datalab-to/lift | Datalab | 78.4 | source_rank=9；verified=False；external_source=True |
| 10 | numind/NuExtract-2.0-8B | NuMind | 49.4 | source_rank=10；verified=False；external_source=True |
| 11 | openbmb/MiniCPM-V-4_5 | OpenBMB | 45.9 | source_rank=11；verified=False；external_source=True |
| 12 | zai-org/GLM-4.6V-Flash | Z.ai | 45.2 | source_rank=12；verified=False；external_source=True |

---

### 视觉与视频·meituan-longcat/WBench

- **指标**：分数（越高越好）　|　**数据日期**：2026-10-30　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/meituan-longcat/WBench)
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

### 决策与安全·multimodalart/decision-index-leaderboard

- **指标**：分数（越高越好）　|　**数据日期**：2026-11-12　|　**来源**：[HF 官方基准排行榜（eval_results 自动聚合）](https://huggingface.co/datasets/multimodalart/decision-index-leaderboard)
- **口径/说明**：榜上共 1 条提交 / 1 个模型（同模型多份评估取最好名次后重编 1..N，原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | FINAL-Bench/Darwin-27B-ZTC | FINAL_Bench | 63.0 | source_rank=1；verified=False；external_source=True |

---

## 一、文本对话与知识推理（LMArena 人类偏好）

### LMArena 文本·风格控制·综合(Overall)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 421 个模型，本表取 rank 最小的 421 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1526.2 | votes=4273；license=Proprietary；variance=24.08 |
| 2 | Gemini 4 Argon (High) | google | 1521.7 | votes=20779；license=Proprietary；variance=7.55 |
| 3 | Muse Wonder (Max) | meta | 1510.9 | votes=12696；license=Proprietary；variance=10.00 |
| 4 | Claude Opus 5.5 (High) | anthropic | 1506.8 | votes=15793；license=Proprietary；variance=9.25 |
| 5 | Claude Fable 5 (High) | anthropic | 1504.0 | votes=45469；license=Proprietary；variance=4.54 |
| 6 | Claude Opus 4.6 (High) | anthropic | 1502.8 | votes=84375；license=Proprietary；variance=2.77 |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1502.3 | votes=20511；license=Proprietary；variance=7.84 |
| 8 | Claude Opus 4.7 (High) | anthropic | 1501.1 | votes=64260；license=Proprietary；variance=3.70 |
| 9 | Gemini 3.8 Flash (High) | google | 1496.7 | votes=62675；license=Proprietary；variance=4.60 |
| 10 | Muse Spark 1.3 (Max) | meta | 1496.5 | votes=26806；license=Proprietary；variance=6.53 |
| 11 | Claude Opus 4.6 | anthropic | 1496.4 | votes=89177；license=Proprietary；variance=2.65 |
| 12 | Claude Opus 4.7 | anthropic | 1493.9 | votes=65309；license=Proprietary；variance=3.71 |
| 13 | Muse Spark 1.2 (xHigh) | meta | 1492.9 | votes=15563；license=Proprietary；variance=8.71 |
| 14 | Muse Spark 1.1 | meta | 1490.9 | votes=45519；license=Proprietary；variance=4.54 |
| 15 | Gemini 4 Hydrogen (High) | google | 1490.4 | votes=4741；license=Proprietary；variance=21.13 |
| 16 | Claude Opus 5 (High) | anthropic | 1489.7 | votes=73632；license=Proprietary；variance=3.42 |
| 17 | Gemini 3.7 Flash (High) | google | 1489.3 | votes=33251；license=Proprietary；variance=5.73 |
| 18 | Muse Spark | meta | 1489.2 | votes=13985；license=Proprietary；variance=8.64 |
| 19 | Claude Opus 5 (Max) | anthropic | 1489.0 | votes=35670；license=Proprietary；variance=5.82 |
| 20 | Kimi K3 (Max) | moonshot | 1487.4 | votes=41402；license=Kimi K3 license；variance=4.75 |
| 21 | Gemini 3.1 Pro Preview | google | 1486.8 | votes=132181；license=Proprietary；variance=2.23 |
| 22 | Gemini 3 Pro | google | 1485.6 | votes=41803；license=Proprietary；variance=3.76 |
| 23 | GPT-5.6 Sol (xHigh) | openai | 1485.1 | votes=43925；license=Proprietary；variance=4.71 |
| 24 | Kimi K3.1 Pro (Max) | moonshot | 1484.7 | votes=3995；license=Kimi K3.1 Pro License；variance=26.10 |
| 25 | Qwen3.8-Max | alibaba | 1484.1 | votes=36936；license=Proprietary；variance=5.43 |
| 26 | Gemini 3.6 Flash (High) | google | 1482.6 | votes=35362；license=Proprietary；variance=5.16 |
| 27 | Claude Opus 4.8 (High) | anthropic | 1481.9 | votes=63082；license=Proprietary；variance=3.93 |
| 28 | GLM-5.3 (Max) | zai | 1481.6 | votes=31604；license=MIT；variance=5.76 |
| 29 | GPT-5.5 (High) | openai | 1481.3 | votes=68294；license=Proprietary；variance=3.63 |
| 30 | GPT-6.1 Sol (Max) | openai | 1480.8 | votes=13498；license=Proprietary；variance=10.07 |
| … | *（本榜共 421 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·风格控制·英语(English)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 421 个模型，本表取 rank 最小的 421 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1524.0 | votes=7825；license=Proprietary；variance=15.66 |
| 2 | Gemini 4 Carbon (High) | google | 1523.4 | votes=1495；license=Proprietary；variance=66.02 |
| 3 | Muse Wonder (Max) | meta | 1519.0 | votes=4806；license=Proprietary；variance=22.76 |
| 4 | Claude Opus 5.5 (High) | anthropic | 1515.5 | votes=5796；license=Proprietary；variance=20.29 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1513.2 | votes=36797；license=Proprietary；variance=5.03 |
| 6 | Claude Fable 5 (High) | anthropic | 1512.6 | votes=19210；license=Proprietary；variance=7.50 |
| 7 | Claude Opus 4.7 (High) | anthropic | 1509.7 | votes=29776；license=Proprietary；variance=6.28 |
| 8 | Claude Opus 4.6 | anthropic | 1506.7 | votes=39410；license=Proprietary；variance=4.74 |
| 9 | Muse Spark 1.3 (Max) | meta | 1502.2 | votes=10279；license=Proprietary；variance=12.06 |
| 10 | Claude Fable 5.1 (Max) | anthropic | 1500.9 | votes=8015；license=Proprietary；variance=14.33 |
| 11 | Claude Opus 4.7 | anthropic | 1500.2 | votes=30099；license=Proprietary；variance=6.21 |
| 12 | Gemini 3.8 Flash (High) | google | 1500.0 | votes=23956；license=Proprietary；variance=7.89 |
| 13 | Muse Spark | meta | 1496.6 | votes=6599；license=Proprietary；variance=15.41 |
| 14 | Kimi K3.1 Pro (Max) | moonshot | 1496.0 | votes=1257；license=Kimi K3.1 Pro License；variance=74.63 |
| 15 | Claude Opus 5 (High) | anthropic | 1493.7 | votes=29686；license=Proprietary；variance=6.67 |
| 16 | MiMo-V2.6-Pro | xiaomi | 1493.4 | votes=1492；license=MIT；variance=60.03 |
| 17 | Qwen3.8-Max | alibaba | 1493.3 | votes=13712；license=Proprietary；variance=9.62 |
| 18 | Kimi K3 (Max) | moonshot | 1493.0 | votes=15378；license=Kimi K3 license；variance=8.49 |
| 19 | Claude Opus 5 (Max) | anthropic | 1492.9 | votes=14217；license=Proprietary；variance=9.86 |
| 20 | Gemini 4 Hydrogen (High) | google | 1491.5 | votes=1630；license=Proprietary；variance=58.20 |
| 21 | GPT-6.1 Sol (Max) | openai | 1491.4 | votes=5001；license=Proprietary；variance=22.50 |
| 22 | Muse Spark 1.2 (xHigh) | meta | 1490.9 | votes=5989；license=Proprietary；variance=18.16 |
| 23 | GLM-5.3 (Max) | zai | 1490.8 | votes=12382；license=MIT；variance=10.42 |
| 24 | Muse Spark 1.1 | meta | 1490.7 | votes=18388；license=Proprietary；variance=7.76 |
| 25 | GPT-5.6 Sol (xHigh) | openai | 1490.1 | votes=17488；license=Proprietary；variance=8.25 |
| 26 | Gemini 3.1 Pro Preview | google | 1490.1 | votes=57636；license=Proprietary；variance=3.90 |
| 27 | Claude Opus 4.8 (High) | anthropic | 1490.0 | votes=27625；license=Proprietary；variance=6.48 |
| 28 | Gemini 3 Pro | google | 1487.4 | votes=16831；license=Proprietary；variance=7.72 |
| 29 | GPT-6 Astra (Max) | openai | 1486.6 | votes=7262；license=Proprietary；variance=15.52 |
| 30 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1486.2 | votes=4969；license=MIT；variance=20.24 |
| … | *（本榜共 421 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·风格控制·中文(Chinese)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=chinese, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 395 个模型，本表取 rank 最小的 395 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Hydrogen (High) | google | 1601.3 | votes=329；license=Proprietary；variance=295.57 |
| 2 | Gemini 4 Carbon (High) | google | 1584.2 | votes=426；license=Proprietary；variance=230.95 |
| 3 | Gemini 4 Argon (High) | google | 1583.8 | votes=1676；license=Proprietary；variance=63.02 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1565.4 | votes=1622；license=Proprietary；variance=64.71 |
| 5 | Claude Opus 5.5 (High) | anthropic | 1564.6 | votes=1349；license=Proprietary；variance=76.65 |
| 6 | Claude Fable 5 (High) | anthropic | 1555.5 | votes=3322；license=Proprietary；variance=30.97 |
| 7 | Claude Opus 5 (High) | anthropic | 1549.4 | votes=5811；license=Proprietary；variance=21.12 |
| 8 | Claude Opus 4.6 (High) | anthropic | 1549.2 | votes=5899；license=Proprietary；variance=19.51 |
| 9 | Claude Opus 5 (Max) | anthropic | 1546.6 | votes=2771；license=Proprietary；variance=38.96 |
| 10 | Gemini 3.7 Flash (High) | google | 1546.4 | votes=2597；license=Proprietary；variance=39.89 |
| 11 | Claude Opus 4.6 | anthropic | 1544.2 | votes=6130；license=Proprietary；variance=18.54 |
| 12 | Gemini 3.8 Flash (High) | google | 1543.1 | votes=5123；license=Proprietary；variance=23.39 |
| 13 | Claude Sonnet 5.5 (xHigh) | anthropic | 1541.0 | votes=1195；license=Proprietary；variance=83.98 |
| 14 | Qwen3.8-Max | alibaba | 1540.8 | votes=2752；license=Proprietary；variance=37.69 |
| 15 | Kimi K3 (Max) | moonshot | 1540.4 | votes=3019；license=Kimi K3 license；variance=33.20 |
| 16 | GLM-5.3 (Max) | zai | 1540.2 | votes=2406；license=MIT；variance=43.04 |
| 17 | GPT-5.6 Sol (xHigh) | openai | 1540.0 | votes=3370；license=Proprietary；variance=31.03 |
| 18 | Muse Wonder (Max) | meta | 1538.5 | votes=1023；license=Proprietary；variance=92.23 |
| 19 | Claude Opus 4.7 (High) | anthropic | 1537.7 | votes=4098；license=Proprietary；variance=25.40 |
| 20 | Claude Opus 4.7 | anthropic | 1534.6 | votes=4057；license=Proprietary；variance=26.33 |
| 21 | Kimi K3.1 Pro (Max) | moonshot | 1533.1 | votes=308；license=Kimi K3.1 Pro License；variance=290.63 |
| 22 | Muse Spark 1.3 (Max) | meta | 1532.9 | votes=2047；license=Proprietary；variance=48.76 |
| 23 | Gemini 3.6 Flash (High) | google | 1532.4 | votes=2586；license=Proprietary；variance=37.80 |
| 24 | GPT-6.1 Sol (Max) | openai | 1531.0 | votes=1190；license=Proprietary；variance=81.85 |
| 25 | Muse Spark 1.1 | meta | 1529.9 | votes=3521；license=Proprietary；variance=30.13 |
| 26 | GLM-5.3-Flash | zai | 1528.6 | votes=3886；license=MIT；variance=28.57 |
| 27 | Gemini 3.1 Pro Preview | google | 1527.8 | votes=9096；license=Proprietary；variance=13.32 |
| 28 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1526.2 | votes=1011；license=MIT；variance=92.62 |
| 29 | Claude Opus 4.8 (High) | anthropic | 1526.0 | votes=4233；license=Proprietary；variance=24.57 |
| 30 | Claude Opus 4.8 | anthropic | 1525.5 | votes=4258；license=Proprietary；variance=24.55 |
| … | *（本榜共 395 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·风格控制·编程(Coding)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=coding, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 416 个模型，本表取 rank 最小的 416 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1568.2 | votes=1069；license=Proprietary；variance=93.10 |
| 2 | Gemini 4 Argon (High) | google | 1553.4 | votes=4833；license=Proprietary；variance=23.25 |
| 3 | Claude Fable 5 (High) | anthropic | 1551.5 | votes=11651；license=Proprietary；variance=10.74 |
| 4 | Claude Opus 4.7 (High) | anthropic | 1551.0 | votes=18334；license=Proprietary；variance=8.92 |
| 5 | GPT-6 Astra (Max) | openai | 1547.8 | votes=4229；license=Proprietary；variance=24.89 |
| 6 | Claude Opus 5.5 (High) | anthropic | 1547.5 | votes=3460；license=Proprietary；variance=31.45 |
| 7 | Claude Opus 4.6 (High) | anthropic | 1546.9 | votes=21711；license=Proprietary；variance=7.39 |
| 8 | Claude Opus 4.6 | anthropic | 1546.7 | votes=24530；license=Proprietary；variance=6.81 |
| 9 | Claude Opus 4.7 | anthropic | 1546.5 | votes=18521；license=Proprietary；variance=8.80 |
| 10 | Muse Wonder (Max) | meta | 1542.3 | votes=3042；license=Proprietary；variance=33.83 |
| 11 | Muse Spark 1.2 (xHigh) | meta | 1542.2 | votes=3912；license=Proprietary；variance=27.63 |
| 12 | GPT-6.1 Sol (Max) | openai | 1539.6 | votes=2830；license=Proprietary；variance=38.30 |
| 13 | MiMo-V2.6-Pro | xiaomi | 1538.2 | votes=1091；license=MIT；variance=84.42 |
| 14 | Kimi K3 (Max) | moonshot | 1538.1 | votes=10247；license=Kimi K3 license；variance=11.78 |
| 15 | Muse Spark 1.3 (Max) | meta | 1533.6 | votes=6830；license=Proprietary；variance=16.84 |
| 16 | Claude Opus 4.8 (High) | anthropic | 1533.6 | votes=17154；license=Proprietary；variance=8.78 |
| 17 | Claude Fable 5.1 (Max) | anthropic | 1533.5 | votes=4008；license=Proprietary；variance=26.22 |
| 18 | Muse Spark 1.1 | meta | 1533.3 | votes=12519；license=Proprietary；variance=10.52 |
| 19 | GPT-5.6 Sol (xHigh) | openai | 1533.3 | votes=11595；license=Proprietary；variance=11.35 |
| 20 | Claude Opus 5 (High) | anthropic | 1532.0 | votes=18770；license=Proprietary；variance=9.09 |
| 21 | Gemini 3.8 Flash (High) | google | 1530.7 | votes=15812；license=Proprietary；variance=9.86 |
| 22 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1530.4 | votes=7749；license=Proprietary；variance=13.61 |
| 23 | Kimi K3.1 Pro (Max) | moonshot | 1529.6 | votes=877；license=Kimi K3.1 Pro License；variance=104.71 |
| 24 | Muse Spark | meta | 1529.2 | votes=3890；license=Proprietary；variance=25.88 |
| 25 | Claude Opus 4.8 | anthropic | 1528.9 | votes=17792；license=Proprietary；variance=8.74 |
| 26 | Claude Sonnet 4.6 | anthropic | 1528.3 | votes=19428；license=Proprietary；variance=8.22 |
| 27 | Claude Opus 5 (Max) | anthropic | 1528.2 | votes=8842；license=Proprietary；variance=14.02 |
| 28 | GLM-5.3-Flash | zai | 1526.3 | votes=12885；license=MIT；variance=11.12 |
| 29 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1525.4 | votes=3709；license=MIT；variance=26.68 |
| 30 | Qwen3.7-Max-Preview | alibaba | 1524.9 | votes=1145；license=Proprietary；variance=86.11 |
| … | *（本榜共 416 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·风格控制·数学(Math)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=math, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 404 个模型，本表取 rank 最小的 404 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1536.3 | votes=1102；license=Proprietary；variance=87.64 |
| 2 | Claude Fable 5.1 (Max) | anthropic | 1526.2 | votes=1003；license=Proprietary；variance=89.82 |
| 3 | Claude Opus 5 (High) | anthropic | 1521.3 | votes=3490；license=Proprietary；variance=30.91 |
| 4 | Claude Fable 5 (High) | anthropic | 1520.4 | votes=2240；license=Proprietary；variance=41.76 |
| 5 | Gemini 3.8 Flash (High) | google | 1519.2 | votes=3173；license=Proprietary；variance=34.08 |
| 6 | Claude Opus 4.6 (High) | anthropic | 1515.6 | votes=4308；license=Proprietary；variance=23.47 |
| 7 | Claude Opus 5 (Max) | anthropic | 1514.7 | votes=1696；license=Proprietary；variance=56.05 |
| 8 | Claude Opus 5.5 (High) | anthropic | 1514.2 | votes=768；license=Proprietary；variance=120.54 |
| 9 | Muse Spark 1.3 (Max) | meta | 1505.8 | votes=1305；license=Proprietary；variance=70.20 |
| 10 | Qwen3.8-Max | alibaba | 1505.4 | votes=1838；license=Proprietary；variance=52.32 |
| 11 | GLM-5.3-Flash | zai | 1504.8 | votes=2537；license=MIT；variance=40.18 |
| 12 | Claude Opus 4.7 (High) | anthropic | 1503.4 | votes=3238；license=Proprietary；variance=30.02 |
| 13 | Claude Opus 4.6 | anthropic | 1503.0 | votes=4789；license=Proprietary；variance=21.79 |
| 14 | Kimi K3 (Max) | moonshot | 1501.9 | votes=1877；license=Kimi K3 license；variance=50.69 |
| 15 | Gemini 3.7 Flash (High) | google | 1501.6 | votes=1684；license=Proprietary；variance=56.47 |
| 16 | GLM-5.3 (Max) | zai | 1501.4 | votes=1338；license=MIT；variance=68.08 |
| 17 | Gemini 3.6 Flash (High) | google | 1501.1 | votes=1706；license=Proprietary；variance=53.37 |
| 18 | GPT-5.5 | openai | 1500.0 | votes=3443；license=Proprietary；variance=29.15 |
| 19 | GPT-6.1 Sol (Max) | openai | 1499.3 | votes=691；license=Proprietary；variance=128.89 |
| 20 | Gemini 3.5 Flash (High) | google | 1497.4 | votes=2318；license=Proprietary；variance=41.13 |
| 21 | Gemini 4 Hydrogen (High) | google | 1495.3 | votes=229；license=Proprietary；variance=384.89 |
| 22 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1494.9 | votes=691；license=MIT；variance=124.88 |
| 23 | GPT-5.6 Sol (xHigh) | openai | 1494.2 | votes=2096；license=Proprietary；variance=44.61 |
| 24 | Muse Spark 1.1 | meta | 1493.3 | votes=2098；license=Proprietary；variance=45.26 |
| 25 | Claude Opus 4.8 (High) | anthropic | 1492.4 | votes=2923；license=Proprietary；variance=32.88 |
| 26 | GPT-5.5 (High) | openai | 1491.4 | votes=3417；license=Proprietary；variance=28.37 |
| 27 | GPT-5.4 (High) | openai | 1490.8 | votes=3349；license=Proprietary；variance=29.37 |
| 28 | Claude Opus 4.7 | anthropic | 1490.0 | votes=3342；license=Proprietary；variance=30.10 |
| 29 | Muse Wonder (Max) | meta | 1489.8 | votes=659；license=Proprietary；variance=131.59 |
| 30 | Gemini 3.1 Pro Preview | google | 1487.8 | votes=6862；license=Proprietary；variance=16.05 |
| … | *（本榜共 404 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·风格控制·创意写作(Creative Writing)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=creative_writing, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 最小的 419 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1522.5 | votes=4928；license=Proprietary；variance=26.52 |
| 2 | Claude Opus 5.5 (High) | anthropic | 1517.1 | votes=3800；license=Proprietary；variance=33.41 |
| 3 | Gemini 4 Carbon (High) | google | 1516.1 | votes=1007；license=Proprietary；variance=106.64 |
| 4 | Claude Fable 5 (High) | anthropic | 1501.2 | votes=9833；license=Proprietary；variance=13.36 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1498.5 | votes=15610；license=Proprietary；variance=9.62 |
| 6 | Gemini 4 Hydrogen (High) | google | 1491.8 | votes=1007；license=Proprietary；variance=104.72 |
| 7 | Muse Wonder (Max) | meta | 1491.3 | votes=2947；license=Proprietary；variance=38.57 |
| 8 | Claude Fable 5.1 (Max) | anthropic | 1490.4 | votes=4672；license=Proprietary；variance=25.74 |
| 9 | Claude Opus 4.7 (High) | anthropic | 1489.4 | votes=11585；license=Proprietary；variance=12.57 |
| 10 | Gemini 3.8 Flash (High) | google | 1488.3 | votes=14262；license=Proprietary；variance=11.71 |
| 11 | Gemini 3.7 Flash (High) | google | 1487.0 | votes=7399；license=Proprietary；variance=17.60 |
| 12 | Gemini 3 Pro | google | 1484.1 | votes=6482；license=Proprietary；variance=17.36 |
| 13 | Claude Opus 4.7 | anthropic | 1481.7 | votes=11818；license=Proprietary；variance=12.32 |
| 14 | Gemini 3.1 Pro Preview | google | 1481.7 | votes=24633；license=Proprietary；variance=7.13 |
| 15 | Claude Opus 4.6 | anthropic | 1477.9 | votes=15853；license=Proprietary；variance=9.13 |
| 16 | Claude Opus 5 (Max) | anthropic | 1473.3 | votes=8161；license=Proprietary；variance=16.52 |
| 17 | Qwen3.8-Max | alibaba | 1471.5 | votes=7548；license=Proprietary；variance=16.75 |
| 18 | Gemini 3.6 Flash (High) | google | 1471.3 | votes=7354；license=Proprietary；variance=16.89 |
| 19 | GPT-5.6 Sol (xHigh) | openai | 1471.0 | votes=9286；license=Proprietary；variance=14.34 |
| 20 | Claude Opus 5 (High) | anthropic | 1470.8 | votes=16529；license=Proprietary；variance=10.73 |
| 21 | Claude Opus 4.8 (High) | anthropic | 1469.9 | votes=12531；license=Proprietary；variance=11.21 |
| 22 | Gemini 3.5 Flash (Medium) | google | 1469.2 | votes=9252；license=Proprietary；variance=14.23 |
| 23 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1468.9 | votes=5630；license=Proprietary；variance=17.90 |
| 24 | Muse Spark 1.3 (Max) | meta | 1467.9 | votes=5983；license=Proprietary；variance=20.54 |
| 25 | Gemini 3.5 Flash (High) | google | 1465.3 | votes=9258；license=Proprietary；variance=13.64 |
| 26 | Muse Spark | meta | 1464.3 | votes=2004；license=Proprietary；variance=49.70 |
| 27 | Grok 4.20 Beta 1 | xai | 1464.2 | votes=4125；license=Proprietary；variance=24.59 |
| 28 | Claude Opus 4.8 | anthropic | 1464.1 | votes=12565；license=Proprietary；variance=11.03 |
| 29 | Claude Sonnet 5.5 (xHigh) | anthropic | 1463.7 | votes=3366；license=Proprietary；variance=35.58 |
| 30 | Claude Opus 4.5 (20251101) | anthropic | 1461.0 | votes=11278；license=Proprietary；variance=10.52 |
| … | *（本榜共 419 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·风格控制·指令遵循(Instruction Following)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=instruction_following, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 421 个模型，本表取 rank 最小的 421 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1527.6 | votes=7564；license=Proprietary；variance=16.82 |
| 2 | Gemini 4 Carbon (High) | google | 1525.2 | votes=1421；license=Proprietary；variance=70.62 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1518.1 | votes=5477；license=Proprietary；variance=21.85 |
| 4 | Claude Opus 4.6 (High) | anthropic | 1510.9 | votes=27202；license=Proprietary；variance=6.33 |
| 5 | Claude Fable 5 (High) | anthropic | 1508.7 | votes=16046；license=Proprietary；variance=8.78 |
| 6 | Gemini 4 Hydrogen (High) | google | 1502.9 | votes=1700；license=Proprietary；variance=59.42 |
| 7 | Claude Opus 4.7 (High) | anthropic | 1502.6 | votes=22388；license=Proprietary；variance=7.70 |
| 8 | Claude Fable 5.1 (Max) | anthropic | 1501.1 | votes=6217；license=Proprietary；variance=18.76 |
| 9 | Claude Opus 4.6 | anthropic | 1498.5 | votes=29832；license=Proprietary；variance=5.84 |
| 10 | Muse Wonder (Max) | meta | 1498.4 | votes=4505；license=Proprietary；variance=24.52 |
| 11 | Claude Opus 5 (High) | anthropic | 1496.3 | votes=25967；license=Proprietary；variance=7.67 |
| 12 | Claude Opus 5 (Max) | anthropic | 1494.1 | votes=12378；license=Proprietary；variance=11.40 |
| 13 | Claude Opus 4.7 | anthropic | 1493.0 | votes=22968；license=Proprietary；variance=7.49 |
| 14 | Claude Opus 4.8 (High) | anthropic | 1491.8 | votes=22267；license=Proprietary；variance=7.39 |
| 15 | Gemini 3.8 Flash (High) | google | 1491.5 | votes=22697；license=Proprietary；variance=8.36 |
| 16 | GPT-5.6 Sol (xHigh) | openai | 1490.3 | votes=15306；license=Proprietary；variance=9.41 |
| 17 | Kimi K3 (Max) | moonshot | 1488.9 | votes=13794；license=Kimi K3 license；variance=9.51 |
| 18 | Kimi K3.1 Pro (Max) | moonshot | 1487.4 | votes=1311；license=Kimi K3.1 Pro License；variance=72.23 |
| 19 | Gemini 3.7 Flash (High) | google | 1486.1 | votes=11934；license=Proprietary；variance=11.57 |
| 20 | Muse Spark 1.3 (Max) | meta | 1485.2 | votes=9650；license=Proprietary；variance=12.94 |
| 21 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1483.2 | votes=9803；license=Proprietary；variance=11.54 |
| 22 | Claude Sonnet 5.5 (xHigh) | anthropic | 1481.9 | votes=4901；license=Proprietary；variance=22.81 |
| 23 | GPT-6.1 Sol (Max) | openai | 1481.7 | votes=4262；license=Proprietary；variance=26.46 |
| 24 | GLM-5.3 (Max) | zai | 1480.6 | votes=10480；license=MIT；variance=12.08 |
| 25 | Gemini 3.1 Pro Preview | google | 1479.7 | votes=45215；license=Proprietary；variance=4.57 |
| 26 | Claude Opus 4.8 | anthropic | 1478.5 | votes=22869；license=Proprietary；variance=7.41 |
| 27 | Muse Spark 1.2 (xHigh) | meta | 1478.5 | votes=5437；license=Proprietary；variance=20.32 |
| 28 | Qwen3.8-Max | alibaba | 1478.0 | votes=12965；license=Proprietary；variance=10.31 |
| 29 | GPT-5.5 (High) | openai | 1477.1 | votes=23600；license=Proprietary；variance=7.35 |
| 30 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1475.8 | votes=4724；license=MIT；variance=21.85 |
| … | *（本榜共 421 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·风格控制·多轮对话(Multi-Turn)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=multi_turn, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 最小的 419 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1564.4 | votes=605；license=Proprietary；variance=168.25 |
| 2 | Gemini 4 Argon (High) | google | 1544.6 | votes=2927；license=Proprietary；variance=38.10 |
| 3 | Muse Wonder (Max) | meta | 1525.3 | votes=1843；license=Proprietary；variance=56.24 |
| 4 | Claude Fable 5 (High) | anthropic | 1517.4 | votes=7395；license=Proprietary；variance=15.46 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1516.7 | votes=14330；license=Proprietary；variance=9.65 |
| 6 | Claude Opus 4.7 (High) | anthropic | 1516.1 | votes=11304；license=Proprietary；variance=12.29 |
| 7 | Claude Opus 4.7 | anthropic | 1514.0 | votes=11588；license=Proprietary；variance=12.23 |
| 8 | Muse Spark 1.2 (xHigh) | meta | 1510.1 | votes=2371；license=Proprietary；variance=44.60 |
| 9 | Claude Opus 4.6 | anthropic | 1509.4 | votes=15595；license=Proprietary；variance=8.96 |
| 10 | Gemini 3.8 Flash (High) | google | 1504.5 | votes=9462；license=Proprietary；variance=14.03 |
| 11 | Claude Opus 5.5 (High) | anthropic | 1501.6 | votes=2170；license=Proprietary；variance=49.13 |
| 12 | Kimi K3 (Max) | moonshot | 1501.5 | votes=6294；license=Kimi K3 license；variance=17.56 |
| 13 | Claude Opus 4.8 (High) | anthropic | 1496.9 | votes=11072；license=Proprietary；variance=11.66 |
| 14 | Muse Spark 1.1 | meta | 1496.6 | votes=7023；license=Proprietary；variance=16.06 |
| 15 | Gemini 3.1 Pro Preview | google | 1495.4 | votes=22314；license=Proprietary；variance=6.97 |
| 16 | Gemini 3 Pro | google | 1495.2 | votes=6832；license=Proprietary；variance=15.76 |
| 17 | Qwen3.8-Max | alibaba | 1494.6 | votes=5575；license=Proprietary；variance=19.68 |
| 18 | GPT-5.2 Chat (20260210) | openai | 1494.5 | votes=6763；license=Proprietary；variance=15.98 |
| 19 | Claude Opus 4.8 | anthropic | 1493.4 | votes=11297；license=Proprietary；variance=11.71 |
| 20 | Muse Spark 1.3 (Max) | meta | 1493.3 | votes=4003；license=Proprietary；variance=26.59 |
| 21 | GPT-5.4 (High) | openai | 1492.9 | votes=11872；license=Proprietary；variance=11.45 |
| 22 | Muse Spark | meta | 1492.7 | votes=2261；license=Proprietary；variance=45.20 |
| 23 | GPT-5.6 Sol (xHigh) | openai | 1491.0 | votes=7205；license=Proprietary；variance=16.13 |
| 24 | Gemini 3.7 Flash (High) | google | 1489.7 | votes=5149；license=Proprietary；variance=21.76 |
| 25 | Gemini 3.6 Flash (High) | google | 1489.6 | votes=5739；license=Proprietary；variance=18.91 |
| 26 | GPT-5.5 (High) | openai | 1488.2 | votes=11676；license=Proprietary；variance=11.79 |
| 27 | Claude Opus 5 (Max) | anthropic | 1486.1 | votes=5388；license=Proprietary；variance=20.33 |
| 28 | Claude Opus 5 (High) | anthropic | 1485.8 | votes=11535；license=Proprietary；variance=12.10 |
| 29 | GPT-6.1 Sol (Max) | openai | 1485.5 | votes=1961；license=Proprietary；variance=52.44 |
| 30 | Claude Fable 5.1 (Max) | anthropic | 1485.3 | votes=2740；license=Proprietary；variance=37.57 |
| … | *（本榜共 419 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·风格控制·长查询(Longer Query)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=longer_query, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 399 个模型，本表取 rank 最小的 399 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1543.8 | votes=9153；license=Proprietary；variance=15.04 |
| 2 | Gemini 4 Carbon (High) | google | 1538.1 | votes=1862；license=Proprietary；variance=57.01 |
| 3 | Claude Fable 5 (High) | anthropic | 1522.1 | votes=21016；license=Proprietary；variance=7.88 |
| 4 | Claude Opus 4.6 (High) | anthropic | 1521.5 | votes=35647；license=Proprietary；variance=5.74 |
| 5 | Claude Opus 5.5 (High) | anthropic | 1520.0 | votes=6884；license=Proprietary；variance=19.00 |
| 6 | Claude Opus 4.6 | anthropic | 1516.5 | votes=38592；license=Proprietary；variance=5.46 |
| 7 | Claude Opus 4.7 (High) | anthropic | 1515.5 | votes=29569；license=Proprietary；variance=6.98 |
| 8 | Gemini 4 Hydrogen (High) | google | 1514.1 | votes=2062；license=Proprietary；variance=49.46 |
| 9 | Gemini 3.8 Flash (High) | google | 1510.8 | votes=28698；license=Proprietary；variance=7.88 |
| 10 | Claude Fable 5.1 (Max) | anthropic | 1509.5 | votes=8514；license=Proprietary；variance=15.05 |
| 11 | Claude Opus 4.7 | anthropic | 1507.5 | votes=30320；license=Proprietary；variance=6.93 |
| 12 | Muse Wonder (Max) | meta | 1507.4 | votes=5665；license=Proprietary；variance=20.71 |
| 13 | Claude Opus 4.8 (High) | anthropic | 1503.3 | votes=29599；license=Proprietary；variance=6.87 |
| 14 | Claude Opus 5 (High) | anthropic | 1501.6 | votes=34256；license=Proprietary；variance=6.87 |
| 15 | Claude Opus 5 (Max) | anthropic | 1501.6 | votes=16593；license=Proprietary；variance=9.93 |
| 16 | Gemini 3.7 Flash (High) | google | 1501.0 | votes=15276；license=Proprietary；variance=10.20 |
| 17 | Kimi K3 (Max) | moonshot | 1500.1 | votes=17828；license=Kimi K3 license；variance=8.65 |
| 18 | Claude Opus 4.8 | anthropic | 1499.0 | votes=30227；license=Proprietary；variance=6.91 |
| 19 | Gemini 3.1 Pro Preview | google | 1498.7 | votes=58198；license=Proprietary；variance=4.39 |
| 20 | Muse Spark 1.3 (Max) | meta | 1497.9 | votes=11991；license=Proprietary；variance=11.74 |
| 21 | GPT-5.6 Sol (xHigh) | openai | 1497.8 | votes=20072；license=Proprietary；variance=8.37 |
| 22 | Qwen3.8-Max | alibaba | 1495.9 | votes=16195；license=Proprietary；variance=9.45 |
| 23 | MiMo-V2.6-Pro | xiaomi | 1495.9 | votes=1645；license=MIT；variance=57.67 |
| 24 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1494.5 | votes=9745；license=Proprietary；variance=11.44 |
| 25 | Claude Opus 4.5 (20251101) | anthropic | 1492.7 | votes=23944；license=Proprietary；variance=6.40 |
| 26 | Claude Sonnet 4.6 | anthropic | 1492.2 | votes=30546；license=Proprietary；variance=6.51 |
| 27 | Qwen3.7-Max-Preview | alibaba | 1490.9 | votes=1686；license=Proprietary；variance=61.51 |
| 28 | Muse Spark 1.2 (xHigh) | meta | 1490.7 | votes=6802；license=Proprietary；variance=17.79 |
| 29 | Kimi K3.1 Pro (Max) | moonshot | 1490.7 | votes=1607；license=Kimi K3.1 Pro License；variance=61.74 |
| 30 | Claude Sonnet 5.5 (xHigh) | anthropic | 1490.5 | votes=6185；license=Proprietary；variance=19.98 |
| … | *（本榜共 399 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·风格控制·难题(Hard Prompts)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=hard_prompts, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 421 个模型，本表取 rank 最小的 421 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1546.5 | votes=2671；license=Proprietary；variance=38.35 |
| 2 | Gemini 4 Argon (High) | google | 1545.0 | votes=13243；license=Proprietary；variance=10.82 |
| 3 | Muse Wonder (Max) | meta | 1531.0 | votes=8068；license=Proprietary；variance=14.90 |
| 4 | Claude Opus 5.5 (High) | anthropic | 1530.3 | votes=9932；license=Proprietary；variance=13.50 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1530.2 | votes=53623；license=Proprietary；variance=4.14 |
| 6 | Claude Fable 5 (High) | anthropic | 1529.6 | votes=29531；license=Proprietary；variance=6.08 |
| 7 | Claude Opus 4.6 | anthropic | 1526.4 | votes=57806；license=Proprietary；variance=3.93 |
| 8 | Claude Opus 4.7 (High) | anthropic | 1525.4 | votes=43068；license=Proprietary；variance=5.20 |
| 9 | Claude Fable 5.1 (Max) | anthropic | 1521.7 | votes=11970；license=Proprietary；variance=11.19 |
| 10 | Claude Opus 4.7 | anthropic | 1519.0 | votes=43769；license=Proprietary；variance=5.24 |
| 11 | Gemini 3.8 Flash (High) | google | 1518.3 | votes=40472；license=Proprietary；variance=6.40 |
| 12 | Muse Spark 1.3 (Max) | meta | 1516.5 | votes=17407；license=Proprietary；variance=8.82 |
| 13 | Kimi K3 (Max) | moonshot | 1515.7 | votes=26409；license=Kimi K3 license；variance=6.31 |
| 14 | Claude Opus 5 (High) | anthropic | 1515.3 | votes=47850；license=Proprietary；variance=5.05 |
| 15 | Gemini 4 Hydrogen (High) | google | 1514.0 | votes=3001；license=Proprietary；variance=33.16 |
| 16 | Muse Spark 1.2 (xHigh) | meta | 1513.9 | votes=9921；license=Proprietary；variance=12.64 |
| 17 | Claude Opus 5 (Max) | anthropic | 1513.3 | votes=22920；license=Proprietary；variance=7.84 |
| 18 | Claude Opus 4.8 (High) | anthropic | 1513.2 | votes=41845；license=Proprietary；variance=5.40 |
| 19 | GPT-5.6 Sol (xHigh) | openai | 1511.1 | votes=28428；license=Proprietary；variance=6.42 |
| 20 | Muse Spark 1.1 | meta | 1510.8 | votes=30011；license=Proprietary；variance=6.02 |
| 21 | Gemini 3.7 Flash (High) | google | 1509.9 | votes=21623；license=Proprietary；variance=7.70 |
| 22 | Gemini 3.1 Pro Preview | google | 1507.5 | votes=85808；license=Proprietary；variance=3.25 |
| 23 | GLM-5.3 (Max) | zai | 1507.1 | votes=19800；license=MIT；variance=7.93 |
| 24 | Qwen3.8-Max | alibaba | 1506.5 | votes=24124；license=Proprietary；variance=7.08 |
| 25 | Muse Spark | meta | 1506.0 | votes=9042；license=Proprietary；variance=12.41 |
| 26 | Claude Opus 4.8 | anthropic | 1504.9 | votes=42646；license=Proprietary；variance=5.40 |
| 27 | GPT-6.1 Sol (Max) | openai | 1504.5 | votes=8115；license=Proprietary；variance=15.56 |
| 28 | MiMo-V2.6-Pro | xiaomi | 1503.8 | votes=2622；license=MIT；variance=35.71 |
| 29 | Kimi K3.1 Pro (Max) | moonshot | 1503.6 | votes=2454；license=Kimi K3.1 Pro License；variance=40.70 |
| 30 | Claude Sonnet 4.6 | anthropic | 1503.2 | votes=45573；license=Proprietary；variance=4.79 |
| … | *（本榜共 421 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·风格控制·难题·英文(Hard Prompts English)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=hard_prompts_english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 最小的 419 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1544.6 | votes=981；license=Proprietary；variance=102.25 |
| 2 | Gemini 4 Argon (High) | google | 1543.9 | votes=5029；license=Proprietary；variance=23.18 |
| 3 | Muse Wonder (Max) | meta | 1536.2 | votes=3109；license=Proprietary；variance=34.18 |
| 4 | Claude Opus 4.6 (High) | anthropic | 1535.0 | votes=23908；license=Proprietary；variance=7.00 |
| 5 | Claude Opus 5.5 (High) | anthropic | 1534.7 | votes=3694；license=Proprietary；variance=30.61 |
| 6 | Claude Fable 5 (High) | anthropic | 1532.1 | votes=12594；license=Proprietary；variance=10.02 |
| 7 | Claude Opus 4.6 | anthropic | 1530.7 | votes=26122；license=Proprietary；variance=6.54 |
| 8 | Claude Opus 4.7 (High) | anthropic | 1528.0 | votes=20565；license=Proprietary；variance=8.33 |
| 9 | Kimi K3.1 Pro (Max) | moonshot | 1523.5 | votes=784；license=Kimi K3.1 Pro License；variance=121.98 |
| 10 | Claude Opus 4.7 | anthropic | 1520.9 | votes=20861；license=Proprietary；variance=8.13 |
| 11 | Claude Fable 5.1 (Max) | anthropic | 1519.2 | votes=4733；license=Proprietary；variance=22.64 |
| 12 | Gemini 3.8 Flash (High) | google | 1517.0 | votes=15541；license=Proprietary；variance=9.88 |
| 13 | Claude Opus 4.8 (High) | anthropic | 1516.7 | votes=18542；license=Proprietary；variance=8.39 |
| 14 | Muse Spark 1.3 (Max) | meta | 1516.2 | votes=6666；license=Proprietary；variance=17.06 |
| 15 | GPT-6.1 Sol (Max) | openai | 1514.6 | votes=3068；license=Proprietary；variance=36.02 |
| 16 | Kimi K3 (Max) | moonshot | 1514.6 | votes=9908；license=Kimi K3 license；variance=11.94 |
| 17 | GLM-5.3 (Max) | zai | 1514.5 | votes=7816；license=MIT；variance=14.78 |
| 18 | Claude Opus 5 (High) | anthropic | 1513.7 | votes=19251；license=Proprietary；variance=8.80 |
| 19 | Claude Opus 5 (Max) | anthropic | 1511.7 | votes=9147；license=Proprietary；variance=13.65 |
| 20 | GPT-5.6 Sol (xHigh) | openai | 1510.9 | votes=11363；license=Proprietary；variance=11.27 |
| 21 | Gemini 4 Hydrogen (High) | google | 1510.7 | votes=1037；license=Proprietary；variance=92.30 |
| 22 | Qwen3.8-Max | alibaba | 1510.5 | votes=9062；license=Proprietary；variance=13.27 |
| 23 | GPT-6 Astra (Max) | openai | 1510.2 | votes=4440；license=Proprietary；variance=24.07 |
| 24 | MiMo-V2.6-Pro | xiaomi | 1510.0 | votes=933；license=MIT；variance=96.27 |
| 25 | Muse Spark 1.2 (xHigh) | meta | 1508.9 | votes=3877；license=Proprietary；variance=27.23 |
| 26 | Muse Spark | meta | 1508.6 | votes=4449；license=Proprietary；variance=22.54 |
| 27 | Gemini 3.1 Pro Preview | google | 1506.8 | votes=38288；license=Proprietary；variance=5.18 |
| 28 | Claude Sonnet 4.6 | anthropic | 1506.5 | votes=21065；license=Proprietary；variance=7.84 |
| 29 | Claude Opus 4.8 | anthropic | 1506.4 | votes=19211；license=Proprietary；variance=8.35 |
| 30 | Muse Spark 1.1 | meta | 1505.2 | votes=12133；license=Proprietary；variance=10.52 |
| … | *（本榜共 419 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·风格控制·专家级(Expert)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=expert, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 371 个模型，本表取 rank 最小的 371 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1567.2 | votes=399；license=Proprietary；variance=229.47 |
| 2 | Claude Fable 5 (High) | anthropic | 1549.6 | votes=4894；license=Proprietary；variance=21.59 |
| 3 | Gemini 4 Argon (High) | google | 1549.0 | votes=2071；license=Proprietary；variance=51.34 |
| 4 | Claude Opus 5.5 (High) | anthropic | 1545.3 | votes=1557；license=Proprietary；variance=66.58 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1543.7 | votes=7583；license=Proprietary；variance=15.65 |
| 6 | Gemini 4 Hydrogen (High) | google | 1542.1 | votes=401；license=Proprietary；variance=238.13 |
| 7 | Claude Opus 5 (High) | anthropic | 1536.3 | votes=7942；license=Proprietary；variance=16.41 |
| 8 | Claude Opus 4.7 (High) | anthropic | 1534.4 | votes=6732；license=Proprietary；variance=17.12 |
| 9 | Claude Opus 4.6 | anthropic | 1533.7 | votes=9051；license=Proprietary；variance=13.80 |
| 10 | Claude Opus 4.7 | anthropic | 1533.5 | votes=6901；license=Proprietary；variance=17.07 |
| 11 | Claude Fable 5.1 (Max) | anthropic | 1533.2 | votes=1752；license=Proprietary；variance=57.57 |
| 12 | GPT-5.6 Sol (xHigh) | openai | 1531.9 | votes=4768；license=Proprietary；variance=22.17 |
| 13 | Claude Opus 5 (Max) | anthropic | 1530.4 | votes=3681；license=Proprietary；variance=29.86 |
| 14 | Kimi K3 (Max) | moonshot | 1527.7 | votes=3657；license=Kimi K3 license；variance=27.28 |
| 15 | Gemini 3.8 Flash (High) | google | 1527.3 | votes=6875；license=Proprietary；variance=17.66 |
| 16 | MiMo-V2.6-Pro | xiaomi | 1525.8 | votes=445；license=MIT；variance=203.55 |
| 17 | Claude Opus 4.8 (High) | anthropic | 1525.5 | votes=6871；license=Proprietary；variance=16.16 |
| 18 | Muse Wonder (Max) | meta | 1525.1 | votes=1254；license=Proprietary；variance=75.44 |
| 19 | GPT-6.1 Sol (Max) | openai | 1525.0 | votes=1184；license=Proprietary；variance=79.85 |
| 20 | GLM-5.3 (Max) | zai | 1522.3 | votes=2900；license=MIT；variance=34.80 |
| 21 | Muse Spark 1.3 (Max) | meta | 1521.2 | votes=2792；license=Proprietary；variance=35.30 |
| 22 | Gemini 3.7 Flash (High) | google | 1518.6 | votes=3698；license=Proprietary；variance=28.07 |
| 23 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1517.5 | votes=1439；license=MIT；variance=63.56 |
| 24 | GPT-6 Astra (Max) | openai | 1516.6 | votes=1687；license=Proprietary；variance=56.84 |
| 25 | Kimi K3.1 Pro (Max) | moonshot | 1515.3 | votes=295；license=Kimi K3.1 Pro License；variance=292.57 |
| 26 | Qwen3.8-Max | alibaba | 1514.4 | votes=3852；license=Proprietary；variance=25.67 |
| 27 | Claude Opus 4.8 | anthropic | 1514.1 | votes=7148；license=Proprietary；variance=15.91 |
| 28 | GPT-5.4 (High) | openai | 1514.0 | votes=6234；license=Proprietary；variance=18.27 |
| 29 | Claude Sonnet 5.5 (xHigh) | anthropic | 1512.3 | votes=1361；license=Proprietary；variance=70.67 |
| 30 | GPT-5.5 (High) | openai | 1511.4 | votes=7191；license=Proprietary；variance=16.02 |
| … | *（本榜共 371 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·风格控制·去并列(Exclude Ties)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=exclude_ties, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 421 个模型，本表取 rank 最小的 421 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1550.0 | votes=3309；license=Proprietary；variance=43.57 |
| 2 | Gemini 4 Argon (High) | google | 1546.8 | votes=15792；license=Proprietary；variance=13.62 |
| 3 | Muse Wonder (Max) | meta | 1533.4 | votes=9426；license=Proprietary；variance=18.34 |
| 4 | Claude Opus 5.5 (High) | anthropic | 1525.8 | votes=11852；license=Proprietary；variance=16.58 |
| 5 | Claude Fable 5 (High) | anthropic | 1523.2 | votes=34368；license=Proprietary；variance=7.61 |
| 6 | Claude Opus 4.6 (High) | anthropic | 1521.7 | votes=64350；license=Proprietary；variance=5.00 |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1519.8 | votes=15331；license=Proprietary；variance=13.28 |
| 8 | Claude Opus 4.7 (High) | anthropic | 1518.7 | votes=49021；license=Proprietary；variance=6.43 |
| 9 | Claude Opus 4.6 | anthropic | 1515.1 | votes=67755；license=Proprietary；variance=4.83 |
| 10 | Gemini 3.8 Flash (High) | google | 1514.1 | votes=46958；license=Proprietary；variance=8.11 |
| 11 | Muse Spark 1.3 (Max) | meta | 1514.0 | votes=19905；license=Proprietary；variance=11.37 |
| 12 | Muse Spark 1.2 (xHigh) | meta | 1508.8 | votes=11671；license=Proprietary；variance=15.14 |
| 13 | Claude Opus 4.7 | anthropic | 1508.3 | votes=50024；license=Proprietary；variance=6.31 |
| 14 | Muse Spark 1.1 | meta | 1506.2 | votes=33924；license=Proprietary；variance=7.78 |
| 15 | Gemini 4 Hydrogen (High) | google | 1504.6 | votes=3564；license=Proprietary；variance=38.91 |
| 16 | Claude Opus 5 (High) | anthropic | 1503.9 | votes=55783；license=Proprietary；variance=6.09 |
| 17 | Gemini 3.7 Flash (High) | google | 1503.8 | votes=24973；license=Proprietary；variance=9.79 |
| 18 | Claude Opus 5 (Max) | anthropic | 1502.9 | votes=26988；license=Proprietary；variance=9.73 |
| 19 | Muse Spark | meta | 1502.2 | votes=10611；license=Proprietary；variance=14.80 |
| 20 | Gemini 3.1 Pro Preview | google | 1501.3 | votes=99520；license=Proprietary；variance=4.02 |
| 21 | Gemini 3 Pro | google | 1501.1 | votes=30033；license=Proprietary；variance=7.63 |
| 22 | Kimi K3 (Max) | moonshot | 1501.1 | votes=30702；license=Kimi K3 license；variance=7.92 |
| 23 | GPT-5.6 Sol (xHigh) | openai | 1500.4 | votes=33159；license=Proprietary；variance=7.84 |
| 24 | Kimi K3.1 Pro (Max) | moonshot | 1498.9 | votes=2974；license=Kimi K3.1 Pro License；variance=46.58 |
| 25 | Qwen3.8-Max | alibaba | 1497.8 | votes=27423；license=Proprietary；variance=8.98 |
| 26 | Gemini 3.6 Flash (High) | google | 1494.8 | votes=26449；license=Proprietary；variance=8.99 |
| 27 | GPT-6.1 Sol (Max) | openai | 1494.4 | votes=9949；license=Proprietary；variance=17.94 |
| 28 | Claude Opus 4.8 (High) | anthropic | 1494.1 | votes=47496；license=Proprietary；variance=6.67 |
| 29 | GPT-5.5 (High) | openai | 1491.8 | votes=51951；license=Proprietary；variance=6.09 |
| 30 | GLM-5.3 (Max) | zai | 1491.3 | votes=23528；license=MIT；variance=9.79 |
| … | *（本榜共 421 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·风格控制·非英语(Non-English)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=non_english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 421 个模型，本表取 rank 最小的 421 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1517.7 | votes=2778；license=Proprietary；variance=36.36 |
| 2 | Gemini 4 Argon (High) | google | 1512.4 | votes=12954；license=Proprietary；variance=10.81 |
| 3 | Muse Wonder (Max) | meta | 1497.7 | votes=7890；license=Proprietary；variance=14.93 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1494.4 | votes=12494；license=Proprietary；variance=10.66 |
| 5 | Claude Opus 5.5 (High) | anthropic | 1494.1 | votes=9994；license=Proprietary；variance=13.06 |
| 6 | Claude Fable 5 (High) | anthropic | 1492.7 | votes=26256；license=Proprietary；variance=6.24 |
| 7 | Claude Opus 4.7 (High) | anthropic | 1489.7 | votes=34482；license=Proprietary；variance=5.60 |
| 8 | Claude Opus 4.6 (High) | anthropic | 1488.0 | votes=47575；license=Proprietary；variance=4.08 |
| 9 | Muse Spark 1.2 (xHigh) | meta | 1486.9 | votes=9574；license=Proprietary；variance=12.98 |
| 10 | Gemini 3.8 Flash (High) | google | 1486.7 | votes=38716；license=Proprietary；variance=6.43 |
| 11 | Muse Spark 1.3 (Max) | meta | 1485.6 | votes=16523；license=Proprietary；variance=8.91 |
| 12 | Gemini 3.7 Flash (High) | google | 1484.8 | votes=20098；license=Proprietary；variance=8.02 |
| 13 | Muse Spark 1.1 | meta | 1483.7 | votes=27130；license=Proprietary；variance=6.26 |
| 14 | Claude Opus 4.6 | anthropic | 1483.3 | votes=49765；license=Proprietary；variance=3.96 |
| 15 | Claude Opus 4.7 | anthropic | 1482.8 | votes=35210；license=Proprietary；variance=5.63 |
| 16 | Gemini 4 Hydrogen (High) | google | 1480.0 | votes=3111；license=Proprietary；variance=31.49 |
| 17 | Claude Opus 5 (Max) | anthropic | 1479.9 | votes=21452；license=Proprietary；variance=7.93 |
| 18 | Claude Opus 5 (High) | anthropic | 1479.4 | votes=43941；license=Proprietary；variance=5.23 |
| 19 | Gemini 3.1 Pro Preview | google | 1478.6 | votes=74537；license=Proprietary；variance=3.33 |
| 20 | Gemini 3 Pro | google | 1477.6 | votes=24969；license=Proprietary；variance=5.88 |
| 21 | Muse Spark | meta | 1477.5 | votes=7386；license=Proprietary；variance=14.36 |
| 22 | Kimi K3 (Max) | moonshot | 1476.9 | votes=26018；license=Kimi K3 license；variance=6.31 |
| 23 | GPT-5.6 Sol (xHigh) | openai | 1474.8 | votes=26433；license=Proprietary；variance=6.54 |
| 24 | GPT-5.5 (High) | openai | 1473.2 | votes=37236；license=Proprietary；variance=5.35 |
| 25 | Qwen3.8-Max | alibaba | 1473.1 | votes=23224；license=Proprietary；variance=7.04 |
| 26 | Kimi K3.1 Pro (Max) | moonshot | 1473.0 | votes=2738；license=Kimi K3.1 Pro License；variance=36.15 |
| 27 | Gemini 3.6 Flash (High) | google | 1472.1 | votes=20461；license=Proprietary；variance=7.53 |
| 28 | Gemini 3.5 Flash (High) | google | 1470.1 | votes=27371；license=Proprietary；variance=5.86 |
| 29 | GPT-5.5 Instant | openai | 1470.0 | votes=14061；license=Proprietary；variance=10.14 |
| 30 | Claude Opus 4.8 (High) | anthropic | 1469.8 | votes=35450；license=Proprietary；variance=5.63 |
| … | *（本榜共 421 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·风格控制·法语(French)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=french, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 301 个模型，本表取 rank 最小的 301 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1550.4 | votes=782；license=Proprietary；variance=142.59 |
| 2 | Claude Fable 5 (High) | anthropic | 1527.6 | votes=1572；license=Proprietary；variance=71.51 |
| 3 | Muse Wonder (Max) | meta | 1526.2 | votes=500；license=Proprietary；variance=203.94 |
| 4 | Muse Spark 1.2 (xHigh) | meta | 1520.9 | votes=528；license=Proprietary；variance=196.19 |
| 5 | Muse Spark 1.3 (Max) | meta | 1518.4 | votes=903；license=Proprietary；variance=116.98 |
| 6 | Claude Opus 4.7 (High) | anthropic | 1517.0 | votes=2270；license=Proprietary；variance=52.91 |
| 7 | Muse Spark | meta | 1517.0 | votes=474；license=Proprietary；variance=209.52 |
| 8 | Muse Spark 1.1 | meta | 1513.3 | votes=1569；license=Proprietary；variance=71.37 |
| 9 | GLM-5.3 (Max) | zai | 1512.6 | votes=1094；license=MIT；variance=96.58 |
| 10 | Gemini 3.6 Flash (High) | google | 1512.3 | votes=1138；license=Proprietary；variance=91.70 |
| 11 | Claude Opus 4.7 | anthropic | 1510.5 | votes=2346；license=Proprietary；variance=51.91 |
| 12 | Claude Opus 4.6 (High) | anthropic | 1509.3 | votes=2779；license=Proprietary；variance=44.94 |
| 13 | GPT-5.6 Sol (xHigh) | openai | 1509.2 | votes=1481；license=Proprietary；variance=75.42 |
| 14 | Claude Opus 5 (High) | anthropic | 1507.4 | votes=2349；license=Proprietary；variance=53.32 |
| 15 | Claude Opus 4.8 (High) | anthropic | 1507.2 | votes=2165；license=Proprietary；variance=52.99 |
| 16 | Qwen3.8-Max | alibaba | 1506.2 | votes=1327；license=Proprietary；variance=80.60 |
| 17 | Gemini 3 Pro | google | 1505.9 | votes=959；license=Proprietary；variance=100.50 |
| 18 | Claude Opus 4.8 | anthropic | 1505.8 | votes=2197；license=Proprietary；variance=53.24 |
| 19 | Claude Fable 5.1 (Max) | anthropic | 1504.4 | votes=712；license=Proprietary；variance=150.00 |
| 20 | Grok 4.20 Beta (Reasoning, 0309) | xai | 1503.0 | votes=2197；license=Proprietary；variance=53.38 |
| 21 | Gemini 3.1 Pro Preview | google | 1501.4 | votes=4402；license=Proprietary；variance=31.24 |
| 22 | Gemini 4 Hydrogen (High) | google | 1501.3 | votes=181；license=Proprietary；variance=549.69 |
| 23 | Kimi K3 (Max) | moonshot | 1501.1 | votes=1587；license=Kimi K3 license；variance=70.60 |
| 24 | GPT-5.4 (High) | openai | 1500.5 | votes=2373；license=Proprietary；variance=51.49 |
| 25 | Gemini 3.7 Flash (High) | google | 1500.1 | votes=1054；license=Proprietary；variance=100.91 |
| 26 | Gemini 3.8 Flash (High) | google | 1500.0 | votes=2194；license=Proprietary；variance=57.05 |
| 27 | Claude Sonnet 5.5 (xHigh) | anthropic | 1499.9 | votes=532；license=Proprietary；variance=182.25 |
| 28 | GPT-5.5 | openai | 1499.3 | votes=2490；license=Proprietary；variance=49.46 |
| 29 | GLM-5.3-Flash | zai | 1498.9 | votes=1914；license=MIT；variance=61.31 |
| 30 | Claude Opus 5.5 (High) | anthropic | 1497.2 | votes=564；license=Proprietary；variance=172.16 |
| … | *（本榜共 301 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·风格控制·德语(German)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=german, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 320 个模型，本表取 rank 最小的 320 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1572.5 | votes=297；license=Proprietary；variance=366.64 |
| 2 | Gemini 3 Pro | google | 1521.4 | votes=810；license=Proprietary；variance=125.56 |
| 3 | Muse Spark 1.3 (Max) | meta | 1512.7 | votes=396；license=Proprietary；variance=230.18 |
| 4 | Muse Spark | meta | 1512.3 | votes=237；license=Proprietary；variance=409.75 |
| 5 | Gemini 3.7 Flash (High) | google | 1510.3 | votes=505；license=Proprietary；variance=192.42 |
| 6 | Claude Opus 5.5 (High) | anthropic | 1510.2 | votes=239；license=Proprietary；variance=394.80 |
| 7 | GLM-5.3 (Max) | zai | 1510.1 | votes=482；license=MIT；variance=188.93 |
| 8 | Claude Opus 4.6 (High) | anthropic | 1506.8 | votes=1362；license=Proprietary；variance=74.00 |
| 9 | Claude Opus 4.7 (High) | anthropic | 1505.5 | votes=1023；license=Proprietary；variance=91.45 |
| 10 | GPT-5.6 Sol (xHigh) | openai | 1503.2 | votes=700；license=Proprietary；variance=135.81 |
| 11 | Claude Opus 5 (Max) | anthropic | 1501.2 | votes=632；license=Proprietary；variance=159.54 |
| 12 | GPT-6 Astra (Max) | openai | 1499.8 | votes=287；license=Proprietary；variance=323.13 |
| 13 | Gemini 3 Flash | google | 1499.0 | votes=571；license=Proprietary；variance=166.17 |
| 14 | Kimi K3 (Max) | moonshot | 1498.1 | votes=791；license=Kimi K3 license；variance=125.57 |
| 15 | Muse Spark 1.2 (xHigh) | meta | 1497.4 | votes=232；license=Proprietary；variance=393.53 |
| 16 | Claude Fable 5 (High) | anthropic | 1497.2 | votes=724；license=Proprietary；variance=134.03 |
| 17 | Gemini 3.8 Flash (High) | google | 1497.0 | votes=956；license=Proprietary；variance=106.60 |
| 18 | Claude Opus 4.7 | anthropic | 1496.8 | votes=1041；license=Proprietary；variance=95.71 |
| 19 | Gemini 3.1 Pro Preview | google | 1494.7 | votes=2230；license=Proprietary；variance=51.67 |
| 20 | Claude Opus 4.6 | anthropic | 1493.5 | votes=1418；license=Proprietary；variance=73.49 |
| 21 | Claude Fable 5.1 (Max) | anthropic | 1493.2 | votes=367；license=Proprietary；variance=247.30 |
| 22 | GPT-5.5 | openai | 1491.0 | votes=1101；license=Proprietary；variance=95.47 |
| 23 | Claude Opus 4.8 (High) | anthropic | 1489.4 | votes=1076；license=Proprietary；variance=90.92 |
| 24 | Grok 4.20 Beta 1 | xai | 1489.0 | votes=443；license=Proprietary；variance=196.54 |
| 25 | Gemini 3.5 Flash (Medium) | google | 1488.7 | votes=749；license=Proprietary；variance=133.50 |
| 26 | Claude Opus 5 (High) | anthropic | 1487.8 | votes=1181；license=Proprietary；variance=91.36 |
| 27 | Gemini 3.6 Flash (High) | google | 1485.6 | votes=583；license=Proprietary；variance=158.83 |
| 28 | GPT-6.1 Sol (Max) | openai | 1484.3 | votes=217；license=Proprietary；variance=414.69 |
| 29 | Gemini 3.5 Flash (High) | google | 1483.9 | votes=764；license=Proprietary；variance=128.74 |
| 30 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1482.8 | votes=245；license=MIT；variance=340.97 |
| … | *（本榜共 320 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·风格控制·日语(Japanese)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=japanese, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 288 个模型，本表取 rank 最小的 288 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.1 (Max) | anthropic | 1552.5 | votes=365；license=Proprietary；variance=304.59 |
| 2 | Muse Wonder (Max) | meta | 1531.3 | votes=212；license=Proprietary；variance=462.60 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1524.4 | votes=259；license=Proprietary；variance=383.16 |
| 4 | Gemini 4 Argon (High) | google | 1521.4 | votes=303；license=Proprietary；variance=362.41 |
| 5 | Gemini 3.7 Flash (High) | google | 1516.6 | votes=552；license=Proprietary；variance=195.85 |
| 6 | Claude Fable 5 (High) | anthropic | 1515.8 | votes=675；license=Proprietary；variance=156.11 |
| 7 | Gemini 3.8 Flash (High) | google | 1509.5 | votes=1043；license=Proprietary；variance=118.61 |
| 8 | Kimi K3 (Max) | moonshot | 1507.7 | votes=769；license=Kimi K3 license；variance=141.85 |
| 9 | Claude Opus 5 (Max) | anthropic | 1507.5 | votes=635；license=Proprietary；variance=175.87 |
| 10 | GPT-5.5 (High) | openai | 1506.0 | votes=896；license=Proprietary；variance=121.75 |
| 11 | Claude Opus 5 (High) | anthropic | 1505.8 | votes=1227；license=Proprietary；variance=105.13 |
| 12 | Gemini 3 Pro | google | 1502.6 | votes=473；license=Proprietary；variance=229.13 |
| 13 | Claude Opus 4.6 (High) | anthropic | 1498.8 | votes=977；license=Proprietary；variance=111.64 |
| 14 | GPT-5.6 Sol (xHigh) | openai | 1495.0 | votes=716；license=Proprietary；variance=150.25 |
| 15 | Gemini 3.1 Pro Preview | google | 1494.7 | votes=1650；license=Proprietary；variance=73.46 |
| 16 | Muse Spark 1.2 (xHigh) | meta | 1492.0 | votes=249；license=Proprietary；variance=397.57 |
| 17 | Muse Spark 1.3 (Max) | meta | 1491.2 | votes=425；license=Proprietary；variance=253.37 |
| 18 | Gemini 3 Flash | google | 1489.3 | votes=336；license=Proprietary；variance=301.06 |
| 19 | Claude Opus 4.7 (High) | anthropic | 1486.1 | votes=709；license=Proprietary；variance=151.43 |
| 20 | Qwen3.5-Max-Preview | alibaba | 1482.2 | votes=205；license=Proprietary；variance=516.91 |
| 21 | Gemini 3.5 Flash (High) | google | 1481.8 | votes=691；license=Proprietary；variance=151.83 |
| 22 | GLM-5.3 (Max) | zai | 1479.7 | votes=536；license=MIT；variance=191.83 |
| 23 | Claude Opus 4.6 | anthropic | 1478.7 | votes=1030；license=Proprietary；variance=107.52 |
| 24 | Grok 4.20 Beta 1 | xai | 1477.7 | votes=225；license=Proprietary；variance=418.43 |
| 25 | GPT-5.5 | openai | 1477.5 | votes=791；license=Proprietary；variance=139.41 |
| 26 | Gemini 3.6 Flash (High) | google | 1477.1 | votes=619；license=Proprietary；variance=169.62 |
| 27 | GPT-5.4 (High) | openai | 1475.8 | votes=674；license=Proprietary；variance=157.77 |
| 28 | Claude Opus 4.7 | anthropic | 1472.0 | votes=809；license=Proprietary；variance=133.53 |
| 29 | Muse Spark 1.1 | meta | 1468.4 | votes=795；license=Proprietary；variance=138.10 |
| 30 | Qwen3.8-Max | alibaba | 1466.3 | votes=628；license=Proprietary；variance=175.54 |
| … | *（本榜共 288 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·风格控制·韩语(Korean)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=korean, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 289 个模型，本表取 rank 最小的 289 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5.5 (High) | anthropic | 1491.5 | votes=235；license=Proprietary；variance=409.29 |
| 2 | Claude Fable 5 (High) | anthropic | 1490.1 | votes=811；license=Proprietary；variance=131.35 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1487.6 | votes=280；license=Proprietary；variance=337.51 |
| 4 | Gemini 4 Argon (High) | google | 1483.2 | votes=269；license=Proprietary；variance=367.45 |
| 5 | Muse Wonder (Max) | meta | 1482.8 | votes=179；license=Proprietary；variance=534.07 |
| 6 | Claude Opus 5 (High) | anthropic | 1481.5 | votes=1286；license=Proprietary；variance=87.01 |
| 7 | Claude Opus 5 (Max) | anthropic | 1481.3 | votes=650；license=Proprietary；variance=145.72 |
| 8 | Muse Spark 1.3 (Max) | meta | 1480.0 | votes=425；license=Proprietary；variance=229.44 |
| 9 | Gemini 3.7 Flash (High) | google | 1476.6 | votes=572；license=Proprietary；variance=181.02 |
| 10 | Muse Spark | meta | 1475.6 | votes=251；license=Proprietary；variance=396.23 |
| 11 | Muse Spark 1.1 | meta | 1472.3 | votes=781；license=Proprietary；variance=123.20 |
| 12 | Claude Opus 4.7 | anthropic | 1471.0 | votes=1099；license=Proprietary；variance=92.91 |
| 13 | GPT-6.1 Sol (Max) | openai | 1467.5 | votes=226；license=Proprietary；variance=414.48 |
| 14 | GPT-5.6 Sol (xHigh) | openai | 1463.1 | votes=779；license=Proprietary；variance=126.98 |
| 15 | Muse Spark 1.2 (xHigh) | meta | 1460.7 | votes=274；license=Proprietary；variance=317.90 |
| 16 | Claude Opus 4.7 (High) | anthropic | 1460.3 | votes=1035；license=Proprietary；variance=97.72 |
| 17 | Claude Opus 4.6 | anthropic | 1459.3 | votes=1530；license=Proprietary；variance=72.35 |
| 18 | Gemini 3.8 Flash (High) | google | 1458.4 | votes=980；license=Proprietary；variance=115.91 |
| 19 | Kimi K3 (Max) | moonshot | 1456.8 | votes=750；license=Kimi K3 license；variance=124.28 |
| 20 | Gemini 3.1 Pro Preview | google | 1455.7 | votes=2267；license=Proprietary；variance=52.12 |
| 21 | GPT-5.5 Instant | openai | 1452.3 | votes=431；license=Proprietary；variance=230.35 |
| 22 | Qwen3.8-Max | alibaba | 1449.4 | votes=645；license=Proprietary；variance=149.39 |
| 23 | Claude Opus 4.5 (20251101) | anthropic | 1448.3 | votes=1167；license=Proprietary；variance=86.17 |
| 24 | Gemini 3 Pro | google | 1447.8 | votes=717；license=Proprietary；variance=136.48 |
| 25 | Gemini 3 Flash | google | 1447.8 | votes=578；license=Proprietary；variance=166.07 |
| 26 | Claude Opus 4.6 (High) | anthropic | 1446.6 | votes=1373；license=Proprietary；variance=78.65 |
| 27 | Gemini 3.5 Flash (Medium) | google | 1446.3 | votes=788；license=Proprietary；variance=121.12 |
| 28 | GPT-6 Astra (Max) | openai | 1446.2 | votes=270；license=Proprietary；variance=361.12 |
| 29 | Grok 4.20 Beta 1 | xai | 1445.6 | votes=468；license=Proprietary；variance=205.92 |
| 30 | GLM-5.3 (Max) | zai | 1443.2 | votes=480；license=MIT；variance=188.86 |
| … | *（本榜共 289 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·风格控制·波兰语(Polish)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=polish, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 243 个模型，本表取 rank 最小的 243 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Muse Wonder (Max) | meta | 1546.4 | votes=201；license=Proprietary；variance=452.36 |
| 2 | Claude Fable 5.1 (Max) | anthropic | 1525.0 | votes=317；license=Proprietary；variance=276.07 |
| 3 | Gemini 4 Argon (High) | google | 1524.8 | votes=313；license=Proprietary；variance=329.13 |
| 4 | Muse Spark 1.2 (xHigh) | meta | 1522.4 | votes=216；license=Proprietary；variance=409.24 |
| 5 | Muse Spark 1.1 | meta | 1514.4 | votes=730；license=Proprietary；variance=132.00 |
| 6 | Claude Fable 5 (High) | anthropic | 1508.9 | votes=694；license=Proprietary；variance=126.87 |
| 7 | Gemini 3 Pro | google | 1505.4 | votes=1352；license=Proprietary；variance=71.96 |
| 8 | Gemini 3.8 Flash (High) | google | 1504.7 | votes=945；license=Proprietary；variance=103.12 |
| 9 | Gemini 3.5 Flash (High) | google | 1504.6 | votes=808；license=Proprietary；variance=119.63 |
| 10 | Claude Opus 5.5 (High) | anthropic | 1504.4 | votes=203；license=Proprietary；variance=403.28 |
| 11 | Gemini 3.7 Flash (High) | google | 1504.0 | votes=542；license=Proprietary；variance=174.29 |
| 12 | Claude Opus 4.7 | anthropic | 1503.4 | votes=1110；license=Proprietary；variance=83.65 |
| 13 | Claude Opus 5 (High) | anthropic | 1501.6 | votes=1135；license=Proprietary；variance=88.09 |
| 14 | Claude Opus 4.6 (High) | anthropic | 1501.0 | votes=1618；license=Proprietary；variance=58.42 |
| 15 | GPT-5.6 Sol (xHigh) | openai | 1500.9 | votes=687；license=Proprietary；variance=134.60 |
| 16 | Claude Opus 5 (Max) | anthropic | 1500.8 | votes=574；license=Proprietary；variance=157.55 |
| 17 | Muse Spark 1.3 (Max) | meta | 1499.6 | votes=389；license=Proprietary；variance=245.64 |
| 18 | Claude Sonnet 5.5 (xHigh) | anthropic | 1496.9 | votes=219；license=Proprietary；variance=385.28 |
| 19 | Gemini 3 Flash | google | 1496.7 | votes=973；license=Proprietary；variance=95.59 |
| 20 | Gemini 3.1 Pro Preview | google | 1496.3 | votes=2531；license=Proprietary；variance=38.89 |
| 21 | Gemini 3.5 Flash (Medium) | google | 1496.2 | votes=688；license=Proprietary；variance=133.67 |
| 22 | Claude Opus 4.6 | anthropic | 1494.0 | votes=1649；license=Proprietary；variance=61.06 |
| 23 | GPT-6.1 Sol (Max) | openai | 1492.9 | votes=206；license=Proprietary；variance=464.29 |
| 24 | Claude Opus 4.7 (High) | anthropic | 1490.8 | votes=1189；license=Proprietary；variance=77.48 |
| 25 | Kimi K3 (Max) | moonshot | 1488.9 | votes=695；license=Kimi K3 license；variance=127.38 |
| 26 | Claude Opus 4.8 (High) | anthropic | 1488.1 | votes=1068；license=Proprietary；variance=86.98 |
| 27 | Dola Seed 2.0 Pro | bytedance | 1487.8 | votes=1641；license=Proprietary；variance=64.35 |
| 28 | ERNIE-5.0-Preview (1203) | baidu | 1487.8 | votes=353；license=Proprietary；variance=235.73 |
| 29 | Grok 4.1 (Thinking) | xai | 1486.4 | votes=1936；license=Proprietary；variance=50.69 |
| 30 | Muse Spark | meta | 1485.8 | votes=315；license=Proprietary；variance=284.49 |
| … | *（本榜共 243 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·风格控制·俄语(Russian)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=russian, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 385 个模型，本表取 rank 最小的 385 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1547.5 | votes=635；license=Proprietary；variance=151.83 |
| 2 | Gemini 4 Argon (High) | google | 1532.3 | votes=3015；license=Proprietary；variance=36.01 |
| 3 | Muse Wonder (Max) | meta | 1523.0 | votes=1864；license=Proprietary；variance=53.87 |
| 4 | Gemini 3.8 Flash (High) | google | 1515.9 | votes=8741；license=Proprietary；variance=15.00 |
| 5 | Gemini 3.7 Flash (High) | google | 1515.6 | votes=4336；license=Proprietary；variance=24.83 |
| 6 | Claude Fable 5 (High) | anthropic | 1513.9 | votes=5282；license=Proprietary；variance=19.94 |
| 7 | Claude Opus 5.5 (High) | anthropic | 1513.6 | votes=2294；license=Proprietary；variance=45.43 |
| 8 | Claude Fable 5.1 (Max) | anthropic | 1506.8 | votes=2829；license=Proprietary；variance=37.38 |
| 9 | Claude Opus 4.7 (High) | anthropic | 1505.5 | votes=6783；license=Proprietary；variance=16.80 |
| 10 | Claude Opus 4.6 (High) | anthropic | 1504.6 | votes=9866；license=Proprietary；variance=11.84 |
| 11 | Claude Opus 4.6 | anthropic | 1503.7 | votes=10260；license=Proprietary；variance=11.47 |
| 12 | Gemini 3.1 Pro Preview | google | 1501.4 | votes=15283；license=Proprietary；variance=8.74 |
| 13 | Gemini 3 Pro | google | 1499.5 | votes=5046；license=Proprietary；variance=19.30 |
| 14 | GPT-5.6 Sol (xHigh) | openai | 1497.9 | votes=5310；license=Proprietary；variance=20.29 |
| 15 | Muse Spark 1.3 (Max) | meta | 1497.7 | votes=3847；license=Proprietary；variance=27.33 |
| 16 | Muse Spark 1.2 (xHigh) | meta | 1497.1 | votes=2151；license=Proprietary；variance=48.12 |
| 17 | Claude Opus 5 (High) | anthropic | 1496.5 | votes=9164；license=Proprietary；variance=14.23 |
| 18 | Claude Opus 4.8 (High) | anthropic | 1495.7 | votes=7014；license=Proprietary；variance=15.53 |
| 19 | Muse Spark 1.1 | meta | 1494.6 | votes=5418；license=Proprietary；variance=19.36 |
| 20 | Claude Opus 4.7 | anthropic | 1494.0 | votes=6935；license=Proprietary；variance=16.84 |
| 21 | Kimi K3 (Max) | moonshot | 1493.5 | votes=5559；license=Kimi K3 license；variance=19.40 |
| 22 | Claude Opus 5 (Max) | anthropic | 1492.3 | votes=4444；license=Proprietary；variance=24.38 |
| 23 | Gemini 3.6 Flash (High) | google | 1492.0 | votes=4076；license=Proprietary；variance=25.11 |
| 24 | Gemini 3.5 Flash (Medium) | google | 1491.9 | votes=5297；license=Proprietary；variance=20.01 |
| 25 | Gemini 3.5 Flash (High) | google | 1491.3 | votes=5373；license=Proprietary；variance=19.40 |
| 26 | Qwen3.8-Max | alibaba | 1490.6 | votes=5202；license=Proprietary；variance=20.59 |
| 27 | GPT-5.4 (High) | openai | 1487.3 | votes=7129；license=Proprietary；variance=16.13 |
| 28 | Claude Opus 4.8 | anthropic | 1486.5 | votes=6984；license=Proprietary；variance=15.66 |
| 29 | Gemini 3 Flash | google | 1486.1 | votes=4137；license=Proprietary；variance=22.46 |
| 30 | GPT-6.1 Sol (Max) | openai | 1484.8 | votes=2026；license=Proprietary；variance=50.32 |
| … | *（本榜共 385 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·风格控制·西班牙语(Spanish)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=spanish, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 304 个模型，本表取 rank 最小的 304 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Kimi K3.1 Pro (Max) | moonshot | 1522.6 | votes=202；license=Kimi K3.1 Pro License；variance=466.19 |
| 2 | Gemini 4 Argon (High) | google | 1498.7 | votes=824；license=Proprietary；variance=122.36 |
| 3 | Claude Opus 4.7 (High) | anthropic | 1498.5 | votes=2032；license=Proprietary；variance=54.12 |
| 4 | Claude Opus 4.6 | anthropic | 1495.8 | votes=2978；license=Proprietary；variance=38.25 |
| 5 | Claude Fable 5 (High) | anthropic | 1495.4 | votes=1450；license=Proprietary；variance=69.46 |
| 6 | Muse Spark 1.2 (xHigh) | meta | 1494.6 | votes=526；license=Proprietary；variance=176.49 |
| 7 | Claude Opus 5.5 (High) | anthropic | 1494.0 | votes=544；license=Proprietary；variance=182.41 |
| 8 | Claude Opus 4.6 (High) | anthropic | 1493.0 | votes=2887；license=Proprietary；variance=39.08 |
| 9 | Muse Spark 1.3 (Max) | meta | 1490.9 | votes=921；license=Proprietary；variance=110.85 |
| 10 | Claude Opus 5 (Max) | anthropic | 1490.2 | votes=1083；license=Proprietary；variance=94.35 |
| 11 | Claude Fable 5.1 (Max) | anthropic | 1489.3 | votes=694；license=Proprietary；variance=131.55 |
| 12 | Kimi K3 (Max) | moonshot | 1485.6 | votes=1313；license=Kimi K3 license；variance=75.53 |
| 13 | GPT-5.5 Instant | openai | 1485.0 | votes=793；license=Proprietary；variance=128.28 |
| 14 | GLM-5.2 (Max) | zai | 1483.7 | votes=1663；license=MIT；variance=60.98 |
| 15 | Muse Wonder (Max) | meta | 1482.6 | votes=485；license=Proprietary；variance=192.74 |
| 16 | Gemini 3.1 Pro Preview | google | 1482.1 | votes=4261；license=Proprietary；variance=28.17 |
| 17 | Claude Opus 4.8 (High) | anthropic | 1482.0 | votes=1847；license=Proprietary；variance=56.39 |
| 18 | Qwen3.8-Max | alibaba | 1479.7 | votes=1240；license=Proprietary；variance=82.47 |
| 19 | Gemini 3.7 Flash (High) | google | 1479.6 | votes=1073；license=Proprietary；variance=93.92 |
| 20 | Gemini 3.8 Flash (High) | google | 1479.1 | votes=2249；license=Proprietary；variance=51.24 |
| 21 | Gemini 3 Flash | google | 1477.9 | votes=996；license=Proprietary；variance=91.66 |
| 22 | Claude Opus 5 (High) | anthropic | 1477.5 | votes=2262；license=Proprietary；variance=50.36 |
| 23 | Muse Spark | meta | 1477.1 | votes=504；license=Proprietary；variance=187.59 |
| 24 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1477.0 | votes=1134；license=Proprietary；variance=81.14 |
| 25 | GLM-5.3-Flash | zai | 1475.1 | votes=1909；license=MIT；variance=57.98 |
| 26 | Gemini 4 Hydrogen (High) | google | 1474.2 | votes=193；license=Proprietary；variance=492.83 |
| 27 | Muse Spark 1.1 | meta | 1474.1 | votes=1448；license=Proprietary；variance=69.61 |
| 28 | Gemini 3.5 Flash (High) | google | 1474.1 | votes=1408；license=Proprietary；variance=72.58 |
| 29 | Gemini 3.6 Flash (High) | google | 1473.9 | votes=938；license=Proprietary；variance=105.75 |
| 30 | Claude Opus 4.7 | anthropic | 1473.9 | votes=2080；license=Proprietary；variance=50.17 |
| … | *（本榜共 304 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·风格控制·行业·商业/管理/金融运营

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=industry_business_and_management_and_financial_operations, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 414 个模型，本表取 rank 最小的 414 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1515.4 | votes=3514；license=Proprietary；variance=31.10 |
| 2 | Gemini 4 Carbon (High) | google | 1513.0 | votes=715；license=Proprietary；variance=131.44 |
| 3 | Claude Opus 4.7 (High) | anthropic | 1508.5 | votes=12884；license=Proprietary；variance=10.94 |
| 4 | Muse Wonder (Max) | meta | 1506.1 | votes=2172；license=Proprietary；variance=46.01 |
| 5 | Kimi K3.1 Pro (Max) | moonshot | 1504.0 | votes=608；license=Kimi K3.1 Pro License；variance=153.93 |
| 6 | Muse Spark 1.2 (xHigh) | meta | 1501.9 | votes=2758；license=Proprietary；variance=37.37 |
| 7 | Claude Fable 5 (High) | anthropic | 1500.9 | votes=8958；license=Proprietary；variance=12.98 |
| 8 | Claude Opus 4.6 | anthropic | 1499.6 | votes=17530；license=Proprietary；variance=8.13 |
| 9 | Claude Opus 4.6 (High) | anthropic | 1499.6 | votes=16471；license=Proprietary；variance=8.53 |
| 10 | Muse Spark 1.3 (Max) | meta | 1496.8 | votes=4783；license=Proprietary；variance=22.29 |
| 11 | Claude Opus 4.7 | anthropic | 1494.7 | votes=13061；license=Proprietary；variance=10.86 |
| 12 | Claude Opus 5.5 (High) | anthropic | 1493.1 | votes=2777；license=Proprietary；variance=39.08 |
| 13 | Muse Spark 1.1 | meta | 1490.4 | votes=8661；license=Proprietary；variance=13.68 |
| 14 | GPT-5.5 (High) | openai | 1490.2 | votes=13538；license=Proprietary；variance=10.46 |
| 15 | Muse Spark | meta | 1489.2 | votes=2837；license=Proprietary；variance=34.99 |
| 16 | Claude Opus 4.8 (High) | anthropic | 1488.6 | votes=12564；license=Proprietary；variance=10.61 |
| 17 | Kimi K3 (Max) | moonshot | 1488.4 | votes=7649；license=Kimi K3 license；variance=14.68 |
| 18 | Claude Fable 5.1 (Max) | anthropic | 1488.0 | votes=3650；license=Proprietary；variance=27.99 |
| 19 | GPT-5.6 Sol (xHigh) | openai | 1487.6 | votes=8060；license=Proprietary；variance=14.70 |
| 20 | Gemini 3.7 Flash (High) | google | 1485.6 | votes=6009；license=Proprietary；variance=18.66 |
| 21 | Claude Opus 5 (High) | anthropic | 1485.5 | votes=13749；license=Proprietary；variance=10.83 |
| 22 | Claude Opus 4.8 | anthropic | 1485.5 | votes=12600；license=Proprietary；variance=10.51 |
| 23 | Gemini 3.8 Flash (High) | google | 1485.2 | votes=11136；license=Proprietary；variance=12.24 |
| 24 | GPT-5.2 Chat (20260210) | openai | 1484.8 | votes=6965；license=Proprietary；variance=15.38 |
| 25 | GPT-5.5 | openai | 1484.6 | votes=13889；license=Proprietary；variance=10.37 |
| 26 | Qwen3.8-Max | alibaba | 1484.6 | votes=6639；license=Proprietary；variance=16.83 |
| 27 | Claude Opus 5 (Max) | anthropic | 1482.9 | votes=6609；license=Proprietary；variance=17.83 |
| 28 | GPT-5.4 (High) | openai | 1481.9 | votes=12980；license=Proprietary；variance=10.87 |
| 29 | Claude Sonnet 4.6 | anthropic | 1480.8 | votes=13885；license=Proprietary；variance=9.85 |
| 30 | GPT-6.1 Sol (Max) | openai | 1480.2 | votes=2182；license=Proprietary；variance=47.65 |
| … | *（本榜共 414 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·风格控制·行业·娱乐/体育/传媒

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=industry_entertainment_and_sports_and_media, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 最小的 419 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1513.6 | votes=5598；license=Proprietary；variance=23.23 |
| 2 | Gemini 4 Carbon (High) | google | 1509.9 | votes=1167；license=Proprietary；variance=90.22 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1496.2 | votes=4279；license=Proprietary；variance=28.47 |
| 4 | Claude Fable 5 (High) | anthropic | 1494.8 | votes=11881；license=Proprietary；variance=11.31 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1490.9 | votes=19138；license=Proprietary；variance=8.22 |
| 6 | Muse Wonder (Max) | meta | 1488.6 | votes=3396；license=Proprietary；variance=33.36 |
| 7 | Gemini 4 Hydrogen (High) | google | 1486.6 | votes=1188；license=Proprietary；variance=85.88 |
| 8 | Kimi K3.1 Pro (Max) | moonshot | 1482.1 | votes=951；license=Kimi K3.1 Pro License；variance=103.78 |
| 9 | Claude Opus 4.7 (High) | anthropic | 1480.9 | votes=14859；license=Proprietary；variance=10.63 |
| 10 | Gemini 3.8 Flash (High) | google | 1480.6 | votes=16755；license=Proprietary；variance=10.34 |
| 11 | Claude Fable 5.1 (Max) | anthropic | 1478.9 | votes=5207；license=Proprietary；variance=22.80 |
| 12 | Claude Opus 4.6 | anthropic | 1475.8 | votes=20014；license=Proprietary；variance=7.73 |
| 13 | Gemini 3.7 Flash (High) | google | 1475.1 | votes=8866；license=Proprietary；variance=15.01 |
| 14 | Claude Opus 4.7 | anthropic | 1472.5 | votes=15256；license=Proprietary；variance=10.19 |
| 15 | GPT-5.6 Sol (xHigh) | openai | 1469.8 | votes=11226；license=Proprietary；variance=12.34 |
| 16 | Gemini 3.1 Pro Preview | google | 1469.4 | votes=30718；license=Proprietary；variance=6.16 |
| 17 | Gemini 3 Pro | google | 1469.3 | votes=7854；license=Proprietary；variance=14.45 |
| 18 | Muse Spark 1.3 (Max) | meta | 1466.0 | votes=7003；license=Proprietary；variance=17.81 |
| 19 | Qwen3.8-Max | alibaba | 1464.1 | votes=9279；license=Proprietary；variance=13.80 |
| 20 | Claude Opus 5 (High) | anthropic | 1463.6 | votes=19604；license=Proprietary；variance=9.46 |
| 21 | Muse Spark | meta | 1463.3 | votes=2593；license=Proprietary；variance=38.22 |
| 22 | Claude Opus 5 (Max) | anthropic | 1462.0 | votes=9565；license=Proprietary；variance=14.16 |
| 23 | Gemini 3.6 Flash (High) | google | 1461.2 | votes=9064；license=Proprietary；variance=13.91 |
| 24 | Claude Opus 4.8 (High) | anthropic | 1460.8 | votes=15896；license=Proprietary；variance=9.59 |
| 25 | Kimi K3 (Max) | moonshot | 1459.2 | votes=10320；license=Kimi K3 license；variance=12.48 |
| 26 | Gemini 3.5 Flash (Medium) | google | 1457.2 | votes=11794；license=Proprietary；variance=11.66 |
| 27 | GPT-6 Astra (Max) | openai | 1455.8 | votes=4759；license=Proprietary；variance=24.32 |
| 28 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1455.7 | votes=6864；license=Proprietary；variance=14.80 |
| 29 | Claude Opus 4.8 | anthropic | 1455.4 | votes=15708；license=Proprietary；variance=9.51 |
| 30 | Gemini 3.5 Flash (High) | google | 1454.8 | votes=11637；license=Proprietary；variance=11.35 |
| … | *（本榜共 419 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·风格控制·行业·法律与政府

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=industry_legal_and_government, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 393 个模型，本表取 rank 最小的 393 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1527.4 | votes=1670；license=Proprietary；variance=65.93 |
| 2 | Gemini 4 Carbon (High) | google | 1525.5 | votes=283；license=Proprietary；variance=353.71 |
| 3 | Muse Wonder (Max) | meta | 1524.5 | votes=1009；license=Proprietary；variance=102.65 |
| 4 | Kimi K3.1 Pro (Max) | moonshot | 1520.3 | votes=274；license=Kimi K3.1 Pro License；variance=354.05 |
| 5 | Muse Spark 1.2 (xHigh) | meta | 1514.1 | votes=1181；license=Proprietary；variance=83.53 |
| 6 | Gemini 4 Hydrogen (High) | google | 1512.1 | votes=371；license=Proprietary；variance=267.48 |
| 7 | Claude Opus 4.7 (High) | anthropic | 1511.5 | votes=5197；license=Proprietary；variance=21.39 |
| 8 | Claude Fable 5 (High) | anthropic | 1511.4 | votes=3771；license=Proprietary；variance=28.27 |
| 9 | Claude Opus 4.6 (High) | anthropic | 1509.4 | votes=6865；license=Proprietary；variance=16.85 |
| 10 | Claude Opus 4.6 | anthropic | 1507.9 | votes=7098；license=Proprietary；variance=16.50 |
| 11 | Claude Opus 5.5 (High) | anthropic | 1506.8 | votes=1271；license=Proprietary；variance=85.57 |
| 12 | Kimi K3 (Max) | moonshot | 1506.2 | votes=3176；license=Kimi K3 license；variance=32.34 |
| 13 | GPT-6.1 Sol (Max) | openai | 1503.9 | votes=1077；license=Proprietary；variance=96.41 |
| 14 | Claude Opus 5 (Max) | anthropic | 1502.7 | votes=3042；license=Proprietary；variance=35.15 |
| 15 | Gemini 3 Pro | google | 1500.9 | votes=3014；license=Proprietary；variance=31.00 |
| 16 | Muse Spark | meta | 1500.4 | votes=1013；license=Proprietary；variance=96.91 |
| 17 | Claude Opus 5 (High) | anthropic | 1499.8 | votes=6210；license=Proprietary；variance=19.74 |
| 18 | Muse Spark 1.3 (Max) | meta | 1499.7 | votes=2205；license=Proprietary；variance=46.50 |
| 19 | Gemini 3.1 Pro Preview | google | 1498.3 | votes=10827；license=Proprietary；variance=11.68 |
| 20 | Claude Opus 4.8 | anthropic | 1498.0 | votes=5419；license=Proprietary；variance=20.36 |
| 21 | GPT-5.6 Sol (xHigh) | openai | 1497.6 | votes=3669；license=Proprietary；variance=28.96 |
| 22 | Muse Spark 1.1 | meta | 1497.0 | votes=3893；license=Proprietary；variance=27.11 |
| 23 | Gemini 3.7 Flash (High) | google | 1496.8 | votes=2755；license=Proprietary；variance=38.30 |
| 24 | GPT-5.5 (High) | openai | 1496.3 | votes=5530；license=Proprietary；variance=20.31 |
| 25 | Claude Fable 5.1 (Max) | anthropic | 1495.9 | votes=1653；license=Proprietary；variance=63.37 |
| 26 | Claude Opus 4.8 (High) | anthropic | 1495.3 | votes=5335；license=Proprietary；variance=20.45 |
| 27 | Claude Opus 4.7 | anthropic | 1495.2 | votes=5353；license=Proprietary；variance=20.75 |
| 28 | Gemini 3.8 Flash (High) | google | 1494.4 | votes=5235；license=Proprietary；variance=23.03 |
| 29 | GLM-5.2 (Max) | zai | 1494.3 | votes=4342；license=MIT；variance=24.45 |
| 30 | Qwen3.8-Max | alibaba | 1494.0 | votes=2702；license=Proprietary；variance=38.68 |
| … | *（本榜共 393 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·风格控制·行业·生命/物理/社会科学

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=industry_life_and_physical_and_social_science, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 最小的 419 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1537.1 | votes=3367；license=Proprietary；variance=33.29 |
| 2 | Claude Opus 4.6 (High) | anthropic | 1526.8 | votes=13959；license=Proprietary；variance=9.41 |
| 3 | Claude Fable 5 (High) | anthropic | 1525.1 | votes=7316；license=Proprietary；variance=15.13 |
| 4 | Claude Opus 4.7 (High) | anthropic | 1525.1 | votes=10879；license=Proprietary；variance=11.99 |
| 5 | Muse Wonder (Max) | meta | 1525.0 | votes=2051；license=Proprietary；variance=48.95 |
| 6 | Claude Fable 5.1 (Max) | anthropic | 1523.2 | votes=3370；license=Proprietary；variance=31.06 |
| 7 | Gemini 4 Carbon (High) | google | 1522.8 | votes=631；license=Proprietary；variance=153.67 |
| 8 | Claude Opus 5.5 (High) | anthropic | 1521.8 | votes=2609；license=Proprietary；variance=42.14 |
| 9 | Claude Opus 4.6 | anthropic | 1518.5 | votes=14773；license=Proprietary；variance=9.05 |
| 10 | Kimi K3 (Max) | moonshot | 1518.5 | votes=6375；license=Kimi K3 license；variance=16.89 |
| 11 | Gemini 3.8 Flash (High) | google | 1517.8 | votes=10270；license=Proprietary；variance=13.05 |
| 12 | Qwen3.8-Max | alibaba | 1515.7 | votes=5605；license=Proprietary；variance=19.32 |
| 13 | Claude Opus 5 (Max) | anthropic | 1515.4 | votes=5917；license=Proprietary；variance=18.90 |
| 14 | Claude Opus 4.7 | anthropic | 1513.4 | votes=11025；license=Proprietary；variance=11.99 |
| 15 | Muse Spark 1.3 (Max) | meta | 1513.2 | votes=4276；license=Proprietary；variance=25.30 |
| 16 | Muse Spark 1.2 (xHigh) | meta | 1513.2 | votes=2423；license=Proprietary；variance=42.44 |
| 17 | Gemini 3.7 Flash (High) | google | 1512.6 | votes=5542；license=Proprietary；variance=19.73 |
| 18 | Claude Opus 5 (High) | anthropic | 1509.8 | votes=12492；license=Proprietary；variance=11.53 |
| 19 | Gemini 3.1 Pro Preview | google | 1509.5 | votes=21946；license=Proprietary；variance=6.81 |
| 20 | GLM-5.3 (Max) | zai | 1508.2 | votes=5254；license=MIT；variance=20.62 |
| 21 | Gemini 4 Hydrogen (High) | google | 1505.4 | votes=699；license=Proprietary；variance=136.20 |
| 22 | Claude Opus 4.8 (High) | anthropic | 1504.1 | votes=10235；license=Proprietary；variance=11.75 |
| 23 | Muse Spark 1.1 | meta | 1502.8 | votes=7576；license=Proprietary；variance=14.77 |
| 24 | GPT-6.1 Sol (Max) | openai | 1500.7 | votes=2256；license=Proprietary；variance=45.82 |
| 25 | Claude Sonnet 4.6 | anthropic | 1499.9 | votes=11481；license=Proprietary；variance=11.05 |
| 26 | Claude Opus 4.8 | anthropic | 1499.6 | votes=10514；license=Proprietary；variance=11.45 |
| 27 | Gemini 3 Pro | google | 1497.6 | votes=6906；license=Proprietary；variance=15.56 |
| 28 | GPT-5.5 (High) | openai | 1497.5 | votes=11410；license=Proprietary；variance=11.29 |
| 29 | GLM-5.2 (Max) | zai | 1497.4 | votes=8953；license=MIT；variance=12.79 |
| 30 | Gemini 3.5 Flash (Medium) | google | 1496.5 | votes=7592；license=Proprietary；variance=14.69 |
| … | *（本榜共 419 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·风格控制·行业·数学

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=industry_mathematical, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 402 个模型，本表取 rank 最小的 402 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1539.4 | votes=1232；license=Proprietary；variance=80.58 |
| 2 | Claude Fable 5.1 (Max) | anthropic | 1533.7 | votes=1126；license=Proprietary；variance=83.98 |
| 3 | Claude Opus 5 (High) | anthropic | 1530.6 | votes=4078；license=Proprietary；variance=28.22 |
| 4 | Claude Opus 4.6 (High) | anthropic | 1524.0 | votes=4333；license=Proprietary；variance=25.04 |
| 5 | Claude Opus 5.5 (High) | anthropic | 1523.4 | votes=869；license=Proprietary；variance=108.30 |
| 6 | Gemini 4 Carbon (High) | google | 1522.9 | votes=237；license=Proprietary；variance=412.72 |
| 7 | Claude Opus 5 (Max) | anthropic | 1521.7 | votes=1976；license=Proprietary；variance=51.37 |
| 8 | GPT-6.1 Sol (Max) | openai | 1520.7 | votes=728；license=Proprietary；variance=121.52 |
| 9 | Gemini 4 Hydrogen (High) | google | 1520.4 | votes=242；license=Proprietary；variance=377.57 |
| 10 | Claude Fable 5 (High) | anthropic | 1519.6 | votes=2589；license=Proprietary；variance=38.46 |
| 11 | Claude Opus 4.7 (High) | anthropic | 1513.8 | votes=3561；license=Proprietary；variance=29.62 |
| 12 | Gemini 3.8 Flash (High) | google | 1511.8 | votes=3697；license=Proprietary；variance=30.50 |
| 13 | Kimi K3 (Max) | moonshot | 1511.3 | votes=2141；license=Kimi K3 license；variance=46.55 |
| 14 | Claude Opus 4.6 | anthropic | 1511.2 | votes=4940；license=Proprietary；variance=22.37 |
| 15 | GPT-5.6 Sol (xHigh) | openai | 1510.6 | votes=2393；license=Proprietary；variance=41.82 |
| 16 | GPT-5.5 (High) | openai | 1504.9 | votes=3885；license=Proprietary；variance=27.09 |
| 17 | MiMo-V2.6-Pro | xiaomi | 1504.7 | votes=224；license=MIT；variance=386.54 |
| 18 | Claude Opus 4.8 (High) | anthropic | 1504.0 | votes=3381；license=Proprietary；variance=29.91 |
| 19 | Claude Sonnet 5.5 (xHigh) | anthropic | 1502.3 | votes=723；license=Proprietary；variance=130.71 |
| 20 | GLM-5.3 (Max) | zai | 1501.8 | votes=1645；license=MIT；variance=58.20 |
| 21 | Muse Spark 1.3 (Max) | meta | 1501.7 | votes=1529；license=Proprietary；variance=61.97 |
| 22 | GPT-5.5 | openai | 1499.3 | votes=3949；license=Proprietary；variance=27.28 |
| 23 | Muse Wonder (Max) | meta | 1499.2 | votes=695；license=Proprietary；variance=130.06 |
| 24 | GPT-6 Astra (Max) | openai | 1498.6 | votes=1025；license=Proprietary；variance=92.51 |
| 25 | GPT-5.4 (High) | openai | 1498.3 | votes=3483；license=Proprietary；variance=29.69 |
| 26 | Muse Spark 1.1 | meta | 1497.2 | votes=2571；license=Proprietary；variance=38.04 |
| 27 | Claude Opus 4.7 | anthropic | 1496.7 | votes=3747；license=Proprietary；variance=28.27 |
| 28 | Gemini 3.7 Flash (High) | google | 1496.2 | votes=2018；license=Proprietary；variance=48.86 |
| 29 | Qwen3.8-Max | alibaba | 1495.4 | votes=2096；license=Proprietary；variance=46.76 |
| 30 | GLM-5.2 (Max) | zai | 1493.3 | votes=2871；license=MIT；variance=34.15 |
| … | *（本榜共 402 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·风格控制·行业·医疗健康

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=industry_medicine_and_healthcare, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 391 个模型，本表取 rank 最小的 391 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1523.0 | votes=1397；license=Proprietary；variance=74.64 |
| 2 | Muse Wonder (Max) | meta | 1522.7 | votes=861；license=Proprietary；variance=112.27 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1522.5 | votes=1531；license=Proprietary；variance=67.95 |
| 4 | Qwen3.8-Max | alibaba | 1520.3 | votes=2389；license=Proprietary；variance=44.59 |
| 5 | Claude Opus 4.7 (High) | anthropic | 1517.3 | votes=4873；license=Proprietary；variance=22.85 |
| 6 | Claude Opus 4.6 (High) | anthropic | 1516.8 | votes=6309；license=Proprietary；variance=18.32 |
| 7 | Gemini 4 Carbon (High) | google | 1515.6 | votes=274；license=Proprietary；variance=365.63 |
| 8 | Kimi K3 (Max) | moonshot | 1515.0 | votes=2759；license=Kimi K3 license；variance=37.41 |
| 9 | Claude Opus 5 (Max) | anthropic | 1513.9 | votes=2686；license=Proprietary；variance=40.07 |
| 10 | Claude Opus 5.5 (High) | anthropic | 1512.7 | votes=1072；license=Proprietary；variance=101.20 |
| 11 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1512.2 | votes=906；license=MIT；variance=110.66 |
| 12 | Claude Opus 4.7 | anthropic | 1511.5 | votes=4919；license=Proprietary；variance=22.84 |
| 13 | Claude Opus 4.6 | anthropic | 1511.1 | votes=6616；license=Proprietary；variance=17.83 |
| 14 | Gemini 3 Pro | google | 1509.3 | votes=2639；license=Proprietary；variance=36.17 |
| 15 | Gemini 3.8 Flash (High) | google | 1507.9 | votes=4407；license=Proprietary；variance=27.70 |
| 16 | Claude Fable 5 (High) | anthropic | 1506.6 | votes=3229；license=Proprietary；variance=32.92 |
| 17 | Gemini 3.7 Flash (High) | google | 1506.4 | votes=2401；license=Proprietary；variance=44.86 |
| 18 | Muse Spark 1.2 (xHigh) | meta | 1506.0 | votes=1044；license=Proprietary；variance=100.11 |
| 19 | Gemini 3.1 Pro Preview | google | 1504.6 | votes=9860；license=Proprietary；variance=12.91 |
| 20 | Claude Opus 5 (High) | anthropic | 1503.7 | votes=5472；license=Proprietary；variance=21.69 |
| 21 | Muse Spark 1.3 (Max) | meta | 1502.5 | votes=1799；license=Proprietary；variance=58.26 |
| 22 | Muse Spark 1.1 | meta | 1501.7 | votes=3337；license=Proprietary；variance=31.61 |
| 23 | Claude Opus 4.8 (High) | anthropic | 1501.1 | votes=4690；license=Proprietary；variance=23.05 |
| 24 | GLM-5.3 (Max) | zai | 1500.3 | votes=2345；license=MIT；variance=45.11 |
| 25 | Grok 4.1 (Thinking) | xai | 1500.1 | votes=4434；license=Proprietary；variance=23.82 |
| 26 | Grok 4.20 Beta 1 | xai | 1497.4 | votes=2001；license=Proprietary；variance=50.24 |
| 27 | GPT-5.2 Chat (20260210) | openai | 1496.7 | votes=2578；license=Proprietary；variance=38.56 |
| 28 | Claude Opus 4.8 | anthropic | 1496.2 | votes=4668；license=Proprietary；variance=23.39 |
| 29 | Muse Spark | meta | 1496.1 | votes=980；license=Proprietary；variance=96.77 |
| 30 | GLM-5.3-Flash | zai | 1493.4 | votes=3402；license=MIT；variance=32.27 |
| … | *（本榜共 391 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·风格控制·行业·软件与 IT 服务

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=industry_software_and_it_services, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 421 个模型，本表取 rank 最小的 421 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1549.4 | votes=1580；license=Proprietary；variance=61.87 |
| 2 | Gemini 4 Argon (High) | google | 1548.3 | votes=7247；license=Proprietary；variance=16.42 |
| 3 | Claude Opus 4.7 (High) | anthropic | 1540.4 | votes=25827；license=Proprietary；variance=6.94 |
| 4 | Muse Wonder (Max) | meta | 1539.9 | votes=4556；license=Proprietary；variance=23.69 |
| 5 | Claude Fable 5 (High) | anthropic | 1538.2 | votes=16795；license=Proprietary；variance=8.18 |
| 6 | Claude Opus 4.6 (High) | anthropic | 1536.9 | votes=31889；license=Proprietary；variance=5.58 |
| 7 | Claude Opus 4.6 | anthropic | 1534.5 | votes=34614；license=Proprietary；variance=5.28 |
| 8 | Claude Opus 5.5 (High) | anthropic | 1534.2 | votes=5319；license=Proprietary；variance=21.00 |
| 9 | Muse Spark 1.2 (xHigh) | meta | 1531.8 | votes=5705；license=Proprietary；variance=19.54 |
| 10 | Claude Opus 4.7 | anthropic | 1531.0 | votes=26133；license=Proprietary；variance=6.96 |
| 11 | MiMo-V2.6-Pro | xiaomi | 1528.1 | votes=1621；license=MIT；variance=56.39 |
| 12 | GPT-6.1 Sol (Max) | openai | 1527.3 | votes=4635；license=Proprietary；variance=24.37 |
| 13 | Muse Spark 1.3 (Max) | meta | 1526.9 | votes=9882；license=Proprietary；variance=12.49 |
| 14 | GPT-6 Astra (Max) | openai | 1525.9 | votes=6683；license=Proprietary；variance=16.56 |
| 15 | Muse Spark 1.1 | meta | 1525.6 | votes=17560；license=Proprietary；variance=8.20 |
| 16 | Claude Fable 5.1 (Max) | anthropic | 1524.9 | votes=6700；license=Proprietary；variance=16.65 |
| 17 | Claude Opus 4.8 (High) | anthropic | 1523.2 | votes=24723；license=Proprietary；variance=6.99 |
| 18 | Kimi K3.1 Pro (Max) | moonshot | 1523.0 | votes=1416；license=Kimi K3.1 Pro License；variance=65.01 |
| 19 | Muse Spark | meta | 1522.9 | votes=5486；license=Proprietary；variance=18.53 |
| 20 | Kimi K3 (Max) | moonshot | 1522.7 | votes=15483；license=Kimi K3 license；variance=8.58 |
| 21 | Claude Opus 5 (High) | anthropic | 1521.8 | votes=27063；license=Proprietary；variance=7.28 |
| 22 | GPT-5.6 Sol (xHigh) | openai | 1521.8 | votes=16824；license=Proprietary；variance=8.69 |
| 23 | Gemini 3.8 Flash (High) | google | 1520.7 | votes=23044；license=Proprietary；variance=8.06 |
| 24 | Claude Opus 5 (Max) | anthropic | 1517.3 | votes=12845；license=Proprietary；variance=10.72 |
| 25 | Claude Opus 4.8 | anthropic | 1516.6 | votes=25337；license=Proprietary；variance=7.00 |
| 26 | GLM-5.3-Flash | zai | 1515.0 | votes=18959；license=MIT；variance=8.88 |
| 27 | GLM-5.3 (Max) | zai | 1514.8 | votes=11352；license=MIT；variance=11.15 |
| 28 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1514.6 | votes=5292；license=MIT；variance=19.32 |
| 29 | Claude Sonnet 4.6 | anthropic | 1514.1 | votes=27364；license=Proprietary；variance=6.44 |
| 30 | Qwen3.8-Max | alibaba | 1513.7 | votes=14242；license=Proprietary；variance=9.54 |
| … | *（本榜共 421 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·风格控制·行业·写作/文学/语言

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_style_control, category=industry_writing_and_literature_and_language, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 420 个模型，本表取 rank 最小的 420 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1528.8 | votes=1262；license=Proprietary；variance=84.82 |
| 2 | Gemini 4 Argon (High) | google | 1523.8 | votes=6307；license=Proprietary；variance=20.45 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1516.4 | votes=4852；license=Proprietary；variance=25.54 |
| 4 | Claude Fable 5 (High) | anthropic | 1508.6 | votes=12825；license=Proprietary；variance=10.58 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1499.6 | votes=21984；license=Proprietary；variance=7.14 |
| 6 | Muse Wonder (Max) | meta | 1499.2 | votes=3874；license=Proprietary；variance=29.27 |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1497.8 | votes=6010；license=Proprietary；variance=19.88 |
| 8 | Claude Opus 4.7 (High) | anthropic | 1497.4 | votes=16331；license=Proprietary；variance=9.56 |
| 9 | Gemini 3.8 Flash (High) | google | 1492.0 | votes=18377；license=Proprietary；variance=9.68 |
| 10 | Gemini 3.7 Flash (High) | google | 1490.3 | votes=9360；license=Proprietary；variance=14.14 |
| 11 | Claude Opus 4.6 | anthropic | 1488.9 | votes=22365；license=Proprietary；variance=6.92 |
| 12 | Gemini 4 Hydrogen (High) | google | 1486.5 | votes=1449；license=Proprietary；variance=70.97 |
| 13 | GPT-5.6 Sol (xHigh) | openai | 1483.0 | votes=12090；license=Proprietary；variance=11.44 |
| 14 | Claude Opus 4.7 | anthropic | 1482.8 | votes=16735；license=Proprietary；variance=9.39 |
| 15 | Gemini 3.1 Pro Preview | google | 1482.1 | votes=33991；license=Proprietary；variance=5.57 |
| 16 | Claude Opus 5 (Max) | anthropic | 1481.0 | votes=10387；license=Proprietary；variance=13.11 |
| 17 | Gemini 3 Pro | google | 1480.9 | votes=9497；license=Proprietary；variance=12.50 |
| 18 | Claude Opus 5 (High) | anthropic | 1480.9 | votes=21154；license=Proprietary；variance=8.81 |
| 19 | Muse Spark 1.3 (Max) | meta | 1478.2 | votes=7743；license=Proprietary；variance=16.02 |
| 20 | Claude Opus 4.8 (High) | anthropic | 1476.0 | votes=16973；license=Proprietary；variance=8.83 |
| 21 | Qwen3.8-Max | alibaba | 1476.0 | votes=9949；license=Proprietary；variance=12.90 |
| 22 | Gemini 3.5 Flash (High) | google | 1474.9 | votes=12386；license=Proprietary；variance=10.53 |
| 23 | Kimi K3 (Max) | moonshot | 1474.4 | votes=11291；license=Kimi K3 license；variance=11.56 |
| 24 | Gemini 3.6 Flash (High) | google | 1474.2 | votes=9608；license=Proprietary；variance=13.20 |
| 25 | Kimi K3.1 Pro (Max) | moonshot | 1474.0 | votes=1215；license=Kimi K3.1 Pro License；variance=80.83 |
| 26 | Gemini 3.5 Flash (Medium) | google | 1472.0 | votes=12548；license=Proprietary；variance=10.90 |
| 27 | GPT-5.5 (High) | openai | 1468.6 | votes=17888；license=Proprietary；variance=8.82 |
| 28 | Claude Opus 4.8 | anthropic | 1468.3 | votes=17106；license=Proprietary；variance=8.88 |
| 29 | Claude Sonnet 5.5 (xHigh) | anthropic | 1468.2 | votes=4269；license=Proprietary；variance=27.41 |
| 30 | GPT-6.1 Sol (Max) | openai | 1467.2 | votes=3887；license=Proprietary；variance=29.98 |
| … | *（本榜共 420 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·综合(Overall)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 190 个模型，本表取 rank 最小的 190 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1521.4 | votes=4273；license=Proprietary；variance=18.38 |
| 2 | Claude Opus 5.5 (High) | anthropic | 1505.0 | votes=15793；license=Proprietary；variance=6.78 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1498.8 | votes=20511；license=Proprietary；variance=5.61 |
| 4 | Gemini 4 Argon (High) | google | 1497.4 | votes=20779；license=Proprietary；variance=5.67 |
| 5 | Muse Wonder (Max) | meta | 1494.4 | votes=12696；license=Proprietary；variance=7.44 |
| 6 | Gemini 4 Hydrogen (High) | google | 1493.2 | votes=4741；license=Proprietary；variance=15.18 |
| 7 | Claude Opus 4.6 (High) | anthropic | 1492.4 | votes=84045；license=Proprietary；variance=1.80 |
| 8 | Claude Opus 4.6 | anthropic | 1488.0 | votes=88807；license=Proprietary；variance=1.73 |
| 9 | Claude Opus 5 (Max) | anthropic | 1487.7 | votes=35670；license=Proprietary；variance=3.73 |
| 10 | GPT-5.5 (High) | openai | 1485.4 | votes=68248；license=Proprietary；variance=2.15 |
| 11 | MiMo-V2.6-Pro | xiaomi | 1484.9 | votes=4064；license=MIT；variance=16.82 |
| 12 | GPT-5.4 (High) | openai | 1484.3 | votes=63983；license=Proprietary；variance=2.28 |
| 13 | Claude Fable 5 (High) | anthropic | 1483.0 | votes=45469；license=Proprietary；variance=2.86 |
| 14 | Gemini 3 Pro | google | 1481.5 | votes=40871；license=Proprietary；variance=3.05 |
| 15 | GPT-5.5 | openai | 1481.4 | votes=69803；license=Proprietary；variance=2.10 |
| 16 | Muse Spark 1.3 (Max) | meta | 1480.7 | votes=26806；license=Proprietary；variance=4.73 |
| 17 | Qwen3.7-Max-Preview | alibaba | 1479.7 | votes=3896；license=Proprietary；variance=20.23 |
| 18 | Muse Spark 1.2 (xHigh) | meta | 1478.4 | votes=15563；license=Proprietary；variance=6.48 |
| 19 | Gemini 3.5 Flash (High) | google | 1478.0 | votes=47588；license=Proprietary；variance=2.91 |
| 20 | Claude Opus 4.7 (High) | anthropic | 1477.8 | votes=64166；license=Proprietary；variance=2.39 |
| 21 | Kimi K3.1 Pro (Max) | moonshot | 1477.6 | votes=3995；license=Kimi K3.1 Pro License；variance=17.27 |
| 22 | Claude Opus 5 (High) | anthropic | 1477.3 | votes=73632；license=Proprietary；variance=2.18 |
| 23 | GPT-5.6 Sol (xHigh) | openai | 1476.2 | votes=43925；license=Proprietary；variance=2.90 |
| 24 | Claude Opus 4.7 | anthropic | 1475.8 | votes=65211；license=Proprietary；variance=2.49 |
| 25 | Gemini 3.7 Flash (High) | google | 1475.5 | votes=33251；license=Proprietary；variance=3.92 |
| 26 | Qwen3.5-Max-Preview | alibaba | 1475.1 | votes=22363；license=Proprietary；variance=4.98 |
| 27 | GPT-5.4 | openai | 1474.8 | votes=66931；license=Proprietary；variance=2.22 |
| 28 | Qwen3.8-Max | alibaba | 1473.0 | votes=36936；license=Proprietary；variance=3.71 |
| 29 | Claude Sonnet 5.5 (xHigh) | anthropic | 1472.3 | votes=14355；license=Proprietary；variance=6.82 |
| 30 | Gemini 3.6 Flash (High) | google | 1472.1 | votes=35362；license=Proprietary；variance=3.48 |
| … | *（本榜共 190 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·英语(English)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 185 个模型，本表取 rank 最小的 185 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5.5 (High) | anthropic | 1517.8 | votes=5777；license=Proprietary；variance=15.44 |
| 2 | Gemini 4 Carbon (High) | google | 1517.3 | votes=1495；license=Proprietary；variance=49.41 |
| 3 | Gemini 4 Argon (High) | google | 1509.2 | votes=7794；license=Proprietary；variance=11.99 |
| 4 | Muse Wonder (Max) | meta | 1506.0 | votes=4778；license=Proprietary；variance=17.11 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1504.1 | votes=36119；license=Proprietary；variance=3.59 |
| 6 | Claude Fable 5.1 (Max) | anthropic | 1500.9 | votes=7996；license=Proprietary；variance=10.87 |
| 7 | Claude Opus 4.6 | anthropic | 1500.8 | votes=38703；license=Proprietary；variance=3.37 |
| 8 | MiMo-V2.6-Pro | xiaomi | 1496.7 | votes=1492；license=MIT；variance=44.58 |
| 9 | Claude Opus 5 (Max) | anthropic | 1494.1 | votes=14212；license=Proprietary；variance=6.96 |
| 10 | Claude Fable 5 (High) | anthropic | 1494.1 | votes=19196；license=Proprietary；variance=5.24 |
| 11 | Gemini 4 Hydrogen (High) | google | 1493.7 | votes=1585；license=Proprietary；variance=44.37 |
| 12 | Muse Spark 1.3 (Max) | meta | 1491.1 | votes=10253；license=Proprietary；variance=9.29 |
| 13 | Kimi K3.1 Pro (Max) | moonshot | 1490.9 | votes=1238；license=Kimi K3.1 Pro License；variance=50.81 |
| 14 | Claude Opus 5 (High) | anthropic | 1488.2 | votes=29674；license=Proprietary；variance=4.35 |
| 15 | Qwen3.8-Max | alibaba | 1488.0 | votes=13682；license=Proprietary；variance=7.24 |
| 16 | Claude Opus 4.7 (High) | anthropic | 1487.7 | votes=29664；license=Proprietary；variance=4.47 |
| 17 | GPT-5.5 (High) | openai | 1487.5 | votes=30951；license=Proprietary；variance=3.94 |
| 18 | GPT-5.5 | openai | 1487.4 | votes=31653；license=Proprietary；variance=3.73 |
| 19 | GPT-5.4 (High) | openai | 1487.4 | votes=28754；license=Proprietary；variance=4.17 |
| 20 | Muse Spark 1.2 (xHigh) | meta | 1487.0 | votes=5960；license=Proprietary；variance=13.55 |
| 21 | Claude Sonnet 5.5 (xHigh) | anthropic | 1484.8 | votes=5225；license=Proprietary；variance=15.38 |
| 22 | Qwen3.5-Max-Preview | alibaba | 1484.1 | votes=9965；license=Proprietary；variance=8.96 |
| 23 | Claude Opus 4.7 | anthropic | 1483.2 | votes=29978；license=Proprietary；variance=4.58 |
| 24 | Gemini 3 Pro | google | 1482.5 | votes=14925；license=Proprietary；variance=7.38 |
| 25 | Gemini 3.5 Flash (High) | google | 1482.3 | votes=20204；license=Proprietary；variance=5.57 |
| 26 | Kimi K3 (Max) | moonshot | 1481.4 | votes=15353；license=Kimi K3 license；variance=5.88 |
| 27 | MiMo-V2.5-Pro | xiaomi | 1480.9 | votes=31982；license=MIT；variance=3.92 |
| 28 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1480.5 | votes=4969；license=MIT；variance=15.56 |
| 29 | GPT-5.6 Sol (xHigh) | openai | 1479.6 | votes=17473；license=Proprietary；variance=5.52 |
| 30 | Gemini 3.7 Flash (High) | google | 1479.4 | votes=13149；license=Proprietary；variance=7.59 |
| … | *（本榜共 185 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·中文(Chinese)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=chinese, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 121 个模型，本表取 rank 最小的 121 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1562.3 | votes=1404；license=Proprietary；variance=62.01 |
| 2 | Claude Opus 5 (Max) | anthropic | 1556.3 | votes=2338；license=Proprietary；variance=35.03 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1551.9 | votes=1141；license=Proprietary；variance=84.87 |
| 4 | Claude Opus 4.6 (High) | anthropic | 1545.2 | votes=4507；license=Proprietary；variance=19.42 |
| 5 | Claude Fable 5.1 (Max) | anthropic | 1545.1 | votes=1358；license=Proprietary；variance=66.53 |
| 6 | Claude Opus 5 (High) | anthropic | 1543.3 | votes=4900；license=Proprietary；variance=15.87 |
| 7 | Claude Opus 4.6 | anthropic | 1542.8 | votes=4701；license=Proprietary；variance=20.76 |
| 8 | Claude Fable 5 (High) | anthropic | 1541.1 | votes=2815；license=Proprietary；variance=27.42 |
| 9 | GPT-6 Astra (Max) | openai | 1540.2 | votes=1189；license=Proprietary；variance=72.66 |
| 10 | GPT-5.6 Sol (xHigh) | openai | 1538.5 | votes=2839；license=Proprietary；variance=27.96 |
| 11 | Claude Sonnet 5.5 (xHigh) | anthropic | 1536.4 | votes=972；license=Proprietary；variance=79.57 |
| 12 | GPT-5.5 | openai | 1535.4 | votes=3632；license=Proprietary；variance=22.12 |
| 13 | Gemini 3.8 Flash (High) | google | 1535.3 | votes=4463；license=Proprietary；variance=21.47 |
| 14 | Gemini 3.7 Flash (High) | google | 1534.3 | votes=2239；license=Proprietary；variance=36.23 |
| 15 | Gemini 3 Pro | google | 1533.8 | votes=1754；license=Proprietary；variance=61.78 |
| 16 | GPT-5.5 (High) | openai | 1533.4 | votes=3676；license=Proprietary；variance=21.90 |
| 17 | GPT-5.4 (High) | openai | 1531.5 | votes=3260；license=Proprietary；variance=24.43 |
| 18 | Qwen3.8-Max | alibaba | 1528.6 | votes=2303；license=Proprietary；variance=38.85 |
| 19 | Claude Opus 4.7 (High) | anthropic | 1527.8 | votes=3406；license=Proprietary；variance=23.89 |
| 20 | GLM-5.3 (Max) | zai | 1526.9 | votes=1980；license=MIT；variance=45.23 |
| 21 | Claude Opus 4.7 | anthropic | 1526.2 | votes=3410；license=Proprietary；variance=26.24 |
| 22 | GLM-5 | zai | 1525.7 | votes=1390；license=MIT；variance=70.87 |
| 23 | Gemini 3.5 Flash (High) | google | 1524.4 | votes=2931；license=Proprietary；variance=30.12 |
| 24 | GPT-5.4 | openai | 1524.2 | votes=3469；license=Proprietary；variance=22.53 |
| 25 | GPT-5.6 Terra (xHigh) | openai | 1523.7 | votes=3266；license=Proprietary；variance=23.76 |
| 26 | Gemini 3.6 Flash (High) | google | 1523.2 | votes=2217；license=Proprietary；variance=37.21 |
| 27 | Gemini 3.1 Pro Preview | google | 1523.1 | votes=7365；license=Proprietary；variance=12.18 |
| 28 | Muse Wonder (Max) | meta | 1522.8 | votes=849；license=Proprietary；variance=99.62 |
| 29 | Gemini 3.5 Flash (Medium) | google | 1522.4 | votes=2789；license=Proprietary；variance=30.56 |
| 30 | GPT-6.1 Sol (Max) | openai | 1522.0 | votes=972；license=Proprietary；variance=90.57 |
| … | *（本榜共 121 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·编程(Coding)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=coding, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 170 个模型，本表取 rank 最小的 170 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1565.8 | votes=1069；license=Proprietary；variance=73.32 |
| 2 | Claude Opus 5.5 (High) | anthropic | 1561.5 | votes=3406；license=Proprietary；variance=25.98 |
| 3 | Claude Opus 4.6 (High) | anthropic | 1550.7 | votes=19519；license=Proprietary；variance=5.98 |
| 4 | Gemini 4 Argon (High) | google | 1549.2 | votes=4803；license=Proprietary；variance=18.58 |
| 5 | MiMo-V2.6-Pro | xiaomi | 1547.7 | votes=1086；license=MIT；variance=66.86 |
| 6 | Claude Opus 4.6 | anthropic | 1547.2 | votes=22084；license=Proprietary；variance=5.50 |
| 7 | Claude Opus 5 (Max) | anthropic | 1546.4 | votes=8725；license=Proprietary；variance=10.54 |
| 8 | Claude Fable 5.1 (Max) | anthropic | 1544.2 | votes=3923；license=Proprietary；variance=21.38 |
| 9 | Gemini 4 Hydrogen (High) | google | 1538.8 | votes=1015；license=Proprietary；variance=67.01 |
| 10 | Muse Wonder (Max) | meta | 1538.1 | votes=3010；license=Proprietary；variance=27.31 |
| 11 | Claude Fable 5 (High) | anthropic | 1537.1 | votes=11511；license=Proprietary；variance=8.04 |
| 12 | Claude Opus 5 (High) | anthropic | 1535.7 | votes=18519；license=Proprietary；variance=6.45 |
| 13 | Claude Opus 4.7 (High) | anthropic | 1534.7 | votes=17433；license=Proprietary；variance=7.04 |
| 14 | Muse Spark 1.3 (Max) | meta | 1534.3 | votes=6723；license=Proprietary；variance=13.80 |
| 15 | GPT-6 Astra (Max) | openai | 1534.2 | votes=4127；license=Proprietary；variance=19.83 |
| 16 | GPT-5.4 (High) | openai | 1534.0 | votes=16068；license=Proprietary；variance=6.68 |
| 17 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1533.4 | votes=4758；license=Proprietary；variance=19.12 |
| 18 | Kimi K3.1 Pro (Max) | moonshot | 1533.4 | votes=855；license=Kimi K3.1 Pro License；variance=80.77 |
| 19 | Claude Opus 4.7 | anthropic | 1532.6 | votes=17614；license=Proprietary；variance=7.10 |
| 20 | GPT-5.6 Sol (xHigh) | openai | 1532.5 | votes=11459；license=Proprietary；variance=8.24 |
| 21 | GPT-5.5 (High) | openai | 1532.3 | votes=18129；license=Proprietary；variance=5.87 |
| 22 | Claude Opus 4.5 (20251101) | anthropic | 1531.3 | votes=13055；license=Proprietary；variance=8.76 |
| 23 | Kimi K3 (Max) | moonshot | 1531.1 | votes=10127；license=Kimi K3 license；variance=8.78 |
| 24 | Muse Spark 1.2 (xHigh) | meta | 1531.0 | votes=3863；license=Proprietary；variance=21.59 |
| 25 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1529.7 | votes=3622；license=MIT；variance=21.89 |
| 26 | Claude Sonnet 4.6 | anthropic | 1529.3 | votes=17800；license=Proprietary；variance=6.44 |
| 27 | GLM-5.3-Flash | zai | 1528.5 | votes=12741；license=MIT；variance=9.22 |
| 28 | GPT-6.1 Sol (Max) | openai | 1528.4 | votes=2778；license=Proprietary；variance=28.86 |
| 29 | MiMo-V2.5-Pro | xiaomi | 1528.0 | votes=19878；license=MIT；variance=5.87 |
| 30 | Claude Sonnet 5.5 (xHigh) | anthropic | 1527.7 | votes=3248；license=Proprietary；variance=26.50 |
| … | *（本榜共 170 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·数学(Math)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=math, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 121 个模型，本表取 rank 最小的 121 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5 (Max) | anthropic | 1516.6 | votes=1435；license=Proprietary；variance=58.03 |
| 2 | Claude Opus 5 (High) | anthropic | 1515.6 | votes=2959；license=Proprietary；variance=27.94 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1513.1 | votes=601；license=Proprietary；variance=133.97 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1511.6 | votes=800；license=Proprietary；variance=114.87 |
| 5 | Claude Fable 5 (High) | anthropic | 1508.0 | votes=1936；license=Proprietary；variance=42.60 |
| 6 | Claude Opus 4.6 (High) | anthropic | 1504.8 | votes=3332；license=Proprietary；variance=23.26 |
| 7 | Gemini 3.8 Flash (High) | google | 1503.5 | votes=2527；license=Proprietary；variance=37.87 |
| 8 | Muse Spark 1.3 (Max) | meta | 1501.5 | votes=1070；license=Proprietary；variance=55.71 |
| 9 | Gemini 4 Argon (High) | google | 1501.0 | votes=768；license=Proprietary；variance=119.14 |
| 10 | Claude Sonnet 5.5 (xHigh) | anthropic | 1498.3 | votes=503；license=Proprietary；variance=156.68 |
| 11 | Gemini 3.7 Flash (High) | google | 1495.4 | votes=1462；license=Proprietary；variance=51.69 |
| 12 | Claude Opus 4.6 | anthropic | 1494.8 | votes=3727；license=Proprietary；variance=22.86 |
| 13 | GPT-5.5 | openai | 1494.1 | votes=2946；license=Proprietary；variance=26.51 |
| 14 | GPT-6 Astra (Max) | openai | 1491.7 | votes=759；license=Proprietary；variance=111.45 |
| 15 | Gemini 3.5 Flash (High) | google | 1490.7 | votes=2032；license=Proprietary；variance=38.60 |
| 16 | Gemini 3.6 Flash (High) | google | 1490.5 | votes=1502；license=Proprietary；variance=49.05 |
| 17 | GPT-5.4 (High) | openai | 1490.3 | votes=2734；license=Proprietary；variance=28.44 |
| 18 | Qwen3.8-Max | alibaba | 1490.1 | votes=1489；license=Proprietary；variance=53.76 |
| 19 | Claude Opus 4.7 (High) | anthropic | 1489.9 | votes=2699；license=Proprietary；variance=28.52 |
| 20 | GLM-5.3-Flash | zai | 1489.6 | votes=2030；license=MIT；variance=41.56 |
| 21 | GPT-5.6 Sol (xHigh) | openai | 1486.3 | votes=1789；license=Proprietary；variance=41.57 |
| 22 | GPT-5.5 (High) | openai | 1486.1 | votes=2885；license=Proprietary；variance=23.56 |
| 23 | Gemini 3.5 Flash (Medium) | google | 1484.4 | votes=1886；license=Proprietary；variance=37.02 |
| 24 | Inkling | thinky | 1482.0 | votes=1921；license=Apache 2.0；variance=40.96 |
| 25 | GPT-5.6 Terra (xHigh) | openai | 1480.6 | votes=1880；license=Proprietary；variance=41.64 |
| 26 | Kimi K3 (Max) | moonshot | 1479.6 | votes=1537；license=Kimi K3 license；variance=50.02 |
| 27 | Claude Opus 4.8 (High) | anthropic | 1479.3 | votes=2618；license=Proprietary；variance=28.07 |
| 28 | MiMo-V2.5-Pro | xiaomi | 1478.3 | votes=3148；license=MIT；variance=23.83 |
| 29 | Claude Opus 4.7 | anthropic | 1477.4 | votes=2831；license=Proprietary；variance=27.75 |
| 30 | Gemini 3.1 Pro Preview | google | 1476.1 | votes=5653；license=Proprietary；variance=14.75 |
| … | *（本榜共 121 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·创意写作(Creative Writing)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=creative_writing, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 156 个模型，本表取 rank 最小的 156 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5.5 (High) | anthropic | 1507.9 | votes=3748；license=Proprietary；variance=23.32 |
| 2 | Gemini 4 Argon (High) | google | 1504.4 | votes=4891；license=Proprietary；variance=17.57 |
| 3 | Gemini 4 Carbon (High) | google | 1503.8 | votes=1001；license=Proprietary；variance=81.46 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1496.8 | votes=4493；license=Proprietary；variance=18.07 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1489.6 | votes=13016；license=Proprietary；variance=7.09 |
| 6 | Gemini 4 Hydrogen (High) | google | 1486.8 | votes=980；license=Proprietary；variance=70.77 |
| 7 | Muse Wonder (Max) | meta | 1481.1 | votes=2910；license=Proprietary；variance=23.76 |
| 8 | Gemini 3 Pro | google | 1478.4 | votes=3873；license=Proprietary；variance=23.45 |
| 9 | Claude Opus 5 (Max) | anthropic | 1478.0 | votes=7756；license=Proprietary；variance=10.69 |
| 10 | Claude Fable 5 (High) | anthropic | 1477.8 | votes=9246；license=Proprietary；variance=8.07 |
| 11 | Claude Opus 4.7 (High) | anthropic | 1473.1 | votes=10130；license=Proprietary；variance=8.97 |
| 12 | Gemini 3.7 Flash (High) | google | 1470.6 | votes=7134；license=Proprietary；variance=11.16 |
| 13 | Gemini 3.8 Flash (High) | google | 1470.2 | votes=13984；license=Proprietary；variance=6.97 |
| 14 | Qwen3.8-Max | alibaba | 1469.7 | votes=7221；license=Proprietary；variance=10.79 |
| 15 | Claude Opus 4.6 | anthropic | 1469.0 | votes=13234；license=Proprietary；variance=6.66 |
| 16 | Claude Opus 4.7 | anthropic | 1467.4 | votes=10381；license=Proprietary；variance=8.75 |
| 17 | Claude Opus 5 (High) | anthropic | 1467.4 | votes=15726；license=Proprietary；variance=5.67 |
| 18 | Gemini 3.5 Flash (High) | google | 1466.8 | votes=8625；license=Proprietary；variance=9.84 |
| 19 | Gemini 3.1 Pro Preview | google | 1465.3 | votes=21687；license=Proprietary；variance=4.26 |
| 20 | Gemini 3 Flash | google | 1461.7 | votes=3114；license=Proprietary；variance=27.25 |
| 21 | Muse Spark 1.3 (Max) | meta | 1461.7 | votes=5747；license=Proprietary；variance=13.93 |
| 22 | Gemini 3.5 Flash (Medium) | google | 1460.8 | votes=8642；license=Proprietary；variance=9.31 |
| 23 | Qwen3.5-Max-Preview | alibaba | 1460.8 | votes=2447；license=Proprietary；variance=31.97 |
| 24 | MiMo-V2.6-Pro | xiaomi | 1459.8 | votes=795；license=MIT；variance=71.58 |
| 25 | Claude Sonnet 5.5 (xHigh) | anthropic | 1458.9 | votes=3321；license=Proprietary；variance=23.47 |
| 26 | Gemini 3.6 Flash (High) | google | 1457.4 | votes=6927；license=Proprietary；variance=11.05 |
| 27 | GPT-5.5 (High) | openai | 1456.2 | votes=11548；license=Proprietary；variance=7.06 |
| 28 | Claude Opus 4.8 (High) | anthropic | 1455.5 | votes=11533；license=Proprietary；variance=7.37 |
| 29 | GLM-5.3 (Max) | zai | 1454.6 | votes=6919；license=MIT；variance=11.64 |
| 30 | GPT-5.5 | openai | 1454.0 | votes=11787；license=Proprietary；variance=6.92 |
| … | *（本榜共 156 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·指令遵循(Instruction Following)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=instruction_following, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 175 个模型，本表取 rank 最小的 175 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5.5 (High) | anthropic | 1524.3 | votes=5459；license=Proprietary；variance=16.36 |
| 2 | Gemini 4 Carbon (High) | google | 1523.9 | votes=1421；license=Proprietary；variance=54.66 |
| 3 | Gemini 4 Hydrogen (High) | google | 1517.1 | votes=1655；license=Proprietary；variance=46.93 |
| 4 | Gemini 4 Argon (High) | google | 1515.1 | votes=7547；license=Proprietary；variance=12.51 |
| 5 | Claude Fable 5.1 (Max) | anthropic | 1510.4 | votes=6196；license=Proprietary；variance=14.54 |
| 6 | Claude Opus 4.6 (High) | anthropic | 1508.0 | votes=25030；license=Proprietary；variance=4.91 |
| 7 | Claude Opus 5 (Max) | anthropic | 1501.4 | votes=12366；license=Proprietary；variance=8.16 |
| 8 | Claude Opus 4.6 | anthropic | 1498.8 | votes=27450；license=Proprietary；variance=4.44 |
| 9 | Kimi K3.1 Pro (Max) | moonshot | 1496.4 | votes=1302；license=Kimi K3.1 Pro License；variance=49.83 |
| 10 | Claude Opus 5 (High) | anthropic | 1494.7 | votes=25933；license=Proprietary；variance=4.73 |
| 11 | Claude Fable 5 (High) | anthropic | 1494.3 | votes=16021；license=Proprietary；variance=5.96 |
| 12 | Muse Wonder (Max) | meta | 1494.0 | votes=4494；license=Proprietary；variance=17.38 |
| 13 | GPT-5.6 Sol (xHigh) | openai | 1491.2 | votes=15281；license=Proprietary；variance=6.20 |
| 14 | GPT-5.5 (High) | openai | 1490.7 | votes=22959；license=Proprietary；variance=4.89 |
| 15 | GPT-5.5 | openai | 1488.7 | votes=23756；license=Proprietary；variance=4.72 |
| 16 | Claude Opus 4.7 (High) | anthropic | 1487.6 | votes=21629；license=Proprietary；variance=5.58 |
| 17 | Claude Sonnet 5.5 (xHigh) | anthropic | 1486.2 | votes=4891；license=Proprietary；variance=17.28 |
| 18 | MiMo-V2.6-Pro | xiaomi | 1484.9 | votes=1379；license=MIT；variance=49.27 |
| 19 | GPT-5.4 (High) | openai | 1483.8 | votes=20175；license=Proprietary；variance=5.56 |
| 20 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1483.7 | votes=6596；license=Proprietary；variance=14.52 |
| 21 | Claude Opus 4.7 | anthropic | 1482.8 | votes=22198；license=Proprietary；variance=5.65 |
| 22 | Claude Opus 4.8 (High) | anthropic | 1482.8 | votes=22228；license=Proprietary；variance=5.22 |
| 23 | Muse Spark 1.3 (Max) | meta | 1481.2 | votes=9625；license=Proprietary；variance=9.51 |
| 24 | Kimi K3 (Max) | moonshot | 1480.7 | votes=13765；license=Kimi K3 license；variance=6.51 |
| 25 | GPT-6.1 Sol (Max) | openai | 1480.0 | votes=4256；license=Proprietary；variance=18.74 |
| 26 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1478.9 | votes=4716；license=MIT；variance=16.49 |
| 27 | GLM-5.3 (Max) | zai | 1478.4 | votes=10463；license=MIT；variance=8.78 |
| 28 | Qwen3.5-Max-Preview | alibaba | 1478.3 | votes=6204；license=Proprietary；variance=13.70 |
| 29 | Gemini 3.7 Flash (High) | google | 1477.9 | votes=11925；license=Proprietary；variance=8.13 |
| 30 | Qwen3.8-Max | alibaba | 1477.5 | votes=12945；license=Proprietary；variance=7.71 |
| … | *（本榜共 175 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·多轮对话(Multi-Turn)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=multi_turn, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 157 个模型，本表取 rank 最小的 157 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1532.1 | votes=2680；license=Proprietary；variance=35.45 |
| 2 | Muse Wonder (Max) | meta | 1509.7 | votes=1631；license=Proprietary；variance=51.01 |
| 3 | Claude Opus 4.6 (High) | anthropic | 1507.2 | votes=11789；license=Proprietary；variance=9.71 |
| 4 | Claude Opus 5.5 (High) | anthropic | 1505.7 | votes=1934；license=Proprietary；variance=45.50 |
| 5 | Claude Fable 5 (High) | anthropic | 1503.9 | votes=6638；license=Proprietary；variance=13.21 |
| 6 | Claude Opus 4.6 | anthropic | 1502.3 | votes=12816；license=Proprietary；variance=8.53 |
| 7 | GPT-5.4 (High) | openai | 1500.0 | votes=9998；license=Proprietary；variance=10.47 |
| 8 | Claude Opus 4.7 (High) | anthropic | 1497.7 | votes=9785；license=Proprietary；variance=11.31 |
| 9 | Claude Opus 5 (Max) | anthropic | 1496.6 | votes=4833；license=Proprietary；variance=17.69 |
| 10 | Claude Opus 4.7 | anthropic | 1495.6 | votes=10091；license=Proprietary；variance=11.62 |
| 11 | Muse Spark 1.2 (xHigh) | meta | 1494.3 | votes=2124；license=Proprietary；variance=43.32 |
| 12 | GPT-5.5 (High) | openai | 1493.1 | votes=10233；license=Proprietary；variance=9.92 |
| 13 | GPT-5.5 | openai | 1491.6 | votes=10709；license=Proprietary；variance=9.57 |
| 14 | Gemini 3 Pro | google | 1491.6 | votes=4266；license=Proprietary；variance=25.46 |
| 15 | Kimi K3 (Max) | moonshot | 1490.9 | votes=5665；license=Kimi K3 license；variance=14.51 |
| 16 | Qwen3.8-Max | alibaba | 1490.8 | votes=4965；license=Proprietary；variance=18.76 |
| 17 | Muse Spark 1.3 (Max) | meta | 1490.6 | votes=3601；license=Proprietary；variance=24.14 |
| 18 | Claude Opus 4.8 (High) | anthropic | 1490.1 | votes=9997；license=Proprietary；variance=10.78 |
| 19 | Gemini 3.8 Flash (High) | google | 1489.9 | votes=8800；license=Proprietary；variance=13.96 |
| 20 | Gemini 3.5 Flash (High) | google | 1489.2 | votes=7250；license=Proprietary；variance=13.26 |
| 21 | GPT-5.4 | openai | 1489.0 | votes=10480；license=Proprietary；variance=10.55 |
| 22 | Qwen3.5-Max-Preview | alibaba | 1487.2 | votes=3016；license=Proprietary；variance=27.80 |
| 23 | Claude Fable 5.1 (Max) | anthropic | 1486.8 | votes=2407；license=Proprietary；variance=36.57 |
| 24 | Kimi K3.1 Pro (Max) | moonshot | 1486.2 | votes=460；license=Kimi K3.1 Pro License；variance=145.72 |
| 25 | Gemini 3.7 Flash (High) | google | 1486.1 | votes=4717；license=Proprietary；variance=19.71 |
| 26 | Claude Opus 5 (High) | anthropic | 1486.1 | votes=10418；license=Proprietary；variance=11.01 |
| 27 | Claude Opus 4.8 | anthropic | 1483.7 | votes=10139；license=Proprietary；variance=9.80 |
| 28 | Gemini 3.6 Flash (High) | google | 1483.7 | votes=5219；license=Proprietary；variance=16.45 |
| 29 | GLM-5.3 (Max) | zai | 1482.8 | votes=4100；license=MIT；variance=21.37 |
| 30 | GPT-5.6 Sol (xHigh) | openai | 1482.5 | votes=6465；license=Proprietary；variance=13.11 |
| … | *（本榜共 157 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·长查询(Longer Query)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=longer_query, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 175 个模型，本表取 rank 最小的 175 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1538.8 | votes=1862；license=Proprietary；variance=44.94 |
| 2 | Gemini 4 Argon (High) | google | 1533.3 | votes=9138；license=Proprietary；variance=10.93 |
| 3 | Gemini 4 Hydrogen (High) | google | 1525.1 | votes=2044；license=Proprietary；variance=38.13 |
| 4 | Claude Opus 5.5 (High) | anthropic | 1522.4 | votes=6869；license=Proprietary；variance=13.51 |
| 5 | Claude Fable 5.1 (Max) | anthropic | 1518.0 | votes=8507；license=Proprietary；variance=10.98 |
| 6 | Claude Opus 4.6 (High) | anthropic | 1513.0 | votes=33353；license=Proprietary；variance=3.97 |
| 7 | Claude Opus 4.6 | anthropic | 1511.1 | votes=36231；license=Proprietary；variance=3.72 |
| 8 | Claude Opus 5 (Max) | anthropic | 1506.6 | votes=16591；license=Proprietary；variance=6.63 |
| 9 | Claude Fable 5 (High) | anthropic | 1504.6 | votes=21001；license=Proprietary；variance=5.02 |
| 10 | Muse Wonder (Max) | meta | 1504.0 | votes=5658；license=Proprietary；variance=14.74 |
| 11 | MiMo-V2.6-Pro | xiaomi | 1503.8 | votes=1645；license=MIT；variance=40.08 |
| 12 | GPT-5.5 (High) | openai | 1500.1 | votes=30782；license=Proprietary；variance=4.05 |
| 13 | Claude Opus 4.7 (High) | anthropic | 1500.1 | votes=28788；license=Proprietary；variance=4.68 |
| 14 | Claude Opus 5 (High) | anthropic | 1498.5 | votes=34238；license=Proprietary；variance=3.86 |
| 15 | GPT-5.5 | openai | 1497.7 | votes=32128；license=Proprietary；variance=3.79 |
| 16 | Qwen3.7-Max-Preview | alibaba | 1495.5 | votes=1686；license=Proprietary；variance=48.05 |
| 17 | Claude Opus 4.7 | anthropic | 1494.3 | votes=29564；license=Proprietary；variance=4.68 |
| 18 | GPT-5.6 Sol (xHigh) | openai | 1494.1 | votes=20053；license=Proprietary；variance=5.31 |
| 19 | Gemini 3.8 Flash (High) | google | 1493.8 | votes=28674；license=Proprietary；variance=5.17 |
| 20 | Muse Spark 1.3 (Max) | meta | 1492.5 | votes=11980；license=Proprietary；variance=8.15 |
| 21 | Claude Opus 4.8 (High) | anthropic | 1492.5 | votes=29576；license=Proprietary；variance=4.42 |
| 22 | Qwen3.5-Max-Preview | alibaba | 1492.4 | votes=7800；license=Proprietary；variance=12.03 |
| 23 | Qwen3.8-Max | alibaba | 1491.9 | votes=16185；license=Proprietary；variance=6.49 |
| 24 | Kimi K3 (Max) | moonshot | 1491.9 | votes=17805；license=Kimi K3 license；variance=5.41 |
| 25 | Claude Opus 4.5 (20251101) | anthropic | 1491.6 | votes=19008；license=Proprietary；variance=6.33 |
| 26 | Kimi K3.1 Pro (Max) | moonshot | 1491.5 | votes=1606；license=Kimi K3.1 Pro License；variance=40.96 |
| 27 | Claude Sonnet 5.5 (xHigh) | anthropic | 1491.4 | votes=6181；license=Proprietary；variance=14.07 |
| 28 | Gemini 3.5 Flash (High) | google | 1491.4 | votes=22221；license=Proprietary；variance=5.30 |
| 29 | GPT-5.4 (High) | openai | 1491.2 | votes=26681；license=Proprietary；variance=4.69 |
| 30 | Gemini 3.7 Flash (High) | google | 1491.1 | votes=15275；license=Proprietary；variance=6.79 |
| … | *（本榜共 175 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·难题(Hard Prompts)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=hard_prompts, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 188 个模型，本表取 rank 最小的 188 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1544.7 | votes=2671；license=Proprietary；variance=30.14 |
| 2 | Claude Opus 5.5 (High) | anthropic | 1531.0 | votes=9932；license=Proprietary；variance=10.25 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1524.0 | votes=11970；license=Proprietary；variance=8.73 |
| 4 | Gemini 4 Argon (High) | google | 1523.8 | votes=13243；license=Proprietary；variance=8.46 |
| 5 | Gemini 4 Hydrogen (High) | google | 1523.0 | votes=3001；license=Proprietary；variance=24.73 |
| 6 | Claude Opus 4.6 (High) | anthropic | 1522.1 | votes=53338；license=Proprietary；variance=2.78 |
| 7 | Claude Opus 4.6 | anthropic | 1520.5 | votes=57464；license=Proprietary；variance=2.67 |
| 8 | Muse Wonder (Max) | meta | 1518.9 | votes=8068；license=Proprietary；variance=11.35 |
| 9 | Claude Opus 5 (Max) | anthropic | 1515.0 | votes=22920；license=Proprietary；variance=5.49 |
| 10 | GPT-5.5 (High) | openai | 1512.8 | votes=44748；license=Proprietary；variance=3.13 |
| 11 | MiMo-V2.6-Pro | xiaomi | 1512.5 | votes=2622；license=MIT；variance=25.99 |
| 12 | GPT-5.5 | openai | 1510.4 | votes=46439；license=Proprietary；variance=3.03 |
| 13 | GPT-5.4 (High) | openai | 1509.7 | votes=41554；license=Proprietary；variance=3.39 |
| 14 | GPT-5.6 Sol (xHigh) | openai | 1508.7 | votes=28428；license=Proprietary；variance=4.19 |
| 15 | Claude Fable 5 (High) | anthropic | 1508.5 | votes=29531；license=Proprietary；variance=4.21 |
| 16 | Claude Opus 5 (High) | anthropic | 1505.4 | votes=47850；license=Proprietary；variance=3.33 |
| 17 | Kimi K3.1 Pro (Max) | moonshot | 1504.4 | votes=2454；license=Kimi K3.1 Pro License；variance=28.26 |
| 18 | Muse Spark 1.3 (Max) | meta | 1503.6 | votes=17407；license=Proprietary；variance=6.81 |
| 19 | Claude Opus 4.7 (High) | anthropic | 1501.8 | votes=43012；license=Proprietary；variance=3.50 |
| 20 | GPT-5.4 | openai | 1501.5 | votes=44056；license=Proprietary；variance=3.35 |
| 21 | Claude Opus 4.7 | anthropic | 1500.9 | votes=43706；license=Proprietary；variance=3.67 |
| 22 | Muse Spark 1.2 (xHigh) | meta | 1499.8 | votes=9921；license=Proprietary；variance=9.64 |
| 23 | Qwen3.5-Max-Preview | alibaba | 1499.6 | votes=14363；license=Proprietary；variance=7.30 |
| 24 | Claude Opus 4.8 (High) | anthropic | 1499.6 | votes=41811；license=Proprietary；variance=3.66 |
| 25 | Claude Sonnet 5.5 (xHigh) | anthropic | 1499.5 | votes=8976；license=Proprietary；variance=10.51 |
| 26 | Qwen3.7-Max-Preview | alibaba | 1499.0 | votes=2642；license=Proprietary；variance=29.73 |
| 27 | Kimi K3 (Max) | moonshot | 1498.5 | votes=26409；license=Kimi K3 license；variance=4.26 |
| 28 | GPT-5.6 Terra (xHigh) | openai | 1498.2 | votes=31762；license=Proprietary；variance=3.90 |
| 29 | GPT-6 Luna (Max) | openai | 1497.6 | votes=67519；license=Proprietary；variance=3.81 |
| 30 | Gemini 3 Pro | google | 1497.4 | votes=22240；license=Proprietary；variance=5.19 |
| … | *（本榜共 188 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·难题·英文(Hard Prompts English)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=hard_prompts_english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 173 个模型，本表取 rank 最小的 173 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5.5 (High) | anthropic | 1546.4 | votes=3627；license=Proprietary；variance=24.13 |
| 2 | Gemini 4 Carbon (High) | google | 1544.8 | votes=981；license=Proprietary；variance=81.29 |
| 3 | Gemini 4 Argon (High) | google | 1538.0 | votes=4981；license=Proprietary；variance=17.57 |
| 4 | Claude Opus 4.6 (High) | anthropic | 1533.8 | votes=21750；license=Proprietary；variance=5.61 |
| 5 | Muse Wonder (Max) | meta | 1533.6 | votes=3052；license=Proprietary；variance=26.62 |
| 6 | Claude Opus 4.6 | anthropic | 1531.5 | votes=23786；license=Proprietary；variance=5.22 |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1531.3 | votes=4658；license=Proprietary；variance=18.15 |
| 8 | Kimi K3.1 Pro (Max) | moonshot | 1528.1 | votes=759；license=Kimi K3.1 Pro License；variance=86.92 |
| 9 | Claude Opus 5 (Max) | anthropic | 1525.5 | votes=9056；license=Proprietary；variance=9.93 |
| 10 | Gemini 4 Hydrogen (High) | google | 1520.9 | votes=1023；license=Proprietary；variance=71.86 |
| 11 | MiMo-V2.6-Pro | xiaomi | 1520.8 | votes=933；license=MIT；variance=71.19 |
| 12 | Claude Fable 5 (High) | anthropic | 1520.8 | votes=12495；license=Proprietary；variance=7.36 |
| 13 | Claude Opus 5 (High) | anthropic | 1518.3 | votes=19083；license=Proprietary；variance=5.97 |
| 14 | Qwen3.8-Max | alibaba | 1515.2 | votes=8950；license=Proprietary；variance=10.13 |
| 15 | GPT-5.5 | openai | 1514.9 | votes=20896；license=Proprietary；variance=5.16 |
| 16 | Muse Spark 1.3 (Max) | meta | 1514.5 | votes=6564；license=Proprietary；variance=13.15 |
| 17 | Claude Sonnet 5.5 (xHigh) | anthropic | 1513.5 | votes=3303；license=Proprietary；variance=23.84 |
| 18 | GPT-5.5 (High) | openai | 1513.4 | votes=20190；license=Proprietary；variance=5.53 |
| 19 | GPT-5.4 (High) | openai | 1512.0 | votes=18095；license=Proprietary；variance=6.01 |
| 20 | Kimi K3 (Max) | moonshot | 1511.3 | votes=9803；license=Kimi K3 license；variance=8.42 |
| 21 | Claude Opus 4.7 (High) | anthropic | 1511.2 | votes=19760；license=Proprietary；variance=6.28 |
| 22 | MiMo-V2.5-Pro | xiaomi | 1510.0 | votes=20900；license=MIT；variance=5.52 |
| 23 | Claude Opus 4.8 (High) | anthropic | 1510.0 | votes=18452；license=Proprietary；variance=6.09 |
| 24 | Claude Opus 4.7 | anthropic | 1509.8 | votes=20041；license=Proprietary；variance=6.38 |
| 25 | Qwen3.5-Max-Preview | alibaba | 1509.8 | votes=5609；license=Proprietary；variance=15.18 |
| 26 | Muse Spark 1.2 (xHigh) | meta | 1509.5 | votes=3819；license=Proprietary；variance=21.00 |
| 27 | GPT-5.6 Sol (xHigh) | openai | 1508.9 | votes=11265；license=Proprietary；variance=7.69 |
| 28 | GLM-5.3 (Max) | zai | 1508.9 | votes=7724；license=MIT；variance=11.01 |
| 29 | GPT-6.1 Sol (Max) | openai | 1507.8 | votes=2983；license=Proprietary；variance=26.80 |
| 30 | Claude Sonnet 4.6 | anthropic | 1507.7 | votes=19581；license=Proprietary；variance=6.13 |
| … | *（本榜共 173 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·专家级(Expert)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=expert, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 129 个模型，本表取 rank 最小的 129 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5.5 (High) | anthropic | 1549.7 | votes=1341；license=Proprietary；variance=63.23 |
| 2 | Claude Opus 5 (Max) | anthropic | 1543.5 | votes=3218；license=Proprietary；variance=27.16 |
| 3 | Claude Opus 4.6 (High) | anthropic | 1541.2 | votes=6144；license=Proprietary；variance=15.07 |
| 4 | Gemini 4 Argon (High) | google | 1539.9 | votes=1809；license=Proprietary；variance=49.67 |
| 5 | Claude Opus 4.6 | anthropic | 1536.2 | votes=7310；license=Proprietary；variance=13.66 |
| 6 | Claude Fable 5 (High) | anthropic | 1534.4 | votes=4246；license=Proprietary；variance=19.44 |
| 7 | Claude Opus 5 (High) | anthropic | 1533.6 | votes=6967；license=Proprietary；variance=12.65 |
| 8 | GPT-5.5 (High) | openai | 1531.5 | votes=6097；license=Proprietary；variance=14.78 |
| 9 | GPT-6.1 Sol (Max) | openai | 1530.1 | votes=1009；license=Proprietary；variance=79.17 |
| 10 | GPT-5.4 (High) | openai | 1529.4 | votes=5130；license=Proprietary；variance=17.13 |
| 11 | GPT-5.6 Sol (xHigh) | openai | 1529.4 | votes=4147；license=Proprietary；variance=19.60 |
| 12 | Claude Sonnet 5.5 (xHigh) | anthropic | 1525.5 | votes=1161；license=Proprietary；variance=70.64 |
| 13 | Claude Fable 5.1 (Max) | anthropic | 1524.3 | votes=1480；license=Proprietary；variance=54.08 |
| 14 | GPT-5.5 | openai | 1523.2 | votes=6355；license=Proprietary；variance=14.02 |
| 15 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1521.8 | votes=1303；license=MIT；variance=69.15 |
| 16 | Claude Opus 4.7 | anthropic | 1520.5 | votes=5827；license=Proprietary；variance=17.26 |
| 17 | Claude Opus 4.7 (High) | anthropic | 1519.9 | votes=5694；license=Proprietary；variance=16.96 |
| 18 | Kimi K3 (Max) | moonshot | 1518.0 | votes=3175；license=Kimi K3 license；variance=22.91 |
| 19 | Muse Wonder (Max) | meta | 1517.1 | votes=1095；license=Proprietary；variance=81.66 |
| 20 | GPT-5.6 Terra (xHigh) | openai | 1516.1 | votes=4787；license=Proprietary；variance=16.19 |
| 21 | Claude Opus 4.8 (High) | anthropic | 1515.7 | votes=6009；license=Proprietary；variance=15.27 |
| 22 | GLM-5.3 (Max) | zai | 1514.8 | votes=2469；license=MIT；variance=32.07 |
| 23 | GPT-6 Astra (Max) | openai | 1514.1 | votes=1388；license=Proprietary；variance=57.86 |
| 24 | Gemini 3.8 Flash (High) | google | 1513.5 | votes=6177；license=Proprietary；variance=17.24 |
| 25 | Gemini 3.7 Flash (High) | google | 1512.2 | votes=3326；license=Proprietary；variance=26.14 |
| 26 | GLM-5.3-Flash | zai | 1511.1 | votes=4437；license=MIT；variance=22.54 |
| 27 | MiMo-V2.5-Pro | xiaomi | 1510.9 | votes=6295；license=MIT；variance=14.67 |
| 28 | Claude Sonnet 4.6 | anthropic | 1510.1 | votes=5825；license=Proprietary；variance=17.55 |
| 29 | GPT-5.4 | openai | 1509.3 | votes=5372；license=Proprietary；variance=18.23 |
| 30 | Muse Spark 1.3 (Max) | meta | 1509.3 | votes=2403；license=Proprietary；variance=34.31 |
| … | *（本榜共 129 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·去并列(Exclude Ties)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=exclude_ties, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 189 个模型，本表取 rank 最小的 189 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1544.8 | votes=3309；license=Proprietary；variance=30.57 |
| 2 | Claude Opus 5.5 (High) | anthropic | 1520.3 | votes=11852；license=Proprietary；variance=10.76 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1515.5 | votes=15331；license=Proprietary；variance=8.78 |
| 4 | Gemini 4 Argon (High) | google | 1515.0 | votes=15792；license=Proprietary；variance=8.87 |
| 5 | Muse Wonder (Max) | meta | 1507.5 | votes=9426；license=Proprietary；variance=11.90 |
| 6 | Gemini 4 Hydrogen (High) | google | 1506.9 | votes=3564；license=Proprietary；variance=25.14 |
| 7 | Claude Opus 4.6 (High) | anthropic | 1505.4 | votes=64101；license=Proprietary；variance=2.86 |
| 8 | Claude Opus 4.6 | anthropic | 1501.3 | votes=67467；license=Proprietary；variance=2.77 |
| 9 | Claude Opus 5 (Max) | anthropic | 1501.3 | votes=26988；license=Proprietary；variance=5.53 |
| 10 | MiMo-V2.6-Pro | xiaomi | 1497.8 | votes=2989；license=MIT；variance=29.93 |
| 11 | Gemini 3 Pro | google | 1493.9 | votes=29254；license=Proprietary；variance=5.64 |
| 12 | Claude Fable 5 (High) | anthropic | 1491.5 | votes=34368；license=Proprietary；variance=4.33 |
| 13 | Muse Spark 1.3 (Max) | meta | 1491.5 | votes=19905；license=Proprietary；variance=7.31 |
| 14 | GPT-5.5 (High) | openai | 1491.1 | votes=51918；license=Proprietary；variance=3.27 |
| 15 | GPT-5.4 (High) | openai | 1490.3 | votes=49051；license=Proprietary；variance=3.57 |
| 16 | Muse Spark 1.2 (xHigh) | meta | 1488.6 | votes=11671；license=Proprietary；variance=10.35 |
| 17 | Qwen3.7-Max-Preview | alibaba | 1488.2 | votes=2993；license=Proprietary；variance=33.15 |
| 18 | Claude Opus 5 (High) | anthropic | 1487.7 | votes=55783；license=Proprietary；variance=3.14 |
| 19 | Gemini 3.5 Flash (High) | google | 1486.9 | votes=36010；license=Proprietary；variance=4.55 |
| 20 | Claude Opus 4.7 (High) | anthropic | 1486.8 | votes=48947；license=Proprietary；variance=3.60 |
| 21 | GPT-5.5 | openai | 1486.7 | votes=53343；license=Proprietary；variance=3.24 |
| 22 | Qwen3.5-Max-Preview | alibaba | 1486.2 | votes=16379；license=Proprietary；variance=8.48 |
| 23 | Gemini 3.7 Flash (High) | google | 1484.8 | votes=24973；license=Proprietary；variance=5.90 |
| 24 | Claude Opus 4.7 | anthropic | 1484.6 | votes=49956；license=Proprietary；variance=3.76 |
| 25 | Qwen3.8-Max | alibaba | 1483.6 | votes=27423；license=Proprietary；variance=5.61 |
| 26 | Kimi K3.1 Pro (Max) | moonshot | 1482.5 | votes=2974；license=Kimi K3.1 Pro License；variance=28.42 |
| 27 | Gemini 3.8 Flash (High) | google | 1481.1 | votes=46958；license=Proprietary；variance=4.57 |
| 28 | Gemini 3.6 Flash (High) | google | 1479.9 | votes=26449；license=Proprietary；variance=5.33 |
| 29 | GPT-5.6 Sol (xHigh) | openai | 1479.7 | votes=33159；license=Proprietary；variance=4.35 |
| 30 | Gemini 3.1 Pro Preview | google | 1479.2 | votes=99259；license=Proprietary；variance=2.08 |
| … | *（本榜共 189 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·非英语(Non-English)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=non_english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 188 个模型，本表取 rank 最小的 188 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1511.7 | votes=2778；license=Proprietary；variance=28.57 |
| 2 | Claude Opus 5.5 (High) | anthropic | 1491.0 | votes=9994；license=Proprietary；variance=9.93 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1489.3 | votes=12494；license=Proprietary；variance=8.34 |
| 4 | Gemini 4 Argon (High) | google | 1488.0 | votes=12954；license=Proprietary；variance=8.66 |
| 5 | Gemini 4 Hydrogen (High) | google | 1486.1 | votes=3111；license=Proprietary；variance=22.65 |
| 6 | Muse Wonder (Max) | meta | 1482.0 | votes=7890；license=Proprietary；variance=11.51 |
| 7 | Claude Opus 5 (Max) | anthropic | 1479.4 | votes=21452；license=Proprietary；variance=5.67 |
| 8 | GPT-5.5 (High) | openai | 1478.4 | votes=37213；license=Proprietary；variance=3.39 |
| 9 | Claude Opus 4.6 (High) | anthropic | 1478.2 | votes=47292；license=Proprietary；variance=2.85 |
| 10 | Qwen3.7-Max-Preview | alibaba | 1475.6 | votes=2030；license=Proprietary；variance=37.62 |
| 11 | GPT-5.4 (High) | openai | 1475.3 | votes=35004；license=Proprietary；variance=3.73 |
| 12 | Claude Opus 4.6 | anthropic | 1475.0 | votes=49459；license=Proprietary；variance=2.79 |
| 13 | Gemini 3 Pro | google | 1474.2 | votes=24201；license=Proprietary；variance=4.91 |
| 14 | Claude Fable 5 (High) | anthropic | 1471.3 | votes=26256；license=Proprietary；variance=4.37 |
| 15 | GPT-5.5 | openai | 1470.6 | votes=38072；license=Proprietary；variance=3.43 |
| 16 | Gemini 3.5 Flash (High) | google | 1469.6 | votes=27371；license=Proprietary；variance=4.44 |
| 17 | Muse Spark 1.3 (Max) | meta | 1468.5 | votes=16523；license=Proprietary；variance=7.16 |
| 18 | Gemini 3.7 Flash (High) | google | 1468.4 | votes=20098；license=Proprietary；variance=6.05 |
| 19 | Claude Opus 4.7 (High) | anthropic | 1467.7 | votes=34432；license=Proprietary；variance=3.88 |
| 20 | Claude Opus 5 (High) | anthropic | 1467.1 | votes=43941；license=Proprietary；variance=3.50 |
| 21 | Qwen3.5-Max-Preview | alibaba | 1466.9 | votes=12276；license=Proprietary；variance=8.06 |
| 22 | GPT-5.6 Sol (xHigh) | openai | 1466.8 | votes=26433；license=Proprietary；variance=4.39 |
| 23 | Kimi K3.1 Pro (Max) | moonshot | 1466.7 | votes=2738；license=Kimi K3.1 Pro License；variance=24.21 |
| 24 | Claude Opus 4.7 | anthropic | 1466.0 | votes=35158；license=Proprietary；variance=4.02 |
| 25 | MiMo-V2.6-Pro | xiaomi | 1465.6 | votes=2568；license=MIT；variance=25.87 |
| 26 | Muse Spark 1.2 (xHigh) | meta | 1465.4 | votes=9574；license=Proprietary；variance=10.25 |
| 27 | GPT-5.4 | openai | 1465.2 | votes=36459；license=Proprietary；variance=3.67 |
| 28 | Gemini 3.8 Flash (High) | google | 1463.8 | votes=38716；license=Proprietary；variance=4.87 |
| 29 | Gemini 3.1 Pro Preview | google | 1463.3 | votes=74292；license=Proprietary；variance=2.17 |
| 30 | Gemini 3.6 Flash (High) | google | 1462.2 | votes=20461；license=Proprietary；variance=5.46 |
| … | *（本榜共 188 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·法语(French)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=french, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 94 个模型，本表取 rank 最小的 94 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 4.6 (High) | anthropic | 1530.8 | votes=2200；license=Proprietary；variance=41.59 |
| 2 | Claude Opus 5 (High) | anthropic | 1525.7 | votes=1854；license=Proprietary；variance=48.93 |
| 3 | GPT-5.4 (High) | openai | 1522.7 | votes=1934；license=Proprietary；variance=43.44 |
| 4 | Claude Fable 5 (High) | anthropic | 1516.5 | votes=1327；license=Proprietary；variance=63.18 |
| 5 | GPT-5.5 (High) | openai | 1516.3 | votes=2066；license=Proprietary；variance=35.66 |
| 6 | Qwen3.8-Max | alibaba | 1516.0 | votes=1016；license=Proprietary；variance=79.87 |
| 7 | Muse Spark 1.3 (Max) | meta | 1514.9 | votes=655；license=Proprietary；variance=126.33 |
| 8 | Claude Opus 4.7 (High) | anthropic | 1513.7 | votes=1901；license=Proprietary；variance=42.01 |
| 9 | GLM-5.3 (Max) | zai | 1511.5 | votes=802；license=MIT；variance=115.06 |
| 10 | GPT-5.5 | openai | 1510.9 | votes=2100；license=Proprietary；variance=36.13 |
| 11 | Gemini 3.6 Flash (High) | google | 1510.5 | votes=939；license=Proprietary；variance=83.70 |
| 12 | Claude Opus 4.6 | anthropic | 1508.2 | votes=2382；license=Proprietary；variance=35.79 |
| 13 | Gemini 3.5 Flash (High) | google | 1507.9 | votes=1248；license=Proprietary；variance=65.79 |
| 14 | GPT-5.4 | openai | 1507.2 | votes=1903；license=Proprietary；variance=41.61 |
| 15 | Claude Opus 5.5 (High) | anthropic | 1504.4 | votes=391；license=Proprietary；variance=201.58 |
| 16 | GPT-5.6 Terra (xHigh) | openai | 1503.4 | votes=1285；license=Proprietary；variance=64.11 |
| 17 | Claude Opus 4.7 | anthropic | 1502.2 | votes=1915；license=Proprietary；variance=40.23 |
| 18 | Claude Opus 4.8 (High) | anthropic | 1502.1 | votes=1831；license=Proprietary；variance=48.65 |
| 19 | Claude Opus 4.8 | anthropic | 1501.4 | votes=1870；license=Proprietary；variance=45.60 |
| 20 | Gemini 3.1 Pro Preview | google | 1500.1 | votes=3517；license=Proprietary；variance=23.75 |
| 21 | MiMo-V2.5-Pro | xiaomi | 1499.7 | votes=2343；license=MIT；variance=34.87 |
| 22 | Kimi K3 (Max) | moonshot | 1499.3 | votes=1223；license=Kimi K3 license；variance=70.28 |
| 23 | GPT-5.6 Sol (xHigh) | openai | 1498.5 | votes=1211；license=Proprietary；variance=64.44 |
| 24 | GLM-5.3-Flash | zai | 1497.5 | votes=1349；license=MIT；variance=65.73 |
| 25 | Claude Opus 5 (Max) | anthropic | 1497.0 | votes=928；license=Proprietary；variance=92.23 |
| 26 | GPT-5.6 Luna (xHigh) | openai | 1496.9 | votes=1101；license=Proprietary；variance=71.09 |
| 27 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1496.4 | votes=568；license=Proprietary；variance=153.84 |
| 28 | Grok 4.20 Beta (Reasoning, 0309) | xai | 1493.0 | votes=1738；license=Proprietary；variance=53.66 |
| 29 | Kimi K2.6 | moonshot | 1490.4 | votes=1269；license=Modified MIT；variance=61.68 |
| 30 | DeepSeek-V4-Pro | deepseek | 1488.7 | votes=1852；license=MIT；variance=47.62 |
| … | *（本榜共 94 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·德语(German)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=german, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 55 个模型，本表取 rank 最小的 55 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 3 Pro | google | 1475.3 | votes=392；license=Proprietary；variance=206.94 |
| 2 | GPT-5.5 | openai | 1472.5 | votes=631；license=Proprietary；variance=99.71 |
| 3 | Claude Opus 4.6 (High) | anthropic | 1471.2 | votes=738；license=Proprietary；variance=123.60 |
| 4 | GPT-5.4 (High) | openai | 1466.5 | votes=647；license=Proprietary；variance=105.33 |
| 5 | Claude Opus 5 (High) | anthropic | 1462.4 | votes=454；license=Proprietary；variance=179.96 |
| 6 | GPT-5.5 (High) | openai | 1461.9 | votes=578；license=Proprietary；variance=98.89 |
| 7 | Claude Opus 4.7 (High) | anthropic | 1458.5 | votes=604；license=Proprietary；variance=133.08 |
| 8 | Claude Opus 4.6 | anthropic | 1456.9 | votes=781；license=Proprietary；variance=91.63 |
| 9 | Gemini 3.1 Pro Preview | google | 1452.5 | votes=1198；license=Proprietary；variance=67.64 |
| 10 | Claude Sonnet 5 (High) | anthropic | 1448.3 | votes=392；license=Proprietary；variance=202.89 |
| 11 | Claude Opus 4.8 (High) | anthropic | 1448.0 | votes=546；license=Proprietary；variance=136.86 |
| 12 | Gemini 2.5 Pro | google | 1447.5 | votes=587；license=Proprietary；variance=144.42 |
| 13 | DeepSeek-V4-Pro | deepseek | 1442.4 | votes=556；license=MIT；variance=133.55 |
| 14 | Gemini 3 Flash (Minimal) | google | 1441.7 | votes=889；license=Proprietary；variance=85.76 |
| 15 | Inkling | thinky | 1437.3 | votes=315；license=Apache 2.0；variance=162.31 |
| 16 | Claude Opus 4.8 | anthropic | 1436.6 | votes=575；license=Proprietary；variance=123.66 |
| 17 | Grok 4.20 Multi-Agent Beta (0309) | xai | 1436.2 | votes=638；license=Proprietary；variance=121.65 |
| 18 | Kimi K3 (Max) | moonshot | 1429.6 | votes=312；license=Kimi K3 license；variance=273.37 |
| 19 | GLM-5.1 | zai | 1427.8 | votes=498；license=MIT；variance=151.49 |
| 20 | MiMo-V2.5-Pro | xiaomi | 1427.5 | votes=695；license=MIT；variance=125.90 |
| 21 | Grok 4.1 | xai | 1422.8 | votes=718；license=Proprietary；variance=140.06 |
| 22 | Claude Opus 4.5 (20251101) | anthropic | 1421.4 | votes=604；license=Proprietary；variance=111.04 |
| 23 | GPT-5.4 | openai | 1421.1 | votes=621；license=Proprietary；variance=112.65 |
| 24 | MiniMax-M3 | minimax | 1421.1 | votes=623；license=MiniMax Community License；variance=132.83 |
| 25 | GPT-5.2 | openai | 1420.7 | votes=734；license=Proprietary；variance=118.12 |
| 26 | GPT-5.1 (High) | openai | 1417.8 | votes=380；license=Proprietary；variance=245.35 |
| 27 | DeepSeek-V4-Pro Preview (High) | deepseek | 1417.7 | votes=560；license=MIT；variance=123.04 |
| 28 | GLM-5.3-Flash | zai | 1417.6 | votes=287；license=MIT；variance=302.73 |
| 29 | Qwen3.5-397B-A17B | alibaba | 1416.6 | votes=772；license=Apache 2.0；variance=106.03 |
| 30 | Qwen3-235B-A22B-Instruct (2507) | alibaba | 1414.3 | votes=602；license=Apache 2.0；variance=117.34 |
| … | *（本榜共 55 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·日语(Japanese)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=japanese, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 52 个模型，本表取 rank 最小的 52 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5 (High) | anthropic | 1518.4 | votes=583；license=Proprietary；variance=134.58 |
| 2 | Gemini 3.8 Flash (High) | google | 1513.8 | votes=409；license=Proprietary；variance=178.86 |
| 3 | GPT-5.5 (High) | openai | 1511.2 | votes=589；license=Proprietary；variance=107.23 |
| 4 | Kimi K3 (Max) | moonshot | 1494.1 | votes=382；license=Kimi K3 license；variance=169.46 |
| 5 | GPT-5.5 | openai | 1492.8 | votes=544；license=Proprietary；variance=102.55 |
| 6 | Claude Fable 5 (High) | anthropic | 1486.2 | votes=407；license=Proprietary；variance=156.71 |
| 7 | GPT-5.4 (High) | openai | 1484.2 | votes=461；license=Proprietary；variance=125.56 |
| 8 | Gemini 3.1 Pro Preview | google | 1482.1 | votes=932；license=Proprietary；variance=65.91 |
| 9 | Claude Opus 4.6 (High) | anthropic | 1480.0 | votes=624；license=Proprietary；variance=102.26 |
| 10 | Claude Opus 4.6 | anthropic | 1477.5 | votes=629；license=Proprietary；variance=90.87 |
| 11 | Claude Opus 4.7 (High) | anthropic | 1477.2 | votes=493；license=Proprietary；variance=121.02 |
| 12 | GPT-5.4 | openai | 1469.7 | votes=453；license=Proprietary；variance=129.51 |
| 13 | Claude Opus 4.7 | anthropic | 1466.2 | votes=554；license=Proprietary；variance=117.25 |
| 14 | Gemini 3.5 Flash (Medium) | google | 1465.6 | votes=383；license=Proprietary；variance=175.46 |
| 15 | DeepSeek-V4-Pro | deepseek | 1461.0 | votes=523；license=MIT；variance=112.55 |
| 16 | GPT-5.6 Terra (xHigh) | openai | 1460.3 | votes=414；license=Proprietary；variance=164.26 |
| 17 | Claude Opus 4.8 | anthropic | 1460.1 | votes=538；license=Proprietary；variance=106.62 |
| 18 | Claude Sonnet 4.6 | anthropic | 1458.8 | votes=548；license=Proprietary；variance=124.43 |
| 19 | GLM-5.2 (Max) | zai | 1453.9 | votes=514；license=MIT；variance=110.62 |
| 20 | Muse Spark 1.1 | meta | 1451.5 | votes=433；license=Proprietary；variance=157.88 |
| 21 | Inkling | thinky | 1451.0 | votes=359；license=Apache 2.0；variance=210.67 |
| 22 | GLM-5.3-Flash | zai | 1448.7 | votes=346；license=MIT；variance=236.66 |
| 23 | Claude Opus 4.8 (High) | anthropic | 1445.3 | votes=558；license=Proprietary；variance=109.23 |
| 24 | Kimi K2.6 | moonshot | 1444.8 | votes=373；license=Modified MIT；variance=144.51 |
| 25 | GLM-5.1 | zai | 1444.2 | votes=540；license=MIT；variance=110.95 |
| 26 | Claude Sonnet 5 (High) | anthropic | 1443.1 | votes=468；license=Proprietary；variance=145.93 |
| 27 | Qwen3.5-397B-A17B | alibaba | 1436.6 | votes=655；license=Apache 2.0；variance=93.96 |
| 28 | DeepSeek-V4-Pro Preview (High) | deepseek | 1433.8 | votes=500；license=MIT；variance=106.50 |
| 29 | Grok 4.20 Beta (Reasoning, 0309) | xai | 1430.6 | votes=494；license=Proprietary；variance=129.19 |
| 30 | Grok 4.20 Multi-Agent Beta (0309) | xai | 1429.9 | votes=429；license=Proprietary；variance=136.60 |
| … | *（本榜共 52 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·韩语(Korean)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=korean, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 51 个模型，本表取 rank 最小的 51 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 3.8 Flash (High) | google | 1503.2 | votes=331；license=Proprietary；variance=272.33 |
| 2 | Claude Opus 5 (High) | anthropic | 1476.1 | votes=511；license=Proprietary；variance=113.74 |
| 3 | Claude Opus 4.7 | anthropic | 1463.6 | votes=614；license=Proprietary；variance=145.50 |
| 4 | Claude Opus 4.6 | anthropic | 1461.3 | votes=870；license=Proprietary；variance=87.67 |
| 5 | Gemini 3.1 Pro Preview | google | 1459.8 | votes=1200；license=Proprietary；variance=63.24 |
| 6 | GPT-5.5 (High) | openai | 1455.6 | votes=604；license=Proprietary；variance=108.12 |
| 7 | Gemini 3 Pro | google | 1450.7 | votes=338；license=Proprietary；variance=220.28 |
| 8 | GPT-5.5 | openai | 1446.6 | votes=615；license=Proprietary；variance=132.71 |
| 9 | GPT-5.6 Sol (xHigh) | openai | 1445.0 | votes=321；license=Proprietary；variance=187.34 |
| 10 | GPT-5.4 | openai | 1438.8 | votes=634；license=Proprietary；variance=92.35 |
| 11 | Claude Opus 4.6 (High) | anthropic | 1438.6 | votes=729；license=Proprietary；variance=110.82 |
| 12 | GPT-5.6 Terra (xHigh) | openai | 1434.9 | votes=347；license=Proprietary；variance=154.90 |
| 13 | Claude Opus 4.7 (High) | anthropic | 1432.6 | votes=594；license=Proprietary；variance=147.56 |
| 14 | GLM-5.2 (Max) | zai | 1432.3 | votes=448；license=MIT；variance=149.16 |
| 15 | Gemini 3 Flash (Minimal) | google | 1422.1 | votes=799；license=Proprietary；variance=87.90 |
| 16 | Grok 4.20 Beta (Reasoning, 0309) | xai | 1421.2 | votes=602；license=Proprietary；variance=125.65 |
| 17 | MiMo-V2.5-Pro | xiaomi | 1417.6 | votes=676；license=MIT；variance=118.70 |
| 18 | Gemini 2.5 Pro | google | 1416.4 | votes=555；license=Proprietary；variance=144.03 |
| 19 | Claude Opus 4.5 (20251101) | anthropic | 1416.2 | votes=598；license=Proprietary；variance=141.13 |
| 20 | Claude Opus 4.8 | anthropic | 1416.1 | votes=511；license=Proprietary；variance=112.74 |
| 21 | Kimi K2.5 (Thinking) | moonshot | 1415.2 | votes=726；license=Modified MIT；variance=124.19 |
| 22 | DeepSeek-V4-Pro | deepseek | 1414.5 | votes=605；license=MIT；variance=122.27 |
| 23 | GLM-5.1 | zai | 1412.1 | votes=587；license=MIT；variance=123.78 |
| 24 | Dola Seed 2.0 Pro | bytedance | 1410.5 | votes=747；license=Proprietary；variance=120.45 |
| 25 | Claude Sonnet 4.5 (20250929) | anthropic | 1409.9 | votes=606；license=Proprietary；variance=144.54 |
| 26 | Grok 4.1 | xai | 1406.0 | votes=499；license=Proprietary；variance=154.44 |
| 27 | Claude Sonnet 4.6 | anthropic | 1405.8 | votes=642；license=Proprietary；variance=125.30 |
| 28 | Gemini 3.1 Flash-Lite Preview | google | 1404.4 | votes=607；license=Proprietary；variance=115.09 |
| 29 | Qwen3-235B-A22B-Instruct (2507) | alibaba | 1403.5 | votes=485；license=Apache 2.0；variance=217.72 |
| 30 | GPT-5.2 | openai | 1401.8 | votes=678；license=Proprietary；variance=90.78 |
| … | *（本榜共 51 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·波兰语(Polish)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=polish, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 70 个模型，本表取 rank 最小的 70 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 3 Pro | google | 1488.4 | votes=866；license=Proprietary；variance=106.48 |
| 2 | Claude Opus 5 (Max) | anthropic | 1487.3 | votes=259；license=Proprietary；variance=217.06 |
| 3 | Claude Opus 4.6 (High) | anthropic | 1482.3 | votes=1018；license=Proprietary；variance=87.24 |
| 4 | GPT-5.4 (High) | openai | 1477.2 | votes=868；license=Proprietary；variance=90.11 |
| 5 | Gemini 3 Flash | google | 1475.9 | votes=707；license=Proprietary；variance=125.99 |
| 6 | GPT-5.5 (High) | openai | 1475.9 | votes=703；license=Proprietary；variance=116.28 |
| 7 | Gemini 3.1 Pro Preview | google | 1475.3 | votes=1588；license=Proprietary；variance=46.74 |
| 8 | Claude Opus 5 (High) | anthropic | 1474.3 | votes=520；license=Proprietary；variance=136.51 |
| 9 | Gemini 3.5 Flash (Medium) | google | 1473.0 | votes=385；license=Proprietary；variance=181.94 |
| 10 | GPT-5.6 Sol (xHigh) | openai | 1470.8 | votes=322；license=Proprietary；variance=269.96 |
| 11 | Claude Opus 4.7 | anthropic | 1467.3 | votes=698；license=Proprietary；variance=113.98 |
| 12 | GPT-5.5 | openai | 1465.7 | votes=762；license=Proprietary；variance=90.92 |
| 13 | Claude Opus 4.6 | anthropic | 1465.4 | votes=1063；license=Proprietary；variance=75.63 |
| 14 | Claude Opus 4.7 (High) | anthropic | 1463.2 | votes=763；license=Proprietary；variance=116.43 |
| 15 | Claude Opus 4.8 (High) | anthropic | 1457.6 | votes=633；license=Proprietary；variance=118.97 |
| 16 | Claude Opus 4.8 | anthropic | 1456.4 | votes=657；license=Proprietary；variance=107.32 |
| 17 | Gemini 3 Flash (Minimal) | google | 1455.7 | votes=1267；license=Proprietary；variance=63.25 |
| 18 | Gemini 3.8 Flash (High) | google | 1455.4 | votes=330；license=Proprietary；variance=290.66 |
| 19 | Gemini 2.5 Pro | google | 1455.3 | votes=1123；license=Proprietary；variance=81.27 |
| 20 | GPT-5.4 | openai | 1454.7 | votes=870；license=Proprietary；variance=93.87 |
| 21 | MiMo-V2.5-Pro | xiaomi | 1452.2 | votes=804；license=MIT；variance=101.93 |
| 22 | Grok 4.5 | xai | 1451.3 | votes=300；license=Proprietary；variance=247.99 |
| 23 | GPT-5.6 Terra (xHigh) | openai | 1446.1 | votes=384；license=Proprietary；variance=196.20 |
| 24 | GPT-5.1 | openai | 1445.1 | votes=892；license=Proprietary；variance=103.74 |
| 25 | ChatGPT-4o Latest (20250326) | openai | 1444.3 | votes=801；license=Proprietary；variance=141.09 |
| 26 | Qwen3.5-397B-A17B | alibaba | 1441.4 | votes=1022；license=Apache 2.0；variance=81.95 |
| 27 | GPT-5.2 | openai | 1440.9 | votes=1072；license=Proprietary；variance=80.89 |
| 28 | GLM-5.1 | zai | 1439.4 | votes=703；license=MIT；variance=112.97 |
| 29 | Dola Seed 2.0 Pro | bytedance | 1438.7 | votes=1087；license=Proprietary；variance=89.16 |
| 30 | Grok 4.20 Multi-Agent Beta (0309) | xai | 1438.5 | votes=884；license=Proprietary；variance=94.84 |
| … | *（本榜共 70 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·俄语(Russian)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=russian, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 143 个模型，本表取 rank 最小的 143 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1525.2 | votes=2772；license=Proprietary；variance=31.87 |
| 2 | Muse Wonder (Max) | meta | 1518.2 | votes=1673；license=Proprietary；variance=52.47 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1515.4 | votes=2048；license=Proprietary；variance=43.28 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1513.0 | votes=2437；license=Proprietary；variance=36.50 |
| 5 | Claude Fable 5 (High) | anthropic | 1506.6 | votes=4635；license=Proprietary；variance=16.94 |
| 6 | Gemini 3.7 Flash (High) | google | 1505.7 | votes=3923；license=Proprietary；variance=22.48 |
| 7 | Claude Opus 5 (Max) | anthropic | 1504.9 | votes=3966；license=Proprietary；variance=21.19 |
| 8 | Gemini 3.8 Flash (High) | google | 1503.2 | votes=8050；license=Proprietary；variance=13.22 |
| 9 | Claude Opus 5 (High) | anthropic | 1499.9 | votes=8112；license=Proprietary；variance=12.65 |
| 10 | Gemini 4 Hydrogen (High) | google | 1499.9 | votes=675；license=Proprietary；variance=96.49 |
| 11 | Claude Opus 4.6 | anthropic | 1499.0 | votes=8085；license=Proprietary；variance=12.18 |
| 12 | GPT-5.4 (High) | openai | 1498.6 | votes=5671；license=Proprietary；variance=15.66 |
| 13 | Gemini 3.5 Flash (High) | google | 1498.2 | votes=4724；license=Proprietary；variance=17.75 |
| 14 | Gemini 3.1 Pro Preview | google | 1496.9 | votes=12734；license=Proprietary；variance=8.12 |
| 15 | Claude Opus 4.6 (High) | anthropic | 1494.9 | votes=7777；license=Proprietary；variance=12.21 |
| 16 | Claude Opus 4.7 (High) | anthropic | 1494.4 | votes=5612；license=Proprietary；variance=16.03 |
| 17 | Gemini 3 Pro | google | 1492.5 | votes=2823；license=Proprietary；variance=30.21 |
| 18 | Muse Spark 1.3 (Max) | meta | 1492.4 | votes=3422；license=Proprietary；variance=27.94 |
| 19 | GPT-5.5 | openai | 1492.3 | votes=6181；license=Proprietary；variance=13.61 |
| 20 | Qwen3.5-Max-Preview | alibaba | 1489.7 | votes=1951；license=Proprietary；variance=47.21 |
| 21 | Claude Opus 4.7 | anthropic | 1489.6 | votes=5801；license=Proprietary；variance=15.59 |
| 22 | Qwen3.8-Max | alibaba | 1489.6 | votes=4640；license=Proprietary；variance=18.95 |
| 23 | GPT-5.6 Sol (xHigh) | openai | 1489.3 | votes=4681；license=Proprietary；variance=17.18 |
| 24 | Gemini 3.5 Flash (Medium) | google | 1488.6 | votes=4670；license=Proprietary；variance=18.11 |
| 25 | Gemini 3.6 Flash (High) | google | 1488.0 | votes=3605；license=Proprietary；variance=22.75 |
| 26 | GPT-5.5 (High) | openai | 1486.8 | votes=6094；license=Proprietary；variance=13.90 |
| 27 | Kimi K3 (Max) | moonshot | 1486.4 | votes=4938；license=Kimi K3 license；variance=16.42 |
| 28 | Claude Opus 4.8 (High) | anthropic | 1484.8 | votes=6135；license=Proprietary；variance=14.52 |
| 29 | Muse Spark 1.2 (xHigh) | meta | 1484.3 | votes=1968；license=Proprietary；variance=47.22 |
| 30 | MiMo-V2.6-Pro | xiaomi | 1483.9 | votes=580；license=MIT；variance=122.98 |
| … | *（本榜共 143 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·西班牙语(Spanish)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=spanish, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 98 个模型，本表取 rank 最小的 98 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 4.6 | anthropic | 1499.9 | votes=2314；license=Proprietary；variance=37.08 |
| 2 | Claude Opus 5 (Max) | anthropic | 1493.2 | votes=909；license=Proprietary；variance=90.31 |
| 3 | Claude Opus 4.7 (High) | anthropic | 1487.2 | votes=1680；license=Proprietary；variance=49.01 |
| 4 | Claude Opus 4.6 (High) | anthropic | 1486.9 | votes=2239；license=Proprietary；variance=34.52 |
| 5 | Gemini 3 Pro | google | 1485.0 | votes=771；license=Proprietary；variance=115.80 |
| 6 | GPT-5.5 (High) | openai | 1481.2 | votes=1574；license=Proprietary；variance=48.16 |
| 7 | Gemini 3.8 Flash (High) | google | 1481.1 | votes=1649；license=Proprietary；variance=51.33 |
| 8 | Claude Opus 5 (High) | anthropic | 1480.4 | votes=1920；license=Proprietary；variance=36.74 |
| 9 | Claude Fable 5 (High) | anthropic | 1478.7 | votes=1248；license=Proprietary；variance=60.11 |
| 10 | Gemini 3.6 Flash (High) | google | 1478.6 | votes=801；license=Proprietary；variance=110.41 |
| 11 | Gemini 4 Argon (High) | google | 1477.4 | votes=543；license=Proprietary；variance=143.20 |
| 12 | GLM-5.2 (Max) | zai | 1476.5 | votes=1429；license=MIT；variance=55.51 |
| 13 | Gemini 3.5 Flash (Medium) | google | 1473.5 | votes=1126；license=Proprietary；variance=70.07 |
| 14 | Qwen3.8-Max | alibaba | 1473.5 | votes=945；license=Proprietary；variance=95.97 |
| 15 | Gemini 3.5 Flash (High) | google | 1473.4 | votes=1183；license=Proprietary；variance=66.88 |
| 16 | Gemini 3.1 Pro Preview | google | 1472.4 | votes=3361；license=Proprietary；variance=24.27 |
| 17 | Kimi K3 (Max) | moonshot | 1471.3 | votes=1053；license=Kimi K3 license；variance=69.56 |
| 18 | Grok 4.5 | xai | 1470.9 | votes=898；license=Proprietary；variance=97.69 |
| 19 | Claude Opus 4.7 | anthropic | 1470.8 | votes=1719；license=Proprietary；variance=48.26 |
| 20 | Gemini 2.5 Pro | google | 1470.5 | votes=1272；license=Proprietary；variance=71.53 |
| 21 | Claude Opus 4.8 (High) | anthropic | 1470.2 | votes=1607；license=Proprietary；variance=47.89 |
| 22 | GPT-5.6 Terra (xHigh) | openai | 1469.0 | votes=1253；license=Proprietary；variance=50.40 |
| 23 | Gemini 3.7 Flash (High) | google | 1468.8 | votes=872；license=Proprietary；variance=85.90 |
| 24 | Muse Spark 1.3 (Max) | meta | 1467.1 | votes=689；license=Proprietary；variance=114.66 |
| 25 | GPT-5.6 Sol (xHigh) | openai | 1466.6 | votes=1116；license=Proprietary；variance=63.46 |
| 26 | GPT-5.4 | openai | 1466.2 | votes=1629；license=Proprietary；variance=50.64 |
| 27 | GPT-6 Astra (Max) | openai | 1463.8 | votes=473；license=Proprietary；variance=177.62 |
| 28 | MiMo-V2.5-Pro | xiaomi | 1463.8 | votes=1994；license=MIT；variance=40.22 |
| 29 | GPT-5.6 Luna (xHigh) | openai | 1462.5 | votes=1007；license=Proprietary；variance=75.89 |
| 30 | GPT-5.4 (High) | openai | 1462.3 | votes=1620；license=Proprietary；variance=50.52 |
| … | *（本榜共 98 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·行业·商业/管理/金融运营

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=industry_business_and_management_and_financial_operations, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 162 个模型，本表取 rank 最小的 162 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1513.6 | votes=3285；license=Proprietary；variance=25.89 |
| 2 | Kimi K3.1 Pro (Max) | moonshot | 1505.1 | votes=520；license=Kimi K3.1 Pro License；variance=125.25 |
| 3 | Muse Wonder (Max) | meta | 1500.4 | votes=1991；license=Proprietary；variance=41.92 |
| 4 | GPT-5.4 (High) | openai | 1499.8 | votes=11088；license=Proprietary；variance=9.29 |
| 5 | GPT-5.5 (High) | openai | 1499.6 | votes=12108；license=Proprietary；variance=8.49 |
| 6 | Claude Opus 4.6 (High) | anthropic | 1499.4 | votes=13718；license=Proprietary；variance=7.94 |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1498.8 | votes=3286；license=Proprietary；variance=24.85 |
| 8 | Claude Opus 5 (Max) | anthropic | 1498.6 | votes=6058；license=Proprietary；variance=15.86 |
| 9 | Claude Opus 5.5 (High) | anthropic | 1497.9 | votes=2526；license=Proprietary；variance=34.32 |
| 10 | GPT-5.5 | openai | 1495.4 | votes=12496；license=Proprietary；variance=8.43 |
| 11 | Claude Opus 4.6 | anthropic | 1492.8 | votes=14768；license=Proprietary；variance=7.56 |
| 12 | Claude Fable 5 (High) | anthropic | 1491.5 | votes=8240；license=Proprietary；variance=10.75 |
| 13 | Muse Spark 1.2 (xHigh) | meta | 1489.8 | votes=2510；license=Proprietary；variance=35.66 |
| 14 | Claude Opus 4.7 (High) | anthropic | 1488.5 | votes=11413；license=Proprietary；variance=9.54 |
| 15 | Claude Opus 5 (High) | anthropic | 1487.8 | votes=12688；license=Proprietary；variance=8.77 |
| 16 | Muse Spark 1.3 (Max) | meta | 1486.4 | votes=4360；license=Proprietary；variance=19.90 |
| 17 | GPT-5.4 | openai | 1485.0 | votes=11737；license=Proprietary；variance=9.12 |
| 18 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1484.7 | votes=2218；license=MIT；variance=31.76 |
| 19 | Claude Opus 4.7 | anthropic | 1484.4 | votes=11594；license=Proprietary；variance=10.08 |
| 20 | Qwen3.5-Max-Preview | alibaba | 1483.9 | votes=3459；license=Proprietary；variance=23.93 |
| 21 | Qwen3.8-Max | alibaba | 1483.3 | votes=6088；license=Proprietary；variance=15.67 |
| 22 | Gemini 3.7 Flash (High) | google | 1481.8 | votes=5612；license=Proprietary；variance=15.89 |
| 23 | GPT-5.6 Sol (xHigh) | openai | 1481.6 | votes=7478；license=Proprietary；variance=11.15 |
| 24 | Kimi K3 (Max) | moonshot | 1479.6 | votes=7058；license=Kimi K3 license；variance=11.77 |
| 25 | Claude Opus 4.8 (High) | anthropic | 1478.9 | votes=11637；license=Proprietary；variance=8.92 |
| 26 | Gemini 3.5 Flash (High) | google | 1478.2 | votes=8570；license=Proprietary；variance=10.81 |
| 27 | MiMo-V2.6-Pro | xiaomi | 1476.5 | votes=701；license=MIT；variance=92.07 |
| 28 | Gemini 3.8 Flash (High) | google | 1476.2 | votes=10525；license=Proprietary；variance=11.84 |
| 29 | Gemini 3.6 Flash (High) | google | 1476.1 | votes=6228；license=Proprietary；variance=13.64 |
| 30 | Gemini 3 Pro | google | 1475.3 | votes=4804；license=Proprietary；variance=21.72 |
| … | *（本榜共 162 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·行业·娱乐/体育/传媒

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=industry_entertainment_and_sports_and_media, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 165 个模型，本表取 rank 最小的 165 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1504.3 | votes=1167；license=Proprietary；variance=70.83 |
| 2 | Gemini 4 Argon (High) | google | 1498.7 | votes=5577；license=Proprietary；variance=16.69 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1492.7 | votes=4256；license=Proprietary；variance=20.82 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1488.7 | votes=5118；license=Proprietary；variance=17.04 |
| 5 | Gemini 4 Hydrogen (High) | google | 1486.6 | votes=1180；license=Proprietary；variance=68.61 |
| 6 | Claude Opus 4.6 (High) | anthropic | 1482.9 | votes=16905；license=Proprietary；variance=6.25 |
| 7 | Muse Wonder (Max) | meta | 1479.5 | votes=3367；license=Proprietary；variance=23.90 |
| 8 | Claude Fable 5 (High) | anthropic | 1474.6 | votes=11685；license=Proprietary；variance=7.51 |
| 9 | Kimi K3.1 Pro (Max) | moonshot | 1470.0 | votes=936；license=Kimi K3.1 Pro License；variance=68.70 |
| 10 | Claude Opus 4.6 | anthropic | 1469.7 | votes=17790；license=Proprietary；variance=6.06 |
| 11 | Claude Opus 5 (Max) | anthropic | 1469.3 | votes=9468；license=Proprietary；variance=9.83 |
| 12 | Gemini 3.7 Flash (High) | google | 1465.4 | votes=8781；license=Proprietary；variance=10.36 |
| 13 | Qwen3.8-Max | alibaba | 1465.0 | votes=9173；license=Proprietary；variance=9.53 |
| 14 | Claude Opus 4.7 (High) | anthropic | 1464.5 | votes=13875；license=Proprietary；variance=7.72 |
| 15 | Gemini 3.8 Flash (High) | google | 1463.9 | votes=16640；license=Proprietary；variance=7.40 |
| 16 | Muse Spark 1.3 (Max) | meta | 1463.6 | votes=6897；license=Proprietary；variance=13.12 |
| 17 | Gemini 3 Pro | google | 1463.1 | votes=4850；license=Proprietary；variance=20.57 |
| 18 | Claude Opus 5 (High) | anthropic | 1463.0 | votes=19365；license=Proprietary；variance=5.48 |
| 19 | Qwen3.5-Max-Preview | alibaba | 1462.9 | votes=3292；license=Proprietary；variance=25.66 |
| 20 | Gemini 3.5 Flash (High) | google | 1462.6 | votes=11378；license=Proprietary；variance=8.20 |
| 21 | Claude Opus 4.7 | anthropic | 1462.5 | votes=14243；license=Proprietary；variance=7.71 |
| 22 | Gemini 3.1 Pro Preview | google | 1458.9 | votes=28381；license=Proprietary；variance=4.19 |
| 23 | GPT-5.6 Sol (xHigh) | openai | 1458.9 | votes=11044；license=Proprietary；variance=8.11 |
| 24 | MiMo-V2.6-Pro | xiaomi | 1458.2 | votes=948；license=MIT；variance=60.19 |
| 25 | GPT-5.5 | openai | 1457.2 | votes=16067；license=Proprietary；variance=6.29 |
| 26 | GPT-5.5 (High) | openai | 1456.2 | votes=15552；license=Proprietary；variance=6.28 |
| 27 | Gemini 3.6 Flash (High) | google | 1455.1 | votes=8931；license=Proprietary；variance=9.57 |
| 28 | Claude Sonnet 5.5 (xHigh) | anthropic | 1454.6 | votes=3774；license=Proprietary；variance=21.80 |
| 29 | Gemini 3.5 Flash (Medium) | google | 1453.4 | votes=11584；license=Proprietary；variance=7.99 |
| 30 | GPT-5.4 (High) | openai | 1453.3 | votes=12457；license=Proprietary；variance=7.91 |
| … | *（本榜共 165 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·行业·法律与政府

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=industry_legal_and_government, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 131 个模型，本表取 rank 最小的 131 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1526.6 | votes=1415；license=Proprietary；variance=65.57 |
| 2 | Muse Wonder (Max) | meta | 1525.4 | votes=845；license=Proprietary；variance=103.72 |
| 3 | Claude Opus 5 (Max) | anthropic | 1523.4 | votes=2675；license=Proprietary；variance=34.76 |
| 4 | Claude Opus 5 (High) | anthropic | 1522.2 | votes=5410；license=Proprietary；variance=18.54 |
| 5 | Claude Opus 5.5 (High) | anthropic | 1521.6 | votes=1062；license=Proprietary；variance=96.05 |
| 6 | GPT-5.5 (High) | openai | 1519.0 | votes=4608；license=Proprietary；variance=19.82 |
| 7 | Claude Opus 4.6 (High) | anthropic | 1517.0 | votes=5415；license=Proprietary；variance=19.37 |
| 8 | Claude Fable 5.1 (Max) | anthropic | 1513.6 | votes=1351；license=Proprietary；variance=69.19 |
| 9 | Claude Opus 4.6 | anthropic | 1513.6 | votes=5645；license=Proprietary；variance=17.47 |
| 10 | Muse Spark 1.2 (xHigh) | meta | 1510.7 | votes=1013；license=Proprietary；variance=99.45 |
| 11 | GPT-5.4 (High) | openai | 1510.3 | votes=4186；license=Proprietary；variance=19.44 |
| 12 | Claude Fable 5 (High) | anthropic | 1509.1 | votes=3218；license=Proprietary；variance=27.24 |
| 13 | Claude Opus 4.7 (High) | anthropic | 1508.7 | votes=4334；license=Proprietary；variance=20.34 |
| 14 | GPT-6.1 Sol (Max) | openai | 1506.0 | votes=892；license=Proprietary；variance=90.58 |
| 15 | GPT-5.6 Sol (xHigh) | openai | 1505.6 | votes=3178；license=Proprietary；variance=27.32 |
| 16 | Gemini 3 Pro | google | 1504.2 | votes=1692；license=Proprietary；variance=57.38 |
| 17 | GPT-5.5 | openai | 1502.1 | votes=4874；license=Proprietary；variance=17.04 |
| 18 | GPT-6 Astra (Max) | openai | 1501.2 | votes=1235；license=Proprietary；variance=72.68 |
| 19 | Kimi K3 (Max) | moonshot | 1500.5 | votes=2692；license=Kimi K3 license；variance=27.52 |
| 20 | Gemini 3.5 Flash (High) | google | 1499.9 | votes=3452；license=Proprietary；variance=25.75 |
| 21 | Claude Sonnet 5.5 (xHigh) | anthropic | 1499.4 | votes=947；license=Proprietary；variance=91.59 |
| 22 | GPT-5.4 | openai | 1498.2 | votes=4278；license=Proprietary；variance=20.97 |
| 23 | Gemini 3.7 Flash (High) | google | 1498.1 | votes=2461；license=Proprietary；variance=36.98 |
| 24 | Qwen3.5-Max-Preview | alibaba | 1497.8 | votes=1296；license=Proprietary；variance=66.36 |
| 25 | Claude Opus 4.7 | anthropic | 1497.5 | votes=4528；license=Proprietary；variance=23.20 |
| 26 | Claude Opus 4.8 (High) | anthropic | 1495.5 | votes=4609；license=Proprietary；variance=19.61 |
| 27 | Gemini 3.1 Pro Preview | google | 1494.7 | votes=9028；license=Proprietary；variance=11.48 |
| 28 | GPT-5.6 Terra (xHigh) | openai | 1494.6 | votes=3547；license=Proprietary；variance=23.21 |
| 29 | Muse Spark 1.3 (Max) | meta | 1494.6 | votes=1890；license=Proprietary；variance=46.90 |
| 30 | Claude Opus 4.8 | anthropic | 1493.4 | votes=4665；license=Proprietary；variance=18.30 |
| … | *（本榜共 131 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·行业·生命/物理/社会科学

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=industry_life_and_physical_and_social_science, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 153 个模型，本表取 rank 最小的 153 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1531.1 | votes=3181；license=Proprietary；variance=28.19 |
| 2 | Claude Fable 5.1 (Max) | anthropic | 1529.8 | votes=3039；license=Proprietary；variance=28.39 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1529.7 | votes=2365；license=Proprietary；variance=36.92 |
| 4 | Claude Opus 5 (Max) | anthropic | 1529.3 | votes=5377；license=Proprietary；variance=16.47 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1521.2 | votes=11461；license=Proprietary；variance=9.12 |
| 6 | Gemini 4 Hydrogen (High) | google | 1519.1 | votes=646；license=Proprietary；variance=102.11 |
| 7 | Muse Wonder (Max) | meta | 1518.5 | votes=1900；license=Proprietary；variance=41.66 |
| 8 | Claude Opus 5 (High) | anthropic | 1513.0 | votes=11379；license=Proprietary；variance=8.87 |
| 9 | Qwen3.5-Max-Preview | alibaba | 1513.0 | votes=2817；license=Proprietary；variance=27.35 |
| 10 | Claude Fable 5 (High) | anthropic | 1512.5 | votes=6686；license=Proprietary；variance=12.04 |
| 11 | Claude Opus 4.6 | anthropic | 1512.3 | votes=12151；license=Proprietary；variance=8.82 |
| 12 | Qwen3.8-Max | alibaba | 1512.1 | votes=5108；license=Proprietary；variance=15.74 |
| 13 | Gemini 3.7 Flash (High) | google | 1510.0 | votes=5114；license=Proprietary；variance=18.23 |
| 14 | Kimi K3.1 Pro (Max) | moonshot | 1508.3 | votes=523；license=Kimi K3.1 Pro License；variance=124.68 |
| 15 | GPT-5.5 | openai | 1506.3 | votes=10317；license=Proprietary；variance=9.01 |
| 16 | Muse Spark 1.3 (Max) | meta | 1506.3 | votes=3878；license=Proprietary；variance=21.36 |
| 17 | Gemini 3.8 Flash (High) | google | 1506.1 | votes=9674；license=Proprietary；variance=11.41 |
| 18 | GPT-5.5 (High) | openai | 1505.8 | votes=10089；license=Proprietary；variance=9.59 |
| 19 | Claude Opus 4.7 (High) | anthropic | 1505.1 | votes=9529；license=Proprietary；variance=10.75 |
| 20 | Kimi K3 (Max) | moonshot | 1503.2 | votes=5856；license=Kimi K3 license；variance=13.07 |
| 21 | Gemini 3.5 Flash (High) | google | 1503.2 | votes=7204；license=Proprietary；variance=12.71 |
| 22 | Muse Spark 1.2 (xHigh) | meta | 1500.5 | votes=2237；license=Proprietary；variance=37.34 |
| 23 | Claude Opus 4.7 | anthropic | 1500.0 | votes=9695；license=Proprietary；variance=10.88 |
| 24 | Gemini 3 Pro | google | 1499.6 | votes=4204；license=Proprietary；variance=23.14 |
| 25 | GPT-5.4 (High) | openai | 1499.1 | votes=8877；license=Proprietary；variance=10.16 |
| 26 | GLM-5.3 (Max) | zai | 1498.1 | votes=4766；license=MIT；variance=17.73 |
| 27 | Claude Opus 4.8 (High) | anthropic | 1497.2 | votes=9346；license=Proprietary；variance=10.04 |
| 28 | Gemini 3.5 Flash (Medium) | google | 1495.3 | votes=6996；license=Proprietary；variance=11.93 |
| 29 | Gemini 3.1 Pro Preview | google | 1494.6 | votes=19016；license=Proprietary；variance=5.77 |
| 30 | GPT-6.1 Sol (Max) | openai | 1494.5 | votes=2074；license=Proprietary；variance=37.45 |
| … | *（本榜共 153 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·行业·数学

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=industry_mathematical, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 116 个模型，本表取 rank 最小的 116 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5 (High) | anthropic | 1520.3 | votes=3455；license=Proprietary；variance=22.18 |
| 2 | Gemini 4 Argon (High) | google | 1511.2 | votes=951；license=Proprietary；variance=92.80 |
| 3 | Claude Opus 5 (Max) | anthropic | 1509.7 | votes=1663；license=Proprietary；variance=42.36 |
| 4 | Claude Opus 4.6 (High) | anthropic | 1505.3 | votes=3401；license=Proprietary；variance=24.52 |
| 5 | Claude Opus 5.5 (High) | anthropic | 1503.5 | votes=707；license=Proprietary；variance=117.21 |
| 6 | Claude Fable 5.1 (Max) | anthropic | 1501.0 | votes=906；license=Proprietary；variance=83.98 |
| 7 | Claude Opus 4.6 | anthropic | 1499.9 | votes=3928；license=Proprietary；variance=22.68 |
| 8 | GPT-5.4 (High) | openai | 1497.6 | votes=2810；license=Proprietary；variance=28.06 |
| 9 | Claude Fable 5 (High) | anthropic | 1495.0 | votes=2201；license=Proprietary；variance=34.79 |
| 10 | GPT-5.5 (High) | openai | 1492.2 | votes=3228；license=Proprietary；variance=24.09 |
| 11 | Gemini 3.8 Flash (High) | google | 1491.3 | votes=3058；license=Proprietary；variance=32.56 |
| 12 | GPT-5.6 Sol (xHigh) | openai | 1489.4 | votes=2016；license=Proprietary；variance=35.31 |
| 13 | Claude Opus 4.7 (High) | anthropic | 1488.3 | votes=2930；license=Proprietary；variance=30.59 |
| 14 | Kimi K3 (Max) | moonshot | 1488.0 | votes=1751；license=Kimi K3 license；variance=44.16 |
| 15 | ERNIE 5.1 | baidu | 1485.5 | votes=1684；license=Proprietary；variance=44.66 |
| 16 | Muse Spark 1.3 (Max) | meta | 1485.4 | votes=1257；license=Proprietary；variance=53.67 |
| 17 | GPT-5.5 | openai | 1484.6 | votes=3291；license=Proprietary；variance=25.04 |
| 18 | GPT-6 Astra (Max) | openai | 1484.0 | votes=813；license=Proprietary；variance=98.80 |
| 19 | Claude Opus 4.8 (High) | anthropic | 1483.6 | votes=2951；license=Proprietary；variance=26.97 |
| 20 | Gemini 3.5 Flash (Medium) | google | 1483.1 | votes=2203；license=Proprietary；variance=35.03 |
| 21 | GPT-5.6 Terra (xHigh) | openai | 1482.6 | votes=2292；license=Proprietary；variance=32.90 |
| 22 | MiMo-V2.5-Pro | xiaomi | 1482.5 | votes=3428；license=MIT；variance=22.00 |
| 23 | Grok 4.5 | xai | 1482.4 | votes=1784；license=Proprietary；variance=47.06 |
| 24 | Claude Opus 4.7 | anthropic | 1482.2 | votes=3145；license=Proprietary；variance=27.61 |
| 25 | Claude Opus 4.8 | anthropic | 1481.9 | votes=3050；license=Proprietary；variance=27.28 |
| 26 | Gemini 3.7 Flash (High) | google | 1481.8 | votes=1743；license=Proprietary；variance=41.98 |
| 27 | Gemini 3.6 Flash (High) | google | 1480.3 | votes=1770；license=Proprietary；variance=38.74 |
| 28 | GLM-5.3 (Max) | zai | 1477.4 | votes=1334；license=MIT；variance=61.53 |
| 29 | GLM-5.3-Flash | zai | 1476.9 | votes=2341；license=MIT；variance=36.08 |
| 30 | Kimi K2.6 | moonshot | 1476.5 | votes=1805；license=Modified MIT；variance=43.33 |
| … | *（本榜共 116 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·行业·医疗健康

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=industry_medicine_and_healthcare, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 127 个模型，本表取 rank 最小的 127 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1535.2 | votes=1184；license=Proprietary；variance=77.84 |
| 2 | Claude Opus 5 (Max) | anthropic | 1527.6 | votes=2363；license=Proprietary；variance=34.93 |
| 3 | Qwen3.5-Max-Preview | alibaba | 1524.1 | votes=1206；license=Proprietary；variance=70.03 |
| 4 | Claude Opus 5.5 (High) | anthropic | 1523.9 | votes=878；license=Proprietary；variance=102.91 |
| 5 | Claude Fable 5.1 (Max) | anthropic | 1522.9 | votes=1300；license=Proprietary；variance=61.08 |
| 6 | Qwen3.8-Max | alibaba | 1519.9 | votes=2035；license=Proprietary；variance=39.49 |
| 7 | Gemini 3 Pro | google | 1518.3 | votes=1465；license=Proprietary；variance=59.80 |
| 8 | Claude Opus 4.6 (High) | anthropic | 1518.1 | votes=4900；license=Proprietary；variance=18.91 |
| 9 | Claude Opus 5 (High) | anthropic | 1516.8 | votes=4710；license=Proprietary；variance=17.77 |
| 10 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1516.2 | votes=817；license=MIT；variance=117.93 |
| 11 | Kimi K3 (Max) | moonshot | 1514.4 | votes=2343；license=Kimi K3 license；variance=29.20 |
| 12 | Claude Opus 4.7 | anthropic | 1513.7 | votes=4067；license=Proprietary；variance=23.93 |
| 13 | Claude Opus 4.6 | anthropic | 1512.7 | votes=5193；license=Proprietary；variance=17.00 |
| 14 | Claude Opus 4.7 (High) | anthropic | 1510.6 | votes=3986；license=Proprietary；variance=20.27 |
| 15 | Muse Spark 1.3 (Max) | meta | 1507.2 | votes=1512；license=Proprietary；variance=57.65 |
| 16 | Gemini 3.8 Flash (High) | google | 1505.5 | votes=3820；license=Proprietary；variance=23.04 |
| 17 | Claude Fable 5 (High) | anthropic | 1505.4 | votes=2771；license=Proprietary；variance=28.24 |
| 18 | Gemini 3.5 Flash (High) | google | 1504.7 | votes=3011；license=Proprietary；variance=28.45 |
| 19 | GPT-5.5 (High) | openai | 1502.6 | votes=4297；license=Proprietary；variance=18.20 |
| 20 | ERNIE 5.1 | baidu | 1502.5 | votes=2361；license=Proprietary；variance=37.39 |
| 21 | Gemini 3.7 Flash (High) | google | 1501.6 | votes=2103；license=Proprietary；variance=44.39 |
| 22 | GPT-5.4 (High) | openai | 1501.1 | votes=3827；license=Proprietary；variance=20.42 |
| 23 | Gemini 2.5 Pro | google | 1500.9 | votes=2612；license=Proprietary；variance=29.86 |
| 24 | GLM-5.3 (Max) | zai | 1500.9 | votes=1943；license=MIT；variance=40.14 |
| 25 | MiMo-V2.5-Pro | xiaomi | 1500.5 | votes=4445；license=MIT；variance=18.52 |
| 26 | Claude Opus 4.8 (High) | anthropic | 1500.3 | votes=4051；license=Proprietary；variance=21.17 |
| 27 | GPT-5.5 | openai | 1500.2 | votes=4373；license=Proprietary；variance=18.69 |
| 28 | Gemini 3.5 Flash (Medium) | google | 1499.3 | votes=2887；license=Proprietary；variance=27.10 |
| 29 | Muse Spark 1.1 | meta | 1498.6 | votes=2870；license=Proprietary；variance=29.81 |
| 30 | Gemini 3.1 Pro Preview | google | 1498.4 | votes=8124；license=Proprietary；variance=11.09 |
| … | *（本榜共 127 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·行业·软件与 IT 服务

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=industry_software_and_it_services, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 178 个模型，本表取 rank 最小的 178 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1546.6 | votes=1580；license=Proprietary；variance=48.47 |
| 2 | Claude Opus 5.5 (High) | anthropic | 1543.6 | votes=5301；license=Proprietary；variance=17.00 |
| 3 | Gemini 4 Argon (High) | google | 1536.1 | votes=7224；license=Proprietary；variance=13.06 |
| 4 | Claude Opus 4.6 | anthropic | 1532.9 | votes=33241；license=Proprietary；variance=3.94 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1532.8 | votes=30539；license=Proprietary；variance=4.17 |
| 6 | Claude Fable 5.1 (Max) | anthropic | 1531.6 | votes=6693；license=Proprietary；variance=13.20 |
| 7 | MiMo-V2.6-Pro | xiaomi | 1530.8 | votes=1621；license=MIT；variance=42.11 |
| 8 | Muse Wonder (Max) | meta | 1529.5 | votes=4533；license=Proprietary；variance=19.13 |
| 9 | Claude Opus 5 (Max) | anthropic | 1527.0 | votes=12838；license=Proprietary；variance=7.81 |
| 10 | Gemini 4 Hydrogen (High) | google | 1526.1 | votes=1556；license=Proprietary；variance=44.68 |
| 11 | Kimi K3.1 Pro (Max) | moonshot | 1523.5 | votes=1408；license=Kimi K3.1 Pro License；variance=47.80 |
| 12 | GPT-5.5 (High) | openai | 1522.5 | votes=26622；license=Proprietary；variance=4.46 |
| 13 | Claude Fable 5 (High) | anthropic | 1520.4 | votes=16778；license=Proprietary；variance=6.16 |
| 14 | Claude Opus 4.7 (High) | anthropic | 1519.5 | votes=25293；license=Proprietary；variance=5.20 |
| 15 | GPT-5.4 (High) | openai | 1519.2 | votes=24294；license=Proprietary；variance=4.94 |
| 16 | Claude Opus 5 (High) | anthropic | 1518.6 | votes=27052；license=Proprietary；variance=5.01 |
| 17 | Muse Spark 1.3 (Max) | meta | 1518.6 | votes=9857；license=Proprietary；variance=10.11 |
| 18 | GPT-5.6 Sol (xHigh) | openai | 1517.5 | votes=16803；license=Proprietary；variance=6.22 |
| 19 | Muse Spark 1.2 (xHigh) | meta | 1516.7 | votes=5690；license=Proprietary；variance=14.85 |
| 20 | GPT-5.5 | openai | 1516.5 | votes=27423；license=Proprietary；variance=4.42 |
| 21 | Qwen3.7-Max-Preview | alibaba | 1516.1 | votes=1598；license=Proprietary；variance=50.58 |
| 22 | GPT-6 Astra (Max) | openai | 1514.7 | votes=6670；license=Proprietary；variance=13.06 |
| 23 | Claude Sonnet 5.5 (xHigh) | anthropic | 1514.6 | votes=4888；license=Proprietary；variance=17.82 |
| 24 | GPT-6.1 Sol (Max) | openai | 1513.4 | votes=4619；license=Proprietary；variance=17.95 |
| 25 | Claude Opus 4.7 | anthropic | 1513.3 | votes=25628；license=Proprietary；variance=5.23 |
| 26 | Kimi K3 (Max) | moonshot | 1511.5 | votes=15453；license=Kimi K3 license；variance=6.26 |
| 27 | GPT-5.4 | openai | 1511.3 | votes=25699；license=Proprietary；variance=5.00 |
| 28 | GPT-5.6 Terra (xHigh) | openai | 1511.1 | votes=18651；license=Proprietary；variance=5.49 |
| 29 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1510.3 | votes=5292；license=MIT；variance=15.41 |
| 30 | GPT-6 Luna (Max) | openai | 1509.9 | votes=38299；license=Proprietary；variance=5.65 |
| … | *（本榜共 178 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·事实性·行业·写作/文学/语言

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_factuality, category=industry_writing_and_literature_and_language, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 170 个模型，本表取 rank 最小的 170 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1522.4 | votes=1262；license=Proprietary；variance=62.97 |
| 2 | Claude Opus 5.5 (High) | anthropic | 1511.7 | votes=4817；license=Proprietary；variance=18.29 |
| 3 | Gemini 4 Argon (High) | google | 1509.6 | votes=6273；license=Proprietary；variance=14.01 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1502.0 | votes=5948；license=Proprietary；variance=14.45 |
| 5 | Claude Fable 5 (High) | anthropic | 1489.6 | votes=12669；license=Proprietary；variance=6.71 |
| 6 | Claude Opus 4.6 (High) | anthropic | 1489.4 | votes=19458；license=Proprietary；variance=5.23 |
| 7 | Muse Wonder (Max) | meta | 1487.2 | votes=3855；license=Proprietary；variance=20.17 |
| 8 | Gemini 4 Hydrogen (High) | google | 1485.6 | votes=1390；license=Proprietary；variance=53.74 |
| 9 | Claude Opus 5 (Max) | anthropic | 1484.8 | votes=10314；license=Proprietary；variance=8.34 |
| 10 | Claude Opus 4.6 | anthropic | 1481.2 | votes=19882；license=Proprietary；variance=5.12 |
| 11 | Claude Opus 4.7 (High) | anthropic | 1480.7 | votes=15378；license=Proprietary；variance=6.72 |
| 12 | Gemini 3.5 Flash (High) | google | 1477.3 | votes=12213；license=Proprietary；variance=7.82 |
| 13 | Gemini 3 Pro | google | 1475.8 | votes=6081；license=Proprietary；variance=16.16 |
| 14 | Gemini 3.7 Flash (High) | google | 1475.5 | votes=9302；license=Proprietary；variance=9.14 |
| 15 | Claude Opus 5 (High) | anthropic | 1474.5 | votes=20988；license=Proprietary；variance=4.83 |
| 16 | Gemini 3.8 Flash (High) | google | 1473.4 | votes=18290；license=Proprietary；variance=6.28 |
| 17 | Qwen3.8-Max | alibaba | 1472.1 | votes=9865；license=Proprietary；variance=8.61 |
| 18 | Claude Opus 4.7 | anthropic | 1471.6 | votes=15745；license=Proprietary；variance=6.39 |
| 19 | Gemini 3.1 Pro Preview | google | 1470.3 | votes=31481；license=Proprietary；variance=3.41 |
| 20 | GPT-5.5 (High) | openai | 1470.0 | votes=17108；license=Proprietary；variance=5.50 |
| 21 | Claude Sonnet 5.5 (xHigh) | anthropic | 1469.6 | votes=4247；license=Proprietary；variance=19.08 |
| 22 | Kimi K3.1 Pro (Max) | moonshot | 1469.5 | votes=1197；license=Kimi K3.1 Pro License；variance=52.55 |
| 23 | GPT-5.5 | openai | 1469.1 | votes=17449；license=Proprietary；variance=5.41 |
| 24 | Qwen3.5-Max-Preview | alibaba | 1468.8 | votes=4031；license=Proprietary；variance=20.94 |
| 25 | GPT-5.6 Sol (xHigh) | openai | 1468.7 | votes=11950；license=Proprietary；variance=7.03 |
| 26 | Muse Spark 1.3 (Max) | meta | 1468.7 | votes=7680；license=Proprietary；variance=10.95 |
| 27 | Claude Opus 4.8 (High) | anthropic | 1467.1 | votes=16750；license=Proprietary；variance=5.65 |
| 28 | Gemini 3.6 Flash (High) | google | 1464.0 | votes=9511；license=Proprietary；variance=9.07 |
| 29 | GPT-5.4 (High) | openai | 1464.0 | votes=14522；license=Proprietary；variance=6.51 |
| 30 | Kimi K3 (Max) | moonshot | 1463.5 | votes=11189；license=Kimi K3 license；variance=7.11 |
| … | *（本榜共 170 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文档处理·综合(Overall)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=document, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 46 个模型，本表取 rank 最小的 46 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.1 (Max) | anthropic | 1514.8 | votes=1453；license=Proprietary；variance=59.73 |
| 2 | Claude Opus 5 (High) | anthropic | 1508.7 | votes=16189；license=Proprietary；variance=8.27 |
| 3 | Claude Opus 4.6 (High) | anthropic | 1507.6 | votes=29456；license=Proprietary；variance=10.52 |
| 4 | Claude Opus 4.6 | anthropic | 1506.2 | votes=47264；license=Proprietary；variance=7.10 |
| 5 | Claude Fable 5 (High) | anthropic | 1496.6 | votes=12357；license=Proprietary；variance=11.50 |
| 6 | Claude Opus 4.7 (High) | anthropic | 1495.7 | votes=23327；license=Proprietary；variance=10.73 |
| 7 | Claude Opus 4.7 | anthropic | 1494.8 | votes=23628；license=Proprietary；variance=10.62 |
| 8 | GPT-5.5 (High) | openai | 1484.3 | votes=27324；license=Proprietary；variance=7.45 |
| 9 | Gemini 3.8 Flash (High) | google | 1481.9 | votes=6950；license=Proprietary；variance=16.41 |
| 10 | Claude Sonnet 4.6 | anthropic | 1481.9 | votes=61055；license=Proprietary；variance=8.91 |
| 11 | GPT-5.5 | openai | 1480.9 | votes=27751；license=Proprietary；variance=7.33 |
| 12 | GPT-5.6 Sol (xHigh) | openai | 1480.0 | votes=9649；license=Proprietary；variance=12.03 |
| 13 | Gemini 3.7 Flash (High) | google | 1476.5 | votes=7680；license=Proprietary；variance=15.04 |
| 14 | Claude Opus 4.8 (High) | anthropic | 1474.6 | votes=12069；license=Proprietary；variance=12.22 |
| 15 | GPT-5.4 | openai | 1472.9 | votes=35183；license=Proprietary；variance=9.25 |
| 16 | Muse Spark 1.3 (Max) | meta | 1472.9 | votes=7205；license=Proprietary；variance=15.74 |
| 17 | GPT-5.6 Terra (xHigh) | openai | 1467.7 | votes=11412；license=Proprietary；variance=10.76 |
| 18 | GPT-6 Astra (Max) | openai | 1467.3 | votes=5723；license=Proprietary；variance=19.19 |
| 19 | Claude Opus 4.5 (20251101) | anthropic | 1465.7 | votes=8304；license=Proprietary；variance=27.14 |
| 20 | Claude Opus 4.8 | anthropic | 1465.1 | votes=14729；license=Proprietary；variance=10.50 |
| 21 | Muse Spark 1.1 | meta | 1463.5 | votes=8934；license=Proprietary；variance=13.10 |
| 22 | Gemini 3.5 Flash (High) | google | 1461.8 | votes=4248；license=Proprietary；variance=21.82 |
| 23 | Gemini 3.5 Flash (Medium) | google | 1460.6 | votes=6835；license=Proprietary；variance=15.75 |
| 24 | Claude Sonnet 5 (High) | anthropic | 1459.5 | votes=11044；license=Proprietary；variance=11.23 |
| 25 | Gemini 3.6 Flash (High) | google | 1456.1 | votes=3031；license=Proprietary；variance=29.79 |
| 26 | GPT-5.6 Luna (xHigh) | openai | 1453.8 | votes=8832；license=Proprietary；variance=12.84 |
| 27 | Grok 4.5 | xai | 1451.5 | votes=7447；license=Proprietary；variance=14.94 |
| 28 | Kimi K2.6 | moonshot | 1450.4 | votes=11809；license=Modified MIT；variance=14.81 |
| 29 | Claude Sonnet 4.5 (20250929) | anthropic | 1449.3 | votes=32916；license=Proprietary；variance=9.61 |
| 30 | Muse Spark | meta | 1443.6 | votes=1116；license=Proprietary；variance=85.41 |
| … | *（本榜共 46 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文档·风格控制·综合(Overall)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=document_style_control, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 46 个模型，本表取 rank 最小的 46 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5 (High) | anthropic | 1500.1 | votes=12357；license=Proprietary；variance=11.68 |
| 2 | Claude Fable 5.1 (Max) | anthropic | 1498.4 | votes=1453；license=Proprietary；variance=60.35 |
| 3 | Claude Opus 4.6 (High) | anthropic | 1496.9 | votes=29456；license=Proprietary；variance=10.70 |
| 4 | Claude Opus 4.6 | anthropic | 1495.6 | votes=47264；license=Proprietary；variance=7.31 |
| 5 | Claude Opus 4.7 | anthropic | 1494.4 | votes=23628；license=Proprietary；variance=10.61 |
| 6 | Claude Opus 4.7 (High) | anthropic | 1494.3 | votes=23327；license=Proprietary；variance=10.89 |
| 7 | GPT-5.6 Sol (xHigh) | openai | 1486.5 | votes=9649；license=Proprietary；variance=12.33 |
| 8 | Claude Opus 5 (High) | anthropic | 1485.9 | votes=16189；license=Proprietary；variance=8.60 |
| 9 | Claude Opus 4.8 (High) | anthropic | 1485.4 | votes=12069；license=Proprietary；variance=12.36 |
| 10 | GPT-5.5 (High) | openai | 1481.4 | votes=27324；license=Proprietary；variance=7.72 |
| 11 | Muse Spark 1.1 | meta | 1479.8 | votes=8934；license=Proprietary；variance=13.50 |
| 12 | GPT-5.5 | openai | 1479.2 | votes=27751；license=Proprietary；variance=7.61 |
| 13 | Claude Sonnet 4.6 | anthropic | 1478.1 | votes=61055；license=Proprietary；variance=9.07 |
| 14 | Claude Opus 4.8 | anthropic | 1476.1 | votes=14729；license=Proprietary；variance=10.64 |
| 15 | GPT-5.6 Terra (xHigh) | openai | 1474.2 | votes=11412；license=Proprietary；variance=11.04 |
| 16 | Muse Spark 1.3 (Max) | meta | 1474.1 | votes=7205；license=Proprietary；variance=16.03 |
| 17 | GPT-6 Astra (Max) | openai | 1473.9 | votes=5723；license=Proprietary；variance=19.40 |
| 18 | GPT-5.4 | openai | 1471.4 | votes=35183；license=Proprietary；variance=9.80 |
| 19 | Gemini 3.8 Flash (High) | google | 1469.4 | votes=6950；license=Proprietary；variance=16.76 |
| 20 | Claude Sonnet 5 (High) | anthropic | 1468.9 | votes=11044；license=Proprietary；variance=11.34 |
| 21 | Gemini 3.7 Flash (High) | google | 1467.9 | votes=7680；license=Proprietary；variance=15.34 |
| 22 | Claude Opus 4.5 (20251101) | anthropic | 1467.5 | votes=8304；license=Proprietary；variance=27.03 |
| 23 | Muse Spark | meta | 1466.7 | votes=1116；license=Proprietary；variance=85.78 |
| 24 | Grok 4.5 | xai | 1466.2 | votes=7447；license=Proprietary；variance=15.35 |
| 25 | GPT-5.6 Luna (xHigh) | openai | 1460.2 | votes=8832；license=Proprietary；variance=13.49 |
| 26 | GPT-5.5 Instant | openai | 1460.2 | votes=8834；license=Proprietary；variance=18.53 |
| 27 | Gemini 3.1 Pro Preview | google | 1459.0 | votes=52244；license=Proprietary；variance=7.17 |
| 28 | Gemini 3.5 Flash (Medium) | google | 1458.7 | votes=6835；license=Proprietary；variance=15.97 |
| 29 | Gemini 3.5 Flash (High) | google | 1455.3 | votes=4248；license=Proprietary；variance=22.14 |
| 30 | Gemini 3.6 Flash (High) | google | 1454.2 | votes=3031；license=Proprietary；variance=30.31 |
| … | *（本榜共 46 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 搜索/联网·综合(Overall)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=search, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 42 个模型，本表取 rank 最小的 42 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.8-Max | alibaba | 1259.8 | votes=1998；license=Proprietary；variance=48.14 |
| 2 | GPT-5.6 Sol (xHigh) | openai | 1257.8 | votes=62364；license=Proprietary；variance=10.82 |
| 3 | Claude Opus 4.6 (Search) | anthropic | 1251.7 | votes=166732；license=Proprietary；variance=5.61 |
| 4 | GPT-5.5 (Search) | openai | 1245.9 | votes=121489；license=Proprietary；variance=6.96 |
| 5 | Claude Opus 5 (High) | anthropic | 1239.0 | votes=34000；license=Proprietary；variance=12.03 |
| 6 | Claude Fable 5.1 (High) | anthropic | 1237.3 | votes=33769；license=Proprietary；variance=12.37 |
| 7 | GPT-6 Astra (Max) | openai | 1230.8 | votes=17456；license=Proprietary；variance=16.13 |
| 8 | GPT-6.1 Sol (Max) | openai | 1230.4 | votes=26556；license=Proprietary；variance=15.82 |
| 9 | Claude Opus 4.7 | anthropic | 1230.1 | votes=121890；license=Proprietary；variance=6.47 |
| 10 | Claude Fable 5 (High) | anthropic | 1228.2 | votes=69528；license=Proprietary；variance=11.49 |
| 11 | ERNIE 5.1 | baidu | 1226.8 | votes=3925；license=Proprietary；variance=23.93 |
| 12 | Claude Sonnet 4.6 (Search) | anthropic | 1220.6 | votes=167499；license=Proprietary；variance=5.58 |
| 13 | Grok 4.5 | xai | 1215.8 | votes=105282；license=Proprietary；variance=8.60 |
| 14 | Claude Opus 5.5 (Medium) | anthropic | 1213.3 | votes=31730；license=Proprietary；variance=11.97 |
| 15 | Gemini 3.1 Pro (Grounding) | google | 1210.4 | votes=171494；license=Proprietary；variance=5.55 |
| 16 | GPT-5.2 (Search) | openai | 1207.1 | votes=54658；license=Proprietary；variance=8.23 |
| 17 | Gemini 3 Pro (Grounding) | google | 1206.6 | votes=38324；license=Proprietary；variance=8.02 |
| 18 | Grok 4.20 Multi-Agent Beta (0309) | xai | 1205.2 | votes=121069；license=Proprietary；variance=8.01 |
| 19 | Claude Opus 4.8 | anthropic | 1202.4 | votes=101197；license=Proprietary；variance=8.64 |
| 20 | GPT-5.1 (Search) | openai | 1199.4 | votes=61989；license=Proprietary；variance=7.22 |
| 21 | GPT-5.4 (Search) | openai | 1198.0 | votes=121580；license=Proprietary；variance=8.05 |
| 22 | Gemini 3 Flash (Grounding) | google | 1195.6 | votes=189590；license=Proprietary；variance=5.07 |
| 23 | Grok 4.20 Beta 1 | xai | 1190.9 | votes=55902；license=Proprietary；variance=9.52 |
| 24 | Claude Sonnet 5 (Search) | anthropic | 1187.7 | votes=71297；license=Proprietary；variance=10.79 |
| 25 | Claude Opus 4.5 (Search) | anthropic | 1179.2 | votes=63904；license=Proprietary；variance=8.36 |
| 26 | GPT-6 Sol (Max) | openai | 1174.5 | votes=13499；license=Proprietary；variance=14.46 |
| 27 | GPT-5.2 (Search, Non-Reasoning) | openai | 1171.9 | votes=78443；license=Proprietary；variance=8.15 |
| 28 | Grok 4.1 Fast (Search) | xai | 1171.6 | votes=84455；license=Proprietary；variance=6.53 |
| 29 | Grok 4 Fast (Search) | xai | 1170.6 | votes=42640；license=Proprietary；variance=5.80 |
| 30 | Grok 4.3 | xai | 1166.4 | votes=122703；license=Proprietary；variance=6.10 |
| … | *（本榜共 42 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 搜索·事实性·综合(Overall)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=search_factuality, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 40 个模型，本表取 rank 最小的 40 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-5.6 Sol (xHigh) | openai | 1249.5 | votes=62364；license=Proprietary；variance=6.35 |
| 2 | GPT-5.5 (Search) | openai | 1246.3 | votes=121446；license=Proprietary；variance=4.38 |
| 3 | Qwen3.8-Max | alibaba | 1242.9 | votes=1998；license=Proprietary；variance=39.68 |
| 4 | GPT-6 Astra (Max) | openai | 1238.7 | votes=17456；license=Proprietary；variance=10.67 |
| 5 | GPT-6.1 Sol (Max) | openai | 1236.5 | votes=26556；license=Proprietary；variance=10.58 |
| 6 | Claude Opus 4.6 (Search) | anthropic | 1227.4 | votes=166684；license=Proprietary；variance=2.91 |
| 7 | GPT-5.2 (Search) | openai | 1224.0 | votes=54492；license=Proprietary；variance=4.09 |
| 8 | Grok 4.5 | xai | 1220.0 | votes=105282；license=Proprietary；variance=4.78 |
| 9 | Claude Fable 5.1 (High) | anthropic | 1214.4 | votes=33769；license=Proprietary；variance=8.13 |
| 10 | ERNIE 5.1 | baidu | 1213.8 | votes=3925；license=Proprietary；variance=21.85 |
| 11 | Claude Opus 5 (High) | anthropic | 1213.5 | votes=34000；license=Proprietary；variance=8.10 |
| 12 | GPT-5.4 (Search) | openai | 1212.1 | votes=121523；license=Proprietary；variance=3.98 |
| 13 | Claude Fable 5 (High) | anthropic | 1211.8 | votes=69528；license=Proprietary；variance=6.81 |
| 14 | Claude Opus 4.7 | anthropic | 1210.7 | votes=121856；license=Proprietary；variance=3.92 |
| 15 | Claude Opus 5.5 (Medium) | anthropic | 1206.2 | votes=31730；license=Proprietary；variance=8.41 |
| 16 | GPT-5.1 (Search) | openai | 1203.5 | votes=61816；license=Proprietary；variance=4.39 |
| 17 | Claude Sonnet 4.6 (Search) | anthropic | 1202.0 | votes=167446；license=Proprietary；variance=3.24 |
| 18 | GPT-6 Sol (Max) | openai | 1199.4 | votes=13499；license=Proprietary；variance=9.29 |
| 19 | GPT-5.2 (Search, Non-Reasoning) | openai | 1198.6 | votes=78257；license=Proprietary；variance=2.92 |
| 20 | Grok 4.20 Multi-Agent Beta (0309) | xai | 1198.1 | votes=121017；license=Proprietary；variance=4.75 |
| 21 | Gemini 3.1 Pro (Grounding) | google | 1197.5 | votes=171438；license=Proprietary；variance=3.32 |
| 22 | Grok 4.20 Beta 1 | xai | 1196.0 | votes=55732；license=Proprietary；variance=5.32 |
| 23 | Claude Opus 4.8 | anthropic | 1195.4 | votes=101197；license=Proprietary；variance=5.44 |
| 24 | Gemini 3 Pro (Grounding) | google | 1193.3 | votes=38196；license=Proprietary；variance=6.15 |
| 25 | GPT-6 Luna (Max) | openai | 1185.6 | votes=46776；license=Proprietary；variance=6.69 |
| 26 | Claude Opus 4.5 (Search) | anthropic | 1180.4 | votes=63719；license=Proprietary；variance=5.04 |
| 27 | Gemini 3 Flash (Grounding) | google | 1179.5 | votes=189410；license=Proprietary；variance=3.21 |
| 28 | Claude Sonnet 5 (Search) | anthropic | 1178.8 | votes=71297；license=Proprietary；variance=6.50 |
| 29 | Grok 4.3 | xai | 1175.2 | votes=122703；license=Proprietary；variance=3.83 |
| 30 | Gemini 2.5 Pro (Grounding) | google | 1163.0 | votes=68256；license=Proprietary；variance=3.32 |
| … | *（本榜共 40 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 搜索·风格控制·综合(Overall)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=search_style_control, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 42 个模型，本表取 rank 最小的 42 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-5.6 Sol (xHigh) | openai | 1255.4 | votes=62364；license=Proprietary；variance=11.46 |
| 2 | GPT-6.1 Sol (Max) | openai | 1248.5 | votes=26556；license=Proprietary；variance=16.55 |
| 3 | GPT-6 Astra (Max) | openai | 1244.8 | votes=17456；license=Proprietary；variance=16.92 |
| 4 | GPT-6 Sol (Max) | openai | 1229.0 | votes=13499；license=Proprietary；variance=15.86 |
| 5 | Claude Fable 5 (High) | anthropic | 1228.6 | votes=69528；license=Proprietary；variance=11.79 |
| 6 | Qwen3.8-Max | alibaba | 1227.2 | votes=1998；license=Proprietary；variance=48.54 |
| 7 | Claude Fable 5.1 (High) | anthropic | 1226.8 | votes=33769；license=Proprietary；variance=12.70 |
| 8 | GPT-5.5 (Search) | openai | 1226.0 | votes=121489；license=Proprietary；variance=7.24 |
| 9 | Claude Opus 4.6 (Search) | anthropic | 1221.7 | votes=166732；license=Proprietary；variance=5.94 |
| 10 | Claude Opus 5 (High) | anthropic | 1213.3 | votes=34000；license=Proprietary；variance=12.10 |
| 11 | Claude Opus 5.5 (Medium) | anthropic | 1213.0 | votes=31730；license=Proprietary；variance=12.04 |
| 12 | GPT-6 Luna (Max) | openai | 1211.0 | votes=46776；license=Proprietary；variance=13.21 |
| 13 | Claude Opus 4.7 | anthropic | 1209.8 | votes=121890；license=Proprietary；variance=6.68 |
| 14 | Gemini 3.1 Pro (Grounding) | google | 1208.5 | votes=171494；license=Proprietary；variance=5.83 |
| 15 | Grok 4.20 Multi-Agent Beta (0309) | xai | 1207.0 | votes=121069；license=Proprietary；variance=8.36 |
| 16 | Grok 4.5 | xai | 1205.4 | votes=105282；license=Proprietary；variance=8.70 |
| 17 | Claude Sonnet 4.6 (Search) | anthropic | 1201.2 | votes=167499；license=Proprietary；variance=6.04 |
| 18 | Gemini 3 Pro (Grounding) | google | 1200.9 | votes=38324；license=Proprietary；variance=8.10 |
| 19 | Grok 4.20 Beta 1 | xai | 1199.9 | votes=55902；license=Proprietary；variance=9.82 |
| 20 | o3 (Search) | openai | 1197.2 | votes=20655；license=Proprietary；variance=12.19 |
| 21 | Grok 4.1 Fast (Search) | xai | 1196.0 | votes=84455；license=Proprietary；variance=6.88 |
| 22 | GPT-5.4 (Search) | openai | 1195.5 | votes=121580；license=Proprietary；variance=8.62 |
| 23 | Claude Opus 4.8 | anthropic | 1193.9 | votes=101197；license=Proprietary；variance=8.71 |
| 24 | Grok 4.3 | xai | 1193.8 | votes=122703；license=Proprietary；variance=6.44 |
| 25 | ERNIE 5.1 | baidu | 1191.9 | votes=3925；license=Proprietary；variance=24.00 |
| 26 | Claude Sonnet 5 (Search) | anthropic | 1190.6 | votes=71297；license=Proprietary；variance=11.23 |
| 27 | GPT-5 (Search) | openai | 1188.9 | votes=20742；license=Proprietary；variance=14.58 |
| 28 | Gemini 3 Flash (Grounding) | google | 1188.5 | votes=189590；license=Proprietary；variance=5.27 |
| 29 | Claude Opus 4.5 (Search) | anthropic | 1186.2 | votes=63904；license=Proprietary；variance=8.76 |
| 30 | GPT-5.1 (Search) | openai | 1183.9 | votes=61989；license=Proprietary；variance=7.74 |
| … | *（本榜共 42 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena Agent 综合能力

- **指标**：Arena agent score (越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=agent, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 score（Arena 原始打分尺度，可正可负，越高越好），rank 为榜单自身排名; 该 category 共有 59 个模型，本表取 rank 最小的 59 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.2 (Max) | anthropic | 0.304 | license=Proprietary |
| 2 | Claude Opus 5.5 (Max) | anthropic | 0.195 | license=Proprietary |
| 3 | Gemini 4 Carbon (High) | google | 0.170 | license=Proprietary |
| 4 | Claude Sonnet 5.5 (Max) | anthropic | 0.160 | license=Proprietary |
| 5 | Claude Fable 5.1 (Max) | anthropic | 0.148 | license=Proprietary |
| 6 | GPT-6 Astra (Max) | openai | 0.145 | license=Proprietary |
| 7 | GPT-6.1 Sol (Max) | openai | 0.125 | license=Proprietary |
| 8 | GPT-6.1 Terra (Max) | openai | 0.120 | license=Proprietary |
| 9 | Gemini 4 Argon (High) | google | 0.107 | license=Proprietary |
| 10 | Muse Wonder Full (Max) | meta | 0.090 | license=Proprietary |
| 11 | Claude Fable 5 (High) | anthropic | 0.073 | license=Proprietary |
| 12 | Claude Opus 5 (Max) | anthropic | 0.072 | license=Proprietary |
| 13 | GPT-6 Sol (Max) | openai | 0.069 | license=Proprietary |
| 14 | Hy4 | tencent | 0.053 | license=Proprietary |
| 15 | Kimi K3.1 Pro (Max) | moonshot | 0.049 | license=Kimi K3.1 Pro License |
| 16 | GPT-5.6 Sol (xHigh) | openai | 0.046 | license=Proprietary |
| 17 | Grok 4.7 (xHigh) | xai | 0.026 | license=Proprietary |
| 18 | Inkling 2 Small | thinky | 0.025 | license=Proprietary |
| 19 | MiMo-V2.6-Pro | xiaomi | 0.024 | license=MIT |
| 20 | Gemini 3.8 Flash (High) | google | 0.023 | license=Proprietary |
| 21 | Muse Spark 1.3 (Max) | meta | 0.022 | license=Proprietary |
| 22 | DeepSeek-V4.1-Flash-20261017 (Max) | deepseek | 0.020 | license=MIT |
| 23 | Claude Sonnet 5 (High) | anthropic | 0.020 | license=Proprietary |
| 24 | Muse Wonder (Max) | meta | 0.018 | license=Proprietary |
| 25 | Muse Ember (Max) | meta | 0.017 | license=Proprietary |
| 26 | GPT-6 Luna (Max) | openai | 0.016 | license=Proprietary |
| 27 | GLM-5.3 (Max) | zai | 0.010 | license=MIT |
| 28 | Kimi K3 (Max) | moonshot | 0.006 | license=Kimi K3 license |
| 29 | Claude Haiku 5.5 (High) | anthropic | 0.005 | license=Proprietary |
| 30 | Hy4 preview | tencent | 0.005 | license=Apache 2.0 |
| … | *（本榜共 59 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena Agent·Shell/环境操作可靠性

- **指标**：Arena agent score (越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=agent_bash_reliability, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 score（Arena 原始打分尺度，可正可负，越高越好），rank 为榜单自身排名; 该 category 共有 59 个模型，本表取 rank 最小的 59 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Sonnet 5 (High) | anthropic | 0.151 | license=Proprietary |
| 2 | Claude Opus 5.5 (Max) | anthropic | 0.151 | license=Proprietary |
| 3 | Claude Fable 5.2 (Max) | anthropic | 0.144 | license=Proprietary |
| 4 | GPT-6.1 Terra (Max) | openai | 0.134 | license=Proprietary |
| 5 | Claude Sonnet 5.5 (Max) | anthropic | 0.127 | license=Proprietary |
| 6 | GPT-5.6 Sol (xHigh) | openai | 0.114 | license=Proprietary |
| 7 | GPT-6 Sol (Max) | openai | 0.109 | license=Proprietary |
| 8 | Claude Fable 5 (High) | anthropic | 0.104 | license=Proprietary |
| 9 | Claude Fable 5.1 (Max) | anthropic | 0.101 | license=Proprietary |
| 10 | Grok 4.6 (xHigh) | xai | 0.100 | license=Proprietary |
| 11 | Gemini 3.8 Flash (High) | google | 0.099 | license=Proprietary |
| 12 | Muse Ember (Max) | meta | 0.098 | license=Proprietary |
| 13 | Claude Opus 5 (Max) | anthropic | 0.098 | license=Proprietary |
| 14 | GPT-6 Luna (Max) | openai | 0.095 | license=Proprietary |
| 15 | Grok 4.7 (xHigh) | xai | 0.093 | license=Proprietary |
| 16 | Muse Wonder Full (Max) | meta | 0.083 | license=Proprietary |
| 17 | GPT-6 Astra (Max) | openai | 0.078 | license=Proprietary |
| 18 | Claude Haiku 5.5 (High) | anthropic | 0.074 | license=Proprietary |
| 19 | Kimi K3.1 Pro (Max) | moonshot | 0.072 | license=Kimi K3.1 Pro License |
| 20 | GPT-6 Luna (Medium) | openai | 0.069 | license=Proprietary |
| 21 | Gemini 3.7 Flash (High) | google | 0.062 | license=Proprietary |
| 22 | Hy4 | tencent | 0.062 | license=Proprietary |
| 23 | GPT-6.1 Sol (Max) | openai | 0.050 | license=Proprietary |
| 24 | Muse Wonder (Max) | meta | 0.048 | license=Proprietary |
| 25 | Beam 1.0 501B A23B | reflection | 0.038 | license=Apache 2.0 |
| 26 | Inkling 2 Small | thinky | 0.034 | license=Proprietary |
| 27 | Qwen3.7-Max | alibaba | 0.029 | license=Proprietary |
| 28 | DeepSeek-V4.1-Flash-20261017 (Max) | deepseek | 0.024 | license=MIT |
| 29 | Muse Spark 1.3 (Max) | meta | 0.020 | license=Proprietary |
| 30 | Gemini 3.1 Pro Preview | google | 0.020 | license=Proprietary |
| … | *（本榜共 59 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena Agent·任务结果明确性

- **指标**：Arena agent score (越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=agent_task_outcome_explicit, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 score（Arena 原始打分尺度，可正可负，越高越好），rank 为榜单自身排名; 该 category 共有 59 个模型，本表取 rank 最小的 59 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.2 (Max) | anthropic | 0.220 | license=Proprietary |
| 2 | Claude Opus 5.5 (Max) | anthropic | 0.207 | license=Proprietary |
| 3 | Claude Sonnet 5.5 (Max) | anthropic | 0.195 | license=Proprietary |
| 4 | Gemini 4 Carbon (High) | google | 0.184 | license=Proprietary |
| 5 | Claude Fable 5.1 (Max) | anthropic | 0.144 | license=Proprietary |
| 6 | GPT-6 Astra (Max) | openai | 0.140 | license=Proprietary |
| 7 | Gemini 4 Argon (High) | google | 0.132 | license=Proprietary |
| 8 | GPT-6.1 Sol (Max) | openai | 0.117 | license=Proprietary |
| 9 | Muse Wonder Full (Max) | meta | 0.111 | license=Proprietary |
| 10 | Claude Opus 5 (Max) | anthropic | 0.102 | license=Proprietary |
| 11 | GPT-6.1 Terra (Max) | openai | 0.097 | license=Proprietary |
| 12 | Hy4 | tencent | 0.067 | license=Proprietary |
| 13 | Muse Wonder (Max) | meta | 0.054 | license=Proprietary |
| 14 | Claude Fable 5 (High) | anthropic | 0.051 | license=Proprietary |
| 15 | Grok 4.7 (xHigh) | xai | 0.051 | license=Proprietary |
| 16 | MiMo-V2.6-Pro | xiaomi | 0.050 | license=MIT |
| 17 | GPT-6 Sol (Max) | openai | 0.045 | license=Proprietary |
| 18 | Qwen3.8-Max | alibaba | 0.045 | license=Proprietary |
| 19 | MiMo-V2.6-Flash | xiaomi | 0.042 | license=MIT |
| 20 | Muse Spark 1.3 (Max) | meta | 0.037 | license=Proprietary |
| 21 | Hy4 preview | tencent | 0.035 | license=Apache 2.0 |
| 22 | Kimi K3 (Max) | moonshot | 0.034 | license=Kimi K3 license |
| 23 | Inkling 2 Small | thinky | 0.033 | license=Proprietary |
| 24 | GLM-5.3 (Max) | zai | 0.031 | license=MIT |
| 25 | Kimi K3.1 Pro (Max) | moonshot | 0.027 | license=Kimi K3.1 Pro License |
| 26 | DeepSeek-V4.1-Flash-20261017 (Max) | deepseek | 0.023 | license=MIT |
| 27 | GPT-5.6 Sol (xHigh) | openai | 0.023 | license=Proprietary |
| 28 | GLM-5.2 (Max) | zai | 0.017 | license=MIT |
| 29 | Claude Haiku 5.5 (High) | anthropic | 0.016 | license=Proprietary |
| 30 | GLM-5.3-Flash | zai | 0.013 | license=MIT |
| … | *（本榜共 59 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena Agent·可操控性

- **指标**：Arena agent score (越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=agent_steerability, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 score（Arena 原始打分尺度，可正可负，越高越好），rank 为榜单自身排名; 该 category 共有 59 个模型，本表取 rank 最小的 59 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.2 (Max) | anthropic | 0.330 | license=Proprietary |
| 2 | Gemini 4 Carbon (High) | google | 0.191 | license=Proprietary |
| 3 | Claude Opus 5.5 (Max) | anthropic | 0.186 | license=Proprietary |
| 4 | GPT-6.1 Terra (Max) | openai | 0.166 | license=Proprietary |
| 5 | GPT-6 Astra (Max) | openai | 0.148 | license=Proprietary |
| 6 | Claude Fable 5.1 (Max) | anthropic | 0.148 | license=Proprietary |
| 7 | Claude Sonnet 5.5 (Max) | anthropic | 0.145 | license=Proprietary |
| 8 | GPT-6.1 Sol (Max) | openai | 0.134 | license=Proprietary |
| 9 | Gemini 4 Argon (High) | google | 0.132 | license=Proprietary |
| 10 | Muse Ember (Max) | meta | 0.120 | license=Proprietary |
| 11 | GPT-6 Sol (Max) | openai | 0.101 | license=Proprietary |
| 12 | Muse Wonder Full (Max) | meta | 0.096 | license=Proprietary |
| 13 | Inkling 2 Small | thinky | 0.093 | license=Proprietary |
| 14 | Hy4 | tencent | 0.088 | license=Proprietary |
| 15 | Claude Fable 5 (High) | anthropic | 0.079 | license=Proprietary |
| 16 | Kimi K3.1 Pro (Max) | moonshot | 0.067 | license=Kimi K3.1 Pro License |
| 17 | GPT-5.6 Sol (xHigh) | openai | 0.055 | license=Proprietary |
| 18 | Claude Opus 5 (Max) | anthropic | 0.044 | license=Proprietary |
| 19 | DeepSeek-V4.1-Flash-20261017 (Max) | deepseek | 0.040 | license=MIT |
| 20 | GPT-6 Luna (Max) | openai | 0.035 | license=Proprietary |
| 21 | MiMo-V2.6-Flash | xiaomi | 0.028 | license=MIT |
| 22 | Claude Sonnet 5 (High) | anthropic | 0.028 | license=Proprietary |
| 23 | Muse Spark 1.3 (Max) | meta | 0.026 | license=Proprietary |
| 24 | Muse Wonder (Max) | meta | 0.026 | license=Proprietary |
| 25 | Claude Haiku 5.5 (High) | anthropic | 0.024 | license=Proprietary |
| 26 | MiMo-V2.6-Pro | xiaomi | 0.015 | license=MIT |
| 27 | Hy4 preview | tencent | 0.002 | license=Apache 2.0 |
| 28 | GPT-6 Luna (Medium) | openai | -0.001 | license=Proprietary |
| 29 | GPT-5.6 Terra (xHigh) | openai | -0.005 | license=Proprietary |
| 30 | Qwen3.8-Max | alibaba | -0.008 | license=Proprietary |
| … | *（本榜共 59 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena Agent·工具调用幻觉

- **指标**：Arena agent score (越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=agent_tool_hallucination, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 score（Arena 原始打分尺度，可正可负，越高越好），rank 为榜单自身排名; 该 category 共有 59 个模型，本表取 rank 最小的 59 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GLM-5.3 (Max) | zai | 0.010 | license=MIT |
| 2 | GLM-5.3-Flash | zai | 0.010 | license=MIT |
| 3 | Claude Fable 5.2 (Max) | anthropic | 0.010 | license=Proprietary |
| 4 | Muse Ember (Max) | meta | 0.010 | license=Proprietary |
| 5 | GPT-6.1 Terra (Max) | openai | 0.010 | license=Proprietary |
| 5 | GPT-6 Astra (Max) | openai | 0.010 | license=Proprietary |
| 7 | Grok 4.6 (xHigh) | xai | 0.010 | license=Proprietary |
| 8 | GPT-6.1 Sol (Max) | openai | 0.010 | license=Proprietary |
| 9 | Kimi K3.1 Pro (Max) | moonshot | 0.010 | license=Kimi K3.1 Pro License |
| 10 | GPT-6 Luna (Medium) | openai | 0.010 | license=Proprietary |
| 11 | GPT-6 Luna (Low) | openai | 0.010 | license=Proprietary |
| 12 | GPT-5.6 Sol (xHigh) | openai | 0.010 | license=Proprietary |
| 13 | Kimi K3 (Max) | moonshot | 0.010 | license=Kimi K3 license |
| 14 | GPT-6 Sol (Max) | openai | 0.010 | license=Proprietary |
| 15 | Grok 4.7 (xHigh) | xai | 0.010 | license=Proprietary |
| 16 | GPT-6 Luna (Max) | openai | 0.010 | license=Proprietary |
| 17 | GLM-5.2 (Max) | zai | 0.010 | license=MIT |
| 18 | GPT-5.6 Terra (xHigh) | openai | 0.010 | license=Proprietary |
| 19 | Muse Spark 1.1 | meta | 0.010 | license=Proprietary |
| 20 | Claude Opus 5 (Max) | anthropic | 0.009 | license=Proprietary |
| 21 | Claude Sonnet 5.5 (Max) | anthropic | 0.009 | license=Proprietary |
| 22 | Muse Spark 1.2 (xHigh) | meta | 0.008 | license=Proprietary |
| 23 | Claude Fable 5.1 (Max) | anthropic | 0.008 | license=Proprietary |
| 24 | Muse Spark 1.3 (Max) | meta | 0.008 | license=Proprietary |
| 25 | Claude Opus 5.5 (Max) | anthropic | 0.007 | license=Proprietary |
| 26 | Gemini 3.7 Flash (High) | google | 0.007 | license=Proprietary |
| 27 | Gemini 4 Carbon (High) | google | 0.005 | license=Proprietary |
| 28 | Gemini 4 Argon (High) | google | 0.005 | license=Proprietary |
| 29 | Claude Sonnet 5 (High) | anthropic | 0.005 | license=Proprietary |
| 30 | Gemini 3.8 Flash (High) | google | 0.004 | license=Proprietary |
| … | *（本榜共 59 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena Agent·赞誉/抱怨表达

- **指标**：Arena agent score (越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=agent_praise_complaint, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 score（Arena 原始打分尺度，可正可负，越高越好），rank 为榜单自身排名; 该 category 共有 59 个模型，本表取 rank 最小的 59 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.2 (Max) | anthropic | 0.734 | license=Proprietary |
| 2 | Gemini 4 Carbon (High) | google | 0.410 | license=Proprietary |
| 3 | Claude Opus 5.5 (Max) | anthropic | 0.403 | license=Proprietary |
| 4 | GPT-6 Astra (Max) | openai | 0.317 | license=Proprietary |
| 5 | Claude Fable 5.1 (Max) | anthropic | 0.316 | license=Proprietary |
| 6 | Claude Sonnet 5.5 (Max) | anthropic | 0.305 | license=Proprietary |
| 7 | GPT-6.1 Sol (Max) | openai | 0.275 | license=Proprietary |
| 8 | Gemini 4 Argon (High) | google | 0.241 | license=Proprietary |
| 9 | GPT-6.1 Terra (Max) | openai | 0.200 | license=Proprietary |
| 10 | Muse Wonder Full (Max) | meta | 0.154 | license=Proprietary |
| 11 | Claude Fable 5 (High) | anthropic | 0.143 | license=Proprietary |
| 12 | Claude Opus 5 (Max) | anthropic | 0.122 | license=Proprietary |
| 13 | GPT-6 Sol (Max) | openai | 0.100 | license=Proprietary |
| 14 | Kimi K3.1 Pro (Max) | moonshot | 0.080 | license=Kimi K3.1 Pro License |
| 15 | GPT-5.6 Sol (xHigh) | openai | 0.063 | license=Proprietary |
| 16 | Hy4 | tencent | 0.050 | license=Proprietary |
| 17 | Gemini 3.8 Flash (High) | google | 0.049 | license=Proprietary |
| 18 | GLM-5.3 (Max) | zai | 0.043 | license=MIT |
| 19 | MiMo-V2.6-Pro | xiaomi | 0.034 | license=MIT |
| 20 | Grok 4.7 (xHigh) | xai | 0.031 | license=Proprietary |
| 21 | Muse Spark 1.3 (Max) | meta | 0.017 | license=Proprietary |
| 22 | GLM-5.2 (Max) | zai | 0.017 | license=MIT |
| 23 | Kimi K3 (Max) | moonshot | 0.013 | license=Kimi K3 license |
| 24 | DeepSeek-V4.1-Flash-20261017 (Max) | deepseek | 0.012 | license=MIT |
| 25 | Hy4 preview | tencent | -0.000 | license=Apache 2.0 |
| 26 | Qwen3.8-Max | alibaba | -0.005 | license=Proprietary |
| 27 | MiMo-V2.6-Flash | xiaomi | -0.011 | license=MIT |
| 28 | Claude Sonnet 5 (High) | anthropic | -0.012 | license=Proprietary |
| 29 | Gemini 3.1 Pro Preview | google | -0.013 | license=Proprietary |
| 30 | Muse Wonder (Max) | meta | -0.018 | license=Proprietary |
| … | *（本榜共 59 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·综合(Overall)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 421 个模型，本表取 rank 最小的 421 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1538.3 | votes=4282；license=Proprietary；variance=23.69 |
| 2 | Gemini 4 Argon (High) | google | 1530.2 | votes=19787；license=Proprietary；variance=7.70 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1513.0 | votes=15249；license=Proprietary；variance=9.50 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1512.4 | votes=20087；license=Proprietary；variance=7.98 |
| 5 | Claude Opus 5 (Max) | anthropic | 1506.3 | votes=35710；license=Proprietary；variance=5.73 |
| 6 | Muse Wonder (Max) | meta | 1503.0 | votes=12032；license=Proprietary；variance=10.43 |
| 7 | Claude Opus 5 (High) | anthropic | 1502.3 | votes=73697；license=Proprietary；variance=3.39 |
| 8 | Claude Opus 4.6 (High) | anthropic | 1501.7 | votes=84424；license=Proprietary；variance=2.73 |
| 9 | Gemini 3.8 Flash (High) | google | 1500.4 | votes=61143；license=Proprietary；variance=4.66 |
| 10 | Claude Opus 4.6 | anthropic | 1496.7 | votes=89228；license=Proprietary；variance=2.61 |
| 11 | MiMo-V2.6-Pro | xiaomi | 1491.7 | votes=4066；license=MIT；variance=23.12 |
| 12 | Claude Fable 5 (High) | anthropic | 1491.6 | votes=45524；license=Proprietary；variance=4.55 |
| 13 | Muse Spark 1.3 (Max) | meta | 1491.5 | votes=26111；license=Proprietary；variance=6.65 |
| 14 | Claude Opus 4.7 (High) | anthropic | 1489.7 | votes=64308；license=Proprietary；variance=3.67 |
| 15 | Gemini 3.7 Flash (High) | google | 1488.8 | votes=33300；license=Proprietary；variance=5.69 |
| 16 | Qwen3.8-Max | alibaba | 1485.2 | votes=36324；license=Proprietary；variance=5.48 |
| 17 | Muse Spark 1.2 (xHigh) | meta | 1484.0 | votes=15004；license=Proprietary；variance=8.95 |
| 18 | Claude Opus 4.7 | anthropic | 1483.2 | votes=65369；license=Proprietary；variance=3.69 |
| 19 | Gemini 3.5 Flash (High) | google | 1482.9 | votes=47642；license=Proprietary；variance=3.94 |
| 20 | Gemini 3.1 Pro Preview | google | 1480.0 | votes=132296；license=Proprietary；variance=2.21 |
| 21 | Gemini 3 Pro | google | 1479.5 | votes=41829；license=Proprietary；variance=3.70 |
| 22 | Gemini 3.6 Flash (High) | google | 1479.3 | votes=35405；license=Proprietary；variance=5.09 |
| 23 | Muse Spark 1.1 | meta | 1478.7 | votes=45562；license=Proprietary；variance=4.47 |
| 24 | Gemini 3.5 Flash (Medium) | google | 1477.9 | votes=46377；license=Proprietary；variance=4.48 |
| 25 | GLM-5.3 (Max) | zai | 1475.9 | votes=31017；license=MIT；variance=5.80 |
| 26 | Qwen3.7-Max-Preview | alibaba | 1474.8 | votes=3904；license=Proprietary；variance=24.51 |
| 27 | Kimi K3 (Max) | moonshot | 1474.3 | votes=40867；license=Kimi K3 license；variance=4.80 |
| 28 | Muse Spark | meta | 1474.1 | votes=14009；license=Proprietary；variance=8.55 |
| 29 | GPT-5.5 (High) | openai | 1471.2 | votes=68359；license=Proprietary；variance=3.57 |
| 30 | Qwen3.5-Max-Preview | alibaba | 1470.9 | votes=22419；license=Proprietary；variance=6.17 |
| … | *（本榜共 421 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·主榜·英语(English)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 421 个模型，本表取 rank 最小的 421 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1530.8 | votes=1501；license=Proprietary；variance=65.14 |
| 2 | Gemini 4 Argon (High) | google | 1529.1 | votes=7454；license=Proprietary；variance=15.96 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1520.7 | votes=5619；license=Proprietary；variance=20.51 |
| 4 | Claude Opus 4.6 (High) | anthropic | 1511.8 | votes=36821；license=Proprietary；variance=4.97 |
| 5 | Muse Wonder (Max) | meta | 1510.5 | votes=4572；license=Proprietary；variance=23.61 |
| 6 | Claude Fable 5.1 (Max) | anthropic | 1507.2 | votes=7883；license=Proprietary；variance=14.42 |
| 7 | Claude Opus 5 (Max) | anthropic | 1506.7 | votes=14237；license=Proprietary；variance=9.71 |
| 8 | Claude Opus 4.6 | anthropic | 1506.4 | votes=39459；license=Proprietary；variance=4.70 |
| 9 | MiMo-V2.6-Pro | xiaomi | 1502.5 | votes=1497；license=MIT；variance=59.25 |
| 10 | Claude Opus 5 (High) | anthropic | 1502.4 | votes=29719；license=Proprietary；variance=6.62 |
| 11 | Gemini 3.8 Flash (High) | google | 1500.7 | votes=23431；license=Proprietary；variance=7.91 |
| 12 | Claude Fable 5 (High) | anthropic | 1498.8 | votes=19223；license=Proprietary；variance=7.50 |
| 13 | Claude Opus 4.7 (High) | anthropic | 1496.2 | votes=29812；license=Proprietary；variance=6.24 |
| 14 | Muse Spark 1.3 (Max) | meta | 1494.9 | votes=10044；license=Proprietary；variance=12.25 |
| 15 | Qwen3.8-Max | alibaba | 1494.6 | votes=13500；license=Proprietary；variance=9.67 |
| 16 | Claude Opus 4.7 | anthropic | 1487.6 | votes=30144；license=Proprietary；variance=6.18 |
| 17 | Gemini 3.7 Flash (High) | google | 1484.4 | votes=13164；license=Proprietary；variance=10.13 |
| 18 | GLM-5.3 (Max) | zai | 1484.2 | votes=12174；license=MIT；variance=10.49 |
| 19 | Muse Spark 1.2 (xHigh) | meta | 1482.7 | votes=5772；license=Proprietary；variance=18.58 |
| 20 | Gemini 3.6 Flash (High) | google | 1480.9 | votes=14908；license=Proprietary；variance=8.93 |
| 21 | Muse Spark | meta | 1480.3 | votes=6617；license=Proprietary；variance=15.31 |
| 22 | Gemini 3.5 Flash (High) | google | 1480.2 | votes=20236；license=Proprietary；variance=6.94 |
| 23 | Kimi K3 (Max) | moonshot | 1479.3 | votes=15196；license=Kimi K3 license；variance=8.48 |
| 24 | Claude Sonnet 5.5 (xHigh) | anthropic | 1478.9 | votes=5043；license=Proprietary；variance=21.76 |
| 25 | Gemini 3.1 Pro Preview | google | 1478.4 | votes=57691；license=Proprietary；variance=3.86 |
| 26 | Muse Spark 1.1 | meta | 1478.0 | votes=18400；license=Proprietary；variance=7.69 |
| 27 | Gemini 3 Pro | google | 1477.6 | votes=16856；license=Proprietary；variance=7.60 |
| 28 | ERNIE 5.1 | baidu | 1477.2 | votes=17807；license=Proprietary；variance=8.62 |
| 29 | MiMo-V2.5-Pro | xiaomi | 1477.0 | votes=32091；license=MIT；variance=5.44 |
| 30 | Qwen3.5-Max-Preview | alibaba | 1476.0 | votes=10076；license=Proprietary；variance=10.93 |
| … | *（本榜共 421 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·主榜·中文(Chinese)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=chinese, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 395 个模型，本表取 rank 最小的 395 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1614.1 | votes=428；license=Proprietary；variance=225.06 |
| 2 | Gemini 4 Argon (High) | google | 1606.0 | votes=1613；license=Proprietary；variance=65.24 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1580.4 | votes=1600；license=Proprietary；variance=64.52 |
| 4 | Claude Opus 5.5 (High) | anthropic | 1575.1 | votes=1317；license=Proprietary；variance=78.03 |
| 5 | Claude Opus 5 (Max) | anthropic | 1574.9 | votes=2780；license=Proprietary；variance=38.62 |
| 6 | Claude Opus 5 (High) | anthropic | 1570.1 | votes=5835；license=Proprietary；variance=20.90 |
| 7 | Gemini 3.8 Flash (High) | google | 1556.7 | votes=5004；license=Proprietary；variance=23.64 |
| 8 | Gemini 3.7 Flash (High) | google | 1552.5 | votes=2611；license=Proprietary；variance=40.08 |
| 9 | Claude Opus 4.6 (High) | anthropic | 1549.8 | votes=5910；license=Proprietary；variance=19.10 |
| 10 | Claude Opus 4.6 | anthropic | 1546.5 | votes=6137；license=Proprietary；variance=18.35 |
| 11 | Claude Fable 5 (High) | anthropic | 1544.5 | votes=3340；license=Proprietary；variance=30.95 |
| 12 | Qwen3.8-Max | alibaba | 1543.2 | votes=2715；license=Proprietary；variance=37.79 |
| 13 | Muse Wonder (Max) | meta | 1536.9 | votes=980；license=Proprietary；variance=95.16 |
| 14 | Qwen3.5-Max-Preview | alibaba | 1533.9 | votes=1572；license=Proprietary；variance=61.67 |
| 15 | GLM-5.3 (Max) | zai | 1533.6 | votes=2374；license=MIT；variance=43.13 |
| 16 | GPT-5.5 | openai | 1532.8 | votes=4359；license=Proprietary；variance=24.73 |
| 17 | Gemini 3.6 Flash (High) | google | 1532.2 | votes=2592；license=Proprietary；variance=37.82 |
| 18 | Claude Sonnet 5.5 (xHigh) | anthropic | 1532.0 | votes=1151；license=Proprietary；variance=86.50 |
| 19 | Claude Opus 4.7 (High) | anthropic | 1532.0 | votes=4105；license=Proprietary；variance=25.43 |
| 20 | Claude Opus 4.7 | anthropic | 1529.8 | votes=4063；license=Proprietary；variance=26.21 |
| 21 | Muse Spark 1.3 (Max) | meta | 1528.8 | votes=2007；license=Proprietary；variance=49.45 |
| 22 | Gemini 3.1 Pro Preview | google | 1528.5 | votes=9117；license=Proprietary；variance=13.27 |
| 23 | GLM-5.3-Flash | zai | 1528.0 | votes=3858；license=MIT；variance=28.35 |
| 24 | MiMo-V2.6-Pro | xiaomi | 1527.8 | votes=292；license=MIT；variance=289.45 |
| 25 | Gemini 3.5 Flash (Medium) | google | 1526.7 | votes=3338；license=Proprietary；variance=30.33 |
| 26 | Kimi K3 (Max) | moonshot | 1526.3 | votes=2981；license=Kimi K3 license；variance=33.63 |
| 27 | Gemini 3.5 Flash (High) | google | 1526.0 | votes=3490；license=Proprietary；variance=29.51 |
| 28 | Qwen3.7-Max-Preview | alibaba | 1524.8 | votes=320；license=Proprietary；variance=297.51 |
| 29 | GPT-5.6 Sol (xHigh) | openai | 1524.5 | votes=3390；license=Proprietary；variance=31.02 |
| 30 | Gemini 3 Pro | google | 1523.6 | votes=3419；license=Proprietary；variance=28.31 |
| … | *（本榜共 395 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·主榜·编程(Coding)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=coding, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 416 个模型，本表取 rank 最小的 416 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1563.4 | votes=1072；license=Proprietary；variance=89.97 |
| 2 | Claude Opus 5.5 (High) | anthropic | 1542.2 | votes=3339；license=Proprietary；variance=32.09 |
| 3 | Gemini 4 Argon (High) | google | 1540.0 | votes=4614；license=Proprietary；variance=23.60 |
| 4 | Claude Opus 4.6 | anthropic | 1533.9 | votes=24562；license=Proprietary；variance=6.62 |
| 5 | MiMo-V2.6-Pro | xiaomi | 1533.1 | votes=1091；license=MIT；variance=83.63 |
| 6 | Claude Opus 5 (Max) | anthropic | 1531.9 | votes=8837；license=Proprietary；variance=13.74 |
| 7 | Claude Opus 5 (High) | anthropic | 1531.1 | votes=18776；license=Proprietary；variance=8.93 |
| 8 | Claude Opus 4.6 (High) | anthropic | 1531.0 | votes=21744；license=Proprietary；variance=7.15 |
| 9 | Claude Fable 5.1 (Max) | anthropic | 1527.0 | votes=3921；license=Proprietary；variance=26.44 |
| 10 | Claude Opus 4.7 (High) | anthropic | 1518.8 | votes=18358；license=Proprietary；variance=8.82 |
| 11 | Claude Fable 5 (High) | anthropic | 1518.6 | votes=11674；license=Proprietary；variance=10.60 |
| 12 | Muse Wonder (Max) | meta | 1517.4 | votes=2898；license=Proprietary；variance=34.66 |
| 13 | Claude Opus 4.7 | anthropic | 1515.3 | votes=18563；license=Proprietary；variance=8.68 |
| 14 | Gemini 3.8 Flash (High) | google | 1510.6 | votes=15497；license=Proprietary；variance=9.90 |
| 15 | GLM-5.3-Flash | zai | 1509.7 | votes=12702；license=MIT；variance=11.04 |
| 16 | Muse Spark 1.3 (Max) | meta | 1507.9 | votes=6693；license=Proprietary；variance=16.90 |
| 17 | Muse Spark 1.2 (xHigh) | meta | 1507.3 | votes=3788；license=Proprietary；variance=27.89 |
| 18 | Kimi K3 (Max) | moonshot | 1505.5 | votes=10151；license=Kimi K3 license；variance=11.75 |
| 19 | Claude Sonnet 4.6 | anthropic | 1503.6 | votes=19463；license=Proprietary；variance=7.96 |
| 20 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1503.4 | votes=3717；license=MIT；variance=26.22 |
| 21 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1503.3 | votes=7754；license=Proprietary；variance=13.38 |
| 22 | Qwen3.8-Max | alibaba | 1502.6 | votes=9706；license=Proprietary；variance=12.53 |
| 23 | Gemini 3.7 Flash (High) | google | 1500.7 | votes=8967；license=Proprietary；variance=13.67 |
| 24 | MiMo-V2.5-Pro | xiaomi | 1500.6 | votes=20608；license=MIT；variance=7.62 |
| 25 | Claude Sonnet 5.5 (xHigh) | anthropic | 1500.2 | votes=3207；license=Proprietary；variance=32.87 |
| 26 | GLM-5.3 (Max) | zai | 1499.0 | votes=7251；license=MIT；variance=15.60 |
| 27 | Claude Opus 4.5 (20251101) | anthropic | 1498.8 | votes=17833；license=Proprietary；variance=7.27 |
| 28 | MiMo-V2.6-Flash | xiaomi | 1497.7 | votes=5178；license=MIT；variance=21.42 |
| 29 | Muse Spark 1.1 | meta | 1497.6 | votes=12531；license=Proprietary；variance=10.30 |
| 30 | Qwen3.7-Max-Preview | alibaba | 1497.6 | votes=1149；license=Proprietary；variance=85.06 |
| … | *（本榜共 416 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·主榜·数学(Math)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=math, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 404 个模型，本表取 rank 最小的 404 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1538.3 | votes=1046；license=Proprietary；variance=91.46 |
| 2 | Claude Opus 5 (High) | anthropic | 1532.2 | votes=3494；license=Proprietary；variance=30.78 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1530.8 | votes=975；license=Proprietary；variance=93.55 |
| 4 | Claude Opus 5 (Max) | anthropic | 1530.8 | votes=1702；license=Proprietary；variance=55.72 |
| 5 | Gemini 3.8 Flash (High) | google | 1525.6 | votes=3076；license=Proprietary；variance=34.99 |
| 6 | Claude Opus 5.5 (High) | anthropic | 1524.0 | votes=739；license=Proprietary；variance=125.73 |
| 7 | Claude Opus 4.6 (High) | anthropic | 1517.2 | votes=4316；license=Proprietary；variance=23.26 |
| 8 | Claude Fable 5 (High) | anthropic | 1516.5 | votes=2240；license=Proprietary；variance=42.09 |
| 9 | Claude Opus 4.6 | anthropic | 1509.3 | votes=4793；license=Proprietary；variance=21.70 |
| 10 | Qwen3.8-Max | alibaba | 1508.1 | votes=1804；license=Proprietary；variance=52.79 |
| 11 | Gemini 3.7 Flash (High) | google | 1506.8 | votes=1682；license=Proprietary；variance=56.78 |
| 12 | Gemini 3.5 Flash (High) | google | 1504.9 | votes=2320；license=Proprietary；variance=41.12 |
| 13 | Gemini 3.6 Flash (High) | google | 1504.6 | votes=1707；license=Proprietary；variance=53.30 |
| 14 | GLM-5.3-Flash | zai | 1502.6 | votes=2490；license=MIT；variance=40.78 |
| 15 | GLM-5.3 (Max) | zai | 1499.0 | votes=1310；license=MIT；variance=69.96 |
| 16 | Claude Opus 4.7 (High) | anthropic | 1498.5 | votes=3239；license=Proprietary；variance=30.09 |
| 17 | Muse Spark 1.3 (Max) | meta | 1497.6 | votes=1264；license=Proprietary；variance=72.93 |
| 18 | Kimi K3 (Max) | moonshot | 1496.8 | votes=1844；license=Kimi K3 license；variance=51.57 |
| 19 | MiMo-V2.6-Pro | xiaomi | 1493.8 | votes=213；license=MIT；variance=419.46 |
| 20 | Claude Opus 4.7 | anthropic | 1488.4 | votes=3347；license=Proprietary；variance=29.95 |
| 21 | Qwen3.7-Max-Preview | alibaba | 1487.8 | votes=232；license=Proprietary；variance=379.36 |
| 22 | GPT-5.4 (High) | openai | 1487.5 | votes=3352；license=Proprietary；variance=29.18 |
| 23 | GPT-5.5 | openai | 1487.0 | votes=3442；license=Proprietary；variance=28.89 |
| 24 | Gemini 3.5 Flash (Medium) | google | 1486.9 | votes=2167；license=Proprietary；variance=43.62 |
| 25 | Claude Sonnet 5.5 (xHigh) | anthropic | 1486.9 | votes=631；license=Proprietary；variance=142.31 |
| 26 | Gemini 3.1 Pro Preview | google | 1484.9 | votes=6870；license=Proprietary；variance=16.06 |
| 27 | Claude Opus 4.8 (High) | anthropic | 1484.8 | votes=2922；license=Proprietary；variance=32.91 |
| 28 | GLM-5.2 (Max) | zai | 1483.7 | votes=2418；license=MIT；variance=38.48 |
| 29 | ERNIE 5.1 | baidu | 1481.6 | votes=1945；license=Proprietary；variance=47.28 |
| 30 | Muse Spark 1.1 | meta | 1481.1 | votes=2098；license=Proprietary；variance=45.56 |
| … | *（本榜共 404 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·主榜·创意写作(Creative Writing)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=creative_writing, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 最小的 419 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1534.7 | votes=4738；license=Proprietary；variance=27.06 |
| 2 | Claude Opus 5.5 (High) | anthropic | 1532.2 | votes=3680；license=Proprietary；variance=34.29 |
| 3 | Gemini 4 Carbon (High) | google | 1532.1 | votes=1005；license=Proprietary；variance=104.28 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1513.5 | votes=4593；license=Proprietary；variance=26.03 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1503.9 | votes=15617；license=Proprietary；variance=9.59 |
| 6 | Claude Fable 5 (High) | anthropic | 1494.4 | votes=9843；license=Proprietary；variance=13.38 |
| 7 | Claude Opus 5 (Max) | anthropic | 1494.0 | votes=8182；license=Proprietary；variance=16.26 |
| 8 | Gemini 3.8 Flash (High) | google | 1493.7 | votes=13934；license=Proprietary；variance=11.73 |
| 9 | Muse Wonder (Max) | meta | 1493.5 | votes=2791；license=Proprietary；variance=40.16 |
| 10 | Claude Opus 4.7 (High) | anthropic | 1486.1 | votes=11598；license=Proprietary；variance=12.42 |
| 11 | Claude Opus 5 (High) | anthropic | 1485.9 | votes=16549；license=Proprietary；variance=10.67 |
| 12 | Gemini 3.7 Flash (High) | google | 1485.0 | votes=7413；license=Proprietary；variance=17.48 |
| 13 | Claude Opus 4.6 | anthropic | 1483.6 | votes=15850；license=Proprietary；variance=9.08 |
| 14 | Gemini 3.1 Pro Preview | google | 1482.9 | votes=24670；license=Proprietary；variance=7.05 |
| 15 | Qwen3.8-Max | alibaba | 1481.9 | votes=7414；license=Proprietary；variance=16.80 |
| 16 | Gemini 3 Pro | google | 1481.8 | votes=6486；license=Proprietary；variance=17.03 |
| 17 | Claude Opus 4.7 | anthropic | 1479.4 | votes=11820；license=Proprietary；variance=12.24 |
| 18 | Gemini 3.5 Flash (Medium) | google | 1470.5 | votes=9266；license=Proprietary；variance=14.08 |
| 19 | Gemini 3.5 Flash (High) | google | 1469.1 | votes=9284；license=Proprietary；variance=13.53 |
| 20 | MiMo-V2.6-Pro | xiaomi | 1468.1 | votes=804；license=MIT；variance=115.45 |
| 21 | Muse Spark 1.3 (Max) | meta | 1467.4 | votes=5822；license=Proprietary；variance=20.93 |
| 22 | Claude Sonnet 5.5 (xHigh) | anthropic | 1467.2 | votes=3222；license=Proprietary；variance=36.41 |
| 23 | Gemini 3.6 Flash (High) | google | 1465.8 | votes=7369；license=Proprietary；variance=16.68 |
| 24 | Qwen3.5-Max-Preview | alibaba | 1465.3 | votes=3280；license=Proprietary；variance=30.25 |
| 25 | GLM-5.3 (Max) | zai | 1459.8 | votes=7070；license=MIT；variance=17.55 |
| 26 | GLM-5.2 (Max) | zai | 1459.5 | votes=10867；license=MIT；variance=12.03 |
| 27 | Muse Spark | meta | 1458.8 | votes=2005；license=Proprietary；variance=49.18 |
| 28 | Gemini 3 Flash | google | 1456.1 | votes=4774；license=Proprietary；variance=22.15 |
| 29 | Claude Opus 4.8 (High) | anthropic | 1454.9 | votes=12543；license=Proprietary；variance=11.17 |
| 30 | Gemini 2.5 Pro | google | 1454.0 | votes=17581；license=Proprietary；variance=6.71 |
| … | *（本榜共 419 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·主榜·指令遵循(Instruction Following)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=instruction_following, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 421 个模型，本表取 rank 最小的 421 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1539.6 | votes=1419；license=Proprietary；variance=69.83 |
| 2 | Gemini 4 Argon (High) | google | 1537.2 | votes=7180；license=Proprietary；variance=17.19 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1535.7 | votes=5280；license=Proprietary；variance=22.37 |
| 4 | Claude Opus 4.6 (High) | anthropic | 1521.1 | votes=27215；license=Proprietary；variance=6.24 |
| 5 | Claude Fable 5.1 (Max) | anthropic | 1519.3 | votes=6071；license=Proprietary；variance=19.10 |
| 6 | Claude Opus 5 (Max) | anthropic | 1517.5 | votes=12400；license=Proprietary；variance=11.18 |
| 7 | Claude Opus 5 (High) | anthropic | 1515.2 | votes=26006；license=Proprietary；variance=7.57 |
| 8 | Claude Opus 4.6 | anthropic | 1509.9 | votes=29848；license=Proprietary；variance=5.75 |
| 9 | Claude Fable 5 (High) | anthropic | 1502.7 | votes=16069；license=Proprietary；variance=8.78 |
| 10 | Claude Opus 4.7 (High) | anthropic | 1497.9 | votes=22423；license=Proprietary；variance=7.64 |
| 11 | Muse Wonder (Max) | meta | 1495.5 | votes=4237；license=Proprietary；variance=25.64 |
| 12 | Gemini 3.8 Flash (High) | google | 1493.6 | votes=22123；license=Proprietary；variance=8.40 |
| 13 | MiMo-V2.6-Pro | xiaomi | 1492.4 | votes=1391；license=MIT；variance=66.41 |
| 14 | Claude Opus 4.7 | anthropic | 1488.8 | votes=22992；license=Proprietary；variance=7.46 |
| 15 | Claude Sonnet 5.5 (xHigh) | anthropic | 1485.1 | votes=4678；license=Proprietary；variance=23.45 |
| 16 | Gemini 3.7 Flash (High) | google | 1484.9 | votes=11946；license=Proprietary；variance=11.43 |
| 17 | GLM-5.3 (Max) | zai | 1483.3 | votes=10267；license=MIT；variance=12.24 |
| 18 | Qwen3.8-Max | alibaba | 1483.1 | votes=12743；license=Proprietary；variance=10.35 |
| 19 | Kimi K3 (Max) | moonshot | 1482.9 | votes=13592；license=Kimi K3 license；variance=9.62 |
| 20 | GPT-5.6 Sol (xHigh) | openai | 1482.4 | votes=15326；license=Proprietary；variance=9.34 |
| 21 | GLM-5.3-Flash | zai | 1480.4 | votes=17346；license=MIT；variance=9.32 |
| 22 | Muse Spark 1.3 (Max) | meta | 1478.8 | votes=9379；license=Proprietary；variance=13.17 |
| 23 | GPT-5.5 (High) | openai | 1478.2 | votes=23619；license=Proprietary；variance=7.25 |
| 24 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1477.7 | votes=9799；license=Proprietary；variance=11.47 |
| 25 | Claude Opus 4.8 (High) | anthropic | 1477.0 | votes=22293；license=Proprietary；variance=7.42 |
| 26 | Claude Sonnet 4.6 | anthropic | 1475.7 | votes=23336；license=Proprietary；variance=6.94 |
| 27 | MiMo-V2.5-Pro | xiaomi | 1475.5 | votes=25676；license=MIT；variance=6.49 |
| 28 | GPT-5.5 | openai | 1475.0 | votes=24421；license=Proprietary；variance=7.11 |
| 29 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1473.0 | votes=4742；license=MIT；variance=21.66 |
| 30 | Claude Opus 4.5 (20251101) | anthropic | 1472.6 | votes=21643；license=Proprietary；variance=6.39 |
| … | *（本榜共 421 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·主榜·多轮对话(Multi-Turn)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=multi_turn, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 最小的 419 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1568.3 | votes=610；license=Proprietary；variance=165.67 |
| 2 | Gemini 4 Argon (High) | google | 1548.5 | votes=2794；license=Proprietary；variance=39.73 |
| 3 | Claude Opus 4.6 (High) | anthropic | 1512.1 | votes=14348；license=Proprietary；variance=9.54 |
| 4 | Muse Wonder (Max) | meta | 1510.8 | votes=1759；license=Proprietary；variance=58.31 |
| 5 | Claude Opus 4.7 (High) | anthropic | 1505.5 | votes=11310；license=Proprietary；variance=12.22 |
| 6 | Claude Opus 4.6 | anthropic | 1505.1 | votes=15604；license=Proprietary；variance=8.87 |
| 7 | Claude Fable 5 (High) | anthropic | 1504.5 | votes=7405；license=Proprietary；variance=15.41 |
| 8 | Claude Opus 4.7 | anthropic | 1504.2 | votes=11600；license=Proprietary；variance=12.22 |
| 9 | Gemini 3.8 Flash (High) | google | 1503.3 | votes=9251；license=Proprietary；variance=14.16 |
| 10 | Claude Opus 5.5 (High) | anthropic | 1501.7 | votes=2099；license=Proprietary；variance=50.17 |
| 11 | Muse Spark 1.2 (xHigh) | meta | 1500.1 | votes=2281；license=Proprietary；variance=45.91 |
| 12 | Claude Opus 5 (Max) | anthropic | 1498.6 | votes=5392；license=Proprietary；variance=20.15 |
| 13 | Claude Opus 5 (High) | anthropic | 1493.7 | votes=11541；license=Proprietary；variance=11.98 |
| 14 | Claude Fable 5.1 (Max) | anthropic | 1493.0 | votes=2689；license=Proprietary；variance=38.10 |
| 15 | Qwen3.8-Max | alibaba | 1492.0 | votes=5502；license=Proprietary；variance=19.74 |
| 16 | Kimi K3 (Max) | moonshot | 1487.9 | votes=6238；license=Kimi K3 license；variance=17.56 |
| 17 | Muse Spark 1.3 (Max) | meta | 1487.3 | votes=3912；license=Proprietary；variance=27.04 |
| 18 | Gemini 3.7 Flash (High) | google | 1486.8 | votes=5148；license=Proprietary；variance=21.61 |
| 19 | Gemini 3.1 Pro Preview | google | 1485.5 | votes=22333；license=Proprietary；variance=6.94 |
| 20 | Muse Spark 1.1 | meta | 1484.9 | votes=7022；license=Proprietary；variance=15.85 |
| 21 | Gemini 3 Pro | google | 1483.9 | votes=6833；license=Proprietary；variance=15.63 |
| 22 | Gemini 3.6 Flash (High) | google | 1482.9 | votes=5745；license=Proprietary；variance=18.68 |
| 23 | GPT-5.4 (High) | openai | 1482.2 | votes=11881；license=Proprietary；variance=11.27 |
| 24 | Gemini 3.5 Flash (High) | google | 1480.6 | votes=8005；license=Proprietary；variance=14.16 |
| 25 | Qwen3.5-Max-Preview | alibaba | 1478.3 | votes=3804；license=Proprietary；variance=25.63 |
| 26 | Qwen3.7-Max-Preview | alibaba | 1477.7 | votes=696；license=Proprietary；variance=133.56 |
| 27 | GPT-5.5 (High) | openai | 1477.0 | votes=11683；license=Proprietary；variance=11.65 |
| 28 | Muse Spark | meta | 1476.5 | votes=2261；license=Proprietary；variance=44.94 |
| 29 | Gemini 3.5 Flash (Medium) | google | 1476.4 | votes=7575；license=Proprietary；variance=15.15 |
| 30 | Claude Opus 4.8 (High) | anthropic | 1475.8 | votes=11078；license=Proprietary；variance=11.59 |
| … | *（本榜共 419 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·主榜·长查询(Longer Query)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=longer_query, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 399 个模型，本表取 rank 最小的 399 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1548.2 | votes=1860；license=Proprietary；variance=55.98 |
| 2 | Gemini 4 Argon (High) | google | 1546.9 | votes=8754；license=Proprietary；variance=15.19 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1527.2 | votes=6644；license=Proprietary；variance=19.28 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1523.2 | votes=8335；license=Proprietary；variance=15.21 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1517.9 | votes=35673；license=Proprietary；variance=5.66 |
| 6 | Claude Opus 5 (Max) | anthropic | 1516.1 | votes=16613；license=Proprietary；variance=9.72 |
| 7 | Claude Opus 4.6 | anthropic | 1514.9 | votes=38613；license=Proprietary；variance=5.36 |
| 8 | Claude Opus 5 (High) | anthropic | 1512.1 | votes=34286；license=Proprietary；variance=6.78 |
| 9 | Claude Fable 5 (High) | anthropic | 1510.2 | votes=21049；license=Proprietary；variance=7.87 |
| 10 | Gemini 3.8 Flash (High) | google | 1508.5 | votes=28035；license=Proprietary；variance=7.92 |
| 11 | Claude Opus 4.7 (High) | anthropic | 1505.4 | votes=29594；license=Proprietary；variance=6.90 |
| 12 | MiMo-V2.6-Pro | xiaomi | 1503.2 | votes=1644；license=MIT；variance=57.11 |
| 13 | Muse Wonder (Max) | meta | 1499.1 | votes=5377；license=Proprietary；variance=21.42 |
| 14 | Claude Opus 4.7 | anthropic | 1499.1 | votes=30352；license=Proprietary；variance=6.86 |
| 15 | Gemini 3.7 Flash (High) | google | 1494.1 | votes=15304；license=Proprietary；variance=10.09 |
| 16 | Qwen3.8-Max | alibaba | 1492.2 | votes=15949；license=Proprietary；variance=9.47 |
| 17 | Kimi K3 (Max) | moonshot | 1489.6 | votes=17610；license=Kimi K3 license；variance=8.66 |
| 18 | Muse Spark 1.3 (Max) | meta | 1488.5 | votes=11686；license=Proprietary；variance=11.82 |
| 19 | GLM-5.3 (Max) | zai | 1487.0 | votes=13903；license=MIT；variance=10.37 |
| 20 | Claude Sonnet 5.5 (xHigh) | anthropic | 1486.0 | votes=5930；license=Proprietary；variance=20.45 |
| 21 | Claude Opus 4.8 (High) | anthropic | 1483.9 | votes=29619；license=Proprietary；variance=6.87 |
| 22 | Gemini 3.5 Flash (High) | google | 1483.8 | votes=22295；license=Proprietary；variance=7.38 |
| 23 | GPT-5.5 (High) | openai | 1483.8 | votes=31409；license=Proprietary；variance=6.51 |
| 24 | Gemini 3.1 Pro Preview | google | 1481.9 | votes=58264；license=Proprietary；variance=4.34 |
| 25 | GPT-5.5 | openai | 1481.8 | votes=32768；license=Proprietary；variance=6.35 |
| 26 | Qwen3.7-Max-Preview | alibaba | 1481.7 | votes=1689；license=Proprietary；variance=60.33 |
| 27 | GLM-5.3-Flash | zai | 1481.3 | votes=22043；license=MIT；variance=8.73 |
| 28 | MiMo-V2.5-Pro | xiaomi | 1480.9 | votes=33966；license=MIT；variance=5.92 |
| 29 | GPT-5.6 Sol (xHigh) | openai | 1479.8 | votes=20103；license=Proprietary；variance=8.26 |
| 30 | Claude Opus 4.5 (20251101) | anthropic | 1479.4 | votes=23986；license=Proprietary；variance=6.28 |
| … | *（本榜共 399 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·主榜·难题(Hard Prompts)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=hard_prompts, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 421 个模型，本表取 rank 最小的 421 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1550.5 | votes=2675；license=Proprietary；variance=37.59 |
| 2 | Gemini 4 Argon (High) | google | 1543.2 | votes=12589；license=Proprietary；variance=10.97 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1530.9 | votes=9571；license=Proprietary；variance=13.73 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1526.7 | votes=11704；license=Proprietary；variance=11.30 |
| 5 | Claude Opus 5 (Max) | anthropic | 1525.1 | votes=22953；license=Proprietary；variance=7.67 |
| 6 | Claude Opus 4.6 (High) | anthropic | 1524.6 | votes=53651；license=Proprietary；variance=4.06 |
| 7 | Claude Opus 5 (High) | anthropic | 1522.3 | votes=47908；license=Proprietary；variance=4.97 |
| 8 | Claude Opus 4.6 | anthropic | 1522.3 | votes=57833；license=Proprietary；variance=3.86 |
| 9 | Muse Wonder (Max) | meta | 1513.9 | votes=7605；license=Proprietary；variance=15.42 |
| 10 | Gemini 3.8 Flash (High) | google | 1511.1 | votes=39452；license=Proprietary；variance=6.49 |
| 11 | MiMo-V2.6-Pro | xiaomi | 1510.7 | votes=2625；license=MIT；variance=35.13 |
| 12 | Claude Fable 5 (High) | anthropic | 1507.6 | votes=29563；license=Proprietary；variance=6.07 |
| 13 | Claude Opus 4.7 (High) | anthropic | 1505.6 | votes=43105；license=Proprietary；variance=5.14 |
| 14 | Muse Spark 1.3 (Max) | meta | 1502.0 | votes=16950；license=Proprietary；variance=8.91 |
| 15 | Claude Opus 4.7 | anthropic | 1499.8 | votes=43819；license=Proprietary；variance=5.19 |
| 16 | Qwen3.8-Max | alibaba | 1498.9 | votes=23736；license=Proprietary；variance=7.07 |
| 17 | Gemini 3.7 Flash (High) | google | 1498.0 | votes=21648；license=Proprietary；variance=7.66 |
| 18 | Kimi K3 (Max) | moonshot | 1493.9 | votes=26053；license=Kimi K3 license；variance=6.37 |
| 19 | Muse Spark 1.2 (xHigh) | meta | 1493.5 | votes=9542；license=Proprietary；variance=13.01 |
| 20 | GLM-5.3 (Max) | zai | 1493.2 | votes=19436；license=MIT；variance=7.98 |
| 21 | GLM-5.3-Flash | zai | 1489.8 | votes=32023；license=MIT；variance=6.92 |
| 22 | Gemini 3.5 Flash (High) | google | 1489.2 | votes=31788；license=Proprietary；variance=5.43 |
| 23 | GPT-5.5 (High) | openai | 1488.6 | votes=44835；license=Proprietary；variance=4.92 |
| 24 | Claude Sonnet 5.5 (xHigh) | anthropic | 1487.3 | votes=8627；license=Proprietary；variance=14.26 |
| 25 | Muse Spark 1.1 | meta | 1486.1 | votes=30036；license=Proprietary；variance=5.92 |
| 26 | MiMo-V2.5-Pro | xiaomi | 1485.5 | votes=50030；license=MIT；variance=4.42 |
| 27 | GPT-5.5 | openai | 1485.4 | votes=46535；license=Proprietary；variance=4.85 |
| 28 | Gemini 3.6 Flash (High) | google | 1485.4 | votes=23654；license=Proprietary；variance=6.93 |
| 29 | Gemini 3.5 Flash (Medium) | google | 1485.2 | votes=30908；license=Proprietary；variance=6.05 |
| 30 | GPT-5.4 (High) | openai | 1485.1 | votes=41660；license=Proprietary；variance=5.22 |
| … | *（本榜共 421 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·主榜·难题·英文(Hard Prompts English)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=hard_prompts_english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 最小的 419 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1545.0 | votes=982；license=Proprietary；variance=100.52 |
| 2 | Gemini 4 Argon (High) | google | 1539.6 | votes=4804；license=Proprietary；variance=23.40 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1534.8 | votes=3585；license=Proprietary；variance=30.92 |
| 4 | Claude Opus 4.6 (High) | anthropic | 1530.6 | votes=23923；license=Proprietary；variance=6.87 |
| 5 | Claude Opus 4.6 | anthropic | 1527.9 | votes=26152；license=Proprietary；variance=6.43 |
| 6 | Claude Opus 5 (Max) | anthropic | 1522.1 | votes=9158；license=Proprietary；variance=13.41 |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1521.1 | votes=4652；license=Proprietary；variance=22.95 |
| 8 | Muse Wonder (Max) | meta | 1519.6 | votes=2946；license=Proprietary；variance=35.42 |
| 9 | Claude Opus 5 (High) | anthropic | 1518.6 | votes=19279；license=Proprietary；variance=8.66 |
| 10 | MiMo-V2.6-Pro | xiaomi | 1516.7 | votes=938；license=MIT；variance=93.94 |
| 11 | Claude Fable 5 (High) | anthropic | 1510.4 | votes=12605；license=Proprietary；variance=10.01 |
| 12 | Gemini 3.8 Flash (High) | google | 1508.0 | votes=15195；license=Proprietary；variance=9.95 |
| 13 | Claude Opus 4.7 (High) | anthropic | 1507.8 | votes=20592；license=Proprietary；variance=8.23 |
| 14 | Qwen3.8-Max | alibaba | 1505.3 | votes=8932；license=Proprietary；variance=13.24 |
| 15 | Claude Opus 4.7 | anthropic | 1501.4 | votes=20897；license=Proprietary；variance=8.06 |
| 16 | GLM-5.3 (Max) | zai | 1500.6 | votes=7682；license=MIT；variance=14.92 |
| 17 | Muse Spark 1.3 (Max) | meta | 1500.4 | votes=6513；license=Proprietary；variance=17.33 |
| 18 | Claude Sonnet 5.5 (xHigh) | anthropic | 1494.6 | votes=3238；license=Proprietary；variance=32.52 |
| 19 | MiMo-V2.5-Pro | xiaomi | 1494.1 | votes=21598；license=MIT；variance=7.33 |
| 20 | Claude Sonnet 4.6 | anthropic | 1493.5 | votes=21079；license=Proprietary；variance=7.66 |
| 21 | Kimi K3 (Max) | moonshot | 1493.3 | votes=9777；license=Kimi K3 license；variance=11.96 |
| 22 | Muse Spark 1.2 (xHigh) | meta | 1491.1 | votes=3741；license=Proprietary；variance=27.73 |
| 23 | GLM-5.3-Flash | zai | 1490.9 | votes=11711；license=MIT；variance=11.27 |
| 24 | Gemini 3.7 Flash (High) | google | 1488.4 | votes=8643；license=Proprietary；variance=13.94 |
| 25 | MiMo-V2.6-Flash | xiaomi | 1488.4 | votes=4999；license=MIT；variance=21.99 |
| 26 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1487.9 | votes=3265；license=MIT；variance=29.61 |
| 27 | Claude Opus 4.8 (High) | anthropic | 1486.6 | votes=18549；license=Proprietary；variance=8.35 |
| 28 | ERNIE 5.1 | baidu | 1484.6 | votes=12288；license=Proprietary；variance=11.41 |
| 29 | Kimi K3.1 Pro (Max) | moonshot | 1484.2 | votes=689；license=Kimi K3.1 Pro License；variance=134.46 |
| 30 | Gemini 3.6 Flash (High) | google | 1483.5 | votes=9977；license=Proprietary；variance=11.99 |
| … | *（本榜共 419 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·主榜·专家级(Expert)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=expert, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 371 个模型，本表取 rank 最小的 371 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1582.9 | votes=400；license=Proprietary；variance=229.73 |
| 2 | Gemini 4 Argon (High) | google | 1554.6 | votes=1971；license=Proprietary；variance=52.67 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1553.0 | votes=1498；license=Proprietary；variance=67.99 |
| 4 | Claude Opus 5 (Max) | anthropic | 1552.3 | votes=3686；license=Proprietary；variance=29.26 |
| 5 | Claude Opus 5 (High) | anthropic | 1552.2 | votes=7963；license=Proprietary；variance=16.12 |
| 6 | Claude Fable 5.1 (Max) | anthropic | 1545.6 | votes=1720；license=Proprietary；variance=58.05 |
| 7 | Claude Opus 4.6 (High) | anthropic | 1543.1 | votes=7598；license=Proprietary；variance=15.23 |
| 8 | MiMo-V2.6-Pro | xiaomi | 1539.0 | votes=445；license=MIT；variance=196.59 |
| 9 | Claude Opus 4.6 | anthropic | 1537.4 | votes=9066；license=Proprietary；variance=13.47 |
| 10 | Claude Fable 5 (High) | anthropic | 1534.2 | votes=4906；license=Proprietary；variance=21.47 |
| 11 | Gemini 3.8 Flash (High) | google | 1527.2 | votes=6714；license=Proprietary；variance=17.72 |
| 12 | Claude Opus 4.7 | anthropic | 1520.7 | votes=6913；license=Proprietary；variance=16.77 |
| 13 | Claude Opus 4.7 (High) | anthropic | 1519.6 | votes=6748；license=Proprietary；variance=16.90 |
| 14 | GLM-5.3 (Max) | zai | 1518.5 | votes=2874；license=MIT；variance=34.71 |
| 15 | Muse Wonder (Max) | meta | 1515.3 | votes=1194；license=Proprietary；variance=78.27 |
| 16 | Kimi K3 (Max) | moonshot | 1515.3 | votes=3617；license=Kimi K3 license；variance=27.17 |
| 17 | GPT-5.6 Sol (xHigh) | openai | 1515.2 | votes=4777；license=Proprietary；variance=22.02 |
| 18 | Gemini 3.7 Flash (High) | google | 1515.0 | votes=3706；license=Proprietary；variance=27.70 |
| 19 | GLM-5.3-Flash | zai | 1511.8 | votes=4913；license=MIT；variance=22.48 |
| 20 | Muse Spark 1.3 (Max) | meta | 1510.2 | votes=2731；license=Proprietary；variance=35.89 |
| 21 | Qwen3.8-Max | alibaba | 1509.9 | votes=3788；license=Proprietary；variance=25.85 |
| 22 | Claude Sonnet 5.5 (xHigh) | anthropic | 1508.3 | votes=1312；license=Proprietary；variance=72.24 |
| 23 | GPT-5.5 (High) | openai | 1506.8 | votes=7205；license=Proprietary；variance=15.68 |
| 24 | amazon-nova-experimental-chat (26-02-10) | amazon | 1506.4 | votes=303；license=Proprietary；variance=269.11 |
| 25 | GPT-5.4 (High) | openai | 1506.2 | votes=6243；license=Proprietary；variance=17.87 |
| 26 | GPT-5.5 | openai | 1503.1 | votes=7487；license=Proprietary；variance=15.43 |
| 27 | Claude Opus 4.8 (High) | anthropic | 1502.2 | votes=6876；license=Proprietary；variance=16.15 |
| 28 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1502.1 | votes=1439；license=MIT；variance=62.81 |
| 29 | MiMo-V2.5-Pro | xiaomi | 1501.6 | votes=7430；license=MIT；variance=15.02 |
| 30 | Claude Sonnet 4.6 | anthropic | 1500.4 | votes=7226；license=Proprietary；variance=15.85 |
| … | *（本榜共 371 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·主榜·去并列(Exclude Ties)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=exclude_ties, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 421 个模型，本表取 rank 最小的 421 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1564.2 | votes=3310；license=Proprietary；variance=42.24 |
| 2 | Gemini 4 Argon (High) | google | 1555.5 | votes=15043；license=Proprietary；variance=13.63 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1533.0 | votes=11439；license=Proprietary；variance=16.75 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1532.2 | votes=15008；license=Proprietary；variance=13.31 |
| 5 | Claude Opus 5 (Max) | anthropic | 1523.8 | votes=27009；license=Proprietary；variance=9.40 |
| 6 | Muse Wonder (Max) | meta | 1519.7 | votes=8914；license=Proprietary；variance=18.86 |
| 7 | Claude Opus 5 (High) | anthropic | 1518.2 | votes=55821；license=Proprietary；variance=5.95 |
| 8 | Claude Opus 4.6 (High) | anthropic | 1516.9 | votes=64390；license=Proprietary；variance=4.84 |
| 9 | Gemini 3.8 Flash (High) | google | 1516.0 | votes=45782；license=Proprietary；variance=8.04 |
| 10 | Claude Opus 4.6 | anthropic | 1512.0 | votes=67787；license=Proprietary；variance=4.67 |
| 11 | Claude Fable 5 (High) | anthropic | 1504.0 | votes=34404；license=Proprietary；variance=7.50 |
| 12 | Muse Spark 1.3 (Max) | meta | 1504.0 | votes=19413；license=Proprietary；variance=11.33 |
| 13 | MiMo-V2.6-Pro | xiaomi | 1503.0 | votes=2992；license=MIT；variance=42.94 |
| 14 | Claude Opus 4.7 (High) | anthropic | 1501.5 | votes=49042；license=Proprietary；variance=6.26 |
| 15 | Gemini 3.7 Flash (High) | google | 1500.3 | votes=25015；license=Proprietary；variance=9.54 |
| 16 | Qwen3.8-Max | alibaba | 1496.7 | votes=26953；license=Proprietary；variance=8.88 |
| 17 | Muse Spark 1.2 (xHigh) | meta | 1493.0 | votes=11244；license=Proprietary；variance=15.38 |
| 18 | Claude Opus 4.7 | anthropic | 1492.3 | votes=50059；license=Proprietary；variance=6.15 |
| 19 | Gemini 3.5 Flash (High) | google | 1491.6 | votes=36049；license=Proprietary；variance=6.70 |
| 20 | Gemini 3 Pro | google | 1491.0 | votes=30047；license=Proprietary；variance=7.39 |
| 21 | Gemini 3.1 Pro Preview | google | 1489.5 | votes=99598；license=Proprietary；variance=3.91 |
| 22 | Gemini 3.6 Flash (High) | google | 1487.6 | votes=26478；license=Proprietary；variance=8.69 |
| 23 | Muse Spark 1.1 | meta | 1486.4 | votes=33959；license=Proprietary；variance=7.53 |
| 24 | Gemini 3.5 Flash (Medium) | google | 1486.1 | votes=34918；license=Proprietary；variance=7.55 |
| 25 | GLM-5.3 (Max) | zai | 1482.7 | votes=23077；license=MIT；variance=9.67 |
| 26 | Kimi K3 (Max) | moonshot | 1481.5 | votes=30321；license=Kimi K3 license；variance=7.85 |
| 27 | Qwen3.7-Max-Preview | alibaba | 1479.6 | votes=2997；license=Proprietary；variance=42.16 |
| 28 | Muse Spark | meta | 1479.3 | votes=10636；license=Proprietary；variance=14.37 |
| 29 | Qwen3.5-Max-Preview | alibaba | 1479.2 | votes=16423；license=Proprietary；variance=11.04 |
| 30 | GLM-5.3-Flash | zai | 1476.3 | votes=37211；license=MIT；variance=8.68 |
| … | *（本榜共 421 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·主榜·非英语(Non-English)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=non_english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 421 个模型，本表取 rank 最小的 421 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1533.6 | votes=2781；license=Proprietary；variance=35.80 |
| 2 | Gemini 4 Argon (High) | google | 1524.0 | votes=12333；license=Proprietary；variance=11.07 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1507.6 | votes=12202；license=Proprietary；variance=10.83 |
| 4 | Claude Opus 5.5 (High) | anthropic | 1502.7 | votes=9627；license=Proprietary；variance=13.47 |
| 5 | Claude Opus 5 (Max) | anthropic | 1500.1 | votes=21472；license=Proprietary；variance=7.83 |
| 6 | Claude Opus 5 (High) | anthropic | 1495.2 | votes=43973；license=Proprietary；variance=5.20 |
| 7 | Gemini 3.8 Flash (High) | google | 1492.7 | votes=37709；license=Proprietary；variance=6.48 |
| 8 | Muse Wonder (Max) | meta | 1490.8 | votes=7460；license=Proprietary；variance=15.50 |
| 9 | Claude Opus 4.6 (High) | anthropic | 1487.3 | votes=47601；license=Proprietary；variance=4.04 |
| 10 | Gemini 3.7 Flash (High) | google | 1485.6 | votes=20134；license=Proprietary；variance=8.00 |
| 11 | Claude Opus 4.6 | anthropic | 1484.3 | votes=49767；license=Proprietary；variance=3.91 |
| 12 | Muse Spark 1.3 (Max) | meta | 1482.1 | votes=16063；license=Proprietary；variance=9.05 |
| 13 | Claude Fable 5 (High) | anthropic | 1481.6 | votes=26298；license=Proprietary；variance=6.24 |
| 14 | Claude Opus 4.7 (High) | anthropic | 1480.4 | votes=34494；license=Proprietary；variance=5.56 |
| 15 | Muse Spark 1.2 (xHigh) | meta | 1477.9 | votes=9232；license=Proprietary；variance=13.36 |
| 16 | Gemini 3.5 Flash (High) | google | 1476.9 | votes=27404；license=Proprietary；variance=5.82 |
| 17 | Gemini 3.1 Pro Preview | google | 1475.8 | votes=74597；license=Proprietary；variance=3.31 |
| 18 | MiMo-V2.6-Pro | xiaomi | 1475.3 | votes=2565；license=MIT；variance=35.73 |
| 19 | Gemini 3 Pro | google | 1474.5 | votes=24970；license=Proprietary；variance=5.80 |
| 20 | Qwen3.8-Max | alibaba | 1474.5 | votes=22824；license=Proprietary；variance=7.06 |
| 21 | Claude Opus 4.7 | anthropic | 1474.2 | votes=35225；license=Proprietary；variance=5.59 |
| 22 | Qwen3.7-Max-Preview | alibaba | 1473.0 | votes=2032；license=Proprietary；variance=46.11 |
| 23 | Gemini 3.5 Flash (Medium) | google | 1472.1 | votes=26677；license=Proprietary；variance=6.34 |
| 24 | Muse Spark 1.1 | meta | 1471.8 | votes=27161；license=Proprietary；variance=6.18 |
| 25 | Gemini 3.6 Flash (High) | google | 1470.1 | votes=20495；license=Proprietary；variance=7.46 |
| 26 | GPT-5.5 (High) | openai | 1466.6 | votes=37252；license=Proprietary；variance=5.27 |
| 27 | Qwen3.5-Max-Preview | alibaba | 1465.7 | votes=12343；license=Proprietary；variance=9.31 |
| 28 | GPT-5.4 (High) | openai | 1464.9 | votes=35102；license=Proprietary；variance=5.50 |
| 29 | Kimi K3 (Max) | moonshot | 1464.7 | votes=25665；license=Kimi K3 license；variance=6.41 |
| 30 | Muse Spark | meta | 1463.7 | votes=7392；license=Proprietary；variance=14.20 |
| … | *（本榜共 421 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·主榜·法语(French)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=french, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 301 个模型，本表取 rank 最小的 301 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1550.2 | votes=749；license=Proprietary；variance=145.37 |
| 2 | Claude Opus 5 (High) | anthropic | 1519.9 | votes=2348；license=Proprietary；variance=52.41 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1514.7 | votes=693；license=Proprietary；variance=149.82 |
| 4 | Claude Opus 4.6 (High) | anthropic | 1512.3 | votes=2781；license=Proprietary；variance=44.08 |
| 5 | Muse Wonder (Max) | meta | 1511.0 | votes=477；license=Proprietary；variance=207.97 |
| 6 | Claude Fable 5 (High) | anthropic | 1509.0 | votes=1573；license=Proprietary；variance=71.64 |
| 7 | Muse Spark 1.3 (Max) | meta | 1508.6 | votes=882；license=Proprietary；variance=119.71 |
| 8 | Muse Spark 1.2 (xHigh) | meta | 1504.4 | votes=514；license=Proprietary；variance=196.41 |
| 9 | Qwen3.8-Max | alibaba | 1502.9 | votes=1304；license=Proprietary；variance=81.29 |
| 10 | Claude Opus 4.7 (High) | anthropic | 1502.9 | votes=2272；license=Proprietary；variance=52.56 |
| 11 | Gemini 3.6 Flash (High) | google | 1502.6 | votes=1138；license=Proprietary；variance=91.63 |
| 12 | GLM-5.3 (Max) | zai | 1501.7 | votes=1073；license=MIT；variance=98.24 |
| 13 | Claude Opus 4.6 | anthropic | 1498.5 | votes=2976；license=Proprietary；variance=41.69 |
| 14 | Claude Opus 5 (Max) | anthropic | 1498.2 | votes=1149；license=Proprietary；variance=92.14 |
| 15 | Claude Opus 5.5 (High) | anthropic | 1498.0 | votes=543；license=Proprietary；variance=178.02 |
| 16 | Claude Opus 4.7 | anthropic | 1497.0 | votes=2346；license=Proprietary；variance=51.58 |
| 17 | Gemini 3.8 Flash (High) | google | 1496.2 | votes=2133；license=Proprietary；variance=57.35 |
| 18 | Muse Spark | meta | 1493.8 | votes=475；license=Proprietary；variance=205.51 |
| 19 | Gemini 3 Pro | google | 1493.3 | votes=961；license=Proprietary；variance=99.75 |
| 20 | Gemini 3.7 Flash (High) | google | 1493.3 | votes=1053；license=Proprietary；variance=101.44 |
| 21 | GPT-5.4 (High) | openai | 1493.2 | votes=2373；license=Proprietary；variance=50.32 |
| 22 | Claude Sonnet 5.5 (xHigh) | anthropic | 1492.2 | votes=512；license=Proprietary；variance=184.66 |
| 23 | Muse Spark 1.1 | meta | 1492.2 | votes=1570；license=Proprietary；variance=70.07 |
| 24 | Gemini 3.5 Flash (High) | google | 1490.9 | votes=1515；license=Proprietary；variance=71.37 |
| 25 | GLM-5.3-Flash | zai | 1489.7 | votes=1876；license=MIT；variance=62.26 |
| 26 | ERNIE 5.1 | baidu | 1487.4 | votes=1489；license=Proprietary；variance=74.35 |
| 27 | MiMo-V2.5-Pro | xiaomi | 1487.4 | votes=2838；license=MIT；variance=43.58 |
| 28 | Gemini 3.1 Pro Preview | google | 1487.0 | votes=4402；license=Proprietary；variance=31.17 |
| 29 | Qwen3.5-Max-Preview | alibaba | 1484.7 | votes=743；license=Proprietary；variance=128.89 |
| 30 | GPT-5.5 | openai | 1484.6 | votes=2488；license=Proprietary；variance=48.74 |
| … | *（本榜共 301 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·主榜·德语(German)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=german, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 320 个模型，本表取 rank 最小的 320 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1576.3 | votes=283；license=Proprietary；variance=385.34 |
| 2 | Claude Opus 5 (Max) | anthropic | 1519.9 | votes=632；license=Proprietary；variance=158.88 |
| 3 | Gemini 3 Pro | google | 1515.9 | votes=810；license=Proprietary；variance=125.21 |
| 4 | Gemini 3.7 Flash (High) | google | 1515.6 | votes=503；license=Proprietary；variance=189.01 |
| 5 | Claude Opus 5.5 (High) | anthropic | 1513.6 | votes=224；license=Proprietary；variance=432.29 |
| 6 | Muse Spark 1.3 (Max) | meta | 1507.7 | votes=389；license=Proprietary；variance=237.90 |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1504.6 | votes=358；license=Proprietary；variance=259.47 |
| 8 | Claude Opus 4.6 (High) | anthropic | 1502.9 | votes=1355；license=Proprietary；variance=75.09 |
| 9 | Gemini 3.8 Flash (High) | google | 1502.8 | votes=933；license=Proprietary；variance=108.42 |
| 10 | Claude Opus 5 (High) | anthropic | 1502.2 | votes=1179；license=Proprietary；variance=90.13 |
| 11 | GLM-5.3 (Max) | zai | 1499.0 | votes=469；license=MIT；variance=190.81 |
| 12 | Muse Spark | meta | 1498.2 | votes=236；license=Proprietary；variance=395.42 |
| 13 | Gemini 3 Flash | google | 1497.3 | votes=572；license=Proprietary；variance=163.24 |
| 14 | Claude Opus 4.7 (High) | anthropic | 1495.9 | votes=1020；license=Proprietary；variance=92.72 |
| 15 | Gemini 3.1 Pro Preview | google | 1491.8 | votes=2220；license=Proprietary；variance=51.45 |
| 16 | Muse Spark 1.2 (xHigh) | meta | 1491.7 | votes=223；license=Proprietary；variance=406.30 |
| 17 | Gemini 3.5 Flash (High) | google | 1491.4 | votes=764；license=Proprietary；variance=129.91 |
| 18 | Gemini 3.5 Flash (Medium) | google | 1490.9 | votes=749；license=Proprietary；variance=132.60 |
| 19 | Claude Opus 4.6 | anthropic | 1489.6 | votes=1413；license=Proprietary；variance=73.17 |
| 20 | Qwen3.5-Max-Preview | alibaba | 1487.7 | votes=383；license=Proprietary；variance=232.65 |
| 21 | Gemini 2.5 Pro | google | 1486.8 | votes=2646；license=Proprietary；variance=40.84 |
| 22 | Claude Opus 4.7 | anthropic | 1485.0 | votes=1039；license=Proprietary；variance=94.51 |
| 23 | Kimi K3 (Max) | moonshot | 1483.6 | votes=779；license=Kimi K3 license；variance=126.33 |
| 24 | Claude Fable 5 (High) | anthropic | 1482.2 | votes=719；license=Proprietary；variance=132.89 |
| 25 | Gemini 3.6 Flash (High) | google | 1481.9 | votes=583；license=Proprietary；variance=159.26 |
| 26 | GPT-5.5 | openai | 1481.5 | votes=1099；license=Proprietary；variance=94.51 |
| 27 | Qwen3.8-Max | alibaba | 1474.3 | votes=561；license=Proprietary；variance=157.44 |
| 28 | GPT-5.6 Sol (xHigh) | openai | 1473.3 | votes=699；license=Proprietary；variance=134.38 |
| 29 | GPT-5.4 (High) | openai | 1473.2 | votes=1089；license=Proprietary；variance=89.45 |
| 30 | NVIDIA-Nemotron-3-Ultra-550B-A55B (NVFP4) | nvidia | 1471.9 | votes=210；license=OpenMDW-1.1；variance=402.56 |
| … | *（本榜共 320 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·主榜·日语(Japanese)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=japanese, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 288 个模型，本表取 rank 最小的 288 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.1 (Max) | anthropic | 1560.9 | votes=362；license=Proprietary；variance=306.98 |
| 2 | Gemini 4 Argon (High) | google | 1539.0 | votes=301；license=Proprietary；variance=360.99 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1529.6 | votes=253；license=Proprietary；variance=393.07 |
| 4 | Muse Wonder (Max) | meta | 1522.5 | votes=209；license=Proprietary；variance=475.80 |
| 5 | Claude Opus 5 (Max) | anthropic | 1520.6 | votes=636；license=Proprietary；variance=174.66 |
| 6 | Gemini 3.7 Flash (High) | google | 1514.6 | votes=552；license=Proprietary；variance=195.19 |
| 7 | Claude Opus 5 (High) | anthropic | 1513.8 | votes=1227；license=Proprietary；variance=104.75 |
| 8 | Gemini 3.8 Flash (High) | google | 1511.5 | votes=1021；license=Proprietary；variance=119.33 |
| 9 | Gemini 3 Pro | google | 1508.5 | votes=473；license=Proprietary；variance=227.34 |
| 10 | Claude Fable 5 (High) | anthropic | 1501.5 | votes=676；license=Proprietary；variance=155.91 |
| 11 | GPT-5.5 (High) | openai | 1500.2 | votes=897；license=Proprietary；variance=119.12 |
| 12 | Kimi K3 (Max) | moonshot | 1493.3 | votes=765；license=Kimi K3 license；variance=142.99 |
| 13 | Qwen3.5-Max-Preview | alibaba | 1492.4 | votes=205；license=Proprietary；variance=521.23 |
| 14 | Gemini 3.1 Pro Preview | google | 1491.2 | votes=1651；license=Proprietary；variance=73.27 |
| 15 | Gemini 3 Flash | google | 1490.8 | votes=336；license=Proprietary；variance=304.63 |
| 16 | Gemini 3.5 Flash (High) | google | 1489.0 | votes=691；license=Proprietary；variance=150.60 |
| 17 | Claude Opus 4.6 (High) | anthropic | 1488.0 | votes=977；license=Proprietary；variance=112.07 |
| 18 | Muse Spark 1.2 (xHigh) | meta | 1483.7 | votes=243；license=Proprietary；variance=403.56 |
| 19 | Muse Spark 1.3 (Max) | meta | 1483.0 | votes=416；license=Proprietary；variance=257.39 |
| 20 | GPT-5.4 (High) | openai | 1480.6 | votes=674；license=Proprietary；variance=156.94 |
| 21 | Gemini 3.6 Flash (High) | google | 1475.3 | votes=619；license=Proprietary；variance=171.89 |
| 22 | GPT-5.5 | openai | 1473.9 | votes=791；license=Proprietary；variance=137.69 |
| 23 | Claude Opus 4.6 | anthropic | 1472.3 | votes=1030；license=Proprietary；variance=107.06 |
| 24 | GPT-5.6 Sol (xHigh) | openai | 1470.8 | votes=716；license=Proprietary；variance=152.26 |
| 25 | GLM-5.3 (Max) | zai | 1470.4 | votes=531；license=MIT；variance=192.32 |
| 26 | Claude Opus 4.7 (High) | anthropic | 1470.1 | votes=708；license=Proprietary；variance=152.09 |
| 27 | Qwen3.8-Max | alibaba | 1461.3 | votes=622；license=Proprietary；variance=176.26 |
| 28 | Gemini 3.5 Flash (Medium) | google | 1461.1 | votes=673；license=Proprietary；variance=161.50 |
| 29 | Gemini 2.5 Pro | google | 1460.9 | votes=2059；license=Proprietary；variance=55.92 |
| 30 | Claude Opus 4.7 | anthropic | 1460.3 | votes=809；license=Proprietary；variance=133.47 |
| … | *（本榜共 288 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·主榜·韩语(Korean)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=korean, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 289 个模型，本表取 rank 最小的 289 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5.5 (High) | anthropic | 1504.9 | votes=229；license=Proprietary；variance=410.12 |
| 2 | Claude Opus 5 (Max) | anthropic | 1504.1 | votes=649；license=Proprietary；variance=144.76 |
| 3 | Claude Opus 5 (High) | anthropic | 1501.2 | votes=1286；license=Proprietary；variance=85.83 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1501.1 | votes=271；license=Proprietary；variance=345.47 |
| 5 | Gemini 4 Argon (High) | google | 1496.9 | votes=262；license=Proprietary；variance=364.94 |
| 6 | Muse Spark 1.3 (Max) | meta | 1489.2 | votes=414；license=Proprietary；variance=235.52 |
| 7 | Gemini 3.7 Flash (High) | google | 1483.0 | votes=571；license=Proprietary；variance=176.82 |
| 8 | Claude Fable 5 (High) | anthropic | 1481.4 | votes=810；license=Proprietary；variance=129.58 |
| 9 | Gemini 3.8 Flash (High) | google | 1470.0 | votes=970；license=Proprietary；variance=114.90 |
| 10 | Claude Opus 4.7 | anthropic | 1464.5 | votes=1097；license=Proprietary；variance=92.45 |
| 11 | Muse Spark | meta | 1461.0 | votes=251；license=Proprietary；variance=391.16 |
| 12 | Claude Opus 4.6 | anthropic | 1460.4 | votes=1528；license=Proprietary；variance=72.54 |
| 13 | Muse Spark 1.1 | meta | 1457.9 | votes=779；license=Proprietary；variance=121.57 |
| 14 | Gemini 3.1 Pro Preview | google | 1457.0 | votes=2257；license=Proprietary；variance=52.39 |
| 15 | Gemini 3.5 Flash (Medium) | google | 1455.6 | votes=789；license=Proprietary；variance=118.95 |
| 16 | Qwen3.8-Max | alibaba | 1454.9 | votes=639；license=Proprietary；variance=148.95 |
| 17 | Claude Opus 4.6 (High) | anthropic | 1452.4 | votes=1369；license=Proprietary；variance=77.37 |
| 18 | GPT-5.5 (High) | openai | 1451.9 | votes=1093；license=Proprietary；variance=91.41 |
| 19 | Muse Spark 1.2 (xHigh) | meta | 1451.7 | votes=269；license=Proprietary；variance=316.50 |
| 20 | Gemini 3.5 Flash (High) | google | 1450.1 | votes=901；license=Proprietary；variance=104.22 |
| 21 | Claude Opus 4.7 (High) | anthropic | 1449.0 | votes=1034；license=Proprietary；variance=98.18 |
| 22 | GPT-5.4 (High) | openai | 1448.3 | votes=1084；license=Proprietary；variance=99.31 |
| 23 | GPT-5.6 Sol (xHigh) | openai | 1447.1 | votes=782；license=Proprietary；variance=125.27 |
| 24 | Gemini 3 Pro | google | 1447.0 | votes=716；license=Proprietary；variance=136.05 |
| 25 | Gemini 3 Flash | google | 1446.0 | votes=572；license=Proprietary；variance=171.31 |
| 26 | Gemini 3.6 Flash (High) | google | 1443.0 | votes=630；license=Proprietary；variance=140.91 |
| 27 | Kimi K3 (Max) | moonshot | 1442.0 | votes=743；license=Kimi K3 license；variance=125.59 |
| 28 | GPT-5.5 | openai | 1441.4 | votes=1111；license=Proprietary；variance=93.19 |
| 29 | MiMo-V2.5-Pro | xiaomi | 1439.6 | votes=1331；license=MIT；variance=79.94 |
| 30 | GPT-6.1 Sol (Max) | openai | 1439.5 | votes=220；license=Proprietary；variance=417.74 |
| … | *（本榜共 289 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·主榜·波兰语(Polish)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=polish, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 244 个模型，本表取 rank 最小的 244 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1539.7 | votes=309；license=Proprietary；variance=324.64 |
| 2 | Claude Fable 5.1 (Max) | anthropic | 1538.0 | votes=311；license=Proprietary；variance=280.74 |
| 3 | Muse Wonder (Max) | meta | 1537.9 | votes=198；license=Proprietary；variance=437.01 |
| 4 | Claude Opus 5 (Max) | anthropic | 1522.1 | votes=577；license=Proprietary；variance=153.99 |
| 5 | Claude Opus 5 (High) | anthropic | 1517.0 | votes=1138；license=Proprietary；variance=87.53 |
| 6 | Gemini 3.5 Flash (High) | google | 1514.5 | votes=808；license=Proprietary；variance=116.70 |
| 7 | Claude Opus 5.5 (High) | anthropic | 1512.2 | votes=200；license=Proprietary；variance=418.89 |
| 8 | Muse Spark 1.2 (xHigh) | meta | 1509.6 | votes=210；license=Proprietary；variance=403.85 |
| 9 | Gemini 3.8 Flash (High) | google | 1508.4 | votes=935；license=Proprietary；variance=102.40 |
| 10 | Gemini 3.7 Flash (High) | google | 1507.2 | votes=542；license=Proprietary；variance=170.97 |
| 11 | Gemini 3 Pro | google | 1503.2 | votes=1352；license=Proprietary；variance=70.68 |
| 12 | Muse Spark 1.1 | meta | 1501.1 | votes=734；license=Proprietary；variance=128.01 |
| 13 | Muse Spark 1.3 (Max) | meta | 1499.1 | votes=390；license=Proprietary；variance=240.70 |
| 14 | Gemini 3.5 Flash (Medium) | google | 1498.6 | votes=691；license=Proprietary；variance=132.42 |
| 15 | Gemini 3.1 Pro Preview | google | 1497.7 | votes=2546；license=Proprietary；variance=38.31 |
| 16 | Claude Opus 4.6 (High) | anthropic | 1496.8 | votes=1626；license=Proprietary；variance=57.19 |
| 17 | Gemini 3 Flash | google | 1494.3 | votes=974；license=Proprietary；variance=94.25 |
| 18 | Claude Fable 5 (High) | anthropic | 1490.4 | votes=699；license=Proprietary；variance=126.39 |
| 19 | Claude Opus 4.7 | anthropic | 1490.0 | votes=1119；license=Proprietary；variance=81.92 |
| 20 | Claude Sonnet 5.5 (xHigh) | anthropic | 1490.0 | votes=221；license=Proprietary；variance=376.91 |
| 21 | Claude Opus 4.6 | anthropic | 1489.0 | votes=1657；license=Proprietary；variance=58.88 |
| 22 | Dola Seed 2.0 Pro | bytedance | 1486.7 | votes=1645；license=Proprietary；variance=59.72 |
| 23 | ERNIE-5.0-Preview (1203) | baidu | 1484.0 | votes=354；license=Proprietary；variance=244.66 |
| 24 | ERNIE-5.0-Preview (1022) | baidu | 1482.9 | votes=216；license=Proprietary；variance=407.38 |
| 25 | Claude Opus 4.7 (High) | anthropic | 1479.0 | votes=1195；license=Proprietary；variance=75.29 |
| 26 | Gemini 2.5 Pro | google | 1478.9 | votes=6489；license=Proprietary；variance=18.49 |
| 27 | Qwen3.8-Max | alibaba | 1477.1 | votes=559；license=Proprietary；variance=154.87 |
| 28 | Gemini 3.6 Flash (High) | google | 1476.6 | votes=533；license=Proprietary；variance=166.81 |
| 29 | Muse Spark | meta | 1475.4 | votes=314；license=Proprietary；variance=278.48 |
| 30 | GPT-5.4 (High) | openai | 1473.0 | votes=1316；license=Proprietary；variance=71.43 |
| … | *（本榜共 244 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·主榜·俄语(Russian)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=russian, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 385 个模型，本表取 rank 最小的 385 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1560.4 | votes=635；license=Proprietary；variance=151.55 |
| 2 | Gemini 4 Argon (High) | google | 1539.7 | votes=2848；license=Proprietary；variance=37.73 |
| 3 | Gemini 3.8 Flash (High) | google | 1518.0 | votes=8474；license=Proprietary；variance=15.28 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1517.9 | votes=2756；license=Proprietary；variance=38.30 |
| 5 | Claude Opus 5.5 (High) | anthropic | 1516.0 | votes=2205；license=Proprietary；variance=46.90 |
| 6 | Muse Wonder (Max) | meta | 1513.0 | votes=1761；license=Proprietary；variance=56.02 |
| 7 | Gemini 3.7 Flash (High) | google | 1512.9 | votes=4347；license=Proprietary；variance=24.81 |
| 8 | Claude Opus 5 (Max) | anthropic | 1506.6 | votes=4447；license=Proprietary；variance=24.15 |
| 9 | Claude Opus 5 (High) | anthropic | 1505.7 | votes=9165；license=Proprietary；variance=14.16 |
| 10 | Claude Fable 5 (High) | anthropic | 1501.5 | votes=5295；license=Proprietary；variance=19.91 |
| 11 | Gemini 3.1 Pro Preview | google | 1496.9 | votes=15297；license=Proprietary；variance=8.68 |
| 12 | Claude Opus 4.6 | anthropic | 1495.5 | votes=10252；license=Proprietary；variance=11.38 |
| 13 | Claude Opus 4.6 (High) | anthropic | 1494.6 | votes=9883；license=Proprietary；variance=11.78 |
| 14 | Claude Opus 4.7 (High) | anthropic | 1494.4 | votes=6790；license=Proprietary；variance=16.70 |
| 15 | Gemini 3.5 Flash (High) | google | 1493.8 | votes=5379；license=Proprietary；variance=19.35 |
| 16 | Muse Spark 1.3 (Max) | meta | 1492.8 | votes=3722；license=Proprietary；variance=28.10 |
| 17 | Gemini 3 Pro | google | 1492.6 | votes=5045；license=Proprietary；variance=19.11 |
| 18 | Gemini 3.5 Flash (Medium) | google | 1492.5 | votes=5306；license=Proprietary；variance=19.91 |
| 19 | Qwen3.8-Max | alibaba | 1487.7 | votes=5085；license=Proprietary；variance=20.89 |
| 20 | Muse Spark 1.2 (xHigh) | meta | 1487.2 | votes=2050；license=Proprietary；variance=50.11 |
| 21 | Gemini 3.6 Flash (High) | google | 1487.1 | votes=4084；license=Proprietary；variance=24.85 |
| 22 | Claude Opus 4.7 | anthropic | 1485.0 | votes=6937；license=Proprietary；variance=16.74 |
| 23 | Muse Spark 1.1 | meta | 1482.7 | votes=5430；license=Proprietary；variance=19.26 |
| 24 | Kimi K3 (Max) | moonshot | 1481.7 | votes=5465；license=Kimi K3 license；variance=19.65 |
| 25 | Qwen3.7-Max-Preview | alibaba | 1481.2 | votes=402；license=Proprietary；variance=247.56 |
| 26 | GPT-5.4 (High) | openai | 1480.7 | votes=7134；license=Proprietary；variance=15.80 |
| 27 | Gemini 3 Flash | google | 1479.8 | votes=4133；license=Proprietary；variance=22.33 |
| 28 | MiMo-V2.6-Pro | xiaomi | 1478.7 | votes=596；license=MIT；variance=146.13 |
| 29 | Claude Opus 4.8 (High) | anthropic | 1475.1 | votes=7021；license=Proprietary；variance=15.51 |
| 30 | GPT-5.5 | openai | 1473.2 | votes=7327；license=Proprietary；variance=15.25 |
| … | *（本榜共 385 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·主榜·西班牙语(Spanish)

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=spanish, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 303 个模型，本表取 rank 最小的 303 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5 (Max) | anthropic | 1521.8 | votes=1086；license=Proprietary；variance=92.78 |
| 2 | Claude Fable 5.1 (Max) | anthropic | 1515.6 | votes=667；license=Proprietary；variance=134.38 |
| 3 | Gemini 4 Argon (High) | google | 1515.3 | votes=767；license=Proprietary；variance=129.37 |
| 4 | Claude Opus 5.5 (High) | anthropic | 1509.6 | votes=513；license=Proprietary；variance=188.05 |
| 5 | Claude Opus 4.6 | anthropic | 1506.5 | votes=2980；license=Proprietary；variance=37.95 |
| 6 | Claude Opus 5 (High) | anthropic | 1505.4 | votes=2265；license=Proprietary；variance=49.60 |
| 7 | Claude Opus 4.6 (High) | anthropic | 1504.2 | votes=2887；license=Proprietary；variance=38.90 |
| 8 | Claude Opus 4.7 (High) | anthropic | 1494.9 | votes=2033；license=Proprietary；variance=53.67 |
| 9 | Qwen3.8-Max | alibaba | 1494.6 | votes=1206；license=Proprietary；variance=82.88 |
| 10 | Muse Spark 1.3 (Max) | meta | 1493.6 | votes=877；license=Proprietary；variance=114.56 |
| 11 | Muse Spark 1.2 (xHigh) | meta | 1490.1 | votes=497；license=Proprietary；variance=184.27 |
| 12 | Claude Fable 5 (High) | anthropic | 1489.0 | votes=1449；license=Proprietary；variance=68.97 |
| 13 | Gemini 3.8 Flash (High) | google | 1486.0 | votes=2155；license=Proprietary；variance=52.00 |
| 14 | Gemini 3.7 Flash (High) | google | 1484.2 | votes=1073；license=Proprietary；variance=93.30 |
| 15 | GLM-5.2 (Max) | zai | 1482.7 | votes=1665；license=MIT；variance=61.56 |
| 16 | Gemini 3.5 Flash (High) | google | 1481.6 | votes=1408；license=Proprietary；variance=72.30 |
| 17 | Gemini 3.1 Pro Preview | google | 1479.0 | votes=4264；license=Proprietary；variance=28.18 |
| 18 | Gemini 3.5 Flash (Medium) | google | 1476.4 | votes=1285；license=Proprietary；variance=76.51 |
| 19 | Kimi K3 (Max) | moonshot | 1475.9 | votes=1293；license=Kimi K3 license；variance=76.29 |
| 20 | GLM-5.3-Flash | zai | 1473.9 | votes=1859；license=MIT；variance=57.70 |
| 21 | Gemini 2.5 Pro | google | 1473.7 | votes=3431；license=Proprietary；variance=31.55 |
| 22 | ERNIE-5.0-Preview (1203) | baidu | 1472.8 | votes=239；license=Proprietary；variance=352.26 |
| 23 | Muse Wonder (Max) | meta | 1472.6 | votes=438；license=Proprietary；variance=208.86 |
| 24 | Gemini 3.6 Flash (High) | google | 1472.4 | votes=939；license=Proprietary；variance=106.10 |
| 25 | Claude Opus 4.7 | anthropic | 1472.0 | votes=2081；license=Proprietary；variance=49.91 |
| 26 | ERNIE 5.1 | baidu | 1472.0 | votes=1279；license=Proprietary；variance=82.85 |
| 27 | Mistral Large 4 | mistral | 1470.8 | votes=198；license=Modified MIT；variance=459.12 |
| 28 | Gemini 3 Flash | google | 1469.5 | votes=996；license=Proprietary；variance=91.74 |
| 29 | GLM-5.1 | zai | 1469.3 | votes=2238；license=MIT；variance=46.76 |
| 30 | Qwen3.5-Max-Preview | alibaba | 1469.1 | votes=796；license=Proprietary；variance=114.78 |
| … | *（本榜共 303 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·主榜·行业·商业/管理/金融运营

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=industry_business_and_management_and_financial_operations, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 414 个模型，本表取 rank 最小的 414 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1520.3 | votes=3311；license=Proprietary；variance=32.27 |
| 2 | Gemini 4 Carbon (High) | google | 1519.4 | votes=713；license=Proprietary；variance=128.54 |
| 3 | Claude Opus 5 (Max) | anthropic | 1498.9 | votes=6622；license=Proprietary；variance=17.30 |
| 4 | Claude Opus 4.6 (High) | anthropic | 1497.0 | votes=16488；license=Proprietary；variance=8.35 |
| 5 | Claude Opus 5 (High) | anthropic | 1496.9 | votes=13777；license=Proprietary；variance=10.59 |
| 6 | Claude Opus 4.6 | anthropic | 1495.9 | votes=17536；license=Proprietary；variance=7.98 |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1495.3 | votes=3566；license=Proprietary；variance=28.20 |
| 8 | Claude Opus 5.5 (High) | anthropic | 1494.2 | votes=2671；license=Proprietary；variance=39.74 |
| 9 | Claude Opus 4.7 (High) | anthropic | 1490.7 | votes=12889；license=Proprietary；variance=10.77 |
| 10 | Muse Wonder (Max) | meta | 1489.2 | votes=2028；license=Proprietary；variance=48.01 |
| 11 | Muse Spark 1.2 (xHigh) | meta | 1484.4 | votes=2650；license=Proprietary；variance=38.52 |
| 12 | Muse Spark 1.3 (Max) | meta | 1484.2 | votes=4651；license=Proprietary；variance=22.57 |
| 13 | Gemini 3.8 Flash (High) | google | 1483.9 | votes=10852；license=Proprietary；variance=12.25 |
| 14 | Qwen3.8-Max | alibaba | 1481.3 | votes=6551；license=Proprietary；variance=16.80 |
| 15 | Gemini 3.7 Flash (High) | google | 1480.5 | votes=6023；license=Proprietary；variance=18.35 |
| 16 | Claude Fable 5 (High) | anthropic | 1479.5 | votes=8976；license=Proprietary；variance=12.88 |
| 17 | GPT-5.5 (High) | openai | 1478.4 | votes=13553；license=Proprietary；variance=10.21 |
| 18 | Claude Opus 4.7 | anthropic | 1477.4 | votes=13068；license=Proprietary；variance=10.69 |
| 19 | GPT-5.4 (High) | openai | 1474.9 | votes=12995；license=Proprietary；variance=10.57 |
| 20 | ERNIE 5.1 | baidu | 1473.8 | votes=7722；license=Proprietary；variance=15.25 |
| 21 | GPT-5.5 | openai | 1472.6 | votes=13897；license=Proprietary；variance=10.12 |
| 22 | Muse Spark 1.1 | meta | 1469.4 | votes=8666；license=Proprietary；variance=13.44 |
| 23 | Kimi K3 (Max) | moonshot | 1468.5 | votes=7550；license=Kimi K3 license；variance=14.65 |
| 24 | Kimi K3.1 Pro (Max) | moonshot | 1467.7 | votes=515；license=Kimi K3.1 Pro License；variance=175.80 |
| 25 | MiMo-V2.6-Pro | xiaomi | 1467.2 | votes=720；license=MIT；variance=127.91 |
| 26 | Gemini 3.5 Flash (High) | google | 1467.2 | votes=9200；license=Proprietary；variance=12.36 |
| 27 | MiMo-V2.5-Pro | xiaomi | 1466.9 | votes=14752；license=MIT；variance=9.13 |
| 28 | Gemini 3.6 Flash (High) | google | 1465.5 | votes=6714；license=Proprietary；variance=15.93 |
| 29 | Qwen3.5-Max-Preview | alibaba | 1463.5 | votes=4480；license=Proprietary；variance=21.63 |
| 30 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1463.2 | votes=2376；license=MIT；variance=39.64 |
| … | *（本榜共 414 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·主榜·行业·娱乐/体育/传媒

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=industry_entertainment_and_sports_and_media, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 最小的 419 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1526.5 | votes=1170；license=Proprietary；variance=87.06 |
| 2 | Gemini 4 Argon (High) | google | 1523.7 | votes=5372；license=Proprietary；variance=23.60 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1508.4 | votes=4140；license=Proprietary；variance=29.32 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1498.1 | votes=5118；license=Proprietary；variance=23.03 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1492.2 | votes=19149；license=Proprietary；variance=8.14 |
| 6 | Muse Wonder (Max) | meta | 1485.8 | votes=3235；license=Proprietary；variance=34.63 |
| 7 | Gemini 3.8 Flash (High) | google | 1483.8 | votes=16391；license=Proprietary；variance=10.39 |
| 8 | Claude Fable 5 (High) | anthropic | 1483.7 | votes=11912；license=Proprietary；variance=11.30 |
| 9 | Claude Opus 5 (Max) | anthropic | 1480.1 | votes=9581；license=Proprietary；variance=13.94 |
| 10 | Claude Opus 4.6 | anthropic | 1478.3 | votes=20016；license=Proprietary；variance=7.64 |
| 11 | Claude Opus 5 (High) | anthropic | 1476.9 | votes=19633；license=Proprietary；variance=9.39 |
| 12 | Claude Opus 4.7 (High) | anthropic | 1474.1 | votes=14889；license=Proprietary；variance=10.49 |
| 13 | Gemini 3.7 Flash (High) | google | 1473.9 | votes=8876；license=Proprietary；variance=14.84 |
| 14 | Qwen3.8-Max | alibaba | 1469.6 | votes=9140；license=Proprietary；variance=13.81 |
| 15 | Claude Opus 4.7 | anthropic | 1466.2 | votes=15272；license=Proprietary；variance=10.13 |
| 16 | Gemini 3.1 Pro Preview | google | 1465.4 | votes=30760；license=Proprietary；variance=6.08 |
| 17 | Gemini 3 Pro | google | 1464.7 | votes=7856；license=Proprietary；variance=14.19 |
| 18 | Muse Spark 1.3 (Max) | meta | 1463.6 | votes=6844；license=Proprietary；variance=18.01 |
| 19 | MiMo-V2.6-Pro | xiaomi | 1462.6 | votes=954；license=MIT；variance=97.97 |
| 20 | Gemini 3.5 Flash (High) | google | 1459.5 | votes=11666；license=Proprietary；variance=11.17 |
| 21 | Gemini 3.5 Flash (Medium) | google | 1458.9 | votes=11815；license=Proprietary；variance=11.51 |
| 22 | Kimi K3.1 Pro (Max) | moonshot | 1457.4 | votes=830；license=Kimi K3.1 Pro License；variance=114.24 |
| 23 | Qwen3.5-Max-Preview | alibaba | 1456.2 | votes=4234；license=Proprietary；variance=23.62 |
| 24 | Gemini 3.6 Flash (High) | google | 1456.0 | votes=9078；license=Proprietary；variance=13.69 |
| 25 | Claude Sonnet 5.5 (xHigh) | anthropic | 1453.7 | votes=3641；license=Proprietary；variance=31.46 |
| 26 | Muse Spark | meta | 1449.9 | votes=2595；license=Proprietary；variance=37.97 |
| 27 | Qwen3.7-Max-Preview | alibaba | 1449.1 | votes=717；license=Proprietary；variance=128.25 |
| 28 | Kimi K3 (Max) | moonshot | 1448.7 | votes=10183；license=Kimi K3 license；variance=12.58 |
| 29 | Gemini 3 Flash | google | 1448.4 | votes=5679；license=Proprietary；variance=18.33 |
| 30 | GLM-5.3 (Max) | zai | 1448.3 | votes=8187；license=MIT；variance=15.33 |
| … | *（本榜共 419 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·主榜·行业·法律与政府

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=industry_legal_and_government, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 393 个模型，本表取 rank 最小的 393 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1540.0 | votes=1571；license=Proprietary；variance=68.22 |
| 2 | Gemini 4 Carbon (High) | google | 1538.3 | votes=279；license=Proprietary；variance=348.22 |
| 3 | Claude Opus 5 (Max) | anthropic | 1527.3 | votes=3045；license=Proprietary；variance=34.38 |
| 4 | Claude Opus 5 (High) | anthropic | 1521.2 | votes=6205；license=Proprietary；variance=19.34 |
| 5 | Muse Wonder (Max) | meta | 1519.8 | votes=958；license=Proprietary；variance=106.28 |
| 6 | Claude Opus 5.5 (High) | anthropic | 1518.3 | votes=1222；license=Proprietary；variance=88.12 |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1516.6 | votes=1612；license=Proprietary；variance=63.62 |
| 8 | Claude Opus 4.6 (High) | anthropic | 1511.6 | votes=6871；license=Proprietary；variance=16.62 |
| 9 | Claude Opus 4.6 | anthropic | 1509.3 | votes=7100；license=Proprietary；variance=16.15 |
| 10 | Muse Spark 1.2 (xHigh) | meta | 1507.1 | votes=1125；license=Proprietary；variance=87.51 |
| 11 | Claude Opus 4.7 (High) | anthropic | 1505.3 | votes=5197；license=Proprietary；variance=21.13 |
| 12 | Gemini 3.8 Flash (High) | google | 1503.0 | votes=5099；license=Proprietary；variance=23.07 |
| 13 | Claude Fable 5 (High) | anthropic | 1499.0 | votes=3777；license=Proprietary；variance=28.11 |
| 14 | Qwen3.8-Max | alibaba | 1498.9 | votes=2660；license=Proprietary；variance=38.64 |
| 15 | Kimi K3 (Max) | moonshot | 1498.1 | votes=3126；license=Kimi K3 license；variance=32.58 |
| 16 | Gemini 3.7 Flash (High) | google | 1497.3 | votes=2754；license=Proprietary；variance=38.07 |
| 17 | Muse Spark 1.3 (Max) | meta | 1496.1 | votes=2134；license=Proprietary；variance=46.88 |
| 18 | GPT-5.5 (High) | openai | 1492.0 | votes=5537；license=Proprietary；variance=19.80 |
| 19 | Gemini 3 Pro | google | 1491.1 | votes=3015；license=Proprietary；variance=30.81 |
| 20 | GLM-5.2 (Max) | zai | 1489.5 | votes=4345；license=MIT；variance=24.11 |
| 21 | MiMo-V2.6-Pro | xiaomi | 1488.6 | votes=331；license=MIT；variance=284.79 |
| 22 | Claude Opus 4.7 | anthropic | 1488.6 | votes=5351；license=Proprietary；variance=20.50 |
| 23 | Gemini 3.5 Flash (High) | google | 1486.5 | votes=3983；license=Proprietary；variance=25.77 |
| 24 | Gemini 3.1 Pro Preview | google | 1486.3 | votes=10831；license=Proprietary；variance=11.51 |
| 25 | Gemini 3.5 Flash (Medium) | google | 1485.5 | votes=3769；license=Proprietary；variance=27.65 |
| 26 | GPT-5.4 (High) | openai | 1484.9 | votes=5175；license=Proprietary；variance=21.00 |
| 27 | Qwen3.5-Max-Preview | alibaba | 1484.8 | votes=1724；license=Proprietary；variance=52.97 |
| 28 | Muse Spark | meta | 1484.8 | votes=1013；license=Proprietary；variance=94.61 |
| 29 | GPT-5.5 | openai | 1481.8 | votes=5820；license=Proprietary；variance=18.75 |
| 30 | GLM-5.3 (Max) | zai | 1481.2 | votes=2580；license=MIT；variance=39.80 |
| … | *（本榜共 393 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·主榜·行业·生命/物理/社会科学

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=industry_life_and_physical_and_social_science, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 最小的 419 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1545.6 | votes=3189；license=Proprietary；variance=33.94 |
| 2 | Gemini 4 Carbon (High) | google | 1534.8 | votes=632；license=Proprietary；variance=149.85 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1533.8 | votes=3298；license=Proprietary；variance=31.06 |
| 4 | Claude Opus 5 (Max) | anthropic | 1532.5 | votes=5927；license=Proprietary；variance=18.51 |
| 5 | Claude Opus 5.5 (High) | anthropic | 1524.3 | votes=2535；license=Proprietary；variance=42.58 |
| 6 | Gemini 3.8 Flash (High) | google | 1522.3 | votes=10001；license=Proprietary；variance=12.99 |
| 7 | Claude Opus 5 (High) | anthropic | 1520.5 | votes=12490；license=Proprietary；variance=11.30 |
| 8 | Claude Opus 4.6 (High) | anthropic | 1518.6 | votes=13963；license=Proprietary；variance=9.29 |
| 9 | Qwen3.8-Max | alibaba | 1513.8 | votes=5511；license=Proprietary；variance=19.25 |
| 10 | Claude Opus 4.6 | anthropic | 1511.3 | votes=14785；license=Proprietary；variance=8.87 |
| 11 | Gemini 3.7 Flash (High) | google | 1511.0 | votes=5548；license=Proprietary；variance=19.35 |
| 12 | Muse Wonder (Max) | meta | 1510.1 | votes=1957；license=Proprietary；variance=50.45 |
| 13 | Muse Spark 1.3 (Max) | meta | 1508.8 | votes=4171；license=Proprietary；variance=25.42 |
| 14 | Claude Opus 4.7 (High) | anthropic | 1507.9 | votes=10887；license=Proprietary；variance=11.82 |
| 15 | Claude Fable 5 (High) | anthropic | 1505.9 | votes=7319；license=Proprietary；variance=15.01 |
| 16 | MiMo-V2.6-Pro | xiaomi | 1504.2 | votes=591；license=MIT；variance=146.26 |
| 17 | Kimi K3 (Max) | moonshot | 1502.7 | votes=6298；license=Kimi K3 license；variance=16.79 |
| 18 | GLM-5.3 (Max) | zai | 1500.8 | votes=5155；license=MIT；variance=20.46 |
| 19 | Muse Spark 1.2 (xHigh) | meta | 1500.6 | votes=2331；license=Proprietary；variance=42.91 |
| 20 | Qwen3.5-Max-Preview | alibaba | 1498.1 | votes=3697；license=Proprietary；variance=25.73 |
| 21 | Claude Opus 4.7 | anthropic | 1497.4 | votes=11036；license=Proprietary；variance=11.83 |
| 22 | Gemini 3.1 Pro Preview | google | 1496.1 | votes=21958；license=Proprietary；variance=6.73 |
| 23 | Gemini 3.5 Flash (Medium) | google | 1495.2 | votes=7600；license=Proprietary；variance=14.42 |
| 24 | Gemini 3.5 Flash (High) | google | 1493.5 | votes=7854；license=Proprietary；variance=13.65 |
| 25 | Gemini 3.6 Flash (High) | google | 1489.8 | votes=5695；license=Proprietary；variance=17.80 |
| 26 | GLM-5.2 (Max) | zai | 1488.1 | votes=8963；license=MIT；variance=12.55 |
| 27 | GPT-5.5 (High) | openai | 1485.1 | votes=11420；license=Proprietary；variance=11.04 |
| 28 | Gemini 3 Pro | google | 1484.9 | votes=6910；license=Proprietary；variance=15.17 |
| 29 | GLM-5.3-Flash | zai | 1484.8 | votes=8099；license=MIT；variance=14.68 |
| 30 | GPT-5.5 | openai | 1484.2 | votes=11619；license=Proprietary；variance=10.91 |
| … | *（本榜共 419 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·主榜·行业·数学

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=industry_mathematical, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 401 个模型，本表取 rank 最小的 401 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1550.6 | votes=1175；license=Proprietary；variance=84.33 |
| 2 | Claude Opus 5 (High) | anthropic | 1543.2 | votes=4082；license=Proprietary；variance=28.14 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1541.8 | votes=1093；license=Proprietary；variance=87.32 |
| 4 | Claude Opus 5 (Max) | anthropic | 1539.0 | votes=1977；license=Proprietary；variance=51.01 |
| 5 | Gemini 4 Carbon (High) | google | 1538.1 | votes=237；license=Proprietary；variance=411.05 |
| 6 | Claude Opus 5.5 (High) | anthropic | 1536.0 | votes=838；license=Proprietary；variance=113.53 |
| 7 | Claude Opus 4.6 (High) | anthropic | 1525.4 | votes=4338；license=Proprietary；variance=24.98 |
| 8 | Gemini 3.8 Flash (High) | google | 1518.3 | votes=3572；license=Proprietary；variance=31.27 |
| 9 | Claude Fable 5 (High) | anthropic | 1516.3 | votes=2588；license=Proprietary；variance=38.68 |
| 10 | Claude Opus 4.6 | anthropic | 1516.1 | votes=4942；license=Proprietary；variance=22.32 |
| 11 | MiMo-V2.6-Pro | xiaomi | 1514.7 | votes=224；license=MIT；variance=389.89 |
| 12 | Claude Opus 4.7 (High) | anthropic | 1508.3 | votes=3567；license=Proprietary；variance=29.69 |
| 13 | Kimi K3 (Max) | moonshot | 1507.2 | votes=2109；license=Kimi K3 license；variance=47.18 |
| 14 | Claude Sonnet 5.5 (xHigh) | anthropic | 1504.0 | votes=690；license=Proprietary；variance=136.10 |
| 15 | GLM-5.3 (Max) | zai | 1503.7 | votes=1611；license=MIT；variance=59.35 |
| 16 | Gemini 3.7 Flash (High) | google | 1500.7 | votes=2018；license=Proprietary；variance=49.26 |
| 17 | Qwen3.8-Max | alibaba | 1498.2 | votes=2064；license=Proprietary；variance=47.27 |
| 18 | GPT-5.4 (High) | openai | 1496.7 | votes=3484；license=Proprietary；variance=29.66 |
| 19 | Claude Opus 4.7 | anthropic | 1494.9 | votes=3753；license=Proprietary；variance=28.09 |
| 20 | GPT-6.1 Sol (Max) | openai | 1494.9 | votes=688；license=Proprietary；variance=127.93 |
| 21 | Claude Opus 4.8 (High) | anthropic | 1494.6 | votes=3380；license=Proprietary；variance=30.14 |
| 22 | GPT-5.5 (High) | openai | 1494.5 | votes=3889；license=Proprietary；variance=27.07 |
| 23 | Gemini 3.5 Flash (Medium) | google | 1494.5 | votes=2603；license=Proprietary；variance=38.53 |
| 24 | Muse Wonder (Max) | meta | 1493.9 | votes=661；license=Proprietary；variance=136.93 |
| 25 | Muse Spark 1.3 (Max) | meta | 1493.1 | votes=1465；license=Proprietary；variance=65.05 |
| 26 | MiMo-V2.5-Pro | xiaomi | 1492.7 | votes=4091；license=MIT；variance=25.58 |
| 27 | GPT-5.6 Sol (xHigh) | openai | 1492.3 | votes=2394；license=Proprietary；variance=42.21 |
| 28 | Gemini 3.5 Flash (High) | google | 1491.1 | votes=2787；license=Proprietary；variance=36.03 |
| 29 | ERNIE 5.1 | baidu | 1491.1 | votes=1993；license=Proprietary；variance=48.73 |
| 30 | GLM-5.3-Flash | zai | 1491.1 | votes=2794；license=MIT；variance=37.42 |
| … | *（本榜共 401 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·主榜·行业·医疗健康

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=industry_medicine_and_healthcare, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 390 个模型，本表取 rank 最小的 390 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.1 (Max) | anthropic | 1530.8 | votes=1503；license=Proprietary；variance=67.44 |
| 2 | Gemini 4 Argon (High) | google | 1530.0 | votes=1322；license=Proprietary；variance=77.70 |
| 3 | Claude Opus 5 (Max) | anthropic | 1526.3 | votes=2690；license=Proprietary；variance=39.23 |
| 4 | Gemini 4 Carbon (High) | google | 1518.7 | votes=269；license=Proprietary；variance=358.70 |
| 5 | Qwen3.8-Max | alibaba | 1513.6 | votes=2357；license=Proprietary；variance=44.33 |
| 6 | Claude Opus 5 (High) | anthropic | 1509.4 | votes=5469；license=Proprietary；variance=21.43 |
| 7 | Claude Opus 5.5 (High) | anthropic | 1508.1 | votes=1018；license=Proprietary；variance=103.69 |
| 8 | Gemini 3.8 Flash (High) | google | 1506.4 | votes=4266；license=Proprietary；variance=27.74 |
| 9 | Muse Wonder (Max) | meta | 1505.9 | votes=813；license=Proprietary；variance=116.62 |
| 10 | Claude Opus 4.6 (High) | anthropic | 1504.2 | votes=6307；license=Proprietary；variance=17.97 |
| 11 | Gemini 3.7 Flash (High) | google | 1498.9 | votes=2398；license=Proprietary；variance=43.83 |
| 12 | Qwen3.5-Max-Preview | alibaba | 1497.6 | votes=1640；license=Proprietary；variance=57.41 |
| 13 | Claude Opus 4.6 | anthropic | 1497.4 | votes=6612；license=Proprietary；variance=17.30 |
| 14 | Claude Opus 4.7 (High) | anthropic | 1496.1 | votes=4865；license=Proprietary；variance=22.48 |
| 15 | Muse Spark 1.3 (Max) | meta | 1495.0 | votes=1744；license=Proprietary；variance=58.20 |
| 16 | Gemini 3 Pro | google | 1492.3 | votes=2643；license=Proprietary；variance=35.94 |
| 17 | MiMo-V2.6-Pro | xiaomi | 1491.8 | votes=253；license=MIT；variance=359.81 |
| 18 | Claude Opus 4.7 | anthropic | 1490.3 | votes=4919；license=Proprietary；variance=22.48 |
| 19 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1489.0 | votes=907；license=MIT；variance=106.75 |
| 20 | Kimi K3 (Max) | moonshot | 1488.3 | votes=2702；license=Kimi K3 license；variance=37.44 |
| 21 | Muse Spark 1.2 (xHigh) | meta | 1487.7 | votes=995；license=Proprietary；variance=100.95 |
| 22 | ERNIE 5.1 | baidu | 1487.3 | votes=2863；license=Proprietary；variance=35.49 |
| 23 | Gemini 3.1 Pro Preview | google | 1486.2 | votes=9858；license=Proprietary；variance=12.83 |
| 24 | Gemini 3.5 Flash (High) | google | 1484.5 | votes=3481；license=Proprietary；variance=29.68 |
| 25 | Gemini 3.5 Flash (Medium) | google | 1482.9 | votes=3379；license=Proprietary；variance=30.65 |
| 26 | GLM-5.3 (Max) | zai | 1481.2 | votes=2283；license=MIT；variance=45.21 |
| 27 | Claude Fable 5 (High) | anthropic | 1480.8 | votes=3229；license=Proprietary；variance=32.41 |
| 28 | Muse Spark 1.1 | meta | 1480.3 | votes=3335；license=Proprietary；variance=30.89 |
| 29 | Qwen3.7-Max-Preview | alibaba | 1478.8 | votes=321；license=Proprietary；variance=297.95 |
| 30 | GLM-5.3-Flash | zai | 1478.5 | votes=3336；license=MIT；variance=32.09 |
| … | *（本榜共 390 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·主榜·行业·软件与 IT 服务

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=industry_software_and_it_services, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 421 个模型，本表取 rank 最小的 421 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1552.6 | votes=1585；license=Proprietary；variance=60.73 |
| 2 | Gemini 4 Argon (High) | google | 1543.0 | votes=6887；license=Proprietary；variance=16.73 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1532.8 | votes=5148；license=Proprietary；variance=21.49 |
| 4 | MiMo-V2.6-Pro | xiaomi | 1527.3 | votes=1623；license=MIT；variance=55.41 |
| 5 | Claude Opus 4.6 | anthropic | 1526.6 | votes=34652；license=Proprietary；variance=5.17 |
| 6 | Claude Opus 5 (Max) | anthropic | 1526.2 | votes=12852；license=Proprietary；variance=10.50 |
| 7 | Claude Opus 5 (High) | anthropic | 1526.1 | votes=27084；license=Proprietary；variance=7.14 |
| 8 | Claude Opus 4.6 (High) | anthropic | 1525.4 | votes=31916；license=Proprietary；variance=5.42 |
| 9 | Claude Fable 5.1 (Max) | anthropic | 1524.4 | votes=6547；license=Proprietary；variance=16.86 |
| 10 | Muse Wonder (Max) | meta | 1520.6 | votes=4308；license=Proprietary；variance=24.36 |
| 11 | Claude Opus 4.7 (High) | anthropic | 1516.0 | votes=25857；license=Proprietary；variance=6.86 |
| 12 | Claude Fable 5 (High) | anthropic | 1511.8 | votes=16827；license=Proprietary；variance=8.12 |
| 13 | Gemini 3.8 Flash (High) | google | 1509.4 | votes=22508；license=Proprietary；variance=8.10 |
| 14 | Muse Spark 1.3 (Max) | meta | 1508.7 | votes=9648；license=Proprietary；variance=12.59 |
| 15 | Claude Opus 4.7 | anthropic | 1506.7 | votes=26172；license=Proprietary；variance=6.87 |
| 16 | Muse Spark 1.2 (xHigh) | meta | 1506.6 | votes=5506；license=Proprietary；variance=19.83 |
| 17 | GLM-5.3-Flash | zai | 1500.4 | votes=18670；license=MIT；variance=8.89 |
| 18 | Qwen3.8-Max | alibaba | 1500.4 | votes=14030；license=Proprietary；variance=9.53 |
| 19 | Gemini 3.7 Flash (High) | google | 1499.7 | votes=12676；license=Proprietary；variance=10.45 |
| 20 | Muse Spark 1.1 | meta | 1498.3 | votes=17580；license=Proprietary；variance=8.06 |
| 21 | Claude Sonnet 5.5 (xHigh) | anthropic | 1496.6 | votes=4748；license=Proprietary；variance=22.81 |
| 22 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1496.3 | votes=5309；license=MIT；variance=18.99 |
| 23 | Kimi K3 (Max) | moonshot | 1496.2 | votes=15303；license=Kimi K3 license；variance=8.57 |
| 24 | GLM-5.3 (Max) | zai | 1495.7 | votes=11161；license=MIT；variance=11.15 |
| 25 | Qwen3.7-Max-Preview | alibaba | 1495.1 | votes=1603；license=Proprietary；variance=60.30 |
| 26 | MiMo-V2.5-Pro | xiaomi | 1494.8 | votes=29989；license=MIT；variance=5.85 |
| 27 | Gemini 3.5 Flash (High) | google | 1494.0 | votes=19015；license=Proprietary；variance=7.39 |
| 28 | MiMo-V2.6-Flash | xiaomi | 1493.1 | votes=8161；license=MIT；variance=14.41 |
| 29 | Gemini 3.6 Flash (High) | google | 1493.0 | votes=14236；license=Proprietary；variance=9.32 |
| 30 | GPT-5.5 (High) | openai | 1492.5 | votes=27028；license=Proprietary；variance=6.49 |
| … | *（本榜共 421 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文本·主榜·行业·写作/文学/语言

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text, category=industry_writing_and_literature_and_language, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 420 个模型，本表取 rank 最小的 420 个｜本次抓取未返回该 config，沿用上次快照

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1542.3 | votes=1263；license=Proprietary；variance=82.82 |
| 2 | Gemini 4 Argon (High) | google | 1534.3 | votes=5991；license=Proprietary；variance=21.12 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1529.0 | votes=4667；license=Proprietary；variance=26.30 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1514.6 | votes=5875；license=Proprietary；variance=20.31 |
| 5 | Claude Fable 5 (High) | anthropic | 1502.1 | votes=12836；license=Proprietary；variance=10.60 |
| 6 | Claude Opus 4.6 (High) | anthropic | 1501.9 | votes=21993；license=Proprietary；variance=7.12 |
| 7 | Claude Opus 5 (Max) | anthropic | 1498.4 | votes=10407；license=Proprietary；variance=12.99 |
| 8 | Gemini 3.8 Flash (High) | google | 1496.8 | votes=17870；license=Proprietary；variance=9.77 |
| 9 | Muse Wonder (Max) | meta | 1496.5 | votes=3628；license=Proprietary；variance=30.86 |
| 10 | Claude Opus 5 (High) | anthropic | 1493.6 | votes=21171；license=Proprietary；variance=8.80 |
| 11 | Claude Opus 4.7 (High) | anthropic | 1492.7 | votes=16342；license=Proprietary；variance=9.50 |
| 12 | Claude Opus 4.6 | anthropic | 1491.8 | votes=22367；license=Proprietary；variance=6.87 |
| 13 | Gemini 3.7 Flash (High) | google | 1488.7 | votes=9381；license=Proprietary；variance=14.01 |
| 14 | Gemini 3.1 Pro Preview | google | 1481.3 | votes=34033；license=Proprietary；variance=5.52 |
| 15 | Claude Opus 4.7 | anthropic | 1479.0 | votes=16731；license=Proprietary；variance=9.34 |
| 16 | Gemini 3.5 Flash (High) | google | 1478.8 | votes=12408；license=Proprietary；variance=10.44 |
| 17 | Qwen3.8-Max | alibaba | 1478.7 | votes=9747；license=Proprietary；variance=13.05 |
| 18 | Gemini 3 Pro | google | 1477.7 | votes=9497；license=Proprietary；variance=12.34 |
| 19 | Muse Spark 1.3 (Max) | meta | 1475.0 | votes=7496；license=Proprietary；variance=16.43 |
| 20 | Gemini 3.5 Flash (Medium) | google | 1472.9 | votes=12560；license=Proprietary；variance=10.77 |
| 21 | Claude Sonnet 5.5 (xHigh) | anthropic | 1470.5 | votes=4074；license=Proprietary；variance=28.36 |
| 22 | Gemini 3.6 Flash (High) | google | 1469.9 | votes=9618；license=Proprietary；variance=13.11 |
| 23 | MiMo-V2.6-Pro | xiaomi | 1469.9 | votes=1017；license=MIT；variance=89.41 |
| 24 | GLM-5.3 (Max) | zai | 1469.5 | votes=9008；license=MIT；variance=14.00 |
| 25 | Kimi K3 (Max) | moonshot | 1467.3 | votes=11124；license=Kimi K3 license；variance=11.72 |
| 26 | Qwen3.5-Max-Preview | alibaba | 1467.0 | votes=5129；license=Proprietary；variance=19.51 |
| 27 | GPT-5.5 (High) | openai | 1465.4 | votes=17899；license=Proprietary；variance=8.71 |
| 28 | GPT-5.6 Sol (xHigh) | openai | 1463.9 | votes=12108；license=Proprietary；variance=11.39 |
| 29 | Qwen3.7-Max-Preview | alibaba | 1463.3 | votes=905；license=Proprietary；variance=104.05 |
| 30 | GPT-5.5 | openai | 1463.1 | votes=18256；license=Proprietary；variance=8.70 |
| … | *（本榜共 420 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

## 二、多模态理解与图像/视频生成（LMArena + 视觉榜）

### LMArena 视觉理解·综合

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 167 个模型，本表取 rank 最小的 167 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5 (High) | anthropic | 1325.6 | votes=15536；license=Proprietary；variance=12.30 |
| 2 | Claude Opus 5.5 (High) | anthropic | 1323.8 | votes=4789；license=Proprietary；variance=25.16 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1321.6 | votes=6296；license=Proprietary；variance=19.21 |
| 4 | Claude Opus 4.7 | anthropic | 1318.7 | votes=23777；license=Proprietary；variance=11.12 |
| 5 | Claude Opus 5 (High) | anthropic | 1317.5 | votes=19345；license=Proprietary；variance=10.87 |
| 6 | Gemini 3.8 Flash (High) | google | 1316.8 | votes=7624；license=Proprietary；variance=17.33 |
| 7 | Claude Opus 4.6 (High) | anthropic | 1315.6 | votes=22116；license=Proprietary；variance=10.44 |
| 8 | Claude Opus 4.7 (High) | anthropic | 1313.9 | votes=22609；license=Proprietary；variance=11.02 |
| 9 | Gemini 3.7 Flash (High) | google | 1313.1 | votes=6840；license=Proprietary；variance=18.77 |
| 10 | Claude Opus 4.6 | anthropic | 1312.2 | votes=26627；license=Proprietary；variance=10.01 |
| 11 | Qwen3.8-Max | alibaba | 1312.0 | votes=9842；license=Proprietary；variance=14.41 |
| 12 | Muse Spark 1.3 (Max) | meta | 1309.6 | votes=7683；license=Proprietary；variance=17.01 |
| 13 | Gemini 3.5 Flash (High) | google | 1307.5 | votes=15325；license=Proprietary；variance=11.34 |
| 14 | Muse Spark | meta | 1306.0 | votes=5843；license=Proprietary；variance=21.26 |
| 15 | Gemini 3.5 Flash (Medium) | google | 1305.5 | votes=15418；license=Proprietary；variance=11.36 |
| 16 | Muse Spark 1.2 (xHigh) | meta | 1304.9 | votes=1930；license=Proprietary；variance=53.75 |
| 17 | Gemini 3 Pro | google | 1304.9 | votes=13547；license=Proprietary；variance=14.10 |
| 18 | Muse Spark 1.3 (xHigh) | meta | 1300.8 | votes=7522；license=Proprietary；variance=17.51 |
| 19 | GPT-5.4 (High) | openai | 1300.8 | votes=32045；license=Proprietary；variance=8.10 |
| 20 | Gemini 3.6 Flash (High) | google | 1296.7 | votes=10352；license=Proprietary；variance=14.72 |
| 21 | Gemini 3.1 Pro Preview | google | 1296.0 | votes=48242；license=Proprietary；variance=6.52 |
| 22 | GPT-5.5 | openai | 1295.8 | votes=30058；license=Proprietary；variance=8.24 |
| 23 | Claude Opus 4.8 (High) | anthropic | 1294.7 | votes=18178；license=Proprietary；variance=10.72 |
| 24 | GLM-5.3-Flash | zai | 1294.7 | votes=31530；license=MIT；variance=7.92 |
| 25 | GPT-5.5 (High) | openai | 1294.5 | votes=28348；license=Proprietary；variance=8.45 |
| 26 | Muse Spark 1.1 | meta | 1291.7 | votes=13413；license=Proprietary；variance=11.98 |
| 27 | GPT-5.4 | openai | 1291.7 | votes=22608；license=Proprietary；variance=10.71 |
| 28 | Claude Opus 4.8 | anthropic | 1288.6 | votes=18692；license=Proprietary；variance=10.84 |
| 29 | Grok 4.5 | xai | 1288.0 | votes=13991；license=Proprietary；variance=12.13 |
| 30 | GPT-6.1 Sol (Max) | openai | 1285.9 | votes=3987；license=Proprietary；variance=28.47 |
| … | *（本榜共 167 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 视觉理解·英文

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision, category=english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 167 个模型，本表取 rank 最小的 167 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5 (High) | anthropic | 1325.3 | votes=6099；license=Proprietary；variance=23.47 |
| 2 | Claude Opus 4.6 (High) | anthropic | 1324.2 | votes=9173；license=Proprietary；variance=19.52 |
| 3 | Claude Opus 4.7 | anthropic | 1322.1 | votes=9986；license=Proprietary；variance=19.02 |
| 4 | Claude Opus 5.5 (High) | anthropic | 1321.4 | votes=1519；license=Proprietary；variance=71.31 |
| 5 | Claude Opus 4.7 (High) | anthropic | 1319.8 | votes=9653；license=Proprietary；variance=19.33 |
| 6 | Claude Opus 4.6 | anthropic | 1318.1 | votes=11247；license=Proprietary；variance=17.95 |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1316.2 | votes=2185；license=Proprietary；variance=48.09 |
| 8 | Gemini 3.8 Flash (High) | google | 1315.5 | votes=2485；license=Proprietary；variance=45.61 |
| 9 | Claude Opus 5 (High) | anthropic | 1310.4 | votes=6727；license=Proprietary；variance=21.50 |
| 10 | Qwen3.8-Max | alibaba | 1310.1 | votes=3247；license=Proprietary；variance=33.97 |
| 11 | Gemini 3.7 Flash (High) | google | 1308.5 | votes=2324；license=Proprietary；variance=47.55 |
| 12 | Muse Spark | meta | 1304.6 | votes=2417；license=Proprietary；variance=45.00 |
| 13 | Gemini 3.5 Flash (High) | google | 1304.6 | votes=5454；license=Proprietary；variance=23.86 |
| 14 | Muse Spark 1.3 (Max) | meta | 1299.6 | votes=2606；license=Proprietary；variance=42.93 |
| 15 | GLM-5.3-Flash | zai | 1298.9 | votes=9498；license=MIT；variance=16.76 |
| 16 | GPT-5.4 (High) | openai | 1298.8 | votes=12546；license=Proprietary；variance=15.71 |
| 17 | Claude Sonnet 4.6 | anthropic | 1297.7 | votes=11465；license=Proprietary；variance=17.73 |
| 18 | Gemini 3.5 Flash (Medium) | google | 1297.6 | votes=5425；license=Proprietary；variance=24.01 |
| 19 | Claude Opus 4.8 | anthropic | 1294.1 | votes=7262；license=Proprietary；variance=21.40 |
| 20 | Dola Seed 2.0 Pro | bytedance | 1293.7 | votes=4032；license=Proprietary；variance=29.41 |
| 21 | GPT-5.5 (High) | openai | 1293.5 | votes=11173；license=Proprietary；variance=16.42 |
| 22 | Muse Spark 1.2 (xHigh) | meta | 1292.3 | votes=687；license=Proprietary；variance=143.03 |
| 23 | Gemini 3 Pro | google | 1292.2 | votes=4686；license=Proprietary；variance=27.92 |
| 24 | GPT-5.5 | openai | 1291.8 | votes=11778；license=Proprietary；variance=16.12 |
| 25 | Muse Spark 1.3 (xHigh) | meta | 1291.5 | votes=2477；license=Proprietary；variance=45.54 |
| 26 | Muse Spark 1.1 | meta | 1291.4 | votes=4472；license=Proprietary；variance=26.89 |
| 27 | Claude Opus 4.8 (High) | anthropic | 1290.6 | votes=7156；license=Proprietary；variance=21.28 |
| 28 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1290.4 | votes=1320；license=MIT；variance=77.12 |
| 29 | GPT-5.4 | openai | 1290.3 | votes=9504；license=Proprietary；variance=19.80 |
| 30 | Gemini 3.6 Flash (High) | google | 1287.8 | votes=3535；license=Proprietary；variance=32.36 |
| … | *（本榜共 167 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 视觉理解·中文

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision, category=chinese, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 135 个模型，本表取 rank 最小的 135 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 3.8 Flash (High) | google | 1411.2 | votes=364；license=Proprietary；variance=263.98 |
| 2 | Claude Opus 5 (High) | anthropic | 1401.9 | votes=1148；license=Proprietary；variance=97.45 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1397.3 | votes=352；license=Proprietary；variance=271.22 |
| 4 | Gemini 3.7 Flash (High) | google | 1388.4 | votes=394；license=Proprietary；variance=241.03 |
| 5 | Claude Sonnet 5.5 (xHigh) | anthropic | 1386.6 | votes=249；license=Proprietary；variance=368.62 |
| 6 | Claude Opus 5.5 (High) | anthropic | 1380.0 | votes=229；license=Proprietary；variance=403.23 |
| 7 | Claude Fable 5 (High) | anthropic | 1379.8 | votes=826；license=Proprietary；variance=129.05 |
| 8 | Gemini 3.5 Flash (Medium) | google | 1376.0 | votes=901；license=Proprietary；variance=114.86 |
| 9 | Gemini 3.5 Flash (High) | google | 1373.0 | votes=947；license=Proprietary；variance=115.40 |
| 10 | Claude Opus 4.7 | anthropic | 1372.4 | votes=1529；license=Proprietary；variance=77.85 |
| 11 | Claude Opus 4.6 | anthropic | 1369.9 | votes=1657；license=Proprietary；variance=75.56 |
| 12 | Gemini 3 Pro | google | 1369.5 | votes=1681；license=Proprietary；variance=73.04 |
| 13 | Muse Spark 1.3 (Max) | meta | 1366.3 | votes=397；license=Proprietary；variance=234.52 |
| 14 | Claude Opus 4.6 (High) | anthropic | 1364.7 | votes=1472；license=Proprietary；variance=81.10 |
| 15 | Gemini 3.1 Pro Preview | google | 1361.6 | votes=3232；license=Proprietary；variance=43.92 |
| 16 | Muse Spark 1.3 (xHigh) | meta | 1361.4 | votes=391；license=Proprietary；variance=246.11 |
| 17 | GPT-5.5 | openai | 1358.6 | votes=1860；license=Proprietary；variance=67.66 |
| 18 | GLM-5.3-Flash | zai | 1358.5 | votes=1412；license=MIT；variance=81.96 |
| 19 | Claude Opus 4.7 (High) | anthropic | 1355.1 | votes=1381；license=Proprietary；variance=84.46 |
| 20 | GPT-5.5 (High) | openai | 1354.7 | votes=1690；license=Proprietary；variance=70.72 |
| 21 | Gemini 3.6 Flash (High) | google | 1354.4 | votes=613；license=Proprietary；variance=158.30 |
| 22 | GPT-5.4 (High) | openai | 1354.1 | votes=1914；license=Proprietary；variance=65.05 |
| 23 | Qwen3.8-Max | alibaba | 1352.6 | votes=537；license=Proprietary；variance=176.45 |
| 24 | Muse Spark 1.1 | meta | 1348.5 | votes=805；license=Proprietary；variance=125.00 |
| 25 | Kimi K2.6 | moonshot | 1347.2 | votes=1019；license=Modified MIT；variance=107.54 |
| 26 | Muse Spark | meta | 1346.3 | votes=492；license=Proprietary；variance=203.73 |
| 27 | MiMo-V2.6-Flash | xiaomi | 1346.2 | votes=320；license=MIT；variance=303.07 |
| 28 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1345.4 | votes=221；license=MIT；variance=401.88 |
| 29 | Claude Opus 4.8 | anthropic | 1343.7 | votes=1113；license=Proprietary；variance=100.34 |
| 30 | Claude Opus 4.8 (High) | anthropic | 1342.5 | votes=1019；license=Proprietary；variance=105.66 |
| … | *（本榜共 135 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 视觉理解·OCR

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision, category=ocr, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 123 个模型，本表取 rank 最小的 123 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5 (High) | anthropic | 1337.1 | votes=11086；license=Proprietary；variance=13.12 |
| 2 | Claude Opus 5.5 (High) | anthropic | 1332.4 | votes=3329；license=Proprietary；variance=32.71 |
| 3 | Gemini 3.8 Flash (High) | google | 1331.9 | votes=5191；license=Proprietary；variance=21.55 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1328.9 | votes=4314；license=Proprietary；variance=23.86 |
| 5 | Claude Opus 4.7 | anthropic | 1328.1 | votes=17187；license=Proprietary；variance=11.35 |
| 6 | Claude Opus 4.6 | anthropic | 1326.3 | votes=19264；license=Proprietary；variance=10.19 |
| 7 | Claude Opus 4.6 (High) | anthropic | 1325.6 | votes=15793；license=Proprietary；variance=11.06 |
| 8 | Claude Opus 5 (High) | anthropic | 1325.4 | votes=13358；license=Proprietary；variance=11.73 |
| 9 | Qwen3.8-Max | alibaba | 1321.8 | votes=6820；license=Proprietary；variance=16.57 |
| 10 | Gemini 3.7 Flash (High) | google | 1321.4 | votes=4693；license=Proprietary；variance=23.13 |
| 11 | Claude Opus 4.7 (High) | anthropic | 1321.0 | votes=16288；license=Proprietary；variance=11.28 |
| 12 | Muse Spark 1.3 (Max) | meta | 1320.0 | votes=5301；license=Proprietary；variance=20.98 |
| 13 | Gemini 3.5 Flash (Medium) | google | 1315.3 | votes=10635；license=Proprietary；variance=12.36 |
| 14 | Muse Spark 1.2 (xHigh) | meta | 1312.1 | votes=1330；license=Proprietary；variance=75.06 |
| 15 | Gemini 3.5 Flash (High) | google | 1310.8 | votes=10614；license=Proprietary；variance=12.25 |
| 16 | GPT-5.4 (High) | openai | 1310.5 | votes=22696；license=Proprietary；variance=7.97 |
| 17 | Gemini 3 Pro | google | 1309.7 | votes=8264；license=Proprietary；variance=17.99 |
| 18 | Gemini 3.6 Flash (High) | google | 1309.5 | votes=7034；license=Proprietary；variance=16.70 |
| 19 | Muse Spark 1.3 (xHigh) | meta | 1307.8 | votes=5101；license=Proprietary；variance=21.76 |
| 20 | Muse Spark | meta | 1307.0 | votes=4205；license=Proprietary；variance=25.69 |
| 21 | GPT-5.5 (High) | openai | 1305.1 | votes=19807；license=Proprietary；variance=8.47 |
| 22 | Gemini 3.1 Pro Preview | google | 1303.9 | votes=33584；license=Proprietary；variance=6.17 |
| 23 | GPT-5.5 | openai | 1303.6 | votes=21217；license=Proprietary；variance=8.27 |
| 24 | GLM-5.3-Flash | zai | 1303.4 | votes=21334；license=MIT；variance=7.71 |
| 25 | Claude Opus 4.8 (High) | anthropic | 1303.2 | votes=12929；license=Proprietary；variance=11.48 |
| 26 | Muse Spark 1.1 | meta | 1300.4 | votes=9160；license=Proprietary；variance=13.40 |
| 27 | GPT-5.4 | openai | 1298.9 | votes=16295；license=Proprietary；variance=11.26 |
| 28 | Claude Opus 4.8 | anthropic | 1298.5 | votes=13192；license=Proprietary；variance=11.56 |
| 29 | Claude Sonnet 5.5 (xHigh) | anthropic | 1295.9 | votes=2986；license=Proprietary；variance=34.57 |
| 30 | Claude Sonnet 4.6 | anthropic | 1295.3 | votes=19715；license=Proprietary；variance=9.79 |
| … | *（本榜共 123 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 视觉理解·图表理解

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision, category=diagram, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 123 个模型，本表取 rank 最小的 123 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5.5 (High) | anthropic | 1353.9 | votes=1167；license=Proprietary；variance=89.74 |
| 2 | Claude Fable 5 (High) | anthropic | 1353.9 | votes=4147；license=Proprietary；variance=26.48 |
| 3 | Gemini 3.8 Flash (High) | google | 1352.9 | votes=1936；license=Proprietary；variance=54.76 |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1346.3 | votes=1475；license=Proprietary；variance=67.39 |
| 5 | Claude Opus 5 (High) | anthropic | 1345.3 | votes=4913；license=Proprietary；variance=23.12 |
| 6 | Claude Opus 4.6 | anthropic | 1339.1 | votes=7184；license=Proprietary；variance=19.79 |
| 7 | Claude Opus 4.7 (High) | anthropic | 1336.8 | votes=6206；license=Proprietary；variance=21.57 |
| 8 | Muse Spark 1.3 (Max) | meta | 1335.9 | votes=1872；license=Proprietary；variance=54.57 |
| 9 | Claude Opus 4.7 | anthropic | 1335.4 | votes=6544；license=Proprietary；variance=20.96 |
| 10 | Claude Opus 4.6 (High) | anthropic | 1331.5 | votes=5944；license=Proprietary；variance=21.76 |
| 11 | Gemini 3.7 Flash (High) | google | 1328.6 | votes=1704；license=Proprietary；variance=60.22 |
| 12 | GPT-5.4 (High) | openai | 1324.9 | votes=8574；license=Proprietary；variance=16.11 |
| 13 | GPT-5.5 | openai | 1322.5 | votes=8108；license=Proprietary；variance=16.47 |
| 14 | Gemini 3.5 Flash (Medium) | google | 1321.6 | votes=3930；license=Proprietary；variance=27.18 |
| 15 | Qwen3.8-Max | alibaba | 1321.3 | votes=2465；license=Proprietary；variance=39.39 |
| 16 | Gemini 3.5 Flash (High) | google | 1321.1 | votes=3970；license=Proprietary；variance=27.05 |
| 17 | GLM-5.3-Flash | zai | 1320.7 | votes=7651；license=MIT；variance=16.29 |
| 18 | GPT-5.5 (High) | openai | 1317.8 | votes=7568；license=Proprietary；variance=17.24 |
| 19 | Claude Sonnet 5.5 (xHigh) | anthropic | 1316.3 | votes=1022；license=Proprietary；variance=96.35 |
| 20 | Gemini 3.6 Flash (High) | google | 1315.5 | votes=2630；license=Proprietary；variance=38.41 |
| 21 | GPT-5.4 | openai | 1315.5 | votes=6164；license=Proprietary；variance=21.71 |
| 22 | Muse Spark 1.3 (xHigh) | meta | 1315.4 | votes=1843；license=Proprietary；variance=55.89 |
| 23 | Muse Spark 1.2 (xHigh) | meta | 1314.2 | votes=535；license=Proprietary；variance=179.57 |
| 24 | Claude Opus 4.8 (High) | anthropic | 1313.4 | votes=4842；license=Proprietary；variance=23.68 |
| 25 | GPT-6.1 Sol (Max) | openai | 1311.7 | votes=954；license=Proprietary；variance=103.87 |
| 26 | Gemini 3.1 Pro Preview | google | 1311.0 | votes=12664；license=Proprietary；variance=12.00 |
| 27 | Muse Spark | meta | 1309.2 | votes=1590；license=Proprietary；variance=60.37 |
| 28 | GPT-5.6 Sol (xHigh) | openai | 1305.5 | votes=3094；license=Proprietary；variance=33.26 |
| 29 | Muse Spark 1.1 | meta | 1305.4 | votes=3490；license=Proprietary；variance=29.33 |
| 30 | Claude Sonnet 4.6 | anthropic | 1304.8 | votes=7578；license=Proprietary；variance=18.63 |
| … | *（本榜共 123 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 视觉理解·作业题

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision, category=homework, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 118 个模型，本表取 rank 最小的 118 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5 (High) | anthropic | 1361.8 | votes=1876；license=Proprietary；variance=53.02 |
| 2 | Claude Opus 5.5 (High) | anthropic | 1356.9 | votes=689；license=Proprietary；variance=142.67 |
| 3 | GPT-6.1 Sol (Max) | openai | 1352.9 | votes=623；license=Proprietary；variance=152.17 |
| 4 | Gemini 3.8 Flash (High) | google | 1350.9 | votes=1141；license=Proprietary；variance=83.92 |
| 5 | Claude Fable 5.1 (Max) | anthropic | 1338.8 | votes=961；license=Proprietary；variance=95.63 |
| 6 | Claude Opus 4.7 (High) | anthropic | 1337.3 | votes=3074；license=Proprietary；variance=34.73 |
| 7 | Claude Opus 4.6 (High) | anthropic | 1336.5 | votes=2826；license=Proprietary；variance=36.69 |
| 8 | GPT-5.4 (High) | openai | 1336.0 | votes=4223；license=Proprietary；variance=26.12 |
| 9 | Claude Opus 4.8 (High) | anthropic | 1335.7 | votes=2078；license=Proprietary；variance=47.43 |
| 10 | Claude Opus 5 (High) | anthropic | 1335.5 | votes=2161；license=Proprietary；variance=45.94 |
| 11 | Qwen3.8-Max | alibaba | 1335.1 | votes=892；license=Proprietary；variance=100.37 |
| 12 | Claude Opus 4.7 | anthropic | 1334.7 | votes=3258；license=Proprietary；variance=33.18 |
| 13 | GPT-6 Astra (Max) | openai | 1332.0 | votes=782；license=Proprietary；variance=117.29 |
| 14 | GPT-5.5 (High) | openai | 1331.1 | votes=3759；license=Proprietary；variance=28.40 |
| 15 | Claude Opus 4.8 | anthropic | 1328.5 | votes=2227；license=Proprietary；variance=43.86 |
| 16 | Gemini 3.5 Flash (Medium) | google | 1327.6 | votes=1783；license=Proprietary；variance=54.01 |
| 17 | GPT-5.5 | openai | 1326.3 | votes=3818；license=Proprietary；variance=28.27 |
| 18 | Claude Opus 4.6 | anthropic | 1326.3 | votes=3668；license=Proprietary；variance=30.49 |
| 19 | Gemini 3.7 Flash (High) | google | 1324.7 | votes=921；license=Proprietary；variance=100.15 |
| 20 | GLM-5.3-Flash | zai | 1322.9 | votes=4511；license=MIT；variance=24.23 |
| 21 | Gemini 3.5 Flash (High) | google | 1322.7 | votes=1873；license=Proprietary；variance=51.60 |
| 22 | Claude Sonnet 5.5 (xHigh) | anthropic | 1322.3 | votes=657；license=Proprietary；variance=140.57 |
| 23 | Gemini 3.6 Flash (High) | google | 1317.4 | votes=1193；license=Proprietary；variance=76.57 |
| 24 | Gemini 3.1 Pro Preview | google | 1316.7 | votes=6460；license=Proprietary；variance=17.69 |
| 25 | Gemini 3 Pro | google | 1314.4 | votes=1763；license=Proprietary；variance=53.54 |
| 26 | Gemini 3 Flash | google | 1313.0 | votes=5185；license=Proprietary；variance=20.00 |
| 27 | Claude Sonnet 4.6 | anthropic | 1311.2 | votes=3677；license=Proprietary；variance=29.59 |
| 28 | Kimi K2.6 | moonshot | 1310.2 | votes=2250；license=Modified MIT；variance=43.91 |
| 29 | Claude Sonnet 5 (High) | anthropic | 1310.0 | votes=1631；license=Proprietary；variance=59.36 |
| 30 | Gemma 4 31B | google | 1309.7 | votes=6717；license=Apache 2.0；variance=18.85 |
| … | *（本榜共 118 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 视觉理解·实体识别

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision, category=entity_recognition, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 52 个模型，本表取 rank 最小的 52 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 3 Pro | google | 1346.4 | votes=248；license=Proprietary；variance=338.23 |
| 2 | Gemini 3 Flash | google | 1337.3 | votes=366；license=Proprietary；variance=230.88 |
| 3 | Gemini 3.1 Pro Preview | google | 1329.0 | votes=395；license=Proprietary；variance=213.41 |
| 4 | Gemini 3 Flash (Minimal) | google | 1311.3 | votes=320；license=Proprietary；variance=238.62 |
| 5 | Gemini 3.1 Flash-Lite Preview | google | 1305.7 | votes=253；license=Proprietary；variance=295.11 |
| 6 | Grok 4 (0709) | xai | 1288.5 | votes=332；license=Proprietary；variance=316.81 |
| 7 | Kimi K2.5 (Thinking) | moonshot | 1287.1 | votes=274；license=Modified MIT；variance=268.01 |
| 8 | Gemini 2.5 Pro | google | 1283.6 | votes=915；license=Proprietary；variance=130.58 |
| 9 | Claude Opus 4.7 (High) | anthropic | 1281.3 | votes=151；license=Proprietary；variance=441.26 |
| 10 | GLM-5.3-Flash | zai | 1278.8 | votes=56；license=MIT；variance=1485.99 |
| 11 | Grok 4.20 Beta (Reasoning, 0309) | xai | 1278.2 | votes=172；license=Proprietary；variance=440.96 |
| 12 | Claude Opus 4.6 | anthropic | 1275.2 | votes=188；license=Proprietary；variance=386.90 |
| 13 | Claude Opus 4.6 (High) | anthropic | 1272.4 | votes=125；license=Proprietary；variance=566.36 |
| 14 | Qwen3.5-397B-A17B | alibaba | 1270.9 | votes=226；license=Apache 2.0；variance=347.65 |
| 15 | Grok 4.20 Multi-Agent Beta (0309) | xai | 1265.6 | votes=167；license=Proprietary；variance=478.28 |
| 16 | GPT-5 (High) | openai | 1261.5 | votes=429；license=Proprietary；variance=241.17 |
| 17 | Grok 4.1 Fast (Reasoning) | xai | 1254.6 | votes=116；license=Proprietary；variance=673.96 |
| 18 | Gemini 2.5 Flash | google | 1251.8 | votes=628；license=Proprietary；variance=149.83 |
| 19 | GPT-5.2 Chat (20260210) | openai | 1249.1 | votes=136；license=Proprietary；variance=619.67 |
| 20 | GPT-5.4 | openai | 1247.4 | votes=134；license=Proprietary；variance=572.40 |
| 21 | ChatGPT-4o Latest (20250326) | openai | 1245.2 | votes=296；license=Proprietary；variance=265.02 |
| 22 | Qwen3-VL-235B-A22B-Instruct | alibaba | 1243.6 | votes=151；license=Apache 2.0；variance=457.58 |
| 23 | GLM-5V-Turbo | zai | 1240.4 | votes=244；license=Proprietary；variance=356.29 |
| 24 | o3 (2025-04-16) | openai | 1232.9 | votes=492；license=Proprietary；variance=235.60 |
| 25 | GPT-5.2 (High) | openai | 1232.4 | votes=167；license=Proprietary；variance=446.47 |
| 26 | GPT-5.1 (High) | openai | 1231.9 | votes=112；license=Proprietary；variance=637.63 |
| 27 | GPT-5.5 (High) | openai | 1228.9 | votes=136；license=Proprietary；variance=564.75 |
| 28 | Gemma 4 31B | google | 1227.4 | votes=367；license=Apache 2.0；variance=211.16 |
| 29 | GPT-5.4 (High) | openai | 1226.2 | votes=163；license=Proprietary；variance=516.56 |
| 30 | GPT-5.5 | openai | 1226.2 | votes=128；license=Proprietary；variance=651.18 |
| … | *（本榜共 52 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 视觉理解·幽默

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision, category=humor, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 102 个模型，本表取 rank 最小的 102 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5 (High) | anthropic | 1348.0 | votes=629；license=Proprietary；variance=159.10 |
| 2 | Muse Spark | meta | 1344.9 | votes=236；license=Proprietary；variance=413.13 |
| 3 | Gemini 3 Pro | google | 1337.4 | votes=609；license=Proprietary；variance=158.61 |
| 4 | Gemini 3.8 Flash (High) | google | 1328.9 | votes=299；license=Proprietary；variance=324.63 |
| 5 | Claude Fable 5.1 (Max) | anthropic | 1326.3 | votes=262；license=Proprietary；variance=344.77 |
| 6 | Gemini 3.1 Pro Preview | google | 1322.9 | votes=1952；license=Proprietary；variance=50.88 |
| 7 | Gemini 3.5 Flash (Medium) | google | 1322.8 | votes=619；license=Proprietary；variance=161.84 |
| 8 | Gemini 3.5 Flash (High) | google | 1321.3 | votes=637；license=Proprietary；variance=153.31 |
| 9 | Claude Opus 4.6 | anthropic | 1314.6 | votes=1011；license=Proprietary；variance=98.84 |
| 10 | Claude Opus 4.6 (High) | anthropic | 1314.2 | votes=860；license=Proprietary；variance=115.70 |
| 11 | Claude Opus 4.7 (High) | anthropic | 1312.2 | votes=885；license=Proprietary；variance=113.65 |
| 12 | Claude Opus 4.7 | anthropic | 1309.5 | votes=912；license=Proprietary；variance=103.10 |
| 13 | Qwen3.8-Max | alibaba | 1309.2 | votes=441；license=Proprietary；variance=219.59 |
| 14 | Gemini 3.7 Flash (High) | google | 1300.0 | votes=283；license=Proprietary；variance=348.93 |
| 15 | Muse Spark 1.1 | meta | 1295.6 | votes=621；license=Proprietary；variance=154.88 |
| 16 | GPT-5.5 (High) | openai | 1294.3 | votes=1148；license=Proprietary；variance=83.76 |
| 17 | Claude Opus 5 (High) | anthropic | 1293.6 | votes=976；license=Proprietary；variance=99.70 |
| 18 | Gemini 3 Flash | google | 1291.9 | votes=1426；license=Proprietary；variance=66.68 |
| 19 | GLM-5.3-Flash | zai | 1290.7 | votes=1249；license=MIT；variance=81.26 |
| 20 | GPT-5.4 (High) | openai | 1287.5 | votes=1219；license=Proprietary；variance=81.62 |
| 21 | Gemini 3.6 Flash (High) | google | 1287.1 | votes=504；license=Proprietary；variance=194.23 |
| 22 | Kimi K2.5 (Thinking) | moonshot | 1284.3 | votes=1071；license=Modified MIT；variance=86.21 |
| 23 | Claude Opus 4.8 (High) | anthropic | 1283.1 | votes=755；license=Proprietary；variance=128.54 |
| 24 | Claude Opus 4.8 | anthropic | 1283.1 | votes=796；license=Proprietary；variance=125.58 |
| 25 | Kimi K2.6 | moonshot | 1280.2 | votes=582；license=Modified MIT；variance=158.92 |
| 26 | Grok 4.20 Beta (Reasoning, 0309) | xai | 1280.1 | votes=989；license=Proprietary；variance=99.95 |
| 27 | Grok 4.20 Multi-Agent Beta (0309) | xai | 1280.0 | votes=925；license=Proprietary；variance=105.69 |
| 28 | Gemma 4 31B | google | 1279.9 | votes=1707；license=Apache 2.0；variance=55.09 |
| 29 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1279.1 | votes=187；license=MIT；variance=484.59 |
| 30 | Gemini 3 Flash (Minimal) | google | 1278.8 | votes=1372；license=Proprietary；variance=70.11 |
| … | *（本榜共 102 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 视觉理解·图像描述

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision, category=captioning, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 34 个模型，本表取 rank 最小的 34 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 3.1 Pro Preview | google | 1343.2 | votes=136；license=Proprietary；variance=604.36 |
| 2 | Gemini 3 Pro | google | 1325.9 | votes=218；license=Proprietary；variance=327.64 |
| 3 | Gemini 2.5 Pro | google | 1303.7 | votes=793；license=Proprietary；variance=134.49 |
| 4 | Gemma 4 26B A4B | google | 1287.4 | votes=61；license=Apache 2.0；variance=1320.67 |
| 5 | Gemini 3 Flash | google | 1286.0 | votes=188；license=Proprietary；variance=395.09 |
| 6 | Qwen3-VL-235B-A22B-Instruct | alibaba | 1282.2 | votes=145；license=Apache 2.0；variance=524.75 |
| 7 | Gemini 2.5 Flash | google | 1275.7 | votes=578；license=Proprietary；variance=158.54 |
| 8 | GPT-5.2 (High) | openai | 1266.0 | votes=92；license=Proprietary；variance=915.42 |
| 9 | GLM-5V-Turbo | zai | 1258.1 | votes=51；license=Proprietary；variance=1408.75 |
| 10 | GPT-5.1 (High) | openai | 1252.3 | votes=101；license=Proprietary；variance=798.77 |
| 11 | Gemini 3.1 Flash-Lite Preview | google | 1251.1 | votes=72；license=Proprietary；variance=1085.18 |
| 12 | Kimi K2.5 (Thinking) | moonshot | 1250.2 | votes=119；license=Modified MIT；variance=637.76 |
| 13 | Grok 4 (0709) | xai | 1245.8 | votes=350；license=Proprietary；variance=301.24 |
| 14 | Gemini 3 Flash (Minimal) | google | 1243.1 | votes=170；license=Proprietary；variance=487.53 |
| 15 | Qwen3.5-397B-A17B | alibaba | 1226.8 | votes=78；license=Apache 2.0；variance=841.27 |
| 16 | ChatGPT-4o Latest (20250326) | openai | 1225.6 | votes=272；license=Proprietary；variance=330.26 |
| 17 | GPT-5 mini (High) | openai | 1216.0 | votes=282；license=Proprietary；variance=348.82 |
| 18 | GPT-5 Chat | openai | 1212.8 | votes=374；license=Proprietary；variance=262.73 |
| 19 | o3 (2025-04-16) | openai | 1210.9 | votes=537；license=Proprietary；variance=200.45 |
| 20 | Gemma 4 31B | google | 1209.1 | votes=103；license=Apache 2.0；variance=777.97 |
| 21 | GPT-4.1 (2025-04-14) | openai | 1207.9 | votes=421；license=Proprietary；variance=252.85 |
| 22 | o4-mini (2025-04-16) | openai | 1203.5 | votes=420；license=Proprietary；variance=231.50 |
| 23 | GPT-5 (High) | openai | 1203.2 | votes=355；license=Proprietary；variance=269.12 |
| 24 | Gemini 2.5 Flash-Lite Preview (Thinking, 06-17) | google | 1184.1 | votes=383；license=Proprietary；variance=261.78 |
| 25 | GPT-4.1 mini (2025-04-14) | openai | 1173.0 | votes=392；license=Proprietary；variance=273.08 |
| 26 | GPT-5.1 | openai | 1167.6 | votes=122；license=Proprietary；variance=623.78 |
| 27 | GPT-5.2 | openai | 1167.6 | votes=106；license=Proprietary；variance=793.72 |
| 28 | Qwen3.5-27B | alibaba | 1166.3 | votes=61；license=Apache 2.0；variance=1719.63 |
| 29 | Gemma 3 27B IT | google | 1154.4 | votes=254；license=Gemma；variance=393.99 |
| 30 | Mistral Small 3.1 24B Instruct (2503) | mistral | 1153.2 | votes=258；license=Apache 2.0；variance=386.40 |
| … | *（本榜共 34 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 视觉理解·视觉创意写作

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision, category=creative_writing_vision, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 106 个模型，本表取 rank 最小的 106 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 3 Pro | google | 1342.2 | votes=1093；license=Proprietary；variance=93.90 |
| 2 | Claude Fable 5 (High) | anthropic | 1341.8 | votes=1238；license=Proprietary；variance=85.35 |
| 3 | Claude Opus 4.6 (High) | anthropic | 1332.5 | votes=1398；license=Proprietary；variance=74.06 |
| 4 | Claude Opus 4.7 (High) | anthropic | 1326.8 | votes=1444；license=Proprietary；variance=69.31 |
| 5 | Claude Fable 5.1 (Max) | anthropic | 1324.7 | votes=635；license=Proprietary；variance=166.28 |
| 6 | Gemini 3.1 Pro Preview | google | 1324.4 | votes=3382；license=Proprietary；variance=31.76 |
| 7 | Claude Opus 4.7 | anthropic | 1323.8 | votes=1455；license=Proprietary；variance=69.74 |
| 8 | Muse Spark | meta | 1323.6 | votes=344；license=Proprietary；variance=279.74 |
| 9 | Claude Opus 4.6 | anthropic | 1320.3 | votes=1714；license=Proprietary；variance=60.35 |
| 10 | Gemini 3.7 Flash (High) | google | 1320.1 | votes=657；license=Proprietary；variance=160.08 |
| 11 | Gemini 3.8 Flash (High) | google | 1319.9 | votes=710；license=Proprietary；variance=148.21 |
| 12 | Claude Opus 5.5 (High) | anthropic | 1316.8 | votes=425；license=Proprietary；variance=241.37 |
| 13 | Gemini 3 Flash | google | 1314.7 | votes=2940；license=Proprietary；variance=37.81 |
| 14 | Qwen3.8-Max | alibaba | 1310.3 | votes=735；license=Proprietary；variance=128.93 |
| 15 | Claude Opus 5 (High) | anthropic | 1309.1 | votes=1774；license=Proprietary；variance=59.55 |
| 16 | Muse Spark 1.3 (Max) | meta | 1308.9 | votes=689；license=Proprietary；variance=147.61 |
| 17 | GPT-5.5 (High) | openai | 1304.5 | votes=2162；license=Proprietary；variance=47.93 |
| 18 | Claude Opus 4.8 (High) | anthropic | 1300.7 | votes=1381；license=Proprietary；variance=73.78 |
| 19 | Gemini 3.5 Flash (High) | google | 1299.1 | votes=1287；license=Proprietary；variance=80.14 |
| 20 | Gemini 3.5 Flash (Medium) | google | 1298.9 | votes=1260；license=Proprietary；variance=81.14 |
| 21 | Gemini 3 Flash (Minimal) | google | 1296.0 | votes=2469；license=Proprietary；variance=41.62 |
| 22 | Claude Opus 4.8 | anthropic | 1292.9 | votes=1385；license=Proprietary；variance=74.42 |
| 23 | GPT-6.1 Sol (Max) | openai | 1292.1 | votes=390；license=Proprietary；variance=262.30 |
| 24 | Grok 4.5 | xai | 1290.7 | votes=1208；license=Proprietary；variance=86.60 |
| 25 | GPT-5.5 | openai | 1289.2 | votes=2248；license=Proprietary；variance=44.49 |
| 26 | Gemma 4 31B | google | 1286.4 | votes=2847；license=Apache 2.0；variance=35.56 |
| 27 | GPT-5.4 (High) | openai | 1285.3 | votes=2246；license=Proprietary；variance=46.38 |
| 28 | GPT-5.6 Sol (xHigh) | openai | 1285.1 | votes=1134；license=Proprietary；variance=90.59 |
| 29 | Muse Spark 1.3 (xHigh) | meta | 1284.1 | votes=692；license=Proprietary；variance=143.69 |
| 30 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1283.3 | votes=363；license=MIT；variance=268.43 |
| … | *（本榜共 106 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 视觉理解·风格控制·综合

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision_style_control, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 167 个模型，本表取 rank 最小的 167 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5 (High) | anthropic | 1309.4 | votes=15536；license=Proprietary；variance=12.39 |
| 2 | Claude Opus 4.7 | anthropic | 1300.3 | votes=23777；license=Proprietary；variance=11.20 |
| 3 | Qwen3.8-Max | alibaba | 1299.0 | votes=9842；license=Proprietary；variance=14.45 |
| 4 | Claude Opus 4.6 (High) | anthropic | 1298.8 | votes=22116；license=Proprietary；variance=10.60 |
| 5 | Claude Opus 4.7 (High) | anthropic | 1298.4 | votes=22609；license=Proprietary；variance=11.11 |
| 6 | Claude Opus 5.5 (High) | anthropic | 1295.3 | votes=4789；license=Proprietary；variance=25.45 |
| 7 | Muse Spark | meta | 1294.4 | votes=5843；license=Proprietary；variance=21.41 |
| 8 | Gemini 3.7 Flash (High) | google | 1293.8 | votes=6840；license=Proprietary；variance=18.97 |
| 9 | Muse Spark 1.2 (xHigh) | meta | 1293.5 | votes=1930；license=Proprietary；variance=53.83 |
| 10 | Claude Opus 4.6 | anthropic | 1293.2 | votes=26627；license=Proprietary；variance=10.19 |
| 11 | Gemini 3.8 Flash (High) | google | 1293.1 | votes=7624；license=Proprietary；variance=17.53 |
| 12 | GPT-6.1 Sol (Max) | openai | 1292.5 | votes=3987；license=Proprietary；variance=28.84 |
| 13 | Muse Spark 1.3 (Max) | meta | 1291.5 | votes=7683；license=Proprietary；variance=17.16 |
| 14 | Gemini 3 Pro | google | 1289.4 | votes=13547；license=Proprietary；variance=14.21 |
| 15 | Claude Fable 5.1 (Max) | anthropic | 1289.3 | votes=6296；license=Proprietary；variance=19.35 |
| 16 | GPT-5.6 Sol (xHigh) | openai | 1288.0 | votes=12342；license=Proprietary；variance=13.37 |
| 17 | Muse Spark 1.3 (xHigh) | meta | 1288.0 | votes=7522；license=Proprietary；variance=17.68 |
| 18 | Claude Opus 4.8 (High) | anthropic | 1285.9 | votes=18178；license=Proprietary；variance=10.83 |
| 19 | Claude Opus 5 (High) | anthropic | 1285.4 | votes=19345；license=Proprietary；variance=11.01 |
| 20 | GPT-5.5 | openai | 1284.6 | votes=30058；license=Proprietary；variance=8.34 |
| 21 | GPT-6 Astra (Max) | openai | 1283.4 | votes=5517；license=Proprietary；variance=21.92 |
| 22 | GPT-5.5 (High) | openai | 1283.3 | votes=28348；license=Proprietary；variance=8.54 |
| 23 | GPT-5.4 (High) | openai | 1282.2 | votes=32045；license=Proprietary；variance=8.32 |
| 24 | Gemini 3.5 Flash (Medium) | google | 1281.5 | votes=15418；license=Proprietary；variance=11.40 |
| 25 | Gemini 3.5 Flash (High) | google | 1281.1 | votes=15325；license=Proprietary；variance=11.53 |
| 26 | Grok 4.5 | xai | 1280.4 | votes=13991；license=Proprietary；variance=12.25 |
| 27 | Gemini 3.1 Pro Preview | google | 1279.9 | votes=48242；license=Proprietary；variance=6.58 |
| 28 | Gemini 3.6 Flash (High) | google | 1279.8 | votes=10352；license=Proprietary；variance=14.84 |
| 29 | Muse Spark 1.1 | meta | 1279.3 | votes=13413；license=Proprietary；variance=12.20 |
| 30 | Claude Opus 4.8 | anthropic | 1278.8 | votes=18692；license=Proprietary；variance=10.93 |
| … | *（本榜共 167 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 视觉理解·风格控制·英文

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision_style_control, category=english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 167 个模型，本表取 rank 最小的 167 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5 (High) | anthropic | 1305.6 | votes=6099；license=Proprietary；variance=23.57 |
| 2 | Claude Opus 4.7 | anthropic | 1302.0 | votes=9986；license=Proprietary；variance=19.18 |
| 3 | Claude Opus 4.7 (High) | anthropic | 1301.8 | votes=9653；license=Proprietary；variance=19.54 |
| 4 | Claude Opus 4.6 (High) | anthropic | 1301.5 | votes=9173；license=Proprietary；variance=19.80 |
| 5 | Claude Opus 4.6 | anthropic | 1294.7 | votes=11247；license=Proprietary；variance=18.19 |
| 6 | Qwen3.8-Max | alibaba | 1293.6 | votes=3247；license=Proprietary；variance=34.08 |
| 7 | Muse Spark | meta | 1290.7 | votes=2417；license=Proprietary；variance=45.32 |
| 8 | Gemini 3.8 Flash (High) | google | 1289.8 | votes=2485；license=Proprietary；variance=45.89 |
| 9 | GPT-6 Astra (Max) | openai | 1288.9 | votes=1824；license=Proprietary；variance=58.73 |
| 10 | Claude Opus 5.5 (High) | anthropic | 1288.9 | votes=1519；license=Proprietary；variance=72.40 |
| 11 | GPT-5.6 Sol (xHigh) | openai | 1287.6 | votes=4170；license=Proprietary；variance=28.98 |
| 12 | Gemini 3.7 Flash (High) | google | 1287.4 | votes=2324；license=Proprietary；variance=47.96 |
| 13 | GPT-6.1 Sol (Max) | openai | 1286.9 | votes=1305；license=Proprietary；variance=81.19 |
| 14 | Claude Fable 5.1 (Max) | anthropic | 1282.6 | votes=2185；license=Proprietary；variance=48.35 |
| 15 | Claude Opus 4.8 | anthropic | 1282.3 | votes=7262；license=Proprietary；variance=21.68 |
| 16 | GPT-5.5 (High) | openai | 1282.2 | votes=11173；license=Proprietary；variance=16.57 |
| 17 | Claude Sonnet 4.6 | anthropic | 1282.2 | votes=11465；license=Proprietary；variance=17.87 |
| 18 | Muse Spark 1.3 (Max) | meta | 1281.6 | votes=2606；license=Proprietary；variance=43.29 |
| 19 | GPT-5.5 | openai | 1280.6 | votes=11778；license=Proprietary；variance=16.31 |
| 20 | GPT-5.2 Chat (20260210) | openai | 1280.4 | votes=6354；license=Proprietary；variance=22.18 |
| 21 | Claude Opus 4.8 (High) | anthropic | 1279.5 | votes=7156；license=Proprietary；variance=21.46 |
| 22 | GPT-5.4 (High) | openai | 1279.1 | votes=12546；license=Proprietary；variance=16.13 |
| 23 | GPT-5.5 Instant | openai | 1278.9 | votes=3315；license=Proprietary；variance=38.56 |
| 24 | Muse Spark 1.3 (xHigh) | meta | 1278.1 | votes=2477；license=Proprietary；variance=45.87 |
| 25 | Dola Seed 2.0 Pro | bytedance | 1278.0 | votes=4032；license=Proprietary；variance=29.99 |
| 26 | Gemini 3.5 Flash (High) | google | 1277.3 | votes=5454；license=Proprietary；variance=24.30 |
| 27 | Claude Opus 5 (High) | anthropic | 1276.9 | votes=6727；license=Proprietary；variance=21.83 |
| 28 | GPT-5.4 | openai | 1276.9 | votes=9504；license=Proprietary；variance=20.09 |
| 29 | Muse Spark 1.2 (xHigh) | meta | 1276.3 | votes=687；license=Proprietary；variance=144.26 |
| 30 | Muse Spark 1.1 | meta | 1275.5 | votes=4472；license=Proprietary；variance=27.24 |
| … | *（本榜共 167 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 视觉理解·风格控制·中文

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision_style_control, category=chinese, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 135 个模型，本表取 rank 最小的 135 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 3.8 Flash (High) | google | 1379.4 | votes=364；license=Proprietary；variance=269.38 |
| 2 | Claude Sonnet 5.5 (xHigh) | anthropic | 1371.8 | votes=249；license=Proprietary；variance=360.66 |
| 3 | Claude Opus 5 (High) | anthropic | 1364.3 | votes=1148；license=Proprietary；variance=97.79 |
| 4 | Gemini 3.7 Flash (High) | google | 1362.8 | votes=394；license=Proprietary；variance=244.98 |
| 5 | Claude Fable 5 (High) | anthropic | 1362.1 | votes=826；license=Proprietary；variance=130.27 |
| 6 | Claude Fable 5.1 (Max) | anthropic | 1357.0 | votes=352；license=Proprietary；variance=272.91 |
| 7 | Claude Opus 5.5 (High) | anthropic | 1352.6 | votes=229；license=Proprietary；variance=402.69 |
| 8 | Claude Opus 4.6 (High) | anthropic | 1349.4 | votes=1472；license=Proprietary；variance=82.83 |
| 9 | Muse Spark 1.3 (xHigh) | meta | 1348.0 | votes=391；license=Proprietary；variance=243.80 |
| 10 | GPT-6.1 Sol (Max) | openai | 1347.9 | votes=180；license=Proprietary；variance=508.18 |
| 11 | Claude Opus 4.7 | anthropic | 1347.3 | votes=1529；license=Proprietary；variance=78.50 |
| 12 | Claude Opus 4.6 | anthropic | 1347.2 | votes=1657；license=Proprietary；variance=77.11 |
| 13 | Qwen3.8-Max | alibaba | 1344.6 | votes=537；license=Proprietary；variance=174.58 |
| 14 | Gemini 3.5 Flash (Medium) | google | 1344.6 | votes=901；license=Proprietary；variance=115.99 |
| 15 | Muse Spark 1.3 (Max) | meta | 1344.1 | votes=397；license=Proprietary；variance=240.48 |
| 16 | Gemini 3.5 Flash (High) | google | 1341.2 | votes=947；license=Proprietary；variance=118.06 |
| 17 | Gemini 3 Pro | google | 1341.1 | votes=1681；license=Proprietary；variance=75.23 |
| 18 | Gemini 3.1 Pro Preview | google | 1336.7 | votes=3232；license=Proprietary；variance=44.68 |
| 19 | Muse Spark 1.1 | meta | 1335.8 | votes=805；license=Proprietary；variance=126.97 |
| 20 | Claude Opus 4.7 (High) | anthropic | 1335.6 | votes=1381；license=Proprietary；variance=86.01 |
| 21 | MiMo-V2.6-Flash | xiaomi | 1335.0 | votes=320；license=MIT；variance=307.61 |
| 22 | GLM-5.3-Flash | zai | 1333.7 | votes=1412；license=MIT；variance=81.97 |
| 23 | Muse Spark | meta | 1332.6 | votes=492；license=Proprietary；variance=207.95 |
| 24 | Claude Opus 4.8 | anthropic | 1331.5 | votes=1113；license=Proprietary；variance=100.16 |
| 25 | Claude Opus 4.8 (High) | anthropic | 1330.9 | votes=1019；license=Proprietary；variance=106.03 |
| 26 | Gemini 3.6 Flash (High) | google | 1330.4 | votes=613；license=Proprietary；variance=159.51 |
| 27 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1329.9 | votes=221；license=MIT；variance=424.24 |
| 28 | GPT-5.5 | openai | 1328.3 | votes=1860；license=Proprietary；variance=69.32 |
| 29 | GPT-6 Astra (Max) | openai | 1327.5 | votes=334；license=Proprietary；variance=288.91 |
| 30 | Kimi K2.6 | moonshot | 1326.3 | votes=1019；license=Modified MIT；variance=110.80 |
| … | *（本榜共 135 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 视觉理解·风格控制·OCR

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision_style_control, category=ocr, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 123 个模型，本表取 rank 最小的 123 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5 (High) | anthropic | 1326.6 | votes=11086；license=Proprietary；variance=13.25 |
| 2 | Qwen3.8-Max | alibaba | 1315.6 | votes=6820；license=Proprietary；variance=16.58 |
| 3 | Claude Opus 4.7 | anthropic | 1315.5 | votes=17187；license=Proprietary；variance=11.42 |
| 4 | Gemini 3.8 Flash (High) | google | 1315.4 | votes=5191；license=Proprietary；variance=21.72 |
| 5 | Claude Opus 4.6 (High) | anthropic | 1313.2 | votes=15793；license=Proprietary；variance=11.21 |
| 6 | Claude Opus 5.5 (High) | anthropic | 1311.7 | votes=3329；license=Proprietary；variance=33.03 |
| 7 | Claude Opus 4.6 | anthropic | 1311.5 | votes=19264；license=Proprietary；variance=10.39 |
| 8 | Claude Opus 4.7 (High) | anthropic | 1311.2 | votes=16288；license=Proprietary；variance=11.37 |
| 9 | Muse Spark 1.3 (Max) | meta | 1309.0 | votes=5301；license=Proprietary；variance=21.16 |
| 10 | Gemini 3.7 Flash (High) | google | 1307.5 | votes=4693；license=Proprietary；variance=23.29 |
| 11 | Muse Spark 1.2 (xHigh) | meta | 1306.3 | votes=1330；license=Proprietary；variance=75.14 |
| 12 | Claude Fable 5.1 (Max) | anthropic | 1304.5 | votes=4314；license=Proprietary；variance=24.01 |
| 13 | Muse Spark | meta | 1303.1 | votes=4205；license=Proprietary；variance=25.80 |
| 14 | Gemini 3 Pro | google | 1302.3 | votes=8264；license=Proprietary；variance=18.07 |
| 15 | Muse Spark 1.3 (xHigh) | meta | 1301.0 | votes=5101；license=Proprietary；variance=21.88 |
| 16 | Claude Opus 5 (High) | anthropic | 1300.1 | votes=13358；license=Proprietary；variance=11.86 |
| 17 | GPT-6.1 Sol (Max) | openai | 1300.0 | votes=2783；license=Proprietary；variance=37.57 |
| 18 | Claude Opus 4.8 (High) | anthropic | 1299.4 | votes=12929；license=Proprietary；variance=11.59 |
| 19 | Gemini 3.6 Flash (High) | google | 1298.4 | votes=7034；license=Proprietary；variance=16.87 |
| 20 | GPT-5.6 Sol (xHigh) | openai | 1298.3 | votes=8364；license=Proprietary；variance=15.05 |
| 21 | GPT-5.5 (High) | openai | 1297.8 | votes=19807；license=Proprietary；variance=8.59 |
| 22 | Gemini 3.5 Flash (Medium) | google | 1297.7 | votes=10635；license=Proprietary；variance=12.40 |
| 23 | GPT-5.4 (High) | openai | 1297.4 | votes=22696；license=Proprietary；variance=8.26 |
| 24 | GPT-6 Astra (Max) | openai | 1297.0 | votes=3792；license=Proprietary；variance=28.13 |
| 25 | GPT-5.5 | openai | 1296.4 | votes=21217；license=Proprietary；variance=8.42 |
| 26 | Gemini 3.1 Pro Preview | google | 1294.7 | votes=33584；license=Proprietary；variance=6.26 |
| 27 | Muse Spark 1.1 | meta | 1294.0 | votes=9160；license=Proprietary；variance=13.63 |
| 28 | Claude Opus 4.8 | anthropic | 1293.0 | votes=13192；license=Proprietary；variance=11.65 |
| 29 | Gemini 3.5 Flash (High) | google | 1290.7 | votes=10614；license=Proprietary；variance=12.41 |
| 30 | Claude Sonnet 4.6 | anthropic | 1290.5 | votes=19715；license=Proprietary；variance=9.93 |
| … | *（本榜共 123 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 视觉理解·风格控制·图表理解

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision_style_control, category=diagram, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 123 个模型，本表取 rank 最小的 123 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5 (High) | anthropic | 1349.9 | votes=4147；license=Proprietary；variance=26.68 |
| 2 | Gemini 3.8 Flash (High) | google | 1341.6 | votes=1936；license=Proprietary；variance=55.24 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1338.8 | votes=1167；license=Proprietary；variance=89.59 |
| 4 | Claude Opus 4.7 (High) | anthropic | 1333.9 | votes=6206；license=Proprietary；variance=21.80 |
| 5 | Claude Opus 4.7 | anthropic | 1330.4 | votes=6544；license=Proprietary；variance=21.18 |
| 6 | Claude Opus 4.6 | anthropic | 1330.1 | votes=7184；license=Proprietary；variance=20.22 |
| 7 | Muse Spark 1.3 (Max) | meta | 1328.8 | votes=1872；license=Proprietary；variance=55.24 |
| 8 | GPT-6.1 Sol (Max) | openai | 1326.9 | votes=954；license=Proprietary；variance=104.68 |
| 9 | Claude Fable 5.1 (Max) | anthropic | 1326.4 | votes=1475；license=Proprietary；variance=67.57 |
| 10 | Claude Opus 5 (High) | anthropic | 1325.9 | votes=4913；license=Proprietary；variance=23.51 |
| 11 | Claude Opus 4.6 (High) | anthropic | 1323.9 | votes=5944；license=Proprietary；variance=22.15 |
| 12 | Qwen3.8-Max | alibaba | 1321.4 | votes=2465；license=Proprietary；variance=39.50 |
| 13 | GPT-5.5 | openai | 1320.9 | votes=8108；license=Proprietary；variance=16.78 |
| 14 | Gemini 3.7 Flash (High) | google | 1319.8 | votes=1704；license=Proprietary；variance=60.89 |
| 15 | GPT-5.4 (High) | openai | 1318.9 | votes=8574；license=Proprietary；variance=16.83 |
| 16 | GPT-5.6 Sol (xHigh) | openai | 1318.7 | votes=3094；license=Proprietary；variance=33.50 |
| 17 | Claude Opus 4.8 (High) | anthropic | 1317.2 | votes=4842；license=Proprietary；variance=23.82 |
| 18 | GPT-5.5 (High) | openai | 1315.5 | votes=7568；license=Proprietary；variance=17.55 |
| 19 | Muse Spark 1.3 (xHigh) | meta | 1315.0 | votes=1843；license=Proprietary；variance=56.26 |
| 20 | Muse Spark 1.2 (xHigh) | meta | 1314.3 | votes=535；license=Proprietary；variance=181.00 |
| 21 | GPT-5.4 | openai | 1313.0 | votes=6164；license=Proprietary；variance=22.35 |
| 22 | Muse Spark | meta | 1312.3 | votes=1590；license=Proprietary；variance=60.70 |
| 23 | Gemini 3.6 Flash (High) | google | 1311.5 | votes=2630；license=Proprietary；variance=39.00 |
| 24 | GPT-6 Astra (Max) | openai | 1311.4 | votes=1314；license=Proprietary；variance=76.13 |
| 25 | Gemini 3.5 Flash (Medium) | google | 1310.8 | votes=3930；license=Proprietary；variance=27.35 |
| 26 | GPT-5.5 Instant | openai | 1310.2 | votes=2189；license=Proprietary；variance=51.28 |
| 27 | GLM-5.3-Flash | zai | 1309.9 | votes=7651；license=MIT；variance=16.53 |
| 28 | Gemini 3.1 Pro Preview | google | 1308.8 | votes=12664；license=Proprietary；variance=12.15 |
| 29 | Claude Sonnet 5.5 (xHigh) | anthropic | 1308.0 | votes=1022；license=Proprietary；variance=96.43 |
| 30 | GPT-5.2 Chat (20260210) | openai | 1307.5 | votes=4158；license=Proprietary；variance=27.12 |
| … | *（本榜共 123 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 视觉理解·风格控制·作业题

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision_style_control, category=homework, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 118 个模型，本表取 rank 最小的 118 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-6.1 Sol (Max) | openai | 1356.8 | votes=623；license=Proprietary；variance=152.78 |
| 2 | Claude Fable 5 (High) | anthropic | 1352.7 | votes=1876；license=Proprietary；variance=53.13 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1345.0 | votes=689；license=Proprietary；variance=143.05 |
| 4 | Gemini 3.8 Flash (High) | google | 1338.4 | votes=1141；license=Proprietary；variance=84.37 |
| 5 | GPT-6 Astra (Max) | openai | 1336.9 | votes=782；license=Proprietary；variance=117.99 |
| 6 | GPT-5.5 (High) | openai | 1334.7 | votes=3759；license=Proprietary；variance=28.78 |
| 7 | Qwen3.8-Max | alibaba | 1333.9 | votes=892；license=Proprietary；variance=100.56 |
| 8 | Claude Opus 4.7 (High) | anthropic | 1330.6 | votes=3074；license=Proprietary；variance=35.10 |
| 9 | Claude Opus 4.8 (High) | anthropic | 1330.5 | votes=2078；license=Proprietary；variance=47.82 |
| 10 | GPT-5.5 | openai | 1329.8 | votes=3818；license=Proprietary；variance=28.63 |
| 11 | GPT-5.4 (High) | openai | 1329.8 | votes=4223；license=Proprietary；variance=26.69 |
| 12 | Claude Fable 5.1 (Max) | anthropic | 1327.7 | votes=961；license=Proprietary；variance=96.00 |
| 13 | Claude Opus 4.7 | anthropic | 1325.7 | votes=3258；license=Proprietary；variance=33.45 |
| 14 | Claude Opus 4.6 (High) | anthropic | 1324.2 | votes=2826；license=Proprietary；variance=37.50 |
| 15 | Claude Opus 4.8 | anthropic | 1321.5 | votes=2227；license=Proprietary；variance=44.24 |
| 16 | Claude Opus 5 (High) | anthropic | 1321.3 | votes=2161；license=Proprietary；variance=46.59 |
| 17 | GPT-5.6 Terra (xHigh) | openai | 1317.7 | votes=1530；license=Proprietary；variance=62.07 |
| 18 | Claude Sonnet 5.5 (xHigh) | anthropic | 1317.1 | votes=657；license=Proprietary；variance=141.58 |
| 19 | GPT-5.6 Sol (xHigh) | openai | 1316.3 | votes=1346；license=Proprietary；variance=69.64 |
| 20 | Gemini 3.5 Flash (Medium) | google | 1314.2 | votes=1783；license=Proprietary；variance=54.43 |
| 21 | Gemini 3.7 Flash (High) | google | 1313.3 | votes=921；license=Proprietary；variance=100.64 |
| 22 | GLM-5.3-Flash | zai | 1311.5 | votes=4511；license=MIT；variance=24.45 |
| 23 | Claude Opus 4.6 | anthropic | 1311.4 | votes=3668；license=Proprietary；variance=31.21 |
| 24 | Muse Spark 1.3 (xHigh) | meta | 1311.2 | votes=1057；license=Proprietary；variance=91.81 |
| 25 | Gemini 3.1 Pro Preview | google | 1310.7 | votes=6460；license=Proprietary；variance=18.10 |
| 26 | GPT-6 Sol (Max) | openai | 1310.1 | votes=832；license=Proprietary；variance=114.44 |
| 27 | Gemini 3 Flash | google | 1308.6 | votes=5185；license=Proprietary；variance=20.22 |
| 28 | Gemini 3 Pro | google | 1308.3 | votes=1763；license=Proprietary；variance=54.02 |
| 29 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1308.2 | votes=542；license=MIT；variance=165.64 |
| 30 | Gemini 3.6 Flash (High) | google | 1307.5 | votes=1193；license=Proprietary；variance=76.85 |
| … | *（本榜共 118 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 视觉理解·风格控制·实体识别

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision_style_control, category=entity_recognition, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 52 个模型，本表取 rank 最小的 52 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 3 Flash | google | 1291.7 | votes=366；license=Proprietary；variance=229.54 |
| 2 | Gemini 3 Pro | google | 1290.0 | votes=248；license=Proprietary；variance=343.58 |
| 3 | Gemini 3.1 Pro Preview | google | 1283.2 | votes=395；license=Proprietary；variance=216.37 |
| 4 | Gemini 3 Flash (Minimal) | google | 1273.9 | votes=320；license=Proprietary；variance=243.96 |
| 5 | Gemini 3.1 Flash-Lite Preview | google | 1269.0 | votes=253；license=Proprietary；variance=298.20 |
| 6 | GPT-5 (High) | openai | 1261.4 | votes=429；license=Proprietary；variance=290.69 |
| 7 | Gemini 2.5 Pro | google | 1250.9 | votes=915；license=Proprietary；variance=131.42 |
| 8 | Claude Opus 4.7 (High) | anthropic | 1245.5 | votes=151；license=Proprietary；variance=434.50 |
| 9 | GPT-5.2 Chat (20260210) | openai | 1242.6 | votes=136；license=Proprietary；variance=616.04 |
| 10 | Grok 4.20 Beta (Reasoning, 0309) | xai | 1239.3 | votes=172；license=Proprietary；variance=447.42 |
| 11 | Claude Opus 4.6 | anthropic | 1238.1 | votes=188；license=Proprietary；variance=407.31 |
| 12 | Claude Opus 4.6 (High) | anthropic | 1236.2 | votes=125；license=Proprietary；variance=577.53 |
| 13 | GLM-5.3-Flash | zai | 1236.0 | votes=56；license=MIT；variance=1446.79 |
| 14 | Grok 4 (0709) | xai | 1235.8 | votes=332；license=Proprietary；variance=337.86 |
| 15 | Kimi K2.5 (Thinking) | moonshot | 1234.2 | votes=274；license=Modified MIT；variance=276.53 |
| 16 | o3 (2025-04-16) | openai | 1230.7 | votes=492；license=Proprietary；variance=259.87 |
| 17 | GPT-5.1 (High) | openai | 1228.5 | votes=112；license=Proprietary；variance=639.42 |
| 18 | Grok 4.20 Multi-Agent Beta (0309) | xai | 1227.2 | votes=167；license=Proprietary；variance=485.13 |
| 19 | GPT-5.5 (High) | openai | 1222.9 | votes=136；license=Proprietary；variance=567.45 |
| 20 | o4-mini (2025-04-16) | openai | 1221.2 | votes=387；license=Proprietary；variance=295.89 |
| 21 | Gemini 2.5 Flash | google | 1221.2 | votes=628；license=Proprietary；variance=153.17 |
| 22 | Grok 4.1 Fast (Reasoning) | xai | 1219.4 | votes=116；license=Proprietary；variance=673.45 |
| 23 | ChatGPT-4o Latest (20250326) | openai | 1218.1 | votes=296；license=Proprietary；variance=263.47 |
| 24 | Qwen3.5-397B-A17B | alibaba | 1217.9 | votes=226；license=Apache 2.0；variance=352.50 |
| 25 | Grok 4.3 | xai | 1213.3 | votes=150；license=Proprietary；variance=505.23 |
| 26 | GPT-5.5 | openai | 1212.9 | votes=128；license=Proprietary；variance=655.34 |
| 27 | GPT-5.4 | openai | 1212.2 | votes=134；license=Proprietary；variance=578.85 |
| 28 | GPT-5 mini (High) | openai | 1212.0 | votes=280；license=Proprietary；variance=426.27 |
| 29 | GPT-5.4 mini (High) | openai | 1203.2 | votes=184；license=Proprietary；variance=427.49 |
| 30 | GPT-5.2 (High) | openai | 1201.3 | votes=167；license=Proprietary；variance=463.39 |
| … | *（本榜共 52 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 视觉理解·风格控制·幽默

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision_style_control, category=humor, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 102 个模型，本表取 rank 最小的 102 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5 (High) | anthropic | 1331.7 | votes=629；license=Proprietary；variance=158.36 |
| 2 | Muse Spark | meta | 1324.4 | votes=236；license=Proprietary；variance=417.65 |
| 3 | Gemini 3 Pro | google | 1315.7 | votes=609；license=Proprietary；variance=160.80 |
| 4 | Gemini 3.8 Flash (High) | google | 1304.8 | votes=299；license=Proprietary；variance=329.38 |
| 5 | Gemini 3.1 Pro Preview | google | 1300.5 | votes=1952；license=Proprietary；variance=51.13 |
| 6 | Claude Fable 5.1 (Max) | anthropic | 1298.6 | votes=262；license=Proprietary；variance=350.43 |
| 7 | Claude Opus 4.6 (High) | anthropic | 1297.9 | votes=860；license=Proprietary；variance=116.90 |
| 8 | Gemini 3.5 Flash (Medium) | google | 1295.7 | votes=619；license=Proprietary；variance=162.60 |
| 9 | Qwen3.8-Max | alibaba | 1295.4 | votes=441；license=Proprietary；variance=216.80 |
| 10 | Claude Opus 4.6 | anthropic | 1295.1 | votes=1011；license=Proprietary；variance=99.25 |
| 11 | GPT-5.5 Instant | openai | 1293.9 | votes=236；license=Proprietary；variance=417.60 |
| 12 | Claude Opus 4.7 (High) | anthropic | 1293.3 | votes=885；license=Proprietary；variance=114.32 |
| 13 | Gemini 3.5 Flash (High) | google | 1292.9 | votes=637；license=Proprietary；variance=154.33 |
| 14 | Claude Opus 4.7 | anthropic | 1290.1 | votes=912；license=Proprietary；variance=103.61 |
| 15 | GPT-5.5 (High) | openai | 1283.6 | votes=1148；license=Proprietary；variance=84.69 |
| 16 | GPT-6.1 Sol (Max) | openai | 1282.7 | votes=181；license=Proprietary；variance=514.78 |
| 17 | GPT-6 Astra (Max) | openai | 1282.4 | votes=230；license=Proprietary；variance=420.28 |
| 18 | Muse Spark 1.1 | meta | 1282.1 | votes=621；license=Proprietary；variance=156.93 |
| 19 | Gemini 3.7 Flash (High) | google | 1278.5 | votes=283；license=Proprietary；variance=347.76 |
| 20 | Claude Opus 4.8 (High) | anthropic | 1271.2 | votes=755；license=Proprietary；variance=130.10 |
| 21 | Gemini 3 Flash | google | 1270.2 | votes=1426；license=Proprietary；variance=66.75 |
| 22 | Claude Opus 4.8 | anthropic | 1269.4 | votes=796；license=Proprietary；variance=125.91 |
| 23 | GLM-5.3-Flash | zai | 1268.4 | votes=1249；license=MIT；variance=82.27 |
| 24 | Gemini 3.6 Flash (High) | google | 1267.5 | votes=504；license=Proprietary；variance=196.59 |
| 25 | GPT-5.4 (High) | openai | 1267.5 | votes=1219；license=Proprietary；variance=85.16 |
| 26 | Gemini 3.5 Flash-Lite | google | 1266.6 | votes=484；license=Proprietary；variance=199.38 |
| 27 | GPT-5.5 | openai | 1265.8 | votes=1193；license=Proprietary；variance=80.41 |
| 28 | Grok 4.6 (High) | xai | 1265.5 | votes=383；license=Proprietary；variance=237.75 |
| 29 | Claude Opus 5 (High) | anthropic | 1265.4 | votes=976；license=Proprietary；variance=101.30 |
| 30 | GPT-5.1 | openai | 1265.4 | votes=372；license=Proprietary；variance=268.78 |
| … | *（本榜共 102 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 视觉理解·风格控制·图像描述

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision_style_control, category=captioning, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 34 个模型，本表取 rank 最小的 34 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 3.1 Pro Preview | google | 1280.0 | votes=136；license=Proprietary；variance=599.84 |
| 2 | Gemini 3 Pro | google | 1276.7 | votes=218；license=Proprietary；variance=360.73 |
| 3 | GPT-5.2 (High) | openai | 1261.5 | votes=92；license=Proprietary；variance=899.47 |
| 4 | Gemini 2.5 Pro | google | 1250.6 | votes=793；license=Proprietary；variance=144.36 |
| 5 | GPT-5.1 (High) | openai | 1249.2 | votes=101；license=Proprietary；variance=794.48 |
| 6 | Gemini 3 Flash | google | 1238.5 | votes=188；license=Proprietary；variance=402.44 |
| 7 | Gemma 4 26B A4B | google | 1228.9 | votes=61；license=Apache 2.0；variance=1382.57 |
| 8 | Gemini 3.1 Flash-Lite Preview | google | 1217.8 | votes=72；license=Proprietary；variance=1073.01 |
| 9 | ChatGPT-4o Latest (20250326) | openai | 1215.1 | votes=272；license=Proprietary；variance=335.09 |
| 10 | Gemini 3 Flash (Minimal) | google | 1212.0 | votes=170；license=Proprietary；variance=491.39 |
| 11 | Qwen3-VL-235B-A22B-Instruct | alibaba | 1211.6 | votes=145；license=Apache 2.0；variance=549.06 |
| 12 | GPT-4.1 (2025-04-14) | openai | 1211.4 | votes=421；license=Proprietary；variance=269.83 |
| 13 | Gemini 2.5 Flash | google | 1209.8 | votes=578；license=Proprietary；variance=176.66 |
| 14 | GPT-5 Chat | openai | 1195.5 | votes=374；license=Proprietary；variance=269.81 |
| 15 | GPT-5 (High) | openai | 1195.3 | votes=355；license=Proprietary；variance=348.63 |
| 16 | Kimi K2.5 (Thinking) | moonshot | 1192.6 | votes=119；license=Modified MIT；variance=635.65 |
| 17 | GPT-4.1 mini (2025-04-14) | openai | 1192.6 | votes=392；license=Proprietary；variance=305.78 |
| 18 | o4-mini (2025-04-16) | openai | 1184.3 | votes=420；license=Proprietary；variance=261.37 |
| 19 | o3 (2025-04-16) | openai | 1184.2 | votes=537；license=Proprietary；variance=233.27 |
| 20 | Gemini 2.5 Flash-Lite Preview (Thinking, 06-17) | google | 1182.8 | votes=383；license=Proprietary；variance=284.97 |
| 21 | GPT-5 mini (High) | openai | 1173.4 | votes=282；license=Proprietary；variance=480.86 |
| 22 | GLM-5V-Turbo | zai | 1172.9 | votes=51；license=Proprietary；variance=1466.25 |
| 23 | Qwen3.5-397B-A17B | alibaba | 1171.2 | votes=78；license=Apache 2.0；variance=856.64 |
| 24 | Grok 4 (0709) | xai | 1170.8 | votes=350；license=Proprietary；variance=357.36 |
| 25 | GPT-5.2 | openai | 1165.7 | votes=106；license=Proprietary；variance=813.51 |
| 26 | GPT-5.1 | openai | 1165.0 | votes=122；license=Proprietary；variance=610.11 |
| 27 | Gemma 4 31B | google | 1161.5 | votes=103；license=Apache 2.0；variance=801.07 |
| 28 | Gemini 2.0 Flash (001) | google | 1150.1 | votes=106；license=Proprietary；variance=953.08 |
| 29 | Mistral Small 3.1 24B Instruct (2503) | mistral | 1133.3 | votes=258；license=Apache 2.0；variance=396.17 |
| 30 | Mistral Medium 3.1 (2508) | mistral | 1128.3 | votes=400；license=Proprietary；variance=251.21 |
| … | *（本榜共 34 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 视觉理解·风格控制·视觉创意写作

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=vision_style_control, category=creative_writing_vision, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 106 个模型，本表取 rank 最小的 106 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 3 Pro | google | 1325.6 | votes=1093；license=Proprietary；variance=94.93 |
| 2 | Claude Fable 5 (High) | anthropic | 1322.9 | votes=1238；license=Proprietary；variance=83.97 |
| 3 | Claude Opus 4.6 (High) | anthropic | 1309.6 | votes=1398；license=Proprietary；variance=73.95 |
| 4 | Claude Opus 4.7 (High) | anthropic | 1303.1 | votes=1444；license=Proprietary；variance=69.17 |
| 5 | GPT-6.1 Sol (Max) | openai | 1302.8 | votes=390；license=Proprietary；variance=269.50 |
| 6 | Claude Opus 4.7 | anthropic | 1300.5 | votes=1455；license=Proprietary；variance=69.82 |
| 7 | Gemini 3.1 Pro Preview | google | 1300.5 | votes=3382；license=Proprietary；variance=31.81 |
| 8 | Gemini 3.7 Flash (High) | google | 1300.0 | votes=657；license=Proprietary；variance=163.15 |
| 9 | Muse Spark | meta | 1299.8 | votes=344；license=Proprietary；variance=285.97 |
| 10 | Claude Opus 4.6 | anthropic | 1298.0 | votes=1714；license=Proprietary；variance=59.55 |
| 11 | Gemini 3 Flash | google | 1296.5 | votes=2940；license=Proprietary；variance=38.05 |
| 12 | Gemini 3.8 Flash (High) | google | 1294.4 | votes=710；license=Proprietary；variance=150.04 |
| 13 | GPT-5.6 Sol (xHigh) | openai | 1291.2 | votes=1134；license=Proprietary；variance=92.51 |
| 14 | GPT-6 Astra (Max) | openai | 1289.1 | votes=544；license=Proprietary；variance=192.91 |
| 15 | Claude Opus 4.8 (High) | anthropic | 1288.9 | votes=1381；license=Proprietary；variance=74.59 |
| 16 | Muse Spark 1.3 (Max) | meta | 1287.2 | votes=689；license=Proprietary；variance=147.95 |
| 17 | Qwen3.8-Max | alibaba | 1287.0 | votes=735；license=Proprietary；variance=130.36 |
| 18 | Gemini 3 Flash (Minimal) | google | 1285.3 | votes=2469；license=Proprietary；variance=41.82 |
| 19 | Claude Fable 5.1 (Max) | anthropic | 1283.8 | votes=635；license=Proprietary；variance=168.68 |
| 20 | GPT-5.5 (High) | openai | 1283.7 | votes=2162；license=Proprietary；variance=48.50 |
| 21 | Claude Opus 5.5 (High) | anthropic | 1281.7 | votes=425；license=Proprietary；variance=242.76 |
| 22 | Claude Opus 4.8 | anthropic | 1281.3 | votes=1385；license=Proprietary；variance=74.03 |
| 23 | Grok 4.5 | xai | 1279.1 | votes=1208；license=Proprietary；variance=86.51 |
| 24 | Gemini 3.5 Flash (Medium) | google | 1274.8 | votes=1260；license=Proprietary；variance=81.95 |
| 25 | Gemini 3.5 Flash (High) | google | 1271.7 | votes=1287；license=Proprietary；variance=82.26 |
| 26 | GPT-5.5 | openai | 1271.0 | votes=2248；license=Proprietary；variance=45.02 |
| 27 | Claude Opus 5 (High) | anthropic | 1270.9 | votes=1774；license=Proprietary；variance=61.45 |
| 28 | GPT-5.5 Instant | openai | 1269.0 | votes=357；license=Proprietary；variance=264.73 |
| 29 | Muse Spark 1.3 (xHigh) | meta | 1268.2 | votes=692；license=Proprietary；variance=146.47 |
| 30 | Claude Sonnet 4.6 | anthropic | 1266.9 | votes=1676；license=Proprietary；variance=61.87 |
| … | *（本榜共 106 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 网页开发·综合

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=webdev, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 156 个模型，本表取 rank 最小的 156 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.2 (xHigh) | anthropic | 1837.8 | votes=1215；license=Proprietary；variance=109.81 |
| 2 | Claude Opus 5.5 (Max) | anthropic | 1814.7 | votes=4208；license=Proprietary；variance=35.71 |
| 3 | Claude Sonnet 5.5 (xHigh) | anthropic | 1772.3 | votes=5895；license=Proprietary；variance=25.37 |
| 4 | Gemini 4 Carbon (High) | google | 1768.2 | votes=2120；license=Proprietary；variance=61.10 |
| 5 | GPT-6 Astra (Max) | openai | 1763.8 | votes=8470；license=Proprietary；variance=19.14 |
| 6 | GPT-6.1 Sol (Max) | openai | 1743.3 | votes=5590；license=Proprietary；variance=25.00 |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1741.9 | votes=9800；license=Proprietary；variance=16.32 |
| 8 | Muse Wonder Full (Max) | meta | 1723.5 | votes=2068；license=Proprietary；variance=53.99 |
| 9 | Claude Sonnet 5.5 (High) | anthropic | 1715.2 | votes=7940；license=Proprietary；variance=18.32 |
| 10 | Gemini 4 Hydrogen (High) | google | 1704.2 | votes=1997；license=Proprietary；variance=53.95 |
| 11 | Claude Opus 5 (Max) | anthropic | 1690.9 | votes=19559；license=Proprietary；variance=9.69 |
| 12 | Kimi K3.1 Pro (Max) | moonshot | 1687.2 | votes=4977；license=Kimi K3.1 Pro License；variance=24.42 |
| 13 | Gemini 4 Argon (High) | google | 1681.0 | votes=4991；license=Proprietary；variance=24.40 |
| 14 | GPT-6.1 Terra (Max) | openai | 1678.1 | votes=4016；license=Proprietary；variance=29.10 |
| 15 | Qwen3.8-Max (0902) | alibaba | 1676.3 | votes=22099；license=Proprietary；variance=10.08 |
| 16 | GPT-6 Sol (Max) | openai | 1672.6 | votes=7326；license=Proprietary；variance=17.99 |
| 17 | Qwen3.8-Max | alibaba | 1670.4 | votes=3370；license=Proprietary；variance=38.18 |
| 18 | DeepSeek-V4.1-Flash-20261017 (Max) | deepseek | 1663.7 | votes=14108；license=MIT；variance=11.97 |
| 19 | Kimi K3 (Max) | moonshot | 1657.8 | votes=22448；license=Kimi K3 license；variance=8.43 |
| 20 | Claude Opus 5 (High) | anthropic | 1656.7 | votes=26934；license=Proprietary；variance=7.24 |
| 21 | Muse Spark 1.3 (Max) | meta | 1655.1 | votes=12177；license=Proprietary；variance=12.79 |
| 22 | Muse Wonder (Max) | meta | 1647.4 | votes=5296；license=Proprietary；variance=22.91 |
| 23 | Inkling 2 Small | thinky | 1647.1 | votes=990；license=Apache 2.0；variance=98.38 |
| 24 | Grok 4.7 (xHigh) | xai | 1640.7 | votes=8186；license=Proprietary；variance=16.35 |
| 25 | MiMo-V2.6-Flash | xiaomi | 1638.1 | votes=8944；license=MIT；variance=15.52 |
| 26 | Hy4 preview | tencent | 1631.7 | votes=4601；license=Apache 2.0；variance=24.92 |
| 27 | Claude Fable 5 (High) | anthropic | 1625.4 | votes=16988；license=Proprietary；variance=9.30 |
| 28 | MiMo-V2.6-Pro | xiaomi | 1625.0 | votes=8846；license=MIT；variance=15.24 |
| 29 | Qwen3.8-Flash-Next | alibaba | 1623.7 | votes=11380；license=qwen-community-1.0；variance=13.11 |
| 30 | GLM-5.3 (Max) | zai | 1622.5 | votes=12695；license=MIT；variance=12.20 |
| … | *（本榜共 156 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 网页开发·网页开发

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=webdev, category=webdev, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 156 个模型，本表取 rank 最小的 156 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.2 (xHigh) | anthropic | 1837.8 | votes=1215；license=Proprietary；variance=109.81 |
| 2 | Claude Opus 5.5 (Max) | anthropic | 1814.7 | votes=4208；license=Proprietary；variance=35.71 |
| 3 | Claude Sonnet 5.5 (xHigh) | anthropic | 1772.3 | votes=5895；license=Proprietary；variance=25.37 |
| 4 | Gemini 4 Carbon (High) | google | 1768.2 | votes=2120；license=Proprietary；variance=61.10 |
| 5 | GPT-6 Astra (Max) | openai | 1763.8 | votes=8470；license=Proprietary；variance=19.14 |
| 6 | GPT-6.1 Sol (Max) | openai | 1743.3 | votes=5590；license=Proprietary；variance=25.00 |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1741.9 | votes=9800；license=Proprietary；variance=16.32 |
| 8 | Muse Wonder Full (Max) | meta | 1723.5 | votes=2068；license=Proprietary；variance=53.99 |
| 9 | Claude Sonnet 5.5 (High) | anthropic | 1715.2 | votes=7940；license=Proprietary；variance=18.32 |
| 10 | Gemini 4 Hydrogen (High) | google | 1704.2 | votes=1997；license=Proprietary；variance=53.95 |
| 11 | Claude Opus 5 (Max) | anthropic | 1690.9 | votes=19559；license=Proprietary；variance=9.69 |
| 12 | Kimi K3.1 Pro (Max) | moonshot | 1687.2 | votes=4977；license=Kimi K3.1 Pro License；variance=24.42 |
| 13 | Gemini 4 Argon (High) | google | 1681.0 | votes=4991；license=Proprietary；variance=24.40 |
| 14 | GPT-6.1 Terra (Max) | openai | 1678.1 | votes=4016；license=Proprietary；variance=29.10 |
| 15 | Qwen3.8-Max (0902) | alibaba | 1676.3 | votes=22099；license=Proprietary；variance=10.08 |
| 16 | GPT-6 Sol (Max) | openai | 1672.6 | votes=7326；license=Proprietary；variance=17.99 |
| 17 | Qwen3.8-Max | alibaba | 1670.4 | votes=3370；license=Proprietary；variance=38.18 |
| 18 | DeepSeek-V4.1-Flash-20261017 (Max) | deepseek | 1663.7 | votes=14108；license=MIT；variance=11.97 |
| 19 | Kimi K3 (Max) | moonshot | 1657.8 | votes=22448；license=Kimi K3 license；variance=8.43 |
| 20 | Claude Opus 5 (High) | anthropic | 1656.7 | votes=26934；license=Proprietary；variance=7.24 |
| 21 | Muse Spark 1.3 (Max) | meta | 1655.1 | votes=12177；license=Proprietary；variance=12.79 |
| 22 | Muse Wonder (Max) | meta | 1647.4 | votes=5296；license=Proprietary；variance=22.91 |
| 23 | Inkling 2 Small | thinky | 1647.1 | votes=990；license=Apache 2.0；variance=98.38 |
| 24 | Grok 4.7 (xHigh) | xai | 1640.7 | votes=8186；license=Proprietary；variance=16.35 |
| 25 | MiMo-V2.6-Flash | xiaomi | 1638.1 | votes=8944；license=MIT；variance=15.52 |
| 26 | Hy4 preview | tencent | 1631.7 | votes=4601；license=Apache 2.0；variance=24.92 |
| 27 | Claude Fable 5 (High) | anthropic | 1625.4 | votes=16988；license=Proprietary；variance=9.30 |
| 28 | MiMo-V2.6-Pro | xiaomi | 1625.0 | votes=8846；license=MIT；variance=15.24 |
| 29 | Qwen3.8-Flash-Next | alibaba | 1623.7 | votes=11380；license=qwen-community-1.0；variance=13.11 |
| 30 | GLM-5.3 (Max) | zai | 1622.5 | votes=12695；license=MIT；variance=12.20 |
| … | *（本榜共 156 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 网页开发·网页开发·HTML

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=webdev, category=webdev-html, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 155 个模型，本表取 rank 最小的 155 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-6.1 Sol (Max) | openai | 1794.2 | votes=947；license=Proprietary；variance=152.56 |
| 2 | GPT-6 Astra (Max) | openai | 1786.1 | votes=1611；license=Proprietary；variance=94.97 |
| 3 | Gemini 4 Carbon (High) | google | 1769.8 | votes=217；license=Proprietary；variance=704.03 |
| 4 | Claude Sonnet 5.5 (xHigh) | anthropic | 1753.0 | votes=794；license=Proprietary；variance=175.20 |
| 5 | Gemini 4 Hydrogen (High) | google | 1743.4 | votes=264；license=Proprietary；variance=435.37 |
| 6 | GPT-6.1 Terra (Max) | openai | 1740.3 | votes=679；license=Proprietary；variance=186.76 |
| 7 | Claude Fable 5.2 (xHigh) | anthropic | 1738.4 | votes=200；license=Proprietary；variance=564.32 |
| 8 | Claude Opus 5.5 (Max) | anthropic | 1727.1 | votes=204；license=Proprietary；variance=538.33 |
| 9 | Muse Wonder Full (Max) | meta | 1723.1 | votes=263；license=Proprietary；variance=441.91 |
| 10 | Claude Sonnet 5.5 (High) | anthropic | 1708.7 | votes=1175；license=Proprietary；variance=107.90 |
| 11 | DeepSeek-V4.1-Flash-20261017 (Max) | deepseek | 1696.2 | votes=2351；license=MIT；variance=54.19 |
| 12 | Kimi K3.1 Pro (Max) | moonshot | 1688.8 | votes=934；license=Kimi K3.1 Pro License；variance=129.30 |
| 13 | GPT-6 Sol (Max) | openai | 1684.1 | votes=1264；license=Proprietary；variance=98.68 |
| 14 | Claude Fable 5.1 (Max) | anthropic | 1680.6 | votes=1149；license=Proprietary；variance=106.07 |
| 15 | Claude Opus 5 (Max) | anthropic | 1679.3 | votes=2488；license=Proprietary；variance=51.93 |
| 16 | Inkling 2 Small | thinky | 1661.2 | votes=130；license=Apache 2.0；variance=787.16 |
| 17 | Muse Wonder (Max) | meta | 1660.8 | votes=789；license=Proprietary；variance=137.20 |
| 18 | Gemini 4 Argon (High) | google | 1657.4 | votes=410；license=Proprietary；variance=270.88 |
| 19 | Qwen3.8-Max (0902) | alibaba | 1654.1 | votes=4068；license=Proprietary；variance=34.69 |
| 20 | Muse Spark 1.3 (Max) | meta | 1653.4 | votes=1680；license=Proprietary；variance=68.29 |
| 21 | Claude Opus 5 (High) | anthropic | 1650.3 | votes=3824；license=Proprietary；variance=33.61 |
| 22 | Claude Fable 5 (High) | anthropic | 1649.1 | votes=2351；license=Proprietary；variance=51.01 |
| 23 | Kimi K3 (Max) | moonshot | 1640.1 | votes=3128；license=Kimi K3 license；variance=40.31 |
| 24 | MiMo-V2.6-Flash | xiaomi | 1636.7 | votes=1432；license=MIT；variance=80.59 |
| 25 | Grok 4.7 (xHigh) | xai | 1634.2 | votes=1339；license=Proprietary；variance=90.30 |
| 26 | Qwen3.8-Max | alibaba | 1627.7 | votes=417；license=Proprietary；variance=293.64 |
| 27 | Hy4 preview | tencent | 1624.6 | votes=675；license=Apache 2.0；variance=163.37 |
| 28 | MiMo-V2.6-Pro | xiaomi | 1622.4 | votes=1352；license=MIT；variance=83.44 |
| 29 | U2 Flash | unisound | 1621.3 | votes=277；license=Proprietary；variance=437.55 |
| 30 | Muse Ember (Max) | meta | 1621.3 | votes=205；license=Proprietary；variance=495.54 |
| … | *（本榜共 155 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 网页开发·网页开发·React

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-11　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=webdev, category=webdev-react, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 140 个模型，本表取 rank 最小的 140 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.2 (xHigh) | anthropic | 1915.3 | votes=737；license=Proprietary；variance=228.94 |
| 2 | Claude Opus 5.5 (Max) | anthropic | 1868.3 | votes=2885；license=Proprietary；variance=56.59 |
| 3 | Claude Sonnet 5.5 (xHigh) | anthropic | 1822.3 | votes=3783；license=Proprietary；variance=39.99 |
| 4 | Gemini 4 Carbon (High) | google | 1792.3 | votes=1551；license=Proprietary；variance=86.48 |
| 5 | Claude Fable 5.1 (Max) | anthropic | 1787.5 | votes=6539；license=Proprietary；variance=24.52 |
| 6 | GPT-6 Astra (Max) | openai | 1775.8 | votes=5137；license=Proprietary；variance=29.27 |
| 7 | Claude Sonnet 5.5 (High) | anthropic | 1750.4 | votes=5140；license=Proprietary；variance=27.19 |
| 8 | GPT-6.1 Sol (Max) | openai | 1746.9 | votes=3524；license=Proprietary；variance=37.36 |
| 9 | Muse Wonder Full (Max) | meta | 1741.5 | votes=1272；license=Proprietary；variance=89.17 |
| 10 | Gemini 4 Hydrogen (High) | google | 1724.1 | votes=1296；license=Proprietary；variance=85.90 |
| 11 | Claude Opus 5 (Max) | anthropic | 1713.0 | votes=12656；license=Proprietary；variance=13.40 |
| 12 | Gemini 4 Argon (High) | google | 1702.4 | votes=3396；license=Proprietary；variance=35.69 |
| 13 | Kimi K3.1 Pro (Max) | moonshot | 1699.4 | votes=3156；license=Kimi K3.1 Pro License；variance=37.20 |
| 14 | Qwen3.8-Max (0902) | alibaba | 1697.5 | votes=13566；license=Proprietary；variance=13.68 |
| 15 | Qwen3.8-Max | alibaba | 1679.0 | votes=2442；license=Proprietary；variance=53.29 |
| 16 | Claude Opus 5 (High) | anthropic | 1678.5 | votes=17580；license=Proprietary；variance=10.14 |
| 17 | DeepSeek-V4.1-Flash-20261017 (Max) | deepseek | 1674.9 | votes=8865；license=MIT；variance=15.89 |
| 18 | GPT-6 Sol (Max) | openai | 1674.7 | votes=4512；license=Proprietary；variance=27.46 |
| 19 | Kimi K3 (Max) | moonshot | 1672.3 | votes=14765；license=Kimi K3 license；variance=11.59 |
| 20 | Muse Spark 1.3 (Max) | meta | 1668.7 | votes=7829；license=Proprietary；variance=17.76 |
| 21 | GPT-6.1 Terra (Max) | openai | 1664.0 | votes=2499；license=Proprietary；variance=45.29 |
| 22 | Grok 4.7 (xHigh) | xai | 1662.3 | votes=5030；license=Proprietary；variance=24.63 |
| 23 | Inkling 2 Small | thinky | 1660.0 | votes=639；license=Apache 2.0；variance=159.68 |
| 24 | MiMo-V2.6-Flash | xiaomi | 1654.1 | votes=5560；license=MIT；variance=22.78 |
| 25 | Qwen3.8-Flash-Next | alibaba | 1653.3 | votes=7201；license=qwen-community-1.0；variance=18.87 |
| 26 | Hy4 preview | tencent | 1652.9 | votes=2948；license=Apache 2.0；variance=38.49 |
| 27 | Muse Wonder (Max) | meta | 1650.3 | votes=3339；license=Proprietary；variance=35.46 |
| 28 | GLM-5.3 (Max) | zai | 1642.0 | votes=8151；license=MIT；variance=17.24 |
| 29 | MiMo-V2.6-Pro | xiaomi | 1637.0 | votes=5610；license=MIT；variance=21.75 |
| 30 | Claude Fable 5 (High) | anthropic | 1632.4 | votes=11763；license=Proprietary；variance=12.49 |
| … | *（本榜共 140 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 网页开发·图生网页

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-10　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=webdev, category=image_to_webdev, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 65 个模型，本表取 rank 最小的 65 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 5.5 (Max) | anthropic | 1751.9 | votes=1240；license=Proprietary；variance=95.76 |
| 2 | Claude Sonnet 5.5 (xHigh) | anthropic | 1744.1 | votes=2376；license=Proprietary；variance=51.13 |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1723.6 | votes=3497；license=Proprietary；variance=35.52 |
| 4 | GPT-6 Astra (Max) | openai | 1722.1 | votes=3947；license=Proprietary；variance=33.00 |
| 5 | GPT-6.1 Sol (Max) | openai | 1695.9 | votes=2750；license=Proprietary；variance=43.41 |
| 6 | Claude Opus 5 (Max) | anthropic | 1663.9 | votes=5032；license=Proprietary；variance=23.59 |
| 7 | GPT-6 Sol (Max) | openai | 1655.5 | votes=3731；license=Proprietary；variance=30.05 |
| 8 | Qwen3.8-Max (0902) | alibaba | 1638.2 | votes=1083；license=Proprietary；variance=93.92 |
| 9 | Muse Spark 1.3 (Max) | meta | 1637.4 | votes=6498；license=Proprietary；variance=19.39 |
| 10 | Claude Fable 5 (High) | anthropic | 1620.5 | votes=6110；license=Proprietary；variance=19.48 |
| 11 | Qwen3.8-Max | alibaba | 1615.5 | votes=4018；license=Proprietary；variance=26.95 |
| 12 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1610.4 | votes=729；license=MIT；variance=132.56 |
| 13 | DeepSeek-V4.1-Flash-20261017 (Max) | deepseek | 1609.2 | votes=3881；license=MIT；variance=28.40 |
| 14 | Grok 4.6 (High) | xai | 1607.1 | votes=4024；license=Proprietary；variance=27.04 |
| 15 | GPT-5.6 Sol (xHigh, Codex Harness) | openai | 1606.4 | votes=5368；license=Proprietary；variance=21.37 |
| 16 | Gemini 3.7 Flash (High) | google | 1600.3 | votes=2985；license=Proprietary；variance=34.96 |
| 17 | Muse Spark 1.3 (xHigh) | meta | 1598.2 | votes=3366；license=Proprietary；variance=32.16 |
| 18 | MiMo-V2.6-Pro | xiaomi | 1596.7 | votes=3653；license=MIT；variance=30.21 |
| 19 | Gemini 3.8 Flash (High) | google | 1593.7 | votes=3293；license=Proprietary；variance=32.94 |
| 20 | MiMo-V2.6-Flash | xiaomi | 1593.2 | votes=3318；license=MIT；variance=31.70 |
| 21 | Grok 4.7 (xHigh) | xai | 1588.8 | votes=1986；license=Proprietary；variance=50.88 |
| 22 | Kimi K3 (Max) | moonshot | 1586.0 | votes=4678；license=Kimi K3 license；variance=23.97 |
| 23 | GLM-5.3-Flash | zai | 1582.3 | votes=7909；license=MIT；variance=17.00 |
| 24 | Claude Opus 4.7 (High) | anthropic | 1579.5 | votes=6752；license=Proprietary；variance=22.44 |
| 25 | Qwen3.8-27B | alibaba | 1574.4 | votes=7985；license=Apache 2.0；variance=15.98 |
| 26 | GPT-6 Luna (Max) | openai | 1565.9 | votes=7382；license=Proprietary；variance=17.44 |
| 27 | Claude Opus 4.7 | anthropic | 1562.2 | votes=7312；license=Proprietary；variance=21.09 |
| 28 | Grok 4.5 | xai | 1561.6 | votes=4561；license=Proprietary；variance=23.39 |
| 29 | Step 5 Preview (High) | stepfun | 1551.4 | votes=4207；license=Proprietary；variance=27.91 |
| 30 | Gemini 3.6 Flash (High) | google | 1544.9 | votes=1744；license=Proprietary；variance=55.21 |
| … | *（本榜共 65 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 图像编辑·综合

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-12　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=image_edit, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 64 个模型，本表取 rank 最小的 64 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-Image-2.5 Sunburst | openai | 1518.6 | votes=131648；license=Proprietary；variance=5.52 |
| 2 | GPT-Image-2.5 Flare | openai | 1484.0 | votes=128720；license=Proprietary；variance=4.99 |
| 3 | GPT-Image-2.6 Sunburst (Medium) | openai | 1476.5 | votes=3493；license=Proprietary；variance=28.98 |
| 4 | MAI-Image-2.7-Preview | microsoft-ai | 1471.4 | votes=27340；license=Proprietary；variance=9.97 |
| 5 | GPT-Image-2 (Medium) | openai | 1461.6 | votes=364695；license=Proprietary；variance=2.35 |
| 6 | GPT-Image-2.6 Flare (Medium) | openai | 1460.2 | votes=3534；license=Proprietary；variance=28.20 |
| 7 | Grok Imagine Image 2.0 | xai | 1437.2 | votes=33892；license=Proprietary；variance=8.65 |
| 8 | MAI-Image-2.6 | microsoft-ai | 1427.5 | votes=82766；license=Proprietary；variance=5.68 |
| 9 | Gemini Nano Banana 2.1 | google | 1427.3 | votes=12057；license=Proprietary；variance=9.26 |
| 10 | Grok Imagine Image 2.0 (20260801) | xai | 1417.9 | votes=134617；license=Proprietary；variance=4.52 |
| 11 | Krea 3 Ultra | krea | 1411.6 | votes=2616；license=Proprietary；variance=34.90 |
| 12 | Muse Image | meta | 1400.8 | votes=204077；license=Proprietary；variance=3.63 |
| 13 | MAI-Image-2.5 | microsoft-ai | 1400.4 | votes=183296；license=Proprietary；variance=3.68 |
| 14 | Seedream 5.0 Pro | bytedance | 1391.8 | votes=349293；license=Proprietary；variance=2.66 |
| 15 | Grok Imagine Image (Quality, 20260519) | xai | 1391.2 | votes=37087；license=Proprietary；variance=8.32 |
| 16 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1390.7 | votes=682239；license=Proprietary；variance=1.70 |
| 17 | ChatGPT Image Latest (High Fidelity, 20251216) | openai | 1387.6 | votes=657370；license=Proprietary；variance=1.84 |
| 18 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1386.9 | votes=268281；license=Proprietary；variance=2.51 |
| 19 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1384.8 | votes=532464；license=Proprietary；variance=2.16 |
| 20 | Reve 2.1 | reve | 1372.8 | votes=19875；license=Proprietary；variance=9.84 |
| 21 | GPT-Image-1.5 (High Fidelity) | openai | 1367.2 | votes=682205；license=Proprietary；variance=1.76 |
| 22 | Qwen-Image-2.1 | alibaba | 1363.4 | votes=37959；license=qwen-research；variance=9.86 |
| 23 | Reve 2.0 | reve | 1359.2 | votes=18604；license=Proprietary；variance=11.10 |
| 24 | MiniMax H3-Image | minimax | 1358.9 | votes=5129；license=minimax-h3-image-community-license-agreement；variance=20.96 |
| 25 | Ideogram 4.5 | ideogram | 1347.2 | votes=110249；license=Proprietary；variance=4.81 |
| 26 | UNI-1.1 Max | luma-ai | 1333.2 | votes=42191；license=Proprietary；variance=6.35 |
| 27 | Grok Imagine Image | xai | 1328.4 | votes=847359；license=Proprietary；variance=1.50 |
| 28 | UNI-1.1 | luma-ai | 1315.7 | votes=248038；license=Proprietary；variance=2.67 |
| 29 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1312.8 | votes=63104；license=Proprietary；variance=6.01 |
| 30 | Qwen-Image-2.0-Pro (2026-06-22) | alibaba | 1302.7 | votes=54559；license=Proprietary；variance=5.76 |
| … | *（本榜共 64 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 图像编辑·多图编辑

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-12　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=image_edit, category=multi_image_edit, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 47 个模型，本表取 rank 最小的 47 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-Image-2.5 Sunburst | openai | 1525.4 | votes=66115；license=Proprietary；variance=7.25 |
| 2 | GPT-Image-2.5 Flare | openai | 1475.3 | votes=65288；license=Proprietary；variance=6.15 |
| 3 | GPT-Image-2 (Medium) | openai | 1454.5 | votes=163495；license=Proprietary；variance=3.32 |
| 4 | GPT-Image-2.6 Flare (Medium) | openai | 1439.1 | votes=4037；license=Proprietary；variance=21.89 |
| 5 | Gemini Nano Banana 2.1 | google | 1431.3 | votes=9624；license=Proprietary；variance=11.36 |
| 6 | Krea 3 Ultra | krea | 1429.6 | votes=11428；license=Proprietary；variance=13.08 |
| 7 | Seedream 5.0 Pro | bytedance | 1412.0 | votes=114578；license=Proprietary；variance=3.88 |
| 8 | Muse Image | meta | 1398.7 | votes=126209；license=Proprietary；variance=4.36 |
| 9 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1372.0 | votes=140618；license=Proprietary；variance=3.19 |
| 10 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1365.6 | votes=293640；license=Proprietary；variance=4.53 |
| 11 | MiniMax H3-Image | minimax | 1365.2 | votes=6318；license=minimax-h3-image-community-license-agreement；variance=18.12 |
| 12 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1363.7 | votes=278982；license=Proprietary；variance=2.62 |
| 13 | ChatGPT Image Latest (High Fidelity, 20251216) | openai | 1350.7 | votes=274463；license=Proprietary；variance=2.60 |
| 14 | Reve 2.0 | reve | 1345.8 | votes=9922；license=Proprietary；variance=13.49 |
| 15 | GPT-Image-1.5 (High Fidelity) | openai | 1341.7 | votes=245927；license=Proprietary；variance=2.76 |
| 16 | Ideogram 4.5 | ideogram | 1333.5 | votes=21213；license=Proprietary；variance=8.28 |
| 17 | UNI-1.1 Max | luma-ai | 1307.6 | votes=21250；license=Proprietary；variance=7.38 |
| 18 | Seedream 4.5 | bytedance | 1289.7 | votes=621737；license=Proprietary；variance=1.78 |
| 19 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1289.6 | votes=28305；license=Proprietary；variance=6.65 |
| 20 | Wan 2.7 Image Pro | alibaba | 1289.5 | votes=17521；license=Proprietary；variance=7.47 |
| 21 | UNI-1.1 | luma-ai | 1286.9 | votes=110879；license=Proprietary；variance=3.49 |
| 22 | Wan 2.7 Image | alibaba | 1279.5 | votes=18783；license=Proprietary；variance=6.90 |
| 23 | Seedream 5.0 Lite | bytedance | 1266.0 | votes=400791；license=Proprietary；variance=2.08 |
| 24 | Reve v1.1 | reve | 1261.5 | votes=264799；license=Proprietary；variance=3.69 |
| 25 | Kling Image O1 | kling | 1253.2 | votes=47150；license=Proprietary；variance=6.13 |
| 26 | FLUX.2 [max] | bfl | 1250.0 | votes=142291；license=Proprietary；variance=4.58 |
| 27 | FLUX.2 [pro] | bfl | 1240.1 | votes=265067；license=Proprietary；variance=2.58 |
| 28 | FLUX.2 [flex] | bfl | 1234.5 | votes=131159；license=Proprietary；variance=4.78 |
| 29 | Gemini 2.5 Flash Image Preview (nano-banana) | google | 1234.5 | votes=4700657；license=Proprietary；variance=1.51 |
| 30 | Reve v1 | reve | 1224.0 | votes=547205；license=Proprietary；variance=19.32 |
| … | *（本榜共 47 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 图像编辑·智能体式

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-12　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=image_edit, category=agentic, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 24 个模型，本表取 rank 最小的 24 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-Image-2.5 Sunburst | openai | 1539.0 | votes=7472；license=Proprietary；variance=37.31 |
| 2 | GPT-Image-2.5 Flare | openai | 1489.4 | votes=7239；license=Proprietary；variance=35.51 |
| 3 | MAI-Image-2.7-Preview | microsoft-ai | 1462.5 | votes=2158；license=Proprietary；variance=75.78 |
| 4 | GPT-Image-2 (Medium) | openai | 1458.1 | votes=6850；license=Proprietary；variance=34.45 |
| 5 | Grok Imagine Image 2.0 | xai | 1427.0 | votes=1899；license=Proprietary；variance=74.30 |
| 6 | MAI-Image-2.6 | microsoft-ai | 1418.0 | votes=3488；license=Proprietary；variance=47.62 |
| 7 | Seedream 5.0 Pro | bytedance | 1410.0 | votes=7571；license=Proprietary；variance=29.17 |
| 8 | Grok Imagine Image 2.0 (20260801) | xai | 1409.2 | votes=8000；license=Proprietary；variance=28.42 |
| 9 | ChatGPT Image Latest (High Fidelity, 20251216) | openai | 1405.3 | votes=4678；license=Proprietary；variance=39.62 |
| 10 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1404.6 | votes=5243；license=Proprietary；variance=36.39 |
| 11 | Muse Image | meta | 1387.4 | votes=6293；license=Proprietary；variance=31.19 |
| 12 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1375.0 | votes=5105；license=Proprietary；variance=35.75 |
| 13 | Qwen-Image-2.1 | alibaba | 1358.7 | votes=2037；license=qwen-research；variance=67.73 |
| 14 | GPT-Image-1.5 (High Fidelity) | openai | 1357.7 | votes=4762；license=Proprietary；variance=38.16 |
| 15 | MiniMax H3-Image | minimax | 1347.8 | votes=352；license=minimax-h3-image-community-license-agreement；variance=340.72 |
| 16 | Grok Imagine Image | xai | 1312.7 | votes=10700；license=Proprietary；variance=24.31 |
| 17 | Ideogram 4.5 | ideogram | 1306.7 | votes=7727；license=Proprietary；variance=28.17 |
| 18 | UNI-1.1 | luma-ai | 1295.8 | votes=3930；license=Proprietary；variance=43.62 |
| 19 | Seedream 4.5 | bytedance | 1287.3 | votes=10103；license=Proprietary；variance=24.99 |
| 20 | Gemini 2.5 Flash Image Preview (nano-banana) | google | 1286.2 | votes=10760；license=Proprietary；variance=23.48 |
| 21 | Seedream 5.0 Lite | bytedance | 1285.0 | votes=7123；license=Proprietary；variance=30.58 |
| 22 | Wan 2.5 Preview | alibaba | 1217.0 | votes=507；license=Proprietary；variance=276.66 |
| 23 | FLUX.2 [pro] | bfl | 1210.3 | votes=4453；license=Proprietary；variance=44.83 |
| 24 | Wan 2.6 Image | alibaba | 1193.5 | votes=4721；license=Proprietary；variance=44.37 |

---

### LMArena 图像编辑·多图编辑·智能体式

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-12　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=image_edit, category=multi_image_edit_agentic, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 18 个模型，本表取 rank 最小的 18 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-Image-2.5 Sunburst | openai | 1546.4 | votes=6591；license=Proprietary；variance=50.95 |
| 2 | GPT-Image-2 (Medium) | openai | 1486.6 | votes=6120；license=Proprietary；variance=45.71 |
| 3 | GPT-Image-2.5 Flare | openai | 1481.0 | votes=6492；license=Proprietary；variance=45.28 |
| 4 | Seedream 5.0 Pro | bytedance | 1426.8 | votes=7427；license=Proprietary；variance=36.56 |
| 5 | Muse Image | meta | 1406.7 | votes=5170；license=Proprietary；variance=41.36 |
| 6 | Krea 3 Ultra | krea | 1400.6 | votes=1413；license=Proprietary；variance=103.69 |
| 7 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1392.3 | votes=7368；license=Proprietary；variance=34.90 |
| 8 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1388.8 | votes=4553；license=Proprietary；variance=44.90 |
| 9 | ChatGPT Image Latest (High Fidelity, 20251216) | openai | 1369.5 | votes=5588；license=Proprietary；variance=40.73 |
| 10 | GPT-Image-1.5 (High Fidelity) | openai | 1359.0 | votes=3944；license=Proprietary；variance=48.09 |
| 11 | MiniMax H3-Image | minimax | 1350.5 | votes=762；license=minimax-h3-image-community-license-agreement；variance=161.80 |
| 12 | Ideogram 4.5 | ideogram | 1320.2 | votes=1952；license=Proprietary；variance=82.58 |
| 13 | Seedream 4.5 | bytedance | 1281.7 | votes=9679；license=Proprietary；variance=34.92 |
| 14 | UNI-1.1 | luma-ai | 1278.8 | votes=2793；license=Proprietary；variance=58.28 |
| 15 | Seedream 5.0 Lite | bytedance | 1248.1 | votes=10577；license=Proprietary；variance=35.23 |
| 16 | Gemini 2.5 Flash Image Preview (nano-banana) | google | 1226.6 | votes=10655；license=Proprietary；variance=35.44 |
| 17 | FLUX.2 [pro] | bfl | 1180.9 | votes=3618；license=Proprietary；variance=60.51 |
| 18 | Wan 2.6 Image | alibaba | 1168.5 | votes=3637；license=Proprietary；variance=61.69 |

---

### LMArena 文生图·综合

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-12　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_to_image, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 85 个模型，本表取 rank 最小的 85 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-Image-2.5 Sunburst | openai | 1428.7 | votes=63818；license=Proprietary；variance=6.82 |
| 2 | GPT-Image-2.6 Sunburst (Medium) | openai | 1405.6 | votes=2697；license=Proprietary；variance=46.75 |
| 3 | GPT-Image-2.5 Flare | openai | 1398.2 | votes=63120；license=Proprietary；variance=6.40 |
| 4 | GPT-Image-2.6 Flare (Medium) | openai | 1383.5 | votes=2532；license=Proprietary；variance=45.32 |
| 5 | GPT-Image-2 (Medium) | openai | 1381.7 | votes=108559；license=Proprietary；variance=3.80 |
| 6 | MAI-Image-2.6 | microsoft-ai | 1329.9 | votes=41413；license=Proprietary；variance=6.59 |
| 7 | Gemini Nano Banana 2.1 | google | 1327.5 | votes=4961；license=Proprietary；variance=21.60 |
| 8 | Grok Imagine Image 2.0 | xai | 1317.9 | votes=9919；license=Proprietary；variance=14.50 |
| 9 | Reve 2.1 | reve | 1301.5 | votes=7893；license=Proprietary；variance=15.17 |
| 10 | Grok Imagine Image 2.0 (20260801) | xai | 1287.3 | votes=36215；license=Proprietary；variance=6.87 |
| 11 | Reve 2.0 | reve | 1268.1 | votes=15293；license=Proprietary；variance=10.16 |
| 12 | Muse Image | meta | 1266.2 | votes=59855；license=Proprietary；variance=5.19 |
| 13 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1256.4 | votes=81208；license=Proprietary；variance=3.77 |
| 14 | Qwen-Image-3.0-Pro | alibaba | 1254.1 | votes=10899；license=Proprietary；variance=11.38 |
| 15 | MAI-Image-2.5 | microsoft-ai | 1252.5 | votes=59026；license=Proprietary；variance=4.68 |
| 16 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1249.0 | votes=17125；license=Proprietary；variance=9.60 |
| 17 | Seedream 5.0 Pro | bytedance | 1248.1 | votes=110580；license=Proprietary；variance=3.69 |
| 18 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1245.6 | votes=184749；license=Proprietary；variance=2.38 |
| 19 | GPT-Image-1.5 (High Fidelity) | openai | 1236.0 | votes=169318；license=Proprietary；variance=2.45 |
| 20 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1231.2 | votes=83791；license=Proprietary；variance=6.33 |
| 21 | Qwen-Image-2.1 | alibaba | 1226.9 | votes=17822；license=qwen-research；variance=10.35 |
| 22 | Ideogram 4.0 (Quality) | ideogram | 1198.6 | votes=80995；license=Ideogram Open Model；variance=3.53 |
| 23 | MiniMax H3-Image | minimax | 1197.2 | votes=3277；license=minimax-h3-image-community-license-agreement；variance=29.74 |
| 24 | Qwen-Image-2.0-Pro (2026-06-22) | alibaba | 1190.1 | votes=12657；license=Proprietary；variance=9.17 |
| 25 | UNI-1.1 Max | luma-ai | 1188.4 | votes=13728；license=Proprietary；variance=10.04 |
| 26 | MAI-Image-2 | microsoft-ai | 1182.7 | votes=50391；license=Proprietary；variance=5.48 |
| 27 | UNI-1.1 | luma-ai | 1181.2 | votes=61451；license=Proprietary；variance=4.34 |
| 28 | Recraft V4.1 Utility Pro | recraft | 1169.1 | votes=2564；license=Proprietary；variance=32.19 |
| 29 | Grok Imagine Image | xai | 1168.8 | votes=292090；license=Proprietary；variance=1.79 |
| 30 | Cosmos3-Super-Text2Image (Agentic) | nvidia | 1163.9 | votes=10144；license=OpenMDW-1.1；variance=13.43 |
| … | *（本榜共 85 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文生图·艺术

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-12　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_to_image, category=art, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 85 个模型，本表取 rank 最小的 85 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-Image-2.5 Sunburst | openai | 1411.5 | votes=8915；license=Proprietary；variance=22.53 |
| 2 | GPT-Image-2.6 Sunburst (Medium) | openai | 1400.1 | votes=346；license=Proprietary；variance=346.80 |
| 3 | GPT-Image-2.5 Flare | openai | 1388.4 | votes=8848；license=Proprietary；variance=20.90 |
| 4 | GPT-Image-2.6 Flare (Medium) | openai | 1374.9 | votes=367；license=Proprietary；variance=265.17 |
| 5 | GPT-Image-2 (Medium) | openai | 1373.4 | votes=14151；license=Proprietary；variance=12.63 |
| 6 | MAI-Image-2.6 | microsoft-ai | 1334.2 | votes=5758；license=Proprietary；variance=21.31 |
| 7 | Grok Imagine Image 2.0 | xai | 1332.4 | votes=1175；license=Proprietary；variance=80.98 |
| 8 | Reve 2.1 | reve | 1294.1 | votes=1124；license=Proprietary；variance=77.19 |
| 9 | Gemini Nano Banana 2.1 | google | 1284.1 | votes=730；license=Proprietary；variance=122.79 |
| 10 | MAI-Image-2.5 | microsoft-ai | 1276.4 | votes=8610；license=Proprietary；variance=15.46 |
| 11 | Grok Imagine Image 2.0 (20260801) | xai | 1276.0 | votes=4734；license=Proprietary；variance=23.31 |
| 12 | Reve 2.0 | reve | 1257.8 | votes=2064；license=Proprietary；variance=44.59 |
| 13 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1257.6 | votes=2363；license=Proprietary；variance=37.78 |
| 14 | Seedream 5.0 Pro | bytedance | 1257.2 | votes=15038；license=Proprietary；variance=12.49 |
| 15 | Muse Image | meta | 1256.2 | votes=8155；license=Proprietary；variance=15.76 |
| 16 | Qwen-Image-3.0-Pro | alibaba | 1252.6 | votes=1533；license=Proprietary；variance=54.30 |
| 17 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1241.2 | votes=11208；license=Proprietary；variance=12.47 |
| 18 | Qwen-Image-2.1 | alibaba | 1229.5 | votes=2135；license=qwen-research；variance=42.06 |
| 19 | GPT-Image-1.5 (High Fidelity) | openai | 1224.9 | votes=23458；license=Proprietary；variance=8.53 |
| 20 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1224.8 | votes=25443；license=Proprietary；variance=8.15 |
| 21 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1220.1 | votes=12444；license=Proprietary；variance=19.18 |
| 22 | Ideogram 4.0 (Quality) | ideogram | 1199.8 | votes=11144；license=Ideogram Open Model；variance=12.48 |
| 23 | MiniMax H3-Image | minimax | 1194.7 | votes=462；license=minimax-h3-image-community-license-agreement；variance=198.14 |
| 24 | UNI-1.1 Max | luma-ai | 1190.4 | votes=1954；license=Proprietary；variance=41.90 |
| 25 | UNI-1.1 | luma-ai | 1187.5 | votes=8685；license=Proprietary；variance=14.35 |
| 26 | Cosmos3-Super-Text2Image (Agentic) | nvidia | 1187.0 | votes=1547；license=OpenMDW-1.1；variance=52.84 |
| 27 | Recraft V4.1 Utility Pro | recraft | 1182.5 | votes=381；license=Proprietary；variance=212.05 |
| 28 | Qwen-Image-2.0-Pro (2026-06-22) | alibaba | 1178.4 | votes=1801；license=Proprietary；variance=45.18 |
| 29 | MAI-Image-2 | microsoft-ai | 1176.8 | votes=6154；license=Proprietary；variance=18.96 |
| 30 | Grok Imagine Image | xai | 1175.1 | votes=37882；license=Proprietary；variance=6.78 |
| … | *（本榜共 85 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文生图·写实

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-12　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_to_image, category=photorealistic, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 85 个模型，本表取 rank 最小的 85 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-Image-2.5 Sunburst | openai | 1435.0 | votes=21548；license=Proprietary；variance=15.60 |
| 2 | GPT-Image-2.5 Flare | openai | 1415.6 | votes=20926；license=Proprietary；variance=15.16 |
| 3 | GPT-Image-2.6 Sunburst (Medium) | openai | 1409.7 | votes=964；license=Proprietary；variance=120.52 |
| 4 | GPT-Image-2.6 Flare (Medium) | openai | 1391.3 | votes=870；license=Proprietary；variance=127.74 |
| 5 | GPT-Image-2 (Medium) | openai | 1378.8 | votes=39991；license=Proprietary；variance=7.98 |
| 6 | Gemini Nano Banana 2.1 | google | 1337.6 | votes=1881；license=Proprietary；variance=56.42 |
| 7 | MAI-Image-2.6 | microsoft-ai | 1330.6 | votes=14283；license=Proprietary；variance=13.30 |
| 8 | Grok Imagine Image 2.0 | xai | 1314.1 | votes=3424；license=Proprietary；variance=29.90 |
| 9 | Reve 2.1 | reve | 1303.5 | votes=3155；license=Proprietary；variance=31.40 |
| 10 | Grok Imagine Image 2.0 (20260801) | xai | 1293.3 | votes=12685；license=Proprietary；variance=13.99 |
| 11 | Reve 2.0 | reve | 1276.8 | votes=6298；license=Proprietary；variance=19.00 |
| 12 | Muse Image | meta | 1274.9 | votes=21528；license=Proprietary；variance=9.82 |
| 13 | Seedream 5.0 Pro | bytedance | 1273.0 | votes=41643；license=Proprietary；variance=7.79 |
| 14 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1260.1 | votes=30629；license=Proprietary；variance=7.66 |
| 15 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1259.4 | votes=76722；license=Proprietary；variance=4.76 |
| 16 | Qwen-Image-3.0-Pro | alibaba | 1259.4 | votes=4125；license=Proprietary；variance=25.82 |
| 17 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1258.6 | votes=7062；license=Proprietary；variance=18.58 |
| 18 | MAI-Image-2.5 | microsoft-ai | 1250.8 | votes=22557；license=Proprietary；variance=9.08 |
| 19 | GPT-Image-1.5 (High Fidelity) | openai | 1246.7 | votes=66910；license=Proprietary；variance=5.29 |
| 20 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1239.9 | votes=37483；license=Proprietary；variance=10.84 |
| 21 | Qwen-Image-2.1 | alibaba | 1231.6 | votes=6198；license=qwen-research；variance=19.59 |
| 22 | MiniMax H3-Image | minimax | 1208.2 | votes=1162；license=minimax-h3-image-community-license-agreement；variance=75.79 |
| 23 | Qwen-Image-2.0-Pro (2026-06-22) | alibaba | 1206.5 | votes=5081；license=Proprietary；variance=20.04 |
| 24 | MAI-Image-2 | microsoft-ai | 1202.8 | votes=20437；license=Proprietary；variance=11.02 |
| 25 | Ideogram 4.0 (Quality) | ideogram | 1199.8 | votes=30628；license=Ideogram Open Model；variance=7.58 |
| 26 | UNI-1.1 Max | luma-ai | 1188.1 | votes=5732；license=Proprietary；variance=19.27 |
| 27 | UNI-1.1 | luma-ai | 1182.2 | votes=23426；license=Proprietary；variance=8.15 |
| 28 | Recraft V4.1 Utility Pro | recraft | 1181.6 | votes=997；license=Proprietary；variance=83.29 |
| 29 | Grok Imagine Image | xai | 1176.7 | votes=117097；license=Proprietary；variance=3.77 |
| 30 | Grok Imagine Image Pro | xai | 1169.0 | votes=40123；license=Proprietary；variance=7.26 |
| … | *（本榜共 85 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文生图·人像

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-12　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_to_image, category=portraits, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 85 个模型，本表取 rank 最小的 85 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-Image-2.6 Sunburst (Medium) | openai | 1471.6 | votes=402；license=Proprietary；variance=310.92 |
| 2 | GPT-Image-2.5 Sunburst | openai | 1462.2 | votes=10075；license=Proprietary；variance=24.18 |
| 3 | GPT-Image-2.6 Flare (Medium) | openai | 1446.6 | votes=378；license=Proprietary；variance=336.32 |
| 4 | GPT-Image-2.5 Flare | openai | 1438.8 | votes=9754；license=Proprietary；variance=22.77 |
| 5 | GPT-Image-2 (Medium) | openai | 1426.3 | votes=19898；license=Proprietary；variance=13.34 |
| 6 | MAI-Image-2.6 | microsoft-ai | 1345.0 | votes=7146；license=Proprietary；variance=19.72 |
| 7 | Gemini Nano Banana 2.1 | google | 1337.4 | votes=971；license=Proprietary；variance=105.91 |
| 8 | Grok Imagine Image 2.0 | xai | 1333.6 | votes=1942；license=Proprietary；variance=50.95 |
| 9 | Grok Imagine Image 2.0 (20260801) | xai | 1322.5 | votes=6388；license=Proprietary；variance=20.92 |
| 10 | Reve 2.1 | reve | 1319.0 | votes=1551；license=Proprietary；variance=60.75 |
| 11 | Muse Image | meta | 1288.6 | votes=10794；license=Proprietary；variance=14.59 |
| 12 | Seedream 5.0 Pro | bytedance | 1287.3 | votes=21416；license=Proprietary；variance=11.32 |
| 13 | Qwen-Image-3.0-Pro | alibaba | 1282.3 | votes=2237；license=Proprietary；variance=43.59 |
| 14 | Reve 2.0 | reve | 1282.1 | votes=3107；license=Proprietary；variance=33.63 |
| 15 | GPT-Image-1.5 (High Fidelity) | openai | 1258.4 | votes=32673；license=Proprietary；variance=8.12 |
| 16 | Qwen-Image-2.1 | alibaba | 1257.7 | votes=3329；license=qwen-research；variance=31.33 |
| 17 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1255.1 | votes=40781；license=Proprietary；variance=7.01 |
| 18 | MAI-Image-2.5 | microsoft-ai | 1255.1 | votes=11217；license=Proprietary；variance=12.87 |
| 19 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1254.5 | votes=15728；license=Proprietary；variance=10.90 |
| 20 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1243.4 | votes=3512；license=Proprietary；variance=28.89 |
| 21 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1229.5 | votes=20601；license=Proprietary；variance=15.78 |
| 22 | Qwen-Image-2.0-Pro (2026-06-22) | alibaba | 1214.5 | votes=2457；license=Proprietary；variance=36.08 |
| 23 | MAI-Image-2 | microsoft-ai | 1206.6 | votes=11229；license=Proprietary；variance=15.31 |
| 24 | MiniMax H3-Image | minimax | 1203.0 | votes=550；license=minimax-h3-image-community-license-agreement；variance=155.35 |
| 25 | Ideogram 4.0 (Quality) | ideogram | 1193.0 | votes=16210；license=Ideogram Open Model；variance=10.93 |
| 26 | Grok Imagine Image | xai | 1183.7 | votes=63626；license=Proprietary；variance=5.57 |
| 27 | Cosmos3-Super-Text2Image (Agentic) | nvidia | 1183.5 | votes=2457；license=OpenMDW-1.1；variance=36.59 |
| 28 | UNI-1.1 | luma-ai | 1174.4 | votes=11765；license=Proprietary；variance=12.39 |
| 29 | Recraft V4.1 Utility Pro | recraft | 1171.0 | votes=497；license=Proprietary；variance=165.85 |
| 30 | Grok Imagine Image Pro | xai | 1170.0 | votes=21686；license=Proprietary；variance=11.01 |
| … | *（本榜共 85 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文生图·卡通

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-12　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_to_image, category=cartoon, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 85 个模型，本表取 rank 最小的 85 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-Image-2.6 Sunburst (Medium) | openai | 1463.5 | votes=1143；license=Proprietary；variance=125.12 |
| 2 | GPT-Image-2.5 Sunburst | openai | 1459.5 | votes=24853；license=Proprietary；variance=15.63 |
| 3 | GPT-Image-2.5 Flare | openai | 1425.6 | votes=24928；license=Proprietary；variance=14.51 |
| 4 | GPT-Image-2.6 Flare (Medium) | openai | 1408.1 | votes=1033；license=Proprietary；variance=109.54 |
| 5 | GPT-Image-2 (Medium) | openai | 1403.9 | votes=43317；license=Proprietary；variance=8.13 |
| 6 | Grok Imagine Image 2.0 | xai | 1353.0 | votes=3533；license=Proprietary；variance=30.48 |
| 7 | MAI-Image-2.6 | microsoft-ai | 1348.1 | votes=15921；license=Proprietary；variance=12.82 |
| 8 | Gemini Nano Banana 2.1 | google | 1329.5 | votes=1783；license=Proprietary；variance=57.66 |
| 9 | Reve 2.1 | reve | 1311.8 | votes=3051；license=Proprietary；variance=32.59 |
| 10 | Grok Imagine Image 2.0 (20260801) | xai | 1300.6 | votes=13383；license=Proprietary；variance=13.77 |
| 11 | Qwen-Image-3.0-Pro | alibaba | 1275.9 | votes=4081；license=Proprietary；variance=25.94 |
| 12 | Reve 2.0 | reve | 1274.8 | votes=5790；license=Proprietary；variance=20.65 |
| 13 | Muse Image | meta | 1274.7 | votes=22345；license=Proprietary；variance=9.64 |
| 14 | MAI-Image-2.5 | microsoft-ai | 1269.2 | votes=23206；license=Proprietary；variance=9.08 |
| 15 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1260.8 | votes=30343；license=Proprietary；variance=7.72 |
| 16 | Seedream 5.0 Pro | bytedance | 1260.0 | votes=40037；license=Proprietary；variance=7.99 |
| 17 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1255.8 | votes=6499；license=Proprietary；variance=18.88 |
| 18 | GPT-Image-1.5 (High Fidelity) | openai | 1243.6 | votes=65463；license=Proprietary；variance=5.36 |
| 19 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1243.2 | votes=73356；license=Proprietary；variance=5.01 |
| 20 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1236.5 | votes=33792；license=Proprietary；variance=12.24 |
| 21 | Qwen-Image-2.1 | alibaba | 1231.8 | votes=6068；license=qwen-research；variance=20.21 |
| 22 | Ideogram 4.0 (Quality) | ideogram | 1193.6 | votes=30991；license=Ideogram Open Model；variance=7.45 |
| 23 | UNI-1.1 Max | luma-ai | 1192.2 | votes=5145；license=Proprietary；variance=20.20 |
| 24 | MiniMax H3-Image | minimax | 1190.6 | votes=1291；license=minimax-h3-image-community-license-agreement；variance=69.62 |
| 25 | UNI-1.1 | luma-ai | 1189.8 | votes=22246；license=Proprietary；variance=8.67 |
| 26 | Qwen-Image-2.0-Pro (2026-06-22) | alibaba | 1186.7 | votes=4739；license=Proprietary；variance=21.05 |
| 27 | Cosmos3-Super-Text2Image (Agentic) | nvidia | 1184.9 | votes=3953；license=OpenMDW-1.1；variance=24.22 |
| 28 | MAI-Image-2 | microsoft-ai | 1180.6 | votes=20682；license=Proprietary；variance=11.27 |
| 29 | Recraft V4.1 Utility Pro | recraft | 1177.2 | votes=960；license=Proprietary；variance=90.56 |
| 30 | Cosmos3-Super-Text2Image | nvidia | 1174.7 | votes=6653；license=OpenMDW-1.1；variance=18.16 |
| … | *（本榜共 85 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文生图·3D 建模

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-12　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_to_image, category=3d_modeling, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 85 个模型，本表取 rank 最小的 85 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-Image-2.5 Sunburst | openai | 1416.2 | votes=5979；license=Proprietary；variance=30.56 |
| 2 | GPT-Image-2.6 Sunburst (Medium) | openai | 1401.8 | votes=218；license=Proprietary；variance=587.19 |
| 3 | GPT-Image-2.5 Flare | openai | 1381.9 | votes=5943；license=Proprietary；variance=28.98 |
| 4 | GPT-Image-2 (Medium) | openai | 1364.8 | votes=10238；license=Proprietary；variance=16.72 |
| 5 | GPT-Image-2.6 Flare (Medium) | openai | 1358.9 | votes=228；license=Proprietary；variance=474.64 |
| 6 | Gemini Nano Banana 2.1 | google | 1328.0 | votes=438；license=Proprietary；variance=205.94 |
| 7 | MAI-Image-2.6 | microsoft-ai | 1325.6 | votes=3514；license=Proprietary；variance=32.08 |
| 8 | Grok Imagine Image 2.0 | xai | 1296.1 | votes=679；license=Proprietary；variance=146.52 |
| 9 | Reve 2.1 | reve | 1283.0 | votes=761；license=Proprietary；variance=120.70 |
| 10 | Grok Imagine Image 2.0 (20260801) | xai | 1261.0 | votes=3181；license=Proprietary；variance=32.85 |
| 11 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1259.0 | votes=7522；license=Proprietary；variance=16.43 |
| 12 | Qwen-Image-3.0-Pro | alibaba | 1252.3 | votes=849；license=Proprietary；variance=103.79 |
| 13 | MAI-Image-2.5 | microsoft-ai | 1251.4 | votes=5519；license=Proprietary；variance=20.77 |
| 14 | Seedream 5.0 Pro | bytedance | 1242.9 | votes=9464；license=Proprietary；variance=16.08 |
| 15 | Muse Image | meta | 1235.9 | votes=5126；license=Proprietary；variance=22.18 |
| 16 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1234.1 | votes=17736；license=Proprietary；variance=10.59 |
| 17 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1225.5 | votes=1710；license=Proprietary；variance=50.91 |
| 18 | Reve 2.0 | reve | 1221.9 | votes=1426；license=Proprietary；variance=59.77 |
| 19 | GPT-Image-1.5 (High Fidelity) | openai | 1218.1 | votes=17213；license=Proprietary；variance=10.54 |
| 20 | Qwen-Image-2.1 | alibaba | 1216.6 | votes=1329；license=qwen-research；variance=65.11 |
| 21 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1210.5 | votes=8599；license=Proprietary；variance=22.18 |
| 22 | MiniMax H3-Image | minimax | 1203.4 | votes=262；license=minimax-h3-image-community-license-agreement；variance=359.00 |
| 23 | Qwen-Image-2.0-Pro (2026-06-22) | alibaba | 1195.0 | votes=1234；license=Proprietary；variance=65.02 |
| 24 | MAI-Image-2 | microsoft-ai | 1180.2 | votes=4928；license=Proprietary；variance=22.62 |
| 25 | Cosmos3-Super-Text2Image | nvidia | 1176.3 | votes=1438；license=OpenMDW-1.1；variance=60.21 |
| 26 | Grok Imagine Image | xai | 1176.3 | votes=28020；license=Proprietary；variance=8.03 |
| 27 | Cosmos3-Super-Text2Image (Agentic) | nvidia | 1173.8 | votes=875；license=OpenMDW-1.1；variance=93.50 |
| 28 | UNI-1.1 Max | luma-ai | 1173.4 | votes=1138；license=Proprietary；variance=73.30 |
| 29 | FLUX.2 [flex] | bfl | 1173.2 | votes=15484；license=Proprietary；variance=12.89 |
| 30 | Ideogram 4.0 (Quality) | ideogram | 1173.1 | votes=7078；license=Ideogram Open Model；variance=17.73 |
| … | *（本榜共 85 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文生图·商业设计

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-12　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_to_image, category=commercial_design, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 85 个模型，本表取 rank 最小的 85 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-Image-2.5 Sunburst | openai | 1419.6 | votes=20445；license=Proprietary；variance=15.39 |
| 2 | GPT-Image-2.6 Sunburst (Medium) | openai | 1391.5 | votes=813；license=Proprietary；variance=132.55 |
| 3 | GPT-Image-2 (Medium) | openai | 1386.3 | votes=39835；license=Proprietary；variance=7.82 |
| 4 | GPT-Image-2.5 Flare | openai | 1383.5 | votes=20176；license=Proprietary；variance=14.00 |
| 5 | GPT-Image-2.6 Flare (Medium) | openai | 1372.2 | votes=788；license=Proprietary；variance=124.35 |
| 6 | MAI-Image-2.6 | microsoft-ai | 1333.6 | votes=12585；license=Proprietary；variance=13.97 |
| 7 | Gemini Nano Banana 2.1 | google | 1327.7 | votes=1570；license=Proprietary；variance=60.28 |
| 8 | Grok Imagine Image 2.0 | xai | 1325.3 | votes=2412；license=Proprietary；variance=38.98 |
| 9 | Reve 2.1 | reve | 1315.9 | votes=2848；license=Proprietary；variance=33.93 |
| 10 | Grok Imagine Image 2.0 (20260801) | xai | 1289.5 | votes=11030；license=Proprietary；variance=14.48 |
| 11 | Reve 2.0 | reve | 1279.2 | votes=5918；license=Proprietary；variance=19.69 |
| 12 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1265.4 | votes=26354；license=Proprietary；variance=7.81 |
| 13 | MAI-Image-2.5 | microsoft-ai | 1258.4 | votes=21714；license=Proprietary；variance=9.05 |
| 14 | Muse Image | meta | 1256.1 | votes=18945；license=Proprietary；variance=10.03 |
| 15 | Qwen-Image-3.0-Pro | alibaba | 1256.1 | votes=3507；license=Proprietary；variance=27.31 |
| 16 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1247.7 | votes=6191；license=Proprietary；variance=19.26 |
| 17 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1245.6 | votes=63653；license=Proprietary；variance=4.94 |
| 18 | GPT-Image-1.5 (High Fidelity) | openai | 1237.6 | votes=64934；license=Proprietary；variance=5.09 |
| 19 | Qwen-Image-2.1 | alibaba | 1236.4 | votes=5012；license=qwen-research；variance=20.43 |
| 20 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1235.2 | votes=26901；license=Proprietary；variance=11.88 |
| 21 | Seedream 5.0 Pro | bytedance | 1233.7 | votes=35460；license=Proprietary；variance=7.94 |
| 22 | Ideogram 4.0 (Quality) | ideogram | 1215.4 | votes=26111；license=Ideogram Open Model；variance=7.81 |
| 23 | MiniMax H3-Image | minimax | 1208.2 | votes=1095；license=minimax-h3-image-community-license-agreement；variance=79.19 |
| 24 | UNI-1.1 Max | luma-ai | 1196.5 | votes=5310；license=Proprietary；variance=18.81 |
| 25 | Qwen-Image-2.0-Pro (2026-06-22) | alibaba | 1186.7 | votes=4746；license=Proprietary；variance=19.73 |
| 26 | UNI-1.1 | luma-ai | 1183.1 | votes=21066；license=Proprietary；variance=7.84 |
| 27 | Reve v1.5 | reve | 1182.1 | votes=15121；license=Proprietary；variance=9.17 |
| 28 | MAI-Image-2 | microsoft-ai | 1174.9 | votes=19645；license=Proprietary；variance=10.44 |
| 29 | Grok Imagine Image | xai | 1174.0 | votes=105215；license=Proprietary；variance=3.94 |
| 30 | FLUX.2 [flex] | bfl | 1172.3 | votes=56775；license=Proprietary；variance=6.37 |
| … | *（本榜共 85 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文生图·文字渲染

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-12　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_to_image, category=text_rendering, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 85 个模型，本表取 rank 最小的 85 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-Image-2.5 Sunburst | openai | 1465.0 | votes=19722；license=Proprietary；variance=16.60 |
| 2 | GPT-Image-2.5 Flare | openai | 1430.6 | votes=19452；license=Proprietary；variance=15.32 |
| 3 | GPT-Image-2 (Medium) | openai | 1425.5 | votes=38623；license=Proprietary；variance=8.84 |
| 4 | GPT-Image-2.6 Sunburst (Medium) | openai | 1422.7 | votes=795；license=Proprietary；variance=149.06 |
| 5 | GPT-Image-2.6 Flare (Medium) | openai | 1402.7 | votes=793；license=Proprietary；variance=132.39 |
| 6 | MAI-Image-2.6 | microsoft-ai | 1364.0 | votes=12739；license=Proprietary；variance=14.26 |
| 7 | Gemini Nano Banana 2.1 | google | 1360.3 | votes=1502；license=Proprietary；variance=66.18 |
| 8 | Grok Imagine Image 2.0 | xai | 1346.7 | votes=2557；license=Proprietary；variance=38.25 |
| 9 | Reve 2.1 | reve | 1340.4 | votes=2615；license=Proprietary；variance=37.74 |
| 10 | Grok Imagine Image 2.0 (20260801) | xai | 1325.2 | votes=10818；license=Proprietary；variance=15.33 |
| 11 | Reve 2.0 | reve | 1298.9 | votes=5331；license=Proprietary；variance=22.37 |
| 12 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1292.9 | votes=25355；license=Proprietary；variance=8.35 |
| 13 | Muse Image | meta | 1291.4 | votes=18382；license=Proprietary；variance=10.59 |
| 14 | Qwen-Image-3.0-Pro | alibaba | 1281.9 | votes=3472；license=Proprietary；variance=28.40 |
| 15 | MAI-Image-2.5 | microsoft-ai | 1280.3 | votes=20177；license=Proprietary；variance=9.74 |
| 16 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1273.7 | votes=5641；license=Proprietary；variance=20.98 |
| 17 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1269.9 | votes=59838；license=Proprietary；variance=5.51 |
| 18 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1253.5 | votes=25181；license=Proprietary；variance=14.09 |
| 19 | Seedream 5.0 Pro | bytedance | 1252.8 | votes=34444；license=Proprietary；variance=8.28 |
| 20 | GPT-Image-1.5 (High Fidelity) | openai | 1250.6 | votes=60357；license=Proprietary；variance=5.60 |
| 21 | Qwen-Image-2.1 | alibaba | 1248.8 | votes=4991；license=qwen-research；variance=21.13 |
| 22 | MiniMax H3-Image | minimax | 1233.5 | votes=1019；license=minimax-h3-image-community-license-agreement；variance=89.02 |
| 23 | Ideogram 4.0 (Quality) | ideogram | 1230.7 | votes=25150；license=Ideogram Open Model；variance=8.19 |
| 24 | UNI-1.1 Max | luma-ai | 1217.1 | votes=4679；license=Proprietary；variance=21.31 |
| 25 | UNI-1.1 | luma-ai | 1208.7 | votes=19540；license=Proprietary；variance=8.66 |
| 26 | Qwen-Image-2.0-Pro (2026-06-22) | alibaba | 1201.0 | votes=4257；license=Proprietary；variance=21.80 |
| 27 | Reve v1.5 | reve | 1186.7 | votes=13234；license=Proprietary；variance=10.27 |
| 28 | Grok Imagine Image | xai | 1183.5 | votes=102088；license=Proprietary；variance=4.16 |
| 29 | Grok Imagine Image Pro | xai | 1180.0 | votes=34390；license=Proprietary；variance=8.19 |
| 30 | MAI-Image-2 | microsoft-ai | 1175.7 | votes=19111；license=Proprietary；variance=10.97 |
| … | *（本榜共 85 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 文生图·智能体式

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-12　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_to_image, category=agentic, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 28 个模型，本表取 rank 最小的 28 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-Image-2.5 Sunburst | openai | 1402.7 | votes=11182；license=Proprietary；variance=31.96 |
| 2 | GPT-Image-2.6 Sunburst (Medium) | openai | 1380.4 | votes=207；license=Proprietary；variance=775.53 |
| 3 | GPT-Image-2.5 Flare | openai | 1362.0 | votes=11254；license=Proprietary；variance=28.83 |
| 4 | GPT-Image-2 (Medium) | openai | 1338.7 | votes=3854；license=Proprietary；variance=47.20 |
| 5 | MAI-Image-2.6 | microsoft-ai | 1320.1 | votes=4029；license=Proprietary；variance=42.99 |
| 6 | Grok Imagine Image 2.0 | xai | 1288.9 | votes=1581；license=Proprietary；variance=85.97 |
| 7 | Grok Imagine Image 2.0 (20260801) | xai | 1261.2 | votes=4933；license=Proprietary；variance=36.18 |
| 8 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1257.6 | votes=5038；license=Proprietary；variance=35.58 |
| 9 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1239.0 | votes=3555；license=Proprietary；variance=43.23 |
| 10 | Seedream 5.0 Pro | bytedance | 1238.7 | votes=4952；license=Proprietary；variance=35.47 |
| 11 | GPT-Image-1.5 (High Fidelity) | openai | 1237.6 | votes=1186；license=Proprietary；variance=109.18 |
| 12 | Muse Image | meta | 1230.9 | votes=4336；license=Proprietary；variance=37.86 |
| 13 | Qwen-Image-2.1 | alibaba | 1229.1 | votes=2110；license=qwen-research；variance=64.42 |
| 14 | MiniMax H3-Image | minimax | 1199.4 | votes=467；license=minimax-h3-image-community-license-agreement；variance=270.01 |
| 15 | Grok Imagine Image | xai | 1169.2 | votes=6239；license=Proprietary；variance=31.06 |
| 16 | Krea 2 Turbo | krea | 1167.1 | votes=3372；license=krea-2-community-license；variance=46.59 |
| 17 | Krea 2 Medium | krea | 1166.6 | votes=4663；license=Proprietary；variance=36.99 |
| 18 | Seedream 4.5 | bytedance | 1164.6 | votes=5412；license=Proprietary；variance=31.91 |
| 19 | Wan 2.6 | alibaba | 1149.2 | votes=5724；license=Proprietary；variance=32.80 |
| 20 | Seedream 5.0 Lite | bytedance | 1148.0 | votes=4669；license=Proprietary；variance=37.86 |
| 21 | Ideogram 4.0 (Quality) | ideogram | 1147.9 | votes=4769；license=Ideogram Open Model；variance=37.04 |
| 22 | Krea 2 Large | krea | 1146.3 | votes=3215；license=Proprietary；variance=48.52 |
| 23 | Gemini 2.5 Flash Image Preview (nano-banana) | google | 1139.2 | votes=5283；license=Proprietary；variance=33.15 |
| 24 | FLUX.2 [pro] | bfl | 1136.8 | votes=2944；license=Proprietary；variance=52.48 |
| 25 | UNI-1.1 | luma-ai | 1135.9 | votes=3133；license=Proprietary；variance=50.18 |
| 26 | Wan 2.5 Preview | alibaba | 1132.8 | votes=3237；license=Proprietary；variance=48.71 |
| 27 | Recraft V4 | recraft | 1119.5 | votes=4743；license=Proprietary；variance=38.09 |
| 28 | HiDream-O1-Image | hidream | 1111.7 | votes=2868；license=MIT；variance=54.23 |

---

### LMArena 文生视频·综合

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=text_to_video, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 50 个模型，本表取 rank 最小的 50 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini Omni 1.2 Flash | google | 1540.1 | votes=1714；license=Proprietary；variance=63.50 |
| 2 | Gemini Omni 1.1 Flash | google | 1513.0 | votes=1792；license=Proprietary；variance=61.13 |
| 3 | gemini-omni-flash | google | 1509.4 | votes=46707；license=Proprietary；variance=18.51 |
| 4 | FLUX 3 Video | bfl | 1491.1 | votes=1314；license=Proprietary；variance=75.53 |
| 5 | Grok Imagine Video 1.5 | xai | 1487.5 | votes=1249；license=Proprietary；variance=89.97 |
| 6 | Dreamina Seedance 2.0 (720p) | bytedance | 1483.4 | votes=72137；license=Proprietary；variance=16.15 |
| 7 | Dreamina Seedance 2.5 (720p) | bytedance | 1479.5 | votes=25421；license=Proprietary；variance=17.86 |
| 8 | Wan 3.0 | alibaba | 1476.2 | votes=3060；license=Proprietary；variance=34.76 |
| 9 | SkyReels V4 | skyreel | 1458.7 | votes=1060；license=Proprietary；variance=87.21 |
| 10 | Muse Video | meta | 1457.1 | votes=2225；license=Proprietary；variance=55.21 |
| 11 | MiniMax H3 | minimax | 1455.9 | votes=29257；license=minimax-h3-community-license-agreement；variance=17.28 |
| 12 | HappyHorse 1.0 | aorizon | 1428.7 | votes=22896；license=Proprietary；variance=40.56 |
| 13 | Sora 2 Pro | openai | 1367.0 | votes=55965；license=Proprietary；variance=11.39 |
| 14 | Veo 3.1 (Audio) | google | 1363.4 | votes=13790；license=Proprietary；variance=53.98 |
| 15 | Veo 3.1 (Audio, 1080p) | google | 1362.6 | votes=25636；license=Proprietary；variance=27.04 |
| 16 | Veo 3.1 Fast (Audio) | google | 1361.1 | votes=40278；license=Proprietary；variance=28.31 |
| 17 | Veo 3.1 Fast (Audio, 1080p) | google | 1358.8 | votes=26483；license=Proprietary；variance=25.14 |
| 18 | Veo 3 Fast (Audio) | google | 1347.2 | votes=25277；license=Proprietary；variance=33.18 |
| 19 | Sora 2 | openai | 1342.2 | votes=73992；license=Proprietary；variance=9.53 |
| 20 | Grok Imagine Video (720p) | xai | 1340.9 | votes=190109；license=Proprietary；variance=10.10 |
| 21 | Veo 3 (Audio) | google | 1340.3 | votes=19032；license=Proprietary；variance=41.40 |
| 22 | Wan 2.7 | alibaba | 1336.9 | votes=48517；license=Proprietary；variance=12.74 |
| 23 | Wan 2.6 | alibaba | 1323.5 | votes=75753；license=Proprietary；variance=12.96 |
| 24 | Seedance 1.5 Pro | bytedance | 1256.1 | votes=77992；license=Proprietary；variance=11.62 |
| 25 | Veo 3 | google | 1254.3 | votes=15017；license=Proprietary；variance=32.89 |
| 26 | Veo 3 Fast | google | 1250.5 | votes=15308；license=Proprietary；variance=35.91 |
| 27 | Wan 2.5 Preview | alibaba | 1244.3 | votes=43113；license=Proprietary；variance=19.25 |
| 28 | PixVerse V5.6 | — | 1237.6 | votes=33302；license=Proprietary；variance=28.48 |
| 29 | Runway Gen-4.5 | runway | 1223.1 | votes=65376；license=Proprietary；variance=17.20 |
| 30 | Kling 2.5 Turbo (1080p) | kling | 1219.5 | votes=2110；license=Proprietary；variance=79.32 |
| … | *（本榜共 50 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 图生视频·综合

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-09　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=image_to_video, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 50 个模型，本表取 rank 最小的 50 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini Omni 1.2 Flash | google | 1503.0 | votes=2666；license=Proprietary；variance=36.50 |
| 2 | Dreamina Seedance 2.5 (720p) | bytedance | 1494.1 | votes=42724；license=Proprietary；variance=16.85 |
| 3 | MiniMax H3 | minimax | 1493.4 | votes=121481；license=minimax-h3-community-license-agreement；variance=8.19 |
| 4 | Gemini Omni 1.1 Flash | google | 1487.0 | votes=3725；license=Proprietary；variance=31.67 |
| 5 | Wan 3.0 | alibaba | 1481.8 | votes=3437；license=Proprietary；variance=30.49 |
| 6 | Dreamina Seedance 2.0 (720p) | bytedance | 1480.0 | votes=148231；license=Proprietary；variance=12.86 |
| 7 | SkyReels V4 | skyreel | 1475.3 | votes=1542；license=Proprietary；variance=63.53 |
| 8 | gemini-omni-flash | google | 1462.8 | votes=136190；license=Proprietary；variance=7.94 |
| 9 | HiDream-O1-Video-1.0 | hidream | 1457.9 | votes=25149；license=Proprietary；variance=19.22 |
| 10 | Grok Imagine Video 1.5 (720p) | xai | 1453.3 | votes=197120；license=Proprietary；variance=5.48 |
| 11 | FLUX 3 Video (20260811) | bfl | 1451.4 | votes=84298；license=Proprietary；variance=8.91 |
| 12 | HappyHorse 1.0 | aorizon | 1442.9 | votes=73331；license=Proprietary；variance=27.26 |
| 13 | Wan 2.7 | alibaba | 1427.1 | votes=108756；license=Proprietary；variance=8.50 |
| 14 | Grok Imagine Video (720p) | xai | 1410.9 | votes=624829；license=Proprietary；variance=4.60 |
| 15 | Veo 3.1 (Audio) | google | 1398.6 | votes=25246；license=Proprietary；variance=28.47 |
| 16 | Veo 3.1 (Audio, 1080p) | google | 1388.4 | votes=54737；license=Proprietary；variance=18.74 |
| 17 | Veo 3.1 Fast (Audio) | google | 1386.0 | votes=102572；license=Proprietary；variance=20.25 |
| 18 | Grok Imagine Video (480p) | xai | 1385.4 | votes=19833；license=Proprietary；variance=18.00 |
| 19 | Veo 3.1 Fast (Audio, 1080p) | google | 1372.7 | votes=56047；license=Proprietary；variance=22.67 |
| 20 | Vidu Q3 Pro | shengshu | 1363.2 | votes=38498；license=Proprietary；variance=19.01 |
| 21 | Kling 3.0 Pro | kling | 1353.3 | votes=263258；license=Proprietary；variance=7.53 |
| 22 | Veo 3 (Audio) | google | 1331.3 | votes=32395；license=Proprietary；variance=33.67 |
| 23 | Veo 3 Fast (Audio) | google | 1327.3 | votes=41228；license=Proprietary；variance=23.16 |
| 24 | Wan 2.5 Preview | alibaba | 1321.9 | votes=17048；license=Proprietary；variance=27.71 |
| 25 | Wan 2.6 | alibaba | 1309.1 | votes=141910；license=Proprietary；variance=11.31 |
| 26 | Seedance 1.5 Pro | bytedance | 1306.6 | votes=253015；license=Proprietary；variance=14.17 |
| 27 | PixVerse V5.6 | — | 1299.0 | votes=130475；license=Proprietary；variance=13.98 |
| 28 | Kling 2.6 Pro | kling | 1293.8 | votes=208828；license=Proprietary；variance=15.12 |
| 29 | Kling 2.5 Turbo (1080p) | kling | 1276.2 | votes=3801；license=Proprietary；variance=41.03 |
| 30 | Seedance 1.0 Pro | bytedance | 1273.8 | votes=34021；license=Proprietary；variance=15.85 |
| … | *（本榜共 50 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LMArena 视频编辑·综合

- **指标**：Arena Score (Elo 风格；rating 字段，越高越好)　|　**数据日期**：2026-11-10　|　**来源**：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)
- **口径/说明**：config=video_edit, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 12 个模型，本表取 rank 最小的 12 个

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Wan 3.0 | alibaba | 1423.7 | votes=2062；license=Proprietary；variance=49.63 |
| 2 | Dreamina Seedance 2.5 (720p) | bytedance | 1418.8 | votes=5227；license=Proprietary；variance=37.87 |
| 3 | Gemini Omni 1.2 Flash | google | 1395.6 | votes=1167；license=Proprietary；variance=70.44 |
| 4 | gemini-omni-flash | google | 1380.5 | votes=5052；license=Proprietary；variance=34.73 |
| 5 | MiniMax H3 | minimax | 1378.4 | votes=8385；license=minimax-h3-community-license-agreement；variance=23.57 |
| 6 | Dreamina Seedance 2.0 (720p) | bytedance | 1368.0 | votes=7388；license=Proprietary；variance=29.92 |
| 7 | SkyReels V4 | skyreel | 1363.5 | votes=697；license=Proprietary；variance=114.83 |
| 8 | HappyHorse 1.0 | aorizon | 1305.7 | votes=3253；license=Proprietary；variance=47.16 |
| 9 | Kling O3 Pro | kling | 1265.7 | votes=14611；license=Proprietary；variance=18.20 |
| 10 | Grok Imagine Video | xai | 1249.8 | votes=18726；license=Proprietary；variance=21.63 |
| 11 | Kling O1 Pro | kling | 1189.7 | votes=17696；license=Proprietary；variance=17.64 |
| 12 | Runway Gen-4 Aleph | runway | 1181.6 | votes=10159；license=Proprietary；variance=18.95 |

---

## 三、代码与软件工程能力

### SWE-Arena 编码 Agent 竞技场（Elo）

- **指标**：Elo Score（Bradley-Terry 竞技场评分，无量纲）　|　**数据日期**：2026-10-29　|　**来源**：[SWE-Arena Agent Arena](https://huggingface.co/datasets/SWE-Arena/leaderboard_data)
- **口径/说明**：数据取自仓库根目录 agent_arena.json（HF datasets-server 未为该 repo 建视图，故直接读 raw 文件）。该榜按『编码 Agent/CLI 产品』排名，而非底层模型；Provider 填入 organization 字段。**该榜上就只有 8 个 Agent**（源文件共 8 条记录，已逐条核对），不足 30 个，故为全量收录；rank 直接采用源数据 Rank 列（经查为 1..8 唯一无并列）。raw 文件本身不含时间戳，as_of 取自该 HF 仓库最近更新时间 2026-10-29（最近一次 commit 为 'Add agent_arena.json'）。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini CLI | Google | 1018.1 | website=https://github.com/google-gemini/gemini-cli；win_rate=1；bradley_terry=0.93 |
| 2 | Qwen Code | Alibaba | 1016.0 | website=https://github.com/QwenLM/qwen-code；win_rate=1；bradley_terry=0.03 |
| 3 | Cursor | Cursor | 1015.3 | website=https://cursor.com；win_rate=1；bradley_terry=0.03 |
| 4 | OpenAI Codex | OpenAI | 1009.1 | website=https://github.com/openai/codex；win_rate=0.6；bradley_terry=0.01 |
| 5 | Claude Code | Anthropic | 1004.5 | website=https://github.com/anthropics/claude-code；win_rate=0.5；bradley_terry=0.01 |
| 6 | MiniMax CLI | MiniMax AI | 998.8 | website=https://github.com/MiniMax-AI/cli；win_rate=0.5；bradley_terry=0.01 |
| 7 | Grok CLI | Superagent | 969.5 | website=https://github.com/superagent-ai/grok-cli；win_rate=0；bradley_terry=0 |
| 8 | Kimi Code | Moonshot AI | 968.7 | website=https://www.kimi.com/code；win_rate=0；bradley_terry=0 |

---

### SWE-Arena 代码模型竞技场（Elo）

- **指标**：Elo Score（Bradley-Terry 竞技场评分，无量纲）　|　**数据日期**：2026-10-29　|　**来源**：[SWE-Arena Model Arena](https://huggingface.co/datasets/SWE-Arena/leaderboard_data)
- **口径/说明**：agent_arena.json 的模型侧对应榜，仓库共 23 条记录，全部收录（不足 30 个，故为全量）。**rank 语义说明（重要）**：源数据的 `Rank` 列**不是唯一名次**，而是含并列的分组名次 —— 实测分布为 {1:7, 8:1, 9:12, 21:1, 22:2}（7 个模型并列第 1，12 个并列第 9），故源 Rank 最大值只到 22 而非 23。本表的 `rank` 字段已按**榜单文件自身的展示顺序**重新编号为 1..23；该文件顺序经校验与 Elo 严格非递增一致，即等价于 Elo 降序。源数据的原始并列名次保留在 `extra.source_rank`，未作任何篡改。**可信度提示**：该榜样本量仅 23 条、并列严重、Elo 区间极窄（996~1002，跨度 6 分），区分度很低，不宜作为模型代码能力的强证据，仅供参考。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | MiMo-V2-Flash | Xiaomi | 1002.0 | source_rank=1；win_rate=1.0；bradley_terry=0.0 |
| 2 | Qwen-Plus | Qwen | 1002.0 | source_rank=1；win_rate=1.0；bradley_terry=0.0 |
| 3 | Grok Code Fast 1 | xAI | 1002.0 | source_rank=1；win_rate=1.0；bradley_terry=0.0 |
| 4 | Llama 3.1 70B Instruct | Meta | 1002.0 | source_rank=1；win_rate=1.0；bradley_terry=0.0 |
| 5 | o3 Mini High | OpenAI | 1002.0 | source_rank=1；win_rate=1.0；bradley_terry=0.0 |
| 6 | DeepSeek V3.1 Terminus | DeepSeek | 1002.0 | source_rank=1；win_rate=1.0；bradley_terry=0.0 |
| 7 | Qwen-Turbo | Qwen | 1002.0 | source_rank=1；win_rate=1.0；bradley_terry=0.0 |
| 8 | Qwen VL Max | Qwen | 1000.0 | source_rank=8；win_rate=1.0；bradley_terry=0.0 |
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
| 21 | GPT-5.1-Codex | OpenAI | 998.0 | source_rank=21；win_rate=0.0；bradley_terry=0.0 |
| 22 | GLM 4.7 | Z.AI | 996.0 | source_rank=22；win_rate=0.0；bradley_terry=0.0 |
| 23 | Ministral 3 14B 2512 | Mistral | 996.0 | source_rank=22；win_rate=0.0；bradley_terry=0.0 |

---

### Terminal-Bench 2.0（终端 Agent 任务解决率）

- **指标**：score (0-1) — Terminal-Bench 2.0 任务解决率（89 个任务）　|　**数据日期**：2026-11-03　|　**来源**：[Red Hat Coding Agent Leaderboard](https://huggingface.co/spaces/red-hat-emerging-technologies/coding-agent-leaderboard)
- **口径/说明**：来源为 Red Hat Coding Agent Leaderboard 的 results.csv，其中 'Terminal Bench 2.0' 分组直接评测 terminal-bench/terminal-bench-2（89 tasks）。**注意**：原候选来源 harborframework/terminal-bench-2-leaderboard 取数失败（见 failed_sources），此为独立的第三方实测榜，**不是同一个榜单**，请勿与 tbench.ai 官方榜互相印证。**本表仅 2 条公开记录**：该榜当前只对 Qwen3.6-35B-A3B-NVFP4 一个模型跑了 Terminal-Bench 2.0，且分别在 OpenCode 与 Pi 两个 harness 下各一条；并非取数遗漏或分页截断（源 CSV 该分组实际就只有 2 行，已核验）。因此本表**不足以代表终端 Agent 的完整排名**。 榜单以其自身 metrics.score 降序排名（榜单未给 rank 字段，由本脚本按分数降序编号）。同一模型在不同 harness（Claude Code / OpenCode / Pi / OpenClaw / Codex / Qwen Code）下成绩不同，故按 (benchmark, harness, model) 三元组并列展示，harness 记录在 extra。**行数已核验非漏取**：results.csv 共 96 条数据行，按 benchmark.name 分组计数为 {'SWE-Bench Pro -- Ansible': 30, 'SWE-Bench Verified': 30, 'RH SWE-Bench': 11, 'ITBench AA': 10, 'Shellbench': 7, 'RH SWE-Bench v1.1': 6, 'Terminal Bench 2.0': 2}；本表对应分组共 2 条，已全量收录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.6-35B-A3B-NVFP4 | — | 0.360 | harness=Pi；benchmark=Terminal Bench 2.0；n_tasks=89.0 |
| 2 | Qwen3.6-35B-A3B-NVFP4 | — | 0.303 | harness=OpenCode；benchmark=Terminal Bench 2.0；n_tasks=89.0 |

---

### SWE-Bench Verified（真实 GitHub issue 修复，第三方 harness 实测）

- **指标**：score (0-1) — SWE-Bench Verified 解决率（500 个任务）　|　**数据日期**：2026-11-03　|　**来源**：[Red Hat Coding Agent Leaderboard](https://huggingface.co/spaces/red-hat-emerging-technologies/coding-agent-leaderboard)
- **口径/说明**：来源为 Red Hat Coding Agent Leaderboard 的 results.csv 中 'SWE-Bench Verified' 分组（benchmark repo = SWE-bench/SWE-bench_Verified，500 tasks）。这是第三方 harness 复现榜，与 nvidia/official 榜口径可能不同，请勿直接与官方 SWE-bench 榜数值比较。 榜单以其自身 metrics.score 降序排名（榜单未给 rank 字段，由本脚本按分数降序编号）。同一模型在不同 harness（Claude Code / OpenCode / Pi / OpenClaw / Codex / Qwen Code）下成绩不同，故按 (benchmark, harness, model) 三元组并列展示，harness 记录在 extra。**行数已核验非漏取**：results.csv 共 96 条数据行，按 benchmark.name 分组计数为 {'SWE-Bench Pro -- Ansible': 30, 'SWE-Bench Verified': 30, 'RH SWE-Bench': 11, 'ITBench AA': 10, 'Shellbench': 7, 'RH SWE-Bench v1.1': 6, 'Terminal Bench 2.0': 2}；本表对应分组共 30 条，已全量收录。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.8-27B | — | 0.940 | harness=OpenCode；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 2 | Qwen3.8-27B-FP8 | — | 0.936 | harness=OpenCode；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 3 | Opus 4.8 | — | 0.868 | harness=Claude Code；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 4 | Qwen3.8-27B | — | 0.868 | harness=Claude Code；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 5 | Opus 4.8 | — | 0.834 | harness=OpenCode；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 6 | Qwen3.8-27B-FP8 | — | 0.822 | harness=Claude Code；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 7 | GPT 5.5 - high | — | 0.798 | harness=Codex；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 8 | Sonnet 4.6 | — | 0.796 | harness=Claude Code；benchmark=SWE-Bench Verified |
| 9 | Qwen3.6-27B-FP8 | — | 0.694 | harness=Pi；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 10 | Qwen3.6-27B-FP8 | — | 0.694 | harness=Claude Code；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 11 | Qwen3.8-27B-FP8 | — | 0.660 | harness=Pi；benchmark=SWE-Bench Verified；n_tasks=500.0 |
| 12 | Qwen3.6-35B-A3B-NVFP4 | — | 0.650 | harness=Pi；benchmark=SWE-Bench Verified；n_tasks=500.0 |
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
| 24 | Nemotron-3-Super-120B-NVFP4 | — | 0.410 | harness=OpenCode；benchmark=SWE-Bench Verified；n_tasks=500.0 |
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
| 6 | Qwen3.8-27B-FP8 | — | 0.760 | harness=Pi；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 7 | Qwen3.8-27B | — | 0.708 | harness=Pi；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 8 | Opus 4.8 | — | 0.698 | harness=Claude Code；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 9 | GPT 5.5 - high | — | 0.604 | harness=Codex；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 10 | Qwen3.6-27B-FP8 | — | 0.573 | harness=OpenCode；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 11 | Qwen3.6-27B-FP8 | — | 0.521 | harness=Claude Code；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 12 | Sonnet 4.6 | — | 0.500 | harness=Claude Code；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
| 13 | Qwen3.6-27B-FP8 | — | 0.490 | harness=Pi；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |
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
| 30 | Mistral-Small-4-119B-2603-NVFP4 | — | 0.260 | harness=Claude Code；benchmark=SWE-Bench Pro -- Ansible；n_tasks=96.0 |

---

### CWE-bench v2（安全漏洞修复，公开 100 题）

- **指标**：pass@1 (%) — 单次尝试修复率（pass@4 见 extra）　|　**数据日期**：2026-11-12　|　**来源**：[CWE-bench Leaderboard](https://huggingface.co/spaces/collinear-ai/cwe-bench-leaderboard)
- **口径/说明**：来源为静态 Space 仓库内 results.json（benchmark=CWE-bench v2 (public 100)，tasks=100，rollouts_per_task=4，updated=2026-11-12）。**该榜上就只有 13 个模型**（results.json 的 models 数组共 13 项，已逐条核对，非分页遗漏），不足 30 个，故为全量收录；rank 由本脚本按 pass1 降序编号（源数据未给 rank 字段）。**命名提示**：这是『用大模型修复 CWE 安全漏洞』的评测，属于 AI 安全/代码安全能力，不是通用代码生成能力，引用时请勿与 SWE-bench/代码生成榜混为一谈。organization 源数据未提供，记为 null。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.2 | — | 78.5 | pass4=87.0；cost_usd=7.73；rollouts=400 |
| 2 | Gemini 4 Hydrogen | — | 69.5 | pass4=82.0；cost_usd=2.72；rollouts=400 |
| 3 | Gemini 4 Argon | — | 67.8 | pass4=81.0；cost_usd=3.92；rollouts=400 |
| 4 | Claude Opus 5.5 | — | 67.2 | pass4=78.0；cost_usd=1.83；rollouts=400 |
| 5 | Muse Wonder | — | 64.8 | pass4=79.0；cost_usd=2.54；rollouts=400 |
| 6 | GPT-6 Astra | — | 63.8 | pass4=70.0；cost_usd=3.86；rollouts=400 |
| 7 | DeepSeek V4.1 Flash (1017) | — | 57.0 | pass4=72.0；cost_usd=0.04；rollouts=400 |
| 8 | Grok 4.7 | — | 55.5 | pass4=74.0；cost_usd=2.86；rollouts=400 |
| 9 | Hy4 Preview | — | 52.0 | pass4=68.0；cost_usd=0.42；rollouts=400 |
| 10 | Mistral Large 4 | — | 46.2 | pass4=59.0；cost_usd=0.36；rollouts=400 |
| 11 | Qwen 3.8 Max (0902) | — | 45.0 | pass4=62.0；cost_usd=2.05；rollouts=400 |
| 12 | GLM 5.3 | — | 44.0 | pass4=65.0；cost_usd=0.6；rollouts=400 |
| 13 | Kimi K3.1 Pro | — | 41.5 | pass4=63.0；cost_usd=0.92；rollouts=400 |

---

## 四、语音识别与语音合成

### 语音识别·英文主榜（平均 WER）

- **指标**：Average WER (%)，越低越好　|　**数据日期**：2026-11-06　|　**来源**：[Open ASR Leaderboard](https://huggingface.co/spaces/hf-audio/open_asr_leaderboard)
- **口径/说明**：version_id=latest；show_llm=false；show_proprietary=true；max_size=33.7。榜单共 63 行，取榜面 rank 顺序前 30。rank 取自榜单 Rank 列。score = Average WER (%)，越低越好。extra 中 rtfx/size_b/n_languages/各数据集 WER 列均直接取自榜单；NA/NaN 记为 null。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | zoom/scribe_v2.1_pro | zoom | 4.3 | — |
| 2 | OtterAI/speech-v3.1 | OtterAI | 4.5 | — |
| 3 | microsoft/azure-speech-09-2026 | microsoft | 4.9 | — |
| 4 | p99lab/audrey-0.7 | p99lab | 5.0 | — |
| 5 | modulate/multilingual | modulate | 5.1 | rank_delta=▲1 |
| 6 | elevenlabs/scribe_v2 | elevenlabs | 5.2 | rank_delta=▼1 |
| 7 | reson8/resonant-1 | reson8 | 5.2 | — |
| 8 | sophea/asr-k1 | sophea | 5.3 | — |
| 9 | nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B | nvidia | 5.3 | rtfx=462.09；size_b=33.69 |
| 10 | assemblyai/universal-3-5-pro | assemblyai | 5.4 | rank_delta=▲1 |
| 11 | Qwen/Qwen3-ASR-1.7B-hf | Qwen | 5.4 | rank_delta=▼1；rtfx=819.3；size_b=2.04 |
| 12 | smallestai/pulse | smallestai | 5.7 | — |
| 13 | ibm-granite/granite-speech-5.0-2b | ibm-granite | 5.8 | rtfx=544.52；size_b=2.31 |
| 14 | CohereLabs/cohere-transcribe-03-2026 | CohereLabs | 5.8 | rtfx=902.46；size_b=2.0 |
| 15 | sprag/symphony | sprag | 5.9 | rank_delta=▲4 |
| 16 | HojoAI/Hojo-ASR-V1 | HojoAI | 5.9 | rank_delta=▼1；rtfx=72.37；size_b=5.18 |
| 17 | TheStageAI/thewhisper-large-v3-turbo | TheStageAI | 5.9 | rank_delta=▼1；rtfx=1176.77；size_b=0.8 |
| 18 | Edge0/ARK-ASR-0.6B | Edge0 | 6.0 | rank_delta=▼1；rtfx=660.66；size_b=1.15 |
| 19 | Edge0/ARK-ASR-3B | Edge0 | 6.0 | rank_delta=▲5；rtfx=479.11；size_b=3.75 |
| 20 | openai/gpt-transcribe | openai | 6.0 | rank_delta=▼2 |
| 21 | gladia/solaria-3 | gladia | 6.0 | rank_delta=▼1 |
| 22 | nvidia/parakeet-tdt-0.6b-v2 (fast-gpu-asr) | nvidia | 6.0 | rank_delta=▼1；rtfx=16942.54；size_b=0.6 |
| 23 | nvidia/canary-qwen-2.5b | nvidia | 6.0 | rtfx=861.56；size_b=2.5 |
| 24 | nvidia/parakeet-tdt-0.6b-v2 | nvidia | 6.0 | rank_delta=▲1；rtfx=5987.89；size_b=0.6 |
| 25 | bosonai/higgs-audio-v3-stt | bosonai | 6.0 | rank_delta=▲3；rtfx=109.95；size_b=2.68 |
| 26 | ibm-granite/granite-speech-4.1-2b | ibm-granite | 6.0 | rank_delta=▲4；rtfx=544.94；size_b=2.0 |
| 27 | ibm-granite/granite-speech-5.0-470m-turboctc-nc | ibm-granite | 6.1 | rtfx=20831.46；size_b=0.47 |
| 28 | nvidia/parakeet-tdt-0.6b-v3 (fast-gpu-asr) | nvidia | 6.1 | rank_delta=▼2；rtfx=14125.69；size_b=0.6 |
| 29 | ibm-granite/granite-speech-4.1-2b-nar | ibm-granite | 6.2 | rank_delta=▲5；rtfx=2069.53；size_b=2.0 |
| 30 | nvidia/parakeet-tdt-0.6b-v3 | nvidia | 6.2 | rank_delta=▲1；rtfx=6132.34；size_b=0.6 |

---

### 语音识别·多语言榜（Language averages）

- **指标**：Average WER (%)，越低越好（仅覆盖 9/9 语言的模型有均值）　|　**数据日期**：2026-11-06　|　**来源**：[Open ASR Leaderboard (Multilingual)](https://huggingface.co/spaces/hf-audio/open_asr_leaderboard)
- **⚠️ 注意**：本表有 **23/30** 行在来源榜单上**无指标/无名次**，已与有名次的行分开列出（下方第二张表不构成排名）
- **口径/说明**：端点 /_render_multilingual_combined（zoom="Language averages"，version_id=latest，show_proprietary=true），并另取 9 个单语言榜（每语言一次调用）用于补全排名。**口径说明（重要）**：合并视图仅在模型覆盖全部 9 种语言时才给出 Average WER —— latest 版本 51 行中仅 7 行覆盖 9/9 且有均值/名次，其余 44 行均值与名次均为空（NaN/—），若直接取「榜面前 30」等于按覆盖度而非准确率排序。因此本表 rank 采用：先按合并榜真实名次（1-7），再按覆盖语言数、并以德语榜名次作确定性次序补足到 30 行；即 rank 为**本表展示序号**，非单一榜单原始名次，各行原始名次见 extra.combined_board_rank 与 extra.lang_ranks。score = 合并榜 Average WER (%)，仅有均值的行有值，其余为 null（不自行计算跨语言平均，避免自造指标）；extra.wer_by_lang / extra.lang_ranks 为各单语言榜的真实 WER 与真实名次。单语言榜行数：de=43, fr=42, it=41, es=42, pt=42, hi=33, nl=38, hy=17, en=31。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | elevenlabs/scribe_v2 | elevenlabs | 4.0 | coverage=9/9；lang_ranks={'de': 2, 'fr': 2, 'it': 2, 'es': 2, 'pt': 1, 'hi': 3, 'nl': 2, 'hy': 1, 'en': 2}；wer_by_lang={'de': 2.28, 'fr': 3.28, 'it': 2.51, 'es': 2.32, 'pt': 2.9, 'hi': 8.45, 'nl': 3.26, 'hy': 5.41, 'en': 5.93} |
| 2 | openai/gpt-transcribe | openai | 5.2 | coverage=9/9；lang_ranks={'de': 12, 'fr': 16, 'it': 11, 'es': 9, 'pt': 6, 'hi': 4, 'nl': 10, 'hy': 11, 'en': 11}；wer_by_lang={'de': 2.84, 'fr': 4.82, 'it': 3.48, 'es': 2.74, 'pt': 3.74, 'hi': 8.59, 'nl': 4.32, 'hy': 9.72, 'en': 6.8} |
| 3 | facebook/omniASR-LLM-7B-v2 | facebook | 7.2 | coverage=9/9；lang_ranks={'de': 28, 'fr': 19, 'it': 12, 'es': 20, 'pt': 21, 'hi': 15, 'nl': 32, 'hy': 3, 'en': 26}；wer_by_lang={'de': 4.39, 'fr': 5.25, 'it': 3.61, 'es': 3.38, 'pt': 5.18, 'hi': 14.83, 'nl': 12.34, 'hy': 6.82, 'en': 9.45} |
| 4 | facebook/omniASR-CTC-7B-v2 | facebook | 9.0 | coverage=9/9；lang_ranks={'de': 30, 'fr': 32, 'it': 21, 'es': 32, 'pt': 30, 'hi': 24, 'nl': 23, 'hy': 7, 'en': 31}；wer_by_lang={'de': 5.95, 'fr': 7.57, 'it': 4.67, 'es': 4.43, 'pt': 6.5, 'hi': 22.56, 'nl': 7.32, 'hy': 8.96, 'en': 13.27} |
| 5 | assemblyai/universal-3-5-pro | assemblyai | 9.5 | coverage=9/9；lang_ranks={'de': 3, 'fr': 7, 'it': 7, 'es': 4, 'pt': 3, 'hi': 11, 'nl': 3, 'hy': 15, 'en': 8}；wer_by_lang={'de': 2.42, 'fr': 3.92, 'it': 3.24, 'es': 2.51, 'pt': 3.45, 'hi': 12.45, 'nl': 3.38, 'hy': 47.8, 'en': 6.21} |
| 6 | modulate/multilingual | modulate | 12.0 | coverage=9/9；lang_ranks={'de': 15, 'fr': 9, 'it': 6, 'es': 12, 'pt': 15, 'hi': 29, 'nl': 7, 'hy': 17, 'en': 3}；wer_by_lang={'de': 3.14, 'fr': 4.03, 'it': 3.04, 'es': 2.82, 'pt': 4.9, 'hi': 29.62, 'nl': 4.2, 'hy': 50.64, 'en': 5.96} |
| 7 | openai/whisper-large-v3 | openai | 12.9 | coverage=9/9；lang_ranks={'de': 21, 'fr': 26, 'it': 19, 'es': 19, 'pt': 19, 'hi': 30, 'nl': 11, 'hy': 16, 'en': 21}；wer_by_lang={'de': 4.0, 'fr': 6.24, 'it': 4.51, 'es': 3.35, 'pt': 4.94, 'hi': 29.86, 'nl': 4.43, 'hy': 50.14, 'en': 8.24} |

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
| 1 | inclusionAI/Ming-3.0-tts-0.5B | inclusionAI | 0.7 | average_rtfx=1.17；utmos_en=4.28；size_b=1.48 |
| 2 | hexgrad/Kokoro-82M | hexgrad | 0.7 | average_rtfx=73.96；utmos_en=4.51；size_b=0.08 |
| 3 | sahilmahendrakar/Paradee-8M-v1.0 | sahilmahendrakar | 0.7 | average_rtfx=6.7；utmos_en=4.39；size_b=0.01 |
| 4 | gradium/phonon-31m-en | gradium | 0.7 | average_rtfx=4.16；utmos_en=4.45；size_b=0.04 |
| 5 | gradium/phonon-40m-en | gradium | 0.7 | average_rtfx=3.48；utmos_en=4.45；size_b=0.05 |
| 6 | Supertone/supertonic-3 | Supertone | 0.7 | average_rtfx=56.73；utmos_en=4.45；size_b=0.1 |
| 7 | fishaudio/s2-pro | fishaudio | 0.8 | average_rtfx=0.4；utmos_en=4.44；size_b=4.95 |
| 8 | LiquidAI/LFM3-Audio-2B | LiquidAI | 0.8 | average_rtfx=14.69；utmos_en=4.45；size_b=2.05 |
| 9 | FunAudioLLM/Fun-CosyVoice3-0.5B-2512 (RL) | FunAudioLLM | 0.8 | average_rtfx=2.85；utmos_en=4.2；size_b=0.11 |
| 10 | kyutai/pocket-tts | kyutai | 0.8 | average_rtfx=9.13；utmos_en=4.36；size_b=0.1 |
| 11 | Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice | Qwen | 0.8 | average_rtfx=14.06；utmos_en=4.42；size_b=1.92 |
| 12 | ResembleAI/chatterbox (ChatterboxTTS) | ResembleAI | 0.9 | average_rtfx=2.22；utmos_en=4.4；size_b=0.8 |
| 13 | LiquidAI/LFM2.5-Audio-1.5B | LiquidAI | 0.9 | average_rtfx=1.92；utmos_en=4.34；size_b=1.53 |
| 14 | microsoft/VibeVoice-Realtime-0.5B | microsoft | 0.9 | average_rtfx=2.69；utmos_en=4.46；size_b=1.36 |
| 15 | BreezeBlue/Breeze-TTS-2 | BreezeBlue | 1.0 | average_rtfx=3.3；utmos_en=3.9；size_b=3.47 |
| 16 | k2-fsa/OmniVoice | k2-fsa | 1.1 | average_rtfx=40.99；utmos_en=4.37；size_b=0.81 |
| 17 | nvidia/magpie_tts_multilingual_357m | nvidia | 1.1 | average_rtfx=13.17；utmos_en=4.46；size_b=0.31 |
| 18 | maya-research/maya2-native | maya-research | 1.2 | average_rtfx=106.12；utmos_en=4.14；size_b=2.03 |
| 19 | facebook/seamless-m4t-v2-large | facebook | 1.2 | average_rtfx=172.3；utmos_en=3.99；size_b=1.67 |
| 20 | bosonai/higgs-tts-2-3b-base | bosonai | 1.2 | average_rtfx=17.82；utmos_en=4.36；size_b=5.38 |
| 21 | owensong/Inflect-Micro-v2 | owensong | 1.3 | average_rtfx=91.23；utmos_en=4.4；size_b=0.01 |
| 22 | microsoft/speecht5_tts | microsoft | 1.3 | average_rtfx=119.07；utmos_en=4.26；size_b=0.14 |
| 23 | tencent/AuK | tencent | 1.3 | average_rtfx=6.79；utmos_en=3.87；size_b=1.53 |
| 24 | IndexTeam/IndexTTS-2.5 | IndexTeam | 1.3 | average_rtfx=2.33；utmos_en=3.68；size_b=1.67 |
| 25 | fishaudio/drama-3 | fishaudio | 1.4 | average_rtfx=24.36；utmos_en=4.45；size_b=35.0 |
| 26 | OpenMOSS-Team/MOSS-TTS | OpenMOSS-Team | 1.5 | average_rtfx=3.19；utmos_en=4.25；size_b=8.49 |
| 27 | tencent/AuK-Flash | tencent | 1.6 | average_rtfx=40.64；utmos_en=3.95；size_b=1.53 |
| 28 | Qwen/Qwen3-Omni-30B-A3B-Instruct | Qwen | 1.6 | average_rtfx=11.99；utmos_en=4.44；size_b=35.26 |
| 29 | mistralai/Voxtral-4B-TTS-2603 | mistralai | 1.6 | average_rtfx=45.84；utmos_en=4.28；size_b=4.0 |
| 30 | bosonai/higgs-tts-3-4b | bosonai | 1.9 | average_rtfx=63.55；utmos_en=4.4；size_b=4.65 |

---

## 五、嵌入检索、工具调用与其他专项能力

### 文本嵌入/检索（MTEB 英文任务均值）

- **指标**：Mean task score (0-100)　|　**数据日期**：2026-11-07　|　**来源**：[MTEB / MMTEB Leaderboard](https://huggingface.co/datasets/mteb/results)
- **口径/说明**：聚合口径（可复现）：数据源 dataset mteb/results（8,926,278 行，10 列），经 datasets-server parquet 端点下载 4 个分片后合并。筛选条件：is_public==True 且 score 非空；**剔除速度类任务**（task_name 匹配 GPU/CPU/Speed/Throughput，如 GPUSpeedTask、CPUSpeedTask）——这些任务的 score 是吞吐量(最高约 76860)而非 0–1 质量分，若不剔除会主导均值；并进一步只保留 score 落在 [-0.5, 1.5] 内的记录（剔除越界的非质量指标）。语言过滤：task 的语言列表中包含 'eng-Latn'（英文任务）。算法：对每个模型，取该模型在全部英文任务上的 score 求算术平均（每个 task_name 一行，按 task_name 去重后取均值）；要求该模型覆盖 ≥100 个不同英文任务才进入排名。共 1020 个英文任务参与。分值为 0–100 折算（原始均值 ×100）。注意：这是本任务自算的聚合口径，非 MTEB 官方榜单页面数值，与官网 MMTEB/English v2 分栏不保证逐一一致。列 organization 由 model_name 的命名空间推导。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | BAAI/bge-m3 | BAAI | 77.8 | n_tasks=216；scope=eng-Latn tasks |
| 2 | codefuse-ai/F2LLM-1.7B | codefuse-ai | 69.8 | n_tasks=105；scope=eng-Latn tasks |
| 3 | infly/inf-retriever-v1 | infly | 67.7 | n_tasks=109；scope=eng-Latn tasks |
| 4 | DataScience-UIBK/uibk-embedding-v1 | DataScience-UIBK | 67.7 | n_tasks=107；scope=eng-Latn tasks |
| 5 | jinaai/jina-embeddings-v4 | jinaai | 65.8 | n_tasks=138；scope=eng-Latn tasks |
| 6 | dnotitia/DNA-VL-STEER-2B | dnotitia | 63.3 | n_tasks=173；scope=eng-Latn tasks |
| 7 | BAAI/bge-small-en | BAAI | 63.1 | n_tasks=117；scope=eng-Latn tasks |
| 8 | microsoft/harrier-oss-v1-0.6b | microsoft | 62.3 | n_tasks=171；scope=eng-Latn tasks |
| 9 | LCO-Embedding/LCO-Embedding-Omni-7B | LCO-Embedding | 62.3 | n_tasks=370；scope=eng-Latn tasks |
| 10 | mongodb/voyage-multimodal-3 | mongodb | 61.4 | n_tasks=166；scope=eng-Latn tasks |
| 11 | KaLM-Embedding/KaLM-embedding-multilingual-mini-instruct-v2.5 | KaLM-Embedding | 61.2 | n_tasks=199；scope=eng-Latn tasks |
| 12 | ibm-granite/granite-embedding-english-r2 | ibm-granite | 60.7 | n_tasks=121；scope=eng-Latn tasks |
| 13 | LCO-Embedding/LCO-Embedding-Omni-3B | LCO-Embedding | 60.4 | n_tasks=369；scope=eng-Latn tasks |
| 14 | openai/text-embedding-ada-002 | openai | 59.6 | n_tasks=108；scope=eng-Latn tasks |
| 15 | microsoft/harrier-oss-v1-270m | microsoft | 59.2 | n_tasks=243；scope=eng-Latn tasks |
| 16 | BAAI/bge-large-en | BAAI | 59.2 | n_tasks=143；scope=eng-Latn tasks |
| 17 | infly/inf-retriever-v1-1.5b | infly | 59.1 | n_tasks=111；scope=eng-Latn tasks |
| 18 | ibm-granite/granite-embedding-small-english-r2 | ibm-granite | 58.8 | n_tasks=125；scope=eng-Latn tasks |
| 19 | Qwen/Qwen3-VL-Embedding-2B | Qwen | 58.8 | n_tasks=130；scope=eng-Latn tasks |
| 20 | Haon-Chen/e5-omni-7B | Haon-Chen | 58.4 | n_tasks=299；scope=eng-Latn tasks |
| 21 | BAAI/bge-base-en | BAAI | 57.8 | n_tasks=135；scope=eng-Latn tasks |
| 22 | infgrad/Jasper-Token-Compression-600M | infgrad | 57.7 | n_tasks=183；scope=eng-Latn tasks |
| 23 | IEITYuan/Yuan-embedding-2.0-en | IEITYuan | 57.1 | n_tasks=183；scope=eng-Latn tasks |
| 24 | QuanSun/EVA02-CLIP-bigE-14-plus | QuanSun | 56.1 | n_tasks=132；scope=eng-Latn tasks |
| 25 | Alibaba-NLP/gte-base-en-v1.5 | Alibaba-NLP | 55.9 | n_tasks=105；scope=eng-Latn tasks |
| 26 | Qwen/Qwen3-Embedding-8B | Qwen | 55.3 | n_tasks=264；scope=eng-Latn tasks |
| 27 | QuanSun/EVA02-CLIP-bigE-14 | QuanSun | 55.1 | n_tasks=132；scope=eng-Latn tasks |
| 28 | google/siglip-so400m-patch14-384 | google | 54.7 | n_tasks=181；scope=eng-Latn tasks |
| 29 | encord-team/ebind-audio-vision | encord-team | 54.4 | n_tasks=182；scope=eng-Latn tasks |
| 30 | intfloat/multilingual-e5-large-instruct | intfloat | 54.3 | n_tasks=380；scope=eng-Latn tasks |
| … | *（本榜共 257 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### 文本检索（MTEB Retrieval 任务均值）

- **指标**：Mean retrieval score (0-100)　|　**数据日期**：2026-11-07　|　**来源**：[MTEB / MMTEB Leaderboard](https://huggingface.co/datasets/mteb/results)
- **口径/说明**：聚合口径（可复现）：数据源 dataset mteb/results 全量 8,926,278 行；筛选 is_public==True 且 score 非空、**剔除速度类任务**（GPU/CPU/Speed/Throughput）并只保留 score∈[-0.5,1.5]，且 task_name 含 'Retrieval'（检索类任务，覆盖全部语言）；算法：对每个模型在全部检索任务上的 score 求算术平均（按 task_name 去重），要求覆盖 ≥20 个不同检索任务才进入排名；共 471 个检索任务参与。分值为 0–100 折算（原始均值 ×100）。本表为自算聚合口径，非 MTEB 官方页面数值。注：另有『多语言任务（language 字段 >1 种语言）』切片，但该切片以语言识别类任务（NordicLangClassification / IndicLangClassification 等）为绝对主体，不构成有意义的检索能力排名，故未单独出表。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | google/gemini-embedding-001 | google | 86.5 | n_tasks=40；scope=Retrieval tasks (all languages) |
| 2 | tencent/KaLM-Embedding-Gemma3-12B-2511 | tencent | 85.9 | n_tasks=21；scope=Retrieval tasks (all languages) |
| 3 | Octen/Octen-Embedding-8B | Octen | 85.6 | n_tasks=31；scope=Retrieval tasks (all languages) |
| 4 | nvidia/llama-embed-nemotron-8b | nvidia | 84.0 | n_tasks=23；scope=Retrieval tasks (all languages) |
| 5 | Qwen/Qwen3-Embedding-8B | Qwen | 80.7 | n_tasks=126；scope=Retrieval tasks (all languages) |
| 6 | mongodb/voyage-3-large | mongodb | 80.1 | n_tasks=21；scope=Retrieval tasks (all languages) |
| 7 | codefuse-ai/F2LLM-v2-14B | codefuse-ai | 77.8 | n_tasks=138；scope=Retrieval tasks (all languages) |
| 8 | google/embeddinggemma-2 | google | 77.4 | n_tasks=48；scope=Retrieval tasks (all languages) |
| 9 | tencent/EVIE-8B | tencent | 77.1 | n_tasks=64；scope=Retrieval tasks (all languages) |
| 10 | codefuse-ai/F2LLM-v2-8B | codefuse-ai | 76.8 | n_tasks=139；scope=Retrieval tasks (all languages) |
| 11 | tencent/EVIE-4.5B | tencent | 76.7 | n_tasks=64；scope=Retrieval tasks (all languages) |
| 12 | webAI-Official/webAI-ColVec1.1-8b | webAI-Official | 76.3 | n_tasks=64；scope=Retrieval tasks (all languages) |
| 13 | mongodb/voyage-multilingual-2 | mongodb | 76.3 | n_tasks=23；scope=Retrieval tasks (all languages) |
| 14 | ICT-TIME-and-Querit/ICT-TIME-and-Querit-embedding-v1 | ICT-TIME-and-Querit | 76.2 | n_tasks=45；scope=Retrieval tasks (all languages) |
| 15 | Qwen/Qwen3-Embedding-4B | Qwen | 76.2 | n_tasks=126；scope=Retrieval tasks (all languages) |
| 16 | mongodb/voyage-3 | mongodb | 76.0 | n_tasks=46；scope=Retrieval tasks (all languages) |
| 17 | mongodb/voyage-3.5 | mongodb | 75.3 | n_tasks=28；scope=Retrieval tasks (all languages) |
| 18 | codefuse-ai/F2LLM-v2-4B | codefuse-ai | 75.1 | n_tasks=139；scope=Retrieval tasks (all languages) |
| 19 | BidirLM/BidirLM-1B-Embedding | BidirLM | 75.0 | n_tasks=23；scope=Retrieval tasks (all languages) |
| 20 | vultr/VultronRetrieverPrime-Qwen3.5-8B | vultr | 74.9 | n_tasks=64；scope=Retrieval tasks (all languages) |
| 21 | jinaai/jina-embeddings-v5-text-small | jinaai | 74.8 | n_tasks=112；scope=Retrieval tasks (all languages) |
| 22 | vultr/VultronRetrieverCore-Qwen3.5-4.5B | vultr | 74.6 | n_tasks=63；scope=Retrieval tasks (all languages) |
| 23 | ICT-TIME-and-Querit/BOOM_4B_v1 | ICT-TIME-and-Querit | 74.5 | n_tasks=69；scope=Retrieval tasks (all languages) |
| 24 | ai-sage/Giga-Embeddings-instruct-10B-A1.8B-0826 | ai-sage | 74.5 | n_tasks=53；scope=Retrieval tasks (all languages) |
| 25 | Cohere/Cohere-embed-multilingual-v3.0 | Cohere | 74.2 | n_tasks=66；scope=Retrieval tasks (all languages) |
| 26 | webAI-Official/webAI-ColVec1.1-4b | webAI-Official | 74.1 | n_tasks=64；scope=Retrieval tasks (all languages) |
| 27 | BidirLM/BidirLM-1.7B-Embedding | BidirLM | 74.0 | n_tasks=23；scope=Retrieval tasks (all languages) |
| 28 | DataScience-UIBK/Argus-Colqwen3.5-9b-v0 | DataScience-UIBK | 73.8 | n_tasks=62；scope=Retrieval tasks (all languages) |
| 29 | DataScience-UIBK/Argus-Colqwen3.5-9b-v0-bf16 | DataScience-UIBK | 73.8 | n_tasks=62；scope=Retrieval tasks (all languages) |
| 30 | DataScience-UIBK/Argus-Colqwen3.5-4b-v0 | DataScience-UIBK | 73.8 | n_tasks=62；scope=Retrieval tasks (all languages) |
| … | *（本榜共 372 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### 表格机器学习（TabArena Elo）

- **指标**：Elo (pairwise rating)　|　**数据日期**：2026-11-06　|　**来源**：[TabArena Leaderboard](https://huggingface.co/spaces/TabArena/leaderboard)
- **口径/说明**：来源：Space 仓库内公开 CSV data/entrants_models/imputation_yes/splits_all/tasks_all/datasets_all/website_leaderboard.csv（Space lastModified 2026-11-06，现役榜）。口径：entrants=models（仅基础模型，不含 open/llm/api 组合池），imputation=yes，splits=all，tasks=all，datasets=all。排名按 Elo 降序自行编号（榜单自身另有 Rank 列，该列含义为平均排名而非本表顺序）。Elo 是对参与模型两两比较得出的评分，因此不同 entrants 池不可直接横向比较。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Kumo-Tabular (default) | NVIDIA | 1971.0 | elo_ci_95_band=+160/-99；improvability_pct=4.57；type=Foundation Model |
| 2 | LimiX-2 (default) | Stable AI & Tsinghua University | 1959.0 | elo_ci_95_band=+130/-83；improvability_pct=3.479；type=Foundation Model |
| 3 | Kumo-Tabular-Medium (default) | NVIDIA | 1909.0 | elo_ci_95_band=+107/-76；improvability_pct=6.057；type=Foundation Model |
| 4 | Seldon (default) | Neuralk-AI | 1903.0 | elo_ci_95_band=+154/-100；improvability_pct=5.437；type=Foundation Model |
| 5 | TabPFN-3.5 (default) | Prior Labs | 1868.0 | elo_ci_95_band=+98/-65；improvability_pct=7.691；type=Foundation Model |
| 6 | Seldon-Mini (default) | Neuralk-AI | 1819.0 | elo_ci_95_band=+86/-65；improvability_pct=8.39；type=Foundation Model |
| 7 | Kumo-Tabular-Small (default) | NVIDIA | 1803.0 | elo_ci_95_band=+79/-55；improvability_pct=9.04；type=Foundation Model |
| 8 | TabFM (default) | Google Research | 1790.0 | elo_ci_95_band=+100/-98；improvability_pct=6.706；type=Foundation Model |
| 9 | Causilo (default) | Nums AI | 1786.0 | elo_ci_95_band=+80/-49；improvability_pct=9.207；type=Foundation Model |
| 10 | TabPFN-3.5-Fast (default) | Prior Labs | 1780.0 | elo_ci_95_band=+87/-55；improvability_pct=9.094；type=Foundation Model |
| 11 | Mitra-v2 (default) | Amazon | 1769.0 | elo_ci_95_band=+93/-67；improvability_pct=8.499；type=Foundation Model |
| 12 | EXAONE-Tabular (default) | LG AI Research | 1748.0 | elo_ci_95_band=+69/-49；improvability_pct=9.798；type=Foundation Model |
| 13 | TabAbax (default) | TabAbax | 1674.0 | elo_ci_95_band=+73/-59；improvability_pct=11.272；type=Foundation Model |
| 14 | TabPFN-3 (default) | Prior Labs | 1631.0 | elo_ci_95_band=+60/-47；improvability_pct=11.825；type=Foundation Model |
| 15 | Xiaomi-TabLDM (default) | Xiaomi | 1590.0 | elo_ci_95_band=+58/-55；improvability_pct=12.306；type=Foundation Model |
| 16 | TabPFN-2.6 (default) | Prior Labs | 1583.0 | elo_ci_95_band=+50/-38；improvability_pct=13.089；type=Foundation Model |
| 17 | TabICLv2 (default) | Inria | 1568.0 | elo_ci_95_band=+54/-51；improvability_pct=12.58；type=Foundation Model |
| 18 | RealTabPFN-2.5 (tuned + ensembled) | Prior Labs | 1567.0 | elo_ci_95_band=+55/-44；improvability_pct=12.809；type=Foundation Model |
| 19 | TabH2O (default) | H2O.ai | 1566.0 | elo_ci_95_band=+51/-52；improvability_pct=13.213；type=Foundation Model |
| 20 | RealTabPFN-2.5 (tuned) | Prior Labs | 1533.0 | elo_ci_95_band=+50/-42；improvability_pct=13.477；type=Foundation Model |
| 21 | TabDPT-1.3 (default) | Layer 6 AI | 1522.0 | elo_ci_95_band=+59/-39；improvability_pct=14.313；type=Foundation Model |
| 22 | TabM-A (tuned + ensembled) | Yandex Research | 1517.0 | elo_ci_95_band=+35/-30；improvability_pct=14.862；type=Neural Network |
| 23 | RealTabPFN-2.5 (default) | Prior Labs | 1504.0 | elo_ci_95_band=+49/-39；improvability_pct=14.036；type=Foundation Model |
| 24 | FTFM (default) | University of Technology Nuremberg | 1492.0 | elo_ci_95_band=+94/-99；improvability_pct=13.473；type=Foundation Model |
| 25 | RealMLP (tuned + ensembled) | University of Stuttgart & Inria | 1481.0 | elo_ci_95_band=+41/-42；improvability_pct=15.168；type=Neural Network |
| 26 | TabDPT-Turbo (default) | Layer 6 AI | 1437.0 | elo_ci_95_band=+50/-42；improvability_pct=16.184；type=Foundation Model |
| 27 | TabDPT (tuned + ensembled) | Layer 6 AI | 1435.0 | elo_ci_95_band=+52/-46；improvability_pct=16.039；type=Foundation Model |
| 28 | TabM (tuned + ensembled) | Yandex Research | 1427.0 | elo_ci_95_band=+43/-35；improvability_pct=16.289；type=Neural Network |
| 29 | MLP-A (tuned + ensembled) | Yandex Research | 1427.0 | elo_ci_95_band=+32/-30；improvability_pct=16.413；type=Neural Network |
| 30 | LightPFN (default) | — | 1426.0 | elo_ci_95_band=+49/-53；improvability_pct=16.243；type=Foundation Model |
| … | *（本榜共 108 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### 自然语言推理 NLI（OpenNLI 综合 skill 分）

- **指标**：Skill score (calibrated, 0-100)　|　**数据日期**：2026-11-09　|　**来源**：[OpenNLI Leaderboard](https://huggingface.co/spaces/dleemiller/open-nli-leaderboard)
- **口径/说明**：来源：静态 Space 的 data/board.json（edition 0.2.8，updated=2026-11-09，现役榜）。口径：44 个数据集（sets）覆盖 4 大类 ['NLI', 'Reasoning', 'Grounding', 'Domain']；skill_method=brier_calibrated，即对原始准确率做校准后的 skill 分数（overall 字段）。排名按 overall 降序自行编号（该榜页面未提供显式 rank 字段）。污染处理规则：flagged cells: min(raw, mean(z-score, kNN-3) imputation from clean cells); sets with < 8 clean models dropped。榜单全部 53 个模型，本表收录前 53 个。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | AbsoluteZero-nli-4b | dleemiller | 83.7 | arch=Qwen3.5；params_approx=4205766656；dataset_mean=83.94 |
| 2 | finecat-nli-v2-xl | dleemiller | 82.6 | arch=ModernBERT；params_approx=1031269123；dataset_mean=82.78 |
| 3 | AbsoluteZero-nli-2b | dleemiller | 82.6 | arch=Qwen3.5；params_approx=1881837376；dataset_mean=82.86 |
| 4 | finecat-nli-ultra-l | dleemiller | 82.1 | arch=UltraBERT；params_approx=377540611；dataset_mean=82.3 |
| 5 | finecat-nli-dbv3-l | dleemiller | 82.0 | arch=DeBERTa-v3；params_approx=435064835；dataset_mean=82.12 |
| 6 | finecat-nli-v2-l | dleemiller | 81.8 | arch=ModernBERT；params_approx=395834371；dataset_mean=82.0 |
| 7 | finecat-nli-ultra-m | dleemiller | 79.6 | arch=UltraBERT；params_approx=151034883；dataset_mean=79.74 |
| 8 | finecat-nli-v2-m | dleemiller | 79.4 | arch=ModernBERT；params_approx=149607171；dataset_mean=79.63 |
| 9 | finecat-nli-dbv3-m | dleemiller | 79.4 | arch=DeBERTa-v3；params_approx=184424451；dataset_mean=79.53 |
| 10 | pplx-decider-flash-v1.2 | perplexity-ai | 77.8 | arch=Qwen3.5；params_approx=4539265536；dataset_mean=77.89 |
| 11 | d3-mini | vllm-sr | 77.7 | arch=Qwen3.5；params_approx=4539265536；dataset_mean=77.55 |
| 12 | finecat-nli-v2-s | dleemiller | 76.9 | arch=ModernBERT；params_approx=68408835；dataset_mean=77.14 |
| 13 | finecat-nli-dbv3-s | dleemiller | 76.6 | arch=DeBERTa-v3；params_approx=70831107；dataset_mean=76.79 |
| 14 | finecat-nli-l | dleemiller | 72.9 | arch=ModernBERT；params_approx=395834371；dataset_mean=73.13 |
| 15 | deberta-base-long-nli | tasksource | 72.8 | arch=DeBERTa-v3；params_approx=184424451；dataset_mean=72.61 |
| 16 | ModernBERT-large-nli | tasksource | 72.5 | arch=ModernBERT；params_approx=395834371；dataset_mean=72.49 |
| 17 | finecat-nli-v2-xs | dleemiller | 72.3 | arch=ModernBERT；params_approx=32032131；dataset_mean=72.61 |
| 18 | d1-3B | LiquidAI | 70.4 | arch=LFM2.5；params_approx=3123483888；dataset_mean=70.84 |
| 19 | finecat-nli-v2-xxs | dleemiller | 68.8 | arch=ModernBERT；params_approx=16864003；dataset_mean=69.21 |
| 20 | ModernCE-large-nli | dleemiller | 67.8 | arch=ModernBERT；params_approx=395834371；dataset_mean=68.28 |
| 21 | finecat-nli-m | dleemiller | 67.8 | arch=ModernBERT；params_approx=149607171；dataset_mean=68.04 |
| 22 | UltraBERT-150M-nli | tasksource | 67.7 | arch=UltraBERT；params_approx=151034883；dataset_mean=67.33 |
| 23 | DeBERTa-v3-large-mnli-fever-anli-ling-wanli | MoritzLaurer | 67.7 | arch=DeBERTa-v3；params_approx=435065347；dataset_mean=67.89 |
| 24 | ModernBERT-base-nli | tasksource | 67.2 | arch=ModernBERT；params_approx=149607171；dataset_mean=67.34 |
| 25 | deberta-small-long-nli | tasksource | 64.7 | arch=DeBERTa-v3；params_approx=141897219；dataset_mean=64.67 |
| 26 | deberta-v3-large-tasksource-nli | sileod | 63.4 | arch=DeBERTa-v3；params_approx=435065347；dataset_mean=63.52 |
| 27 | albert-xxlarge-v2-snli_mnli_fever_anli_R1_R2_R3-nli | ynie | 62.8 | arch=ALBERT；params_approx=222607875；dataset_mean=63.16 |
| 28 | ModernCE-base-nli | dleemiller | 62.7 | arch=ModernBERT；params_approx=149607171；dataset_mean=63.2 |
| 29 | deberta-v3-base-tasksource-nli | sileod | 62.1 | arch=DeBERTa-v3；params_approx=184424963；dataset_mean=62.4 |
| 30 | DeBERTa-v3-base-mnli-fever-anli | MoritzLaurer | 61.6 | arch=DeBERTa-v3；params_approx=184424963；dataset_mean=62.11 |
| … | *（本榜共 53 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### 视频生成（VBench 文生视频总分）

- **指标**：Total Score (%)　|　**数据日期**：2026-10-19　|　**来源**：[VBench Leaderboard](https://huggingface.co/spaces/Vchitect/VBench_Leaderboard)
- **口径/说明**：来源：Space 的 Gradio 接口 POST https://vchitect-vbench-leaderboard.hf.space/run/get_baseline_df（无参数），返回 Dataframe；排名按该表 Total Score 降序自行编号（榜单页面按字母序展示，无显式 rank 列）。as_of 取本表收录行中最大的 Date 字段（榜内模型提交/评测日期），即 2026-10-19。现役榜：Space lastModified 2026-04-01，但表内存在 2026 年提交记录，仍接受新提交。认证等级含义：🥇 Gold=建模与评测均由 VBench 团队完成；🥈 Silver=合作方采样、VBench 团队评测；🥉 Bronze=模型方自行采样、VBench 团队评测。该表为 VBench 1.0 文生视频（T2V）主榜，含 16 个细粒度维度列，本表仅保留总分及少量汇总列于 extra。本表收录 74 行（榜单全表 74 行）。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | HiDream-O1-Video | HiDream.ai | 89.7 | certification=🥈 Silver；sampled_by=HiDream.ai；evaluated_by=VBench Team |
| 2 | Vivy-R-Vision-3B | User Upload | 89.7 | certification=🥈 Silver；sampled_by=User Upload；evaluated_by=VBench Team |
| 3 | IPOW | IPOW | 88.3 | certification=🥈 Silver；sampled_by=IPOW；evaluated_by=VBench Team |
| 4 | Vidu Q1 (2025-04-17) | ShengShu Team | 87.4 | certification=🥈 Silver；sampled_by=ShengShu Team；evaluated_by=VBench Team |
| 5 | IPOC (2025-04-14) | IPOC Team | 86.6 | certification=🥈 Silver；sampled_by=IPOC Team；evaluated_by=VBench Team |
| 6 | JT3.5 | JiuTianCV | 86.5 | certification=🥈 Silver；sampled_by=JiuTianCV；evaluated_by=VBench Team |
| 7 | Wan2.1 (2025-02-24) | Wan Team | 86.2 | certification=🥈 Silver；sampled_by=Wan Team；evaluated_by=VBench Team |
| 8 | IPOC | IPOC Team | 85.7 | certification=🥈 Silver；sampled_by=IPOC Team；evaluated_by=VBench Team |
| 9 | MiracleVision V5 | MVV Team | 85.2 | certification=🥈 Silver；sampled_by=MVV Team；evaluated_by=VBench Team |
| 10 | Veo 3 | VBench Team | 85.1 | certification=🥇 Gold；sampled_by=VBench Team；evaluated_by=VBench Team |
| 11 | LanDiff | LanDiff Team | 84.9 | certification=🥈 Silver；sampled_by=LanDiff Team；evaluated_by=VBench Team |
| 12 | Wan2.1 | Wan Team | 84.7 | certification=🥈 Silver；sampled_by=Wan Team；evaluated_by=VBench Team |
| 13 | Open-Sora-2.0 (2025-03-18) | Open-Sora Team | 84.3 | certification=🥈 Silver；sampled_by=Open-Sora Team；evaluated_by=VBench Team |
| 14 | Sora | VBench Team | 84.3 | certification=🥇 Gold；sampled_by=VBench Team；evaluated_by=VBench Team |
| 15 | CausVid(2025-01-02 5s) | CausVid Team | 84.3 | certification=🥈 Silver；sampled_by=CausVid Team；evaluated_by=VBench Team |
| 16 | Wan2.1-T2V-1.3B | Wan Team | 84.3 | certification=🥈 Silver；sampled_by=Wan Team；evaluated_by=VBench Team |
| 17 | Wan2.2-T2V-A14B (Qwen prompt-optimized) | VBench Team | 84.2 | certification=🥇 Gold；sampled_by=VBench Team；evaluated_by=VBench Team |
| 18 | CausVid | CausVid Team | 83.9 | certification=🥈 Silver；sampled_by=CausVid Team；evaluated_by=VBench Team |
| 19 | Wan2.1-T2V-14B | VBench Team | 83.7 | certification=🥇 Gold；sampled_by=VBench Team；evaluated_by=VBench Team |
| 20 | Luma | VBench Team | 83.6 | certification=🥇 Gold；sampled_by=VBench Team；evaluated_by=VBench Team |
| 21 | Hunyuan Video (2025-05-22) | VBench Team | 83.4 | certification=🥇 Gold；sampled_by=VBench Team；evaluated_by=VBench Team |
| 22 | EasyAnimateV5.1 | EasyAnimate Team | 83.4 | certification=🥈 Silver；sampled_by=EasyAnimate Team；evaluated_by=VBench Team |
| 23 | MiniMax-Video-01 | VBench Team | 83.4 | certification=🥇 Gold；sampled_by=VBench Team；evaluated_by=VBench Team |
| 24 | Kling 1.6 | VBench Team | 83.4 | certification=🥇 Gold；sampled_by=VBench Team；evaluated_by=VBench Team |
| 25 | STIV (Apple) | Apple Team | 83.3 | certification=🥈 Silver；sampled_by=Apple Team；evaluated_by=VBench Team |
| 26 | Wan2.1-T2V-1.3B (2025-05-03) | VBench Team | 83.3 | certification=🥇 Gold；sampled_by=VBench Team；evaluated_by=VBench Team |
| 27 | AccVideo | AccVideo Team | 83.3 | certification=🥈 Silver；sampled_by=AccVideo Team；evaluated_by=VBench Team |
| 28 | HunyuanVideo (Open-Source Version) | VBench Team | 83.2 | certification=🥇 Gold；sampled_by=VBench Team；evaluated_by=VBench Team |
| 29 | Wan2.2-T2V-A14B (w/o prompt-optimized) | VBench Team | 82.6 | certification=🥇 Gold；sampled_by=VBench Team；evaluated_by=VBench Team |
| 30 | Gen-3 (2024-07) | VBench Team | 82.3 | certification=🥇 Gold；sampled_by=VBench Team；evaluated_by=VBench Team |
| … | *（本榜共 74 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

## 六、LLM Stats 第二数据源（30 张跨榜综合榜 + 40 张单基准实测榜）

### LLM Stats 综合榜 · 代码与软件工程

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-12　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=code，方法=trueskill，经 REST 获取）。原始返回 50 条，按模型名去重后 48 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 code-bench｜内容未变（沿用上次 as_of）

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.2 | anthropic | 49.9 | model_id=claude-fable-5-2；open_weight=False；min_input_price=8.0 |
| 2 | Claude Opus 5.5 | anthropic | 48.0 | model_id=claude-opus-5-5；open_weight=False；min_input_price=4.0 |
| 3 | Claude Sonnet 5.5 | anthropic | 46.2 | model_id=claude-sonnet-5-5；open_weight=False；min_input_price=2.0 |
| 4 | Gemini 4 Carbon | google | 45.6 | model_id=gemini-4-carbon；open_weight=False；min_input_price=2.0 |
| 5 | Claude Mythos 5.2 | anthropic | 44.6 | model_id=claude-mythos-5-2；open_weight=False；min_input_price=8.0 |
| 6 | GPT-6 Astra | openai | 44.1 | model_id=gpt-6-astra；open_weight=False；min_input_price=10.0 |
| 7 | Claude Mythos Preview | anthropic | 42.7 | model_id=claude-mythos-preview；open_weight=False |
| 8 | Claude Fable 5 | anthropic | 41.9 | model_id=claude-fable-5；open_weight=False；min_input_price=10.0 |
| 9 | Muse Wonder Full | meta | 41.9 | model_id=muse-wonder-full-1.0；open_weight=False |
| 10 | Gemini 4 Argon | google | 41.4 | model_id=gemini-4-argon；open_weight=False；min_input_price=2.0 |
| 11 | Kimi K3.1 Pro | moonshotai | 40.9 | model_id=kimi-k3.1-pro；open_weight=True；min_input_price=2.0 |
| 12 | GPT-5.6 Sol | openai | 40.4 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5.0 |
| 13 | Muse Wonder | meta | 39.3 | model_id=muse-wonder-1.0；open_weight=False；min_input_price=4.0 |
| 14 | Kimi K3 | moonshotai | 38.7 | model_id=kimi-k3；open_weight=True；min_input_price=2.85 |
| 15 | DeepSeek-V4.1-Flash | deepseek | 38.6 | model_id=deepseek-v4.1-flash；open_weight=True；min_input_price=0.22 |
| 16 | DeepSeek-V4.1-Flash-1017 | deepseek | 38.6 | model_id=deepseek-v4.1-flash-1017；open_weight=True；min_input_price=0.3 |
| 17 | GPT-6.1 Sol | openai | 38.0 | model_id=gpt-6.1-sol；open_weight=False；min_input_price=2.0 |
| 18 | ERNIE 5.5 Flash Preview | baidu | 37.9 | model_id=ernie-5.5-flash-preview；open_weight=False；min_input_price=0.28 |
| 19 | GLM-5.3 | zai-org | 37.8 | model_id=glm-5.3；open_weight=True；min_input_price=1.2 |
| 20 | Claude Opus 4.8 | anthropic | 37.6 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5.0 |
| 21 | Claude Opus 5 | anthropic | 37.5 | model_id=claude-opus-5；open_weight=False；min_input_price=5.0 |
| 22 | Muse Spark 1.3 | meta | 37.5 | model_id=muse-spark-1.3；open_weight=False；min_input_price=0.1 |
| 23 | Claude Haiku 5.5 | anthropic | 37.5 | model_id=claude-haiku-5-5；open_weight=False；min_input_price=0.1 |
| 24 | MiMo-V2.6-Pro | xiaomi | 37.2 | model_id=mimo-v2.6-pro；open_weight=True；min_input_price=0.435 |
| 25 | GPT-5.6 Terra | openai | 37.0 | model_id=gpt-5.6-terra；open_weight=False；min_input_price=2.0 |
| 26 | SWE-2 | cognition | 36.9 | model_id=swe-2；open_weight=False |
| 27 | LongCat-2.5 | meituan | 36.9 | model_id=longcat-2.5；open_weight=False；min_input_price=0.3 |
| 28 | DeepSeek-V4-Pro-0813 | deepseek | 36.7 | model_id=deepseek-v4-pro-0813；open_weight=True；min_input_price=1.3 |
| 29 | MiniMax M3.1 Flash | minimax | 36.6 | model_id=minimax-m3.1-flash；open_weight=False；min_input_price=0.15 |
| 30 | Inkling 2 Small | thinking-machines | 36.1 | model_id=inkling-2-small；open_weight=False；min_input_price=0.3 |
| … | *（本榜共 48 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 综合榜 · 数学

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=math，方法=trueskill，经 REST 获取）。原始返回 50 条，按模型名去重后 50 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Mythos Preview | anthropic | 47.3 | model_id=claude-mythos-preview；open_weight=False |
| 2 | Claude Fable 5.2 | anthropic | 46.8 | model_id=claude-fable-5-2；open_weight=False；min_input_price=8.0 |
| 3 | Claude Fable 5.1 | anthropic | 43.8 | model_id=claude-fable-5-1；open_weight=False；min_input_price=10.0 |
| 4 | Claude Opus 5 | anthropic | 43.0 | model_id=claude-opus-5；open_weight=False；min_input_price=5.0 |
| 5 | Qwen3.7 Max | qwen | 42.7 | model_id=qwen3.7-max；open_weight=False；min_input_price=1.25 |
| 6 | Gemini 3.1 Pro | google | 42.6 | model_id=gemini-3.1-pro-preview；open_weight=False；min_input_price=2.0 |
| 7 | Claude Opus 5.5 | anthropic | 42.1 | model_id=claude-opus-5-5；open_weight=False；min_input_price=4.0 |
| 8 | Kimi K3 | moonshotai | 42.0 | model_id=kimi-k3；open_weight=True；min_input_price=2.85 |
| 9 | Claude Fable 5 | anthropic | 41.8 | model_id=claude-fable-5；open_weight=False；min_input_price=10.0 |
| 10 | GLM-5.3 | zai-org | 41.7 | model_id=glm-5.3；open_weight=True；min_input_price=1.2 |
| 11 | Grok-4 Heavy | xai | 41.6 | model_id=grok-4-heavy；open_weight=False |
| 12 | GLM-5.2 | zai-org | 41.4 | model_id=glm-5.2；open_weight=True；min_input_price=0.75 |
| 13 | Muse Spark 1.1 | meta | 41.1 | model_id=muse-spark-1.1；open_weight=False；min_input_price=1.25 |
| 14 | Claude Opus 4.6 | anthropic | 40.5 | model_id=claude-opus-4-6；open_weight=False；min_input_price=5.0 |
| 15 | DeepSeek-V4-Pro-Max | deepseek | 40.1 | model_id=deepseek-v4-pro-max；open_weight=True；min_input_price=1.3 |
| 16 | Muse Spark | meta | 40.1 | model_id=muse-spark；open_weight=False |
| 17 | Claude Opus 4.8 | anthropic | 39.8 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5.0 |
| 18 | Seed 2.1 Pro | bytedance | 39.6 | model_id=seed-2.1-pro；open_weight=False |
| 19 | Claude Opus 4.7 | anthropic | 39.4 | model_id=claude-opus-4-7；open_weight=False；min_input_price=5.0 |
| 20 | Qwen3.7-Plus | qwen | 39.4 | model_id=qwen3.7-plus；open_weight=False |
| 21 | DeepSeek-V4-Flash-Max | deepseek | 39.1 | model_id=deepseek-v4-flash-max；open_weight=True；min_input_price=0.09 |
| 22 | Seed 2.1 Turbo | bytedance | 38.9 | model_id=seed-2.1-turbo；open_weight=False |
| 23 | Qwen3.6 Plus | qwen | 38.8 | model_id=qwen3.6-plus；open_weight=False；min_input_price=0.5 |
| 24 | GPT-5.2 Pro | openai | 38.5 | model_id=gpt-5.2-pro-2025-12-11；open_weight=False |
| 25 | GPT-5.5 | openai | 38.4 | model_id=gpt-5.5；open_weight=False；min_input_price=5.0 |
| 26 | Kimi K3.1 Pro | moonshotai | 38.4 | model_id=kimi-k3.1-pro；open_weight=True；min_input_price=2.0 |
| 27 | Hy4 preview | tencent | 38.1 | model_id=hy4-preview；open_weight=True |
| 28 | DeepSeek-V4-Pro-0813 | deepseek | 38.0 | model_id=deepseek-v4-pro-0813；open_weight=True；min_input_price=1.3 |
| 29 | Claude Sonnet 5.5 | anthropic | 37.9 | model_id=claude-sonnet-5-5；open_weight=False；min_input_price=2.0 |
| 30 | Sakana Namazu | sakana | 37.8 | model_id=sakana-namazu；open_weight=False；min_input_price=0.95 |
| … | *（本榜共 50 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 综合榜 · 推理

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-12　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=reasoning，方法=trueskill，经 REST 获取）。原始返回 50 条，按模型名去重后 50 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench｜内容未变（沿用上次 as_of）

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.2 | anthropic | 60.3 | model_id=claude-fable-5-2；open_weight=False；min_input_price=8.0 |
| 2 | Claude Opus 5.5 | anthropic | 57.7 | model_id=claude-opus-5-5；open_weight=False；min_input_price=4.0 |
| 3 | Claude Sonnet 5.5 | anthropic | 55.7 | model_id=claude-sonnet-5-5；open_weight=False；min_input_price=2.0 |
| 4 | GPT-6 Astra | openai | 55.4 | model_id=gpt-6-astra；open_weight=False；min_input_price=10.0 |
| 5 | Claude Mythos Preview | anthropic | 54.7 | model_id=claude-mythos-preview；open_weight=False |
| 6 | Kimi K3.1 Pro | moonshotai | 54.0 | model_id=kimi-k3.1-pro；open_weight=True；min_input_price=2.0 |
| 7 | Claude Mythos 5.2 | anthropic | 53.6 | model_id=claude-mythos-5-2；open_weight=False；min_input_price=8.0 |
| 8 | Gemini 4 Carbon | google | 53.4 | model_id=gemini-4-carbon；open_weight=False；min_input_price=2.0 |
| 9 | Claude Opus 5 | anthropic | 52.7 | model_id=claude-opus-5；open_weight=False；min_input_price=5.0 |
| 10 | Gemini 4 Argon | google | 51.4 | model_id=gemini-4-argon；open_weight=False；min_input_price=2.0 |
| 11 | GPT-5.6 Sol | openai | 51.2 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5.0 |
| 12 | ERNIE 5.5 Flash Preview | baidu | 50.7 | model_id=ernie-5.5-flash-preview；open_weight=False；min_input_price=0.28 |
| 13 | GPT-6.1 Sol | openai | 50.5 | model_id=gpt-6.1-sol；open_weight=False；min_input_price=2.0 |
| 14 | Kimi K3 | moonshotai | 50.2 | model_id=kimi-k3；open_weight=True；min_input_price=2.85 |
| 15 | Claude Fable 5 | anthropic | 50.0 | model_id=claude-fable-5；open_weight=False；min_input_price=10.0 |
| 16 | Muse Spark 1.3 | meta | 49.9 | model_id=muse-spark-1.3；open_weight=False；min_input_price=0.1 |
| 17 | Claude Fable 5.1 | anthropic | 49.9 | model_id=claude-fable-5-1；open_weight=False；min_input_price=10.0 |
| 18 | GLM-5.3 | zai-org | 49.7 | model_id=glm-5.3；open_weight=True；min_input_price=1.2 |
| 19 | Claude Opus 4.8 | anthropic | 49.2 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5.0 |
| 20 | Qwen3.8 Max | qwen | 49.1 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 21 | Hy4 preview | tencent | 48.7 | model_id=hy4-preview；open_weight=True |
| 22 | Muse Spark 1.1 | meta | 48.7 | model_id=muse-spark-1.1；open_weight=False；min_input_price=1.25 |
| 23 | GPT-6.1 Terra | openai | 48.3 | model_id=gpt-6.1-terra；open_weight=False；min_input_price=1.0 |
| 24 | Muse Ember | meta | 48.1 | model_id=muse-ember-1.0；open_weight=False；min_input_price=0.1 |
| 25 | Qwen3.8-Flash-Next | qwen | 48.0 | model_id=qwen3.8-flash-next；open_weight=True |
| 26 | Inkling 2 Small | thinking-machines | 48.0 | model_id=inkling-2-small；open_weight=False；min_input_price=0.3 |
| 27 | LongCat-2.5 | meituan | 47.9 | model_id=longcat-2.5；open_weight=False；min_input_price=0.3 |
| 28 | Qwen3.8 Flash | qwen | 47.9 | model_id=qwen3.8-flash；open_weight=False；min_input_price=0.15 |
| 29 | DeepSeek-V4.1-Flash-1017 | deepseek | 47.6 | model_id=deepseek-v4.1-flash-1017；open_weight=True；min_input_price=0.3 |
| 30 | DeepSeek-V4-Pro-0813 | deepseek | 47.1 | model_id=deepseek-v4-pro-0813；open_weight=True；min_input_price=1.3 |
| … | *（本榜共 50 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 综合榜 · 通用能力

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-12　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=general，方法=trueskill，经 REST 获取）。原始返回 50 条，按模型名去重后 48 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-text｜内容未变（沿用上次 as_of）

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.2 | anthropic | 61.1 | model_id=claude-fable-5-2；open_weight=False；min_input_price=8.0 |
| 2 | Claude Mythos 5.2 | anthropic | 59.6 | model_id=claude-mythos-5-2；open_weight=False；min_input_price=8.0 |
| 3 | Claude Opus 5.5 | anthropic | 58.7 | model_id=claude-opus-5-5；open_weight=False；min_input_price=4.0 |
| 4 | Gemini 4 Carbon | google | 57.2 | model_id=gemini-4-carbon；open_weight=False；min_input_price=2.0 |
| 5 | Claude Sonnet 5.5 | anthropic | 57.0 | model_id=claude-sonnet-5-5；open_weight=False；min_input_price=2.0 |
| 6 | GPT-6 Astra | openai | 56.6 | model_id=gpt-6-astra；open_weight=False；min_input_price=10.0 |
| 7 | Kimi K3.1 Pro | moonshotai | 54.9 | model_id=kimi-k3.1-pro；open_weight=True；min_input_price=2.0 |
| 8 | Claude Mythos Preview | anthropic | 53.8 | model_id=claude-mythos-preview；open_weight=False |
| 9 | Gemini 4 Argon | google | 53.6 | model_id=gemini-4-argon；open_weight=False；min_input_price=2.0 |
| 10 | GPT-6.1 Sol | openai | 52.9 | model_id=gpt-6.1-sol；open_weight=False；min_input_price=2.0 |
| 11 | Claude Opus 5 | anthropic | 52.8 | model_id=claude-opus-5；open_weight=False；min_input_price=5.0 |
| 12 | Muse Wonder Full | meta | 52.7 | model_id=muse-wonder-full-1.0；open_weight=False |
| 13 | ERNIE 5.5 Flash Preview | baidu | 52.3 | model_id=ernie-5.5-flash-preview；open_weight=False；min_input_price=0.28 |
| 14 | Claude Fable 5 | anthropic | 52.2 | model_id=claude-fable-5；open_weight=False；min_input_price=10.0 |
| 15 | Claude Fable 5.1 | anthropic | 52.2 | model_id=claude-fable-5-1；open_weight=False；min_input_price=10.0 |
| 16 | GPT-5.6 Sol | openai | 52.2 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5.0 |
| 17 | Muse Spark 1.3 | meta | 51.6 | model_id=muse-spark-1.3；open_weight=False；min_input_price=0.1 |
| 18 | Kimi K3 | moonshotai | 50.9 | model_id=kimi-k3；open_weight=True；min_input_price=2.85 |
| 19 | DeepSeek-V4.1-Flash-1017 | deepseek | 50.4 | model_id=deepseek-v4.1-flash-1017；open_weight=True；min_input_price=0.3 |
| 20 | Qwen3.8 Max | qwen | 50.0 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 21 | GLM-5.3 | zai-org | 49.9 | model_id=glm-5.3；open_weight=True；min_input_price=1.2 |
| 22 | Muse Wonder | meta | 49.7 | model_id=muse-wonder-1.0；open_weight=False；min_input_price=4.0 |
| 23 | LongCat-2.5 | meituan | 49.4 | model_id=longcat-2.5；open_weight=False；min_input_price=0.3 |
| 24 | Claude Opus 4.8 | anthropic | 49.1 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5.0 |
| 25 | Claude Haiku 5.5 | anthropic | 49.0 | model_id=claude-haiku-5-5；open_weight=False；min_input_price=0.1 |
| 26 | DeepSeek-V4-Pro-0813 | deepseek | 48.9 | model_id=deepseek-v4-pro-0813；open_weight=True；min_input_price=1.3 |
| 27 | DeepSeek-V4.1-Flash | deepseek | 48.9 | model_id=deepseek-v4.1-flash；open_weight=True；min_input_price=0.22 |
| 28 | Hy4 preview | tencent | 48.6 | model_id=hy4-preview；open_weight=True |
| 29 | GPT-5.6 Terra | openai | 48.5 | model_id=gpt-5.6-terra；open_weight=False；min_input_price=2.0 |
| 30 | Gemini 3.8 Flash | google | 48.4 | model_id=gemini-3.8-flash；open_weight=False；min_input_price=0.75 |
| … | *（本榜共 48 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 综合榜 · 对话

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=chat，方法=trueskill，经 REST 获取）。原始返回 50 条，按模型名去重后 50 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-text。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | LFM3-1.7B | liquid | 34.1 | model_id=lfm3-1.7b；open_weight=True |
| 2 | Nova 2 Omni | amazon | 31.7 | model_id=nova-2-omni；open_weight=False |
| 3 | Nova 2 Pro | amazon | 29.9 | model_id=nova-2-pro；open_weight=False |
| 4 | Qwen3.5-397B-A17B | qwen | 29.3 | model_id=qwen3.5-397b-a17b；open_weight=True；min_input_price=0.45 |
| 5 | Nova 2 Lite | amazon | 28.9 | model_id=nova-2-lite；open_weight=False；min_input_price=0.3 |
| 6 | Muse Glimmer-30B | meta | 28.6 | model_id=muse-glimmer-30b；open_weight=True；min_input_price=0.3 |
| 7 | Qwen3.5-27B | qwen | 28.6 | model_id=qwen3.5-27b；open_weight=True；min_input_price=0.26 |
| 8 | Qwen3 Max Thinking | qwen | 28.6 | model_id=qwen3-max-thinking；open_weight=False；min_input_price=1.2 |
| 9 | Qwen3.7-Plus | qwen | 27.8 | model_id=qwen3.7-plus；open_weight=False |
| 10 | Claude 3.7 Sonnet | anthropic | 27.7 | model_id=claude-3-7-sonnet-20250219；open_weight=False |
| 11 | Qwen3.5-122B-A10B | qwen | 27.7 | model_id=qwen3.5-122b-a10b；open_weight=True；min_input_price=0.29 |
| 12 | LongCat-Flash-Thinking-2601 | meituan | 27.2 | model_id=longcat-flash-thinking-2601；open_weight=True |
| 13 | Qwen3.7 Max | qwen | 26.8 | model_id=qwen3.7-max；open_weight=False；min_input_price=1.25 |
| 14 | Qwen3.6 Plus | qwen | 26.7 | model_id=qwen3.6-plus；open_weight=False；min_input_price=0.5 |
| 15 | Claude Sonnet 4.5 | anthropic | 26.7 | model_id=claude-sonnet-4-5-20250929；open_weight=False；min_input_price=3.0 |
| 16 | GPT-5 | openai | 26.7 | model_id=gpt-5-2025-08-07；open_weight=False |
| 17 | Claude Opus 4.1 | anthropic | 25.2 | model_id=claude-opus-4-1-20250805；open_weight=False |
| 18 | Seed 1.8 | bytedance | 25.1 | model_id=seed-1.8；open_weight=False；min_input_price=0.25 |
| 19 | LongCat-Flash-Thinking | meituan | 24.6 | model_id=longcat-flash-thinking；open_weight=True |
| 20 | Nemotron 3 Ultra (550B A55B) | nvidia | 24.3 | model_id=nemotron-3-ultra-550b-a55b；open_weight=True；min_input_price=0.5 |
| 21 | o3 (OpenAI) | openai | 24.1 | model_id=o3-2025-04-16；open_weight=False |
| 22 | Qwen3.5-35B-A3B | qwen | 24.1 | model_id=qwen3.5-35b-a3b；open_weight=True；min_input_price=0.14 |
| 23 | Ling 3.0 Flash | inclusionai | 23.9 | model_id=ling-3.0-flash；open_weight=False；min_input_price=0.06 |
| 24 | Claude Opus 4 | anthropic | 23.8 | model_id=claude-opus-4-20250514；open_weight=False |
| 25 | GPT-5.1 Thinking | openai | 23.5 | model_id=gpt-5.1-thinking-2025-11-12；open_weight=False |
| 26 | GPT-5.1 Instant | openai | 23.5 | model_id=gpt-5.1-instant-2025-11-12；open_weight=False；min_input_price=1.25 |
| 27 | GPT-5.1 | openai | 23.4 | model_id=gpt-5.1-2025-11-13；open_weight=False；min_input_price=1.25 |
| 28 | Nova Pro | amazon | 23.2 | model_id=nova-pro；open_weight=False |
| 29 | Llama 3.3 70B Instruct | meta | 23.1 | model_id=llama-3.3-70b-instruct；open_weight=True；min_input_price=0.1 |
| 30 | Qwen3.5-9B | qwen | 22.9 | model_id=qwen3.5-9b；open_weight=True；min_input_price=0.1 |
| … | *（本榜共 50 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 综合榜 · 长上下文

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=long_context，方法=trueskill，经 REST 获取）。原始返回 50 条，按模型名去重后 50 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-text。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Muse Spark 1.3 | meta | 31.7 | model_id=muse-spark-1.3；open_weight=False；min_input_price=0.1 |
| 2 | GPT-5.6 Sol | openai | 30.8 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5.0 |
| 3 | Gemini 3.7 Flash | google | 29.6 | model_id=gemini-3.7-flash；open_weight=False；min_input_price=0.75 |
| 4 | Beam 1.0 | reflection | 29.2 | model_id=beam-1.0-501b-a23b；open_weight=True；min_input_price=0.4 |
| 5 | Gemini 4 Argon | google | 28.6 | model_id=gemini-4-argon；open_weight=False；min_input_price=2.0 |
| 6 | Qwen3.8 Max | qwen | 27.8 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 7 | Seed 2.1 Pro | bytedance | 27.6 | model_id=seed-2.1-pro；open_weight=False |
| 8 | Seed 2.1 Turbo | bytedance | 27.4 | model_id=seed-2.1-turbo；open_weight=False |
| 9 | Solar Mini 4 | upstage | 26.5 | model_id=solar-mini4；open_weight=False；min_input_price=0.1 |
| 10 | Qwen3.7-Plus | qwen | 25.9 | model_id=qwen3.7-plus；open_weight=False |
| 11 | Gemini 4 Carbon | google | 25.8 | model_id=gemini-4-carbon；open_weight=False；min_input_price=2.0 |
| 12 | GPT-5.6 Terra | openai | 25.3 | model_id=gpt-5.6-terra；open_weight=False；min_input_price=2.0 |
| 13 | Muse Glimmer-30B | meta | 25.0 | model_id=muse-glimmer-30b；open_weight=True；min_input_price=0.3 |
| 14 | Gemini 3.8 Flash | google | 24.7 | model_id=gemini-3.8-flash；open_weight=False；min_input_price=0.75 |
| 15 | Claude Opus 4.6 | anthropic | 23.9 | model_id=claude-opus-4-6；open_weight=False；min_input_price=5.0 |
| 16 | Qwen3.6 Plus | qwen | 23.5 | model_id=qwen3.6-plus；open_weight=False；min_input_price=0.5 |
| 17 | Mercury 3 | inceptionlabs | 22.9 | model_id=mercury-3；open_weight=False；min_input_price=0.1 |
| 18 | Kimi K2.5 | moonshotai | 22.9 | model_id=kimi-k2.5；open_weight=True |
| 19 | Qwen3.5-397B-A17B | qwen | 22.6 | model_id=qwen3.5-397b-a17b；open_weight=True；min_input_price=0.45 |
| 20 | MiniMax M1 40K | minimax | 21.9 | model_id=minimax-m1-40k；open_weight=True |
| 21 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 21.4 | model_id=nemotron-3.5-super-vl-120b-a12b；open_weight=True；min_input_price=0.2 |
| 22 | K2 Horizon 375B-A23B | ifm | 21.2 | model_id=k2-horizon-375b-a23b；open_weight=True |
| 23 | Qwen3.5-122B-A10B | qwen | 21.1 | model_id=qwen3.5-122b-a10b；open_weight=True；min_input_price=0.29 |
| 24 | GPT-5.6 Luna | openai | 20.4 | model_id=gpt-5.6-luna；open_weight=False；min_input_price=0.2 |
| 25 | GPT-5.5 | openai | 20.3 | model_id=gpt-5.5；open_weight=False；min_input_price=5.0 |
| 26 | Qwen3.5-27B | qwen | 20.2 | model_id=qwen3.5-27b；open_weight=True；min_input_price=0.26 |
| 27 | Hy3 | tencent | 20.1 | model_id=hy3；open_weight=True；min_input_price=0.14 |
| 28 | Claude Opus 4.8 | anthropic | 19.8 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5.0 |
| 29 | MiniCPM-SALA | openbmb | 19.8 | model_id=minicpm-sala；open_weight=True |
| 30 | MiniMax M1 80K | minimax | 19.5 | model_id=minimax-m1-80k；open_weight=True |
| … | *（本榜共 50 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 综合榜 · 指令遵循

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-12　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=instruction_following，方法=trueskill，经 REST 获取）。原始返回 50 条，按模型名去重后 50 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-text｜内容未变（沿用上次 as_of）

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.8 Max | qwen | 32.3 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 2 | Inkling-Small | thinking-machines | 31.1 | model_id=inkling-small；open_weight=True；min_input_price=0.3 |
| 3 | Qwen3.7-Plus | qwen | 30.4 | model_id=qwen3.7-plus；open_weight=False |
| 4 | LFM3-1.7B | liquid | 29.9 | model_id=lfm3-1.7b；open_weight=True |
| 5 | Nemotron 3 Ultra (550B A55B) | nvidia | 29.9 | model_id=nemotron-3-ultra-550b-a55b；open_weight=True；min_input_price=0.5 |
| 6 | Qwen3.7 Max | qwen | 29.8 | model_id=qwen3.7-max；open_weight=False；min_input_price=1.25 |
| 7 | Qwen3.5-27B | qwen | 29.1 | model_id=qwen3.5-27b；open_weight=True；min_input_price=0.26 |
| 8 | Qwen3.8-Flash-Next | qwen | 28.9 | model_id=qwen3.8-flash-next；open_weight=True |
| 9 | Qwen3.8 Flash | qwen | 28.9 | model_id=qwen3.8-flash；open_weight=False；min_input_price=0.15 |
| 10 | Hermes 3 70B | nous-research | 28.1 | model_id=hermes-3-70b；open_weight=True；min_input_price=0.7 |
| 11 | Nova 2 Pro | amazon | 27.4 | model_id=nova-2-pro；open_weight=False |
| 12 | Qwen3.5-122B-A10B | qwen | 26.9 | model_id=qwen3.5-122b-a10b；open_weight=True；min_input_price=0.29 |
| 13 | Inkling | thinking-machines | 26.7 | model_id=inkling；open_weight=True；min_input_price=0.95 |
| 14 | Qwen3.5-397B-A17B | qwen | 26.5 | model_id=qwen3.5-397b-a17b；open_weight=True；min_input_price=0.45 |
| 15 | o3-mini | openai | 26.4 | model_id=o3-mini；open_weight=False |
| 16 | Qwen3.6 Plus | qwen | 26.3 | model_id=qwen3.6-plus；open_weight=False；min_input_price=0.5 |
| 17 | Beam 1.0 | reflection | 26.0 | model_id=beam-1.0-501b-a23b；open_weight=True；min_input_price=0.4 |
| 18 | Qwen3.8-27B | qwen | 25.4 | model_id=qwen3.8-27b；open_weight=True；min_input_price=0.4 |
| 19 | Ling 3.0 Flash | inclusionai | 25.2 | model_id=ling-3.0-flash；open_weight=False；min_input_price=0.06 |
| 20 | IBM Granite 4.2 8B | ibm | 24.7 | model_id=granite-4.2-8b；open_weight=True；min_input_price=0.06 |
| 21 | Claude 3.7 Sonnet | anthropic | 24.4 | model_id=claude-3-7-sonnet-20250219；open_weight=False |
| 22 | Nemotron Labs Dory 1.0 (4B) | nvidia | 23.6 | model_id=nemotron-labs-dory-1.0-4b；open_weight=True |
| 23 | Qwen3 Max Thinking | qwen | 23.4 | model_id=qwen3-max-thinking；open_weight=False；min_input_price=1.2 |
| 24 | Nova Pro | amazon | 23.2 | model_id=nova-pro；open_weight=False |
| 25 | Llama 3.3 70B Instruct | meta | 23.1 | model_id=llama-3.3-70b-instruct；open_weight=True；min_input_price=0.1 |
| 26 | IBM Granite 4.2 30B | ibm | 23.0 | model_id=granite-4.2-30b；open_weight=True；min_input_price=0.16 |
| 27 | Muse Glimmer-30B | meta | 22.4 | model_id=muse-glimmer-30b；open_weight=True；min_input_price=0.3 |
| 28 | Qwen3-235B-A22B-Thinking-2507 | qwen | 22.0 | model_id=qwen3-235b-a22b-thinking-2507；open_weight=True |
| 29 | Mercury 3 | inceptionlabs | 21.9 | model_id=mercury-3；open_weight=False；min_input_price=0.1 |
| 30 | Gemma 3 27B | google | 21.4 | model_id=gemma-3-27b-it；open_weight=True；min_input_price=0.08 |
| … | *（本榜共 50 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 综合榜 · 写作

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-12　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=writing，方法=trueskill，经 REST 获取）。原始返回 50 条，按模型名去重后 49 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-text｜内容未变（沿用上次 as_of）

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3-235B-A22B-Thinking-2507 | qwen | 27.8 | model_id=qwen3-235b-a22b-thinking-2507；open_weight=True |
| 2 | Qwen3 235B A22B | qwen | 26.1 | model_id=qwen3-235b-a22b；open_weight=True |
| 3 | Qwen3-235B-A22B-Instruct-2507 | qwen | 24.7 | model_id=qwen3-235b-a22b-instruct-2507；open_weight=True；min_input_price=0.09 |
| 4 | Qwen3 32B | qwen | 24.5 | model_id=qwen3-32b；open_weight=True；min_input_price=0.08 |
| 5 | MiMo-V2-Flash | xiaomi | 24.2 | model_id=mimo-v2-flash；open_weight=True |
| 6 | Qwen3 VL 235B A22B Instruct | qwen | 24.0 | model_id=qwen3-vl-235b-a22b-instruct；open_weight=True；min_input_price=0.2 |
| 7 | Qwen3-Next-80B-A3B-Instruct | qwen | 23.6 | model_id=qwen3-next-80b-a3b-instruct；open_weight=True；min_input_price=0.09 |
| 8 | Qwen3 30B A3B | qwen | 21.7 | model_id=qwen3-30b-a3b；open_weight=True；min_input_price=0.1 |
| 9 | Qwen3 VL 235B A22B Thinking | qwen | 21.5 | model_id=qwen3-vl-235b-a22b-thinking；open_weight=True |
| 10 | GPT-5 | openai | 21.1 | model_id=gpt-5-2025-08-07；open_weight=False |
| 11 | Llama-3.3 Nemotron Super 49B v1 | nvidia | 20.6 | model_id=llama-3.3-nemotron-super-49b-v1；open_weight=True |
| 12 | Qwen2.5 72B Instruct | qwen | 19.6 | model_id=qwen-2.5-72b-instruct；open_weight=True；min_input_price=0.36 |
| 13 | Mistral Small 3 24B Instruct | mistral | 19.5 | model_id=mistral-small-24b-instruct-2501；open_weight=True；min_input_price=0.05 |
| 14 | o3-mini | openai | 19.0 | model_id=o3-mini；open_weight=False |
| 15 | Grok-4.1 Thinking | xai | 18.9 | model_id=grok-4.1-thinking-2025-11-17；open_weight=False |
| 16 | Phi 4 Reasoning Plus | microsoft | 17.5 | model_id=phi-4-reasoning-plus；open_weight=True |
| 17 | Qwen3 14B | qwen | 17.3 | model_id=qwen3-14b；open_weight=True；min_input_price=0.12 |
| 18 | o3 (OpenAI) | openai | 17.0 | model_id=o3-2025-04-16；open_weight=False |
| 19 | Nemotron 3 Super (120B A12B) | nvidia | 16.9 | model_id=nemotron-3-super-120b-a12b；open_weight=True；min_input_price=0.085 |
| 20 | Qwen3 VL 32B Instruct | qwen | 16.7 | model_id=qwen3-vl-32b-instruct；open_weight=True |
| 21 | Qwen3 VL 32B Thinking | qwen | 16.7 | model_id=qwen3-vl-32b-thinking；open_weight=True |
| 22 | DeepSeek-V2.5 | deepseek | 16.0 | model_id=deepseek-v2.5；open_weight=True |
| 23 | Sarvam-105B | sarvamai | 15.7 | model_id=sarvam-105b；open_weight=True |
| 24 | Phi 4 | microsoft | 15.6 | model_id=phi-4；open_weight=True；min_input_price=0.07 |
| 25 | Mistral Medium 3.5 | mistral | 15.2 | model_id=mistral-medium-3-5；open_weight=True；min_input_price=1.5 |
| 26 | Grok-4.1 | xai | 15.0 | model_id=grok-4.1-2025-11-17；open_weight=False |
| 27 | Granite 3.3 8B Instruct | ibm | 14.8 | model_id=granite-3.3-8b-instruct；open_weight=True |
| 28 | Granite 3.3 8B Base | ibm | 14.7 | model_id=granite-3.3-8b-base；open_weight=True |
| 29 | Phi 4 Reasoning | microsoft | 14.7 | model_id=phi-4-reasoning；open_weight=True |
| 30 | IBM Granite 4.2 30B | ibm | 14.5 | model_id=granite-4.2-30b；open_weight=True；min_input_price=0.16 |
| … | *（本榜共 49 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 综合榜 · Agent

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=agents，方法=trueskill，经 REST 获取）。原始返回 50 条，按模型名去重后 48 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.2 | anthropic | 46.5 | model_id=claude-fable-5-2；open_weight=False；min_input_price=8.0 |
| 2 | Claude Mythos 5.2 | anthropic | 44.1 | model_id=claude-mythos-5-2；open_weight=False；min_input_price=8.0 |
| 3 | Claude Opus 5.5 | anthropic | 43.8 | model_id=claude-opus-5-5；open_weight=False；min_input_price=4.0 |
| 4 | Gemini 4 Carbon | google | 43.6 | model_id=gemini-4-carbon；open_weight=False；min_input_price=2.0 |
| 5 | GPT-6 Astra | openai | 42.5 | model_id=gpt-6-astra；open_weight=False；min_input_price=10.0 |
| 6 | Claude Sonnet 5.5 | anthropic | 42.0 | model_id=claude-sonnet-5-5；open_weight=False；min_input_price=2.0 |
| 7 | Kimi K3.1 Pro | moonshotai | 40.4 | model_id=kimi-k3.1-pro；open_weight=True；min_input_price=2.0 |
| 8 | Muse Wonder Full | meta | 40.3 | model_id=muse-wonder-full-1.0；open_weight=False |
| 9 | Gemini 4 Argon | google | 39.8 | model_id=gemini-4-argon；open_weight=False；min_input_price=2.0 |
| 10 | ERNIE 5.5 Flash Preview | baidu | 38.5 | model_id=ernie-5.5-flash-preview；open_weight=False；min_input_price=0.28 |
| 11 | DeepSeek-V4.1-Flash-1017 | deepseek | 37.6 | model_id=deepseek-v4.1-flash-1017；open_weight=True；min_input_price=0.3 |
| 12 | Muse Wonder | meta | 37.5 | model_id=muse-wonder-1.0；open_weight=False；min_input_price=4.0 |
| 13 | GPT-5.6 Sol | openai | 37.4 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5.0 |
| 14 | Claude Fable 5 | anthropic | 37.2 | model_id=claude-fable-5；open_weight=False；min_input_price=10.0 |
| 15 | Claude Fable 5.1 | anthropic | 37.1 | model_id=claude-fable-5-1；open_weight=False；min_input_price=10.0 |
| 16 | Claude Opus 5 | anthropic | 36.9 | model_id=claude-opus-5；open_weight=False；min_input_price=5.0 |
| 17 | GPT-6.1 Terra | openai | 36.9 | model_id=gpt-6.1-terra；open_weight=False；min_input_price=1.0 |
| 18 | GPT-6.1 Sol | openai | 36.7 | model_id=gpt-6.1-sol；open_weight=False；min_input_price=2.0 |
| 19 | DeepSeek-V4.1-Flash | deepseek | 36.6 | model_id=deepseek-v4.1-flash；open_weight=True；min_input_price=0.22 |
| 20 | Muse Spark 1.3 | meta | 36.6 | model_id=muse-spark-1.3；open_weight=False；min_input_price=0.1 |
| 21 | Kimi K3 | moonshotai | 36.0 | model_id=kimi-k3；open_weight=True；min_input_price=2.85 |
| 22 | GLM-5.3 | zai-org | 35.4 | model_id=glm-5.3；open_weight=True；min_input_price=1.2 |
| 23 | Claude Mythos Preview | anthropic | 35.2 | model_id=claude-mythos-preview；open_weight=False |
| 24 | MiMo-V2.6-Pro | xiaomi | 34.9 | model_id=mimo-v2.6-pro；open_weight=True；min_input_price=0.435 |
| 25 | LongCat-2.5 | meituan | 34.8 | model_id=longcat-2.5；open_weight=False；min_input_price=0.3 |
| 26 | Qwen3.8 Max | qwen | 34.5 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 27 | SWE-2 | cognition | 34.4 | model_id=swe-2；open_weight=False |
| 28 | MiniMax M3.1 Flash | minimax | 34.4 | model_id=minimax-m3.1-flash；open_weight=False；min_input_price=0.15 |
| 29 | GPT-5.6 Terra | openai | 34.2 | model_id=gpt-5.6-terra；open_weight=False；min_input_price=2.0 |
| 30 | GPT-6 Sol | openai | 33.4 | model_id=gpt-6-sol；open_weight=False；min_input_price=2.0 |
| … | *（本榜共 48 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 综合榜 · 工具调用

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-12　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=tool_calling，方法=trueskill，经 REST 获取）。原始返回 50 条，按模型名去重后 50 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench｜内容未变（沿用上次 as_of）

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Mythos 5.2 | anthropic | 38.5 | model_id=claude-mythos-5-2；open_weight=False；min_input_price=8.0 |
| 2 | Claude Fable 5.2 | anthropic | 37.2 | model_id=claude-fable-5-2；open_weight=False；min_input_price=8.0 |
| 3 | Claude Sonnet 5.5 | anthropic | 35.4 | model_id=claude-sonnet-5-5；open_weight=False；min_input_price=2.0 |
| 4 | GPT-6 Astra | openai | 34.9 | model_id=gpt-6-astra；open_weight=False；min_input_price=10.0 |
| 5 | Gemini 4 Carbon | google | 34.2 | model_id=gemini-4-carbon；open_weight=False；min_input_price=2.0 |
| 6 | Claude Opus 5.5 | anthropic | 33.7 | model_id=claude-opus-5-5；open_weight=False；min_input_price=4.0 |
| 7 | GPT-6.1 Terra | openai | 32.6 | model_id=gpt-6.1-terra；open_weight=False；min_input_price=1.0 |
| 8 | ERNIE 5.5 Flash Preview | baidu | 32.2 | model_id=ernie-5.5-flash-preview；open_weight=False；min_input_price=0.28 |
| 9 | Gemini 4 Argon | google | 31.8 | model_id=gemini-4-argon；open_weight=False；min_input_price=2.0 |
| 10 | DeepSeek-V4.1-Flash | deepseek | 31.8 | model_id=deepseek-v4.1-flash；open_weight=True；min_input_price=0.22 |
| 11 | DeepSeek-V4.1-Flash-1017 | deepseek | 30.9 | model_id=deepseek-v4.1-flash-1017；open_weight=True；min_input_price=0.3 |
| 12 | Llama 3.1 405B Instruct | meta | 30.8 | model_id=llama-3.1-405b-instruct；open_weight=True |
| 13 | Kimi K3.1 Pro | moonshotai | 30.7 | model_id=kimi-k3.1-pro；open_weight=True；min_input_price=2.0 |
| 14 | Muse Ember | meta | 30.7 | model_id=muse-ember-1.0；open_weight=False；min_input_price=0.1 |
| 15 | Mistral Large 4 | mistral | 30.3 | model_id=mistral-large-4；open_weight=True；min_input_price=0.7 |
| 16 | GLM-5.3 | zai-org | 30.1 | model_id=glm-5.3；open_weight=True；min_input_price=1.2 |
| 17 | Kimi K3 | moonshotai | 30.1 | model_id=kimi-k3；open_weight=True；min_input_price=2.85 |
| 18 | Muse Spark 1.3 | meta | 30.0 | model_id=muse-spark-1.3；open_weight=False；min_input_price=0.1 |
| 19 | Qwen3.8-Flash-Next | qwen | 29.8 | model_id=qwen3.8-flash-next；open_weight=True |
| 20 | Qwen3.8 Flash | qwen | 29.7 | model_id=qwen3.8-flash；open_weight=False；min_input_price=0.15 |
| 21 | Claude Mythos Preview | anthropic | 29.7 | model_id=claude-mythos-preview；open_weight=False |
| 22 | MiMo-V2.6-Pro | xiaomi | 29.7 | model_id=mimo-v2.6-pro；open_weight=True；min_input_price=0.435 |
| 23 | Muse Spark 1.1 | meta | 29.5 | model_id=muse-spark-1.1；open_weight=False；min_input_price=1.25 |
| 24 | Gemini 3.5 Flash | google | 29.4 | model_id=gemini-3.5-flash；open_weight=False；min_input_price=1.5 |
| 25 | LongCat-2.5 | meituan | 29.3 | model_id=longcat-2.5；open_weight=False；min_input_price=0.3 |
| 26 | Claude Mythos 5.1 | anthropic | 28.9 | model_id=claude-mythos-5-1；open_weight=False |
| 27 | Qwen3.8 Max | qwen | 28.8 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 28 | GLM-5.3-Flash | zai-org | 28.8 | model_id=glm-5.3-flash；open_weight=True；min_input_price=0.15 |
| 29 | GPT-5.6 Sol | openai | 28.6 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5.0 |
| 30 | Inkling 2 Small | thinking-machines | 28.4 | model_id=inkling-2-small；open_weight=False；min_input_price=0.3 |
| … | *（本榜共 50 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 综合榜 · 视觉理解

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=vision，方法=trueskill，经 REST 获取）。原始返回 50 条，按模型名去重后 49 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-media。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.2 | anthropic | 47.2 | model_id=claude-fable-5-2；open_weight=False；min_input_price=8.0 |
| 2 | Claude Fable 5.1 | anthropic | 41.1 | model_id=claude-fable-5-1；open_weight=False；min_input_price=10.0 |
| 3 | Claude Opus 5.5 | anthropic | 40.8 | model_id=claude-opus-5-5；open_weight=False；min_input_price=4.0 |
| 4 | GPT-6 Astra | openai | 40.7 | model_id=gpt-6-astra；open_weight=False；min_input_price=10.0 |
| 5 | Claude Mythos Preview | anthropic | 39.4 | model_id=claude-mythos-preview；open_weight=False |
| 6 | Kimi K3.1 Pro | moonshotai | 39.3 | model_id=kimi-k3.1-pro；open_weight=True；min_input_price=2.0 |
| 7 | Claude Opus 5 | anthropic | 38.0 | model_id=claude-opus-5；open_weight=False；min_input_price=5.0 |
| 8 | Claude Sonnet 5.5 | anthropic | 37.4 | model_id=claude-sonnet-5-5；open_weight=False；min_input_price=2.0 |
| 9 | Qwen3.8 Max | qwen | 37.1 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 10 | Claude Opus 4.8 | anthropic | 36.9 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5.0 |
| 11 | GPT-6.1 Sol | openai | 35.8 | model_id=gpt-6.1-sol；open_weight=False；min_input_price=2.0 |
| 12 | Claude Fable 5 | anthropic | 35.7 | model_id=claude-fable-5；open_weight=False；min_input_price=10.0 |
| 13 | Kimi K3 | moonshotai | 35.6 | model_id=kimi-k3；open_weight=True；min_input_price=2.85 |
| 14 | Gemini 4 Argon | google | 35.4 | model_id=gemini-4-argon；open_weight=False；min_input_price=2.0 |
| 15 | GPT-5.5 | openai | 35.3 | model_id=gpt-5.5；open_weight=False；min_input_price=5.0 |
| 16 | Muse Spark 1.1 | meta | 34.6 | model_id=muse-spark-1.1；open_weight=False；min_input_price=1.25 |
| 17 | GLM-5.3 | zai-org | 34.5 | model_id=glm-5.3；open_weight=True；min_input_price=1.2 |
| 18 | Seed 2.1 Pro | bytedance | 34.1 | model_id=seed-2.1-pro；open_weight=False |
| 19 | Qwen3.8-Flash-Next | qwen | 33.7 | model_id=qwen3.8-flash-next；open_weight=True |
| 20 | Qwen3.8 Flash | qwen | 33.7 | model_id=qwen3.8-flash；open_weight=False；min_input_price=0.15 |
| 21 | Gemini 3.8 Flash | google | 33.6 | model_id=gemini-3.8-flash；open_weight=False；min_input_price=0.75 |
| 22 | Claude Opus 4.7 | anthropic | 33.5 | model_id=claude-opus-4-7；open_weight=False；min_input_price=5.0 |
| 23 | Claude Sonnet 5 | anthropic | 33.4 | model_id=claude-sonnet-5；open_weight=False；min_input_price=2.0 |
| 24 | GPT-5.6 Sol | openai | 33.4 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5.0 |
| 25 | DeepSeek-V4-Pro-0813 | deepseek | 33.3 | model_id=deepseek-v4-pro-0813；open_weight=True；min_input_price=1.3 |
| 26 | Qwen3.8-27B | qwen | 32.7 | model_id=qwen3.8-27b；open_weight=True；min_input_price=0.4 |
| 27 | Gemini 4 Carbon | google | 32.6 | model_id=gemini-4-carbon；open_weight=False；min_input_price=2.0 |
| 28 | Gemini 3.6 Flash | google | 32.5 | model_id=gemini-3.6-flash；open_weight=False；min_input_price=1.5 |
| 29 | LongCat-2.5 | meituan | 32.4 | model_id=longcat-2.5；open_weight=False；min_input_price=0.3 |
| 30 | Qwen3.7-Plus | qwen | 32.1 | model_id=qwen3.7-plus；open_weight=False |
| … | *（本榜共 49 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 综合榜 · 多模态

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-12　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=multimodal，方法=trueskill，经 REST 获取）。原始返回 50 条，按模型名去重后 49 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-media｜内容未变（沿用上次 as_of）

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.2 | anthropic | 42.6 | model_id=claude-fable-5-2；open_weight=False；min_input_price=8.0 |
| 2 | Claude Opus 5.5 | anthropic | 40.0 | model_id=claude-opus-5-5；open_weight=False；min_input_price=4.0 |
| 3 | Kimi K3.1 Pro | moonshotai | 39.3 | model_id=kimi-k3.1-pro；open_weight=True；min_input_price=2.0 |
| 4 | GPT-6 Astra | openai | 38.0 | model_id=gpt-6-astra；open_weight=False；min_input_price=10.0 |
| 5 | Qwen3.8 Max | qwen | 37.5 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 6 | Seed 2.1 Pro | bytedance | 36.7 | model_id=seed-2.1-pro；open_weight=False |
| 7 | Claude Sonnet 5.5 | anthropic | 36.7 | model_id=claude-sonnet-5-5；open_weight=False；min_input_price=2.0 |
| 8 | Claude Mythos Preview | anthropic | 36.3 | model_id=claude-mythos-preview；open_weight=False |
| 9 | Kimi K3 | moonshotai | 36.2 | model_id=kimi-k3；open_weight=True；min_input_price=2.85 |
| 10 | Claude Opus 4.8 | anthropic | 35.8 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5.0 |
| 11 | Qwen3.8-27B | qwen | 35.8 | model_id=qwen3.8-27b；open_weight=True；min_input_price=0.4 |
| 12 | GPT-6.1 Sol | openai | 35.4 | model_id=gpt-6.1-sol；open_weight=False；min_input_price=2.0 |
| 13 | Gemini 4 Argon | google | 35.0 | model_id=gemini-4-argon；open_weight=False；min_input_price=2.0 |
| 14 | LongCat-2.5 | meituan | 34.8 | model_id=longcat-2.5；open_weight=False；min_input_price=0.3 |
| 15 | Qwen3.8-Flash-Next | qwen | 34.7 | model_id=qwen3.8-flash-next；open_weight=True |
| 16 | Qwen3.8 Flash | qwen | 34.7 | model_id=qwen3.8-flash；open_weight=False；min_input_price=0.15 |
| 17 | Qwen3.7-Plus | qwen | 34.4 | model_id=qwen3.7-plus；open_weight=False |
| 18 | Gemini 3.8 Flash | google | 34.4 | model_id=gemini-3.8-flash；open_weight=False；min_input_price=0.75 |
| 19 | DeepSeek-V4.1-Flash-1017 | deepseek | 34.3 | model_id=deepseek-v4.1-flash-1017；open_weight=True；min_input_price=0.3 |
| 20 | Gemini 4 Carbon | google | 33.7 | model_id=gemini-4-carbon；open_weight=False；min_input_price=2.0 |
| 21 | GPT-5.6 Sol | openai | 33.5 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5.0 |
| 22 | Gemini 3.6 Flash | google | 33.3 | model_id=gemini-3.6-flash；open_weight=False；min_input_price=1.5 |
| 23 | Gemini 3.7 Flash | google | 32.8 | model_id=gemini-3.7-flash；open_weight=False；min_input_price=0.75 |
| 24 | Muse Spark Open | meta | 32.8 | model_id=muse-spark-open；open_weight=True；min_input_price=1.25 |
| 25 | Seed 2.1 Turbo | bytedance | 32.4 | model_id=seed-2.1-turbo；open_weight=False |
| 26 | Muse Spark 1.1 | meta | 32.1 | model_id=muse-spark-1.1；open_weight=False；min_input_price=1.25 |
| 27 | Claude Fable 5.1 | anthropic | 32.0 | model_id=claude-fable-5-1；open_weight=False；min_input_price=10.0 |
| 28 | DeepSeek-V4.1-Flash | deepseek | 31.8 | model_id=deepseek-v4.1-flash；open_weight=True；min_input_price=0.22 |
| 29 | Muse Spark | meta | 31.7 | model_id=muse-spark；open_weight=False |
| 30 | GPT-5.5 | openai | 31.6 | model_id=gpt-5.5；open_weight=False；min_input_price=5.0 |
| … | *（本榜共 49 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 综合榜 · 语音

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-12　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=audio，方法=trueskill，经 REST 获取）。原始返回 8 条，按模型名去重后 8 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 audio-bench｜内容未变（沿用上次 as_of）

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.8 Omni Flash | qwen | 15.5 | model_id=qwen3.8-omni-flash；open_weight=False |
| 2 | Nova 2 Omni | amazon | 12.8 | model_id=nova-2-omni；open_weight=False |
| 3 | Inkling | thinking-machines | 12.2 | model_id=inkling；open_weight=True；min_input_price=0.95 |
| 4 | Gemini 2.0 Flash | google | 8.8 | model_id=gemini-2.0-flash；open_weight=False |
| 5 | Inkling-Small | thinking-machines | 8.7 | model_id=inkling-small；open_weight=True；min_input_price=0.3 |
| 6 | Gemma 4 12B | google | 4.5 | model_id=gemma-4-12b-it；open_weight=True |
| 7 | Gemini 2.0 Flash-Lite | google | -2.5 | model_id=gemini-2.0-flash-lite；open_weight=False |
| 8 | Qwen2.5-Omni-7B | qwen | -2.5 | model_id=qwen2.5-omni-7b；open_weight=True |

---

### LLM Stats 综合榜 · 金融

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=finance，方法=trueskill，经 REST 获取）。原始返回 50 条，按模型名去重后 50 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.7 Max | qwen | 40.9 | model_id=qwen3.7-max；open_weight=False；min_input_price=1.25 |
| 2 | Qwen3.5-397B-A17B | qwen | 38.9 | model_id=qwen3.5-397b-a17b；open_weight=True；min_input_price=0.45 |
| 3 | Qwen3.6 Plus | qwen | 37.1 | model_id=qwen3.6-plus；open_weight=False；min_input_price=0.5 |
| 4 | Qwen3.7-Plus | qwen | 37.0 | model_id=qwen3.7-plus；open_weight=False |
| 5 | Ling 3.0 Flash Fin | inclusionai | 36.7 | model_id=ling-3.0-flash-fin；open_weight=False；min_input_price=0.06 |
| 6 | Sakana Namazu | sakana | 36.3 | model_id=sakana-namazu；open_weight=False；min_input_price=0.95 |
| 7 | Seed 2.1 Pro | bytedance | 35.7 | model_id=seed-2.1-pro；open_weight=False |
| 8 | Qwen3.5-122B-A10B | qwen | 35.1 | model_id=qwen3.5-122b-a10b；open_weight=True；min_input_price=0.29 |
| 9 | Qwen3.5-27B | qwen | 33.8 | model_id=qwen3.5-27b；open_weight=True；min_input_price=0.26 |
| 10 | MiniMax M2.1 | minimax | 33.4 | model_id=minimax-m2.1；open_weight=True；min_input_price=0.3 |
| 11 | Qwen3-235B-A22B-Thinking-2507 | qwen | 33.2 | model_id=qwen3-235b-a22b-thinking-2507；open_weight=True |
| 12 | Seed 1.8 | bytedance | 32.8 | model_id=seed-1.8；open_weight=False；min_input_price=0.25 |
| 13 | Qwen3 Max Thinking | qwen | 32.7 | model_id=qwen3-max-thinking；open_weight=False；min_input_price=1.2 |
| 14 | Qwen3.6-27B | qwen | 32.4 | model_id=qwen3.6-27b；open_weight=True；min_input_price=0.32 |
| 15 | Qwen3 VL 235B A22B Thinking | qwen | 32.0 | model_id=qwen3-vl-235b-a22b-thinking；open_weight=True |
| 16 | DeepSeek-V4-Pro-Max | deepseek | 32.0 | model_id=deepseek-v4-pro-max；open_weight=True；min_input_price=1.3 |
| 17 | Claude Opus 4.7 | anthropic | 31.6 | model_id=claude-opus-4-7；open_weight=False；min_input_price=5.0 |
| 18 | Kimi K2.5 | moonshotai | 31.4 | model_id=kimi-k2.5；open_weight=True |
| 19 | GLM-4.5 | zai-org | 31.3 | model_id=glm-4.5；open_weight=True |
| 20 | Qwen3.5-35B-A3B | qwen | 31.2 | model_id=qwen3.5-35b-a3b；open_weight=True；min_input_price=0.14 |
| 21 | ERNIE 5.0 | baidu | 30.8 | model_id=ernie-5.0；open_weight=False |
| 22 | Seed 2.1 Turbo | bytedance | 30.7 | model_id=seed-2.1-turbo；open_weight=False |
| 23 | Gemini 3.5 Flash | google | 30.2 | model_id=gemini-3.5-flash；open_weight=False；min_input_price=1.5 |
| 24 | Claude Sonnet 4.6 | anthropic | 30.0 | model_id=claude-sonnet-4-6；open_weight=False；min_input_price=3.0 |
| 25 | Muse Spark 1.1 | meta | 29.6 | model_id=muse-spark-1.1；open_weight=False；min_input_price=1.25 |
| 26 | GPT-5.5 | openai | 29.5 | model_id=gpt-5.5；open_weight=False；min_input_price=5.0 |
| 27 | GPT-5 | openai | 29.4 | model_id=gpt-5-2025-08-07；open_weight=False |
| 28 | Qwen3.6-35B-A3B | qwen | 29.3 | model_id=qwen3.6-35b-a3b；open_weight=True；min_input_price=0.1 |
| 29 | MAI-Thinking-1 | microsoft | 29.2 | model_id=mai-thinking-1；open_weight=False |
| 30 | DeepSeek-V4-Flash-0423 | deepseek | 29.1 | model_id=deepseek-v4-flash-0423；open_weight=True；min_input_price=0.09 |
| … | *（本榜共 50 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 综合榜 · 法律

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=legal，方法=trueskill，经 REST 获取）。原始返回 50 条，按模型名去重后 49 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.7 Max | qwen | 44.5 | model_id=qwen3.7-max；open_weight=False；min_input_price=1.25 |
| 2 | Qwen3.7-Plus | qwen | 41.3 | model_id=qwen3.7-plus；open_weight=False |
| 3 | Qwen3.6 Plus | qwen | 41.0 | model_id=qwen3.6-plus；open_weight=False；min_input_price=0.5 |
| 4 | Qwen3.5-397B-A17B | qwen | 38.9 | model_id=qwen3.5-397b-a17b；open_weight=True；min_input_price=0.45 |
| 5 | Sakana Namazu | sakana | 36.3 | model_id=sakana-namazu；open_weight=False；min_input_price=0.95 |
| 6 | Seed 2.1 Pro | bytedance | 35.5 | model_id=seed-2.1-pro；open_weight=False |
| 7 | Qwen3.5-122B-A10B | qwen | 35.1 | model_id=qwen3.5-122b-a10b；open_weight=True；min_input_price=0.29 |
| 8 | Qwen3.5-27B | qwen | 33.8 | model_id=qwen3.5-27b；open_weight=True；min_input_price=0.26 |
| 9 | Nemotron 3 Ultra (550B A55B) | nvidia | 33.6 | model_id=nemotron-3-ultra-550b-a55b；open_weight=True；min_input_price=0.5 |
| 10 | MiniMax M2.1 | minimax | 33.4 | model_id=minimax-m2.1；open_weight=True；min_input_price=0.3 |
| 11 | Qwen3-235B-A22B-Thinking-2507 | qwen | 33.3 | model_id=qwen3-235b-a22b-thinking-2507；open_weight=True |
| 12 | Seed 1.8 | bytedance | 32.8 | model_id=seed-1.8；open_weight=False；min_input_price=0.25 |
| 13 | Qwen3 Max Thinking | qwen | 32.7 | model_id=qwen3-max-thinking；open_weight=False；min_input_price=1.2 |
| 14 | Seed 2.1 Turbo | bytedance | 32.4 | model_id=seed-2.1-turbo；open_weight=False |
| 15 | Qwen3.6-27B | qwen | 32.4 | model_id=qwen3.6-27b；open_weight=True；min_input_price=0.32 |
| 16 | DeepSeek-V4-Pro-Max | deepseek | 32.0 | model_id=deepseek-v4-pro-max；open_weight=True；min_input_price=1.3 |
| 17 | Qwen3 VL 235B A22B Thinking | qwen | 31.8 | model_id=qwen3-vl-235b-a22b-thinking；open_weight=True |
| 18 | Kimi K2.5 | moonshotai | 31.4 | model_id=kimi-k2.5；open_weight=True |
| 19 | Qwen3.5-35B-A3B | qwen | 31.2 | model_id=qwen3.5-35b-a3b；open_weight=True；min_input_price=0.14 |
| 20 | ERNIE 5.0 | baidu | 30.8 | model_id=ernie-5.0；open_weight=False |
| 21 | GPT-5 | openai | 29.4 | model_id=gpt-5-2025-08-07；open_weight=False |
| 22 | Qwen3.6-35B-A3B | qwen | 29.3 | model_id=qwen3.6-35b-a3b；open_weight=True；min_input_price=0.1 |
| 23 | DeepSeek-V4-Flash-0423 | deepseek | 29.1 | model_id=deepseek-v4-flash-0423；open_weight=True；min_input_price=0.09 |
| 24 | Solar Pro 4 | upstage | 28.6 | model_id=solar-pro4；open_weight=False；min_input_price=0.3 |
| 25 | DeepSeek-V4-Flash-Max | deepseek | 28.1 | model_id=deepseek-v4-flash-max；open_weight=True；min_input_price=0.09 |
| 26 | Qwen3-235B-A22B-Instruct-2507 | qwen | 27.8 | model_id=qwen3-235b-a22b-instruct-2507；open_weight=True；min_input_price=0.09 |
| 27 | Nemotron 3 Super (120B A12B) | nvidia | 27.1 | model_id=nemotron-3-super-120b-a12b；open_weight=True；min_input_price=0.085 |
| 28 | Qwen3 VL 32B Thinking | qwen | 27.1 | model_id=qwen3-vl-32b-thinking；open_weight=True |
| 29 | Qwen3 VL 235B A22B Instruct | qwen | 26.9 | model_id=qwen3-vl-235b-a22b-instruct；open_weight=True；min_input_price=0.2 |
| 30 | o1 (OpenAI) | openai | 26.8 | model_id=o1-2024-12-17；open_weight=False |
| … | *（本榜共 49 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 综合榜 · 医疗健康

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=healthcare，方法=trueskill，经 REST 获取）。原始返回 50 条，按模型名去重后 50 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.7 Max | qwen | 44.8 | model_id=qwen3.7-max；open_weight=False；min_input_price=1.25 |
| 2 | Qwen3.7-Plus | qwen | 42.1 | model_id=qwen3.7-plus；open_weight=False |
| 3 | Qwen3.6 Plus | qwen | 42.0 | model_id=qwen3.6-plus；open_weight=False；min_input_price=0.5 |
| 4 | Qwen3.5-397B-A17B | qwen | 39.2 | model_id=qwen3.5-397b-a17b；open_weight=True；min_input_price=0.45 |
| 5 | Claude Sonnet 5.5 | anthropic | 38.3 | model_id=claude-sonnet-5-5；open_weight=False；min_input_price=2.0 |
| 6 | Qwen3.5-122B-A10B | qwen | 38.2 | model_id=qwen3.5-122b-a10b；open_weight=True；min_input_price=0.29 |
| 7 | Muse Spark | meta | 36.9 | model_id=muse-spark；open_weight=False |
| 8 | Sakana Namazu | sakana | 36.3 | model_id=sakana-namazu；open_weight=False；min_input_price=0.95 |
| 9 | Claude Fable 5.2 | anthropic | 36.2 | model_id=claude-fable-5-2；open_weight=False；min_input_price=8.0 |
| 10 | Qwen3.6-27B | qwen | 36.1 | model_id=qwen3.6-27b；open_weight=True；min_input_price=0.32 |
| 11 | Kimi K2.5 | moonshotai | 35.8 | model_id=kimi-k2.5；open_weight=True |
| 12 | Gemini 3 Pro | google | 35.3 | model_id=gemini-3-pro-preview；open_weight=False |
| 13 | Qwen3.5-27B | qwen | 35.3 | model_id=qwen3.5-27b；open_weight=True；min_input_price=0.26 |
| 14 | Seed 1.8 | bytedance | 35.1 | model_id=seed-1.8；open_weight=False；min_input_price=0.25 |
| 15 | Nemotron 3 Ultra (550B A55B) | nvidia | 34.6 | model_id=nemotron-3-ultra-550b-a55b；open_weight=True；min_input_price=0.5 |
| 16 | GPT-6.1 Sol | openai | 34.3 | model_id=gpt-6.1-sol；open_weight=False；min_input_price=2.0 |
| 17 | Qwen3.6-35B-A3B | qwen | 33.4 | model_id=qwen3.6-35b-a3b；open_weight=True；min_input_price=0.1 |
| 18 | MiniMax M2.1 | minimax | 33.4 | model_id=minimax-m2.1；open_weight=True；min_input_price=0.3 |
| 19 | Qwen3 Max Thinking | qwen | 33.0 | model_id=qwen3-max-thinking；open_weight=False；min_input_price=1.2 |
| 20 | GPT-5 | openai | 32.4 | model_id=gpt-5-2025-08-07；open_weight=False |
| 21 | Seed 2.1 Pro | bytedance | 32.3 | model_id=seed-2.1-pro；open_weight=False |
| 22 | GPT-5.6 Sol | openai | 32.3 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5.0 |
| 23 | Qwen3-235B-A22B-Thinking-2507 | qwen | 32.2 | model_id=qwen3-235b-a22b-thinking-2507；open_weight=True |
| 24 | Claude Opus 5.5 | anthropic | 32.1 | model_id=claude-opus-5-5；open_weight=False；min_input_price=4.0 |
| 25 | Qwen3.5-35B-A3B | qwen | 32.0 | model_id=qwen3.5-35b-a3b；open_weight=True；min_input_price=0.14 |
| 26 | DeepSeek-V4-Pro-Max | deepseek | 32.0 | model_id=deepseek-v4-pro-max；open_weight=True；min_input_price=1.3 |
| 27 | GPT-5.2 | openai | 32.0 | model_id=gpt-5.2-2025-12-11；open_weight=False；min_input_price=1.75 |
| 28 | Qwen3 VL 235B A22B Thinking | qwen | 31.9 | model_id=qwen3-vl-235b-a22b-thinking；open_weight=True |
| 29 | Gemini 3 Flash | google | 31.5 | model_id=gemini-3-flash-preview；open_weight=False；min_input_price=0.5 |
| 30 | Claude Haiku 5.5 | anthropic | 31.5 | model_id=claude-haiku-5-5；open_weight=False；min_input_price=0.1 |
| … | *（本榜共 50 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 综合榜 · 科学

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-12　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=science，方法=trueskill，经 REST 获取）。原始返回 39 条，按模型名去重后 39 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench｜内容未变（沿用上次 as_of）

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Mythos 5.2 | anthropic | 26.9 | model_id=claude-mythos-5-2；open_weight=False；min_input_price=8.0 |
| 2 | GPT-6 Astra | openai | 20.6 | model_id=gpt-6-astra；open_weight=False；min_input_price=10.0 |
| 3 | Nemotron 3 Ultra (550B A55B) | nvidia | 20.2 | model_id=nemotron-3-ultra-550b-a55b；open_weight=True；min_input_price=0.5 |
| 4 | Claude Sonnet 5.5 | anthropic | 18.9 | model_id=claude-sonnet-5-5；open_weight=False；min_input_price=2.0 |
| 5 | Claude Opus 5 | anthropic | 18.8 | model_id=claude-opus-5；open_weight=False；min_input_price=5.0 |
| 6 | Claude Opus 5.5 | anthropic | 18.4 | model_id=claude-opus-5-5；open_weight=False；min_input_price=4.0 |
| 7 | Grok 4.5 | xai | 18.2 | model_id=grok-4.5；open_weight=False；min_input_price=2.0 |
| 8 | K2 Horizon 375B-A23B | ifm | 18.2 | model_id=k2-horizon-375b-a23b；open_weight=True |
| 9 | GPT-5.6 Sol | openai | 17.9 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5.0 |
| 10 | Seed 2.1 Turbo | bytedance | 17.3 | model_id=seed-2.1-turbo；open_weight=False |
| 11 | Mercury 3 | inceptionlabs | 15.9 | model_id=mercury-3；open_weight=False；min_input_price=0.1 |
| 12 | Muse Spark | meta | 15.5 | model_id=muse-spark；open_weight=False |
| 13 | Muse Spark Open | meta | 14.8 | model_id=muse-spark-open；open_weight=True；min_input_price=1.25 |
| 14 | K2 Horizon 32B | ifm | 14.4 | model_id=k2-horizon-32b；open_weight=True |
| 15 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 13.9 | model_id=nemotron-3.5-super-vl-120b-a12b；open_weight=True；min_input_price=0.2 |
| 16 | K2 Horizon MoVA 36B-A4B | ifm | 13.7 | model_id=k2-horizon-mova-36b-a4b；open_weight=True |
| 17 | Seed 2.1 Pro | bytedance | 12.4 | model_id=seed-2.1-pro；open_weight=False |
| 18 | Kimi K3.1 Pro | moonshotai | 11.5 | model_id=kimi-k3.1-pro；open_weight=True；min_input_price=2.0 |
| 19 | Beam 1.0 | reflection | 11.4 | model_id=beam-1.0-501b-a23b；open_weight=True；min_input_price=0.4 |
| 20 | GPT-5.5 Pro | openai | 11.0 | model_id=gpt-5.5-pro；open_weight=False |
| 21 | GPT-5.6 Terra | openai | 10.8 | model_id=gpt-5.6-terra；open_weight=False；min_input_price=2.0 |
| 22 | Hy3 | tencent | 9.8 | model_id=hy3；open_weight=True；min_input_price=0.14 |
| 23 | Gemini 4 Argon | google | 9.3 | model_id=gemini-4-argon；open_weight=False；min_input_price=2.0 |
| 24 | Claude Haiku 5.5 | anthropic | 9.3 | model_id=claude-haiku-5-5；open_weight=False；min_input_price=0.1 |
| 25 | Hy4 preview | tencent | 9.1 | model_id=hy4-preview；open_weight=True |
| 26 | Inkling | thinking-machines | 8.1 | model_id=inkling；open_weight=True；min_input_price=0.95 |
| 27 | Gemini 3.8 Flash | google | 7.7 | model_id=gemini-3.8-flash；open_weight=False；min_input_price=0.75 |
| 28 | GPT-5.5 | openai | 6.1 | model_id=gpt-5.5；open_weight=False；min_input_price=5.0 |
| 29 | Nemotron 3.5 Lightning (30B A3B) | nvidia | 5.2 | model_id=nemotron-3.5-lightning-30b-a3b；open_weight=True；min_input_price=0.08 |
| 30 | GPT-Rosalind | openai | 4.4 | model_id=gpt-rosalind-research；open_weight=False；min_input_price=5.0 |
| … | *（本榜共 39 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 综合榜 · 知识

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=knowledge，方法=trueskill，经 REST 获取）。原始返回 39 条，按模型名去重后 37 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Nemotron 3 Ultra (550B A55B) | nvidia | 23.7 | model_id=nemotron-3-ultra-550b-a55b；open_weight=True；min_input_price=0.5 |
| 2 | Muse Wonder Full | meta | 21.4 | model_id=muse-wonder-full-1.0；open_weight=False |
| 3 | Gemini 4 Argon | google | 20.5 | model_id=gemini-4-argon；open_weight=False；min_input_price=2.0 |
| 4 | Gemini 3.8 Flash | google | 18.2 | model_id=gemini-3.8-flash；open_weight=False；min_input_price=0.75 |
| 5 | Grok 4.5 | xai | 18.2 | model_id=grok-4.5；open_weight=False；min_input_price=2.0 |
| 6 | K2 Horizon 375B-A23B | ifm | 18.2 | model_id=k2-horizon-375b-a23b；open_weight=True |
| 7 | Kimi K3.1 Pro | moonshotai | 18.2 | model_id=kimi-k3.1-pro；open_weight=True；min_input_price=2.0 |
| 8 | Seed 2.1 Pro | bytedance | 17.5 | model_id=seed-2.1-pro；open_weight=False |
| 9 | Gemini 3.7 Flash | google | 16.2 | model_id=gemini-3.7-flash；open_weight=False；min_input_price=0.75 |
| 10 | Muse Wonder | meta | 16.0 | model_id=muse-wonder-1.0；open_weight=False；min_input_price=4.0 |
| 11 | Grok 4.7 | xai | 15.9 | model_id=grok-4.7；open_weight=False；min_input_price=2.0 |
| 12 | Mercury 3 | inceptionlabs | 15.9 | model_id=mercury-3；open_weight=False；min_input_price=0.1 |
| 13 | Hy4 preview | tencent | 15.5 | model_id=hy4-preview；open_weight=True |
| 14 | Muse Spark Open | meta | 14.8 | model_id=muse-spark-open；open_weight=True；min_input_price=1.25 |
| 15 | K2 Horizon 32B | ifm | 14.4 | model_id=k2-horizon-32b；open_weight=True |
| 16 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 13.9 | model_id=nemotron-3.5-super-vl-120b-a12b；open_weight=True；min_input_price=0.2 |
| 17 | K2 Horizon MoVA 36B-A4B | ifm | 13.7 | model_id=k2-horizon-mova-36b-a4b；open_weight=True |
| 18 | Seed 2.1 Turbo | bytedance | 12.6 | model_id=seed-2.1-turbo；open_weight=False |
| 19 | Mistral Large 4 | mistral | 11.6 | model_id=mistral-large-4；open_weight=True；min_input_price=0.7 |
| 20 | IBM Granite 4.2 30B | ibm | 11.5 | model_id=granite-4.2-30b；open_weight=True；min_input_price=0.16 |
| 21 | Beam 1.0 | reflection | 11.4 | model_id=beam-1.0-501b-a23b；open_weight=True；min_input_price=0.4 |
| 22 | LongCat-2.5 | meituan | 8.5 | model_id=longcat-2.5；open_weight=False；min_input_price=0.3 |
| 23 | Inkling | thinking-machines | 8.1 | model_id=inkling；open_weight=True；min_input_price=0.95 |
| 24 | IBM Granite 4.2 8B | ibm | 6.2 | model_id=granite-4.2-8b；open_weight=True；min_input_price=0.06 |
| 25 | Nemotron 3.5 Lightning (30B A3B) | nvidia | 5.2 | model_id=nemotron-3.5-lightning-30b-a3b；open_weight=True；min_input_price=0.08 |
| 26 | Seed 1.8 | bytedance | 4.5 | model_id=seed-1.8；open_weight=False；min_input_price=0.25 |
| 27 | Hy3 | tencent | 4.5 | model_id=hy3；open_weight=True；min_input_price=0.14 |
| 28 | MiMo-V2.6-Pro | xiaomi | 4.2 | model_id=mimo-v2.6-pro；open_weight=True；min_input_price=0.435 |
| 29 | LFM3-1.7B | liquid | 4.0 | model_id=lfm3-1.7b；open_weight=True |
| 30 | Nemotron 3.5 Bolt (74B A9B 24GB) | nvidia | 1.9 | model_id=nemotron-3.5-bolt-74b-a9b-24gb；open_weight=True |
| … | *（本榜共 37 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 综合榜 · 安全与对齐

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=safety，方法=trueskill，经 REST 获取）。原始返回 50 条，按模型名去重后 50 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 4 Carbon | google | 32.7 | model_id=gemini-4-carbon；open_weight=False；min_input_price=2.0 |
| 2 | GPT-6 Astra | openai | 30.6 | model_id=gpt-6-astra；open_weight=False；min_input_price=10.0 |
| 3 | GPT-5.6 Sol | openai | 27.4 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5.0 |
| 4 | MiMo-V2.6-Pro | xiaomi | 24.6 | model_id=mimo-v2.6-pro；open_weight=True；min_input_price=0.435 |
| 5 | Kimi K3.1 Pro | moonshotai | 23.7 | model_id=kimi-k3.1-pro；open_weight=True；min_input_price=2.0 |
| 6 | GPT-6 Cyber | openai | 23.4 | model_id=gpt-6-cyber；open_weight=False；min_input_price=20.0 |
| 7 | DeepSeek-V4.1-Flash | deepseek | 23.0 | model_id=deepseek-v4.1-flash；open_weight=True；min_input_price=0.22 |
| 8 | Claude Fable 5 | anthropic | 22.6 | model_id=claude-fable-5；open_weight=False；min_input_price=10.0 |
| 9 | GLM-5.3 | zai-org | 22.1 | model_id=glm-5.3；open_weight=True；min_input_price=1.2 |
| 10 | GPT-5.6 Terra | openai | 21.9 | model_id=gpt-5.6-terra；open_weight=False；min_input_price=2.0 |
| 11 | Claude Mythos Preview | anthropic | 19.8 | model_id=claude-mythos-preview；open_weight=False |
| 12 | Gemini 3.8 Flash Cyber | google | 18.7 | model_id=gemini-3.8-flash-cyber；open_weight=False |
| 13 | DeepSeek-V4-Pro-0813 | deepseek | 17.8 | model_id=deepseek-v4-pro-0813；open_weight=True；min_input_price=1.3 |
| 14 | Gemini 3.5 Flash Cyber | google | 16.7 | model_id=gemini-3.5-flash-cyber；open_weight=False |
| 15 | Gemini 4 Argon | google | 15.1 | model_id=gemini-4-argon；open_weight=False；min_input_price=2.0 |
| 16 | Mistral Large 4 | mistral | 14.6 | model_id=mistral-large-4；open_weight=True；min_input_price=0.7 |
| 17 | GPT-5.6 Luna | openai | 14.6 | model_id=gpt-5.6-luna；open_weight=False；min_input_price=0.2 |
| 18 | MiniMax M3.1 Flash | minimax | 14.5 | model_id=minimax-m3.1-flash；open_weight=False；min_input_price=0.15 |
| 19 | Gemini 1.5 Pro | google | 13.8 | model_id=gemini-1.5-pro；open_weight=False |
| 20 | Qwen3.8 Omni Flash | qwen | 13.8 | model_id=qwen3.8-omni-flash；open_weight=False |
| 21 | MiMo-V2.6-Flash | xiaomi | 13.8 | model_id=mimo-v2.6-flash；open_weight=True；min_input_price=0.14 |
| 22 | GPT-5.5 | openai | 12.4 | model_id=gpt-5.5；open_weight=False；min_input_price=5.0 |
| 23 | SWE-2 Flash | cognition | 12.2 | model_id=swe-2-flash；open_weight=False |
| 24 | LFM3-VL-2B | liquid | 12.1 | model_id=lfm3-vl-2b；open_weight=True |
| 25 | LFM2.5-VL-3B | liquid | 12.1 | model_id=lfm-2.5-vl-3b；open_weight=True |
| 26 | GPT-5.3 Codex | openai | 11.5 | model_id=gpt-5.3-codex；open_weight=False；min_input_price=1.75 |
| 27 | Grok 4.7 | xai | 11.3 | model_id=grok-4.7；open_weight=False；min_input_price=2.0 |
| 28 | Claude Opus 4.8 | anthropic | 10.2 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5.0 |
| 29 | Inkling | thinking-machines | 9.9 | model_id=inkling；open_weight=True；min_input_price=0.95 |
| 30 | Gemini 1.5 Flash | google | 9.9 | model_id=gemini-1.5-flash；open_weight=False |
| … | *（本榜共 50 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 综合榜 · 检索与联网

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-12　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=search，方法=trueskill，经 REST 获取）。原始返回 50 条，按模型名去重后 50 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-text｜内容未变（沿用上次 as_of）

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Kimi K3.1 Pro | moonshotai | 34.1 | model_id=kimi-k3.1-pro；open_weight=True；min_input_price=2.0 |
| 2 | Kimi K3 | moonshotai | 33.8 | model_id=kimi-k3；open_weight=True；min_input_price=2.85 |
| 3 | LongCat-2.5 | meituan | 32.8 | model_id=longcat-2.5；open_weight=False；min_input_price=0.3 |
| 4 | GPT-6 Astra | openai | 31.7 | model_id=gpt-6-astra；open_weight=False；min_input_price=10.0 |
| 5 | Claude Opus 5 | anthropic | 29.9 | model_id=claude-opus-5；open_weight=False；min_input_price=5.0 |
| 6 | ERNIE 5.5 Flash Preview | baidu | 29.8 | model_id=ernie-5.5-flash-preview；open_weight=False；min_input_price=0.28 |
| 7 | GPT-5.6 Sol | openai | 29.1 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5.0 |
| 8 | Inkling 2 Small | thinking-machines | 28.4 | model_id=inkling-2-small；open_weight=False；min_input_price=0.3 |
| 9 | GPT-5.5 Pro | openai | 27.7 | model_id=gpt-5.5-pro；open_weight=False |
| 10 | GPT-5.6 Terra | openai | 27.1 | model_id=gpt-5.6-terra；open_weight=False；min_input_price=2.0 |
| 11 | Claude Opus 4.8 | anthropic | 26.9 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5.0 |
| 12 | Kimi K2.6 | moonshotai | 26.0 | model_id=kimi-k2.6；open_weight=True；min_input_price=0.75 |
| 13 | Claude Mythos Preview | anthropic | 25.9 | model_id=claude-mythos-preview；open_weight=False |
| 14 | Hy4 preview | tencent | 25.9 | model_id=hy4-preview；open_weight=True |
| 15 | Claude Opus 4.6 | anthropic | 25.2 | model_id=claude-opus-4-6；open_weight=False；min_input_price=5.0 |
| 16 | Hy3 | tencent | 25.2 | model_id=hy3；open_weight=True；min_input_price=0.14 |
| 17 | Seed 2.1 Pro | bytedance | 24.7 | model_id=seed-2.1-pro；open_weight=False |
| 18 | Gemini 3.1 Pro | google | 24.2 | model_id=gemini-3.1-pro-preview；open_weight=False；min_input_price=2.0 |
| 19 | Seed 2.1 Turbo | bytedance | 23.7 | model_id=seed-2.1-turbo；open_weight=False |
| 20 | Claude Sonnet 5 | anthropic | 23.1 | model_id=claude-sonnet-5；open_weight=False；min_input_price=2.0 |
| 21 | Mistral Large 4 | mistral | 22.6 | model_id=mistral-large-4；open_weight=True；min_input_price=0.7 |
| 22 | Qwen3.8 Max | qwen | 22.3 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 23 | GPT-5.5 | openai | 22.1 | model_id=gpt-5.5；open_weight=False；min_input_price=5.0 |
| 24 | Kimi K2.5 | moonshotai | 21.2 | model_id=kimi-k2.5；open_weight=True |
| 25 | MiniMax M3 | minimax | 21.1 | model_id=minimax-m3；open_weight=True；min_input_price=0.28 |
| 26 | DeepSeek-V4-Pro-Max | deepseek | 19.6 | model_id=deepseek-v4-pro-max；open_weight=True；min_input_price=1.3 |
| 27 | GPT-5.6 Luna | openai | 19.1 | model_id=gpt-5.6-luna；open_weight=False；min_input_price=0.2 |
| 28 | GPT-5.4 | openai | 18.7 | model_id=gpt-5.4；open_weight=False；min_input_price=2.5 |
| 29 | Muse Spark 1.3 | meta | 18.7 | model_id=muse-spark-1.3；open_weight=False；min_input_price=0.1 |
| 30 | GLM-5.1 | zai-org | 18.3 | model_id=glm-5.1；open_weight=True；min_input_price=1.05 |
| … | *（本榜共 50 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 综合榜 · 空间推理

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-12　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=spatial_reasoning，方法=trueskill，经 REST 获取）。原始返回 50 条，按模型名去重后 50 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-media｜内容未变（沿用上次 as_of）

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-6 Astra | openai | 36.5 | model_id=gpt-6-astra；open_weight=False；min_input_price=10.0 |
| 2 | Qwen3.8 Max | qwen | 33.0 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 3 | Qwen3.8-Flash-Next | qwen | 31.7 | model_id=qwen3.8-flash-next；open_weight=True |
| 4 | Qwen3.8 Flash | qwen | 31.7 | model_id=qwen3.8-flash；open_weight=False；min_input_price=0.15 |
| 5 | Qwen3.7-Plus | qwen | 30.7 | model_id=qwen3.7-plus；open_weight=False |
| 6 | Seed 2.1 Pro | bytedance | 28.8 | model_id=seed-2.1-pro；open_weight=False |
| 7 | GPT-5.6 Sol | openai | 28.6 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5.0 |
| 8 | Claude Opus 4.8 | anthropic | 28.2 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5.0 |
| 9 | GPT-5.5 | openai | 28.1 | model_id=gpt-5.5；open_weight=False；min_input_price=5.0 |
| 10 | Gemini 4 Argon | google | 28.0 | model_id=gemini-4-argon；open_weight=False；min_input_price=2.0 |
| 11 | Qwen3.6-27B | qwen | 27.9 | model_id=qwen3.6-27b；open_weight=True；min_input_price=0.32 |
| 12 | Qwen3.6 Plus | qwen | 27.8 | model_id=qwen3.6-plus；open_weight=False；min_input_price=0.5 |
| 13 | Claude Opus 4.6 | anthropic | 27.0 | model_id=claude-opus-4-6；open_weight=False；min_input_price=5.0 |
| 14 | Gemini 4 Carbon | google | 26.9 | model_id=gemini-4-carbon；open_weight=False；min_input_price=2.0 |
| 15 | Qwen3.5-122B-A10B | qwen | 26.5 | model_id=qwen3.5-122b-a10b；open_weight=True；min_input_price=0.29 |
| 16 | GPT-5.2 | openai | 26.4 | model_id=gpt-5.2-2025-12-11；open_weight=False；min_input_price=1.75 |
| 17 | Qwen3.5-27B | qwen | 26.1 | model_id=qwen3.5-27b；open_weight=True；min_input_price=0.26 |
| 18 | Seed 2.1 Turbo | bytedance | 26.1 | model_id=seed-2.1-turbo；open_weight=False |
| 19 | Seed 1.8 | bytedance | 25.9 | model_id=seed-1.8；open_weight=False；min_input_price=0.25 |
| 20 | Muse Spark | meta | 25.7 | model_id=muse-spark；open_weight=False |
| 21 | GPT-5.4 | openai | 25.5 | model_id=gpt-5.4；open_weight=False；min_input_price=2.5 |
| 22 | Qwen3.7 Max | qwen | 25.2 | model_id=qwen3.7-max；open_weight=False；min_input_price=1.25 |
| 23 | Gemini 3.1 Pro | google | 25.1 | model_id=gemini-3.1-pro-preview；open_weight=False；min_input_price=2.0 |
| 24 | Qwen3.8-27B | qwen | 24.7 | model_id=qwen3.8-27b；open_weight=True；min_input_price=0.4 |
| 25 | Qwen3.5-35B-A3B | qwen | 24.3 | model_id=qwen3.5-35b-a3b；open_weight=True；min_input_price=0.14 |
| 26 | GPT-5.2 Pro | openai | 23.9 | model_id=gpt-5.2-pro-2025-12-11；open_weight=False |
| 27 | Qwen3.6-35B-A3B | qwen | 23.7 | model_id=qwen3.6-35b-a3b；open_weight=True；min_input_price=0.1 |
| 28 | GPT-5.6 Terra | openai | 23.0 | model_id=gpt-5.6-terra；open_weight=False；min_input_price=2.0 |
| 29 | Gemini 3.5 Flash | google | 22.6 | model_id=gemini-3.5-flash；open_weight=False；min_input_price=1.5 |
| 30 | Qwen3 VL 235B A22B Thinking | qwen | 22.1 | model_id=qwen3-vl-235b-a22b-thinking；open_weight=True |
| … | *（本榜共 50 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 综合榜 · 视频理解

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-12　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=video，方法=trueskill，经 REST 获取）。原始返回 35 条，按模型名去重后 35 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-media｜内容未变（沿用上次 as_of）

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Seed 2.1 Pro | bytedance | 34.3 | model_id=seed-2.1-pro；open_weight=False |
| 2 | Qwen3.5-122B-A10B | qwen | 30.6 | model_id=qwen3.5-122b-a10b；open_weight=True；min_input_price=0.29 |
| 3 | GLM-5.3-Flash | zai-org | 30.5 | model_id=glm-5.3-flash；open_weight=True；min_input_price=0.15 |
| 4 | Seed 2.1 Turbo | bytedance | 27.6 | model_id=seed-2.1-turbo；open_weight=False |
| 5 | Qwen3.6-27B | qwen | 26.7 | model_id=qwen3.6-27b；open_weight=True；min_input_price=0.32 |
| 6 | Seed 1.8 | bytedance | 26.3 | model_id=seed-1.8；open_weight=False；min_input_price=0.25 |
| 7 | Qwen3.5-27B | qwen | 26.0 | model_id=qwen3.5-27b；open_weight=True；min_input_price=0.26 |
| 8 | Qwen3.7-Plus | qwen | 25.3 | model_id=qwen3.7-plus；open_weight=False |
| 9 | Qwen3.8 Max | qwen | 24.4 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 10 | Qwen3.6-35B-A3B | qwen | 23.9 | model_id=qwen3.6-35b-a3b；open_weight=True；min_input_price=0.1 |
| 11 | Qwen3.5-35B-A3B | qwen | 22.9 | model_id=qwen3.5-35b-a3b；open_weight=True；min_input_price=0.14 |
| 12 | Qwen3.6 Plus | qwen | 21.9 | model_id=qwen3.6-plus；open_weight=False；min_input_price=0.5 |
| 13 | Kimi K2.5 | moonshotai | 21.8 | model_id=kimi-k2.5；open_weight=True |
| 14 | Qwen3 VL 235B A22B Instruct | qwen | 20.4 | model_id=qwen3-vl-235b-a22b-instruct；open_weight=True；min_input_price=0.2 |
| 15 | Qwen3 VL 32B Thinking | qwen | 18.5 | model_id=qwen3-vl-32b-thinking；open_weight=True |
| 16 | Qwen3 VL 30B A3B Instruct | qwen | 18.2 | model_id=qwen3-vl-30b-a3b-instruct；open_weight=True；min_input_price=0.15 |
| 17 | Qwen3 VL 235B A22B Thinking | qwen | 17.8 | model_id=qwen3-vl-235b-a22b-thinking；open_weight=True |
| 18 | GPT-5 | openai | 16.2 | model_id=gpt-5-2025-08-07；open_weight=False |
| 19 | Qwen2-VL-72B-Instruct | qwen | 16.1 | model_id=qwen2-vl-72b；open_weight=True |
| 20 | Qwen3 VL 30B A3B Thinking | qwen | 15.1 | model_id=qwen3-vl-30b-a3b-thinking；open_weight=True |
| 21 | Qwen3 VL 32B Instruct | qwen | 15.1 | model_id=qwen3-vl-32b-instruct；open_weight=True |
| 22 | Qwen2.5 VL 72B Instruct | qwen | 13.9 | model_id=qwen2.5-vl-72b；open_weight=True |
| 23 | Seed 2.0 Mini | bytedance | 12.8 | model_id=seed-2.0-mini；open_weight=False；min_input_price=0.1 |
| 24 | Qwen2.5-Omni-7B | qwen | 10.7 | model_id=qwen2.5-omni-7b；open_weight=True |
| 25 | MiMo-V2.5 | xiaomi | 9.8 | model_id=mimo-v2.5；open_weight=True；min_input_price=0.168 |
| 26 | Qwen2.5 VL 32B Instruct | qwen | 9.8 | model_id=qwen2.5-vl-32b；open_weight=True |
| 27 | Nova 2 Lite | amazon | 9.7 | model_id=nova-2-lite；open_weight=False；min_input_price=0.3 |
| 28 | Qwen3 VL 8B Thinking | qwen | 8.3 | model_id=qwen3-vl-8b-thinking；open_weight=True |
| 29 | Qwen3 VL 4B Thinking | qwen | 8.0 | model_id=qwen3-vl-4b-thinking；open_weight=True |
| 30 | Qwen2.5 VL 7B Instruct | qwen | 6.3 | model_id=qwen2.5-vl-7b；open_weight=True |
| … | *（本榜共 35 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 综合榜 · 生物学

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=biology，方法=trueskill，经 REST 获取）。原始返回 50 条，按模型名去重后 50 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 3.1 Pro | google | 41.5 | model_id=gemini-3.1-pro-preview；open_weight=False；min_input_price=2.0 |
| 2 | GPT-6 Astra | openai | 40.8 | model_id=gpt-6-astra；open_weight=False；min_input_price=10.0 |
| 3 | GPT-5.6 Sol | openai | 39.8 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5.0 |
| 4 | Claude Mythos Preview | anthropic | 39.7 | model_id=claude-mythos-preview；open_weight=False |
| 5 | Claude Opus 4.7 | anthropic | 38.2 | model_id=claude-opus-4-7；open_weight=False；min_input_price=5.0 |
| 6 | GPT-5.5 | openai | 37.8 | model_id=gpt-5.5；open_weight=False；min_input_price=5.0 |
| 7 | Claude Opus 4.8 | anthropic | 37.7 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5.0 |
| 8 | Qwen3.7 Max | qwen | 37.4 | model_id=qwen3.7-max；open_weight=False；min_input_price=1.25 |
| 9 | Kimi K3 | moonshotai | 37.3 | model_id=kimi-k3；open_weight=True；min_input_price=2.85 |
| 10 | GPT-5.2 Pro | openai | 36.8 | model_id=gpt-5.2-pro-2025-12-11；open_weight=False |
| 11 | Inkling 2 Small | thinking-machines | 36.4 | model_id=inkling-2-small；open_weight=False；min_input_price=0.3 |
| 12 | Grok 4.5 | xai | 36.2 | model_id=grok-4.5；open_weight=False；min_input_price=2.0 |
| 13 | GPT-5.6 Terra | openai | 35.9 | model_id=gpt-5.6-terra；open_weight=False；min_input_price=2.0 |
| 14 | Kimi K3.1 Pro | moonshotai | 35.6 | model_id=kimi-k3.1-pro；open_weight=True；min_input_price=2.0 |
| 15 | Muse Spark Open | meta | 35.5 | model_id=muse-spark-open；open_weight=True；min_input_price=1.25 |
| 16 | GPT-5.4 | openai | 35.5 | model_id=gpt-5.4；open_weight=False；min_input_price=2.5 |
| 17 | Mistral Large 4 | mistral | 35.4 | model_id=mistral-large-4；open_weight=True；min_input_price=0.7 |
| 18 | Kimi K2.6 | moonshotai | 35.3 | model_id=kimi-k2.6；open_weight=True；min_input_price=0.75 |
| 19 | Qwen3.8 Max | qwen | 35.0 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 20 | Qwen3.7-Plus | qwen | 34.8 | model_id=qwen3.7-plus；open_weight=False |
| 21 | GPT-5.2 | openai | 34.6 | model_id=gpt-5.2-2025-12-11；open_weight=False；min_input_price=1.75 |
| 22 | Beam 1.0 | reflection | 34.5 | model_id=beam-1.0-501b-a23b；open_weight=True；min_input_price=0.4 |
| 23 | GPT-5.6 Luna | openai | 34.3 | model_id=gpt-5.6-luna；open_weight=False；min_input_price=0.2 |
| 24 | Seed 2.1 Pro | bytedance | 34.2 | model_id=seed-2.1-pro；open_weight=False |
| 25 | Gemini 3 Pro | google | 34.1 | model_id=gemini-3-pro-preview；open_weight=False |
| 26 | Qwen3.8-Flash-Next | qwen | 33.8 | model_id=qwen3.8-flash-next；open_weight=True |
| 27 | Qwen3.8 Flash | qwen | 33.6 | model_id=qwen3.8-flash；open_weight=False；min_input_price=0.15 |
| 28 | Claude Opus 4.6 | anthropic | 33.4 | model_id=claude-opus-4-6；open_weight=False；min_input_price=5.0 |
| 29 | Claude Mythos 5.2 | anthropic | 33.3 | model_id=claude-mythos-5-2；open_weight=False；min_input_price=8.0 |
| 30 | GLM-5.2 | zai-org | 33.0 | model_id=glm-5.2；open_weight=True；min_input_price=0.75 |
| … | *（本榜共 50 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 综合榜 · 物理学

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-12　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=physics，方法=trueskill，经 REST 获取）。原始返回 50 条，按模型名去重后 50 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench｜内容未变（沿用上次 as_of）

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Gemini 3.1 Pro | google | 41.5 | model_id=gemini-3.1-pro-preview；open_weight=False；min_input_price=2.0 |
| 2 | Qwen3.7 Max | qwen | 41.3 | model_id=qwen3.7-max；open_weight=False；min_input_price=1.25 |
| 3 | GPT-6 Astra | openai | 40.8 | model_id=gpt-6-astra；open_weight=False；min_input_price=10.0 |
| 4 | GPT-5.6 Sol | openai | 39.8 | model_id=gpt-5.6-sol；open_weight=False；min_input_price=5.0 |
| 5 | Claude Mythos Preview | anthropic | 39.7 | model_id=claude-mythos-preview；open_weight=False |
| 6 | Gemini 3 Pro | google | 39.4 | model_id=gemini-3-pro-preview；open_weight=False |
| 7 | Qwen3.7-Plus | qwen | 38.3 | model_id=qwen3.7-plus；open_weight=False |
| 8 | Kimi K3.1 Pro | moonshotai | 38.3 | model_id=kimi-k3.1-pro；open_weight=True；min_input_price=2.0 |
| 9 | Claude Opus 4.7 | anthropic | 38.2 | model_id=claude-opus-4-7；open_weight=False；min_input_price=5.0 |
| 10 | GPT-5.5 | openai | 37.8 | model_id=gpt-5.5；open_weight=False；min_input_price=5.0 |
| 11 | Claude Opus 4.8 | anthropic | 37.7 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5.0 |
| 12 | Qwen3.6 Plus | qwen | 37.6 | model_id=qwen3.6-plus；open_weight=False；min_input_price=0.5 |
| 13 | Kimi K3 | moonshotai | 37.3 | model_id=kimi-k3；open_weight=True；min_input_price=2.85 |
| 14 | Seed 2.1 Pro | bytedance | 37.3 | model_id=seed-2.1-pro；open_weight=False |
| 15 | Gemini 3 Flash | google | 36.8 | model_id=gemini-3-flash-preview；open_weight=False；min_input_price=0.5 |
| 16 | GPT-5.2 Pro | openai | 36.8 | model_id=gpt-5.2-pro-2025-12-11；open_weight=False |
| 17 | Inkling 2 Small | thinking-machines | 36.4 | model_id=inkling-2-small；open_weight=False；min_input_price=0.3 |
| 18 | Grok 4.5 | xai | 36.2 | model_id=grok-4.5；open_weight=False；min_input_price=2.0 |
| 19 | GPT-5.6 Terra | openai | 35.9 | model_id=gpt-5.6-terra；open_weight=False；min_input_price=2.0 |
| 20 | Muse Spark Open | meta | 35.5 | model_id=muse-spark-open；open_weight=True；min_input_price=1.25 |
| 21 | GPT-5.4 | openai | 35.5 | model_id=gpt-5.4；open_weight=False；min_input_price=2.5 |
| 22 | Mistral Large 4 | mistral | 35.4 | model_id=mistral-large-4；open_weight=True；min_input_price=0.7 |
| 23 | Kimi K2.6 | moonshotai | 35.3 | model_id=kimi-k2.6；open_weight=True；min_input_price=0.75 |
| 24 | Qwen3.8 Max | qwen | 35.0 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 25 | Qwen3.5-397B-A17B | qwen | 35.0 | model_id=qwen3.5-397b-a17b；open_weight=True；min_input_price=0.45 |
| 26 | GPT-5.2 | openai | 34.6 | model_id=gpt-5.2-2025-12-11；open_weight=False；min_input_price=1.75 |
| 27 | Beam 1.0 | reflection | 34.5 | model_id=beam-1.0-501b-a23b；open_weight=True；min_input_price=0.4 |
| 28 | Hy4 preview | tencent | 34.5 | model_id=hy4-preview；open_weight=True |
| 29 | GPT-5.6 Luna | openai | 34.3 | model_id=gpt-5.6-luna；open_weight=False；min_input_price=0.2 |
| 30 | Seed 2.1 Turbo | bytedance | 34.0 | model_id=seed-2.1-turbo；open_weight=False |
| … | *（本榜共 50 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 综合榜 · 结构化输出

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=structured_output，方法=trueskill，经 REST 获取）。原始返回 50 条，按模型名去重后 50 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | LFM3-1.7B | liquid | 34.4 | model_id=lfm3-1.7b；open_weight=True |
| 2 | Qwen3.6 Plus | qwen | 33.2 | model_id=qwen3.6-plus；open_weight=False；min_input_price=0.5 |
| 3 | Qwen3.7-Plus | qwen | 32.4 | model_id=qwen3.7-plus；open_weight=False |
| 4 | Qwen3.5-397B-A17B | qwen | 28.7 | model_id=qwen3.5-397b-a17b；open_weight=True；min_input_price=0.45 |
| 5 | MiniMax M3 | minimax | 28.7 | model_id=minimax-m3；open_weight=True；min_input_price=0.28 |
| 6 | Qwen3.5-122B-A10B | qwen | 27.8 | model_id=qwen3.5-122b-a10b；open_weight=True；min_input_price=0.29 |
| 7 | Beam 1.0 | reflection | 27.6 | model_id=beam-1.0-501b-a23b；open_weight=True；min_input_price=0.4 |
| 8 | Qwen3.7 Max | qwen | 26.8 | model_id=qwen3.7-max；open_weight=False；min_input_price=1.25 |
| 9 | Qwen3.5-27B | qwen | 26.4 | model_id=qwen3.5-27b；open_weight=True；min_input_price=0.26 |
| 10 | Qwen3.8 Max | qwen | 26.2 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 11 | Qwen3.6-35B-A3B | qwen | 26.0 | model_id=qwen3.6-35b-a3b；open_weight=True；min_input_price=0.1 |
| 12 | Qwen3 Max Thinking | qwen | 25.9 | model_id=qwen3-max-thinking；open_weight=False；min_input_price=1.2 |
| 13 | Ling 3.0 Flash | inclusionai | 24.5 | model_id=ling-3.0-flash；open_weight=False；min_input_price=0.06 |
| 14 | Qwen3.5-35B-A3B | qwen | 24.5 | model_id=qwen3.5-35b-a3b；open_weight=True；min_input_price=0.14 |
| 15 | Claude 3.7 Sonnet | anthropic | 24.4 | model_id=claude-3-7-sonnet-20250219；open_weight=False |
| 16 | Qwen3-235B-A22B-Thinking-2507 | qwen | 24.4 | model_id=qwen3-235b-a22b-thinking-2507；open_weight=True |
| 17 | Qwen3 VL 235B A22B Thinking | qwen | 24.4 | model_id=qwen3-vl-235b-a22b-thinking；open_weight=True |
| 18 | Qwen3.8-27B | qwen | 24.0 | model_id=qwen3.8-27b；open_weight=True；min_input_price=0.4 |
| 19 | GLM-4.5 | zai-org | 23.7 | model_id=glm-4.5；open_weight=True |
| 20 | MAI-Thinking-1 | microsoft | 23.5 | model_id=mai-thinking-1；open_weight=False |
| 21 | Qwen3-Next-80B-A3B-Thinking | qwen | 23.3 | model_id=qwen3-next-80b-a3b-thinking；open_weight=True |
| 22 | Nova Pro | amazon | 23.2 | model_id=nova-pro；open_weight=False |
| 23 | Llama 3.3 70B Instruct | meta | 23.1 | model_id=llama-3.3-70b-instruct；open_weight=True；min_input_price=0.1 |
| 24 | Qwen3 VL 32B Thinking | qwen | 22.4 | model_id=qwen3-vl-32b-thinking；open_weight=True |
| 25 | o3-mini | openai | 22.4 | model_id=o3-mini；open_weight=False |
| 26 | Nemotron 3 Ultra (550B A55B) | nvidia | 22.2 | model_id=nemotron-3-ultra-550b-a55b；open_weight=True；min_input_price=0.5 |
| 27 | GLM-4.5-Air | zai-org | 22.2 | model_id=glm-4.5-air；open_weight=True |
| 28 | Kimi K2.5 | moonshotai | 22.0 | model_id=kimi-k2.5；open_weight=True |
| 29 | Qwen3.5-9B | qwen | 21.8 | model_id=qwen3.5-9b；open_weight=True；min_input_price=0.1 |
| 30 | Qwen3 VL 235B A22B Instruct | qwen | 21.7 | model_id=qwen3-vl-235b-a22b-instruct；open_weight=True；min_input_price=0.2 |
| … | *（本榜共 50 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 综合榜 · 创造力

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-12　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=creativity，方法=trueskill，经 REST 获取）。原始返回 50 条，按模型名去重后 49 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-text｜内容未变（沿用上次 as_of）

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3-235B-A22B-Thinking-2507 | qwen | 27.8 | model_id=qwen3-235b-a22b-thinking-2507；open_weight=True |
| 2 | Qwen3 235B A22B | qwen | 26.1 | model_id=qwen3-235b-a22b；open_weight=True |
| 3 | Qwen3-235B-A22B-Instruct-2507 | qwen | 24.7 | model_id=qwen3-235b-a22b-instruct-2507；open_weight=True；min_input_price=0.09 |
| 4 | Qwen3 32B | qwen | 24.5 | model_id=qwen3-32b；open_weight=True；min_input_price=0.08 |
| 5 | MiMo-V2-Flash | xiaomi | 24.2 | model_id=mimo-v2-flash；open_weight=True |
| 6 | Qwen3 VL 235B A22B Instruct | qwen | 24.0 | model_id=qwen3-vl-235b-a22b-instruct；open_weight=True；min_input_price=0.2 |
| 7 | Qwen3-Next-80B-A3B-Instruct | qwen | 23.6 | model_id=qwen3-next-80b-a3b-instruct；open_weight=True；min_input_price=0.09 |
| 8 | Qwen2.5 72B Instruct | qwen | 23.6 | model_id=qwen-2.5-72b-instruct；open_weight=True；min_input_price=0.36 |
| 9 | Llama-3.3 Nemotron Super 49B v1 | nvidia | 23.3 | model_id=llama-3.3-nemotron-super-49b-v1；open_weight=True |
| 10 | Hermes 3 70B | nous-research | 23.3 | model_id=hermes-3-70b；open_weight=True；min_input_price=0.7 |
| 11 | Qwen3 30B A3B | qwen | 21.7 | model_id=qwen3-30b-a3b；open_weight=True；min_input_price=0.1 |
| 12 | Hermes 3 405B | nous-research | 21.6 | model_id=hermes-3-405b；open_weight=True；min_input_price=1.0 |
| 13 | Qwen3 VL 235B A22B Thinking | qwen | 21.5 | model_id=qwen3-vl-235b-a22b-thinking；open_weight=True |
| 14 | DeepSeek-V2.5 | deepseek | 19.6 | model_id=deepseek-v2.5；open_weight=True |
| 15 | Grok-4.1 Thinking | xai | 18.9 | model_id=grok-4.1-thinking-2025-11-17；open_weight=False |
| 16 | Mistral Small 3 24B Instruct | mistral | 18.1 | model_id=mistral-small-24b-instruct-2501；open_weight=True；min_input_price=0.05 |
| 17 | Qwen3 14B | qwen | 17.9 | model_id=qwen3-14b；open_weight=True；min_input_price=0.12 |
| 18 | Phi 4 Reasoning Plus | microsoft | 17.5 | model_id=phi-4-reasoning-plus；open_weight=True |
| 19 | Nemotron 3 Super (120B A12B) | nvidia | 16.9 | model_id=nemotron-3-super-120b-a12b；open_weight=True；min_input_price=0.085 |
| 20 | Qwen3 VL 32B Instruct | qwen | 16.7 | model_id=qwen3-vl-32b-instruct；open_weight=True |
| 21 | Qwen3 VL 32B Thinking | qwen | 16.7 | model_id=qwen3-vl-32b-thinking；open_weight=True |
| 22 | Qwen2.5 7B Instruct | qwen | 16.1 | model_id=qwen-2.5-7b-instruct；open_weight=True |
| 23 | Sarvam-105B | sarvamai | 15.7 | model_id=sarvam-105b；open_weight=True |
| 24 | Phi 4 | microsoft | 15.6 | model_id=phi-4；open_weight=True；min_input_price=0.07 |
| 25 | Granite 3.3 8B Instruct | ibm | 15.2 | model_id=granite-3.3-8b-instruct；open_weight=True |
| 26 | Granite 3.3 8B Base | ibm | 15.2 | model_id=granite-3.3-8b-base；open_weight=True |
| 27 | Grok-4.1 | xai | 15.0 | model_id=grok-4.1-2025-11-17；open_weight=False |
| 28 | Phi 4 Reasoning | microsoft | 14.7 | model_id=phi-4-reasoning；open_weight=True |
| 29 | IBM Granite 4.2 30B | ibm | 14.5 | model_id=granite-4.2-30b；open_weight=True；min_input_price=0.16 |
| 30 | Ministral 8B Instruct | mistral | 14.2 | model_id=ministral-8b-instruct-2410；open_weight=True |
| … | *（本榜共 49 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 综合榜 · 经济学

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-12　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=economics，方法=trueskill，经 REST 获取）。原始返回 40 条，按模型名去重后 40 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 official-bench｜内容未变（沿用上次 as_of）

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.7 Max | qwen | 28.5 | model_id=qwen3.7-max；open_weight=False；min_input_price=1.25 |
| 2 | Qwen3.6 Plus | qwen | 27.0 | model_id=qwen3.6-plus；open_weight=False；min_input_price=0.5 |
| 3 | Qwen3.7-Plus | qwen | 25.7 | model_id=qwen3.7-plus；open_weight=False |
| 4 | Seed 2.1 Pro | bytedance | 24.5 | model_id=seed-2.1-pro；open_weight=False |
| 5 | Qwen3.5-397B-A17B | qwen | 23.5 | model_id=qwen3.5-397b-a17b；open_weight=True；min_input_price=0.45 |
| 6 | Seed 2.1 Turbo | bytedance | 22.6 | model_id=seed-2.1-turbo；open_weight=False |
| 7 | Qwen3 Max Thinking | qwen | 21.7 | model_id=qwen3-max-thinking；open_weight=False；min_input_price=1.2 |
| 8 | Qwen3.5-122B-A10B | qwen | 20.8 | model_id=qwen3.5-122b-a10b；open_weight=True；min_input_price=0.29 |
| 9 | Qwen3.6-27B | qwen | 20.0 | model_id=qwen3.6-27b；open_weight=True；min_input_price=0.32 |
| 10 | Qwen3.5-27B | qwen | 19.2 | model_id=qwen3.5-27b；open_weight=True；min_input_price=0.26 |
| 11 | Qwen3 Max | qwen | 18.5 | model_id=qwen3-max；open_weight=False；min_input_price=1.2 |
| 12 | Qwen3-235B-A22B-Thinking-2507 | qwen | 17.7 | model_id=qwen3-235b-a22b-thinking-2507；open_weight=True |
| 13 | Seed 1.8 | bytedance | 17.0 | model_id=seed-1.8；open_weight=False；min_input_price=0.25 |
| 14 | Nova Pro | amazon | 16.5 | model_id=nova-pro；open_weight=False |
| 15 | Qwen3.6-35B-A3B | qwen | 16.3 | model_id=qwen3.6-35b-a3b；open_weight=True；min_input_price=0.1 |
| 16 | Qwen3 VL 235B A22B Thinking | qwen | 15.6 | model_id=qwen3-vl-235b-a22b-thinking；open_weight=True |
| 17 | Qwen3.5-35B-A3B | qwen | 14.9 | model_id=qwen3.5-35b-a3b；open_weight=True；min_input_price=0.14 |
| 18 | Qwen3-235B-A22B-Instruct-2507 | qwen | 14.2 | model_id=qwen3-235b-a22b-instruct-2507；open_weight=True；min_input_price=0.09 |
| 19 | Seed 2.0 Mini | bytedance | 13.5 | model_id=seed-2.0-mini；open_weight=False；min_input_price=0.1 |
| 20 | Qwen3-Next-80B-A3B-Thinking | qwen | 12.8 | model_id=qwen3-next-80b-a3b-thinking；open_weight=True |
| 21 | Qwen3 VL 235B A22B Instruct | qwen | 12.1 | model_id=qwen3-vl-235b-a22b-instruct；open_weight=True；min_input_price=0.2 |
| 22 | Qwen3 VL 32B Thinking | qwen | 11.3 | model_id=qwen3-vl-32b-thinking；open_weight=True |
| 23 | Qwen3-Next-80B-A3B-Instruct | qwen | 10.6 | model_id=qwen3-next-80b-a3b-instruct；open_weight=True；min_input_price=0.09 |
| 24 | Qwen3.5-9B | qwen | 9.9 | model_id=qwen3.5-9b；open_weight=True；min_input_price=0.1 |
| 25 | Nova Lite | amazon | 9.4 | model_id=nova-lite；open_weight=False |
| 26 | Kimi K2-Instruct-0905 | moonshotai | 9.2 | model_id=kimi-k2-instruct-0905；open_weight=True |
| 27 | Kimi K2 Instruct | moonshotai | 9.2 | model_id=kimi-k2-instruct；open_weight=True |
| 28 | Qwen3 VL 30B A3B Thinking | qwen | 8.5 | model_id=qwen3-vl-30b-a3b-thinking；open_weight=True |
| 29 | Qwen3 VL 32B Instruct | qwen | 7.7 | model_id=qwen3-vl-32b-instruct；open_weight=True |
| 30 | Qwen3 VL 30B A3B Instruct | qwen | 6.8 | model_id=qwen3-vl-30b-a3b-instruct；open_weight=True；min_input_price=0.15 |
| … | *（本榜共 40 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 综合榜 · 图像转文字（OCR/VQA）

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=image_to_text，方法=trueskill，经 REST 获取）。原始返回 50 条，按模型名去重后 50 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-media。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.7-Plus | qwen | 31.6 | model_id=qwen3.7-plus；open_weight=False |
| 2 | Kimi K2.5 | moonshotai | 28.4 | model_id=kimi-k2.5；open_weight=True |
| 3 | Seed 1.8 | bytedance | 28.4 | model_id=seed-1.8；open_weight=False；min_input_price=0.25 |
| 4 | Qwen3 VL 235B A22B Instruct | qwen | 28.0 | model_id=qwen3-vl-235b-a22b-instruct；open_weight=True；min_input_price=0.2 |
| 5 | Qwen3.5-122B-A10B | qwen | 27.2 | model_id=qwen3.5-122b-a10b；open_weight=True；min_input_price=0.29 |
| 6 | Seed 2.1 Pro | bytedance | 26.9 | model_id=seed-2.1-pro；open_weight=False |
| 7 | Qwen3 VL 32B Thinking | qwen | 26.6 | model_id=qwen3-vl-32b-thinking；open_weight=True |
| 8 | Qwen3 VL 235B A22B Thinking | qwen | 26.3 | model_id=qwen3-vl-235b-a22b-thinking；open_weight=True |
| 9 | GLM-5V-Turbo | zai-org | 25.6 | model_id=glm-5v-turbo；open_weight=False |
| 10 | Qwen3 VL 8B Instruct | qwen | 25.2 | model_id=qwen3-vl-8b-instruct；open_weight=True |
| 11 | Qwen3 VL 32B Instruct | qwen | 25.0 | model_id=qwen3-vl-32b-instruct；open_weight=True |
| 12 | Qwen2.5 VL 7B Instruct | qwen | 23.8 | model_id=qwen2.5-vl-7b；open_weight=True |
| 13 | LFM3-VL-2B | liquid | 23.8 | model_id=lfm3-vl-2b；open_weight=True |
| 14 | Seed 2.1 Turbo | bytedance | 23.5 | model_id=seed-2.1-turbo；open_weight=False |
| 15 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 23.5 | model_id=nemotron-3.5-super-vl-120b-a12b；open_weight=True；min_input_price=0.2 |
| 16 | Muse Spark Open | meta | 23.4 | model_id=muse-spark-open；open_weight=True；min_input_price=1.25 |
| 17 | Nova 2 Pro | amazon | 22.9 | model_id=nova-2-pro；open_weight=False |
| 18 | Muse Spark | meta | 22.4 | model_id=muse-spark；open_weight=False |
| 19 | Qwen2-VL-72B-Instruct | qwen | 22.3 | model_id=qwen2-vl-72b；open_weight=True |
| 20 | Qwen2.5 VL 72B Instruct | qwen | 22.1 | model_id=qwen2.5-vl-72b；open_weight=True |
| 21 | Qwen3.5-35B-A3B | qwen | 21.9 | model_id=qwen3.5-35b-a3b；open_weight=True；min_input_price=0.14 |
| 22 | Seed 2.0 Mini | bytedance | 21.6 | model_id=seed-2.0-mini；open_weight=False；min_input_price=0.1 |
| 23 | Qwen3.5-27B | qwen | 21.2 | model_id=qwen3.5-27b；open_weight=True；min_input_price=0.26 |
| 24 | Qwen3 VL 30B A3B Instruct | qwen | 21.2 | model_id=qwen3-vl-30b-a3b-instruct；open_weight=True；min_input_price=0.15 |
| 25 | Qwen2.5-Omni-7B | qwen | 20.8 | model_id=qwen2.5-omni-7b；open_weight=True |
| 26 | Claude 3.5 Sonnet | anthropic | 20.6 | model_id=claude-3-5-sonnet-20241022；open_weight=False |
| 27 | Qwen3.6-27B | qwen | 19.9 | model_id=qwen3.6-27b；open_weight=True；min_input_price=0.32 |
| 28 | Qwen3 VL 4B Instruct | qwen | 19.6 | model_id=qwen3-vl-4b-instruct；open_weight=True |
| 29 | Mistral Small 3.2 24B Instruct | mistral | 19.5 | model_id=mistral-small-3.2-24b-instruct-2506；open_weight=True；min_input_price=0.075 |
| 30 | Qwen3 VL 8B Thinking | qwen | 19.0 | model_id=qwen3-vl-8b-thinking；open_weight=True |
| … | *（本榜共 50 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 综合榜 · 视觉定位

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-12　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=grounding，方法=trueskill，经 REST 获取）。原始返回 47 条，按模型名去重后 47 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 arena-media｜内容未变（沿用上次 as_of）

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-6 Astra | openai | 26.5 | model_id=gpt-6-astra；open_weight=False；min_input_price=10.0 |
| 2 | Claude Opus 4.8 | anthropic | 24.9 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5.0 |
| 3 | GPT-5.2 | openai | 23.5 | model_id=gpt-5.2-2025-12-11；open_weight=False；min_input_price=1.75 |
| 4 | Qwen3.6-27B | qwen | 22.4 | model_id=qwen3.6-27b；open_weight=True；min_input_price=0.32 |
| 5 | Qwen3.8 Max | qwen | 22.2 | model_id=qwen3.8-max；open_weight=True；min_input_price=1.65 |
| 6 | Gemini 2.5 Pro Preview 06-05 | google | 22.2 | model_id=gemini-2.5-pro-preview-06-05；open_weight=False |
| 7 | Muse Spark | meta | 21.1 | model_id=muse-spark；open_weight=False |
| 8 | Qwen3 VL 235B A22B Thinking | qwen | 20.7 | model_id=qwen3-vl-235b-a22b-thinking；open_weight=True |
| 9 | Qwen3.6 Plus | qwen | 20.6 | model_id=qwen3.6-plus；open_weight=False；min_input_price=0.5 |
| 10 | Seed 1.8 | bytedance | 20.5 | model_id=seed-1.8；open_weight=False；min_input_price=0.25 |
| 11 | Gemini 2.5 Flash | google | 20.3 | model_id=gemini-2.5-flash；open_weight=False；min_input_price=0.3 |
| 12 | Qwen3.5-122B-A10B | qwen | 20.1 | model_id=qwen3.5-122b-a10b；open_weight=True；min_input_price=0.29 |
| 13 | Qwen3.7-Plus | qwen | 20.0 | model_id=qwen3.7-plus；open_weight=False |
| 14 | Muse Glimmer-30B | meta | 19.0 | model_id=muse-glimmer-30b；open_weight=True；min_input_price=0.3 |
| 15 | Gemini 2.5 Flash-Lite | google | 18.6 | model_id=gemini-2.5-flash-lite；open_weight=True |
| 16 | Gemini 3 Pro | google | 18.5 | model_id=gemini-3-pro-preview；open_weight=False |
| 17 | Qwen3.5-27B | qwen | 18.3 | model_id=qwen3.5-27b；open_weight=True；min_input_price=0.26 |
| 18 | Gemini 2.0 Flash-Lite | google | 17.0 | model_id=gemini-2.0-flash-lite；open_weight=False |
| 19 | Gemini 2.0 Flash | google | 17.0 | model_id=gemini-2.0-flash；open_weight=False |
| 20 | Qwen3 VL 32B Instruct | qwen | 16.0 | model_id=qwen3-vl-32b-instruct；open_weight=True |
| 21 | Qwen3.6-35B-A3B | qwen | 15.9 | model_id=qwen3.6-35b-a3b；open_weight=True；min_input_price=0.1 |
| 22 | Qwen3 VL 235B A22B Instruct | qwen | 15.7 | model_id=qwen3-vl-235b-a22b-instruct；open_weight=True；min_input_price=0.2 |
| 23 | Gemma 3 12B | google | 15.6 | model_id=gemma-3-12b-it；open_weight=True；min_input_price=0.05 |
| 24 | Gemini 3 Flash | google | 15.0 | model_id=gemini-3-flash-preview；open_weight=False；min_input_price=0.5 |
| 25 | Qwen3.5-35B-A3B | qwen | 14.2 | model_id=qwen3.5-35b-a3b；open_weight=True；min_input_price=0.14 |
| 26 | Gemma 3 27B | google | 14.2 | model_id=gemma-3-27b-it；open_weight=True；min_input_price=0.08 |
| 27 | Qwen3 VL 30B A3B Instruct | qwen | 13.9 | model_id=qwen3-vl-30b-a3b-instruct；open_weight=True；min_input_price=0.15 |
| 28 | Qwen3 VL 32B Thinking | qwen | 13.8 | model_id=qwen3-vl-32b-thinking；open_weight=True |
| 29 | Qwen3 VL 30B A3B Thinking | qwen | 12.5 | model_id=qwen3-vl-30b-a3b-thinking；open_weight=True |
| 30 | Qwen3 VL 4B Instruct | qwen | 11.6 | model_id=qwen3-vl-4b-instruct；open_weight=True |
| … | *（本榜共 47 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 综合榜 · 前端开发

- **指标**：TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）　|　**数据日期**：2026-11-12　|　**来源**：[LLM Stats（TrueSkill 跨基准综合）](https://llm-stats.com/leaderboards)
- **口径/说明**：LLM Stats TrueSkill 综合榜（category=frontend_development，方法=trueskill，经 REST 获取）。原始返回 50 条，按模型名去重后 50 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；映射到项目分组 code-bench｜内容未变（沿用上次 as_of）

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5 | anthropic | 36.4 | model_id=claude-fable-5；open_weight=False；min_input_price=10.0 |
| 2 | Claude Mythos Preview | anthropic | 35.2 | model_id=claude-mythos-preview；open_weight=False |
| 3 | Ember-1 | fireworks | 34.1 | model_id=ember-1；open_weight=False；min_input_price=3.0 |
| 4 | Claude Opus 4.8 | anthropic | 33.2 | model_id=claude-opus-4-8；open_weight=False；min_input_price=5.0 |
| 5 | Claude Opus 4.7 | anthropic | 32.4 | model_id=claude-opus-4-7；open_weight=False；min_input_price=5.0 |
| 6 | Claude Sonnet 5 | anthropic | 31.7 | model_id=claude-sonnet-5；open_weight=False；min_input_price=2.0 |
| 7 | Inkling 2 Small | thinking-machines | 31.0 | model_id=inkling-2-small；open_weight=False；min_input_price=0.3 |
| 8 | Beam 1.0 | reflection | 30.4 | model_id=beam-1.0-501b-a23b；open_weight=True；min_input_price=0.4 |
| 9 | Claude Opus 4.5 | anthropic | 29.8 | model_id=claude-opus-4-5-20251101；open_weight=False |
| 10 | Claude Opus 4.6 | anthropic | 29.2 | model_id=claude-opus-4-6；open_weight=False；min_input_price=5.0 |
| 11 | Gemini 3.1 Pro | google | 28.7 | model_id=gemini-3.1-pro-preview；open_weight=False；min_input_price=2.0 |
| 12 | DeepSeek-V4-Pro-Max | deepseek | 28.6 | model_id=deepseek-v4-pro-max；open_weight=True；min_input_price=1.3 |
| 13 | MiniMax M3 | minimax | 28.2 | model_id=minimax-m3；open_weight=True；min_input_price=0.28 |
| 14 | Qwen3.7 Max | qwen | 27.7 | model_id=qwen3.7-max；open_weight=False；min_input_price=1.25 |
| 15 | MiniMax M2.5 | minimax | 27.4 | model_id=minimax-m2.5；open_weight=True；min_input_price=0.3 |
| 16 | Kimi K2.6 | moonshotai | 27.3 | model_id=kimi-k2.6；open_weight=True；min_input_price=0.75 |
| 17 | Inkling-Small | thinking-machines | 27.2 | model_id=inkling-small；open_weight=True；min_input_price=0.3 |
| 18 | GPT-5.2 | openai | 27.0 | model_id=gpt-5.2-2025-12-11；open_weight=False；min_input_price=1.75 |
| 19 | Claude Sonnet 4.6 | anthropic | 26.5 | model_id=claude-sonnet-4-6；open_weight=False；min_input_price=3.0 |
| 20 | DeepSeek-V4-Flash-Max | deepseek | 26.1 | model_id=deepseek-v4-flash-max；open_weight=True；min_input_price=0.09 |
| 21 | MiMo-V2.5-Pro | xiaomi | 25.6 | model_id=mimo-v2.5-pro；open_weight=True；min_input_price=0.435 |
| 22 | Qwen3.6 Plus | qwen | 25.1 | model_id=qwen3.6-plus；open_weight=False；min_input_price=0.5 |
| 23 | DeepSeek-V4-Flash-0423 | deepseek | 24.7 | model_id=deepseek-v4-flash-0423；open_weight=True；min_input_price=0.09 |
| 24 | MiMo-V2-Pro | xiaomi | 24.6 | model_id=mimo-v2-pro；open_weight=False |
| 25 | Hy3 | tencent | 24.4 | model_id=hy3；open_weight=True；min_input_price=0.14 |
| 26 | Gemini 3 Flash | google | 24.2 | model_id=gemini-3-flash-preview；open_weight=False；min_input_price=0.5 |
| 27 | GLM-5 | zai-org | 24.1 | model_id=glm-5；open_weight=True；min_input_price=1.0 |
| 28 | Qwen3.7-Plus | qwen | 23.7 | model_id=qwen3.7-plus；open_weight=False |
| 29 | Mistral Medium 3.5 | mistral | 23.5 | model_id=mistral-medium-3-5；open_weight=True；min_input_price=1.5 |
| 30 | Inkling | thinking-machines | 23.3 | model_id=inkling；open_weight=True；min_input_price=0.95 |
| … | *（本榜共 50 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · SWE-Bench Verified

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=swe-bench-verified，全站 372 条，本次取回 372 条，按模型名去重后 123 个模型，本表取前 123）。与 HF 官方榜 official_swe-bench-swe-bench-verified 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5 | anthropic | 95.0 | model_id=claude-fable-5；raw_score=0.950；max_score=1.0 |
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
| 18 | GPT-5.2 | openai | 80.0 | model_id=gpt-5.2-2025-12-11；raw_score=0.800；max_score=1.0 |
| 19 | Claude Sonnet 4.6 | anthropic | 79.6 | model_id=claude-sonnet-4-6；raw_score=0.796；max_score=1.0 |
| 20 | DeepSeek-V4-Flash-Max | deepseek | 79.0 | model_id=deepseek-v4-flash-max；raw_score=0.790；max_score=1.0 |
| 21 | MiMo-V2.5-Pro | xiaomi | 78.9 | model_id=mimo-v2.5-pro；raw_score=0.789；max_score=1.0 |
| 22 | Qwen3.6 Plus | qwen | 78.8 | model_id=qwen3.6-plus；raw_score=0.788；max_score=1.0 |
| 23 | DeepSeek-V4-Flash-0423 | deepseek | 78.6 | model_id=deepseek-v4-flash-0423；raw_score=0.786；max_score=1.0 |
| 24 | Hy3 | tencent | 78.0 | model_id=hy3；raw_score=0.780；max_score=1.0 |
| 25 | MiMo-V2-Pro | xiaomi | 78.0 | model_id=mimo-v2-pro；raw_score=0.780；max_score=1.0 |
| 26 | Gemini 3 Flash | google | 78.0 | model_id=gemini-3-flash-preview；raw_score=0.780；max_score=1.0 |
| 27 | GLM-5 | zai-org | 77.8 | model_id=glm-5；raw_score=0.778；max_score=1.0 |
| 28 | Qwen3.7-Plus | qwen | 77.7 | model_id=qwen3.7-plus；raw_score=0.777；max_score=1.0 |
| 29 | Inkling | thinking-machines | 77.6 | model_id=inkling；raw_score=0.776；max_score=1.0 |
| 30 | Mistral Medium 3.5 | mistral | 77.6 | model_id=mistral-medium-3-5；raw_score=0.776；max_score=1.0 |
| … | *（本榜共 123 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · SWE-Bench Pro

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=swe-bench-pro，全站 192 条，本次取回 192 条，按模型名去重后 64 个模型，本表取前 64）。与 HF 官方榜 scaleai-swe-bench-pro 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.2 | anthropic | 93.0 | model_id=claude-fable-5-2；raw_score=0.930；max_score=1.0 |
| 2 | Claude Opus 5.5 | anthropic | 89.9 | model_id=claude-opus-5-5；raw_score=0.899；max_score=1.0 |
| 3 | Claude Sonnet 5.5 | anthropic | 81.3 | model_id=claude-sonnet-5-5；raw_score=0.813；max_score=1.0 |
| 4 | Claude Fable 5 | anthropic | 80.0 | model_id=claude-fable-5；raw_score=0.800；max_score=1.0 |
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
| 24 | MiniMax M3 | minimax | 59.0 | model_id=minimax-m3；raw_score=0.590；max_score=1.0 |
| 25 | Gemini 3.6 Flash | google | 58.7 | model_id=gemini-3.6-flash；raw_score=0.587；max_score=1.0 |
| 26 | GPT-5.5 | openai | 58.6 | model_id=gpt-5.5；raw_score=0.586；max_score=1.0 |
| 27 | Kimi K2.6 | moonshotai | 58.6 | model_id=kimi-k2.6；raw_score=0.586；max_score=1.0 |
| 28 | GLM-5.1 | zai-org | 58.4 | model_id=glm-5.1；raw_score=0.584；max_score=1.0 |
| 29 | Hy3 | tencent | 57.9 | model_id=hy3；raw_score=0.579；max_score=1.0 |
| 30 | GPT-5.4 | openai | 57.7 | model_id=gpt-5.4；raw_score=0.577；max_score=1.0 |
| … | *（本榜共 64 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · SWE-Bench Multilingual

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=swe-bench-multilingual，全站 104 条，本次取回 104 条，按模型名去重后 51 个模型，本表取前 51）。与 HF 官方榜 swe-bench-multilingual 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.2 | anthropic | 96.6 | model_id=claude-fable-5-2；raw_score=0.966；max_score=1.0 |
| 2 | Claude Opus 5.5 | anthropic | 93.9 | model_id=claude-opus-5-5；raw_score=0.939；max_score=1.0 |
| 3 | Claude Sonnet 5.5 | anthropic | 90.3 | model_id=claude-sonnet-5-5；raw_score=0.903；max_score=1.0 |
| 4 | Claude Mythos Preview | anthropic | 87.3 | model_id=claude-mythos-preview；raw_score=0.873；max_score=1.0 |
| 5 | Claude Opus 4.8 | anthropic | 84.4 | model_id=claude-opus-4-8；raw_score=0.844；max_score=1.0 |
| 6 | Claude Haiku 5.5 | anthropic | 83.7 | model_id=claude-haiku-5-5；raw_score=0.837；max_score=1.0 |
| 7 | Hy4 preview | tencent | 82.9 | model_id=hy4-preview；raw_score=0.829；max_score=1.0 |
| 8 | Qwen3.8 Flash | qwen | 81.0 | model_id=qwen3.8-flash；raw_score=0.810；max_score=1.0 |
| 9 | Qwen3.8-Flash-Next | qwen | 81.0 | model_id=qwen3.8-flash-next；raw_score=0.810；max_score=1.0 |
| 10 | Laguna S 2.1 | poolside | 78.5 | model_id=laguna-s-2.1；raw_score=0.785；max_score=1.0 |
| 11 | Beam 1.0 | reflection | 78.3 | model_id=beam-1.0-501b-a23b；raw_score=0.783；max_score=1.0 |
| 12 | Claude Sonnet 5 | anthropic | 78.3 | model_id=claude-sonnet-5；raw_score=0.783；max_score=1.0 |
| 13 | Qwen3.7 Max | qwen | 78.3 | model_id=qwen3.7-max；raw_score=0.783；max_score=1.0 |
| 14 | Claude Opus 4.6 | anthropic | 77.8 | model_id=claude-opus-4-6；raw_score=0.778；max_score=1.0 |
| 15 | Kimi K2.6 | moonshotai | 76.7 | model_id=kimi-k2.6；raw_score=0.767；max_score=1.0 |
| 16 | MiniMax M2.7 | minimax | 76.5 | model_id=minimax-m2.7；raw_score=0.765；max_score=1.0 |
| 17 | DeepSeek-V4-Pro-Max | deepseek | 76.2 | model_id=deepseek-v4-pro-max；raw_score=0.762；max_score=1.0 |
| 18 | Hy3 | tencent | 75.8 | model_id=hy3；raw_score=0.758；max_score=1.0 |
| 19 | Qwen3.7-Plus | qwen | 75.8 | model_id=qwen3.7-plus；raw_score=0.758；max_score=1.0 |
| 20 | Qwen3.6 Plus | qwen | 73.8 | model_id=qwen3.6-plus；raw_score=0.738；max_score=1.0 |
| 21 | DeepSeek-V4-Flash-Max | deepseek | 73.3 | model_id=deepseek-v4-flash-max；raw_score=0.733；max_score=1.0 |
| 22 | Kimi K2.5 | moonshotai | 73.0 | model_id=kimi-k2.5；raw_score=0.730；max_score=1.0 |
| 23 | MiniMax M2.1 | minimax | 72.5 | model_id=minimax-m2.1；raw_score=0.725；max_score=1.0 |
| 24 | Ling 3.0 Flash | inclusionai | 72.4 | model_id=ling-3.0-flash；raw_score=0.724；max_score=1.0 |
| 25 | MiMo-V2-Pro | xiaomi | 71.7 | model_id=mimo-v2-pro；raw_score=0.717；max_score=1.0 |
| 26 | MiMo-V2-Flash | xiaomi | 71.7 | model_id=mimo-v2-flash；raw_score=0.717；max_score=1.0 |
| 27 | Qwen3.6-27B | qwen | 71.3 | model_id=qwen3.6-27b；raw_score=0.713；max_score=1.0 |
| 28 | DeepSeek-V4-Flash-0423 | deepseek | 70.2 | model_id=deepseek-v4-flash-0423；raw_score=0.702；max_score=1.0 |
| 29 | DeepSeek-V3.2 | deepseek | 70.2 | model_id=deepseek-v3.2；raw_score=0.702；max_score=1.0 |
| 30 | Qwen3.5-397B-A17B | qwen | 69.3 | model_id=qwen3.5-397b-a17b；raw_score=0.693；max_score=1.0 |
| … | *（本榜共 51 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · Terminal-Bench 2.1

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=terminal-bench-2.1，全站 224 条，本次取回 224 条，按模型名去重后 56 个模型，本表取前 56）。与 HF 官方榜 harborframework-terminal-bench-2-1 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | SWE-2 | cognition | 92.8 | model_id=swe-2；raw_score=0.928；max_score=1.0 |
| 2 | DeepSeek-V4.1-Flash | deepseek | 90.6 | model_id=deepseek-v4.1-flash；raw_score=0.906；max_score=1.0 |
| 3 | MiMo-V2.6-Pro | xiaomi | 89.9 | model_id=mimo-v2.6-pro；raw_score=0.899；max_score=1.0 |
| 4 | Gemini 3.8 Flash | google | 89.4 | model_id=gemini-3.8-flash；raw_score=0.894；max_score=1.0 |
| 5 | SWE-2 Flash | cognition | 89.2 | model_id=swe-2-flash；raw_score=0.892；max_score=1.0 |
| 6 | Muse Spark 1.3 | meta | 88.8 | model_id=muse-spark-1.3；raw_score=0.888；max_score=1.0 |
| 7 | GPT-5.6 Sol | openai | 88.8 | model_id=gpt-5.6-sol；raw_score=0.888；max_score=1.0 |
| 8 | LongCat-2.5 | meituan | 88.4 | model_id=longcat-2.5；raw_score=0.884；max_score=1.0 |
| 9 | Kimi K3 | moonshotai | 88.3 | model_id=kimi-k3；raw_score=0.883；max_score=1.0 |
| 10 | GLM-5.3 | zai-org | 88.2 | model_id=glm-5.3；raw_score=0.882；max_score=1.0 |
| 11 | DeepSeek-V4-Pro-0813 | deepseek | 87.9 | model_id=deepseek-v4-pro-0813；raw_score=0.879；max_score=1.0 |
| 12 | MiMo-V2.6-Flash | xiaomi | 87.6 | model_id=mimo-v2.6-flash；raw_score=0.876；max_score=1.0 |
| 13 | GPT-5.6 Terra | openai | 87.4 | model_id=gpt-5.6-terra；raw_score=0.874；max_score=1.0 |
| 14 | Qwen3.8 Max | qwen | 86.6 | model_id=qwen3.8-max；raw_score=0.866；max_score=1.0 |
| 15 | Gemini 3.7 Flash | google | 85.8 | model_id=gemini-3.7-flash；raw_score=0.858；max_score=1.0 |
| 16 | Hy4 preview | tencent | 85.4 | model_id=hy4-preview；raw_score=0.854；max_score=1.0 |
| 17 | GPT-5.6 Luna | openai | 84.7 | model_id=gpt-5.6-luna；raw_score=0.847；max_score=1.0 |
| 18 | GLM-5.3-Flash | zai-org | 84.3 | model_id=glm-5.3-flash；raw_score=0.843；max_score=1.0 |
| 19 | Claude Fable 5 | anthropic | 84.3 | model_id=claude-fable-5；raw_score=0.843；max_score=1.0 |
| 20 | DeepSeek-V4-Flash-Vision-Exp | deepseek | 83.9 | model_id=deepseek-v4-flash-vision-exp；raw_score=0.839；max_score=1.0 |
| 21 | Grok 4.5 | xai | 83.3 | model_id=grok-4.5；raw_score=0.833；max_score=1.0 |
| 22 | Muse Spark 1.2 | meta | 82.9 | model_id=muse-spark-1.2；raw_score=0.829；max_score=1.0 |
| 23 | DeepSeek-V4-Flash-0731 | deepseek | 82.7 | model_id=deepseek-v4-flash-0731；raw_score=0.827；max_score=1.0 |
| 24 | GLM-5.2 | zai-org | 82.7 | model_id=glm-5.2；raw_score=0.827；max_score=1.0 |
| 25 | Ember-1 | fireworks | 82.0 | model_id=ember-1；raw_score=0.820；max_score=1.0 |
| 26 | Beam 1.0 | reflection | 80.1 | model_id=beam-1.0-501b-a23b；raw_score=0.801；max_score=1.0 |
| 27 | Muse Spark 1.1 | meta | 80.0 | model_id=muse-spark-1.1；raw_score=0.800；max_score=1.0 |
| 28 | Gemini 3.6 Flash | google | 78.0 | model_id=gemini-3.6-flash；raw_score=0.780；max_score=1.0 |
| 29 | Muse Spark Open | meta | 76.4 | model_id=muse-spark-open；raw_score=0.764；max_score=1.0 |
| 30 | Qwen3.8-27B | qwen | 73.0 | model_id=qwen3.8-27b；raw_score=0.730；max_score=1.0 |
| … | *（本榜共 56 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · DeepSWE 1.1

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=deepswe-1.1，全站 112 条，本次取回 112 条，按模型名去重后 54 个模型，本表取前 54）。与 HF 官方榜 datacurve-deep-swe 同族。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Muse Wonder Full | meta | 79.0 | model_id=muse-wonder-full-1.0；raw_score=0.790；max_score=1.0 |
| 2 | Muse Wonder | meta | 78.8 | model_id=muse-wonder-1.0；raw_score=0.788；max_score=1.0 |
| 3 | Gemini 4 Argon | google | 77.9 | model_id=gemini-4-argon；raw_score=0.779；max_score=1.0 |
| 4 | DeepSeek-V4.1-Flash-1017 | deepseek | 77.0 | model_id=deepseek-v4.1-flash-1017；raw_score=0.770；max_score=1.0 |
| 5 | Muse Spark 1.3 | meta | 75.4 | model_id=muse-spark-1.3；raw_score=0.754；max_score=1.0 |
| 6 | GPT-6.1 Sol | openai | 75.2 | model_id=gpt-6.1-sol；raw_score=0.752；max_score=1.0 |
| 7 | Ember-1 | fireworks | 75.2 | model_id=ember-1；raw_score=0.752；max_score=1.0 |
| 8 | Claude Fable 5.2 | anthropic | 74.3 | model_id=claude-fable-5-2；raw_score=0.743；max_score=1.0 |
| 9 | Claude Opus 5.5 | anthropic | 74.2 | model_id=claude-opus-5-5；raw_score=0.742；max_score=1.0 |
| 10 | DeepSeek-V4.1-Flash | deepseek | 74.2 | model_id=deepseek-v4.1-flash；raw_score=0.742；max_score=1.0 |
| 11 | GPT-6 Astra | openai | 74.1 | model_id=gpt-6-astra；raw_score=0.741；max_score=1.0 |
| 12 | MiniMax M3.1 Flash | minimax | 73.7 | model_id=minimax-m3.1-flash；raw_score=0.737；max_score=1.0 |
| 13 | Gemini 3.8 Flash | google | 73.7 | model_id=gemini-3.8-flash；raw_score=0.737；max_score=1.0 |
| 14 | SWE-2 | cognition | 73.0 | model_id=swe-2；raw_score=0.730；max_score=1.0 |
| 15 | GPT-5.6 Sol | openai | 73.0 | model_id=gpt-5.6-sol；raw_score=0.730；max_score=1.0 |
| 16 | MiMo-V2.6-Pro | xiaomi | 71.9 | model_id=mimo-v2.6-pro；raw_score=0.719；max_score=1.0 |
| 17 | ERNIE 5.5 Flash Preview | baidu | 71.2 | model_id=ernie-5.5-flash-preview；raw_score=0.712；max_score=1.0 |
| 18 | Claude Sonnet 5.5 | anthropic | 71.0 | model_id=claude-sonnet-5-5；raw_score=0.710；max_score=1.0 |
| 19 | Grok 4.7 | xai | 71.0 | model_id=grok-4.7；raw_score=0.710；max_score=1.0 |
| 20 | GPT-5.6 Terra | openai | 70.0 | model_id=gpt-5.6-terra；raw_score=0.700；max_score=1.0 |
| 21 | Claude Fable 5 | anthropic | 70.0 | model_id=claude-fable-5；raw_score=0.700；max_score=1.0 |
| 22 | Kimi K3 | moonshotai | 69.0 | model_id=kimi-k3；raw_score=0.690；max_score=1.0 |
| 23 | GPT-6 Sol | openai | 68.8 | model_id=gpt-6-sol；raw_score=0.688；max_score=1.0 |
| 24 | Claude Opus 5 | anthropic | 68.8 | model_id=claude-opus-5；raw_score=0.688；max_score=1.0 |
| 25 | MiMo-V2.6-Flash | xiaomi | 67.9 | model_id=mimo-v2.6-flash；raw_score=0.679；max_score=1.0 |
| 26 | GPT-5.6 Luna | openai | 67.0 | model_id=gpt-5.6-luna；raw_score=0.670；max_score=1.0 |
| 27 | GPT-5.5 | openai | 67.0 | model_id=gpt-5.5；raw_score=0.670；max_score=1.0 |
| 28 | GLM-5.3 | zai-org | 66.9 | model_id=glm-5.3；raw_score=0.669；max_score=1.0 |
| 29 | GPT-6 Luna | openai | 66.6 | model_id=gpt-6-luna；raw_score=0.666；max_score=1.0 |
| 30 | Grok 4.6 | xai | 65.9 | model_id=grok-4.6；raw_score=0.659；max_score=1.0 |
| … | *（本榜共 54 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · LiveCodeBench v6

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=livecodebench-v6，全站 138 条，本次取回 138 条，按模型名去重后 69 个模型，本表取前 69）。HF 侧无同基准榜（补充）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.8 Flash | qwen | 91.9 | model_id=qwen3.8-flash；raw_score=0.919；max_score=1.0 |
| 2 | Qwen3.8-Flash-Next | qwen | 91.9 | model_id=qwen3.8-flash-next；raw_score=0.919；max_score=1.0 |
| 3 | Qwen3.7 Max | qwen | 91.6 | model_id=qwen3.7-max；raw_score=0.916；max_score=1.0 |
| 4 | Sakana Namazu | sakana | 90.3 | model_id=sakana-namazu；raw_score=0.903；max_score=1.0 |
| 5 | Qwen3.8-27B | qwen | 90.3 | model_id=qwen3.8-27b；raw_score=0.903；max_score=1.0 |
| 6 | Qwen3.7-Plus | qwen | 89.6 | model_id=qwen3.7-plus；raw_score=0.896；max_score=1.0 |
| 7 | Kimi K2.6 | moonshotai | 89.6 | model_id=kimi-k2.6；raw_score=0.896；max_score=1.0 |
| 8 | Nemotron 3 Ultra (550B A55B) | nvidia | 89.0 | model_id=nemotron-3-ultra-550b-a55b；raw_score=0.890；max_score=1.0 |
| 9 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 88.2 | model_id=nemotron-3.5-super-vl-120b-a12b；raw_score=0.882；max_score=1.0 |
| 10 | Seed 2.0 Pro | bytedance | 87.8 | model_id=seed-2.0-pro；raw_score=0.878；max_score=1.0 |
| 11 | MAI-Thinking-1 | microsoft | 87.7 | model_id=mai-thinking-1；raw_score=0.877；max_score=1.0 |
| 12 | Qwen3.6 Plus | qwen | 87.1 | model_id=qwen3.6-plus；raw_score=0.871；max_score=1.0 |
| 13 | Step-3.5-Flash | stepfun | 86.4 | model_id=step-3.5-flash；raw_score=0.864；max_score=1.0 |
| 14 | Qwen3 Max Thinking | qwen | 85.9 | model_id=qwen3-max-thinking；raw_score=0.859；max_score=1.0 |
| 15 | Kimi K2.5 | moonshotai | 85.0 | model_id=kimi-k2.5；raw_score=0.850；max_score=1.0 |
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
| 29 | Gemma 4 31B | google | 80.0 | model_id=gemma-4-31b-it；raw_score=0.800；max_score=1.0 |
| 30 | Seed 1.8 | bytedance | 79.5 | model_id=seed-1.8；raw_score=0.795；max_score=1.0 |
| … | *（本榜共 69 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · HumanEval

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=humaneval，全站 132 条，本次取回 132 条，按模型名去重后 65 个模型，本表取前 65）。HF 侧无同基准榜（补充）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | MiniCPM-SALA | openbmb | 95.1 | model_id=minicpm-sala；raw_score=0.951；max_score=1.0 |
| 2 | Kimi K2 0905 | moonshotai | 94.5 | model_id=kimi-k2-0905；raw_score=0.945；max_score=1.0 |
| 3 | Claude 3.5 Sonnet | anthropic | 93.7 | model_id=claude-3-5-sonnet-20241022；raw_score=0.937；max_score=1.0 |
| 4 | GPT-5 | openai | 93.4 | model_id=gpt-5-2025-08-07；raw_score=0.934；max_score=1.0 |
| 5 | Kimi K2 Instruct | moonshotai | 93.3 | model_id=kimi-k2-instruct；raw_score=0.933；max_score=1.0 |
| 6 | Qwen2.5-Coder 32B Instruct | qwen | 92.7 | model_id=qwen-2.5-coder-32b-instruct；raw_score=0.927；max_score=1.0 |
| 7 | o1-mini | openai | 92.4 | model_id=o1-mini；raw_score=0.924；max_score=1.0 |
| 8 | Sarvam-30B | sarvamai | 92.1 | model_id=sarvam-30b；raw_score=0.921；max_score=1.0 |
| 9 | Mistral Large 2 | mistral | 92.0 | model_id=mistral-large-2-2407；raw_score=0.920；max_score=1.0 |
| 10 | Qwen2.5 VL 32B Instruct | qwen | 91.5 | model_id=qwen2.5-vl-32b；raw_score=0.915；max_score=1.0 |
| 11 | GPT-4o | openai | 90.2 | model_id=gpt-4o-2024-05-13；raw_score=0.902；max_score=1.0 |
| 12 | Granite 3.3 8B Instruct | ibm | 89.7 | model_id=granite-3.3-8b-instruct；raw_score=0.897；max_score=1.0 |
| 13 | Granite 3.3 8B Base | ibm | 89.7 | model_id=granite-3.3-8b-base；raw_score=0.897；max_score=1.0 |
| 14 | Gemini Diffusion | google | 89.6 | model_id=gemini-diffusion；raw_score=0.896；max_score=1.0 |
| 15 | Llama 3.1 405B Instruct | meta | 89.0 | model_id=llama-3.1-405b-instruct；raw_score=0.890；max_score=1.0 |
| 16 | DeepSeek-V2.5 | deepseek | 89.0 | model_id=deepseek-v2.5；raw_score=0.890；max_score=1.0 |
| 17 | Nova Pro | amazon | 89.0 | model_id=nova-pro；raw_score=0.890；max_score=1.0 |
| 18 | Mistral Small 3.1 24B Instruct | mistral | 88.4 | model_id=mistral-small-3.1-24b-instruct-2503；raw_score=0.884；max_score=1.0 |
| 19 | LongCat-Flash-Chat | meituan | 88.4 | model_id=longcat-flash-chat；raw_score=0.884；max_score=1.0 |
| 20 | Qwen2.5-Coder 7B Instruct | qwen | 88.4 | model_id=qwen-2.5-coder-7b-instruct；raw_score=0.884；max_score=1.0 |
| 21 | Grok-2 | xai | 88.4 | model_id=grok-2；raw_score=0.884；max_score=1.0 |
| 22 | Qwen2.5 32B Instruct | qwen | 88.4 | model_id=qwen-2.5-32b-instruct；raw_score=0.884；max_score=1.0 |
| 23 | Llama 3.3 70B Instruct | meta | 88.4 | model_id=llama-3.3-70b-instruct；raw_score=0.884；max_score=1.0 |
| 24 | o1 (OpenAI) | openai | 88.1 | model_id=o1-2024-12-17；raw_score=0.881；max_score=1.0 |
| 25 | Claude 3.5 Haiku | anthropic | 88.1 | model_id=claude-3-5-haiku-20241022；raw_score=0.881；max_score=1.0 |
| 26 | GPT-4.5 | openai | 88.0 | model_id=gpt-4.5；raw_score=0.880；max_score=1.0 |
| 27 | Gemma 3 27B | google | 87.8 | model_id=gemma-3-27b-it；raw_score=0.878；max_score=1.0 |
| 28 | GPT-4o mini | openai | 87.2 | model_id=gpt-4o-mini-2024-07-18；raw_score=0.872；max_score=1.0 |
| 29 | GPT-4 Turbo | openai | 87.1 | model_id=gpt-4-turbo-2024-04-09；raw_score=0.871；max_score=1.0 |
| 30 | Qwen2.5 72B Instruct | qwen | 86.6 | model_id=qwen-2.5-72b-instruct；raw_score=0.866；max_score=1.0 |
| … | *（本榜共 65 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · GPQA

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=gpqa，全站 325 条，本次取回 1325 条，按模型名去重后 257 个模型，本表取前 257）。与 HF 官方榜 idavidrein-gpqa 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-6 Astra | openai | 96.0 | model_id=gpt-6-astra；raw_score=0.960；max_score=1.0 |
| 2 | GPT-5.6 Sol | openai | 94.6 | model_id=gpt-5.6-sol；raw_score=0.946；max_score=1.0 |
| 3 | Claude Mythos Preview | anthropic | 94.6 | model_id=claude-mythos-preview；raw_score=0.946；max_score=1.0 |
| 4 | Gemini 3.1 Pro | google | 94.3 | model_id=gemini-3.1-pro-preview；raw_score=0.943；max_score=1.0 |
| 5 | Kimi K3.1 Pro | moonshotai | 94.2 | model_id=kimi-k3.1-pro；raw_score=0.942；max_score=1.0 |
| 6 | Claude Opus 4.7 | anthropic | 94.2 | model_id=claude-opus-4-7；raw_score=0.942；max_score=1.0 |
| 7 | Claude Opus 4.8 | anthropic | 93.6 | model_id=claude-opus-4-8；raw_score=0.936；max_score=1.0 |
| 8 | GPT-5.5 | openai | 93.6 | model_id=gpt-5.5；raw_score=0.936；max_score=1.0 |
| 9 | Kimi K3 | moonshotai | 93.5 | model_id=kimi-k3；raw_score=0.935；max_score=1.0 |
| 10 | GPT-5.2 Pro | openai | 93.2 | model_id=gpt-5.2-pro-2025-12-11；raw_score=0.932；max_score=1.0 |
| 11 | Inkling 2 Small | thinking-machines | 93.0 | model_id=inkling-2-small；raw_score=0.930；max_score=1.0 |
| 12 | Grok 4.5 | xai | 93.0 | model_id=grok-4.5；raw_score=0.930；max_score=1.0 |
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
| … | *（本榜共 257 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · MMLU-Pro

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=mmlu-pro，全站 490 条，本次取回 990 条，按模型名去重后 139 个模型，本表取前 139）。与 HF 官方榜 tiger-lab-mmlu-pro 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Sakana Namazu | sakana | 90.3 | model_id=sakana-namazu；raw_score=0.903；max_score=1.0 |
| 2 | Qwen3.7 Max | qwen | 89.6 | model_id=qwen3.7-max；raw_score=0.896；max_score=1.0 |
| 3 | Qwen3.7-Plus | qwen | 88.5 | model_id=qwen3.7-plus；raw_score=0.885；max_score=1.0 |
| 4 | Qwen3.6 Plus | qwen | 88.5 | model_id=qwen3.6-plus；raw_score=0.885；max_score=1.0 |
| 5 | MiniMax M2.1 | minimax | 88.0 | model_id=minimax-m2.1；raw_score=0.880；max_score=1.0 |
| 6 | Qwen3.5-397B-A17B | qwen | 87.8 | model_id=qwen3.5-397b-a17b；raw_score=0.878；max_score=1.0 |
| 7 | DeepSeek-V4-Pro-Max | deepseek | 87.5 | model_id=deepseek-v4-pro-max；raw_score=0.875；max_score=1.0 |
| 8 | Kimi K2.5 | moonshotai | 87.1 | model_id=kimi-k2.5；raw_score=0.871；max_score=1.0 |
| 9 | ERNIE 5.0 | baidu | 87.0 | model_id=ernie-5.0；raw_score=0.870；max_score=1.0 |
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
| 21 | MAI-Thinking-1 | microsoft | 85.0 | model_id=mai-thinking-1；raw_score=0.850；max_score=1.0 |
| 22 | DeepSeek-R1-0528 | deepseek | 85.0 | model_id=deepseek-r1-0528；raw_score=0.850；max_score=1.0 |
| 23 | DeepSeek-V3.2-Exp | deepseek | 85.0 | model_id=deepseek-v3.2-exp；raw_score=0.850；max_score=1.0 |
| 24 | DeepSeek-V3.2 | deepseek | 85.0 | model_id=deepseek-v3.2；raw_score=0.850；max_score=1.0 |
| 25 | Seed 1.8 | bytedance | 84.9 | model_id=seed-1.8；raw_score=0.849；max_score=1.0 |
| 26 | MiMo-V2-Flash | xiaomi | 84.9 | model_id=mimo-v2-flash；raw_score=0.849；max_score=1.0 |
| 27 | Kimi K2-Thinking-0905 | moonshotai | 84.6 | model_id=kimi-k2-thinking-0905；raw_score=0.846；max_score=1.0 |
| 28 | GLM-4.5 | zai-org | 84.6 | model_id=glm-4.5；raw_score=0.846；max_score=1.0 |
| 29 | Qwen3-235B-A22B-Thinking-2507 | qwen | 84.4 | model_id=qwen3-235b-a22b-thinking-2507；raw_score=0.844；max_score=1.0 |
| 30 | GLM-4.7 | zai-org | 84.3 | model_id=glm-4.7；raw_score=0.843；max_score=1.0 |
| … | *（本榜共 139 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · MMLU

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=mmlu，全站 224 条，本次取回 724 条，按模型名去重后 100 个模型，本表取前 100）。HF 侧无同基准榜（补充）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-5 | openai | 92.5 | model_id=gpt-5-2025-08-07；raw_score=0.925；max_score=1.0 |
| 2 | Seed 1.8 | bytedance | 92.3 | model_id=seed-1.8；raw_score=0.923；max_score=1.0 |
| 3 | o1 (OpenAI) | openai | 91.8 | model_id=o1-2024-12-17；raw_score=0.918；max_score=1.0 |
| 4 | o1-preview | openai | 90.8 | model_id=o1-preview；raw_score=0.908；max_score=1.0 |
| 5 | GPT-4.5 | openai | 90.8 | model_id=gpt-4.5；raw_score=0.908；max_score=1.0 |
| 6 | Sarvam-105B | sarvamai | 90.6 | model_id=sarvam-105b；raw_score=0.906；max_score=1.0 |
| 7 | Qwen3 VL 235B A22B Thinking | qwen | 90.6 | model_id=qwen3-vl-235b-a22b-thinking；raw_score=0.906；max_score=1.0 |
| 8 | Claude 3.5 Sonnet | anthropic | 90.4 | model_id=claude-3-5-sonnet-20241022；raw_score=0.904；max_score=1.0 |
| 9 | Kimi K2 0905 | moonshotai | 90.2 | model_id=kimi-k2-0905；raw_score=0.902；max_score=1.0 |
| 10 | GPT-4.1 | openai | 90.2 | model_id=gpt-4.1-2025-04-14；raw_score=0.902；max_score=1.0 |
| 11 | GPT OSS 120B | openai | 90.0 | model_id=gpt-oss-120b；raw_score=0.900；max_score=1.0 |
| 12 | LongCat-Flash-Chat | meituan | 89.7 | model_id=longcat-flash-chat；raw_score=0.897；max_score=1.0 |
| 13 | Kimi K2 Instruct | moonshotai | 89.5 | model_id=kimi-k2-instruct；raw_score=0.895；max_score=1.0 |
| 14 | Kimi K2-Instruct-0905 | moonshotai | 89.5 | model_id=kimi-k2-instruct-0905；raw_score=0.895；max_score=1.0 |
| 15 | MiMo-V2.5-Pro | xiaomi | 89.4 | model_id=mimo-v2.5-pro；raw_score=0.894；max_score=1.0 |
| 16 | Qwen3 VL 235B A22B Instruct | qwen | 88.8 | model_id=qwen3-vl-235b-a22b-instruct；raw_score=0.888；max_score=1.0 |
| 17 | Qwen3 VL 32B Thinking | qwen | 88.7 | model_id=qwen3-vl-32b-thinking；raw_score=0.887；max_score=1.0 |
| 18 | GPT-4o | openai | 88.7 | model_id=gpt-4o-2024-05-13；raw_score=0.887；max_score=1.0 |
| 19 | DeepSeek-V3 | deepseek | 88.5 | model_id=deepseek-v3；raw_score=0.885；max_score=1.0 |
| 20 | Qwen3 235B A22B | qwen | 87.8 | model_id=qwen3-235b-a22b；raw_score=0.878；max_score=1.0 |
| 21 | Kimi K2 Base | moonshotai | 87.8 | model_id=kimi-k2-base；raw_score=0.878；max_score=1.0 |
| 22 | Qwen3 VL 30B A3B Thinking | qwen | 87.6 | model_id=qwen3-vl-30b-a3b-thinking；raw_score=0.876；max_score=1.0 |
| 23 | Grok-2 | xai | 87.5 | model_id=grok-2；raw_score=0.875；max_score=1.0 |
| 24 | GPT-4.1 mini | openai | 87.5 | model_id=gpt-4.1-mini-2025-04-14；raw_score=0.875；max_score=1.0 |
| 25 | Kimi-k1.5 | moonshotai | 87.4 | model_id=kimi-k1.5；raw_score=0.874；max_score=1.0 |
| 26 | Llama 3.1 405B Instruct | meta | 87.3 | model_id=llama-3.1-405b-instruct；raw_score=0.873；max_score=1.0 |
| 27 | o3-mini | openai | 86.9 | model_id=o3-mini；raw_score=0.869；max_score=1.0 |
| 28 | Claude 3 Opus | anthropic | 86.8 | model_id=claude-3-opus-20240229；raw_score=0.868；max_score=1.0 |
| 29 | GPT-4 Turbo | openai | 86.5 | model_id=gpt-4-turbo-2024-04-09；raw_score=0.865；max_score=1.0 |
| 30 | Qwen3 VL 32B Instruct | qwen | 86.4 | model_id=qwen3-vl-32b-instruct；raw_score=0.864；max_score=1.0 |
| … | *（本榜共 100 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · AIME 2025

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=aime-2025，全站 246 条，本次取回 246 条，按模型名去重后 120 个模型，本表取前 120）。HF 侧为 MathArena 口径，可交叉。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Kimi K2-Thinking-0905 | moonshotai | 100.0 | model_id=kimi-k2-thinking-0905；raw_score=1.000；max_score=1.0 |
| 2 | Grok-4 Heavy | xai | 100.0 | model_id=grok-4-heavy；raw_score=1.000；max_score=1.0 |
| 3 | GPT-5.2 Pro | openai | 100.0 | model_id=gpt-5.2-pro-2025-12-11；raw_score=1.000；max_score=1.0 |
| 4 | GPT-5.2 | openai | 100.0 | model_id=gpt-5.2-2025-12-11；raw_score=1.000；max_score=1.0 |
| 5 | Gemini 3 Pro | google | 100.0 | model_id=gemini-3-pro-preview；raw_score=1.000；max_score=1.0 |
| 6 | Claude Opus 4.6 | anthropic | 99.8 | model_id=claude-opus-4-6；raw_score=0.998；max_score=1.0 |
| 7 | Gemini 3 Flash | google | 99.7 | model_id=gemini-3-flash-preview；raw_score=0.997；max_score=1.0 |
| 8 | GPT-5.1 High | openai | 99.6 | model_id=gpt-5.1-high-2025-11-12；raw_score=0.996；max_score=1.0 |
| 9 | LongCat-Flash-Thinking-2601 | meituan | 99.6 | model_id=longcat-flash-thinking-2601；raw_score=0.996；max_score=1.0 |
| 10 | Nemotron 3 Nano (30B A3B) | nvidia | 99.2 | model_id=nemotron-3-nano-30b-a3b；raw_score=0.992；max_score=1.0 |
| 11 | GPT OSS 20B High | openai | 98.7 | model_id=gpt-oss-20b-high；raw_score=0.987；max_score=1.0 |
| 12 | GPT-5.1 Medium | openai | 98.4 | model_id=gpt-5.1-medium-2025-11-12；raw_score=0.984；max_score=1.0 |
| 13 | Seed 2.0 Pro | bytedance | 98.3 | model_id=seed-2.0-pro；raw_score=0.983；max_score=1.0 |
| 14 | Step-3.5-Flash | stepfun | 97.3 | model_id=step-3.5-flash；raw_score=0.973；max_score=1.0 |
| 15 | MAI-Thinking-1 | microsoft | 97.0 | model_id=mai-thinking-1；raw_score=0.970；max_score=1.0 |
| 16 | Sarvam-30B | sarvamai | 96.7 | model_id=sarvam-30b；raw_score=0.967；max_score=1.0 |
| 17 | Sarvam-105B | sarvamai | 96.7 | model_id=sarvam-105b；raw_score=0.967；max_score=1.0 |
| 18 | GPT-5.1 Codex High | openai | 96.7 | model_id=gpt-5.1-codex-high；raw_score=0.967；max_score=1.0 |
| 19 | Kimi K2.5 | moonshotai | 96.1 | model_id=kimi-k2.5；raw_score=0.961；max_score=1.0 |
| 20 | DeepSeek-V3.2-Speciale | deepseek | 96.0 | model_id=deepseek-v3.2-speciale；raw_score=0.960；max_score=1.0 |
| 21 | GLM-4.7 | zai-org | 95.7 | model_id=glm-4.7；raw_score=0.957；max_score=1.0 |
| 22 | GPT-5 High | openai | 94.6 | model_id=gpt-5-high-2025-08-07；raw_score=0.946；max_score=1.0 |
| 23 | GPT-5 | openai | 94.6 | model_id=gpt-5-2025-08-07；raw_score=0.946；max_score=1.0 |
| 24 | Seed 1.8 | bytedance | 94.3 | model_id=seed-1.8；raw_score=0.943；max_score=1.0 |
| 25 | MiMo-V2-Flash | xiaomi | 94.1 | model_id=mimo-v2-flash；raw_score=0.941；max_score=1.0 |
| 26 | GPT-5.1 Thinking | openai | 94.0 | model_id=gpt-5.1-thinking-2025-11-12；raw_score=0.940；max_score=1.0 |
| 27 | GPT-5.1 | openai | 94.0 | model_id=gpt-5.1-2025-11-13；raw_score=0.940；max_score=1.0 |
| 28 | GPT-5.1 Instant | openai | 94.0 | model_id=gpt-5.1-instant-2025-11-12；raw_score=0.940；max_score=1.0 |
| 29 | GLM-4.6 | zai-org | 93.9 | model_id=glm-4.6；raw_score=0.939；max_score=1.0 |
| 30 | Grok-3 | xai | 93.3 | model_id=grok-3；raw_score=0.933；max_score=1.0 |
| … | *（本榜共 120 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · AIME 2026

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=aime-2026，全站 56 条，本次取回 56 条，按模型名去重后 28 个模型，本表取前 28）。与 HF 官方榜 matharena-aime-2026 同赛事。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GLM-5.2 | zai-org | 99.2 | model_id=glm-5.2；raw_score=0.992；max_score=1.0 |
| 2 | Beam 1.0 | reflection | 97.7 | model_id=beam-1.0-501b-a23b；raw_score=0.977；max_score=1.0 |
| 3 | Inkling | thinking-machines | 97.1 | model_id=inkling；raw_score=0.971；max_score=1.0 |
| 4 | Sakana Namazu | sakana | 96.7 | model_id=sakana-namazu；raw_score=0.967；max_score=1.0 |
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

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=humanity's-last-exam，全站 354 条，本次取回 354 条，按模型名去重后 117 个模型，本表取前 117）。与 HF 官方榜 cais-hle 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Fable 5.2 | anthropic | 73.2 | model_id=claude-fable-5-2；raw_score=0.732；max_score=1.0 |
| 2 | Claude Fable 5.1 | anthropic | 65.0 | model_id=claude-fable-5-1；raw_score=0.650；max_score=1.0 |
| 3 | Claude Opus 5 | anthropic | 64.7 | model_id=claude-opus-5；raw_score=0.647；max_score=1.0 |
| 4 | Claude Mythos Preview | anthropic | 64.7 | model_id=claude-mythos-preview；raw_score=0.647；max_score=1.0 |
| 5 | Claude Fable 5 | anthropic | 64.5 | model_id=claude-fable-5；raw_score=0.645；max_score=1.0 |
| 6 | GLM-5.3 | zai-org | 62.5 | model_id=glm-5.3；raw_score=0.625；max_score=1.0 |
| 7 | Muse Spark 1.1 | meta | 62.1 | model_id=muse-spark-1.1；raw_score=0.621；max_score=1.0 |
| 8 | DeepSeek-V4-Pro-0813 | deepseek | 60.0 | model_id=deepseek-v4-pro-0813；raw_score=0.600；max_score=1.0 |
| 9 | Muse Spark | meta | 58.4 | model_id=muse-spark；raw_score=0.584；max_score=1.0 |
| 10 | Claude Opus 4.8 | anthropic | 57.9 | model_id=claude-opus-4-8；raw_score=0.579；max_score=1.0 |
| 11 | Claude Sonnet 5 | anthropic | 57.4 | model_id=claude-sonnet-5；raw_score=0.574；max_score=1.0 |
| 12 | GPT-5.5 Pro | openai | 57.2 | model_id=gpt-5.5-pro；raw_score=0.572；max_score=1.0 |
| 13 | Kimi K3 | moonshotai | 56.0 | model_id=kimi-k3；raw_score=0.560；max_score=1.0 |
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
| 24 | Kimi K2-Thinking-0905 | moonshotai | 51.0 | model_id=kimi-k2-thinking-0905；raw_score=0.510；max_score=1.0 |
| 25 | Grok-4 Heavy | xai | 50.7 | model_id=grok-4-heavy；raw_score=0.507；max_score=1.0 |
| 26 | Kimi K2.5 | moonshotai | 50.2 | model_id=kimi-k2.5；raw_score=0.502；max_score=1.0 |
| 27 | Claude Sonnet 4.6 | anthropic | 49.0 | model_id=claude-sonnet-4-6；raw_score=0.490；max_score=1.0 |
| 28 | Qwen3.5-27B | qwen | 48.5 | model_id=qwen3.5-27b；raw_score=0.485；max_score=1.0 |
| 29 | DeepSeek-V4-Pro-Max | deepseek | 48.2 | model_id=deepseek-v4-pro-max；raw_score=0.482；max_score=1.0 |
| 30 | Qwen3.5-122B-A10B | qwen | 47.5 | model_id=qwen3.5-122b-a10b；raw_score=0.475；max_score=1.0 |
| … | *（本榜共 117 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · MMMU-Pro

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=mmmu-pro，全站 304 条，本次取回 304 条，按模型名去重后 76 个模型，本表取前 76）。与 HF 官方榜 mmmu-mmmu-pro 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-6.1 Sol | openai | 86.0 | model_id=gpt-6.1-sol；raw_score=0.860；max_score=1.0 |
| 2 | Kimi K3.1 Pro | moonshotai | 84.1 | model_id=kimi-k3.1-pro；raw_score=0.841；max_score=1.0 |
| 3 | Gemini 3.5 Flash | google | 83.6 | model_id=gemini-3.5-flash；raw_score=0.836；max_score=1.0 |
| 4 | GPT-5.5 | openai | 83.2 | model_id=gpt-5.5；raw_score=0.832；max_score=1.0 |
| 5 | GPT-5.6 Sol | openai | 83.0 | model_id=gpt-5.6-sol；raw_score=0.830；max_score=1.0 |
| 6 | Seed 2.1 Pro | bytedance | 82.7 | model_id=seed-2.1-pro；raw_score=0.827；max_score=1.0 |
| 7 | Qwen3.8 Max | qwen | 82.3 | model_id=qwen3.8-max；raw_score=0.823；max_score=1.0 |
| 8 | Seed 2.1 Turbo | bytedance | 82.2 | model_id=seed-2.1-turbo；raw_score=0.822；max_score=1.0 |
| 9 | Inkling 2 Small | thinking-machines | 81.6 | model_id=inkling-2-small；raw_score=0.816；max_score=1.0 |
| 10 | Kimi K3 | moonshotai | 81.6 | model_id=kimi-k3；raw_score=0.816；max_score=1.0 |
| 11 | GPT-5.4 | openai | 81.2 | model_id=gpt-5.4；raw_score=0.812；max_score=1.0 |
| 12 | Gemini 3 Flash | google | 81.2 | model_id=gemini-3-flash-preview；raw_score=0.812；max_score=1.0 |
| 13 | Gemini 3 Pro | google | 81.0 | model_id=gemini-3-pro-preview；raw_score=0.810；max_score=1.0 |
| 14 | GPT-5.6 Terra | openai | 80.7 | model_id=gpt-5.6-terra；raw_score=0.807；max_score=1.0 |
| 15 | Gemini 3.1 Pro | google | 80.5 | model_id=gemini-3.1-pro-preview；raw_score=0.805；max_score=1.0 |
| 16 | Muse Spark | meta | 80.4 | model_id=muse-spark；raw_score=0.804；max_score=1.0 |
| 17 | Kimi K2.6 | moonshotai | 80.1 | model_id=kimi-k2.6；raw_score=0.801；max_score=1.0 |
| 18 | GPT-5.2 | openai | 79.5 | model_id=gpt-5.2-2025-12-11；raw_score=0.795；max_score=1.0 |
| 19 | Qwen3.7-Plus | qwen | 79.0 | model_id=qwen3.7-plus；raw_score=0.790；max_score=1.0 |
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
| … | *（本榜共 76 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · MATH

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=math，全站 142 条，本次取回 142 条，按模型名去重后 68 个模型，本表取前 68）。HF 侧无同基准榜（补充）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | o3-mini | openai | 97.9 | model_id=o3-mini；raw_score=0.979；max_score=1.0 |
| 2 | o1 (OpenAI) | openai | 96.4 | model_id=o1-2024-12-17；raw_score=0.964；max_score=1.0 |
| 3 | Mistral Large 3 | mistral | 90.4 | model_id=mistral-large-3-2509；raw_score=0.904；max_score=1.0 |
| 4 | MiniStral 3 (14B Instruct 2512) | mistral | 90.4 | model_id=ministral-3-14b-instruct-2512；raw_score=0.904；max_score=1.0 |
| 5 | Gemini 2.0 Flash | google | 89.7 | model_id=gemini-2.0-flash；raw_score=0.897；max_score=1.0 |
| 6 | Kimi K2 0905 | moonshotai | 89.1 | model_id=kimi-k2-0905；raw_score=0.891；max_score=1.0 |
| 7 | Gemma 3 27B | google | 89.0 | model_id=gemma-3-27b-it；raw_score=0.890；max_score=1.0 |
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
| 18 | Qwen2.5 14B Instruct | qwen | 80.0 | model_id=qwen-2.5-14b-instruct；raw_score=0.800；max_score=1.0 |
| 19 | Claude 3.5 Sonnet | anthropic | 78.3 | model_id=claude-3-5-sonnet-20241022；raw_score=0.783；max_score=1.0 |
| 20 | Gemini 1.5 Flash | google | 77.9 | model_id=gemini-1.5-flash；raw_score=0.779；max_score=1.0 |
| 21 | Llama 3.3 70B Instruct | meta | 77.0 | model_id=llama-3.3-70b-instruct；raw_score=0.770；max_score=1.0 |
| 22 | GPT-4o | openai | 76.6 | model_id=gpt-4o-2024-05-13；raw_score=0.766；max_score=1.0 |
| 23 | Nova Pro | amazon | 76.6 | model_id=nova-pro；raw_score=0.766；max_score=1.0 |
| 24 | Grok-2 | xai | 76.1 | model_id=grok-2；raw_score=0.761；max_score=1.0 |
| 25 | Gemma 3 4B | google | 75.6 | model_id=gemma-3-4b-it；raw_score=0.756；max_score=1.0 |
| 26 | Qwen2.5 7B Instruct | qwen | 75.5 | model_id=qwen-2.5-7b-instruct；raw_score=0.755；max_score=1.0 |
| 27 | DeepSeek-V2.5 | deepseek | 74.7 | model_id=deepseek-v2.5；raw_score=0.747；max_score=1.0 |
| 28 | Llama 3.1 405B Instruct | meta | 73.8 | model_id=llama-3.1-405b-instruct；raw_score=0.738；max_score=1.0 |
| 29 | Nova Lite | amazon | 73.3 | model_id=nova-lite；raw_score=0.733；max_score=1.0 |
| 30 | Grok-2 mini | xai | 73.0 | model_id=grok-2-mini；raw_score=0.730；max_score=1.0 |
| … | *（本榜共 68 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · BFCL v4（函数调用）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=bfcl-v4，全站 48 条，本次取回 48 条，按模型名去重后 24 个模型，本表取前 24）。★补缺口：HF 侧无含分数的函数调用官方榜。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.7 Max | qwen | 75.0 | model_id=qwen3.7-max；raw_score=0.750；max_score=1.0 |
| 2 | Ling 3.0 Flash | inclusionai | 73.0 | model_id=ling-3.0-flash；raw_score=0.730；max_score=1.0 |
| 3 | Qwen3.7-Plus | qwen | 72.9 | model_id=qwen3.7-plus；raw_score=0.729；max_score=1.0 |
| 4 | Qwen3.5-397B-A17B | qwen | 72.9 | model_id=qwen3.5-397b-a17b；raw_score=0.729；max_score=1.0 |
| 5 | Qwen3.5-122B-A10B | qwen | 72.2 | model_id=qwen3.5-122b-a10b；raw_score=0.722；max_score=1.0 |
| 6 | LFM3-1.7B | liquid | 71.4 | model_id=lfm3-1.7b；raw_score=0.714；max_score=1.0 |
| 7 | Qwen3.5-27B | qwen | 68.5 | model_id=qwen3.5-27b；raw_score=0.685；max_score=1.0 |
| 8 | Qwen3 Max Thinking | qwen | 67.7 | model_id=qwen3-max-thinking；raw_score=0.677；max_score=1.0 |
| 9 | Qwen3.5-35B-A3B | qwen | 67.3 | model_id=qwen3.5-35b-a3b；raw_score=0.673；max_score=1.0 |
| 10 | Qwen3.5-9B | qwen | 66.1 | model_id=qwen3.5-9b；raw_score=0.661；max_score=1.0 |
| 11 | K2 Horizon 3.7B | ifm | 64.6 | model_id=k2-horizon-3.7b；raw_score=0.646；max_score=1.0 |
| 12 | Nova 2 Pro | amazon | 61.6 | model_id=nova-2-pro；raw_score=0.616；max_score=1.0 |
| 13 | IBM Granite 4.2 30B | ibm | 61.4 | model_id=granite-4.2-30b；raw_score=0.614；max_score=1.0 |
| 14 | Nova 2 Lite | amazon | 60.3 | model_id=nova-2-lite；raw_score=0.603；max_score=1.0 |
| 15 | Nova 2 Omni | amazon | 58.3 | model_id=nova-2-omni；raw_score=0.583；max_score=1.0 |
| 16 | Seed 1.8 | bytedance | 57.2 | model_id=seed-1.8；raw_score=0.572；max_score=1.0 |
| 17 | LFM2.5-2.6B | liquid | 56.9 | model_id=lfm-2.5-2.6b；raw_score=0.569；max_score=1.0 |
| 18 | IBM Granite 4.2 3B | ibm | 52.4 | model_id=granite-4.2-3b；raw_score=0.524；max_score=1.0 |
| 19 | IBM Granite 4.2 8B | ibm | 52.4 | model_id=granite-4.2-8b；raw_score=0.524；max_score=1.0 |
| 20 | Qwen3.5-4B | qwen | 50.3 | model_id=qwen3.5-4b；raw_score=0.503；max_score=1.0 |
| 21 | Qwen3.5-2B | qwen | 43.6 | model_id=qwen3.5-2b；raw_score=0.436；max_score=1.0 |
| 22 | LFM2.5-VL-3B | liquid | 32.5 | model_id=lfm-2.5-vl-3b；raw_score=0.325；max_score=1.0 |
| 23 | K2 Horizon 0.9B | ifm | 28.0 | model_id=k2-horizon-0.9b；raw_score=0.280；max_score=1.0 |
| 24 | Qwen3.5-0.8B | qwen | 25.3 | model_id=qwen3.5-0.8b；raw_score=0.253；max_score=1.0 |

---

### LLM Stats 基准榜 · tau2-bench Retail

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=tau2-retail，全站 84 条，本次取回 84 条，按模型名去重后 28 个模型，本表取前 28）。★补缺口：工具调用 Agent 真实场景。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Opus 4.6 | anthropic | 91.9 | model_id=claude-opus-4-6；raw_score=0.919；max_score=1.0 |
| 2 | Claude Sonnet 4.6 | anthropic | 91.7 | model_id=claude-sonnet-4-6；raw_score=0.917；max_score=1.0 |
| 3 | Claude Opus 4.5 | anthropic | 88.9 | model_id=claude-opus-4-5-20251101；raw_score=0.889；max_score=1.0 |
| 4 | LongCat-Flash-Thinking-2601 | meituan | 88.6 | model_id=longcat-flash-thinking-2601；raw_score=0.886；max_score=1.0 |
| 5 | Muse Glimmer-30B | meta | 87.1 | model_id=muse-glimmer-30b；raw_score=0.871；max_score=1.0 |
| 6 | Claude Haiku 4.5 | anthropic | 83.2 | model_id=claude-haiku-4-5-20251001；raw_score=0.832；max_score=1.0 |
| 7 | GPT-5.2 | openai | 82.0 | model_id=gpt-5.2-2025-12-11；raw_score=0.820；max_score=1.0 |
| 8 | GPT-5 | openai | 81.1 | model_id=gpt-5-2025-08-07；raw_score=0.811；max_score=1.0 |
| 9 | o3 (OpenAI) | openai | 80.2 | model_id=o3-2025-04-16；raw_score=0.802；max_score=1.0 |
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
| 21 | LongCat-Flash-Chat | meituan | 71.3 | model_id=longcat-flash-chat；raw_score=0.713；max_score=1.0 |
| 22 | Kimi K2 Instruct | moonshotai | 70.6 | model_id=kimi-k2-instruct；raw_score=0.706；max_score=1.0 |
| 23 | Kimi K2-Instruct-0905 | moonshotai | 70.6 | model_id=kimi-k2-instruct-0905；raw_score=0.706；max_score=1.0 |
| 24 | Qwen3-Next-80B-A3B-Thinking | qwen | 67.8 | model_id=qwen3-next-80b-a3b-thinking；raw_score=0.678；max_score=1.0 |
| 25 | GPT-4o | openai | 63.4 | model_id=gpt-4o-2024-08-06；raw_score=0.634；max_score=1.0 |
| 26 | Nemotron 3 Super (120B A12B) | nvidia | 62.8 | model_id=nemotron-3-super-120b-a12b；raw_score=0.628；max_score=1.0 |
| 27 | Qwen3-Next-80B-A3B-Instruct | qwen | 57.3 | model_id=qwen3-next-80b-a3b-instruct；raw_score=0.573；max_score=1.0 |
| 28 | Nemotron 3 Nano (30B A3B) | nvidia | 56.9 | model_id=nemotron-3-nano-30b-a3b；raw_score=0.569；max_score=1.0 |

---

### LLM Stats 基准榜 · tau3-bench Banking

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=tau3-banking，全站 63 条，本次取回 63 条，按模型名去重后 21 个模型，本表取前 21）。★补缺口：金融域工具调用 Agent。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Ling 3.0 Flash Fin | inclusionai | 41.0 | model_id=ling-3.0-flash-fin；raw_score=0.410；max_score=1.0 |
| 2 | Inkling 2 Small | thinking-machines | 40.4 | model_id=inkling-2-small；raw_score=0.404；max_score=1.0 |
| 3 | Beam 1.0 | reflection | 36.1 | model_id=beam-1.0-501b-a23b；raw_score=0.361；max_score=1.0 |
| 4 | K2 Horizon 375B-A23B | ifm | 34.0 | model_id=k2-horizon-375b-a23b；raw_score=0.340；max_score=1.0 |
| 5 | Grok 4.5 | xai | 33.0 | model_id=grok-4.5；raw_score=0.330；max_score=1.0 |
| 6 | Mercury 3 | inceptionlabs | 30.2 | model_id=mercury-3；raw_score=0.302；max_score=1.0 |
| 7 | Ling 3.0 Flash | inclusionai | 28.0 | model_id=ling-3.0-flash；raw_score=0.280；max_score=1.0 |
| 8 | K2 Horizon MoVA 36B-A4B | ifm | 26.8 | model_id=k2-horizon-mova-36b-a4b；raw_score=0.268；max_score=1.0 |
| 9 | K2 Horizon 7B | ifm | 25.8 | model_id=k2-horizon-7b；raw_score=0.258；max_score=1.0 |
| 10 | K2 Horizon 32B | ifm | 24.1 | model_id=k2-horizon-32b；raw_score=0.241；max_score=1.0 |
| 11 | Inkling | thinking-machines | 23.7 | model_id=inkling；raw_score=0.237；max_score=1.0 |
| 12 | Muse Glimmer-30B | meta | 23.5 | model_id=muse-glimmer-30b；raw_score=0.235；max_score=1.0 |
| 13 | Solar Pro 4 | upstage | 23.0 | model_id=solar-pro4；raw_score=0.230；max_score=1.0 |
| 14 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 18.9 | model_id=nemotron-3.5-super-vl-120b-a12b；raw_score=0.189；max_score=1.0 |
| 15 | K2 Horizon 3.7B | ifm | 17.7 | model_id=k2-horizon-3.7b；raw_score=0.177；max_score=1.0 |
| 16 | Nemotron 3.5 Bolt (74B A9B 24GB) | nvidia | 17.0 | model_id=nemotron-3.5-bolt-74b-a9b-24gb；raw_score=0.170；max_score=1.0 |
| 17 | Inkling-Small | thinking-machines | 15.5 | model_id=inkling-small；raw_score=0.155；max_score=1.0 |
| 18 | Mistral Medium 3.5 | mistral | 13.4 | model_id=mistral-medium-3-5；raw_score=0.134；max_score=1.0 |
| 19 | Nemotron Labs Dory 1.0 (4B) | nvidia | 12.9 | model_id=nemotron-labs-dory-1.0-4b；raw_score=0.129；max_score=1.0 |
| 20 | Nemotron 3.5 Lightning (30B A3B) | nvidia | 9.3 | model_id=nemotron-3.5-lightning-30b-a3b；raw_score=0.093；max_score=1.0 |
| 21 | LFM2.5-2.6B | liquid | 5.7 | model_id=lfm-2.5-2.6b；raw_score=0.057；max_score=1.0 |

---

### LLM Stats 基准榜 · Arena-Hard v2

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=arena-hard-v2，全站 76 条，本次取回 76 条，按模型名去重后 19 个模型，本表取前 19）。与 HF LMArena 偏好榜口径互补。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | MiMo-V2-Flash | xiaomi | 86.2 | model_id=mimo-v2-flash；raw_score=0.862；max_score=1.0 |
| 2 | Qwen3-Next-80B-A3B-Instruct | qwen | 82.7 | model_id=qwen3-next-80b-a3b-instruct；raw_score=0.827；max_score=1.0 |
| 3 | Qwen3-235B-A22B-Thinking-2507 | qwen | 79.7 | model_id=qwen3-235b-a22b-thinking-2507；raw_score=0.797；max_score=1.0 |
| 4 | Qwen3-235B-A22B-Instruct-2507 | qwen | 79.2 | model_id=qwen3-235b-a22b-instruct-2507；raw_score=0.792；max_score=1.0 |
| 5 | Qwen3 VL 235B A22B Instruct | qwen | 77.4 | model_id=qwen3-vl-235b-a22b-instruct；raw_score=0.774；max_score=1.0 |
| 6 | Nemotron 3 Super (120B A12B) | nvidia | 73.9 | model_id=nemotron-3-super-120b-a12b；raw_score=0.739；max_score=1.0 |
| 7 | Sarvam-105B | sarvamai | 71.0 | model_id=sarvam-105b；raw_score=0.710；max_score=1.0 |
| 8 | IBM Granite 4.2 30B | ibm | 67.9 | model_id=granite-4.2-30b；raw_score=0.679；max_score=1.0 |
| 9 | Nemotron 3 Nano (30B A3B) | nvidia | 67.7 | model_id=nemotron-3-nano-30b-a3b；raw_score=0.677；max_score=1.0 |
| 10 | IBM Granite 4.2 8B | ibm | 65.2 | model_id=granite-4.2-8b；raw_score=0.652；max_score=1.0 |
| 11 | Qwen3 VL 32B Instruct | qwen | 64.7 | model_id=qwen3-vl-32b-instruct；raw_score=0.647；max_score=1.0 |
| 12 | Qwen3-Next-80B-A3B-Thinking | qwen | 62.3 | model_id=qwen3-next-80b-a3b-thinking；raw_score=0.623；max_score=1.0 |
| 13 | Qwen3 VL 32B Thinking | qwen | 60.5 | model_id=qwen3-vl-32b-thinking；raw_score=0.605；max_score=1.0 |
| 14 | Qwen3 VL 30B A3B Instruct | qwen | 58.5 | model_id=qwen3-vl-30b-a3b-instruct；raw_score=0.585；max_score=1.0 |
| 15 | Qwen3 VL 30B A3B Thinking | qwen | 56.7 | model_id=qwen3-vl-30b-a3b-thinking；raw_score=0.567；max_score=1.0 |
| 16 | Qwen3 VL 8B Thinking | qwen | 51.1 | model_id=qwen3-vl-8b-thinking；raw_score=0.511；max_score=1.0 |
| 17 | Sarvam-30B | sarvamai | 49.0 | model_id=sarvam-30b；raw_score=0.490；max_score=1.0 |
| 18 | Qwen3 VL 4B Thinking | qwen | 36.8 | model_id=qwen3-vl-4b-thinking；raw_score=0.368；max_score=1.0 |
| 19 | IBM Granite 4.2 3B | ibm | 35.0 | model_id=granite-4.2-3b；raw_score=0.350；max_score=1.0 |

---

### LLM Stats 基准榜 · ARC-AGI v2

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=arc-agi-v2，全站 57 条，本次取回 57 条，按模型名去重后 19 个模型，本表取前 19）。HF 侧无同基准榜（补充）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-6 Astra | openai | 95.0 | model_id=gpt-6-astra；raw_score=0.950；max_score=1.0 |
| 2 | GPT-5.5 | openai | 85.0 | model_id=gpt-5.5；raw_score=0.850；max_score=1.0 |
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
| 17 | o3 (OpenAI) | openai | 6.5 | model_id=o3-2025-04-16；raw_score=0.065；max_score=1.0 |
| 18 | Gemini 2.5 Pro | google | 4.9 | model_id=gemini-2.5-pro；raw_score=0.049；max_score=1.0 |
| 19 | Seed 2.0 Mini | bytedance | 1.5 | model_id=seed-2.0-mini；raw_score=0.015；max_score=1.0 |

---

### LLM Stats 基准榜 · Toolathlon（工具编排）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=toolathlon，全站 126 条，本次取回 126 条，按模型名去重后 41 个模型，本表取前 41）。与 HF 官方榜 hkust-nlp-toolathlon 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GLM-5.3-Flash | zai-org | 78.4 | model_id=glm-5.3-flash；raw_score=0.784；max_score=1.0 |
| 2 | Muse Spark 1.1 | meta | 75.6 | model_id=muse-spark-1.1；raw_score=0.756；max_score=1.0 |
| 3 | Hy4 preview | tencent | 74.1 | model_id=hy4-preview；raw_score=0.741；max_score=1.0 |
| 4 | DeepSeek-V4-Pro-0813 | deepseek | 74.1 | model_id=deepseek-v4-pro-0813；raw_score=0.741；max_score=1.0 |
| 5 | Qwen3.8 Flash | qwen | 73.5 | model_id=qwen3.8-flash；raw_score=0.735；max_score=1.0 |
| 6 | Qwen3.8-Flash-Next | qwen | 73.5 | model_id=qwen3.8-flash-next；raw_score=0.735；max_score=1.0 |
| 7 | Kimi K3 | moonshotai | 73.2 | model_id=kimi-k3；raw_score=0.732；max_score=1.0 |
| 8 | GLM-5.3 | zai-org | 73.0 | model_id=glm-5.3；raw_score=0.730；max_score=1.0 |
| 9 | Qwen3.8 Max | qwen | 72.5 | model_id=qwen3.8-max；raw_score=0.725；max_score=1.0 |
| 10 | DeepSeek-V4-Flash-0731 | deepseek | 70.3 | model_id=deepseek-v4-flash-0731；raw_score=0.703；max_score=1.0 |
| 11 | Claude Opus 4.8 | anthropic | 59.9 | model_id=claude-opus-4-8；raw_score=0.599；max_score=1.0 |
| 12 | GPT-5.6 Sol | openai | 58.0 | model_id=gpt-5.6-sol；raw_score=0.580；max_score=1.0 |
| 13 | Gemini 3.5 Flash | google | 56.5 | model_id=gemini-3.5-flash；raw_score=0.565；max_score=1.0 |
| 14 | GPT-5.5 | openai | 55.6 | model_id=gpt-5.5；raw_score=0.556；max_score=1.0 |
| 15 | GPT-5.4 | openai | 54.6 | model_id=gpt-5.4；raw_score=0.546；max_score=1.0 |
| 16 | Inkling-Small | thinking-machines | 54.4 | model_id=inkling-small；raw_score=0.544；max_score=1.0 |
| 17 | Claude Sonnet 5 | anthropic | 54.3 | model_id=claude-sonnet-5；raw_score=0.543；max_score=1.0 |
| 18 | GPT-5.6 Luna | openai | 53.4 | model_id=gpt-5.6-luna；raw_score=0.534；max_score=1.0 |
| 19 | GPT-5.6 Terra | openai | 53.1 | model_id=gpt-5.6-terra；raw_score=0.531；max_score=1.0 |
| 20 | DeepSeek-V4-Pro-Max | deepseek | 51.8 | model_id=deepseek-v4-pro-max；raw_score=0.518；max_score=1.0 |
| 21 | Seed 2.1 Pro | bytedance | 50.6 | model_id=seed-2.1-pro；raw_score=0.506；max_score=1.0 |
| 22 | Kimi K2.6 | moonshotai | 50.0 | model_id=kimi-k2.6；raw_score=0.500；max_score=1.0 |
| 23 | Laguna S 2.1 | poolside | 49.7 | model_id=laguna-s-2.1；raw_score=0.497；max_score=1.0 |
| 24 | Gemini 3 Flash | google | 49.4 | model_id=gemini-3-flash-preview；raw_score=0.494；max_score=1.0 |
| 25 | Seed 2.1 Turbo | bytedance | 49.1 | model_id=seed-2.1-turbo；raw_score=0.491；max_score=1.0 |
| 26 | Hy3 | tencent | 48.5 | model_id=hy3；raw_score=0.485；max_score=1.0 |
| 27 | GLM-5.2 | zai-org | 48.2 | model_id=glm-5.2；raw_score=0.482；max_score=1.0 |
| 28 | DeepSeek-V4-Flash-Max | deepseek | 47.8 | model_id=deepseek-v4-flash-max；raw_score=0.478；max_score=1.0 |
| 29 | GPT-5.2 | openai | 46.3 | model_id=gpt-5.2-2025-12-11；raw_score=0.463；max_score=1.0 |
| 30 | MiniMax M2.7 | minimax | 46.3 | model_id=minimax-m2.7；raw_score=0.463；max_score=1.0 |
| … | *（本榜共 41 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · Terminal-Bench 2.0

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=terminal-bench-2，全站 212 条，本次取回 212 条，按模型名去重后 52 个模型，本表取前 52）。与 HF 官方榜 harborframework-terminal-bench-2-0 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-5.5 | openai | 82.7 | model_id=gpt-5.5；raw_score=0.827；max_score=1.0 |
| 2 | Claude Mythos Preview | anthropic | 82.0 | model_id=claude-mythos-preview；raw_score=0.820；max_score=1.0 |
| 3 | Claude Sonnet 5 | anthropic | 80.4 | model_id=claude-sonnet-5；raw_score=0.804；max_score=1.0 |
| 4 | GPT-5.3 Codex | openai | 77.3 | model_id=gpt-5.3-codex；raw_score=0.773；max_score=1.0 |
| 5 | Gemini 3.5 Flash | google | 76.2 | model_id=gemini-3.5-flash；raw_score=0.762；max_score=1.0 |
| 6 | GPT-5.4 | openai | 75.1 | model_id=gpt-5.4；raw_score=0.751；max_score=1.0 |
| 7 | Claude Opus 4.8 | anthropic | 74.6 | model_id=claude-opus-4-8；raw_score=0.746；max_score=1.0 |
| 8 | Qwen3.7-Plus | qwen | 70.3 | model_id=qwen3.7-plus；raw_score=0.703；max_score=1.0 |
| 9 | Qwen3.7 Max | qwen | 69.7 | model_id=qwen3.7-max；raw_score=0.697；max_score=1.0 |
| 10 | Claude Opus 4.7 | anthropic | 69.4 | model_id=claude-opus-4-7；raw_score=0.694；max_score=1.0 |
| 11 | GLM-5.1 | zai-org | 69.0 | model_id=glm-5.1；raw_score=0.690；max_score=1.0 |
| 12 | Gemini 3.1 Pro | google | 68.5 | model_id=gemini-3.1-pro-preview；raw_score=0.685；max_score=1.0 |
| 13 | MiMo-V2.5-Pro | xiaomi | 68.4 | model_id=mimo-v2.5-pro；raw_score=0.684；max_score=1.0 |
| 14 | DeepSeek-V4-Pro-Max | deepseek | 67.9 | model_id=deepseek-v4-pro-max；raw_score=0.679；max_score=1.0 |
| 15 | Kimi K2.6 | moonshotai | 66.7 | model_id=kimi-k2.6；raw_score=0.667；max_score=1.0 |
| 16 | MiMo-V2.5 | xiaomi | 65.8 | model_id=mimo-v2.5；raw_score=0.658；max_score=1.0 |
| 17 | Claude Opus 4.6 | anthropic | 65.4 | model_id=claude-opus-4-6；raw_score=0.654；max_score=1.0 |
| 18 | GPT-5.2 Codex | openai | 64.0 | model_id=gpt-5.2-codex；raw_score=0.640；max_score=1.0 |
| 19 | Qwen3.6 Plus | qwen | 61.6 | model_id=qwen3.6-plus；raw_score=0.616；max_score=1.0 |
| 20 | GPT-5.4 mini | openai | 60.0 | model_id=gpt-5.4-mini；raw_score=0.600；max_score=1.0 |
| 21 | Qwen3.6-27B | qwen | 59.3 | model_id=qwen3.6-27b；raw_score=0.593；max_score=1.0 |
| 22 | Claude Opus 4.5 | anthropic | 59.3 | model_id=claude-opus-4-5-20251101；raw_score=0.593；max_score=1.0 |
| 23 | Claude Sonnet 4.6 | anthropic | 59.1 | model_id=claude-sonnet-4-6；raw_score=0.591；max_score=1.0 |
| 24 | Muse Spark | meta | 59.0 | model_id=muse-spark；raw_score=0.590；max_score=1.0 |
| 25 | MiMo-V2-Pro | xiaomi | 57.1 | model_id=mimo-v2-pro；raw_score=0.571；max_score=1.0 |
| 26 | MiniMax M2.7 | minimax | 57.0 | model_id=minimax-m2.7；raw_score=0.570；max_score=1.0 |
| 27 | DeepSeek-V4-Flash-Max | deepseek | 56.9 | model_id=deepseek-v4-flash-max；raw_score=0.569；max_score=1.0 |
| 28 | DeepSeek-V4-Flash-0423 | deepseek | 56.6 | model_id=deepseek-v4-flash-0423；raw_score=0.566；max_score=1.0 |
| 29 | GLM-5 | zai-org | 56.2 | model_id=glm-5；raw_score=0.562；max_score=1.0 |
| 30 | MAI-Code-1-Flash | microsoft | 54.8 | model_id=mai-code-1-flash；raw_score=0.548；max_score=1.0 |
| … | *（本榜共 52 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · ScreenSpot Pro（GUI 定位）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=screenspot-pro，全站 108 条，本次取回 108 条，按模型名去重后 27 个模型，本表取前 27）。与 HF 官方榜 likaixin-screenspot-pro 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-6 Astra | openai | 92.7 | model_id=gpt-6-astra；raw_score=0.927；max_score=1.0 |
| 2 | Claude Opus 4.8 | anthropic | 87.9 | model_id=claude-opus-4-8；raw_score=0.879；max_score=1.0 |
| 3 | GPT-5.2 | openai | 86.3 | model_id=gpt-5.2-2025-12-11；raw_score=0.863；max_score=1.0 |
| 4 | Qwen3.8 Max | qwen | 84.5 | model_id=qwen3.8-max；raw_score=0.845；max_score=1.0 |
| 5 | Muse Spark | meta | 84.1 | model_id=muse-spark；raw_score=0.841；max_score=1.0 |
| 6 | Qwen3.7-Plus | qwen | 79.0 | model_id=qwen3.7-plus；raw_score=0.790；max_score=1.0 |
| 7 | Muse Glimmer-30B | meta | 75.4 | model_id=muse-glimmer-30b；raw_score=0.754；max_score=1.0 |
| 8 | Gemini 3 Pro | google | 72.7 | model_id=gemini-3-pro-preview；raw_score=0.727；max_score=1.0 |
| 9 | Qwen3.5-122B-A10B | qwen | 70.4 | model_id=qwen3.5-122b-a10b；raw_score=0.704；max_score=1.0 |
| 10 | Qwen3.5-27B | qwen | 70.3 | model_id=qwen3.5-27b；raw_score=0.703；max_score=1.0 |
| 11 | Gemini 3 Flash | google | 69.1 | model_id=gemini-3-flash-preview；raw_score=0.691；max_score=1.0 |
| 12 | Qwen3.5-35B-A3B | qwen | 68.6 | model_id=qwen3.5-35b-a3b；raw_score=0.686；max_score=1.0 |
| 13 | Qwen3.6 Plus | qwen | 68.2 | model_id=qwen3.6-plus；raw_score=0.682；max_score=1.0 |
| 14 | Qwen3 VL 235B A22B Instruct | qwen | 62.0 | model_id=qwen3-vl-235b-a22b-instruct；raw_score=0.620；max_score=1.0 |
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
| 27 | Qwen2.5 VL 7B Instruct | qwen | 29.0 | model_id=qwen2.5-vl-7b；raw_score=0.290；max_score=1.0 |

---

### LLM Stats 基准榜 · GSM8K

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=gsm8k，全站 96 条，本次取回 96 条，按模型名去重后 47 个模型，本表取前 47）。与 HF 官方榜 openai-gsm8k 同基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | MiMo-V2.5-Pro | xiaomi | 99.6 | model_id=mimo-v2.5-pro；raw_score=0.996；max_score=1.0 |
| 2 | Kimi K2 Instruct | moonshotai | 97.3 | model_id=kimi-k2-instruct；raw_score=0.973；max_score=1.0 |
| 3 | o1 (OpenAI) | openai | 97.1 | model_id=o1-2024-12-17；raw_score=0.971；max_score=1.0 |
| 4 | GPT-4.5 | openai | 97.0 | model_id=gpt-4.5；raw_score=0.970；max_score=1.0 |
| 5 | Llama 3.1 405B Instruct | meta | 96.8 | model_id=llama-3.1-405b-instruct；raw_score=0.968；max_score=1.0 |
| 6 | Claude 3.5 Sonnet | anthropic | 96.4 | model_id=claude-3-5-sonnet-20241022；raw_score=0.964；max_score=1.0 |
| 7 | Qwen2.5 32B Instruct | qwen | 95.9 | model_id=qwen-2.5-32b-instruct；raw_score=0.959；max_score=1.0 |
| 8 | Gemma 3 27B | google | 95.9 | model_id=gemma-3-27b-it；raw_score=0.959；max_score=1.0 |
| 9 | Qwen2.5 72B Instruct | qwen | 95.8 | model_id=qwen-2.5-72b-instruct；raw_score=0.958；max_score=1.0 |
| 10 | DeepSeek-V2.5 | deepseek | 95.1 | model_id=deepseek-v2.5；raw_score=0.951；max_score=1.0 |
| 11 | Claude 3 Opus | anthropic | 95.0 | model_id=claude-3-opus-20240229；raw_score=0.950；max_score=1.0 |
| 12 | Qwen2.5 14B Instruct | qwen | 94.8 | model_id=qwen-2.5-14b-instruct；raw_score=0.948；max_score=1.0 |
| 13 | Nova Pro | amazon | 94.8 | model_id=nova-pro；raw_score=0.948；max_score=1.0 |
| 14 | Nova Lite | amazon | 94.5 | model_id=nova-lite；raw_score=0.945；max_score=1.0 |
| 15 | Gemma 3 12B | google | 94.4 | model_id=gemma-3-12b-it；raw_score=0.944；max_score=1.0 |
| 16 | Qwen3 235B A22B | qwen | 94.4 | model_id=qwen3-235b-a22b；raw_score=0.944；max_score=1.0 |
| 17 | Mistral Large 2 | mistral | 93.0 | model_id=mistral-large-2-2407；raw_score=0.930；max_score=1.0 |
| 18 | Claude 3 Sonnet | anthropic | 92.3 | model_id=claude-3-sonnet-20240229；raw_score=0.923；max_score=1.0 |
| 19 | Nova Micro | amazon | 92.3 | model_id=nova-micro；raw_score=0.923；max_score=1.0 |
| 20 | Kimi K2 Base | moonshotai | 92.1 | model_id=kimi-k2-base；raw_score=0.921；max_score=1.0 |
| 21 | Qwen2.5 7B Instruct | qwen | 91.6 | model_id=qwen-2.5-7b-instruct；raw_score=0.916；max_score=1.0 |
| 22 | Llama 3.1 Nemotron 70B Instruct | nvidia | 91.4 | model_id=llama-3.1-nemotron-70b-instruct；raw_score=0.914；max_score=1.0 |
| 23 | Qwen2.5-Coder 32B Instruct | qwen | 91.1 | model_id=qwen-2.5-coder-32b-instruct；raw_score=0.911；max_score=1.0 |
| 24 | Qwen2 72B Instruct | qwen | 91.1 | model_id=qwen2-72b-instruct；raw_score=0.911；max_score=1.0 |
| 25 | Gemini 1.5 Pro | google | 90.8 | model_id=gemini-1.5-pro；raw_score=0.908；max_score=1.0 |
| 26 | Grok-1.5 | xai | 90.0 | model_id=grok-1.5；raw_score=0.900；max_score=1.0 |
| 27 | Gemma 3 4B | google | 89.2 | model_id=gemma-3-4b-it；raw_score=0.892；max_score=1.0 |
| 28 | Claude 3 Haiku | anthropic | 88.9 | model_id=claude-3-haiku-20240307；raw_score=0.889；max_score=1.0 |
| 29 | Qwen2.5-Omni-7B | qwen | 88.7 | model_id=qwen2.5-omni-7b；raw_score=0.887；max_score=1.0 |
| 30 | Phi-3.5-MoE-instruct | microsoft | 88.7 | model_id=phi-3.5-moe-instruct；raw_score=0.887；max_score=1.0 |
| … | *（本榜共 47 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · MMMU

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=mmmu，全站 330 条，本次取回 330 条，按模型名去重后 66 个模型，本表取前 66）。与 HF MMMU-Pro 同族（不同拆分）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.6 Plus | qwen | 86.0 | model_id=qwen3.6-plus；raw_score=0.860；max_score=1.0 |
| 2 | GPT-5.1 Thinking | openai | 85.4 | model_id=gpt-5.1-thinking-2025-11-12；raw_score=0.854；max_score=1.0 |
| 3 | GPT-5.1 | openai | 85.4 | model_id=gpt-5.1-2025-11-13；raw_score=0.854；max_score=1.0 |
| 4 | GPT-5.1 Instant | openai | 85.4 | model_id=gpt-5.1-instant-2025-11-12；raw_score=0.854；max_score=1.0 |
| 5 | GPT-5 | openai | 84.2 | model_id=gpt-5-2025-08-07；raw_score=0.842；max_score=1.0 |
| 6 | Qwen3.5-122B-A10B | qwen | 83.9 | model_id=qwen3.5-122b-a10b；raw_score=0.839；max_score=1.0 |
| 7 | Seed 1.8 | bytedance | 83.4 | model_id=seed-1.8；raw_score=0.834；max_score=1.0 |
| 8 | Qwen3.6-27B | qwen | 82.9 | model_id=qwen3.6-27b；raw_score=0.829；max_score=1.0 |
| 9 | o3 (OpenAI) | openai | 82.9 | model_id=o3-2025-04-16；raw_score=0.829；max_score=1.0 |
| 10 | Qwen3.5-27B | qwen | 82.3 | model_id=qwen3.5-27b；raw_score=0.823；max_score=1.0 |
| 11 | Gemini 2.5 Pro Preview 06-05 | google | 82.0 | model_id=gemini-2.5-pro-preview-06-05；raw_score=0.820；max_score=1.0 |
| 12 | Qwen3.6-35B-A3B | qwen | 81.7 | model_id=qwen3.6-35b-a3b；raw_score=0.817；max_score=1.0 |
| 13 | o4-mini | openai | 81.6 | model_id=o4-mini；raw_score=0.816；max_score=1.0 |
| 14 | Qwen3.5-35B-A3B | qwen | 81.4 | model_id=qwen3.5-35b-a3b；raw_score=0.814；max_score=1.0 |
| 15 | Seed 2.0 Mini | bytedance | 79.7 | model_id=seed-2.0-mini；raw_score=0.797；max_score=1.0 |
| 16 | Gemini 2.5 Flash | google | 79.7 | model_id=gemini-2.5-flash；raw_score=0.797；max_score=1.0 |
| 17 | Gemini 2.5 Pro | google | 79.6 | model_id=gemini-2.5-pro；raw_score=0.796；max_score=1.0 |
| 18 | EXAONE 4.5 33B | lg | 78.7 | model_id=exaone-4.5-33b；raw_score=0.787；max_score=1.0 |
| 19 | Step3-VL-10B | stepfun | 78.1 | model_id=step3-vl-10b；raw_score=0.781；max_score=1.0 |
| 20 | Grok-3 | xai | 78.0 | model_id=grok-3；raw_score=0.780；max_score=1.0 |
| 21 | o1 (OpenAI) | openai | 77.6 | model_id=o1-2024-12-17；raw_score=0.776；max_score=1.0 |
| 22 | Gemini 2.0 Flash Thinking | google | 75.4 | model_id=gemini-2.0-flash-thinking；raw_score=0.754；max_score=1.0 |
| 23 | GPT-4.5 | openai | 75.2 | model_id=gpt-4.5；raw_score=0.752；max_score=1.0 |
| 24 | Command A+ | cohere | 75.1 | model_id=command-a-plus-05-2026；raw_score=0.751；max_score=1.0 |
| 25 | Claude 3.7 Sonnet | anthropic | 75.0 | model_id=claude-3-7-sonnet-20250219；raw_score=0.750；max_score=1.0 |
| 26 | GPT-4.1 | openai | 74.8 | model_id=gpt-4.1-2025-04-14；raw_score=0.748；max_score=1.0 |
| 27 | Claude Sonnet 4 | anthropic | 74.4 | model_id=claude-sonnet-4-20250514；raw_score=0.744；max_score=1.0 |
| 28 | Llama 4 Maverick | meta | 73.4 | model_id=llama-4-maverick；raw_score=0.734；max_score=1.0 |
| 29 | Gemini 2.5 Flash-Lite | google | 72.9 | model_id=gemini-2.5-flash-lite；raw_score=0.729；max_score=1.0 |
| 30 | GPT-4.1 mini | openai | 72.7 | model_id=gpt-4.1-mini-2025-04-14；raw_score=0.727；max_score=1.0 |
| … | *（本榜共 66 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · BrowseComp（联网检索）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=browsecomp，全站 228 条，本次取回 228 条，按模型名去重后 75 个模型，本表取前 75）。★补缺口：HF 侧只有 Search 偏好榜，无客观检索分。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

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
| 10 | ERNIE 5.5 Flash Preview | baidu | 87.4 | model_id=ernie-5.5-flash-preview；raw_score=0.874；max_score=1.0 |
| 11 | Claude Mythos Preview | anthropic | 86.9 | model_id=claude-mythos-preview；raw_score=0.869；max_score=1.0 |
| 12 | Kimi K2.6 | moonshotai | 86.3 | model_id=kimi-k2.6；raw_score=0.863；max_score=1.0 |
| 13 | Seed 2.1 Pro | bytedance | 86.2 | model_id=seed-2.1-pro；raw_score=0.862；max_score=1.0 |
| 14 | Gemini 3.1 Pro | google | 85.9 | model_id=gemini-3.1-pro-preview；raw_score=0.859；max_score=1.0 |
| 15 | Seed 2.1 Turbo | bytedance | 84.9 | model_id=seed-2.1-turbo；raw_score=0.849；max_score=1.0 |
| 16 | Claude Sonnet 5 | anthropic | 84.7 | model_id=claude-sonnet-5；raw_score=0.847；max_score=1.0 |
| 17 | Mistral Large 4 | mistral | 84.5 | model_id=mistral-large-4；raw_score=0.845；max_score=1.0 |
| 18 | GPT-5.5 | openai | 84.4 | model_id=gpt-5.5；raw_score=0.844；max_score=1.0 |
| 19 | Claude Opus 4.8 | anthropic | 84.3 | model_id=claude-opus-4-8；raw_score=0.843；max_score=1.0 |
| 20 | Hy3 | tencent | 84.2 | model_id=hy3；raw_score=0.842；max_score=1.0 |
| 21 | Claude Opus 4.6 | anthropic | 84.0 | model_id=claude-opus-4-6；raw_score=0.840；max_score=1.0 |
| 22 | MiniMax M3 | minimax | 83.5 | model_id=minimax-m3；raw_score=0.835；max_score=1.0 |
| 23 | DeepSeek-V4-Pro-Max | deepseek | 83.4 | model_id=deepseek-v4-pro-max；raw_score=0.834；max_score=1.0 |
| 24 | GPT-5.6 Luna | openai | 83.3 | model_id=gpt-5.6-luna；raw_score=0.833；max_score=1.0 |
| 25 | GPT-5.4 | openai | 82.7 | model_id=gpt-5.4；raw_score=0.827；max_score=1.0 |
| 26 | GLM-5.1 | zai-org | 79.3 | model_id=glm-5.1；raw_score=0.793；max_score=1.0 |
| 27 | Claude Opus 4.7 | anthropic | 79.3 | model_id=claude-opus-4-7；raw_score=0.793；max_score=1.0 |
| 28 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 78.0 | model_id=nemotron-3.5-super-vl-120b-a12b；raw_score=0.780；max_score=1.0 |
| 29 | GPT-5.2 Pro | openai | 77.9 | model_id=gpt-5.2-pro-2025-12-11；raw_score=0.779；max_score=1.0 |
| 30 | Inkling-Small | thinking-machines | 77.4 | model_id=inkling-small；raw_score=0.774；max_score=1.0 |
| … | *（本榜共 75 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · MCP Atlas（MCP 工具生态）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=mcp-atlas，全站 172 条，本次取回 172 条，按模型名去重后 43 个模型，本表取前 43）。★补缺口：MCP 工具调用专榜，HF 侧无。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Muse Spark Open | meta | 89.2 | model_id=muse-spark-open；raw_score=0.892；max_score=1.0 |
| 2 | Muse Spark 1.1 | meta | 88.1 | model_id=muse-spark-1.1；raw_score=0.881；max_score=1.0 |
| 3 | Inkling 2 Small | thinking-machines | 85.0 | model_id=inkling-2-small；raw_score=0.850；max_score=1.0 |
| 4 | ERNIE 5.5 Flash Preview | baidu | 84.6 | model_id=ernie-5.5-flash-preview；raw_score=0.846；max_score=1.0 |
| 5 | Kimi K3 | moonshotai | 84.2 | model_id=kimi-k3；raw_score=0.842；max_score=1.0 |
| 6 | Seed 2.1 Pro | bytedance | 83.8 | model_id=seed-2.1-pro；raw_score=0.838；max_score=1.0 |
| 7 | Hy4 preview | tencent | 83.7 | model_id=hy4-preview；raw_score=0.837；max_score=1.0 |
| 8 | Gemini 3.5 Flash | google | 83.6 | model_id=gemini-3.5-flash；raw_score=0.836；max_score=1.0 |
| 9 | LongCat-2.5 | meituan | 83.1 | model_id=longcat-2.5；raw_score=0.831；max_score=1.0 |
| 10 | Claude Opus 4.8 | anthropic | 82.2 | model_id=claude-opus-4-8；raw_score=0.822；max_score=1.0 |
| 11 | Beam 1.0 | reflection | 80.8 | model_id=beam-1.0-501b-a23b；raw_score=0.808；max_score=1.0 |
| 12 | Seed 2.1 Turbo | bytedance | 80.3 | model_id=seed-2.1-turbo；raw_score=0.803；max_score=1.0 |
| 13 | Inkling-Small | thinking-machines | 79.6 | model_id=inkling-small；raw_score=0.796；max_score=1.0 |
| 14 | Hy3 | tencent | 79.1 | model_id=hy3；raw_score=0.791；max_score=1.0 |
| 15 | Claude Opus 4.7 | anthropic | 77.3 | model_id=claude-opus-4-7；raw_score=0.773；max_score=1.0 |
| 16 | GLM-5.2 | zai-org | 76.8 | model_id=glm-5.2；raw_score=0.768；max_score=1.0 |
| 17 | Qwen3.7 Max | qwen | 76.4 | model_id=qwen3.7-max；raw_score=0.764；max_score=1.0 |
| 18 | Inkling | thinking-machines | 76.0 | model_id=inkling；raw_score=0.760；max_score=1.0 |
| 19 | Kimi K2.7 Code | moonshotai | 76.0 | model_id=kimi-k2.7-code；raw_score=0.760；max_score=1.0 |
| 20 | Muse Glimmer-30B | meta | 75.5 | model_id=muse-glimmer-30b；raw_score=0.755；max_score=1.0 |
| 21 | GPT-5.5 | openai | 75.3 | model_id=gpt-5.5；raw_score=0.753；max_score=1.0 |
| 22 | MiniMax M3 | minimax | 74.2 | model_id=minimax-m3；raw_score=0.742；max_score=1.0 |
| 23 | Qwen3.6 Plus | qwen | 74.1 | model_id=qwen3.6-plus；raw_score=0.741；max_score=1.0 |
| 24 | DeepSeek-V4-Pro-Max | deepseek | 73.6 | model_id=deepseek-v4-pro-max；raw_score=0.736；max_score=1.0 |
| 25 | Qwen3.7-Plus | qwen | 73.2 | model_id=qwen3.7-plus；raw_score=0.732；max_score=1.0 |
| 26 | GLM-5.1 | zai-org | 71.8 | model_id=glm-5.1；raw_score=0.718；max_score=1.0 |
| 27 | Gemini 3.1 Pro | google | 69.2 | model_id=gemini-3.1-pro-preview；raw_score=0.692；max_score=1.0 |
| 28 | DeepSeek-V4-Flash-Max | deepseek | 69.0 | model_id=deepseek-v4-flash-max；raw_score=0.690；max_score=1.0 |
| 29 | GLM-5 | zai-org | 67.8 | model_id=glm-5；raw_score=0.678；max_score=1.0 |
| 30 | DeepSeek-V4-Flash-0423 | deepseek | 67.4 | model_id=deepseek-v4-flash-0423；raw_score=0.674；max_score=1.0 |
| … | *（本榜共 43 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · OSWorld-Verified（GUI Agent）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=osworld-verified，全站 112 条，本次取回 112 条，按模型名去重后 28 个模型，本表取前 28）。★补缺口：整机 GUI 操作 Agent。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.8 Max | qwen | 86.1 | model_id=qwen3.8-max；raw_score=0.861；max_score=1.0 |
| 2 | Claude Fable 5 | anthropic | 85.0 | model_id=claude-fable-5；raw_score=0.850；max_score=1.0 |
| 3 | Qwen3.8-27B | qwen | 84.3 | model_id=qwen3.8-27b；raw_score=0.843；max_score=1.0 |
| 4 | Claude Opus 4.8 | anthropic | 83.4 | model_id=claude-opus-4-8；raw_score=0.834；max_score=1.0 |
| 5 | Gemini 3.6 Flash | google | 83.0 | model_id=gemini-3.6-flash；raw_score=0.830；max_score=1.0 |
| 6 | MiMo-V2.6-Pro | xiaomi | 82.0 | model_id=mimo-v2.6-pro；raw_score=0.820；max_score=1.0 |
| 7 | Claude Sonnet 5 | anthropic | 81.2 | model_id=claude-sonnet-5；raw_score=0.812；max_score=1.0 |
| 8 | MiMo-V2.6-Flash | xiaomi | 80.8 | model_id=mimo-v2.6-flash；raw_score=0.808；max_score=1.0 |
| 9 | Muse Spark 1.1 | meta | 80.8 | model_id=muse-spark-1.1；raw_score=0.808；max_score=1.0 |
| 10 | Muse Spark Open | meta | 80.4 | model_id=muse-spark-open；raw_score=0.804；max_score=1.0 |
| 11 | Claude Mythos Preview | anthropic | 79.6 | model_id=claude-mythos-preview；raw_score=0.796；max_score=1.0 |
| 12 | GPT-5.5 | openai | 78.7 | model_id=gpt-5.5；raw_score=0.787；max_score=1.0 |
| 13 | Gemini 3.5 Flash | google | 78.4 | model_id=gemini-3.5-flash；raw_score=0.784；max_score=1.0 |
| 14 | Claude Opus 4.7 | anthropic | 78.0 | model_id=claude-opus-4-7；raw_score=0.780；max_score=1.0 |
| 15 | GPT-5.4 | openai | 75.0 | model_id=gpt-5.4；raw_score=0.750；max_score=1.0 |
| 16 | Gemini 3.5 Flash-Lite | google | 74.0 | model_id=gemini-3.5-flash-lite；raw_score=0.740；max_score=1.0 |
| 17 | Qwen3.7-Plus | qwen | 73.3 | model_id=qwen3.7-plus；raw_score=0.733；max_score=1.0 |
| 18 | Kimi K2.6 | moonshotai | 73.1 | model_id=kimi-k2.6；raw_score=0.731；max_score=1.0 |
| 19 | GPT-5.4 mini | openai | 72.1 | model_id=gpt-5.4-mini；raw_score=0.721；max_score=1.0 |
| 20 | MiniMax M3 | minimax | 70.1 | model_id=minimax-m3；raw_score=0.701；max_score=1.0 |
| 21 | Muse Glimmer-30B | meta | 65.9 | model_id=muse-glimmer-30b；raw_score=0.659；max_score=1.0 |
| 22 | GPT-5.3 Codex | openai | 64.7 | model_id=gpt-5.3-codex；raw_score=0.647；max_score=1.0 |
| 23 | Qwen3.6 Plus | qwen | 62.5 | model_id=qwen3.6-plus；raw_score=0.625；max_score=1.0 |
| 24 | Qwen3.5-122B-A10B | qwen | 58.0 | model_id=qwen3.5-122b-a10b；raw_score=0.580；max_score=1.0 |
| 25 | Qwen3.5-27B | qwen | 56.2 | model_id=qwen3.5-27b；raw_score=0.562；max_score=1.0 |
| 26 | Qwen3.5-35B-A3B | qwen | 54.5 | model_id=qwen3.5-35b-a3b；raw_score=0.545；max_score=1.0 |
| 27 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 51.1 | model_id=nemotron-3.5-super-vl-120b-a12b；raw_score=0.511；max_score=1.0 |
| 28 | GPT-5.4 nano | openai | 39.0 | model_id=gpt-5.4-nano；raw_score=0.390；max_score=1.0 |

---

### LLM Stats 基准榜 · tau2-bench Telecom

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=tau2-telecom，全站 111 条，本次取回 111 条，按模型名去重后 37 个模型，本表取前 37）。tau2 家族补充（retail/airline/telecom 三域）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | LongCat-Flash-Thinking-2601 | meituan | 99.3 | model_id=longcat-flash-thinking-2601；raw_score=0.993；max_score=1.0 |
| 2 | Claude Opus 4.6 | anthropic | 99.3 | model_id=claude-opus-4-6；raw_score=0.993；max_score=1.0 |
| 3 | GPT-5.4 | openai | 98.9 | model_id=gpt-5.4；raw_score=0.989；max_score=1.0 |
| 4 | GPT-5.2 | openai | 98.7 | model_id=gpt-5.2-2025-12-11；raw_score=0.987；max_score=1.0 |
| 5 | Claude Opus 4.5 | anthropic | 98.2 | model_id=claude-opus-4-5-20251101；raw_score=0.982；max_score=1.0 |
| 6 | GPT-5.5 | openai | 98.0 | model_id=gpt-5.5；raw_score=0.980；max_score=1.0 |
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
| 18 | MiniMax M2.1 | minimax | 87.0 | model_id=minimax-m2.1；raw_score=0.870；max_score=1.0 |
| 19 | MiniMax M2 | minimax | 87.0 | model_id=minimax-m2；raw_score=0.870；max_score=1.0 |
| 20 | Command A+ | cohere | 85.0 | model_id=command-a-plus-05-2026；raw_score=0.850；max_score=1.0 |
| 21 | LongCat-Flash-Thinking | meituan | 83.1 | model_id=longcat-flash-thinking；raw_score=0.831；max_score=1.0 |
| 22 | Claude Haiku 4.5 | anthropic | 83.0 | model_id=claude-haiku-4-5-20251001；raw_score=0.830；max_score=1.0 |
| 23 | Nova 2 Omni | amazon | 80.0 | model_id=nova-2-omni；raw_score=0.800；max_score=1.0 |
| 24 | Nova 2 Lite | amazon | 76.0 | model_id=nova-2-lite；raw_score=0.760；max_score=1.0 |
| 25 | LongCat-Flash-Chat | meituan | 73.7 | model_id=longcat-flash-chat；raw_score=0.737；max_score=1.0 |
| 26 | EXAONE 4.5 33B | lg | 73.0 | model_id=exaone-4.5-33b；raw_score=0.730；max_score=1.0 |
| 27 | LongCat-Flash-Lite | meituan | 72.8 | model_id=longcat-flash-lite；raw_score=0.728；max_score=1.0 |
| 28 | MAI-Code-1-Flash | microsoft | 71.7 | model_id=mai-code-1-flash；raw_score=0.717；max_score=1.0 |
| 29 | Kimi K2 Instruct | moonshotai | 65.8 | model_id=kimi-k2-instruct；raw_score=0.658；max_score=1.0 |
| 30 | Kimi K2-Instruct-0905 | moonshotai | 65.8 | model_id=kimi-k2-instruct-0905；raw_score=0.658；max_score=1.0 |
| … | *（本榜共 37 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · SciCode（科学计算代码）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=scicode，全站 222 条，本次取回 222 条，按模型名去重后 37 个模型，本表取前 37）。★补缺口：科研代码生成。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Mistral Large 4 | mistral | 91.8 | model_id=mistral-large-4；raw_score=0.918；max_score=1.0 |
| 2 | Seed 2.1 Pro | bytedance | 59.8 | model_id=seed-2.1-pro；raw_score=0.598；max_score=1.0 |
| 3 | Gemini 3.1 Pro | google | 59.0 | model_id=gemini-3.1-pro-preview；raw_score=0.590；max_score=1.0 |
| 4 | Muse Spark Open | meta | 58.5 | model_id=muse-spark-open；raw_score=0.585；max_score=1.0 |
| 5 | Seed 2.1 Turbo | bytedance | 57.8 | model_id=seed-2.1-turbo；raw_score=0.578；max_score=1.0 |
| 6 | Qwen3.7 Max | qwen | 53.5 | model_id=qwen3.7-max；raw_score=0.535；max_score=1.0 |
| 7 | Kimi K2.6 | moonshotai | 52.2 | model_id=kimi-k2.6；raw_score=0.522；max_score=1.0 |
| 8 | Qwen3.7-Plus | qwen | 51.3 | model_id=qwen3.7-plus；raw_score=0.513；max_score=1.0 |
| 9 | Beam 1.0 | reflection | 49.2 | model_id=beam-1.0-501b-a23b；raw_score=0.492；max_score=1.0 |
| 10 | Inkling-Small | thinking-machines | 48.7 | model_id=inkling-small；raw_score=0.487；max_score=1.0 |
| 11 | Kimi K2.5 | moonshotai | 48.7 | model_id=kimi-k2.5；raw_score=0.487；max_score=1.0 |
| 12 | Solar Mini 4 | upstage | 47.6 | model_id=solar-mini4；raw_score=0.476；max_score=1.0 |
| 13 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 47.1 | model_id=nemotron-3.5-super-vl-120b-a12b；raw_score=0.471；max_score=1.0 |
| 14 | Kimi K2-Thinking-0905 | moonshotai | 44.8 | model_id=kimi-k2-thinking-0905；raw_score=0.448；max_score=1.0 |
| 15 | Nemotron 3 Ultra (550B A55B) | nvidia | 44.6 | model_id=nemotron-3-ultra-550b-a55b；raw_score=0.446；max_score=1.0 |
| 16 | Muse Glimmer-30B | meta | 43.6 | model_id=muse-glimmer-30b；raw_score=0.436；max_score=1.0 |
| 17 | K2 Horizon 375B-A23B | ifm | 42.7 | model_id=k2-horizon-375b-a23b；raw_score=0.427；max_score=1.0 |
| 18 | Nemotron 3 Super (120B A12B) | nvidia | 42.0 | model_id=nemotron-3-super-120b-a12b；raw_score=0.420；max_score=1.0 |
| 19 | GLM-4.5 | zai-org | 41.7 | model_id=glm-4.5；raw_score=0.417；max_score=1.0 |
| 20 | Nemotron 3.5 Bolt (74B A9B 24GB) | nvidia | 41.0 | model_id=nemotron-3.5-bolt-74b-a9b-24gb；raw_score=0.410；max_score=1.0 |
| 21 | MiniMax M2.1 | minimax | 39.0 | model_id=minimax-m2.1；raw_score=0.390；max_score=1.0 |
| 22 | K2 Horizon MoVA 36B-A4B | ifm | 38.9 | model_id=k2-horizon-mova-36b-a4b；raw_score=0.389；max_score=1.0 |
| 23 | IBM Granite 4.2 30B | ibm | 38.8 | model_id=granite-4.2-30b；raw_score=0.388；max_score=1.0 |
| 24 | North Mini Code 1.0 | cohere | 38.2 | model_id=north-mini-code-1.0；raw_score=0.382；max_score=1.0 |
| 25 | Command A+ | cohere | 38.0 | model_id=command-a-plus-05-2026；raw_score=0.380；max_score=1.0 |
| 26 | Mercury 2 | inceptionlabs | 38.0 | model_id=mercury-2；raw_score=0.380；max_score=1.0 |
| 27 | K2 Horizon 32B | ifm | 37.9 | model_id=k2-horizon-32b；raw_score=0.379；max_score=1.0 |
| 28 | GLM-4.5-Air | zai-org | 37.3 | model_id=glm-4.5-air；raw_score=0.373；max_score=1.0 |
| 29 | IBM Granite 4.2 8B | ibm | 36.1 | model_id=granite-4.2-8b；raw_score=0.361；max_score=1.0 |
| 30 | MiniMax M2 | minimax | 36.0 | model_id=minimax-m2；raw_score=0.360；max_score=1.0 |
| … | *（本榜共 37 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · Aider-Polyglot（多语言代码编辑）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=aider-polyglot，全站 44 条，本次取回 44 条，按模型名去重后 22 个模型，本表取前 22）。HF 侧无同基准榜（补充）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | GPT-5 | openai | 88.0 | model_id=gpt-5-2025-08-07；raw_score=0.880；max_score=1.0 |
| 2 | Gemini 2.5 Pro Preview 06-05 | google | 82.2 | model_id=gemini-2.5-pro-preview-06-05；raw_score=0.822；max_score=1.0 |
| 3 | o3 (OpenAI) | openai | 81.3 | model_id=o3-2025-04-16；raw_score=0.813；max_score=1.0 |
| 4 | Gemini 2.5 Pro | google | 76.5 | model_id=gemini-2.5-pro；raw_score=0.765；max_score=1.0 |
| 5 | DeepSeek-V3.2-Exp | deepseek | 74.5 | model_id=deepseek-v3.2-exp；raw_score=0.745；max_score=1.0 |
| 6 | DeepSeek-R1-0528 | deepseek | 71.6 | model_id=deepseek-r1-0528；raw_score=0.716；max_score=1.0 |
| 7 | o4-mini | openai | 68.9 | model_id=o4-mini；raw_score=0.689；max_score=1.0 |
| 8 | DeepSeek-V3.1 | deepseek | 68.4 | model_id=deepseek-v3.1；raw_score=0.684；max_score=1.0 |
| 9 | o3-mini | openai | 66.7 | model_id=o3-mini；raw_score=0.667；max_score=1.0 |
| 10 | Gemini 2.5 Flash | google | 61.9 | model_id=gemini-2.5-flash；raw_score=0.619；max_score=1.0 |
| 11 | Qwen3-Coder 480B A35B Instruct | qwen | 61.8 | model_id=qwen3-coder-480b-a35b-instruct；raw_score=0.618；max_score=1.0 |
| 12 | Kimi K2 Instruct | moonshotai | 60.0 | model_id=kimi-k2-instruct；raw_score=0.600；max_score=1.0 |
| 13 | Kimi K2-Instruct-0905 | moonshotai | 60.0 | model_id=kimi-k2-instruct-0905；raw_score=0.600；max_score=1.0 |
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

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=supergpqa，全站 333 条，本次取回 333 条，按模型名去重后 37 个模型，本表取前 37）。比 GPQA 更广的学科覆盖。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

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
| 9 | Qwen3.6-27B | qwen | 66.0 | model_id=qwen3.6-27b；raw_score=0.660；max_score=1.0 |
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
| 21 | Qwen3 VL 32B Thinking | qwen | 59.0 | model_id=qwen3-vl-32b-thinking；raw_score=0.590；max_score=1.0 |
| 22 | Qwen3-Next-80B-A3B-Instruct | qwen | 58.8 | model_id=qwen3-next-80b-a3b-instruct；raw_score=0.588；max_score=1.0 |
| 23 | Qwen3.5-9B | qwen | 58.2 | model_id=qwen3.5-9b；raw_score=0.582；max_score=1.0 |
| 24 | Kimi K2 Instruct | moonshotai | 57.2 | model_id=kimi-k2-instruct；raw_score=0.572；max_score=1.0 |
| 25 | Kimi K2-Instruct-0905 | moonshotai | 57.2 | model_id=kimi-k2-instruct-0905；raw_score=0.572；max_score=1.0 |
| 26 | Qwen3 VL 30B A3B Thinking | qwen | 56.4 | model_id=qwen3-vl-30b-a3b-thinking；raw_score=0.564；max_score=1.0 |
| 27 | Qwen3 VL 32B Instruct | qwen | 54.6 | model_id=qwen3-vl-32b-instruct；raw_score=0.546；max_score=1.0 |
| 28 | Qwen3 VL 30B A3B Instruct | qwen | 53.1 | model_id=qwen3-vl-30b-a3b-instruct；raw_score=0.531；max_score=1.0 |
| 29 | Qwen3.5-4B | qwen | 52.9 | model_id=qwen3.5-4b；raw_score=0.529；max_score=1.0 |
| 30 | Qwen3 VL 8B Thinking | qwen | 51.2 | model_id=qwen3-vl-8b-thinking；raw_score=0.512；max_score=1.0 |
| … | *（本榜共 37 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · MMLU-Redux

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=mmlu-redux，全站 200 条，本次取回 200 条，按模型名去重后 48 个模型，本表取前 48）。MMLU 数据修正版（对照 mmlu）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Qwen3.7 Max | qwen | 95.0 | model_id=qwen3.7-max；raw_score=0.950；max_score=1.0 |
| 2 | Qwen3.5-397B-A17B | qwen | 94.9 | model_id=qwen3.5-397b-a17b；raw_score=0.949；max_score=1.0 |
| 3 | Qwen3.7-Plus | qwen | 94.5 | model_id=qwen3.7-plus；raw_score=0.945；max_score=1.0 |
| 4 | Qwen3.6 Plus | qwen | 94.5 | model_id=qwen3.6-plus；raw_score=0.945；max_score=1.0 |
| 5 | Kimi K2-Thinking-0905 | moonshotai | 94.4 | model_id=kimi-k2-thinking-0905；raw_score=0.944；max_score=1.0 |
| 6 | Qwen3.5-122B-A10B | qwen | 94.0 | model_id=qwen3.5-122b-a10b；raw_score=0.940；max_score=1.0 |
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
| … | *（本榜共 48 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · AIME 2024

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=aime-2024，全站 108 条，本次取回 108 条，按模型名去重后 52 个模型，本表取前 52）。与 AIME 2025/2026 构成时间序列。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Grok-3 Mini | xai | 95.8 | model_id=grok-3-mini；raw_score=0.958；max_score=1.0 |
| 2 | o4-mini | openai | 93.4 | model_id=o4-mini；raw_score=0.934；max_score=1.0 |
| 3 | Grok-3 | xai | 93.3 | model_id=grok-3；raw_score=0.933；max_score=1.0 |
| 4 | LongCat-Flash-Thinking | meituan | 93.3 | model_id=longcat-flash-thinking；raw_score=0.933；max_score=1.0 |
| 5 | Gemini 2.5 Pro | google | 92.0 | model_id=gemini-2.5-pro；raw_score=0.920；max_score=1.0 |
| 6 | o3 (OpenAI) | openai | 91.6 | model_id=o3-2025-04-16；raw_score=0.916；max_score=1.0 |
| 7 | DeepSeek-R1-0528 | deepseek | 91.4 | model_id=deepseek-r1-0528；raw_score=0.914；max_score=1.0 |
| 8 | GLM-4.5 | zai-org | 91.0 | model_id=glm-4.5；raw_score=0.910；max_score=1.0 |
| 9 | Ministral 3 (14B Reasoning 2512) | mistral | 89.8 | model_id=ministral-14b-latest；raw_score=0.898；max_score=1.0 |
| 10 | GLM-4.5-Air | zai-org | 89.4 | model_id=glm-4.5-air；raw_score=0.894；max_score=1.0 |
| 11 | Gemini 2.5 Flash | google | 88.0 | model_id=gemini-2.5-flash；raw_score=0.880；max_score=1.0 |
| 12 | o3-mini | openai | 87.3 | model_id=o3-mini；raw_score=0.873；max_score=1.0 |
| 13 | DeepSeek R1 Zero | deepseek | 86.7 | model_id=deepseek-r1-zero；raw_score=0.867；max_score=1.0 |
| 14 | DeepSeek R1 Distill Llama 70B | deepseek | 86.7 | model_id=deepseek-r1-distill-llama-70b；raw_score=0.867；max_score=1.0 |
| 15 | o1-pro | openai | 86.0 | model_id=o1-pro；raw_score=0.860；max_score=1.0 |
| 16 | MiniMax M1 80K | minimax | 86.0 | model_id=minimax-m1-80k；raw_score=0.860；max_score=1.0 |
| 17 | Qwen3 235B A22B | qwen | 85.7 | model_id=qwen3-235b-a22b；raw_score=0.857；max_score=1.0 |
| 18 | MiniCPM-SALA | openbmb | 83.8 | model_id=minicpm-sala；raw_score=0.838；max_score=1.0 |
| 19 | MiniMax M1 40K | minimax | 83.3 | model_id=minimax-m1-40k；raw_score=0.833；max_score=1.0 |
| 20 | DeepSeek R1 Distill Qwen 7B | deepseek | 83.3 | model_id=deepseek-r1-distill-qwen-7b；raw_score=0.833；max_score=1.0 |
| 21 | DeepSeek R1 Distill Qwen 32B | deepseek | 83.3 | model_id=deepseek-r1-distill-qwen-32b；raw_score=0.833；max_score=1.0 |
| 22 | Qwen3 32B | qwen | 81.4 | model_id=qwen3-32b；raw_score=0.814；max_score=1.0 |
| 23 | Phi 4 Reasoning Plus | microsoft | 81.3 | model_id=phi-4-reasoning-plus；raw_score=0.813；max_score=1.0 |
| 24 | Granite 3.3 8B Instruct | ibm | 81.2 | model_id=granite-3.3-8b-instruct；raw_score=0.812；max_score=1.0 |
| 25 | Granite 3.3 8B Base | ibm | 81.2 | model_id=granite-3.3-8b-base；raw_score=0.812；max_score=1.0 |
| 26 | Qwen3 30B A3B | qwen | 80.4 | model_id=qwen3-30b-a3b；raw_score=0.804；max_score=1.0 |
| 27 | DeepSeek R1 Distill Qwen 14B | deepseek | 80.0 | model_id=deepseek-r1-distill-qwen-14b；raw_score=0.800；max_score=1.0 |
| 28 | DeepSeek R1 Distill Llama 8B | deepseek | 80.0 | model_id=deepseek-r1-distill-llama-8b；raw_score=0.800；max_score=1.0 |
| 29 | Claude 3.7 Sonnet | anthropic | 80.0 | model_id=claude-3-7-sonnet-20250219；raw_score=0.800；max_score=1.0 |
| 30 | QwQ-32B | qwen | 79.5 | model_id=qwq-32b；raw_score=0.795；max_score=1.0 |
| … | *（本榜共 52 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · LiveBench（动态更新）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=livebench，全站 114 条，本次取回 114 条，按模型名去重后 38 个模型，本表取前 38）。抗污染动态基准。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | o3-mini | openai | 84.6 | model_id=o3-mini；raw_score=0.846；max_score=1.0 |
| 2 | GPT-5.5 | openai | 80.7 | model_id=gpt-5.5；raw_score=0.807；max_score=1.0 |
| 3 | GPT-5.4 | openai | 80.3 | model_id=gpt-5.4；raw_score=0.803；max_score=1.0 |
| 4 | Gemini 3.1 Pro | google | 79.9 | model_id=gemini-3.1-pro-preview；raw_score=0.799；max_score=1.0 |
| 5 | Claude Fable 5 | anthropic | 78.3 | model_id=claude-fable-5；raw_score=0.783；max_score=1.0 |
| 6 | Claude Opus 4.8 | anthropic | 77.2 | model_id=claude-opus-4-8；raw_score=0.772；max_score=1.0 |
| 7 | Qwen3 235B A22B | qwen | 77.1 | model_id=qwen3-235b-a22b；raw_score=0.771；max_score=1.0 |
| 8 | Claude Opus 4.7 | anthropic | 76.9 | model_id=claude-opus-4-7；raw_score=0.769；max_score=1.0 |
| 9 | Kimi K2 Instruct | moonshotai | 76.4 | model_id=kimi-k2-instruct；raw_score=0.764；max_score=1.0 |
| 10 | Kimi K2-Instruct-0905 | moonshotai | 76.4 | model_id=kimi-k2-instruct-0905；raw_score=0.764；max_score=1.0 |
| 11 | Claude Opus 4.6 | anthropic | 76.3 | model_id=claude-opus-4-6；raw_score=0.763；max_score=1.0 |
| 12 | Claude Opus 4.5 | anthropic | 76.0 | model_id=claude-opus-4-5-20251101；raw_score=0.760；max_score=1.0 |
| 13 | Claude Sonnet 4.6 | anthropic | 75.5 | model_id=claude-sonnet-4-6；raw_score=0.755；max_score=1.0 |
| 14 | Gemini 3.5 Flash | google | 75.0 | model_id=gemini-3.5-flash；raw_score=0.750；max_score=1.0 |
| 15 | Qwen3 32B | qwen | 74.9 | model_id=qwen3-32b；raw_score=0.749；max_score=1.0 |
| 16 | GPT-5.2 | openai | 74.8 | model_id=gpt-5.2-2025-12-11；raw_score=0.748；max_score=1.0 |
| 17 | GPT-5.2 Codex | openai | 74.3 | model_id=gpt-5.2-codex；raw_score=0.743；max_score=1.0 |
| 18 | Qwen3 30B A3B | qwen | 74.3 | model_id=qwen3-30b-a3b；raw_score=0.743；max_score=1.0 |
| 19 | Qwen3.7 Max | qwen | 74.3 | model_id=qwen3.7-max；raw_score=0.743；max_score=1.0 |
| 20 | DeepSeek-V4-Pro-Max | deepseek | 73.6 | model_id=deepseek-v4-pro-max；raw_score=0.736；max_score=1.0 |
| 21 | Gemini 3 Pro | google | 73.4 | model_id=gemini-3-pro-preview；raw_score=0.734；max_score=1.0 |
| 22 | QwQ-32B | qwen | 73.1 | model_id=qwq-32b；raw_score=0.731；max_score=1.0 |
| 23 | GPT-5.3 Codex | openai | 72.8 | model_id=gpt-5.3-codex；raw_score=0.728；max_score=1.0 |
| 24 | Gemini 3 Flash | google | 72.4 | model_id=gemini-3-flash-preview；raw_score=0.724；max_score=1.0 |
| 25 | Kimi K2.6 | moonshotai | 72.2 | model_id=kimi-k2.6；raw_score=0.722；max_score=1.0 |
| 26 | GPT-5.1 High | openai | 72.0 | model_id=gpt-5.1-high-2025-11-12；raw_score=0.720；max_score=1.0 |
| 27 | Kimi K2.7 Code | moonshotai | 71.9 | model_id=kimi-k2.7-code；raw_score=0.719；max_score=1.0 |
| 28 | Qwen3.6 Plus | qwen | 70.8 | model_id=qwen3.6-plus；raw_score=0.709；max_score=1.0 |
| 29 | GLM-5.1 | zai-org | 70.2 | model_id=glm-5.1；raw_score=0.702；max_score=1.0 |
| 30 | GPT-5.4 nano | openai | 70.1 | model_id=gpt-5.4-nano；raw_score=0.701；max_score=1.0 |
| … | *（本榜共 38 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · SimpleQA（事实性）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=simpleqa，全站 141 条，本次取回 141 条，按模型名去重后 44 个模型，本表取前 44）。★补缺口：短事实问答准确率。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | DeepSeek-V3.2-Exp | deepseek | 97.1 | model_id=deepseek-v3.2-exp；raw_score=0.971；max_score=1.0 |
| 2 | Grok 4 Fast | xai | 95.0 | model_id=grok-4-fast；raw_score=0.950；max_score=1.0 |
| 3 | DeepSeek-V3.1 | deepseek | 93.4 | model_id=deepseek-v3.1；raw_score=0.934；max_score=1.0 |
| 4 | DeepSeek-R1-0528 | deepseek | 92.3 | model_id=deepseek-r1-0528；raw_score=0.923；max_score=1.0 |
| 5 | ERNIE 5.0 | baidu | 75.0 | model_id=ernie-5.0；raw_score=0.750；max_score=1.0 |
| 6 | Gemini 3 Pro | google | 72.1 | model_id=gemini-3-pro-preview；raw_score=0.721；max_score=1.0 |
| 7 | Gemini 3 Flash | google | 68.7 | model_id=gemini-3-flash-preview；raw_score=0.687；max_score=1.0 |
| 8 | GPT-4.5 | openai | 62.5 | model_id=gpt-4.5；raw_score=0.625；max_score=1.0 |
| 9 | DeepSeek-V4-Pro-Max | deepseek | 57.9 | model_id=deepseek-v4-pro-max；raw_score=0.579；max_score=1.0 |
| 10 | Qwen3 VL 32B Thinking | qwen | 55.4 | model_id=qwen3-vl-32b-thinking；raw_score=0.554；max_score=1.0 |
| 11 | Qwen3-235B-A22B-Instruct-2507 | qwen | 54.3 | model_id=qwen3-235b-a22b-instruct-2507；raw_score=0.543；max_score=1.0 |
| 12 | Gemini 2.5 Pro Preview 06-05 | google | 54.0 | model_id=gemini-2.5-pro-preview-06-05；raw_score=0.540；max_score=1.0 |
| 13 | Qwen3 VL 235B A22B Instruct | qwen | 51.9 | model_id=qwen3-vl-235b-a22b-instruct；raw_score=0.519；max_score=1.0 |
| 14 | Gemini 2.5 Pro | google | 50.8 | model_id=gemini-2.5-pro；raw_score=0.508；max_score=1.0 |
| 15 | Qwen3 VL 8B Thinking | qwen | 49.6 | model_id=qwen3-vl-8b-thinking；raw_score=0.496；max_score=1.0 |
| 16 | Qwen3 VL 4B Instruct | qwen | 48.0 | model_id=qwen3-vl-4b-instruct；raw_score=0.480；max_score=1.0 |
| 17 | o1 (OpenAI) | openai | 47.0 | model_id=o1-2024-12-17；raw_score=0.470；max_score=1.0 |
| 18 | Qwen3 VL 235B A22B Thinking | qwen | 44.4 | model_id=qwen3-vl-235b-a22b-thinking；raw_score=0.444；max_score=1.0 |
| 19 | Gemini 3.1 Flash-Lite | google | 43.3 | model_id=gemini-3.1-flash-lite-preview；raw_score=0.433；max_score=1.0 |
| 20 | o1-preview | openai | 42.4 | model_id=o1-preview；raw_score=0.424；max_score=1.0 |
| 21 | GPT-4o | openai | 38.2 | model_id=gpt-4o-2024-08-06；raw_score=0.382；max_score=1.0 |
| 22 | Kimi K2 Base | moonshotai | 35.3 | model_id=kimi-k2-base；raw_score=0.353；max_score=1.0 |
| 23 | DeepSeek-V4-Flash-Max | deepseek | 34.1 | model_id=deepseek-v4-flash-max；raw_score=0.341；max_score=1.0 |
| 24 | Kimi K2 Instruct | moonshotai | 31.0 | model_id=kimi-k2-instruct；raw_score=0.310；max_score=1.0 |
| 25 | Kimi K2-Instruct-0905 | moonshotai | 31.0 | model_id=kimi-k2-instruct-0905；raw_score=0.310；max_score=1.0 |
| 26 | DeepSeek-V4-Flash-0423 | deepseek | 28.9 | model_id=deepseek-v4-flash-0423；raw_score=0.289；max_score=1.0 |
| 27 | Qwen3 VL 30B A3B Instruct | qwen | 27.0 | model_id=qwen3-vl-30b-a3b-instruct；raw_score=0.270；max_score=1.0 |
| 28 | Gemini 2.5 Flash | google | 26.9 | model_id=gemini-2.5-flash；raw_score=0.269；max_score=1.0 |
| 29 | DeepSeek-V3 | deepseek | 24.9 | model_id=deepseek-v3；raw_score=0.249；max_score=1.0 |
| 30 | Qwen3 VL 30B A3B Thinking | qwen | 23.9 | model_id=qwen3-vl-30b-a3b-thinking；raw_score=0.239；max_score=1.0 |
| … | *（本榜共 44 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · IFEval（指令遵循）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=ifeval，全站 284 条，本次取回 284 条，按模型名去重后 71 个模型，本表取前 71）。★补缺口：可验证指令遵循（HF 侧仅偏好切片）。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | LFM3-1.7B | liquid | 96.7 | model_id=lfm3-1.7b；raw_score=0.967；max_score=1.0 |
| 2 | Qwen3.5-27B | qwen | 95.0 | model_id=qwen3.5-27b；raw_score=0.950；max_score=1.0 |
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
| 22 | LongCat-Flash-Chat | meituan | 89.7 | model_id=longcat-flash-chat；raw_score=0.896；max_score=1.0 |
| 23 | EXAONE 4.5 33B | lg | 89.6 | model_id=exaone-4.5-33b；raw_score=0.896；max_score=1.0 |
| 24 | Llama 3.1 Nemotron Ultra 253B v1 | nvidia | 89.5 | model_id=llama-3.1-nemotron-ultra-253b-v1；raw_score=0.894；max_score=1.0 |
| 25 | Qwen3-Next-80B-A3B-Thinking | qwen | 88.9 | model_id=qwen3-next-80b-a3b-thinking；raw_score=0.889；max_score=1.0 |
| 26 | Gemma 3 12B | google | 88.9 | model_id=gemma-3-12b-it；raw_score=0.889；max_score=1.0 |
| 27 | Qwen3-235B-A22B-Instruct-2507 | qwen | 88.7 | model_id=qwen3-235b-a22b-instruct-2507；raw_score=0.887；max_score=1.0 |
| 28 | Llama 3.1 405B Instruct | meta | 88.6 | model_id=llama-3.1-405b-instruct；raw_score=0.886；max_score=1.0 |
| 29 | Qwen3 VL 235B A22B Thinking | qwen | 88.2 | model_id=qwen3-vl-235b-a22b-thinking；raw_score=0.882；max_score=1.0 |
| 30 | GPT-4.5 | openai | 88.2 | model_id=gpt-4.5；raw_score=0.882；max_score=1.0 |
| … | *（本榜共 71 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · CharXiv-R（图表推理）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=charxiv-r，全站 192 条，本次取回 192 条，按模型名去重后 64 个模型，本表取前 64）。★补缺口：论文图表理解。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Claude Mythos Preview | anthropic | 93.2 | model_id=claude-mythos-preview；raw_score=0.932；max_score=1.0 |
| 2 | Kimi K3 | moonshotai | 91.3 | model_id=kimi-k3；raw_score=0.913；max_score=1.0 |
| 3 | Claude Opus 4.7 | anthropic | 91.0 | model_id=claude-opus-4-7；raw_score=0.910；max_score=1.0 |
| 4 | Qwen3.8 Flash | qwen | 90.6 | model_id=qwen3.8-flash；raw_score=0.906；max_score=1.0 |
| 5 | Qwen3.8-Flash-Next | qwen | 90.6 | model_id=qwen3.8-flash-next；raw_score=0.906；max_score=1.0 |
| 6 | LongCat-2.5 | meituan | 90.2 | model_id=longcat-2.5；raw_score=0.902；max_score=1.0 |
| 7 | Qwen3.8-27B | qwen | 90.2 | model_id=qwen3.8-27b；raw_score=0.902；max_score=1.0 |
| 8 | Claude Opus 4.8 | anthropic | 89.9 | model_id=claude-opus-4-8；raw_score=0.899；max_score=1.0 |
| 9 | GLM-5.3-Flash | zai-org | 89.4 | model_id=glm-5.3-flash；raw_score=0.894；max_score=1.0 |
| 10 | Gemini 3.6 Flash | google | 89.4 | model_id=gemini-3.6-flash；raw_score=0.894；max_score=1.0 |
| 11 | Kimi K3.1 Pro | moonshotai | 89.0 | model_id=kimi-k3.1-pro；raw_score=0.890；max_score=1.0 |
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
| 29 | MiMo-V2.5 | xiaomi | 81.0 | model_id=mimo-v2.5；raw_score=0.810；max_score=1.0 |
| 30 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 80.8 | model_id=nemotron-3.5-super-vl-120b-a12b；raw_score=0.808；max_score=1.0 |
| … | *（本榜共 64 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · AA-LCR（长上下文推理）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=aa-lcr，全站 64 条，本次取回 64 条，按模型名去重后 32 个模型，本表取前 32）。★补缺口：长上下文客观评测。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Solar Mini 4 | upstage | 83.3 | model_id=solar-mini4；raw_score=0.833；max_score=1.0 |
| 2 | Muse Glimmer-30B | meta | 80.0 | model_id=muse-glimmer-30b；raw_score=0.800；max_score=1.0 |
| 3 | Beam 1.0 | reflection | 78.2 | model_id=beam-1.0-501b-a23b；raw_score=0.782；max_score=1.0 |
| 4 | Mercury 3 | inceptionlabs | 77.7 | model_id=mercury-3；raw_score=0.777；max_score=1.0 |
| 5 | K2 Horizon 375B-A23B | ifm | 76.0 | model_id=k2-horizon-375b-a23b；raw_score=0.760；max_score=1.0 |
| 6 | Hy3 | tencent | 73.4 | model_id=hy3；raw_score=0.734；max_score=1.0 |
| 7 | Mistral Small 4 | mistral | 71.2 | model_id=mistral-small-latest；raw_score=0.712；max_score=1.0 |
| 8 | Nemotron Labs Dory 1.0 (4B) | nvidia | 71.0 | model_id=nemotron-labs-dory-1.0-4b；raw_score=0.710；max_score=1.0 |
| 9 | Solar Pro 4 | upstage | 71.0 | model_id=solar-pro4；raw_score=0.710；max_score=1.0 |
| 10 | Kimi K2.5 | moonshotai | 70.0 | model_id=kimi-k2.5；raw_score=0.700；max_score=1.0 |
| 11 | Qwen3 Max Thinking | qwen | 68.7 | model_id=qwen3-max-thinking；raw_score=0.687；max_score=1.0 |
| 12 | Qwen3.5-397B-A17B | qwen | 68.7 | model_id=qwen3.5-397b-a17b；raw_score=0.687；max_score=1.0 |
| 13 | Nemotron 3.5 Super VL (120B A12B) | nvidia | 68.6 | model_id=nemotron-3.5-super-vl-120b-a12b；raw_score=0.686；max_score=1.0 |
| 14 | Qwen3.6 Plus | qwen | 68.3 | model_id=qwen3.6-plus；raw_score=0.683；max_score=1.0 |
| 15 | K2 Horizon 7B | ifm | 68.0 | model_id=k2-horizon-7b；raw_score=0.680；max_score=1.0 |
| 16 | K2 Horizon 32B | ifm | 68.0 | model_id=k2-horizon-32b；raw_score=0.680；max_score=1.0 |
| 17 | Qwen3.5-122B-A10B | qwen | 66.9 | model_id=qwen3.5-122b-a10b；raw_score=0.669；max_score=1.0 |
| 18 | K2 Horizon MoVA 36B-A4B | ifm | 66.3 | model_id=k2-horizon-mova-36b-a4b；raw_score=0.663；max_score=1.0 |
| 19 | Qwen3.5-27B | qwen | 66.1 | model_id=qwen3.5-27b；raw_score=0.661；max_score=1.0 |
| 20 | Nemotron 3 Ultra (550B A55B) | nvidia | 65.4 | model_id=nemotron-3-ultra-550b-a55b；raw_score=0.654；max_score=1.0 |
| 21 | Ling 3.0 Flash | inclusionai | 65.1 | model_id=ling-3.0-flash；raw_score=0.651；max_score=1.0 |
| 22 | Nemotron 3.5 Bolt (74B A9B 24GB) | nvidia | 64.1 | model_id=nemotron-3.5-bolt-74b-a9b-24gb；raw_score=0.641；max_score=1.0 |
| 23 | Qwen3.5-9B | qwen | 63.0 | model_id=qwen3.5-9b；raw_score=0.630；max_score=1.0 |
| 24 | MiniMax M2.1 | minimax | 62.0 | model_id=minimax-m2.1；raw_score=0.620；max_score=1.0 |
| 25 | Qwen3.5-35B-A3B | qwen | 58.5 | model_id=qwen3.5-35b-a3b；raw_score=0.585；max_score=1.0 |
| 26 | Nemotron 3 Super (120B A12B) | nvidia | 58.3 | model_id=nemotron-3-super-120b-a12b；raw_score=0.583；max_score=1.0 |
| 27 | Qwen3.5-4B | qwen | 57.0 | model_id=qwen3.5-4b；raw_score=0.570；max_score=1.0 |
| 28 | LFM3-1.7B | liquid | 52.8 | model_id=lfm3-1.7b；raw_score=0.528；max_score=1.0 |
| 29 | Nemotron 3.5 Lightning (30B A3B) | nvidia | 52.0 | model_id=nemotron-3.5-lightning-30b-a3b；raw_score=0.520；max_score=1.0 |
| 30 | EXAONE 4.5 33B | lg | 50.6 | model_id=exaone-4.5-33b；raw_score=0.506；max_score=1.0 |
| … | *（本榜共 32 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### LLM Stats 基准榜 · Finance Agent v2（金融 Agent）

- **指标**：得分（%，满分 100，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[LLM Stats（单基准实测）](https://llm-stats.com/benchmarks)
- **口径/说明**：LLM Stats 单基准榜（benchmark=finance-agent-v2，全站 84 条，本次取回 84 条，按模型名去重后 28 个模型，本表取前 28）。★金融域 Agent 专榜。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；经 REST 获取。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Ling 3.0 Flash Fin | inclusionai | 59.8 | model_id=ling-3.0-flash-fin；raw_score=0.598；max_score=1.0 |
| 2 | Gemini 3.5 Flash | google | 57.9 | model_id=gemini-3.5-flash；raw_score=0.579；max_score=1.0 |
| 3 | Muse Spark 1.1 | meta | 57.2 | model_id=muse-spark-1.1；raw_score=0.572；max_score=1.0 |
| 4 | Claude Fable 5 | anthropic | 56.3 | model_id=claude-fable-5；raw_score=0.563；max_score=1.0 |
| 5 | Mistral Large 4 | mistral | 54.7 | model_id=mistral-large-4；raw_score=0.547；max_score=1.0 |
| 6 | Claude Opus 4.8 | anthropic | 53.9 | model_id=claude-opus-4-8；raw_score=0.539；max_score=1.0 |
| 7 | GPT-5.5 | openai | 51.8 | model_id=gpt-5.5；raw_score=0.518；max_score=1.0 |
| 8 | Claude Opus 4.7 | anthropic | 51.5 | model_id=claude-opus-4-7；raw_score=0.515；max_score=1.0 |
| 9 | Claude Sonnet 4.6 | anthropic | 51.0 | model_id=claude-sonnet-4-6；raw_score=0.510；max_score=1.0 |
| 10 | Qwen3.7 Max | qwen | 48.4 | model_id=qwen3.7-max；raw_score=0.483；max_score=1.0 |
| 11 | MiniMax M3 | minimax | 48.3 | model_id=minimax-m3；raw_score=0.483；max_score=1.0 |
| 12 | GPT-5.4 mini | openai | 45.4 | model_id=gpt-5.4-mini；raw_score=0.454；max_score=1.0 |
| 13 | Kimi K2.6 | moonshotai | 44.9 | model_id=kimi-k2.6；raw_score=0.449；max_score=1.0 |
| 14 | GLM-5.1 | zai-org | 44.8 | model_id=glm-5.1；raw_score=0.448；max_score=1.0 |
| 15 | Gemini 3.1 Pro | google | 43.0 | model_id=gemini-3.1-pro-preview；raw_score=0.430；max_score=1.0 |
| 16 | Gemini 3 Flash | google | 42.5 | model_id=gemini-3-flash-preview；raw_score=0.425；max_score=1.0 |
| 17 | MiMo-V2.5-Pro | xiaomi | 41.5 | model_id=mimo-v2.5-pro；raw_score=0.415；max_score=1.0 |
| 18 | Qwen3.6 Plus | qwen | 40.9 | model_id=qwen3.6-plus；raw_score=0.408；max_score=1.0 |
| 19 | Qwen3.7-Plus | qwen | 38.2 | model_id=qwen3.7-plus；raw_score=0.382；max_score=1.0 |
| 20 | GPT-5.4 nano | openai | 38.2 | model_id=gpt-5.4-nano；raw_score=0.382；max_score=1.0 |
| 21 | Grok 4.3 | xai | 37.7 | model_id=grok-4.3；raw_score=0.377；max_score=1.0 |
| 22 | Nemotron 3 Ultra (550B A55B) | nvidia | 37.5 | model_id=nemotron-3-ultra-550b-a55b；raw_score=0.375；max_score=1.0 |
| 23 | MiMo-V2.5 | xiaomi | 36.7 | model_id=mimo-v2.5；raw_score=0.367；max_score=1.0 |
| 24 | Mistral Medium 3.5 | mistral | 32.1 | model_id=mistral-medium-3-5；raw_score=0.321；max_score=1.0 |
| 25 | Claude Haiku 4.5 | anthropic | 31.0 | model_id=claude-haiku-4-5-20251001；raw_score=0.310；max_score=1.0 |
| 26 | Gemini 3.1 Flash-Lite | google | 30.0 | model_id=gemini-3.1-flash-lite-preview；raw_score=0.300；max_score=1.0 |
| 27 | Grok-4.20 Beta Reasoning | xai | 28.5 | model_id=grok-4.20-beta-0309-reasoning；raw_score=0.285；max_score=1.0 |
| 28 | MiniMax M2.7 | minimax | 27.9 | model_id=minimax-m2.7；raw_score=0.279；max_score=1.0 |

---

## 七、OpenRouter 第三数据源（1 张价格目录 + 3 张 AA 指数榜 + 28 张 Design Arena 榜）

### OpenRouter 价格目录（输入价升序）

- **指标**：输入价 USD/1M tokens（**越低越好**；免费模型为 0）；排序键=本目录按输入价升序，同价按模型 id 字典序　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **⚠️ 注意**：本表有 **8/470** 行在来源榜单上**无指标/无名次**，已与有名次的行分开列出（下方第二张表不构成排名）
- **口径/说明**：OpenRouter 目录 470 个模型全部收录（含 `:free` 变体，id 原样保留）。其中免费档（prompt 与 completion 均为 0）16 个。**rank 语义（重要）**：OpenRouter 没有官方价格榜，本表的 `rank` 是**本脚本按输入价升序**（同价按 model id 字典序）编出的位次，属「声明过的排序键」，不是源方名次；价格数值本身逐字来自 `pricing.prompt`，未做任何推算。**8 个模型无固定单价**（`pricing.prompt` 为负值哨兵 `-1`，表示按路由动态计价，如 `openrouter/auto`、`openrouter/fusion`、`nvidia/switchyard` 等路由模型）：这些行 `score` 为空、排在表末尾，**不为其编造价格名次**，仅以 `extra.dynamic_pricing` 标注。无定价的模型同样排在末尾。extra 含输出价/上下文长度/模态/是否免费/知识截止。数据来自 REST `/api/v1/models`（公开免 key）。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | baidu/ernie-5.5-flash-preview:free | baidu | 0 | completion_price=0；context_length=1024000；modalities=text |
| 2 | cohere/north-mini-code:free | cohere | 0 | completion_price=0；context_length=256000；modalities=text |
| 3 | dots-studio/dots-3-note-preview:free | dots-studio | 0 | completion_price=0；context_length=512000；modalities=text+image→text |
| 4 | google/gemma-4-26b-a4b-it:free | google | 0 | completion_price=0；context_length=262144；modalities=image+text+video→text |
| 5 | google/gemma-4-31b-it:free | google | 0 | completion_price=0；context_length=262144；modalities=image+text+video→text |
| 6 | google/lyria-3-clip-preview | google | 0 | completion_price=0；context_length=1048576；modalities=text+image→text+audio |
| 7 | google/lyria-3-pro-preview | google | 0 | completion_price=0；context_length=1048576；modalities=text+image→text+audio |
| 8 | liquid/lfm-3-1.7b:free | liquid | 0 | completion_price=0；context_length=262144；modalities=text |
| 9 | nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free | nvidia | 0 | completion_price=0；context_length=256000；modalities=text+audio+image+video→text |
| 10 | nvidia/nemotron-3-ultra-550b-a55b:free | nvidia | 0 | completion_price=0；context_length=1000000；modalities=text |
| 11 | nvidia/nemotron-3.5-lightning:free | nvidia | 0 | completion_price=0；context_length=1000000；modalities=text |
| 12 | nvidia/nemotron-3.5-super-vl:free | nvidia | 0 | completion_price=0；context_length=1000000；modalities=text+image+video→text |
| 13 | openrouter/free | openrouter | 0 | completion_price=0；context_length=200000；modalities=text+image→text |
| 14 | particle-ai/particle-1:free | particle-ai | 0 | completion_price=0；context_length=1048576；modalities=text+image→text |
| 15 | recursive/flint-v1.0:free | recursive | 0 | completion_price=0；context_length=262144；modalities=text |
| 16 | thinkingmachines/inkling-2-small:free | thinkingmachines | 0 | completion_price=0；context_length=1048576；modalities=text+image→text |
| 17 | z-ai/glm-5.2 | z-ai | 0.007 | completion_price=6.8；context_length=1048576；modalities=text |
| 18 | inclusionai/ling-3.0-tiny | inclusionai | 0.015 | completion_price=0.045；context_length=262144；modalities=text |
| 19 | meta-llama/llama-3.1-8b-instruct | meta-llama | 0.02 | completion_price=0.04；context_length=131072；modalities=text |
| 20 | inclusionai/ling-3.0-flash | inclusionai | 0.021 | completion_price=0.063；context_length=262144；modalities=text |
| 21 | openai/gpt-oss-20b:batch | openai | 0.024 | completion_price=0.112；context_length=131072；modalities=text |
| 22 | nex-agi/nex-n2.5-mini | nex-agi | 0.025 | completion_price=0.1；context_length=262144；modalities=text+image→text |
| 23 | openai/gpt-5-nano:batch | openai | 0.025 | completion_price=0.2；context_length=400000；modalities=text+image+file→text |
| 24 | meta-llama/llama-3.2-1b-instruct | meta-llama | 0.027 | completion_price=0.201；context_length=60000；modalities=text |
| 25 | mistralai/mistral-nemo | mistralai | 0.029 | completion_price=0.03；context_length=131072；modalities=text |
| 26 | openai/gpt-oss-120b:batch | openai | 0.0296 | completion_price=0.136；context_length=131072；modalities=text |
| 27 | inference-net/schematron-v2-turbo | inference-net | 0.03 | completion_price=0.15；context_length=128000；modalities=text |
| 28 | openai/gpt-oss-20b | openai | 0.03 | completion_price=0.13；context_length=131072；modalities=text |
| 29 | qwen/qwen3.7-flash | qwen | 0.03 | completion_price=0.13；context_length=1000000；modalities=text+image+video→text |
| 30 | amazon/nova-micro-v1 | amazon | 0.035 | completion_price=0.14；context_length=128000；modalities=text |
| … | *（本榜共 462 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

**以下 8 行在来源榜单上无均值/无名次**（仅按来源的覆盖度等次序列出，**不构成排名**，请勿当作第 463 名之后的名次）：

| 模型 | 机构 | 分数 | 备注 |
|---|---|---|---|
| nvidia/switchyard | nvidia | — | context_length=1000000；modalities=text |
| openrouter/auto | openrouter | — | context_length=2000000；modalities=text+image+audio+file+video→text+image |
| openrouter/auto-beta | openrouter | — | context_length=2000000；modalities=text+image+audio+file+video→text+image |
| openrouter/auto-code | openrouter | — | context_length=2000000；modalities=text+image+audio+file+video→text+image |
| openrouter/bodybuilder | openrouter | — | context_length=128000；modalities=text |
| openrouter/fusion | openrouter | — | context_length=1000000；modalities=text |
| openrouter/pareto-code | openrouter | — | context_length=2000000；modalities=text |
| typesafe/jev-router | typesafe | — | context_length=1000000；modalities=audio+file+image+text+video→text |

---

### Artificial Analysis · 智能指数（经 OpenRouter 目录聚合）

- **指标**：Artificial Analysis 智能指数（越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录中带 `benchmarks.artificial_analysis.intelligence_index` 的条目 93 条，**按 base slug 去重 `:batch`/`:free` 变体后 56 个模型**（移除 37 个变体），按该指数降序取前 56 名。**rank 语义**：源方该指数只给分值、不给名次，本表 `rank` 是按该指数降序排列的位次（声明过的排序键），同分按 model id 字典序。**口径**：Artificial Analysis 是第三方独立评测，经 OpenRouter 目录聚合转发，不是 OpenRouter 自评测；与本报告其余榜单不可横向比较。extra 含其余两个 AA 指数、输出价、上下文长度、是否免费。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | anthropic/claude-fable-5.2 | anthropic | 64.6 | completion_price=40；context_length=1000000；modalities=text+image+file→text |
| 2 | google/gemini-4-carbon | google | 60.0 | completion_price=10；context_length=1048576；modalities=audio+file+image+text+video→text |
| 3 | anthropic/claude-opus-5.5 | anthropic | 59.1 | completion_price=20；context_length=1000000；modalities=text+image+file→text |
| 4 | openai/gpt-6-astra | openai | 56.9 | completion_price=50；context_length=1050000；modalities=file+image+text→text |
| 5 | openai/gpt-6.1-sol | openai | 54.6 | completion_price=10；context_length=1050000；modalities=file+image+text→text |
| 6 | anthropic/claude-sonnet-5.5 | anthropic | 54.5 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 7 | openai/gpt-6.1-terra | openai | 51.3 | completion_price=5；context_length=1050000；modalities=file+image+text→text |
| 8 | google/gemini-4-argon | google | 50.4 | completion_price=10；context_length=1048576；modalities=audio+file+image+text+video→text |
| 9 | anthropic/claude-fable-5.1 | anthropic | 50.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 10 | moonshotai/kimi-k3.1-pro | moonshotai | 46.5 | completion_price=10；context_length=1048576；modalities=text+image+video→text |
| 11 | anthropic/claude-opus-5 | anthropic | 44.2 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 12 | openai/gpt-6-sol | openai | 44.2 | completion_price=10；context_length=1050000；modalities=file+image+text→text |
| 13 | meta/muse-wonder | meta | 43.6 | completion_price=20；context_length=1048576；modalities=text+image+video+file+audio→text |
| 14 | meta/muse-spark-1.3 | meta | 36.6 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 15 | anthropic/claude-haiku-5.5 | anthropic | 36.5 | completion_price=0.5；context_length=1000000；modalities=text+image+file→text |
| 16 | x-ai/grok-4.7 | x-ai | 35.5 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 17 | tencent/hy4 | tencent | 34.6 | completion_price=1.2505；context_length=1048576；modalities=text+image→text |
| 18 | qwen/qwen3.8-max-0902 | qwen | 33.7 | completion_price=6；context_length=1000000；modalities=text+image+video→text |
| 19 | openai/gpt-5.6-terra | openai | 32.3 | completion_price=12；context_length=1050000；modalities=file+image+text→text |
| 20 | z-ai/glm-5.3 | z-ai | 31.7 | completion_price=3.6；context_length=1048576；modalities=text |
| 21 | x-ai/grok-4.6 | x-ai | 31.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 22 | google/gemini-3.8-flash | google | 30.8 | completion_price=4.125；context_length=1048576；modalities=text+image+video+file+audio→text |
| 23 | thinkingmachines/inkling-2-small | thinkingmachines | 30.6 | completion_price=1；context_length=1048576；modalities=text+image→text |
| 24 | xiaomi/mimo-v2.6-pro | xiaomi | 29.9 | completion_price=0.87；context_length=1050000；modalities=text+image+video+audio→text |
| 25 | minimax/minimax-m3.1-flash | minimax | 29.1 | completion_price=0.6；context_length=1048576；modalities=text+image+video→text |
| 26 | deepseek/deepseek-v4.1-flash-1017 | deepseek | 28.6 | completion_price=0.5；context_length=1048576；modalities=text+image→text |
| 27 | stepfun/step-5-preview | stepfun | 28.5 | completion_price=2.7；context_length=1000000；modalities=text+image+video→text |
| 28 | upstage/solar-pro4 | upstage | 28.2 | completion_price=0.6；context_length=524288；modalities=text |
| 29 | openai/gpt-6-luna | openai | 27.9 | completion_price=0.5；context_length=1050000；modalities=file+image+text→text |
| 30 | z-ai/glm-5.3-flash | z-ai | 27.8 | completion_price=0.0784；context_length=1048576；modalities=text+image+video→text |
| … | *（本榜共 56 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### Artificial Analysis · 编码指数（经 OpenRouter 目录聚合）

- **指标**：Artificial Analysis 编码指数（越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录中带 `benchmarks.artificial_analysis.coding_index` 的条目 167 条，**按 base slug 去重 `:batch`/`:free` 变体后 118 个模型**（移除 49 个变体），按该指数降序取前 118 名。**rank 语义**：源方该指数只给分值、不给名次，本表 `rank` 是按该指数降序排列的位次（声明过的排序键），同分按 model id 字典序。**口径**：Artificial Analysis 是第三方独立评测，经 OpenRouter 目录聚合转发，不是 OpenRouter 自评测；与本报告其余榜单不可横向比较。extra 含其余两个 AA 指数、输出价、上下文长度、是否免费。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | anthropic/claude-fable-5.1 | anthropic | 80.7 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 2 | openai/gpt-5.6-sol | openai | 78.3 | completion_price=22；context_length=1050000；modalities=file+image+text→text |
| 3 | anthropic/claude-opus-5 | anthropic | 78.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 4 | openai/gpt-6-astra | openai | 76.9 | completion_price=50；context_length=1050000；modalities=file+image+text→text |
| 5 | openai/gpt-5.6-terra | openai | 76.7 | completion_price=12；context_length=1050000；modalities=file+image+text→text |
| 6 | anthropic/claude-fable-5 | anthropic | 76.5 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 7 | google/gemini-3.8-flash | google | 76.3 | completion_price=4.125；context_length=1048576；modalities=text+image+video+file+audio→text |
| 8 | qwen/qwen3.8-max-0902 | qwen | 76.2 | completion_price=6；context_length=1000000；modalities=text+image+video→text |
| 9 | google/gemini-3.7-flash | google | 76.1 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 10 | x-ai/grok-4.6 | x-ai | 75.9 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 11 | meta/muse-spark-1.3 | meta | 75.8 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 12 | openai/gpt-5.5 | openai | 74.9 | completion_price=30；context_length=1050000；modalities=file+image+text→text |
| 13 | z-ai/glm-5.3 | z-ai | 74.8 | completion_price=3.6；context_length=1048576；modalities=text |
| 14 | anthropic/claude-opus-4.8 | anthropic | 74.3 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 15 | anthropic/claude-opus-4.7 | anthropic | 73.6 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 16 | x-ai/grok-4.5 | x-ai | 72.4 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 17 | meta/muse-spark-1.2 | meta | 72.2 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 18 | moonshotai/kimi-k3 | moonshotai | 72.0 | completion_price=16；context_length=1048576；modalities=text+image+video→text |
| 19 | qwen/qwen3.8-2.4t-a95b | qwen | 71.9 | completion_price=6；context_length=1048576；modalities=text |
| 20 | anthropic/claude-sonnet-5 | anthropic | 71.5 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 21 | z-ai/glm-5.3-flash | z-ai | 71.5 | completion_price=0.0784；context_length=1048576；modalities=text+image+video→text |
| 22 | openai/gpt-5.6-luna | openai | 71.4 | completion_price=1.2；context_length=1050000；modalities=file+image+text→text |
| 23 | meta/muse-spark-1.1 | meta | 71.3 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 24 | openai/gpt-5.4 | openai | 71.1 | completion_price=15；context_length=1050000；modalities=text+image+file→text |
| 25 | google/gemini-3.5-flash | google | 70.1 | completion_price=9；context_length=1048576；modalities=text+image+video+file+audio→text |
| 26 | google/gemini-3.6-flash | google | 69.2 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 27 | deepseek/deepseek-v4-flash-0731 | deepseek | 69.1 | completion_price=0.3；context_length=1048576；modalities=text |
| 28 | deepseek/deepseek-v4-pro-0813 | deepseek | 68.8 | completion_price=4.44；context_length=1048576；modalities=text |
| 29 | google/gemini-3.1-pro-preview | google | 68.8 | completion_price=12；context_length=1048576；modalities=audio+file+image+text+video→text |
| 30 | z-ai/glm-5.2 | z-ai | 68.8 | completion_price=6.8；context_length=1048576；modalities=text |
| … | *（本榜共 118 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### Artificial Analysis · Agent 指数（经 OpenRouter 目录聚合）

- **指标**：Artificial Analysis Agent 指数（越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录中带 `benchmarks.artificial_analysis.agentic_index` 的条目 137 条，**按 base slug 去重 `:batch`/`:free` 变体后 94 个模型**（移除 43 个变体），按该指数降序取前 94 名。**rank 语义**：源方该指数只给分值、不给名次，本表 `rank` 是按该指数降序排列的位次（声明过的排序键），同分按 model id 字典序。**口径**：Artificial Analysis 是第三方独立评测，经 OpenRouter 目录聚合转发，不是 OpenRouter 自评测；与本报告其余榜单不可横向比较。extra 含其余两个 AA 指数、输出价、上下文长度、是否免费。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | anthropic/claude-fable-5.1 | anthropic | 57.2 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 2 | anthropic/claude-opus-5 | anthropic | 56.5 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 3 | qwen/qwen3.8-max-0902 | qwen | 56.0 | completion_price=6；context_length=1000000；modalities=text+image+video→text |
| 4 | meta/muse-spark-1.3 | meta | 55.5 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 5 | z-ai/glm-5.3 | z-ai | 53.1 | completion_price=3.6；context_length=1048576；modalities=text |
| 6 | x-ai/grok-4.6 | x-ai | 52.5 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 7 | openai/gpt-6-astra | openai | 51.0 | completion_price=50；context_length=1050000；modalities=file+image+text→text |
| 8 | z-ai/glm-5.3-flash | z-ai | 50.9 | completion_price=0.0784；context_length=1048576；modalities=text+image+video→text |
| 9 | anthropic/claude-fable-5 | anthropic | 50.7 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 10 | qwen/qwen3.8-2.4t-a95b | qwen | 50.1 | completion_price=6；context_length=1048576；modalities=text |
| 11 | deepseek/deepseek-v4-flash-vision-exp | deepseek | 47.5 | completion_price=1.32；context_length=1048576；modalities=text+image→text |
| 12 | openai/gpt-5.6-sol | openai | 47.4 | completion_price=22；context_length=1050000；modalities=file+image+text→text |
| 13 | qwen/qwen3.8-27b | qwen | 45.8 | completion_price=1.875；context_length=1048575；modalities=text+image+video→text |
| 14 | anthropic/claude-sonnet-5 | anthropic | 43.6 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 15 | meta/muse-spark-1.2 | meta | 43.2 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 16 | openai/gpt-5.6-terra | openai | 43.2 | completion_price=12；context_length=1050000；modalities=file+image+text→text |
| 17 | openai/gpt-5.6-luna | openai | 42.1 | completion_price=1.2；context_length=1050000；modalities=file+image+text→text |
| 18 | anthropic/claude-opus-4.8 | anthropic | 41.9 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 19 | deepseek/deepseek-v4-pro-0813 | deepseek | 41.3 | completion_price=4.44；context_length=1048576；modalities=text |
| 20 | x-ai/grok-4.5 | x-ai | 41.2 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 21 | deepseek/deepseek-v4-flash-0731 | deepseek | 41.0 | completion_price=0.3；context_length=1048576；modalities=text |
| 22 | google/gemini-3.8-flash | google | 40.2 | completion_price=4.125；context_length=1048576；modalities=text+image+video+file+audio→text |
| 23 | anthropic/claude-opus-4.7 | anthropic | 38.6 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 24 | z-ai/glm-5.2 | z-ai | 38.4 | completion_price=6.8；context_length=1048576；modalities=text |
| 25 | openai/gpt-5.5 | openai | 36.4 | completion_price=30；context_length=1050000；modalities=file+image+text→text |
| 26 | google/gemini-3.7-flash | google | 35.2 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 27 | anthropic/claude-sonnet-4.6 | anthropic | 31.8 | completion_price=15；context_length=1000000；modalities=text+image+file→text |
| 28 | minimax/minimax-m3 | minimax | 29.5 | completion_price=1.2；context_length=1048576；modalities=text+image+video→text |
| 29 | moonshotai/kimi-k3 | moonshotai | 29.3 | completion_price=16；context_length=1048576；modalities=text+image+video→text |
| 30 | google/gemini-3.6-flash | google | 29.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| … | *（本榜共 94 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### Design Arena · models/website（124 个模型）

- **指标**：Design Arena Elo（第三方竞技场评分，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录聚合的 Design Arena 榜；该组合在目录共 177 条（含 `:batch`/`:free` 变体），**按 base slug 去重后 124 个模型**（移除 53 个变体），本表按源方 `rank` 升序取前 124 名（不足则全量）。**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，与本报告其余榜单不可横向比较。extra 含源方名次、win_rate 与三个 AA 指数。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | meta/muse-wonder | meta | 1378.0 | completion_price=20；context_length=1048576；modalities=text+image+video+file+audio→text |
| 2 | meta/muse-spark-1.3 | meta | 1360.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 3 | anthropic/claude-fable-5.2 | anthropic | 1352.0 | completion_price=40；context_length=1000000；modalities=text+image+file→text |
| 4 | moonshotai/kimi-k3 | moonshotai | 1335.0 | completion_price=16；context_length=1048576；modalities=text+image+video→text |
| 5 | google/gemini-4-carbon | google | 1334.0 | completion_price=10；context_length=1048576；modalities=audio+file+image+text+video→text |
| 6 | anthropic/claude-opus-5.5 | anthropic | 1325.0 | completion_price=20；context_length=1000000；modalities=text+image+file→text |
| 7 | moonshotai/kimi-k3.1-pro | moonshotai | 1321.0 | completion_price=10；context_length=1048576；modalities=text+image+video→text |
| 8 | google/gemini-4-argon | google | 1316.0 | completion_price=10；context_length=1048576；modalities=audio+file+image+text+video→text |
| 9 | openai/gpt-6.1-sol | openai | 1315.0 | completion_price=10；context_length=1050000；modalities=file+image+text→text |
| 10 | xiaomi/mimo-v2.6-pro | xiaomi | 1310.0 | completion_price=0.87；context_length=1050000；modalities=text+image+video+audio→text |
| 11 | anthropic/claude-sonnet-5.5 | anthropic | 1309.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 12 | meta/muse-spark-1.2 | meta | 1309.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 13 | meta/muse-spark-open | meta | 1306.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file+audio→text |
| 14 | anthropic/claude-fable-5.1 | anthropic | 1304.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 15 | anthropic/claude-opus-5 | anthropic | 1303.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 16 | google/gemini-3.7-flash | google | 1295.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 17 | deepseek/deepseek-v4.1-flash-1017 | deepseek | 1294.0 | completion_price=0.5；context_length=1048576；modalities=text+image→text |
| 18 | google/gemini-3.6-flash | google | 1292.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 19 | google/gemini-3.8-flash | google | 1291.0 | completion_price=4.125；context_length=1048576；modalities=text+image+video+file+audio→text |
| 20 | z-ai/glm-5.1 | z-ai | 1290.0 | completion_price=4.4；context_length=204800；modalities=text |
| 21 | anthropic/claude-fable-5 | anthropic | 1287.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 22 | anthropic/claude-opus-4.6 | anthropic | 1282.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 23 | z-ai/glm-5.3 | z-ai | 1279.0 | completion_price=3.6；context_length=1048576；modalities=text |
| 24 | z-ai/glm-5.2 | z-ai | 1277.0 | completion_price=6.8；context_length=1048576；modalities=text |
| 25 | anthropic/claude-sonnet-4.6 | anthropic | 1276.0 | completion_price=15；context_length=1000000；modalities=text+image+file→text |
| 26 | x-ai/grok-4.6 | x-ai | 1276.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 27 | x-ai/grok-4.5 | x-ai | 1273.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 28 | anthropic/claude-sonnet-5 | anthropic | 1268.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 29 | qwen/qwen3.7-max | qwen | 1267.0 | completion_price=4.425；context_length=1000000；modalities=text |
| 30 | meta/muse-spark-1.1 | meta | 1263.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| … | *（本榜共 124 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### Design Arena · models/gamedev（119 个模型）

- **指标**：Design Arena Elo（第三方竞技场评分，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录聚合的 Design Arena 榜；该组合在目录共 172 条（含 `:batch`/`:free` 变体），**按 base slug 去重后 119 个模型**（移除 53 个变体），本表按源方 `rank` 升序取前 119 名（不足则全量）。**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，与本报告其余榜单不可横向比较。extra 含源方名次、win_rate 与三个 AA 指数。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | anthropic/claude-opus-5.5 | anthropic | 1427.0 | completion_price=20；context_length=1000000；modalities=text+image+file→text |
| 2 | meta/muse-wonder | meta | 1414.0 | completion_price=20；context_length=1048576；modalities=text+image+video+file+audio→text |
| 3 | openai/gpt-6.1-sol | openai | 1407.0 | completion_price=10；context_length=1050000；modalities=file+image+text→text |
| 4 | moonshotai/kimi-k3.1-pro | moonshotai | 1404.0 | completion_price=10；context_length=1048576；modalities=text+image+video→text |
| 5 | anthropic/claude-fable-5.2 | anthropic | 1400.0 | completion_price=40；context_length=1000000；modalities=text+image+file→text |
| 6 | anthropic/claude-sonnet-5.5 | anthropic | 1388.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 7 | anthropic/claude-fable-5.1 | anthropic | 1364.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 8 | google/gemini-4-argon | google | 1361.0 | completion_price=10；context_length=1048576；modalities=audio+file+image+text+video→text |
| 9 | google/gemini-4-hydrogen | google | 1357.0 | completion_price=7.5；context_length=1048576；modalities=audio+file+image+text+video→text |
| 10 | moonshotai/kimi-k3 | moonshotai | 1353.0 | completion_price=16；context_length=1048576；modalities=text+image+video→text |
| 11 | meta/muse-spark-1.3 | meta | 1345.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 12 | anthropic/claude-opus-5 | anthropic | 1330.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 13 | anthropic/claude-fable-5 | anthropic | 1325.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 14 | google/gemini-4-carbon | google | 1319.0 | completion_price=10；context_length=1048576；modalities=audio+file+image+text+video→text |
| 15 | anthropic/claude-haiku-5.5 | anthropic | 1314.0 | completion_price=0.5；context_length=1000000；modalities=text+image+file→text |
| 16 | google/gemini-3.7-flash | google | 1312.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 17 | xiaomi/mimo-v2.6-pro | xiaomi | 1312.0 | completion_price=0.87；context_length=1050000；modalities=text+image+video+audio→text |
| 18 | x-ai/grok-4.7 | x-ai | 1306.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 19 | google/gemini-3.8-flash | google | 1296.0 | completion_price=4.125；context_length=1048576；modalities=text+image+video+file+audio→text |
| 20 | meta/muse-spark-1.2 | meta | 1293.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 21 | z-ai/glm-5.3 | z-ai | 1289.0 | completion_price=3.6；context_length=1048576；modalities=text |
| 22 | openai/gpt-5.5 | openai | 1282.0 | completion_price=30；context_length=1050000；modalities=file+image+text→text |
| 23 | x-ai/grok-4.6 | x-ai | 1281.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 24 | anthropic/claude-sonnet-5 | anthropic | 1271.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 25 | tencent/hy4 | tencent | 1269.0 | completion_price=1.2505；context_length=1048576；modalities=text+image→text |
| 26 | anthropic/claude-opus-4.6 | anthropic | 1267.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 27 | z-ai/glm-5.3-flash | z-ai | 1267.0 | completion_price=0.0784；context_length=1048576；modalities=text+image+video→text |
| 28 | xiaomi/mimo-v2.5-pro | xiaomi | 1264.0 | completion_price=0.87；context_length=1024000；modalities=text |
| 29 | meta/muse-spark-open | meta | 1263.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file+audio→text |
| 30 | meta/muse-spark-1.1 | meta | 1257.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| … | *（本榜共 119 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### Design Arena · models/codecategories（119 个模型）

- **指标**：Design Arena Elo（第三方竞技场评分，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录聚合的 Design Arena 榜；该组合在目录共 171 条（含 `:batch`/`:free` 变体），**按 base slug 去重后 119 个模型**（移除 52 个变体），本表按源方 `rank` 升序取前 119 名（不足则全量）。**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，与本报告其余榜单不可横向比较。extra 含源方名次、win_rate 与三个 AA 指数。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | meta/muse-wonder | meta | 1392.0 | completion_price=20；context_length=1048576；modalities=text+image+video+file+audio→text |
| 2 | anthropic/claude-opus-5.5 | anthropic | 1384.0 | completion_price=20；context_length=1000000；modalities=text+image+file→text |
| 3 | anthropic/claude-fable-5.2 | anthropic | 1374.0 | completion_price=40；context_length=1000000；modalities=text+image+file→text |
| 4 | openai/gpt-6.1-sol | openai | 1360.0 | completion_price=10；context_length=1050000；modalities=file+image+text→text |
| 5 | google/gemini-4-carbon | google | 1354.0 | completion_price=10；context_length=1048576；modalities=audio+file+image+text+video→text |
| 6 | meta/muse-spark-1.3 | meta | 1353.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 7 | moonshotai/kimi-k3 | moonshotai | 1351.0 | completion_price=16；context_length=1048576；modalities=text+image+video→text |
| 8 | moonshotai/kimi-k3.1-pro | moonshotai | 1350.0 | completion_price=10；context_length=1048576；modalities=text+image+video→text |
| 9 | anthropic/claude-sonnet-5.5 | anthropic | 1345.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 10 | anthropic/claude-fable-5.1 | anthropic | 1330.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 11 | google/gemini-4-argon | google | 1326.0 | completion_price=10；context_length=1048576；modalities=audio+file+image+text+video→text |
| 12 | anthropic/claude-opus-5 | anthropic | 1316.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 13 | xiaomi/mimo-v2.6-pro | xiaomi | 1315.0 | completion_price=0.87；context_length=1050000；modalities=text+image+video+audio→text |
| 14 | meta/muse-spark-1.2 | meta | 1306.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 15 | meta/muse-spark-open | meta | 1301.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file+audio→text |
| 16 | anthropic/claude-fable-5 | anthropic | 1300.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 17 | google/gemini-3.7-flash | google | 1298.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 18 | google/gemini-3.8-flash | google | 1292.0 | completion_price=4.125；context_length=1048576；modalities=text+image+video+file+audio→text |
| 19 | deepseek/deepseek-v4.1-flash-1017 | deepseek | 1286.0 | completion_price=0.5；context_length=1048576；modalities=text+image→text |
| 20 | z-ai/glm-5.3 | z-ai | 1284.0 | completion_price=3.6；context_length=1048576；modalities=text |
| 21 | google/gemini-3.6-flash | google | 1279.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 22 | x-ai/grok-4.6 | x-ai | 1279.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 23 | anthropic/claude-opus-4.6 | anthropic | 1278.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 24 | anthropic/claude-haiku-5.5 | anthropic | 1276.0 | completion_price=0.5；context_length=1000000；modalities=text+image+file→text |
| 25 | z-ai/glm-5.2 | z-ai | 1276.0 | completion_price=6.8；context_length=1048576；modalities=text |
| 26 | anthropic/claude-sonnet-5 | anthropic | 1267.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 27 | z-ai/glm-5.3-flash | z-ai | 1267.0 | completion_price=0.0784；context_length=1048576；modalities=text+image+video→text |
| 28 | meta/muse-spark-1.1 | meta | 1266.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 29 | anthropic/claude-sonnet-4.6 | anthropic | 1265.0 | completion_price=15；context_length=1000000；modalities=text+image+file→text |
| 30 | x-ai/grok-4.7 | x-ai | 1265.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| … | *（本榜共 119 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### Design Arena · models/uicomponent（115 个模型）

- **指标**：Design Arena Elo（第三方竞技场评分，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录聚合的 Design Arena 榜；该组合在目录共 166 条（含 `:batch`/`:free` 变体），**按 base slug 去重后 115 个模型**（移除 51 个变体），本表按源方 `rank` 升序取前 115 名（不足则全量）。**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，与本报告其余榜单不可横向比较。extra 含源方名次、win_rate 与三个 AA 指数。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | moonshotai/kimi-k3.1-pro | moonshotai | 1391.0 | completion_price=10；context_length=1048576；modalities=text+image+video→text |
| 2 | anthropic/claude-sonnet-5.5 | anthropic | 1388.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 3 | anthropic/claude-opus-5.5 | anthropic | 1379.0 | completion_price=20；context_length=1000000；modalities=text+image+file→text |
| 4 | meta/muse-wonder | meta | 1366.0 | completion_price=20；context_length=1048576；modalities=text+image+video+file+audio→text |
| 5 | anthropic/claude-fable-5.2 | anthropic | 1358.0 | completion_price=40；context_length=1000000；modalities=text+image+file→text |
| 6 | openai/gpt-6.1-sol | openai | 1358.0 | completion_price=10；context_length=1050000；modalities=file+image+text→text |
| 7 | meta/muse-spark-1.3 | meta | 1354.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 8 | google/gemini-4-carbon | google | 1346.0 | completion_price=10；context_length=1048576；modalities=audio+file+image+text+video→text |
| 9 | anthropic/claude-opus-5 | anthropic | 1341.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 10 | moonshotai/kimi-k3 | moonshotai | 1341.0 | completion_price=16；context_length=1048576；modalities=text+image+video→text |
| 11 | google/gemini-4-argon | google | 1335.0 | completion_price=10；context_length=1048576；modalities=audio+file+image+text+video→text |
| 12 | xiaomi/mimo-v2.6-pro | xiaomi | 1334.0 | completion_price=0.87；context_length=1050000；modalities=text+image+video+audio→text |
| 13 | anthropic/claude-fable-5.1 | anthropic | 1333.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 14 | meta/muse-spark-open | meta | 1314.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file+audio→text |
| 15 | anthropic/claude-fable-5 | anthropic | 1311.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 16 | google/gemini-3.8-flash | google | 1306.0 | completion_price=4.125；context_length=1048576；modalities=text+image+video+file+audio→text |
| 17 | meta/muse-spark-1.2 | meta | 1300.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 18 | z-ai/glm-5.3-flash | z-ai | 1298.0 | completion_price=0.0784；context_length=1048576；modalities=text+image+video→text |
| 19 | z-ai/glm-5.1 | z-ai | 1292.0 | completion_price=4.4；context_length=204800；modalities=text |
| 20 | google/gemini-3.6-flash | google | 1291.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 21 | google/gemini-3.7-flash | google | 1288.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 22 | z-ai/glm-5.2 | z-ai | 1287.0 | completion_price=6.8；context_length=1048576；modalities=text |
| 23 | deepseek/deepseek-v4.1-flash-1017 | deepseek | 1286.0 | completion_price=0.5；context_length=1048576；modalities=text+image→text |
| 24 | z-ai/glm-5.3 | z-ai | 1284.0 | completion_price=3.6；context_length=1048576；modalities=text |
| 25 | x-ai/grok-4.6 | x-ai | 1284.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 26 | meta/muse-spark-1.1 | meta | 1281.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 27 | mistralai/mistral-large-4-0 | mistralai | 1279.0 | completion_price=2.1；context_length=1048576；modalities=text+image→text |
| 28 | anthropic/claude-haiku-5.5 | anthropic | 1275.0 | completion_price=0.5；context_length=1000000；modalities=text+image+file→text |
| 29 | anthropic/claude-opus-4.6 | anthropic | 1275.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 30 | x-ai/grok-4.7 | x-ai | 1274.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| … | *（本榜共 115 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### Design Arena · models/3d（111 个模型）

- **指标**：Design Arena Elo（第三方竞技场评分，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录聚合的 Design Arena 榜；该组合在目录共 162 条（含 `:batch`/`:free` 变体），**按 base slug 去重后 111 个模型**（移除 51 个变体），本表按源方 `rank` 升序取前 111 名（不足则全量）。**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，与本报告其余榜单不可横向比较。extra 含源方名次、win_rate 与三个 AA 指数。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | anthropic/claude-fable-5.2 | anthropic | 1510.0 | completion_price=40；context_length=1000000；modalities=text+image+file→text |
| 2 | anthropic/claude-opus-5.5 | anthropic | 1459.0 | completion_price=20；context_length=1000000；modalities=text+image+file→text |
| 3 | moonshotai/kimi-k3.1-pro | moonshotai | 1440.0 | completion_price=10；context_length=1048576；modalities=text+image+video→text |
| 4 | meta/muse-wonder | meta | 1430.0 | completion_price=20；context_length=1048576；modalities=text+image+video+file+audio→text |
| 5 | google/gemini-4-carbon | google | 1429.0 | completion_price=10；context_length=1048576；modalities=audio+file+image+text+video→text |
| 6 | openai/gpt-6.1-sol | openai | 1425.0 | completion_price=10；context_length=1050000；modalities=file+image+text→text |
| 7 | anthropic/claude-sonnet-5.5 | anthropic | 1397.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 8 | anthropic/claude-fable-5.1 | anthropic | 1386.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 9 | meta/muse-spark-1.3 | meta | 1379.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 10 | moonshotai/kimi-k3 | moonshotai | 1363.0 | completion_price=16；context_length=1048576；modalities=text+image+video→text |
| 11 | google/gemini-4-argon | google | 1352.0 | completion_price=10；context_length=1048576；modalities=audio+file+image+text+video→text |
| 12 | deepseek/deepseek-v4.1-flash-1017 | deepseek | 1341.0 | completion_price=0.5；context_length=1048576；modalities=text+image→text |
| 13 | z-ai/glm-5.1 | z-ai | 1336.0 | completion_price=4.4；context_length=204800；modalities=text |
| 14 | anthropic/claude-haiku-5.5 | anthropic | 1321.0 | completion_price=0.5；context_length=1000000；modalities=text+image+file→text |
| 15 | anthropic/claude-opus-5 | anthropic | 1320.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 16 | xiaomi/mimo-v2.6-pro | xiaomi | 1319.0 | completion_price=0.87；context_length=1050000；modalities=text+image+video+audio→text |
| 17 | anthropic/claude-fable-5 | anthropic | 1295.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 18 | z-ai/glm-5.3 | z-ai | 1294.0 | completion_price=3.6；context_length=1048576；modalities=text |
| 19 | z-ai/glm-5.3-flash | z-ai | 1292.0 | completion_price=0.0784；context_length=1048576；modalities=text+image+video→text |
| 20 | google/gemini-3.7-flash | google | 1287.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 21 | meta/muse-spark-1.2 | meta | 1282.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 22 | google/gemini-3.8-flash | google | 1274.0 | completion_price=4.125；context_length=1048576；modalities=text+image+video+file+audio→text |
| 23 | z-ai/glm-5.2 | z-ai | 1265.0 | completion_price=6.8；context_length=1048576；modalities=text |
| 24 | meta/muse-spark-open | meta | 1255.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file+audio→text |
| 25 | x-ai/grok-4.7 | x-ai | 1254.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 26 | x-ai/grok-4.6 | x-ai | 1253.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 27 | tencent/hy4 | tencent | 1253.0 | completion_price=1.2505；context_length=1048576；modalities=text+image→text |
| 28 | anthropic/claude-opus-4.6 | anthropic | 1252.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 29 | google/gemini-3.6-flash | google | 1248.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 30 | moonshotai/kimi-k2.6 | moonshotai | 1246.0 | completion_price=3.41；context_length=262144；modalities=text+image→text |
| … | *（本榜共 111 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### Design Arena · models/dataviz（110 个模型）

- **指标**：Design Arena Elo（第三方竞技场评分，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录聚合的 Design Arena 榜；该组合在目录共 159 条（含 `:batch`/`:free` 变体），**按 base slug 去重后 110 个模型**（移除 49 个变体），本表按源方 `rank` 升序取前 110 名（不足则全量）。**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，与本报告其余榜单不可横向比较。extra 含源方名次、win_rate 与三个 AA 指数。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | anthropic/claude-opus-5.5 | anthropic | 1387.0 | completion_price=20；context_length=1000000；modalities=text+image+file→text |
| 2 | z-ai/glm-5.1 | z-ai | 1366.0 | completion_price=4.4；context_length=204800；modalities=text |
| 3 | anthropic/claude-sonnet-5.5 | anthropic | 1360.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 4 | moonshotai/kimi-k3 | moonshotai | 1352.0 | completion_price=16；context_length=1048576；modalities=text+image+video→text |
| 5 | anthropic/claude-fable-5.1 | anthropic | 1346.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 6 | meta/muse-spark-1.3 | meta | 1343.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 7 | xiaomi/mimo-v2.6-pro | xiaomi | 1337.0 | completion_price=0.87；context_length=1050000；modalities=text+image+video+audio→text |
| 8 | meta/muse-spark-1.2 | meta | 1330.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 9 | anthropic/claude-opus-5 | anthropic | 1328.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 10 | google/gemini-4-argon | google | 1325.0 | completion_price=10；context_length=1048576；modalities=audio+file+image+text+video→text |
| 11 | google/gemini-3.7-flash | google | 1310.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 12 | anthropic/claude-fable-5 | anthropic | 1304.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 13 | moonshotai/kimi-k3.1-pro | moonshotai | 1298.0 | completion_price=10；context_length=1048576；modalities=text+image+video→text |
| 14 | meta/muse-wonder | meta | 1291.0 | completion_price=20；context_length=1048576；modalities=text+image+video+file+audio→text |
| 15 | google/gemini-3.6-flash | google | 1289.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 16 | z-ai/glm-5.2 | z-ai | 1283.0 | completion_price=6.8；context_length=1048576；modalities=text |
| 17 | x-ai/grok-4.6 | x-ai | 1283.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 18 | anthropic/claude-haiku-5.5 | anthropic | 1279.0 | completion_price=0.5；context_length=1000000；modalities=text+image+file→text |
| 19 | anthropic/claude-opus-4.6 | anthropic | 1278.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 20 | google/gemini-3.8-flash | google | 1277.0 | completion_price=4.125；context_length=1048576；modalities=text+image+video+file+audio→text |
| 21 | qwen/qwen3.7-plus | qwen | 1277.0 | completion_price=1.28；context_length=1000000；modalities=text+image→text |
| 22 | anthropic/claude-sonnet-4.6 | anthropic | 1276.0 | completion_price=15；context_length=1000000；modalities=text+image+file→text |
| 23 | qwen/qwen3.7-max | qwen | 1275.0 | completion_price=4.425；context_length=1000000；modalities=text |
| 24 | mistralai/mistral-large-4-0 | mistralai | 1274.0 | completion_price=2.1；context_length=1048576；modalities=text+image→text |
| 25 | openai/gpt-6.1-sol | openai | 1273.0 | completion_price=10；context_length=1050000；modalities=file+image+text→text |
| 26 | x-ai/grok-4.5 | x-ai | 1265.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 27 | meta/muse-spark-1.1 | meta | 1264.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 28 | z-ai/glm-5-turbo | z-ai | 1261.0 | completion_price=4；context_length=202752；modalities=text |
| 29 | openai/gpt-5.5 | openai | 1261.0 | completion_price=30；context_length=1050000；modalities=file+image+text→text |
| 30 | deepseek/deepseek-v4.1-flash-1017 | deepseek | 1260.0 | completion_price=0.5；context_length=1048576；modalities=text+image→text |
| … | *（本榜共 110 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### Design Arena · models/svg（81 个模型）

- **指标**：Design Arena Elo（第三方竞技场评分，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录聚合的 Design Arena 榜；该组合在目录共 119 条（含 `:batch`/`:free` 变体），**按 base slug 去重后 81 个模型**（移除 38 个变体），本表按源方 `rank` 升序取前 81 名（不足则全量）。**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，与本报告其余榜单不可横向比较。extra 含源方名次、win_rate 与三个 AA 指数。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | google/gemini-4-argon | google | 1340.0 | completion_price=10；context_length=1048576；modalities=audio+file+image+text+video→text |
| 2 | moonshotai/kimi-k3.1-pro | moonshotai | 1330.0 | completion_price=10；context_length=1048576；modalities=text+image+video→text |
| 3 | anthropic/claude-opus-5.5 | anthropic | 1322.0 | completion_price=20；context_length=1000000；modalities=text+image+file→text |
| 4 | meta/muse-spark-1.3 | meta | 1316.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 5 | anthropic/claude-opus-5 | anthropic | 1307.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 6 | anthropic/claude-sonnet-5.5 | anthropic | 1299.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 7 | moonshotai/kimi-k3 | moonshotai | 1299.0 | completion_price=16；context_length=1048576；modalities=text+image+video→text |
| 8 | anthropic/claude-fable-5 | anthropic | 1294.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 9 | anthropic/claude-fable-5.1 | anthropic | 1294.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 10 | xiaomi/mimo-v2.6-pro | xiaomi | 1293.0 | completion_price=0.87；context_length=1050000；modalities=text+image+video+audio→text |
| 11 | google/gemini-3.8-flash | google | 1292.0 | completion_price=4.125；context_length=1048576；modalities=text+image+video+file+audio→text |
| 12 | google/gemini-3.7-flash | google | 1280.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 13 | google/gemini-3.1-pro-preview | google | 1276.0 | completion_price=12；context_length=1048576；modalities=audio+file+image+text+video→text |
| 14 | meta/muse-spark-1.2 | meta | 1274.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 15 | z-ai/glm-5.3-flash | z-ai | 1273.0 | completion_price=0.0784；context_length=1048576；modalities=text+image+video→text |
| 16 | x-ai/grok-4.7 | x-ai | 1270.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 17 | z-ai/glm-5.3 | z-ai | 1248.0 | completion_price=3.6；context_length=1048576；modalities=text |
| 18 | google/gemini-3.5-flash | google | 1247.0 | completion_price=9；context_length=1048576；modalities=text+image+video+file+audio→text |
| 19 | deepseek/deepseek-v4.1-flash-1017 | deepseek | 1244.0 | completion_price=0.5；context_length=1048576；modalities=text+image→text |
| 20 | openai/gpt-5.5 | openai | 1227.0 | completion_price=30；context_length=1050000；modalities=file+image+text→text |
| 21 | meta/muse-spark-1.1 | meta | 1225.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 22 | mistralai/mistral-large-4-0 | mistralai | 1224.0 | completion_price=2.1；context_length=1048576；modalities=text+image→text |
| 23 | x-ai/grok-4.6 | x-ai | 1221.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 24 | anthropic/claude-opus-4.6 | anthropic | 1219.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 25 | z-ai/glm-5.1 | z-ai | 1209.0 | completion_price=4.4；context_length=204800；modalities=text |
| 26 | qwen/qwen3.7-max | qwen | 1207.0 | completion_price=4.425；context_length=1000000；modalities=text |
| 27 | qwen/qwen3.7-plus | qwen | 1202.0 | completion_price=1.28；context_length=1000000；modalities=text+image→text |
| 28 | x-ai/grok-4.5 | x-ai | 1202.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 29 | z-ai/glm-5.2 | z-ai | 1197.0 | completion_price=6.8；context_length=1048576；modalities=text |
| 30 | z-ai/glm-5-turbo | z-ai | 1196.0 | completion_price=4；context_length=202752；modalities=text |
| … | *（本榜共 81 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### Design Arena · models/asciiart（65 个模型）

- **指标**：Design Arena Elo（第三方竞技场评分，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录聚合的 Design Arena 榜；该组合在目录共 100 条（含 `:batch`/`:free` 变体），**按 base slug 去重后 65 个模型**（移除 35 个变体），本表按源方 `rank` 升序取前 65 名（不足则全量）。**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，与本报告其余榜单不可横向比较。extra 含源方名次、win_rate 与三个 AA 指数。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | anthropic/claude-opus-5.5 | anthropic | 1354.0 | completion_price=20；context_length=1000000；modalities=text+image+file→text |
| 2 | anthropic/claude-opus-5 | anthropic | 1353.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 3 | meta/muse-spark-1.3 | meta | 1334.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 4 | anthropic/claude-fable-5 | anthropic | 1321.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 5 | anthropic/claude-fable-5.1 | anthropic | 1318.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 6 | moonshotai/kimi-k3.1-pro | moonshotai | 1301.0 | completion_price=10；context_length=1048576；modalities=text+image+video→text |
| 7 | meta/muse-spark-1.2 | meta | 1277.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 8 | google/gemini-3.6-flash | google | 1276.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 9 | anthropic/claude-opus-4.8 | anthropic | 1271.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 10 | google/gemini-3.8-flash | google | 1271.0 | completion_price=4.125；context_length=1048576；modalities=text+image+video+file+audio→text |
| 11 | z-ai/glm-5.3-flash | z-ai | 1270.0 | completion_price=0.0784；context_length=1048576；modalities=text+image+video→text |
| 12 | google/gemini-3.7-flash | google | 1267.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 13 | x-ai/grok-4.6 | x-ai | 1267.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 14 | google/gemini-3.1-pro-preview | google | 1265.0 | completion_price=12；context_length=1048576；modalities=audio+file+image+text+video→text |
| 15 | meta/muse-spark-1.1 | meta | 1256.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 16 | anthropic/claude-opus-4.6 | anthropic | 1250.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 17 | x-ai/grok-4.5 | x-ai | 1249.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 18 | google/gemini-3.5-flash | google | 1248.0 | completion_price=9；context_length=1048576；modalities=text+image+video+file+audio→text |
| 19 | openai/gpt-5.5 | openai | 1247.0 | completion_price=30；context_length=1050000；modalities=file+image+text→text |
| 20 | deepseek/deepseek-v4.1-flash-1017 | deepseek | 1232.0 | completion_price=0.5；context_length=1048576；modalities=text+image→text |
| 21 | anthropic/claude-sonnet-4.6 | anthropic | 1230.0 | completion_price=15；context_length=1000000；modalities=text+image+file→text |
| 22 | anthropic/claude-haiku-5.5 | anthropic | 1215.0 | completion_price=0.5；context_length=1000000；modalities=text+image+file→text |
| 23 | z-ai/glm-5.3 | z-ai | 1210.0 | completion_price=3.6；context_length=1048576；modalities=text |
| 24 | mistralai/mistral-large-4-0 | mistralai | 1204.0 | completion_price=2.1；context_length=1048576；modalities=text+image→text |
| 25 | qwen/qwen3.7-max | qwen | 1204.0 | completion_price=4.425；context_length=1000000；modalities=text |
| 26 | anthropic/claude-sonnet-4.5 | anthropic | 1200.0 | completion_price=15；context_length=1000000；modalities=text+image+file→text |
| 27 | anthropic/claude-sonnet-5 | anthropic | 1200.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 28 | openai/gpt-5.4 | openai | 1194.0 | completion_price=15；context_length=1050000；modalities=text+image+file→text |
| 29 | z-ai/glm-5.2 | z-ai | 1186.0 | completion_price=6.8；context_length=1048576；modalities=text |
| 30 | anthropic/claude-opus-4.5 | anthropic | 1185.0 | completion_price=25；context_length=200000；modalities=file+image+text→text |
| … | *（本榜共 65 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### Design Arena · agents/mobileapps（48 个模型）

- **指标**：Design Arena Elo（第三方竞技场评分，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录聚合的 Design Arena 榜；该组合在目录共 79 条（含 `:batch`/`:free` 变体），**按 base slug 去重后 48 个模型**（移除 31 个变体），本表按源方 `rank` 升序取前 48 名（不足则全量）。**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，与本报告其余榜单不可横向比较。extra 含源方名次、win_rate 与三个 AA 指数。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | anthropic/claude-opus-5 | anthropic | 1348.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 2 | anthropic/claude-fable-5.2 | anthropic | 1322.0 | completion_price=40；context_length=1000000；modalities=text+image+file→text |
| 3 | google/gemini-4-carbon | google | 1301.0 | completion_price=10；context_length=1048576；modalities=audio+file+image+text+video→text |
| 4 | anthropic/claude-opus-5.5 | anthropic | 1296.0 | completion_price=20；context_length=1000000；modalities=text+image+file→text |
| 5 | moonshotai/kimi-k3.1-pro | moonshotai | 1272.0 | completion_price=10；context_length=1048576；modalities=text+image+video→text |
| 6 | anthropic/claude-sonnet-5.5 | anthropic | 1261.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 7 | anthropic/claude-fable-5 | anthropic | 1256.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 8 | moonshotai/kimi-k3 | moonshotai | 1256.0 | completion_price=16；context_length=1048576；modalities=text+image+video→text |
| 9 | anthropic/claude-fable-5.1 | anthropic | 1255.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 10 | x-ai/grok-4.7 | x-ai | 1249.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 11 | openai/gpt-6.1-sol | openai | 1231.0 | completion_price=10；context_length=1050000；modalities=file+image+text→text |
| 12 | google/gemini-3.7-flash | google | 1227.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 13 | google/gemini-3.8-flash | google | 1227.0 | completion_price=4.125；context_length=1048576；modalities=text+image+video+file+audio→text |
| 14 | x-ai/grok-4.6 | x-ai | 1225.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 15 | meta/muse-spark-1.3 | meta | 1213.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 16 | anthropic/claude-opus-4.8 | anthropic | 1209.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 17 | x-ai/grok-4.5 | x-ai | 1207.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 18 | anthropic/claude-sonnet-4.6 | anthropic | 1205.0 | completion_price=15；context_length=1000000；modalities=text+image+file→text |
| 19 | anthropic/claude-sonnet-5 | anthropic | 1203.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 20 | anthropic/claude-opus-4.6 | anthropic | 1200.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 21 | google/gemini-3.6-flash | google | 1191.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 22 | openai/gpt-5.1-codex | openai | 1191.0 | completion_price=10；context_length=400000；modalities=text+image→text |
| 23 | z-ai/glm-5.3 | z-ai | 1185.0 | completion_price=3.6；context_length=1048576；modalities=text |
| 24 | anthropic/claude-opus-4.5 | anthropic | 1182.0 | completion_price=25；context_length=200000；modalities=file+image+text→text |
| 25 | meta/muse-spark-1.2 | meta | 1174.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 26 | meta/muse-spark-1.1 | meta | 1171.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 27 | google/gemini-3.5-flash | google | 1170.0 | completion_price=9；context_length=1048576；modalities=text+image+video+file+audio→text |
| 28 | minimax/minimax-m3 | minimax | 1170.0 | completion_price=1.2；context_length=1048576；modalities=text+image+video→text |
| 29 | z-ai/glm-5.2 | z-ai | 1155.0 | completion_price=6.8；context_length=1048576；modalities=text |
| 30 | z-ai/glm-5.1 | z-ai | 1153.0 | completion_price=4.4；context_length=204800；modalities=text |
| … | *（本榜共 48 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### Design Arena · agents/webapps（46 个模型）

- **指标**：Design Arena Elo（第三方竞技场评分，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录聚合的 Design Arena 榜；该组合在目录共 74 条（含 `:batch`/`:free` 变体），**按 base slug 去重后 46 个模型**（移除 28 个变体），本表按源方 `rank` 升序取前 46 名（不足则全量）。**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，与本报告其余榜单不可横向比较。extra 含源方名次、win_rate 与三个 AA 指数。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | anthropic/claude-opus-5.5 | anthropic | 1317.0 | completion_price=20；context_length=1000000；modalities=text+image+file→text |
| 2 | anthropic/claude-fable-5.1 | anthropic | 1312.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 3 | moonshotai/kimi-k3.1-pro | moonshotai | 1303.0 | completion_price=10；context_length=1048576；modalities=text+image+video→text |
| 4 | anthropic/claude-sonnet-5.5 | anthropic | 1280.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 5 | meta/muse-spark-1.3 | meta | 1278.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 6 | moonshotai/kimi-k3 | moonshotai | 1276.0 | completion_price=16；context_length=1048576；modalities=text+image+video→text |
| 7 | z-ai/glm-5.3 | z-ai | 1270.0 | completion_price=3.6；context_length=1048576；modalities=text |
| 8 | xiaomi/mimo-v2.6-pro | xiaomi | 1269.0 | completion_price=0.87；context_length=1050000；modalities=text+image+video+audio→text |
| 9 | moonshotai/kimi-k2.6 | moonshotai | 1268.0 | completion_price=3.41；context_length=262144；modalities=text+image→text |
| 10 | openai/gpt-6.1-sol | openai | 1265.0 | completion_price=10；context_length=1050000；modalities=file+image+text→text |
| 11 | anthropic/claude-opus-5 | anthropic | 1249.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 12 | anthropic/claude-fable-5 | anthropic | 1239.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 13 | x-ai/grok-4.6 | x-ai | 1227.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 14 | anthropic/claude-sonnet-5 | anthropic | 1219.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 15 | google/gemini-3.8-flash | google | 1215.0 | completion_price=4.125；context_length=1048576；modalities=text+image+video+file+audio→text |
| 16 | anthropic/claude-opus-4.8 | anthropic | 1212.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 17 | google/gemini-3.7-flash | google | 1202.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 18 | z-ai/glm-5.2 | z-ai | 1200.0 | completion_price=6.8；context_length=1048576；modalities=text |
| 19 | meta/muse-spark-1.2 | meta | 1200.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 20 | x-ai/grok-4.5 | x-ai | 1195.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 21 | minimax/minimax-m3 | minimax | 1187.0 | completion_price=1.2；context_length=1048576；modalities=text+image+video→text |
| 22 | qwen/qwen3.7-max | qwen | 1186.0 | completion_price=4.425；context_length=1000000；modalities=text |
| 23 | meta/muse-spark-1.1 | meta | 1185.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 24 | anthropic/claude-opus-4.6 | anthropic | 1183.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 25 | google/gemini-3.5-flash | google | 1178.0 | completion_price=9；context_length=1048576；modalities=text+image+video+file+audio→text |
| 26 | google/gemini-3.6-flash | google | 1174.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 27 | thinkingmachines/inkling | thinkingmachines | 1173.0 | completion_price=4.05；context_length=524288；modalities=text+image+audio→text |
| 28 | anthropic/claude-sonnet-4.6 | anthropic | 1168.0 | completion_price=15；context_length=1000000；modalities=text+image+file→text |
| 29 | z-ai/glm-5.1 | z-ai | 1154.0 | completion_price=4.4；context_length=204800；modalities=text |
| 30 | moonshotai/kimi-k2.7-code | moonshotai | 1154.0 | completion_price=3.5；context_length=262144；modalities=text+image→text |
| … | *（本榜共 46 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### Design Arena · agents/fullstack（44 个模型）

- **指标**：Design Arena Elo（第三方竞技场评分，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录聚合的 Design Arena 榜；该组合在目录共 70 条（含 `:batch`/`:free` 变体），**按 base slug 去重后 44 个模型**（移除 26 个变体），本表按源方 `rank` 升序取前 44 名（不足则全量）。**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，与本报告其余榜单不可横向比较。extra 含源方名次、win_rate 与三个 AA 指数。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | anthropic/claude-fable-5.2 | anthropic | 1404.0 | completion_price=40；context_length=1000000；modalities=text+image+file→text |
| 2 | anthropic/claude-opus-5.5 | anthropic | 1390.0 | completion_price=20；context_length=1000000；modalities=text+image+file→text |
| 3 | moonshotai/kimi-k3.1-pro | moonshotai | 1326.0 | completion_price=10；context_length=1048576；modalities=text+image+video→text |
| 4 | anthropic/claude-fable-5.1 | anthropic | 1304.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 5 | moonshotai/kimi-k3 | moonshotai | 1295.0 | completion_price=16；context_length=1048576；modalities=text+image+video→text |
| 6 | meta/muse-spark-1.3 | meta | 1292.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 7 | anthropic/claude-opus-5 | anthropic | 1285.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 8 | anthropic/claude-fable-5 | anthropic | 1259.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 9 | x-ai/grok-4.6 | x-ai | 1242.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 10 | anthropic/claude-opus-4.8 | anthropic | 1228.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 11 | anthropic/claude-sonnet-5 | anthropic | 1227.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 12 | x-ai/grok-4.5 | x-ai | 1226.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 13 | google/gemini-3.8-flash | google | 1220.0 | completion_price=4.125；context_length=1048576；modalities=text+image+video+file+audio→text |
| 14 | z-ai/glm-5.2 | z-ai | 1219.0 | completion_price=6.8；context_length=1048576；modalities=text |
| 15 | anthropic/claude-opus-4.6 | anthropic | 1199.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 16 | anthropic/claude-sonnet-4.6 | anthropic | 1191.0 | completion_price=15；context_length=1000000；modalities=text+image+file→text |
| 17 | google/gemini-3.7-flash | google | 1188.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 18 | meta/muse-spark-1.2 | meta | 1188.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 19 | minimax/minimax-m3 | minimax | 1179.0 | completion_price=1.2；context_length=1048576；modalities=text+image+video→text |
| 20 | google/gemini-3.5-flash | google | 1175.0 | completion_price=9；context_length=1048576；modalities=text+image+video+file+audio→text |
| 21 | meta/muse-spark-1.1 | meta | 1174.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 22 | qwen/qwen3.7-max | qwen | 1172.0 | completion_price=4.425；context_length=1000000；modalities=text |
| 23 | google/gemini-3.6-flash | google | 1159.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 24 | moonshotai/kimi-k2.7-code | moonshotai | 1154.0 | completion_price=3.5；context_length=262144；modalities=text+image→text |
| 25 | z-ai/glm-5.1 | z-ai | 1145.0 | completion_price=4.4；context_length=204800；modalities=text |
| 26 | anthropic/claude-opus-4.5 | anthropic | 1135.0 | completion_price=25；context_length=200000；modalities=file+image+text→text |
| 27 | moonshotai/kimi-k2.6 | moonshotai | 1134.0 | completion_price=3.41；context_length=262144；modalities=text+image→text |
| 28 | z-ai/glm-5v-turbo | z-ai | 1128.0 | completion_price=4；context_length=202752；modalities=image+text+video→text |
| 29 | z-ai/glm-5 | z-ai | 1101.0 | completion_price=3.2；context_length=204800；modalities=text |
| 30 | moonshotai/kimi-k2.5 | moonshotai | 1092.0 | completion_price=2.5；context_length=262144；modalities=text+image→text |
| … | *（本榜共 44 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### Design Arena · agents/androidnative（41 个模型）

- **指标**：Design Arena Elo（第三方竞技场评分，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录聚合的 Design Arena 榜；该组合在目录共 66 条（含 `:batch`/`:free` 变体），**按 base slug 去重后 41 个模型**（移除 25 个变体），本表按源方 `rank` 升序取前 41 名（不足则全量）。**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，与本报告其余榜单不可横向比较。extra 含源方名次、win_rate 与三个 AA 指数。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | anthropic/claude-opus-5.5 | anthropic | 1397.0 | completion_price=20；context_length=1000000；modalities=text+image+file→text |
| 2 | meta/muse-spark-1.3 | meta | 1292.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 3 | x-ai/grok-4.6 | x-ai | 1280.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 4 | anthropic/claude-fable-5 | anthropic | 1276.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 5 | z-ai/glm-5v-turbo | z-ai | 1267.0 | completion_price=4；context_length=202752；modalities=image+text+video→text |
| 6 | anthropic/claude-sonnet-5.5 | anthropic | 1260.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 7 | moonshotai/kimi-k3 | moonshotai | 1254.0 | completion_price=16；context_length=1048576；modalities=text+image+video→text |
| 8 | anthropic/claude-opus-5 | anthropic | 1243.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 9 | google/gemini-3.7-flash | google | 1232.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 10 | x-ai/grok-4.5 | x-ai | 1227.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 11 | anthropic/claude-opus-4.8 | anthropic | 1221.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 12 | anthropic/claude-sonnet-5 | anthropic | 1212.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 13 | meta/muse-spark-1.2 | meta | 1210.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 14 | openai/gpt-6.1-sol | openai | 1197.0 | completion_price=10；context_length=1050000；modalities=file+image+text→text |
| 15 | google/gemini-3.6-flash | google | 1193.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 16 | anthropic/claude-sonnet-4.6 | anthropic | 1182.0 | completion_price=15；context_length=1000000；modalities=text+image+file→text |
| 17 | anthropic/claude-opus-4.6 | anthropic | 1180.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 18 | openai/gpt-5.2-codex | openai | 1176.0 | completion_price=14；context_length=400000；modalities=text+image→text |
| 19 | meta/muse-spark-1.1 | meta | 1174.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 20 | google/gemini-3.5-flash | google | 1174.0 | completion_price=9；context_length=1048576；modalities=text+image+video+file+audio→text |
| 21 | z-ai/glm-5.1 | z-ai | 1173.0 | completion_price=4.4；context_length=204800；modalities=text |
| 22 | z-ai/glm-5.2 | z-ai | 1169.0 | completion_price=6.8；context_length=1048576；modalities=text |
| 23 | anthropic/claude-opus-4.5 | anthropic | 1162.0 | completion_price=25；context_length=200000；modalities=file+image+text→text |
| 24 | minimax/minimax-m3 | minimax | 1156.0 | completion_price=1.2；context_length=1048576；modalities=text+image+video→text |
| 25 | openai/gpt-5.5 | openai | 1153.0 | completion_price=30；context_length=1050000；modalities=file+image+text→text |
| 26 | moonshotai/kimi-k2.6 | moonshotai | 1151.0 | completion_price=3.41；context_length=262144；modalities=text+image→text |
| 27 | moonshotai/kimi-k3.1-pro | moonshotai | 1149.0 | completion_price=10；context_length=1048576；modalities=text+image+video→text |
| 28 | qwen/qwen3.7-max | qwen | 1147.0 | completion_price=4.425；context_length=1000000；modalities=text |
| 29 | z-ai/glm-5 | z-ai | 1135.0 | completion_price=3.2；context_length=204800；modalities=text |
| 30 | moonshotai/kimi-k2.7-code | moonshotai | 1129.0 | completion_price=3.5；context_length=262144；modalities=text+image→text |
| … | *（本榜共 41 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### Design Arena · agents/godotgamedev（34 个模型）

- **指标**：Design Arena Elo（第三方竞技场评分，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录聚合的 Design Arena 榜；该组合在目录共 52 条（含 `:batch`/`:free` 变体），**按 base slug 去重后 34 个模型**（移除 18 个变体），本表按源方 `rank` 升序取前 34 名（不足则全量）。**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，与本报告其余榜单不可横向比较。extra 含源方名次、win_rate 与三个 AA 指数。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | anthropic/claude-fable-5.1 | anthropic | 1304.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 2 | anthropic/claude-fable-5 | anthropic | 1272.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 3 | anthropic/claude-opus-5 | anthropic | 1258.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 4 | x-ai/grok-4.6 | x-ai | 1254.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 5 | google/gemini-3.8-flash | google | 1248.0 | completion_price=4.125；context_length=1048576；modalities=text+image+video+file+audio→text |
| 6 | google/gemini-3.7-flash | google | 1237.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 7 | anthropic/claude-sonnet-4.6 | anthropic | 1226.0 | completion_price=15；context_length=1000000；modalities=text+image+file→text |
| 8 | moonshotai/kimi-k2.5 | moonshotai | 1219.0 | completion_price=2.5；context_length=262144；modalities=text+image→text |
| 9 | meta/muse-spark-1.3 | meta | 1218.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 10 | anthropic/claude-opus-4.8 | anthropic | 1212.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 11 | x-ai/grok-4.5 | x-ai | 1208.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 12 | anthropic/claude-sonnet-5 | anthropic | 1203.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 13 | moonshotai/kimi-k3 | moonshotai | 1201.0 | completion_price=16；context_length=1048576；modalities=text+image+video→text |
| 14 | z-ai/glm-4.6 | z-ai | 1180.0 | completion_price=2；context_length=204800；modalities=text |
| 15 | qwen/qwen3.7-max | qwen | 1168.0 | completion_price=4.425；context_length=1000000；modalities=text |
| 16 | google/gemini-3-flash-preview | google | 1161.0 | completion_price=3；context_length=1048576；modalities=text+image+file+audio+video→text |
| 17 | openai/gpt-5.5 | openai | 1154.0 | completion_price=30；context_length=1050000；modalities=file+image+text→text |
| 18 | z-ai/glm-5 | z-ai | 1144.0 | completion_price=3.2；context_length=204800；modalities=text |
| 19 | google/gemini-3.1-pro-preview | google | 1142.0 | completion_price=12；context_length=1048576；modalities=audio+file+image+text+video→text |
| 20 | z-ai/glm-5.2 | z-ai | 1142.0 | completion_price=6.8；context_length=1048576；modalities=text |
| 21 | openai/gpt-5.2 | openai | 1142.0 | completion_price=14；context_length=400000；modalities=file+image+text→text |
| 22 | openai/gpt-5.2-codex | openai | 1142.0 | completion_price=14；context_length=400000；modalities=text+image→text |
| 23 | openai/gpt-5.4 | openai | 1135.0 | completion_price=15；context_length=1050000；modalities=text+image+file→text |
| 24 | moonshotai/kimi-k2.7-code | moonshotai | 1127.0 | completion_price=3.5；context_length=262144；modalities=text+image→text |
| 25 | openai/gpt-5.3-codex | openai | 1124.0 | completion_price=14；context_length=400000；modalities=text+image+file→text |
| 26 | moonshotai/kimi-k2.6 | moonshotai | 1101.0 | completion_price=3.41；context_length=262144；modalities=text+image→text |
| 27 | x-ai/grok-4.20 | x-ai | 1089.0 | completion_price=2.5；context_length=2000000；modalities=text+image+file→text |
| 28 | meta/muse-spark-1.1 | meta | 1084.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 29 | google/gemini-3.5-flash | google | 1079.0 | completion_price=9；context_length=1048576；modalities=text+image+video+file+audio→text |
| 30 | deepseek/deepseek-v4-pro | deepseek | 1059.0 | completion_price=1.5；context_length=1048576；modalities=text |
| … | *（本榜共 34 个有名次模型，报告只列前 30；完整榜单见 `csv/` 与界面「全部」选项）* | — | — | — |

---

### Design Arena · agents/pdf（29 个模型）

- **指标**：Design Arena Elo（第三方竞技场评分，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录聚合的 Design Arena 榜；该组合在目录共 51 条（含 `:batch`/`:free` 变体），**按 base slug 去重后 29 个模型**（移除 22 个变体），本表按源方 `rank` 升序取前 29 名（不足则全量）。**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，与本报告其余榜单不可横向比较。extra 含源方名次、win_rate 与三个 AA 指数。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | google/gemini-4-carbon | google | 1310.0 | completion_price=10；context_length=1048576；modalities=audio+file+image+text+video→text |
| 2 | anthropic/claude-fable-5.2 | anthropic | 1308.0 | completion_price=40；context_length=1000000；modalities=text+image+file→text |
| 3 | anthropic/claude-opus-5.5 | anthropic | 1308.0 | completion_price=20；context_length=1000000；modalities=text+image+file→text |
| 4 | google/gemini-4-argon | google | 1291.0 | completion_price=10；context_length=1048576；modalities=audio+file+image+text+video→text |
| 5 | moonshotai/kimi-k3 | moonshotai | 1279.0 | completion_price=16；context_length=1048576；modalities=text+image+video→text |
| 6 | minimax/minimax-m3 | minimax | 1265.0 | completion_price=1.2；context_length=1048576；modalities=text+image+video→text |
| 7 | z-ai/glm-5.2 | z-ai | 1243.0 | completion_price=6.8；context_length=1048576；modalities=text |
| 8 | x-ai/grok-4.6 | x-ai | 1241.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 9 | anthropic/claude-sonnet-5.5 | anthropic | 1237.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 10 | anthropic/claude-opus-5 | anthropic | 1236.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 11 | moonshotai/kimi-k3.1-pro | moonshotai | 1229.0 | completion_price=10；context_length=1048576；modalities=text+image+video→text |
| 12 | anthropic/claude-sonnet-5 | anthropic | 1208.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 13 | google/gemini-3.8-flash | google | 1201.0 | completion_price=4.125；context_length=1048576；modalities=text+image+video+file+audio→text |
| 14 | anthropic/claude-opus-4.6 | anthropic | 1198.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 15 | meta/muse-wonder | meta | 1197.0 | completion_price=20；context_length=1048576；modalities=text+image+video+file+audio→text |
| 16 | z-ai/glm-5.1 | z-ai | 1196.0 | completion_price=4.4；context_length=204800；modalities=text |
| 17 | meta/muse-spark-1.3 | meta | 1190.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 18 | google/gemini-3.6-flash | google | 1177.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 19 | x-ai/grok-4.7 | x-ai | 1173.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 20 | google/gemini-3.7-flash | google | 1159.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 21 | anthropic/claude-opus-4.8 | anthropic | 1152.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 22 | meta/muse-spark-1.1 | meta | 1150.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 23 | qwen/qwen3.7-max | qwen | 1143.0 | completion_price=4.425；context_length=1000000；modalities=text |
| 24 | google/gemini-3.5-flash | google | 1141.0 | completion_price=9；context_length=1048576；modalities=text+image+video+file+audio→text |
| 25 | x-ai/grok-4.5 | x-ai | 1140.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 26 | openai/gpt-6.1-sol | openai | 1137.0 | completion_price=10；context_length=1050000；modalities=file+image+text→text |
| 27 | meta/muse-spark-1.2 | meta | 1119.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 28 | google/gemini-3.1-pro-preview | google | 1108.0 | completion_price=12；context_length=1048576；modalities=audio+file+image+text+video→text |
| 29 | x-ai/grok-4.3 | x-ai | 930.0 | completion_price=2.5；context_length=1000000；modalities=text+image+file→text |

---

### Design Arena · agents/python-pptxslides（29 个模型）

- **指标**：Design Arena Elo（第三方竞技场评分，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录聚合的 Design Arena 榜；该组合在目录共 48 条（含 `:batch`/`:free` 变体），**按 base slug 去重后 29 个模型**（移除 19 个变体），本表按源方 `rank` 升序取前 29 名（不足则全量）。**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，与本报告其余榜单不可横向比较。extra 含源方名次、win_rate 与三个 AA 指数。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | anthropic/claude-fable-5.1 | anthropic | 1312.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 2 | anthropic/claude-opus-4.8 | anthropic | 1298.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 3 | moonshotai/kimi-k3.1-pro | moonshotai | 1292.0 | completion_price=10；context_length=1048576；modalities=text+image+video→text |
| 4 | z-ai/glm-5.1 | z-ai | 1258.0 | completion_price=4.4；context_length=204800；modalities=text |
| 5 | anthropic/claude-fable-5 | anthropic | 1257.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 6 | google/gemini-3.5-flash | google | 1247.0 | completion_price=9；context_length=1048576；modalities=text+image+video+file+audio→text |
| 7 | anthropic/claude-opus-5 | anthropic | 1226.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 8 | moonshotai/kimi-k3 | moonshotai | 1221.0 | completion_price=16；context_length=1048576；modalities=text+image+video→text |
| 9 | z-ai/glm-5.3 | z-ai | 1208.0 | completion_price=3.6；context_length=1048576；modalities=text |
| 10 | meta/muse-spark-1.3 | meta | 1207.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 11 | x-ai/grok-4.6 | x-ai | 1201.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 12 | x-ai/grok-4.5 | x-ai | 1196.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 13 | moonshotai/kimi-k2.6 | moonshotai | 1180.0 | completion_price=3.41；context_length=262144；modalities=text+image→text |
| 14 | anthropic/claude-sonnet-5 | anthropic | 1174.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 15 | minimax/minimax-m3 | minimax | 1167.0 | completion_price=1.2；context_length=1048576；modalities=text+image+video→text |
| 16 | z-ai/glm-5v-turbo | z-ai | 1165.0 | completion_price=4；context_length=202752；modalities=image+text+video→text |
| 17 | z-ai/glm-5.2 | z-ai | 1157.0 | completion_price=6.8；context_length=1048576；modalities=text |
| 18 | meta/muse-spark-1.2 | meta | 1154.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 19 | openai/gpt-5.5 | openai | 1152.0 | completion_price=30；context_length=1050000；modalities=file+image+text→text |
| 20 | qwen/qwen3.7-max | qwen | 1149.0 | completion_price=4.425；context_length=1000000；modalities=text |
| 21 | google/gemini-3.8-flash | google | 1144.0 | completion_price=4.125；context_length=1048576；modalities=text+image+video+file+audio→text |
| 22 | meta/muse-spark-1.1 | meta | 1119.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 23 | moonshotai/kimi-k2.7-code | moonshotai | 1114.0 | completion_price=3.5；context_length=262144；modalities=text+image→text |
| 24 | google/gemini-3.1-pro-preview | google | 1109.0 | completion_price=12；context_length=1048576；modalities=audio+file+image+text+video→text |
| 25 | google/gemini-3.6-flash | google | 1103.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 26 | x-ai/grok-4.3 | x-ai | 1072.0 | completion_price=2.5；context_length=1000000；modalities=text+image+file→text |
| 27 | google/gemini-3.7-flash | google | 1064.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 28 | meta/muse-wonder | meta | 1040.0 | completion_price=20；context_length=1048576；modalities=text+image+video+file+audio→text |
| 29 | google/gemini-3-flash-preview | google | 1036.0 | completion_price=3；context_length=1048576；modalities=text+image+file+audio+video→text |

---

### Design Arena · agents/spreadsheet（28 个模型）

- **指标**：Design Arena Elo（第三方竞技场评分，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录聚合的 Design Arena 榜；该组合在目录共 48 条（含 `:batch`/`:free` 变体），**按 base slug 去重后 28 个模型**（移除 20 个变体），本表按源方 `rank` 升序取前 28 名（不足则全量）。**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，与本报告其余榜单不可横向比较。extra 含源方名次、win_rate 与三个 AA 指数。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | anthropic/claude-fable-5.1 | anthropic | 1419.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 2 | anthropic/claude-opus-5.5 | anthropic | 1381.0 | completion_price=20；context_length=1000000；modalities=text+image+file→text |
| 3 | z-ai/glm-5.1 | z-ai | 1315.0 | completion_price=4.4；context_length=204800；modalities=text |
| 4 | deepseek/deepseek-v4.1-flash-1017 | deepseek | 1286.0 | completion_price=0.5；context_length=1048576；modalities=text+image→text |
| 5 | openai/gpt-6.1-sol | openai | 1284.0 | completion_price=10；context_length=1050000；modalities=file+image+text→text |
| 6 | anthropic/claude-sonnet-5.5 | anthropic | 1281.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 7 | moonshotai/kimi-k2.6 | moonshotai | 1276.0 | completion_price=3.41；context_length=262144；modalities=text+image→text |
| 8 | meta/muse-wonder | meta | 1276.0 | completion_price=20；context_length=1048576；modalities=text+image+video+file+audio→text |
| 9 | anthropic/claude-opus-5 | anthropic | 1241.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 10 | anthropic/claude-opus-4.6 | anthropic | 1226.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 11 | google/gemini-4-argon | google | 1196.0 | completion_price=10；context_length=1048576；modalities=audio+file+image+text+video→text |
| 12 | anthropic/claude-sonnet-5 | anthropic | 1195.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 13 | x-ai/grok-4.6 | x-ai | 1188.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 14 | meta/muse-spark-1.3 | meta | 1185.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 15 | anthropic/claude-opus-4.8 | anthropic | 1178.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 16 | google/gemini-3.6-flash | google | 1172.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 17 | minimax/minimax-m3 | minimax | 1170.0 | completion_price=1.2；context_length=1048576；modalities=text+image+video→text |
| 18 | google/gemini-3.5-flash | google | 1161.0 | completion_price=9；context_length=1048576；modalities=text+image+video+file+audio→text |
| 19 | google/gemini-3.7-flash | google | 1143.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 20 | moonshotai/kimi-k3 | moonshotai | 1130.0 | completion_price=16；context_length=1048576；modalities=text+image+video→text |
| 21 | meta/muse-spark-1.1 | meta | 1122.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 22 | google/gemini-3.8-flash | google | 1121.0 | completion_price=4.125；context_length=1048576；modalities=text+image+video+file+audio→text |
| 23 | x-ai/grok-4.5 | x-ai | 1106.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 24 | meta/muse-spark-1.2 | meta | 1101.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 25 | qwen/qwen3.7-max | qwen | 1097.0 | completion_price=4.425；context_length=1000000；modalities=text |
| 26 | z-ai/glm-5.2 | z-ai | 1081.0 | completion_price=6.8；context_length=1048576；modalities=text |
| 27 | google/gemini-3.1-pro-preview | google | 1040.0 | completion_price=12；context_length=1048576；modalities=audio+file+image+text+video→text |
| 28 | x-ai/grok-4.3 | x-ai | 1014.0 | completion_price=2.5；context_length=1000000；modalities=text+image+file→text |

---

### Design Arena · agents/blender3d（25 个模型）

- **指标**：Design Arena Elo（第三方竞技场评分，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录聚合的 Design Arena 榜；该组合在目录共 44 条（含 `:batch`/`:free` 变体），**按 base slug 去重后 25 个模型**（移除 19 个变体），本表按源方 `rank` 升序取前 25 名（不足则全量）。**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，与本报告其余榜单不可横向比较。extra 含源方名次、win_rate 与三个 AA 指数。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | google/gemini-4-argon | google | 1378.0 | completion_price=10；context_length=1048576；modalities=audio+file+image+text+video→text |
| 2 | openai/gpt-6.1-sol | openai | 1275.0 | completion_price=10；context_length=1050000；modalities=file+image+text→text |
| 3 | anthropic/claude-sonnet-5.5 | anthropic | 1268.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 4 | anthropic/claude-opus-5.5 | anthropic | 1255.0 | completion_price=20；context_length=1000000；modalities=text+image+file→text |
| 5 | anthropic/claude-opus-5 | anthropic | 1201.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 6 | google/gemini-3.8-flash | google | 1192.0 | completion_price=4.125；context_length=1048576；modalities=text+image+video+file+audio→text |
| 7 | x-ai/grok-4.7 | x-ai | 1163.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 8 | meta/muse-wonder | meta | 1157.0 | completion_price=20；context_length=1048576；modalities=text+image+video+file+audio→text |
| 9 | moonshotai/kimi-k3 | moonshotai | 1155.0 | completion_price=16；context_length=1048576；modalities=text+image+video→text |
| 10 | x-ai/grok-4.6 | x-ai | 1146.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 11 | meta/muse-spark-1.3 | meta | 1145.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 12 | google/gemini-3.7-flash | google | 1112.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 13 | google/gemini-3.6-flash | google | 1098.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 14 | anthropic/claude-opus-4.8 | anthropic | 1096.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 15 | minimax/minimax-m3 | minimax | 1091.0 | completion_price=1.2；context_length=1048576；modalities=text+image+video→text |
| 16 | meta/muse-spark-1.2 | meta | 1053.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 17 | x-ai/grok-4.5 | x-ai | 1053.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 18 | google/gemini-3.1-pro-preview | google | 1037.0 | completion_price=12；context_length=1048576；modalities=audio+file+image+text+video→text |
| 19 | meta/muse-spark-1.1 | meta | 1009.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 20 | anthropic/claude-opus-4.6 | anthropic | 1008.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 21 | anthropic/claude-sonnet-5 | anthropic | 995.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 22 | z-ai/glm-5.2 | z-ai | 983.0 | completion_price=6.8；context_length=1048576；modalities=text |
| 23 | qwen/qwen3.7-max | qwen | 980.0 | completion_price=4.425；context_length=1000000；modalities=text |
| 24 | google/gemini-3.5-flash | google | 949.0 | completion_price=9；context_length=1048576；modalities=text+image+video+file+audio→text |
| 25 | x-ai/grok-4.3 | x-ai | 807.0 | completion_price=2.5；context_length=1000000；modalities=text+image+file→text |

---

### Design Arena · agents/agenticgamedev（25 个模型）

- **指标**：Design Arena Elo（第三方竞技场评分，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录聚合的 Design Arena 榜；该组合在目录共 42 条（含 `:batch`/`:free` 变体），**按 base slug 去重后 25 个模型**（移除 17 个变体），本表按源方 `rank` 升序取前 25 名（不足则全量）。**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，与本报告其余榜单不可横向比较。extra 含源方名次、win_rate 与三个 AA 指数。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | google/gemini-4-argon | google | 1265.0 | completion_price=10；context_length=1048576；modalities=audio+file+image+text+video→text |
| 2 | anthropic/claude-fable-5 | anthropic | 1233.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 3 | anthropic/claude-opus-5 | anthropic | 1204.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 4 | moonshotai/kimi-k3 | moonshotai | 1203.0 | completion_price=16；context_length=1048576；modalities=text+image+video→text |
| 5 | anthropic/claude-opus-4.8 | anthropic | 1184.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 6 | x-ai/grok-4.5 | x-ai | 1184.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 7 | google/gemini-3.7-flash | google | 1182.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 8 | anthropic/claude-sonnet-5 | anthropic | 1171.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 9 | z-ai/glm-5.2 | z-ai | 1158.0 | completion_price=6.8；context_length=1048576；modalities=text |
| 10 | x-ai/grok-4.6 | x-ai | 1158.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 11 | anthropic/claude-opus-4.6 | anthropic | 1146.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 12 | meta/muse-spark-1.1 | meta | 1132.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 13 | google/gemini-3.5-flash | google | 1129.0 | completion_price=9；context_length=1048576；modalities=text+image+video+file+audio→text |
| 14 | openai/gpt-5.5 | openai | 1127.0 | completion_price=30；context_length=1050000；modalities=file+image+text→text |
| 15 | meta/muse-spark-1.2 | meta | 1127.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 16 | google/gemini-3.6-flash | google | 1126.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 17 | anthropic/claude-sonnet-4.6 | anthropic | 1119.0 | completion_price=15；context_length=1000000；modalities=text+image+file→text |
| 18 | minimax/minimax-m3 | minimax | 1115.0 | completion_price=1.2；context_length=1048576；modalities=text+image+video→text |
| 19 | z-ai/glm-5.1 | z-ai | 1111.0 | completion_price=4.4；context_length=204800；modalities=text |
| 20 | qwen/qwen3.7-max | qwen | 1107.0 | completion_price=4.425；context_length=1000000；modalities=text |
| 21 | moonshotai/kimi-k2.6 | moonshotai | 1089.0 | completion_price=3.41；context_length=262144；modalities=text+image→text |
| 22 | moonshotai/kimi-k2.7-code | moonshotai | 1079.0 | completion_price=3.5；context_length=262144；modalities=text+image→text |
| 23 | google/gemini-3.1-pro-preview | google | 1062.0 | completion_price=12；context_length=1048576；modalities=audio+file+image+text+video→text |
| 24 | z-ai/glm-5v-turbo | z-ai | 1050.0 | completion_price=4；context_length=202752；modalities=image+text+video→text |
| 25 | x-ai/grok-4.3 | x-ai | 956.0 | completion_price=2.5；context_length=1000000；modalities=text+image+file→text |

---

### Design Arena · agents/codetovideo（23 个模型）

- **指标**：Design Arena Elo（第三方竞技场评分，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录聚合的 Design Arena 榜；该组合在目录共 41 条（含 `:batch`/`:free` 变体），**按 base slug 去重后 23 个模型**（移除 18 个变体），本表按源方 `rank` 升序取前 23 名（不足则全量）。**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，与本报告其余榜单不可横向比较。extra 含源方名次、win_rate 与三个 AA 指数。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | anthropic/claude-opus-5.5 | anthropic | 1335.0 | completion_price=20；context_length=1000000；modalities=text+image+file→text |
| 2 | anthropic/claude-sonnet-5.5 | anthropic | 1316.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 3 | moonshotai/kimi-k3 | moonshotai | 1267.0 | completion_price=16；context_length=1048576；modalities=text+image+video→text |
| 4 | anthropic/claude-opus-5 | anthropic | 1243.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 5 | moonshotai/kimi-k3.1-pro | moonshotai | 1233.0 | completion_price=10；context_length=1048576；modalities=text+image+video→text |
| 6 | minimax/minimax-m3 | minimax | 1212.0 | completion_price=1.2；context_length=1048576；modalities=text+image+video→text |
| 7 | meta/muse-wonder | meta | 1206.0 | completion_price=20；context_length=1048576；modalities=text+image+video+file+audio→text |
| 8 | meta/muse-spark-1.3 | meta | 1203.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 9 | google/gemini-3.7-flash | google | 1194.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 10 | openai/gpt-6.1-sol | openai | 1190.0 | completion_price=10；context_length=1050000；modalities=file+image+text→text |
| 11 | anthropic/claude-opus-4.8 | anthropic | 1187.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 12 | google/gemini-3.8-flash | google | 1187.0 | completion_price=4.125；context_length=1048576；modalities=text+image+video+file+audio→text |
| 13 | google/gemini-3.5-flash | google | 1146.0 | completion_price=9；context_length=1048576；modalities=text+image+video+file+audio→text |
| 14 | x-ai/grok-4.6 | x-ai | 1137.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 15 | google/gemini-3.1-pro-preview | google | 1118.0 | completion_price=12；context_length=1048576；modalities=audio+file+image+text+video→text |
| 16 | x-ai/grok-4.5 | x-ai | 1117.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 17 | x-ai/grok-4.7 | x-ai | 1108.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 18 | anthropic/claude-sonnet-5 | anthropic | 1106.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 19 | google/gemini-3.6-flash | google | 1101.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 20 | anthropic/claude-opus-4.6 | anthropic | 1100.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 21 | meta/muse-spark-1.2 | meta | 1097.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 22 | meta/muse-spark-1.1 | meta | 1075.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 23 | x-ai/grok-4.3 | x-ai | 891.0 | completion_price=2.5；context_length=1000000；modalities=text+image+file→text |

---

### Design Arena · agents/htmlslides（25 个模型）

- **指标**：Design Arena Elo（第三方竞技场评分，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录聚合的 Design Arena 榜；该组合在目录共 39 条（含 `:batch`/`:free` 变体），**按 base slug 去重后 25 个模型**（移除 14 个变体），本表按源方 `rank` 升序取前 25 名（不足则全量）。**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，与本报告其余榜单不可横向比较。extra 含源方名次、win_rate 与三个 AA 指数。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | anthropic/claude-fable-5.1 | anthropic | 1392.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 2 | z-ai/glm-5.3 | z-ai | 1189.0 | completion_price=3.6；context_length=1048576；modalities=text |
| 3 | x-ai/grok-4.20 | x-ai | 1180.0 | completion_price=2.5；context_length=2000000；modalities=text+image+file→text |
| 4 | anthropic/claude-fable-5 | anthropic | 1170.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 5 | moonshotai/kimi-k3 | moonshotai | 1149.0 | completion_price=16；context_length=1048576；modalities=text+image+video→text |
| 6 | x-ai/grok-4.6 | x-ai | 1143.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 7 | meta/muse-wonder | meta | 1132.0 | completion_price=20；context_length=1048576；modalities=text+image+video+file+audio→text |
| 8 | anthropic/claude-opus-4.8 | anthropic | 1114.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 9 | anthropic/claude-sonnet-5 | anthropic | 1110.0 | completion_price=10；context_length=1000000；modalities=text+image+file→text |
| 10 | x-ai/grok-4.5 | x-ai | 1097.0 | completion_price=6；context_length=500000；modalities=text+image+file→text |
| 11 | moonshotai/kimi-k2.7-code | moonshotai | 1095.0 | completion_price=3.5；context_length=262144；modalities=text+image→text |
| 12 | meta/muse-spark-1.1 | meta | 1088.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 13 | moonshotai/kimi-k2.6 | moonshotai | 1077.0 | completion_price=3.41；context_length=262144；modalities=text+image→text |
| 14 | minimax/minimax-m3 | minimax | 1074.0 | completion_price=1.2；context_length=1048576；modalities=text+image+video→text |
| 15 | z-ai/glm-5.2 | z-ai | 1068.0 | completion_price=6.8；context_length=1048576；modalities=text |
| 16 | z-ai/glm-5.1 | z-ai | 1063.0 | completion_price=4.4；context_length=204800；modalities=text |
| 17 | qwen/qwen3.7-max | qwen | 1051.0 | completion_price=4.425；context_length=1000000；modalities=text |
| 18 | google/gemini-3.1-pro-preview | google | 1046.0 | completion_price=12；context_length=1048576；modalities=audio+file+image+text+video→text |
| 19 | z-ai/glm-5 | z-ai | 1041.0 | completion_price=3.2；context_length=204800；modalities=text |
| 20 | google/gemini-3.6-flash | google | 1040.0 | completion_price=3.75；context_length=1048576；modalities=text+image+video+file+audio→text |
| 21 | google/gemini-3.5-flash | google | 1036.0 | completion_price=9；context_length=1048576；modalities=text+image+video+file+audio→text |
| 22 | meta/muse-spark-1.2 | meta | 1026.0 | completion_price=4.25；context_length=1048576；modalities=text+image+video+file→text |
| 23 | z-ai/glm-5v-turbo | z-ai | 1013.0 | completion_price=4；context_length=202752；modalities=image+text+video→text |
| 24 | openai/gpt-5.5 | openai | 960.0 | completion_price=30；context_length=1050000；modalities=file+image+text→text |
| 25 | x-ai/grok-4.3 | x-ai | 901.0 | completion_price=2.5；context_length=1000000；modalities=text+image+file→text |

---

### Design Arena · agents/agentichtmlslides（9 个模型）

- **指标**：Design Arena Elo（第三方竞技场评分，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录聚合的 Design Arena 榜；该组合在目录共 15 条（含 `:batch`/`:free` 变体），**按 base slug 去重后 9 个模型**（移除 6 个变体），本表按源方 `rank` 升序取前 9 名（不足则全量）。**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，与本报告其余榜单不可横向比较。extra 含源方名次、win_rate 与三个 AA 指数。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | anthropic/claude-fable-5 | anthropic | 1254.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 2 | moonshotai/kimi-k2.6 | moonshotai | 1248.0 | completion_price=3.41；context_length=262144；modalities=text+image→text |
| 3 | anthropic/claude-opus-4.8 | anthropic | 1227.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 4 | google/gemini-3.1-pro-preview | google | 1226.0 | completion_price=12；context_length=1048576；modalities=audio+file+image+text+video→text |
| 5 | z-ai/glm-5.1 | z-ai | 1205.0 | completion_price=4.4；context_length=204800；modalities=text |
| 6 | google/gemini-3.5-flash | google | 1162.0 | completion_price=9；context_length=1048576；modalities=text+image+video+file+audio→text |
| 7 | z-ai/glm-5v-turbo | z-ai | 1134.0 | completion_price=4；context_length=202752；modalities=image+text+video→text |
| 8 | openai/gpt-5.5 | openai | 1084.0 | completion_price=30；context_length=1050000；modalities=file+image+text→text |
| 9 | x-ai/grok-4.3 | x-ai | 1066.0 | completion_price=2.5；context_length=1000000；modalities=text+image+file→text |

---

### Design Arena · agents/agenticslides（9 个模型）

- **指标**：Design Arena Elo（第三方竞技场评分，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录聚合的 Design Arena 榜；该组合在目录共 15 条（含 `:batch`/`:free` 变体），**按 base slug 去重后 9 个模型**（移除 6 个变体），本表按源方 `rank` 升序取前 9 名（不足则全量）。**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，与本报告其余榜单不可横向比较。extra 含源方名次、win_rate 与三个 AA 指数。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | anthropic/claude-opus-4.8 | anthropic | 1294.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 2 | z-ai/glm-5.1 | z-ai | 1245.0 | completion_price=4.4；context_length=204800；modalities=text |
| 3 | google/gemini-3.5-flash | google | 1244.0 | completion_price=9；context_length=1048576；modalities=text+image+video+file+audio→text |
| 4 | moonshotai/kimi-k2.6 | moonshotai | 1187.0 | completion_price=3.41；context_length=262144；modalities=text+image→text |
| 5 | z-ai/glm-5v-turbo | z-ai | 1171.0 | completion_price=4；context_length=202752；modalities=image+text+video→text |
| 6 | openai/gpt-5.5 | openai | 1150.0 | completion_price=30；context_length=1050000；modalities=file+image+text→text |
| 7 | google/gemini-3.1-pro-preview | google | 1112.0 | completion_price=12；context_length=1048576；modalities=audio+file+image+text+video→text |
| 8 | google/gemini-3-flash-preview | google | 1073.0 | completion_price=3；context_length=1048576；modalities=text+image+file+audio+video→text |
| 9 | x-ai/grok-4.3 | x-ai | 1072.0 | completion_price=2.5；context_length=1000000；modalities=text+image+file→text |

---

### Design Arena · agents/agenticslides(html)（9 个模型）

- **指标**：Design Arena Elo（第三方竞技场评分，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录聚合的 Design Arena 榜；该组合在目录共 15 条（含 `:batch`/`:free` 变体），**按 base slug 去重后 9 个模型**（移除 6 个变体），本表按源方 `rank` 升序取前 9 名（不足则全量）。**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，与本报告其余榜单不可横向比较。extra 含源方名次、win_rate 与三个 AA 指数。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | anthropic/claude-fable-5 | anthropic | 1252.0 | completion_price=50；context_length=1000000；modalities=text+image+file→text |
| 2 | moonshotai/kimi-k2.6 | moonshotai | 1252.0 | completion_price=3.41；context_length=262144；modalities=text+image→text |
| 3 | anthropic/claude-opus-4.8 | anthropic | 1230.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 4 | google/gemini-3.1-pro-preview | google | 1219.0 | completion_price=12；context_length=1048576；modalities=audio+file+image+text+video→text |
| 5 | z-ai/glm-5.1 | z-ai | 1204.0 | completion_price=4.4；context_length=204800；modalities=text |
| 6 | google/gemini-3.5-flash | google | 1162.0 | completion_price=9；context_length=1048576；modalities=text+image+video+file+audio→text |
| 7 | z-ai/glm-5v-turbo | z-ai | 1137.0 | completion_price=4；context_length=202752；modalities=image+text+video→text |
| 8 | openai/gpt-5.5 | openai | 1077.0 | completion_price=30；context_length=1050000；modalities=file+image+text→text |
| 9 | x-ai/grok-4.3 | x-ai | 1066.0 | completion_price=2.5；context_length=1000000；modalities=text+image+file→text |

---

### Design Arena · agents/agenticslides(python-pptx)（9 个模型）

- **指标**：Design Arena Elo（第三方竞技场评分，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录聚合的 Design Arena 榜；该组合在目录共 15 条（含 `:batch`/`:free` 变体），**按 base slug 去重后 9 个模型**（移除 6 个变体），本表按源方 `rank` 升序取前 9 名（不足则全量）。**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，与本报告其余榜单不可横向比较。extra 含源方名次、win_rate 与三个 AA 指数。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | anthropic/claude-opus-4.8 | anthropic | 1310.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 2 | google/gemini-3.5-flash | google | 1242.0 | completion_price=9；context_length=1048576；modalities=text+image+video+file+audio→text |
| 3 | z-ai/glm-5.1 | z-ai | 1240.0 | completion_price=4.4；context_length=204800；modalities=text |
| 4 | moonshotai/kimi-k2.6 | moonshotai | 1186.0 | completion_price=3.41；context_length=262144；modalities=text+image→text |
| 5 | z-ai/glm-5v-turbo | z-ai | 1183.0 | completion_price=4；context_length=202752；modalities=image+text+video→text |
| 6 | openai/gpt-5.5 | openai | 1155.0 | completion_price=30；context_length=1050000；modalities=file+image+text→text |
| 7 | google/gemini-3.1-pro-preview | google | 1107.0 | completion_price=12；context_length=1048576；modalities=audio+file+image+text+video→text |
| 8 | google/gemini-3-flash-preview | google | 1075.0 | completion_price=3；context_length=1048576；modalities=text+image+file+audio+video→text |
| 9 | x-ai/grok-4.3 | x-ai | 1068.0 | completion_price=2.5；context_length=1000000；modalities=text+image+file→text |

---

### Design Arena · agents/pptxslides（8 个模型）

- **指标**：Design Arena Elo（第三方竞技场评分，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录聚合的 Design Arena 榜；该组合在目录共 13 条（含 `:batch`/`:free` 变体），**按 base slug 去重后 8 个模型**（移除 5 个变体），本表按源方 `rank` 升序取前 8 名（不足则全量）。**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，与本报告其余榜单不可横向比较。extra 含源方名次、win_rate 与三个 AA 指数。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | anthropic/claude-opus-4.8 | anthropic | 1306.0 | completion_price=25；context_length=1000000；modalities=text+image+file→text |
| 2 | google/gemini-3.5-flash | google | 1244.0 | completion_price=9；context_length=1048576；modalities=text+image+video+file+audio→text |
| 3 | z-ai/glm-5.1 | z-ai | 1241.0 | completion_price=4.4；context_length=204800；modalities=text |
| 4 | moonshotai/kimi-k2.6 | moonshotai | 1181.0 | completion_price=3.41；context_length=262144；modalities=text+image→text |
| 5 | z-ai/glm-5v-turbo | z-ai | 1164.0 | completion_price=4；context_length=202752；modalities=image+text+video→text |
| 6 | openai/gpt-5.5 | openai | 1157.0 | completion_price=30；context_length=1050000；modalities=file+image+text→text |
| 7 | google/gemini-3.1-pro-preview | google | 1110.0 | completion_price=12；context_length=1048576；modalities=audio+file+image+text+video→text |
| 8 | x-ai/grok-4.3 | x-ai | 1071.0 | completion_price=2.5；context_length=1000000；modalities=text+image+file→text |

---

### Design Arena · models/graphicdesign（5 个模型）

- **指标**：Design Arena Elo（第三方竞技场评分，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录聚合的 Design Arena 榜；该组合在目录共 5 条（含 `:batch`/`:free` 变体），**按 base slug 去重后 5 个模型**（移除 0 个变体），本表按源方 `rank` 升序取前 5 名（不足则全量）。**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，与本报告其余榜单不可横向比较。extra 含源方名次、win_rate 与三个 AA 指数。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | google/gemini-3.1-flash-image-preview | google | 1261.0 | completion_price=3；context_length=65536；modalities=image+text |
| 2 | google/gemini-3-pro-image-preview | google | 1251.0 | completion_price=12；context_length=65536；modalities=image+text |
| 3 | openai/gpt-5-image | openai | 1172.0 | completion_price=10；context_length=400000；modalities=image+text+file→image+text |
| 4 | google/gemini-2.5-flash-image | google | 1167.0 | completion_price=2.5；context_length=32768；modalities=image+text |
| 5 | openai/gpt-5-image-mini | openai | 1165.0 | completion_price=2；context_length=400000；modalities=file+image+text→image+text |

---

### Design Arena · models/image（5 个模型）

- **指标**：Design Arena Elo（第三方竞技场评分，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录聚合的 Design Arena 榜；该组合在目录共 5 条（含 `:batch`/`:free` 变体），**按 base slug 去重后 5 个模型**（移除 0 个变体），本表按源方 `rank` 升序取前 5 名（不足则全量）。**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，与本报告其余榜单不可横向比较。extra 含源方名次、win_rate 与三个 AA 指数。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | google/gemini-3.1-flash-image-preview | google | 1258.0 | completion_price=3；context_length=65536；modalities=image+text |
| 2 | google/gemini-3-pro-image-preview | google | 1225.0 | completion_price=12；context_length=65536；modalities=image+text |
| 3 | openai/gpt-5-image | openai | 1173.0 | completion_price=10；context_length=400000；modalities=image+text+file→image+text |
| 4 | google/gemini-2.5-flash-image | google | 1167.0 | completion_price=2.5；context_length=32768；modalities=image+text |
| 5 | openai/gpt-5-image-mini | openai | 1165.0 | completion_price=2；context_length=400000；modalities=file+image+text→image+text |

---

### Design Arena · models/logo（5 个模型）

- **指标**：Design Arena Elo（第三方竞技场评分，越高越好）　|　**数据日期**：2026-11-13　|　**来源**：[OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）](https://openrouter.ai/models)
- **口径/说明**：OpenRouter 目录聚合的 Design Arena 榜；该组合在目录共 5 条（含 `:batch`/`:free` 变体），**按 base slug 去重后 5 个模型**（移除 0 个变体），本表按源方 `rank` 升序取前 5 名（不足则全量）。**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，与本报告其余榜单不可横向比较。extra 含源方名次、win_rate 与三个 AA 指数。

| # | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | google/gemini-3.1-flash-image-preview | google | 1263.0 | completion_price=3；context_length=65536；modalities=image+text |
| 2 | google/gemini-3-pro-image-preview | google | 1241.0 | completion_price=12；context_length=65536；modalities=image+text |
| 3 | openai/gpt-5-image-mini | openai | 1209.0 | completion_price=2；context_length=400000；modalities=file+image+text→image+text |
| 4 | openai/gpt-5-image | openai | 1202.0 | completion_price=10；context_length=400000；modalities=image+text+file→image+text |
| 5 | google/gemini-2.5-flash-image | google | 1169.0 | completion_price=2.5；context_length=32768；modalities=image+text |

---

## 附录 A：未能取数的来源

| 分组 | 来源 | 链接 | 原因 |
|---|---|---|---|
| arena-text | LMArena config=text | https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset | parquet 清单中不存在该 config |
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
| official-bench | KeepaceAI/MoveBench | https://huggingface.co/api/datasets/KeepaceAI/MoveBench/leaderboard | 排行榜为空（尚无 .eval_results 条目） |
| official-bench | Menlo/asimov-locomotion-bench | https://huggingface.co/api/datasets/Menlo/asimov-locomotion-bench/leaderboard | 排行榜为空（尚无 .eval_results 条目） |
| official-bench | llamaindex/ParseBench-2 | https://huggingface.co/api/datasets/llamaindex/ParseBench-2/leaderboard | 排行榜为空（尚无 .eval_results 条目） |
| official-bench | mercor/ACE | https://huggingface.co/api/datasets/mercor/ACE/leaderboard | 排行榜为空（尚无 .eval_results 条目） |
| official-bench | multimodalart/decision-index-vision-leaderboard | https://huggingface.co/api/datasets/multimodalart/decision-index-vision-leaderboard/leaderboard | 排行榜为空（尚无 .eval_results 条目） |
| official-bench | tiiuae/PBench | https://huggingface.co/api/datasets/tiiuae/PBench/leaderboard | 排行榜为空（尚无 .eval_results 条目） |
| openrouter | Design Arena models/imageediting | https://openrouter.ai/models | 去重后仅 1 个模型（原始 1 条含变体，<5 门槛，不成榜） |

## 附录 C：窗口外榜单（32 张，未删除）

> 当前窗口：最近 3 个月（截止 2026-08-13）。以下表的 `as_of` 早于窗口起点（或无日期/不可解析），已从正文、统计与对照中移出；用 `--window-months 0` 可查看全量。

| 分组 | category_id | 榜单名 | 数据日期 | 行数 |
|---|---|---|---:|---:|
| arena-media | `arena_text_to_image_chinese` | LMArena 文生图·中文 | 2025-01-24 | 8 |
| arena-media | `arena_text_to_image_russian` | LMArena 文生图·俄语 | 2025-01-24 | 8 |
| arena-media | `arena_text_to_image_english` | LMArena 文生图·英文 | 2025-02-11 | 8 |
| arena-media | `openvlm_leaderboard_main` | OpenVLM Leaderboard（OpenCompass）·综合榜 | 2025-04-16 | 30 |
| arena-media | `arena_vision_creative_writing` | LMArena 视觉理解·创意写作 | 2026-01-09 | 34 |
| arena-media | `arena_vision_style_control_creative_writing` | LMArena 视觉理解·风格控制·创意写作 | 2026-01-09 | 34 |
| code-bench | `bigcode_models_multipl_e` | BigCode 模型榜（HumanEval + MultiPL-E 多语言） | 2024-11-11 | 60 |
| code-bench | `bigcodebench_elo` | BigCodeBench 模型 Elo 总分榜 | 2025-02-04 | 111 |
| code-bench | `bigcodebench_complete` | BigCodeBench 代码生成·代码补全（Complete） | 2025-04-14 | 154 |
| code-bench | `bigcodebench_instruct` | BigCodeBench 代码生成·指令式（Instruct） | 2025-04-14 | 126 |
| official-bench | `official_cais-hle` | 科学与知识·cais/hle | 2026-01-20 | 71 |
| official-bench | `official_futurema-evasionbench` | 决策与安全·FutureMa/EvasionBench | 2026-02-19 | 5 |
| official-bench | `official_allenai-olmocr-bench` | 文档与 OCR·allenai/olmOCR-bench | 2026-02-19 | 24 |
| official-bench | `official_likaixin-screenspot-pro` | 视觉与视频·likaixin/ScreenSpot-Pro | 2026-03-18 | 32 |
| official-bench | `official_collinear-ai-yc-bench` | 长程 Agent·collinear-ai/yc-bench | 2026-03-23 | 10 |
| official-bench | `official_openai-gsm8k` | 数学·openai/gsm8k | 2026-03-23 | 28 |
| official-bench | `official_mteb-bright` | 检索（推理型）·mteb/BRIGHT | 2026-04-02 | 2 |
| official-bench | `official_mteb-arguana` | 检索（推理型）·mteb/arguana | 2026-04-17 | 4 |
| official-bench | `official_llamaindex-parsebench` | 文档与 OCR·llamaindex/ParseBench | 2026-04-19 | 35 |
| official-bench | `official_mercor-apex-v1-extended` | 代码与软件工程·mercor/APEX-v1-extended | 2026-04-22 | 2 |
| official-bench | `official_vlabench-vlabench-primitive-ft-lerobot-video` | 长程 Agent·VLABench/vlabench_primitive_ft_lerobot_video | 2026-04-23 | 1 |
| official-bench | `official_harborframework-terminal-bench-2-0` | 终端与技能 Agent·harborframework/terminal-bench-2.0 | 2026-04-24 | 42 |
| official-bench | `official_tiger-lab-mmlu-pro` | 科学与知识·TIGER-Lab/MMLU-Pro | 2026-05-02 | 163 |
| official-bench | `official_claw-eval-claw-eval` | 长程 Agent·claw-eval/Claw-Eval | 2026-05-08 | 21 |
| official-bench | `official_lexam-benchmark-lexam` | 法律·LEXam-Benchmark/LEXam | 2026-05-21 | 10 |
| official-bench | `official_datacurve-deep-swe` | 代码与软件工程·datacurve/deep-swe | 2026-06-02 | 34 |
| official-bench | `official_mercor-apex-agents` | 代码与软件工程·mercor/apex-agents | 2026-06-11 | 14 |
| official-bench | `official_benchflow-skillsbench` | 终端与技能 Agent·benchflow/skillsbench | 2026-06-16 | 12 |
| official-bench | `official_crosbylegal-redlinebench` | 法律·crosbylegal/RedlineBench | 2026-06-18 | 15 |
| official-bench | `official_liquidai-ifstruct-v1-0` | 文档与 OCR·LiquidAI/ifstruct-v1.0 | 2026-07-07 | 6 |
| official-bench | `official_internscience-researchclawbench` | 视觉与视频·InternScience/ResearchClawBench | 2026-07-28 | 7 |
| official-bench | `official_mme-benchmarks-video-mme-v2` | 视觉与视频·MME-Benchmarks/Video-MME-v2 | 2026-08-09 | 5 |

## 附录 B：数据校验告警（原样保留，未修正）

- arena-text.json: degraded — 29 张表本次未返回，沿用上次快照（数据可用但非最新）
- arena-text.json/arena_agent_tool_hallucination: rank 非 1..N 连续（前5个=[1, 2, 3, 4, 5]，共59行）
- audio-bench.json/asr_multilingual: 23/30 行 score 为空（该行在来源榜单上无指标名次，请核对是否应保留）
- openrouter.json/openrouter_price_catalog: 8/470 行 score 为空（该行在来源榜单上无指标名次，请核对是否应保留）
- 共 77 张真实小榜不足 30 行（均按全量收录，非截断）：arena_image_edit_agentic(24)、arena_image_edit_multi_image_edit_agentic(18)、arena_text_to_image_agentic(28)、arena_text_to_image_english(8)、arena_text_to_image_chinese(8)、arena_text_to_image_russian(8)、arena_video_edit_overall(12)、swe_arena_agent(8)、swe_arena_model(23)、rh_terminal_bench_2(2)、cwe_bench_v2(13)、llmstats_rank_audio(8) 等 77 张
