# misc-bench — 嵌入/检索与其他专项能力榜单 Top 30

- group: `misc-bench`
- 生成时间: 2026-11-13T00:58:45+08:00
- 数据表数: 5；失败来源数: 7

## 总览

| # | 表 ID | 类别 | 来源 | 指标 | 数据日期 | 行数 |
|---|---|---|---|---|---|---|
| 1 | `mteb_eng_mean` | 文本嵌入/检索（MTEB 英文任务均值） | [MTEB / MMTEB Leaderboard](https://huggingface.co/datasets/mteb/results) | Mean task score (0-100) | 2026-11-07 | 30 |
| 2 | `mteb_retrieval_mean` | 文本检索（MTEB Retrieval 任务均值） | [MTEB / MMTEB Leaderboard](https://huggingface.co/datasets/mteb/results) | Mean retrieval score (0-100) | 2026-11-07 | 30 |
| 3 | `tabarena_elo` | 表格机器学习（TabArena Elo） | [TabArena Leaderboard](https://huggingface.co/spaces/TabArena/leaderboard) | Elo (pairwise rating) | 2026-11-06 | 30 |
| 4 | `opennli_overall` | 自然语言推理 NLI（OpenNLI 综合 skill 分） | [OpenNLI Leaderboard](https://huggingface.co/spaces/dleemiller/open-nli-leaderboard) | Skill score (calibrated, 0-100) | 2026-11-09 | 53 |
| 5 | `vbench_t2v_total` | 视频生成（VBench 文生视频总分） | [VBench Leaderboard](https://huggingface.co/spaces/Vchitect/VBench_Leaderboard) | Total Score (%) | 2026-10-19 | 74 |

## 1. 文本嵌入/检索（MTEB 英文任务均值）

- **category_id**: `mteb_eng_mean`
- **来源**: [MTEB / MMTEB Leaderboard](https://huggingface.co/datasets/mteb/results)
- **指标**: Mean task score (0-100)
- **数据日期 (as_of)**: 2026-11-07
- **行数**: 30
- **口径说明**: 聚合口径（可复现）：数据源 dataset mteb/results（8,926,278 行，10 列），经 datasets-server parquet 端点下载 4 个分片后合并。筛选条件：is_public==True 且 score 非空；**剔除速度类任务**（task_name 匹配 GPU/CPU/Speed/Throughput，如 GPUSpeedTask、CPUSpeedTask）——这些任务的 score 是吞吐量(最高约 76860)而非 0–1 质量分，若不剔除会主导均值；并进一步只保留 score 落在 [-0.5, 1.5] 内的记录（剔除越界的非质量指标）。语言过滤：task 的语言列表中包含 'eng-Latn'（英文任务）。算法：对每个模型，取该模型在全部英文任务上的 score 求算术平均（每个 task_name 一行，按 task_name 去重后取均值）；要求该模型覆盖 ≥100 个不同英文任务才进入排名。共 1016 个英文任务参与。分值为 0–100 折算（原始均值 ×100）。注意：这是本任务自算的聚合口径，非 MTEB 官方榜单页面数值，与官网 MMTEB/English v2 分栏不保证逐一一致。列 organization 由 model_name 的命名空间推导。

| Rank | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | BAAI/bge-m3 | BAAI | 77.75 | n_tasks=216; scope=eng-Latn tasks |
| 2 | codefuse-ai/F2LLM-1.7B | codefuse-ai | 69.79 | n_tasks=105; scope=eng-Latn tasks |
| 3 | infly/inf-retriever-v1 | infly | 67.74 | n_tasks=109; scope=eng-Latn tasks |
| 4 | DataScience-UIBK/uibk-embedding-v1 | DataScience-UIBK | 67.69 | n_tasks=107; scope=eng-Latn tasks |
| 5 | jinaai/jina-embeddings-v4 | jinaai | 65.85 | n_tasks=138; scope=eng-Latn tasks |
| 6 | dnotitia/DNA-VL-STEER-2B | dnotitia | 63.27 | n_tasks=173; scope=eng-Latn tasks |
| 7 | BAAI/bge-small-en | BAAI | 63.12 | n_tasks=117; scope=eng-Latn tasks |
| 8 | microsoft/harrier-oss-v1-0.6b | microsoft | 62.3 | n_tasks=171; scope=eng-Latn tasks |
| 9 | LCO-Embedding/LCO-Embedding-Omni-7B | LCO-Embedding | 62.27 | n_tasks=370; scope=eng-Latn tasks |
| 10 | mongodb/voyage-multimodal-3 | mongodb | 61.38 | n_tasks=166; scope=eng-Latn tasks |
| 11 | KaLM-Embedding/KaLM-embedding-multilingual-mini-instruct-v2.5 | KaLM-Embedding | 61.24 | n_tasks=199; scope=eng-Latn tasks |
| 12 | ibm-granite/granite-embedding-english-r2 | ibm-granite | 60.74 | n_tasks=121; scope=eng-Latn tasks |
| 13 | LCO-Embedding/LCO-Embedding-Omni-3B | LCO-Embedding | 60.39 | n_tasks=369; scope=eng-Latn tasks |
| 14 | openai/text-embedding-ada-002 | openai | 59.64 | n_tasks=108; scope=eng-Latn tasks |
| 15 | microsoft/harrier-oss-v1-270m | microsoft | 59.23 | n_tasks=243; scope=eng-Latn tasks |
| 16 | BAAI/bge-large-en | BAAI | 59.18 | n_tasks=143; scope=eng-Latn tasks |
| 17 | infly/inf-retriever-v1-1.5b | infly | 59.12 | n_tasks=111; scope=eng-Latn tasks |
| 18 | ibm-granite/granite-embedding-small-english-r2 | ibm-granite | 58.76 | n_tasks=125; scope=eng-Latn tasks |
| 19 | Qwen/Qwen3-VL-Embedding-2B | Qwen | 58.76 | n_tasks=130; scope=eng-Latn tasks |
| 20 | Haon-Chen/e5-omni-7B | Haon-Chen | 58.43 | n_tasks=299; scope=eng-Latn tasks |
| 21 | BAAI/bge-base-en | BAAI | 57.83 | n_tasks=135; scope=eng-Latn tasks |
| 22 | infgrad/Jasper-Token-Compression-600M | infgrad | 57.71 | n_tasks=183; scope=eng-Latn tasks |
| 23 | IEITYuan/Yuan-embedding-2.0-en | IEITYuan | 57.09 | n_tasks=183; scope=eng-Latn tasks |
| 24 | QuanSun/EVA02-CLIP-bigE-14-plus | QuanSun | 56.08 | n_tasks=132; scope=eng-Latn tasks |
| 25 | Alibaba-NLP/gte-base-en-v1.5 | Alibaba-NLP | 55.93 | n_tasks=105; scope=eng-Latn tasks |
| 26 | Qwen/Qwen3-Embedding-8B | Qwen | 55.3 | n_tasks=264; scope=eng-Latn tasks |
| 27 | QuanSun/EVA02-CLIP-bigE-14 | QuanSun | 55.06 | n_tasks=132; scope=eng-Latn tasks |
| 28 | google/siglip-so400m-patch14-384 | google | 54.73 | n_tasks=181; scope=eng-Latn tasks |
| 29 | encord-team/ebind-audio-vision | encord-team | 54.36 | n_tasks=182; scope=eng-Latn tasks |
| 30 | intfloat/multilingual-e5-large-instruct | intfloat | 54.33 | n_tasks=380; scope=eng-Latn tasks |

## 2. 文本检索（MTEB Retrieval 任务均值）

- **category_id**: `mteb_retrieval_mean`
- **来源**: [MTEB / MMTEB Leaderboard](https://huggingface.co/datasets/mteb/results)
- **指标**: Mean retrieval score (0-100)
- **数据日期 (as_of)**: 2026-11-07
- **行数**: 30
- **口径说明**: 聚合口径（可复现）：数据源 dataset mteb/results 全量 8,926,278 行；筛选 is_public==True 且 score 非空、**剔除速度类任务**（GPU/CPU/Speed/Throughput）并只保留 score∈[-0.5,1.5]，且 task_name 含 'Retrieval'（检索类任务，覆盖全部语言）；算法：对每个模型在全部检索任务上的 score 求算术平均（按 task_name 去重），要求覆盖 ≥20 个不同检索任务才进入排名；共 467 个检索任务参与。分值为 0–100 折算（原始均值 ×100）。本表为自算聚合口径，非 MTEB 官方页面数值。注：另有『多语言任务（language 字段 >1 种语言）』切片，但该切片以语言识别类任务（NordicLangClassification / IndicLangClassification 等）为绝对主体，不构成有意义的检索能力排名，故未单独出表。

| Rank | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | google/gemini-embedding-001 | google | 86.45 | n_tasks=40; scope=Retrieval tasks (all languages) |
| 2 | tencent/KaLM-Embedding-Gemma3-12B-2511 | tencent | 85.88 | n_tasks=21; scope=Retrieval tasks (all languages) |
| 3 | Octen/Octen-Embedding-8B | Octen | 85.6 | n_tasks=31; scope=Retrieval tasks (all languages) |
| 4 | nvidia/llama-embed-nemotron-8b | nvidia | 83.99 | n_tasks=23; scope=Retrieval tasks (all languages) |
| 5 | Qwen/Qwen3-Embedding-8B | Qwen | 80.71 | n_tasks=126; scope=Retrieval tasks (all languages) |
| 6 | mongodb/voyage-3-large | mongodb | 80.13 | n_tasks=21; scope=Retrieval tasks (all languages) |
| 7 | codefuse-ai/F2LLM-v2-14B | codefuse-ai | 77.79 | n_tasks=138; scope=Retrieval tasks (all languages) |
| 8 | google/embeddinggemma-2 | google | 77.41 | n_tasks=48; scope=Retrieval tasks (all languages) |
| 9 | tencent/EVIE-8B | tencent | 77.08 | n_tasks=64; scope=Retrieval tasks (all languages) |
| 10 | codefuse-ai/F2LLM-v2-8B | codefuse-ai | 76.82 | n_tasks=139; scope=Retrieval tasks (all languages) |
| 11 | tencent/EVIE-4.5B | tencent | 76.72 | n_tasks=64; scope=Retrieval tasks (all languages) |
| 12 | webAI-Official/webAI-ColVec1.1-8b | webAI-Official | 76.34 | n_tasks=64; scope=Retrieval tasks (all languages) |
| 13 | mongodb/voyage-multilingual-2 | mongodb | 76.26 | n_tasks=23; scope=Retrieval tasks (all languages) |
| 14 | ICT-TIME-and-Querit/ICT-TIME-and-Querit-embedding-v1 | ICT-TIME-and-Querit | 76.24 | n_tasks=45; scope=Retrieval tasks (all languages) |
| 15 | Qwen/Qwen3-Embedding-4B | Qwen | 76.18 | n_tasks=126; scope=Retrieval tasks (all languages) |
| 16 | mongodb/voyage-3 | mongodb | 75.98 | n_tasks=46; scope=Retrieval tasks (all languages) |
| 17 | mongodb/voyage-3.5 | mongodb | 75.35 | n_tasks=28; scope=Retrieval tasks (all languages) |
| 18 | codefuse-ai/F2LLM-v2-4B | codefuse-ai | 75.12 | n_tasks=139; scope=Retrieval tasks (all languages) |
| 19 | BidirLM/BidirLM-1B-Embedding | BidirLM | 75.05 | n_tasks=23; scope=Retrieval tasks (all languages) |
| 20 | vultr/VultronRetrieverPrime-Qwen3.5-8B | vultr | 74.87 | n_tasks=64; scope=Retrieval tasks (all languages) |
| 21 | jinaai/jina-embeddings-v5-text-small | jinaai | 74.85 | n_tasks=112; scope=Retrieval tasks (all languages) |
| 22 | vultr/VultronRetrieverCore-Qwen3.5-4.5B | vultr | 74.61 | n_tasks=63; scope=Retrieval tasks (all languages) |
| 23 | ICT-TIME-and-Querit/BOOM_4B_v1 | ICT-TIME-and-Querit | 74.48 | n_tasks=69; scope=Retrieval tasks (all languages) |
| 24 | ai-sage/Giga-Embeddings-instruct-10B-A1.8B-0826 | ai-sage | 74.47 | n_tasks=53; scope=Retrieval tasks (all languages) |
| 25 | Cohere/Cohere-embed-multilingual-v3.0 | Cohere | 74.15 | n_tasks=66; scope=Retrieval tasks (all languages) |
| 26 | webAI-Official/webAI-ColVec1.1-4b | webAI-Official | 74.12 | n_tasks=64; scope=Retrieval tasks (all languages) |
| 27 | BidirLM/BidirLM-1.7B-Embedding | BidirLM | 74.02 | n_tasks=23; scope=Retrieval tasks (all languages) |
| 28 | DataScience-UIBK/Argus-Colqwen3.5-9b-v0 | DataScience-UIBK | 73.78 | n_tasks=62; scope=Retrieval tasks (all languages) |
| 29 | DataScience-UIBK/Argus-Colqwen3.5-9b-v0-bf16 | DataScience-UIBK | 73.77 | n_tasks=62; scope=Retrieval tasks (all languages) |
| 30 | DataScience-UIBK/Argus-Colqwen3.5-4b-v0 | DataScience-UIBK | 73.75 | n_tasks=62; scope=Retrieval tasks (all languages) |

## 3. 表格机器学习（TabArena Elo）

- **category_id**: `tabarena_elo`
- **来源**: [TabArena Leaderboard](https://huggingface.co/spaces/TabArena/leaderboard)
- **指标**: Elo (pairwise rating)
- **数据日期 (as_of)**: 2026-11-06
- **行数**: 30
- **口径说明**: 来源：Space 仓库内公开 CSV data/entrants_models/imputation_yes/splits_all/tasks_all/datasets_all/website_leaderboard.csv（Space lastModified 2026-11-06，现役榜）。口径：entrants=models（仅基础模型，不含 open/llm/api 组合池），imputation=yes，splits=all，tasks=all，datasets=all。排名按 Elo 降序自行编号（榜单自身另有 Rank 列，该列含义为平均排名而非本表顺序）。Elo 是对参与模型两两比较得出的评分，因此不同 entrants 池不可直接横向比较。

| Rank | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Kumo-Tabular (default) | NVIDIA | 1971.0 | elo_ci_95_band=+160/-99; improvability_pct=4.57; type=Foundation Model; hardware=GPU; verified=True |
| 2 | LimiX-2 (default) | Stable AI & Tsinghua University | 1959.0 | elo_ci_95_band=+130/-83; improvability_pct=3.479; type=Foundation Model; hardware=GPU; verified=True |
| 3 | Kumo-Tabular-Medium (default) | NVIDIA | 1909.0 | elo_ci_95_band=+107/-76; improvability_pct=6.057; type=Foundation Model; hardware=GPU; verified=True |
| 4 | Seldon (default) | Neuralk-AI | 1903.0 | elo_ci_95_band=+154/-100; improvability_pct=5.437; type=Foundation Model; hardware=GPU; verified=True |
| 5 | TabPFN-3.5 (default) | Prior Labs | 1868.0 | elo_ci_95_band=+98/-65; improvability_pct=7.691; type=Foundation Model; hardware=GPU; verified=True |
| 6 | Seldon-Mini (default) | Neuralk-AI | 1819.0 | elo_ci_95_band=+86/-65; improvability_pct=8.39; type=Foundation Model; hardware=GPU; verified=True |
| 7 | Kumo-Tabular-Small (default) | NVIDIA | 1803.0 | elo_ci_95_band=+79/-55; improvability_pct=9.04; type=Foundation Model; hardware=GPU; verified=True |
| 8 | TabFM (default) | Google Research | 1790.0 | elo_ci_95_band=+100/-98; improvability_pct=6.706; type=Foundation Model; hardware=GPU; verified=True |
| 9 | Causilo (default) | Nums AI | 1786.0 | elo_ci_95_band=+80/-49; improvability_pct=9.207; type=Foundation Model; hardware=GPU; verified=True |
| 10 | TabPFN-3.5-Fast (default) | Prior Labs | 1780.0 | elo_ci_95_band=+87/-55; improvability_pct=9.094; type=Foundation Model; hardware=GPU; verified=True |
| 11 | Mitra-v2 (default) | Amazon | 1769.0 | elo_ci_95_band=+93/-67; improvability_pct=8.499; type=Foundation Model; hardware=GPU; verified=True |
| 12 | EXAONE-Tabular (default) | LG AI Research | 1748.0 | elo_ci_95_band=+69/-49; improvability_pct=9.798; type=Foundation Model; hardware=GPU; verified=True |
| 13 | TabAbax (default) | TabAbax | 1674.0 | elo_ci_95_band=+73/-59; improvability_pct=11.272; type=Foundation Model; hardware=GPU; verified=True |
| 14 | TabPFN-3 (default) | Prior Labs | 1631.0 | elo_ci_95_band=+60/-47; improvability_pct=11.825; type=Foundation Model; hardware=GPU; verified=True |
| 15 | Xiaomi-TabLDM (default) | Xiaomi | 1590.0 | elo_ci_95_band=+58/-55; improvability_pct=12.306; type=Foundation Model; hardware=GPU; verified=True |
| 16 | TabPFN-2.6 (default) | Prior Labs | 1583.0 | elo_ci_95_band=+50/-38; improvability_pct=13.089; type=Foundation Model; hardware=GPU; verified=True |
| 17 | TabICLv2 (default) | Inria | 1568.0 | elo_ci_95_band=+54/-51; improvability_pct=12.58; type=Foundation Model; hardware=GPU; verified=True |
| 18 | RealTabPFN-2.5 (tuned + ensembled) | Prior Labs | 1567.0 | elo_ci_95_band=+55/-44; improvability_pct=12.809; type=Foundation Model; hardware=GPU; verified=True |
| 19 | TabH2O (default) | H2O.ai | 1566.0 | elo_ci_95_band=+51/-52; improvability_pct=13.213; type=Foundation Model; hardware=GPU; verified=True |
| 20 | RealTabPFN-2.5 (tuned) | Prior Labs | 1533.0 | elo_ci_95_band=+50/-42; improvability_pct=13.477; type=Foundation Model; hardware=GPU; verified=True |
| 21 | TabDPT-1.3 (default) | Layer 6 AI | 1522.0 | elo_ci_95_band=+59/-39; improvability_pct=14.313; type=Foundation Model; hardware=GPU; verified=True |
| 22 | TabM-A (tuned + ensembled) | Yandex Research | 1517.0 | elo_ci_95_band=+35/-30; improvability_pct=14.862; type=Neural Network; hardware=GPU; verified=True |
| 23 | RealTabPFN-2.5 (default) | Prior Labs | 1504.0 | elo_ci_95_band=+49/-39; improvability_pct=14.036; type=Foundation Model; hardware=GPU; verified=True |
| 24 | FTFM (default) | University of Technology Nuremberg | 1492.0 | elo_ci_95_band=+94/-99; improvability_pct=13.473; type=Foundation Model; hardware=GPU; verified=True |
| 25 | RealMLP (tuned + ensembled) | University of Stuttgart & Inria | 1481.0 | elo_ci_95_band=+41/-42; improvability_pct=15.168; type=Neural Network; hardware=GPU; verified=True |
| 26 | TabDPT-Turbo (default) | Layer 6 AI | 1437.0 | elo_ci_95_band=+50/-42; improvability_pct=16.184; type=Foundation Model; hardware=GPU |
| 27 | TabDPT (tuned + ensembled) | Layer 6 AI | 1435.0 | elo_ci_95_band=+52/-46; improvability_pct=16.039; type=Foundation Model; hardware=GPU; verified=True |
| 28 | TabM (tuned + ensembled) | Yandex Research | 1427.0 | elo_ci_95_band=+43/-35; improvability_pct=16.289; type=Neural Network; hardware=GPU; verified=True |
| 29 | MLP-A (tuned + ensembled) | Yandex Research | 1427.0 | elo_ci_95_band=+32/-30; improvability_pct=16.413; type=Neural Network; hardware=GPU; verified=True |
| 30 | LightPFN (default) | — | 1426.0 | elo_ci_95_band=+49/-53; improvability_pct=16.243; type=Foundation Model; hardware=GPU; verified=True |

## 4. 自然语言推理 NLI（OpenNLI 综合 skill 分）

- **category_id**: `opennli_overall`
- **来源**: [OpenNLI Leaderboard](https://huggingface.co/spaces/dleemiller/open-nli-leaderboard)
- **指标**: Skill score (calibrated, 0-100)
- **数据日期 (as_of)**: 2026-11-09
- **行数**: 53
- **口径说明**: 来源：静态 Space 的 data/board.json（edition 0.2.8，updated=2026-11-09，现役榜）。口径：44 个数据集（sets）覆盖 4 大类 ['NLI', 'Reasoning', 'Grounding', 'Domain']；skill_method=brier_calibrated，即对原始准确率做校准后的 skill 分数（overall 字段）。排名按 overall 降序自行编号（该榜页面未提供显式 rank 字段）。污染处理规则：flagged cells: min(raw, mean(z-score, kNN-3) imputation from clean cells); sets with < 8 clean models dropped。榜单全部 53 个模型，本表收录前 53 个。

| Rank | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | AbsoluteZero-nli-4b | dleemiller | 83.72 | arch=Qwen3.5; params_approx=4205766656; dataset_mean=83.94; nli=84.24; source=run |
| 2 | finecat-nli-v2-xl | dleemiller | 82.63 | arch=ModernBERT; params_approx=1031269123; dataset_mean=82.78; nli=83.07; source=run |
| 3 | AbsoluteZero-nli-2b | dleemiller | 82.62 | arch=Qwen3.5; params_approx=1881837376; dataset_mean=82.86; nli=82.46; source=run |
| 4 | finecat-nli-ultra-l | dleemiller | 82.13 | arch=UltraBERT; params_approx=377540611; dataset_mean=82.3; nli=82.27; source=run |
| 5 | finecat-nli-dbv3-l | dleemiller | 81.99 | arch=DeBERTa-v3; params_approx=435064835; dataset_mean=82.12; nli=83.9; source=run |
| 6 | finecat-nli-v2-l | dleemiller | 81.82 | arch=ModernBERT; params_approx=395834371; dataset_mean=82.0; nli=81.88; source=run |
| 7 | finecat-nli-ultra-m | dleemiller | 79.6 | arch=UltraBERT; params_approx=151034883; dataset_mean=79.74; nli=79.08; source=run |
| 8 | finecat-nli-v2-m | dleemiller | 79.42 | arch=ModernBERT; params_approx=149607171; dataset_mean=79.63; nli=78.36; source=run |
| 9 | finecat-nli-dbv3-m | dleemiller | 79.38 | arch=DeBERTa-v3; params_approx=184424451; dataset_mean=79.53; nli=80.47; source=run |
| 10 | pplx-decider-flash-v1.2 | perplexity-ai | 77.79 | arch=Qwen3.5; params_approx=4539265536; dataset_mean=77.89; nli=79.08; source=run |
| 11 | d3-mini | vllm-sr | 77.71 | arch=Qwen3.5; params_approx=4539265536; dataset_mean=77.55; nli=79.42; source=run |
| 12 | finecat-nli-v2-s | dleemiller | 76.93 | arch=ModernBERT; params_approx=68408835; dataset_mean=77.14; nli=75.7; source=run |
| 13 | finecat-nli-dbv3-s | dleemiller | 76.64 | arch=DeBERTa-v3; params_approx=70831107; dataset_mean=76.79; nli=76.97; source=run |
| 14 | finecat-nli-l | dleemiller | 72.94 | arch=ModernBERT; params_approx=395834371; dataset_mean=73.13; nli=77.64; source=run |
| 15 | deberta-base-long-nli | tasksource | 72.84 | arch=DeBERTa-v3; params_approx=184424451; dataset_mean=72.61; nli=75.83; source=run |
| 16 | ModernBERT-large-nli | tasksource | 72.52 | arch=ModernBERT; params_approx=395834371; dataset_mean=72.49; nli=75.11; source=run |
| 17 | finecat-nli-v2-xs | dleemiller | 72.33 | arch=ModernBERT; params_approx=32032131; dataset_mean=72.61; nli=71.34; source=run |
| 18 | d1-3B | LiquidAI | 70.4 | arch=LFM2.5; params_approx=3123483888; dataset_mean=70.84; nli=74.67; source=run |
| 19 | finecat-nli-v2-xxs | dleemiller | 68.84 | arch=ModernBERT; params_approx=16864003; dataset_mean=69.21; nli=66.8; source=run |
| 20 | ModernCE-large-nli | dleemiller | 67.84 | arch=ModernBERT; params_approx=395834371; dataset_mean=68.28; nli=72.43; source=run |
| 21 | finecat-nli-m | dleemiller | 67.8 | arch=ModernBERT; params_approx=149607171; dataset_mean=68.04; nli=73.69; source=run |
| 22 | UltraBERT-150M-nli | tasksource | 67.68 | arch=UltraBERT; params_approx=151034883; dataset_mean=67.33; nli=75.35; source=run |
| 23 | DeBERTa-v3-large-mnli-fever-anli-ling-wanli | MoritzLaurer | 67.67 | arch=DeBERTa-v3; params_approx=435065347; dataset_mean=67.89; nli=79.54; source=run |
| 24 | ModernBERT-base-nli | tasksource | 67.23 | arch=ModernBERT; params_approx=149607171; dataset_mean=67.34; nli=71.3; source=run |
| 25 | deberta-small-long-nli | tasksource | 64.72 | arch=DeBERTa-v3; params_approx=141897219; dataset_mean=64.67; nli=69.79; source=run |
| 26 | deberta-v3-large-tasksource-nli | sileod | 63.44 | arch=DeBERTa-v3; params_approx=435065347; dataset_mean=63.52; nli=76.12; source=run |
| 27 | albert-xxlarge-v2-snli_mnli_fever_anli_R1_R2_R3-nli | ynie | 62.76 | arch=ALBERT; params_approx=222607875; dataset_mean=63.16; nli=74.35; source=run |
| 28 | ModernCE-base-nli | dleemiller | 62.73 | arch=ModernBERT; params_approx=149607171; dataset_mean=63.2; nli=68.35; source=run |
| 29 | deberta-v3-base-tasksource-nli | sileod | 62.13 | arch=DeBERTa-v3; params_approx=184424963; dataset_mean=62.4; nli=73.22; source=run |
| 30 | DeBERTa-v3-base-mnli-fever-anli | MoritzLaurer | 61.61 | arch=DeBERTa-v3; params_approx=184424963; dataset_mean=62.11; nli=72.73; source=run |
| 31 | deberta-v3-xsmall-tasksource-nli | sileod | 61.42 | arch=DeBERTa-v3; params_approx=70831107; dataset_mean=61.38; nli=67.91; source=run |
| 32 | bart-large-snli_mnli_fever_anli_R1_R2_R3-nli | ynie | 60.9 | arch=BART; params_approx=407344131; dataset_mean=61.38; nli=72.74; source=run |
| 33 | deberta-v2-xlarge-mnli | microsoft | 60.26 | arch=DeBERTa-v2; params_approx=886958595; dataset_mean=60.76; nli=70.35; source=run |
| 34 | deberta-v2-xxlarge-mnli | microsoft | 59.86 | arch=DeBERTa-v2; params_approx=1566915075; dataset_mean=60.39; nli=71.23; source=run |
| 35 | nli-deberta-v3-large | cross-encoder | 59.1 | arch=DeBERTa-v3; params_approx=435065347; dataset_mean=59.44; nli=69.62; source=run |
| 36 | deberta-xlarge-mnli | microsoft | 59.03 | arch=DeBERTa; params_approx=758856707; dataset_mean=59.47; nli=68.74; source=run |
| 37 | deberta-large-mnli | microsoft | 58.98 | arch=DeBERTa; params_approx=406215683; dataset_mean=59.44; nli=67.95; source=run |
| 38 | electra-large-discriminator-snli_mnli_fever_anli_R1_R2_R3-nli | ynie | 58.87 | arch=ELECTRA; params_approx=335144963; dataset_mean=59.42; nli=70.97; source=run |
| 39 | roberta-large-snli_mnli_fever_anli_R1_R2_R3-nli | ynie | 58.81 | arch=RoBERTa; params_approx=356412419; dataset_mean=59.24; nli=72.78; source=run |
| 40 | bart-large-mnli | facebook | 58.27 | arch=BART; params_approx=407344133; dataset_mean=58.71; nli=66.2; source=run |
| 41 | nli-deberta-v3-base | cross-encoder | 55.99 | arch=DeBERTa-v3; params_approx=184424963; dataset_mean=56.34; nli=66.93; source=run |
| 42 | DeBERTa-v3-base-mnli | MoritzLaurer | 55.39 | arch=DeBERTa-v3; params_approx=184424963; dataset_mean=55.76; nli=66.3; source=run |
| 43 | roberta-large-mnli | FacebookAI | 55.07 | arch=RoBERTa; params_approx=356412419; dataset_mean=55.5; nli=65.07; source=run |
| 44 | distilbart-mnli-12-3 | valhalla | 54.71 | arch=BART; params_approx=256174083; dataset_mean=55.14; nli=64.63; source=run |
| 45 | EttinX-nli-s | dleemiller | 54.68 | arch=ModernBERT; params_approx=68408835; dataset_mean=55.0; nli=64.13; source=run |
| 46 | nli-deberta-base | cross-encoder | 53.41 | arch=DeBERTa; params_approx=139195139; dataset_mean=53.74; nli=63.97; source=run |
| 47 | nli-deberta-v3-xsmall | cross-encoder | 53.01 | arch=DeBERTa-v3; params_approx=70831619; dataset_mean=53.34; nli=64.27; source=run |
| 48 | EttinX-nli-xs | dleemiller | 52.78 | arch=ModernBERT; params_approx=32032131; dataset_mean=53.04; nli=60.53; source=run |
| 49 | nli-deberta-v3-small | cross-encoder | 52.58 | arch=DeBERTa-v3; params_approx=141897731; dataset_mean=52.96; nli=63.53; source=run |
| 50 | nli-roberta-base | cross-encoder | 51.54 | arch=RoBERTa; params_approx=124648453; dataset_mean=51.84; nli=62.84; source=run |
| 51 | nli-MiniLM2-L6-H768 | cross-encoder | 51.26 | arch=RoBERTa; params_approx=82121221; dataset_mean=51.64; nli=62.34; source=run |
| 52 | EttinX-nli-xxs | dleemiller | 50.1 | arch=ModernBERT; params_approx=16864003; dataset_mean=50.4; nli=58.78; source=run |
| 53 | nli-distilroberta-base | cross-encoder | 48.99 | arch=RoBERTa; params_approx=82121221; dataset_mean=49.4; nli=60.22; source=run |

## 5. 视频生成（VBench 文生视频总分）

- **category_id**: `vbench_t2v_total`
- **来源**: [VBench Leaderboard](https://huggingface.co/spaces/Vchitect/VBench_Leaderboard)
- **指标**: Total Score (%)
- **数据日期 (as_of)**: 2026-10-19
- **行数**: 74
- **口径说明**: 来源：Space 的 Gradio 接口 POST https://vchitect-vbench-leaderboard.hf.space/run/get_baseline_df（无参数），返回 Dataframe；排名按该表 Total Score 降序自行编号（榜单页面按字母序展示，无显式 rank 列）。as_of 取本表收录行中最大的 Date 字段（榜内模型提交/评测日期），即 2026-10-19。现役榜：Space lastModified 2026-04-01，但表内存在 2026 年提交记录，仍接受新提交。认证等级含义：🥇 Gold=建模与评测均由 VBench 团队完成；🥈 Silver=合作方采样、VBench 团队评测；🥉 Bronze=模型方自行采样、VBench 团队评测。该表为 VBench 1.0 文生视频（T2V）主榜，含 16 个细粒度维度列，本表仅保留总分及少量汇总列于 extra。本表收录 74 行（榜单全表 74 行）。

| Rank | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | HiDream-O1-Video | HiDream.ai | 89.74 | certification=🥈 Silver; sampled_by=HiDream.ai; evaluated_by=VBench Team; date=2026-08-07; quality_score=89.43%; semantic_score=90.99% |
| 2 | Vivy-R-Vision-3B | User Upload | 89.69 | certification=🥈 Silver; sampled_by=User Upload; evaluated_by=VBench Team; date=2026-10-19; quality_score=89.37%; semantic_score=90.98% |
| 3 | IPOW | IPOW | 88.26 | certification=🥈 Silver; sampled_by=IPOW; evaluated_by=VBench Team; date=2025-08-06; quality_score=87.83%; semantic_score=90.01% |
| 4 | Vidu Q1 (2025-04-17) | ShengShu Team | 87.41 | certification=🥈 Silver; sampled_by=ShengShu Team; evaluated_by=VBench Team; date=2025-04-21; quality_score=87.28%; semantic_score=87.94% |
| 5 | IPOC (2025-04-14) | IPOC Team | 86.57 | certification=🥈 Silver; sampled_by=IPOC Team; evaluated_by=VBench Team; date=2025-04-14; quality_score=87.00%; semantic_score=84.84% |
| 6 | JT3.5 | JiuTianCV | 86.47 | certification=🥈 Silver; sampled_by=JiuTianCV; evaluated_by=VBench Team; date=2025-07-30; quality_score=87.04%; semantic_score=84.19% |
| 7 | Wan2.1 (2025-02-24) | Wan Team | 86.22 | certification=🥈 Silver; sampled_by=Wan Team; evaluated_by=VBench Team; date=2025-02-24; quality_score=86.67%; semantic_score=84.44% |
| 8 | IPOC | IPOC Team | 85.71 | certification=🥈 Silver; sampled_by=IPOC Team; evaluated_by=VBench Team; date=2025-02-28; quality_score=86.12%; semantic_score=84.09% |
| 9 | MiracleVision V5 | MVV Team | 85.23 | certification=🥈 Silver; sampled_by=MVV Team; evaluated_by=VBench Team; date=2025-01-21; quality_score=86.68%; semantic_score=79.43% |
| 10 | Veo 3 | VBench Team | 85.06 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2025-08-06; quality_score=85.70%; semantic_score=82.49% |
| 11 | LanDiff | LanDiff Team | 84.87 | certification=🥈 Silver; sampled_by=LanDiff Team; evaluated_by=VBench Team; date=2025-08-06; quality_score=85.41%; semantic_score=82.72% |
| 12 | Wan2.1 | Wan Team | 84.7 | certification=🥈 Silver; sampled_by=Wan Team; evaluated_by=VBench Team; date=2025-01-08; quality_score=85.64%; semantic_score=80.95% |
| 13 | Open-Sora-2.0 (2025-03-18) | Open-Sora Team | 84.34 | certification=🥈 Silver; sampled_by=Open-Sora Team; evaluated_by=VBench Team; date=2025-03-31; quality_score=85.40%; semantic_score=80.12% |
| 14 | Sora | VBench Team | 84.28 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2025-01-14; quality_score=85.51%; semantic_score=79.35% |
| 15 | CausVid(2025-01-02 5s) | CausVid Team | 84.27 | certification=🥈 Silver; sampled_by=CausVid Team; evaluated_by=VBench Team; date=2025-01-02; quality_score=85.65%; semantic_score=78.75% |
| 16 | Wan2.1-T2V-1.3B | Wan Team | 84.26 | certification=🥈 Silver; sampled_by=Wan Team; evaluated_by=VBench Team; date=2025-03-13; quality_score=85.30%; semantic_score=80.09% |
| 17 | Wan2.2-T2V-A14B (Qwen prompt-optimized) | VBench Team | 84.23 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2026-02-18; quality_score=85.42%; semantic_score=79.50% |
| 18 | CausVid | CausVid Team | 83.88 | certification=🥈 Silver; sampled_by=CausVid Team; evaluated_by=VBench Team; date=2024-12-07; quality_score=85.21%; semantic_score=78.57% |
| 19 | Wan2.1-T2V-14B | VBench Team | 83.69 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2025-07-25; quality_score=85.59%; semantic_score=76.11% |
| 20 | Luma | VBench Team | 83.61 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2025-01-14; quality_score=83.47%; semantic_score=84.17% |
| 21 | Hunyuan Video (2025-05-22) | VBench Team | 83.43 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2025-05-22; quality_score=85.07%; semantic_score=76.88% |
| 22 | EasyAnimateV5.1 | EasyAnimate Team | 83.42 | certification=🥈 Silver; sampled_by=EasyAnimate Team; evaluated_by=VBench Team; date=2025-01-22; quality_score=85.03%; semantic_score=77.01% |
| 23 | MiniMax-Video-01 | VBench Team | 83.41 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-10-01; quality_score=84.85%; semantic_score=77.65% |
| 24 | Kling 1.6 | VBench Team | 83.4 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2025-05-08; quality_score=85.00%; semantic_score=76.99% |
| 25 | STIV (Apple) | Apple Team | 83.35 | certification=🥈 Silver; sampled_by=Apple Team; evaluated_by=VBench Team; date=2024-12-19; quality_score=84.80%; semantic_score=77.57% |
| 26 | Wan2.1-T2V-1.3B (2025-05-03) | VBench Team | 83.31 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2025-05-03; quality_score=85.23%; semantic_score=75.65% |
| 27 | AccVideo | AccVideo Team | 83.28 | certification=🥈 Silver; sampled_by=AccVideo Team; evaluated_by=VBench Team; date=2025-03-31; quality_score=84.58%; semantic_score=78.06% |
| 28 | HunyuanVideo (Open-Source Version) | VBench Team | 83.24 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-12-16; quality_score=85.09%; semantic_score=75.82% |
| 29 | Wan2.2-T2V-A14B (w/o prompt-optimized) | VBench Team | 82.61 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2026-02-18; quality_score=85.03%; semantic_score=72.92% |
| 30 | Gen-3 (2024-07) | VBench Team | 82.32 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-07-25; quality_score=84.11%; semantic_score=75.17% |
| 31 | Vchitect-2.0 (VEnhancer) | VBench Team | 82.24 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-09-20; quality_score=83.54%; semantic_score=77.06% |
| 32 | CogVideoX1.5-5B (5s SAT prompt-optimized) | VBench Team | 82.17 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-11-15; quality_score=82.78%; semantic_score=79.76% |
| 33 | CogVideoX1.5-5B | VBench Team | 82.01 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2025-04-21; quality_score=82.72%; semantic_score=79.17% |
| 34 | Jimeng | VBench Team | 81.97 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-11-15; quality_score=83.29%; semantic_score=76.69% |
| 35 | RepVideo | VBench Team | 81.94 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2025-01-16; quality_score=82.70%; semantic_score=78.91% |
| 36 | CogVideoX-5B (Diffusers) | VBench Team | 81.91 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2025-03-04; quality_score=83.05%; semantic_score=77.33% |
| 37 | Vidu | VBench Team | 81.89 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-11-15; quality_score=83.85%; semantic_score=74.04% |
| 38 | Kling (2024-07 high-performance mode) | VBench Team | 81.85 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-08-01; quality_score=83.39%; semantic_score=75.68% |
| 39 | Step-Video-T2V | VBench Team | 81.83 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2025-03-13; quality_score=84.46%; semantic_score=71.28% |
| 40 | MAGI-T2V-24B-distill | VBench Team | 81.83 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2025-08-06; quality_score=84.69%; semantic_score=70.37% |
| 41 | Open-Sora-2.0 | Open-Sora Team | 81.71 | certification=🥈 Silver; sampled_by=Open-Sora Team; evaluated_by=VBench Team; date=2025-03-14; quality_score=82.10%; semantic_score=80.14% |
| 42 | CogVideoX-5B (SAT prompt-optimized) | VBench Team | 81.61 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-09-02; quality_score=82.75%; semantic_score=77.04% |
| 43 | Vchitect-2.0-2B | VBench Team | 81.57 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-09-16; quality_score=82.51%; semantic_score=77.79% |
| 44 | CogVideoX-2B (Diffusers) | VBench Team | 81.55 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2025-03-03; quality_score=82.48%; semantic_score=77.81% |
| 45 | CogVideoX-2B (SAT prompt-optimized) | VBench Team | 80.91 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-08-19; quality_score=82.18%; semantic_score=75.83% |
| 46 | Pika-1.0 (2024-06) | VBench Team | 80.69 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-07-29; quality_score=82.92%; semantic_score=71.77% |
| 47 | Gen-2 (2023-12) | VBench Team | 80.58 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-01-19; quality_score=82.47%; semantic_score=73.03% |
| 48 | VideoCrafter-2.0 | VBench Team | 80.44 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-04-19; quality_score=82.20%; semantic_score=73.42% |
| 49 | Pika Beta (2023-12) | VBench Team | 80.4 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-01-19; quality_score=82.68%; semantic_score=71.26% |
| 50 | AnimateDiff-V2 | VBench Team | 80.27 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-06-03; quality_score=82.90%; semantic_score=69.75% |
| 51 | Mochi-1 | VBench Team | 80.13 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-11-07; quality_score=82.64%; semantic_score=70.08% |
| 52 | LTX-Video (5s 768×512) | VBench Team | 80.0 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-12-02; quality_score=82.30%; semantic_score=70.79% |
| 53 | OpenSora V1.2 (8s) | VBench Team | 79.76 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-09-02; quality_score=81.35%; semantic_score=73.39% |
| 54 | VideoCrafter-1.0 | VBench Team | 79.72 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-01-19; quality_score=81.59%; semantic_score=72.22% |
| 55 | AnimateLCM | VBench Team | 79.42 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-06-28; quality_score=82.36%; semantic_score=67.65% |
| 56 | LTX-2 (Diffusers) (w/o prompt-optimized) | VBench Team | 79.35 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2026-02-04; quality_score=84.10%; semantic_score=60.34% |
| 57 | Show-1 | VBench Team | 78.93 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-01-19; quality_score=80.42%; semantic_score=72.98% |
| 58 | OpenSoraPlan V1.1 | VBench Team | 78.0 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-07-17; quality_score=80.91%; semantic_score=66.38% |
| 59 | MAGI-T2V-4.5B-distill | VBench Team | 77.92 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2025-06-10; quality_score=80.98%; semantic_score=65.68% |
| 60 | AnimateDiff-V1 | VBench Team | 77.46 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-08-02; quality_score=80.24%; semantic_score=66.32% |
| 61 | HiGen | VBench Team | 77.34 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-06-20; quality_score=80.35%; semantic_score=65.27% |
| 62 | Latte-1 | VBench Team | 77.29 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-06-05; quality_score=79.72%; semantic_score=67.58% |
| 63 | OpenSoraPlan V1.3 | VBench Team | 77.23 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-11-07; quality_score=80.14%; semantic_score=65.62% |
| 64 | LaVie-Interpolation | VBench Team | 77.11 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-02-17; quality_score=79.06%; semantic_score=69.28% |
| 65 | LaVie | VBench Team | 77.08 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2023-11-23; quality_score=78.78%; semantic_score=70.31% |
| 66 | InstructVideo (ModelScope) | VBench Team | 76.61 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-07-09; quality_score=81.56%; semantic_score=56.81% |
| 67 | OpenSoraPlan V1.2 | VBench Team | 75.98 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-10-29; quality_score=81.51%; semantic_score=53.88% |
| 68 | Open-Sora | VBench Team | 75.91 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-04-20; quality_score=78.82%; semantic_score=64.28% |
| 69 | ModelScope | VBench Team | 75.75 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2023-11-23; quality_score=78.05%; semantic_score=66.54% |
| 70 | OpenSora V1.1 | VBench Team | 75.66 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-07-17; quality_score=77.74%; semantic_score=67.36% |
| 71 | TF-T2V | VBench Team | 75.38 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-06-20; quality_score=80.05%; semantic_score=56.69% |
| 72 | VideoCrafter-0.9 | VBench Team | 73.02 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2023-11-23; quality_score=74.91%; semantic_score=65.46% |
| 73 | Mira | VBench Team | 71.87 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-07-17; quality_score=78.78%; semantic_score=44.21% |
| 74 | CogVideo | VBench Team | 67.01 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2023-11-23; quality_score=72.06%; semantic_score=46.83% |

## 失败 / 不可用来源

| 来源 | URL | 原因 |
|---|---|---|
| VBench Leaderboard (T2V Quality 子榜) | [https://huggingface.co/spaces/Vchitect/VBench_Leaderboard](https://huggingface.co/spaces/Vchitect/VBench_Leaderboard) | 该子榜仅 10 行（不足 30），且无 Date 列，内容为 Sora/Gen-2/Pika/LaVie 等 2023–2024 年早期模型，属历史遗留子表，不构成可交付 Top30，故未单独出表。 |
| Berkeley Function Calling Leaderboard (BFCL) 排行榜数据 | [https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard](https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard) | 该 HF dataset 只含**测试题目**（BFCL_v3_*.json、possible_answer/、multi_turn_func_doc/ 等），不含任何模型的得分/排名字段；datasets-server /splits 返回 500，/info 亦 500。榜单得分数据托管在 gorilla.cs.berkeley.edu 网页（非 HF 数据集），本任务只取 HF 公开数据，故记为取不到。 |
| GAIA Leaderboard | [https://huggingface.co/spaces/gaia-benchmark/leaderboard](https://huggingface.co/spaces/gaia-benchmark/leaderboard) | Gradio /gradio_api/info 可用，但端点只有 /refresh、/add_new_eval、/_check_login_status；README 标注 hf_oauth: true（需登录态），排行榜表格通过需鉴权的读取路径加载，公开无 token 调用取不到榜单行数据。另：Space lastModified 2026-05-03。 |
| galileo-ai/agent-leaderboard (Agent 能力) | [https://huggingface.co/datasets/galileo-ai/agent-leaderboard](https://huggingface.co/datasets/galileo-ai/agent-leaderboard) | 该 dataset 的 15 个 config 全部是**评测题目集**（conversation/tools/n_turns 等字段，无分数列），并非排行榜得分表；无法据此产出 Top30 排名。 |
| hf-vision/object_detection_leaderboard（目标检测） | [https://huggingface.co/spaces/hf-vision/object_detection_leaderboard](https://huggingface.co/spaces/hf-vision/object_detection_leaderboard) | Gradio 端点仅 /request_model（用于提交模型请求），无返回排行榜数据的端点；榜单表格是页面内嵌的静态 HTML，/info 与 /gradio_api/info 均无对应数据端点。另：Space lastModified 2024-07-16，已停更。 |
| Real-TSF/TIME-leaderboard（时序预测） | [https://huggingface.co/spaces/Real-TSF/TIME-leaderboard](https://huggingface.co/spaces/Real-TSF/TIME-leaderboard) | Space 为 Docker SDK，公开域名 time-benchmark-time-1-0-leaderboard.hf.space 与 real-tsf-time-1-0-leaderboard.hf.space 的 /、/info、/gradio_api/info 均返回 404，无公开取数入口。 |
| vbench_leaderboard_submission (VBench 原始 CSV 数据) | [https://huggingface.co/datasets/Vchitect/vbench_leaderboard_submission](https://huggingface.co/datasets/Vchitect/vbench_leaderboard_submission) | 该 dataset 需鉴权（API 与 resolve 路径均返回 401 Unauthorized），无私有 token 无法下载。已改用同内容的公开 Gradio 端点 /run/get_baseline_df 取数（本表数据即来自该端点）。 |
