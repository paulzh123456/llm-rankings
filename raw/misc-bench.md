# misc-bench — 嵌入/检索与其他专项能力榜单 Top 30

- group: `misc-bench`
- 生成时间: 2026-12-08T13:54:15+08:00
- 数据表数: 5；失败来源数: 7

## 总览

| # | 表 ID | 类别 | 来源 | 指标 | 数据日期 | 行数 |
|---|---|---|---|---|---|---|
| 1 | `mteb_eng_mean` | 文本嵌入/检索（MTEB 英文任务均值） | [MTEB / MMTEB Leaderboard](https://huggingface.co/datasets/mteb/results) | Mean task score (0-100) | 2026-11-07 | 257 |
| 2 | `mteb_retrieval_mean` | 文本检索（MTEB Retrieval 任务均值） | [MTEB / MMTEB Leaderboard](https://huggingface.co/datasets/mteb/results) | Mean retrieval score (0-100) | 2026-11-07 | 379 |
| 3 | `tabarena_elo` | 表格机器学习（TabArena Elo） | [TabArena Leaderboard](https://huggingface.co/spaces/TabArena/leaderboard) | Elo (pairwise rating) | 2026-11-06 | 114 |
| 4 | `opennli_overall` | 自然语言推理 NLI（OpenNLI 综合 skill 分） | [OpenNLI Leaderboard](https://huggingface.co/spaces/dleemiller/open-nli-leaderboard) | Skill score (calibrated, 0-100) | 2026-11-18 | 56 |
| 5 | `vbench_t2v_total` | 视频生成（VBench 文生视频总分） | [VBench Leaderboard](https://huggingface.co/spaces/Vchitect/VBench_Leaderboard) | Total Score (%) | 2026-12-02 | 75 |

## 1. 文本嵌入/检索（MTEB 英文任务均值）

- **category_id**: `mteb_eng_mean`
- **来源**: [MTEB / MMTEB Leaderboard](https://huggingface.co/datasets/mteb/results)
- **指标**: Mean task score (0-100)
- **数据日期 (as_of)**: 2026-11-07
- **行数**: 257
- **口径说明**: 聚合口径（可复现）：数据源 dataset mteb/results（8,926,278 行，10 列），经 datasets-server parquet 端点下载 4 个分片后合并。筛选条件：is_public==True 且 score 非空；**剔除速度类任务**（task_name 匹配 GPU/CPU/Speed/Throughput，如 GPUSpeedTask、CPUSpeedTask）——这些任务的 score 是吞吐量(最高约 76860)而非 0–1 质量分，若不剔除会主导均值；并进一步只保留 score 落在 [-0.5, 1.5] 内的记录（剔除越界的非质量指标）。语言过滤：task 的语言列表中包含 'eng-Latn'（英文任务）。算法：对每个模型，取该模型在全部英文任务上的 score 求算术平均（每个 task_name 一行，按 task_name 去重后取均值）；要求该模型覆盖 ≥100 个不同英文任务才进入排名。共 1026 个英文任务参与。分值为 0–100 折算（原始均值 ×100）。注意：这是本任务自算的聚合口径，非 MTEB 官方榜单页面数值，与官网 MMTEB/English v2 分栏不保证逐一一致。列 organization 由 model_name 的命名空间推导。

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
| 31 | Haon-Chen/e5-omni-3B | Haon-Chen | 53.5 | n_tasks=299; scope=eng-Latn tasks |
| 32 | Qwen/Qwen3-Embedding-4B | Qwen | 53.38 | n_tasks=259; scope=eng-Latn tasks |
| 33 | codefuse-ai/F2LLM-v2-14B | codefuse-ai | 53.36 | n_tasks=245; scope=eng-Latn tasks |
| 34 | laion/CLIP-ViT-bigG-14-laion2B-39B-b160k | laion | 53.02 | n_tasks=173; scope=eng-Latn tasks |
| 35 | facebook/pe-av-large | facebook | 52.94 | n_tasks=182; scope=eng-Latn tasks |
| 36 | google/siglip-large-patch16-384 | google | 52.86 | n_tasks=181; scope=eng-Latn tasks |
| 37 | Tevatron/OmniEmbed-v0.1 | Tevatron | 52.43 | n_tasks=299; scope=eng-Latn tasks |
| 38 | royokong/e5-v | royokong | 52.27 | n_tasks=136; scope=eng-Latn tasks |
| 39 | codefuse-ai/F2LLM-v2-8B | codefuse-ai | 52.25 | n_tasks=252; scope=eng-Latn tasks |
| 40 | encord-team/ebind-full | encord-team | 51.86 | n_tasks=298; scope=eng-Latn tasks |
| 41 | facebook/pe-av-base | facebook | 51.56 | n_tasks=182; scope=eng-Latn tasks |
| 42 | google/siglip-base-patch16-512 | google | 51.49 | n_tasks=181; scope=eng-Latn tasks |
| 43 | google/gemini-embedding-001 | google | 51.34 | n_tasks=105; scope=eng-Latn tasks |
| 44 | google/siglip-large-patch16-256 | google | 51.32 | n_tasks=173; scope=eng-Latn tasks |
| 45 | laion/CLIP-ViT-H-14-laion2B-s32B-b79K | laion | 51.04 | n_tasks=173; scope=eng-Latn tasks |
| 46 | facebook/pe-av-small | facebook | 51.01 | n_tasks=182; scope=eng-Latn tasks |
| 47 | codefuse-ai/F2LLM-v2-4B | codefuse-ai | 50.86 | n_tasks=246; scope=eng-Latn tasks |
| 48 | laion/CLIP-ViT-L-14-DataComp.XL-s13B-b90K | laion | 50.72 | n_tasks=173; scope=eng-Latn tasks |
| 49 | laion/CLIP-ViT-g-14-laion2B-s34B-b88K | laion | 50.46 | n_tasks=173; scope=eng-Latn tasks |
| 50 | google/siglip-base-patch16-384 | google | 49.84 | n_tasks=181; scope=eng-Latn tasks |
| 51 | intfloat/multilingual-e5-large | intfloat | 49.77 | n_tasks=413; scope=eng-Latn tasks |
| 52 | QuanSun/EVA02-CLIP-L-14 | QuanSun | 49.39 | n_tasks=132; scope=eng-Latn tasks |
| 53 | hotchpotch/bekko-embedding-v1-a25m | hotchpotch | 49.25 | n_tasks=254; scope=eng-Latn tasks |
| 54 | codefuse-ai/F2LLM-v2-1.7B | codefuse-ai | 48.97 | n_tasks=246; scope=eng-Latn tasks |
| 55 | laion/CLIP-ViT-L-14-laion2B-s32B-b82K | laion | 48.72 | n_tasks=173; scope=eng-Latn tasks |
| 56 | LanguageBind/LanguageBind_Omni | LanguageBind | 48.55 | n_tasks=111; scope=eng-Latn tasks |
| 57 | Qwen/Qwen3-Embedding-0.6B | Qwen | 48.01 | n_tasks=267; scope=eng-Latn tasks |
| 58 | OrdalieTech/Solon-embeddings-large-0.1 | OrdalieTech | 47.87 | n_tasks=169; scope=eng-Latn tasks |
| 59 | sentence-transformers/LaBSE | sentence-transformers | 47.67 | n_tasks=345; scope=eng-Latn tasks |
| 60 | hotchpotch/bekko-embedding-v1-a8m | hotchpotch | 47.61 | n_tasks=285; scope=eng-Latn tasks |
| 61 | intfloat/multilingual-e5-base | intfloat | 47.46 | n_tasks=388; scope=eng-Latn tasks |
| 62 | Lajavaness/bilingual-embedding-large | Lajavaness | 47.34 | n_tasks=170; scope=eng-Latn tasks |
| 63 | prdev/mini-gte | prdev | 47.28 | n_tasks=177; scope=eng-Latn tasks |
| 64 | Salesforce/blip-itm-large-coco | Salesforce | 47.07 | n_tasks=132; scope=eng-Latn tasks |
| 65 | openai/clip-vit-large-patch14 | openai | 46.68 | n_tasks=181; scope=eng-Latn tasks |
| 66 | google/siglip-base-patch16-256 | google | 46.27 | n_tasks=181; scope=eng-Latn tasks |
| 67 | codefuse-ai/F2LLM-v2-0.6B | codefuse-ai | 46.21 | n_tasks=247; scope=eng-Latn tasks |
| 68 | laion/CLIP-ViT-B-32-DataComp.XL-s13B-b90K | laion | 46.01 | n_tasks=132; scope=eng-Latn tasks |
| 69 | kakaobrain/align-base | kakaobrain | 45.82 | n_tasks=132; scope=eng-Latn tasks |
| 70 | Alibaba-NLP/gte-Qwen2-7B-instruct | Alibaba-NLP | 45.82 | n_tasks=234; scope=eng-Latn tasks |
| 71 | intfloat/e5-mistral-7b-instruct | intfloat | 45.74 | n_tasks=385; scope=eng-Latn tasks |
| 72 | Salesforce/blip-itm-large-flickr | Salesforce | 45.67 | n_tasks=132; scope=eng-Latn tasks |
| 73 | MongoDB/mdbr-leaf-mt | MongoDB | 45.66 | n_tasks=176; scope=eng-Latn tasks |
| 74 | TIGER-Lab/VLM2Vec-LoRA | TIGER-Lab | 45.53 | n_tasks=132; scope=eng-Latn tasks |
| 75 | laion/CLIP-ViT-B-16-DataComp.XL-s13B-b90K | laion | 45.5 | n_tasks=173; scope=eng-Latn tasks |
| 76 | TIGER-Lab/VLM2Vec-Full | TIGER-Lab | 45.27 | n_tasks=136; scope=eng-Latn tasks |
| 77 | Cohere/Cohere-embed-multilingual-v3.0 | Cohere | 45.15 | n_tasks=178; scope=eng-Latn tasks |
| 78 | manu/bge-m3-custom-fr | manu | 45.08 | n_tasks=152; scope=eng-Latn tasks |
| 79 | codefuse-ai/F2LLM-v2-330M | codefuse-ai | 45.07 | n_tasks=243; scope=eng-Latn tasks |
| 80 | Salesforce/SFR-Embedding-Mistral | Salesforce | 44.99 | n_tasks=216; scope=eng-Latn tasks |
| 81 | intfloat/multilingual-e5-small | intfloat | 44.95 | n_tasks=524; scope=eng-Latn tasks |
| 82 | jinaai/jina-clip-v1 | jinaai | 44.89 | n_tasks=136; scope=eng-Latn tasks |
| 83 | BidirLM/BidirLM-Omni-2.5B-Embedding | BidirLM | 44.85 | n_tasks=339; scope=eng-Latn tasks |
| 84 | google/siglip-base-patch16-224 | google | 44.79 | n_tasks=181; scope=eng-Latn tasks |
| 85 | Linq-AI-Research/Linq-Embed-Mistral | Linq-AI-Research | 44.73 | n_tasks=195; scope=eng-Latn tasks |
| 86 | Salesforce/blip-itm-base-coco | Salesforce | 44.59 | n_tasks=132; scope=eng-Latn tasks |
| 87 | google/siglip-base-patch16-256-multilingual | google | 44.38 | n_tasks=181; scope=eng-Latn tasks |
| 88 | GritLM/GritLM-7B | GritLM | 44.28 | n_tasks=317; scope=eng-Latn tasks |
| 89 | Lajavaness/bilingual-embedding-base | Lajavaness | 44.07 | n_tasks=167; scope=eng-Latn tasks |
| 90 | nvidia/omni-embed-nemotron-3b | nvidia | 43.94 | n_tasks=182; scope=eng-Latn tasks |
| 91 | jinaai/jina-embeddings-v5-text-small | jinaai | 43.5 | n_tasks=195; scope=eng-Latn tasks |
| 92 | Salesforce/SFR-Embedding-2_R | Salesforce | 43.46 | n_tasks=204; scope=eng-Latn tasks |
| 93 | ai-sage/Giga-Embeddings-instruct-10B-A1.8B-0826 | ai-sage | 43.25 | n_tasks=139; scope=eng-Latn tasks |
| 94 | Alibaba-NLP/gte-multilingual-base | Alibaba-NLP | 43.24 | n_tasks=204; scope=eng-Latn tasks |
| 95 | jinaai/jina-embeddings-v5-omni-small | jinaai | 42.62 | n_tasks=483; scope=eng-Latn tasks |
| 96 | Lajavaness/bilingual-embedding-small | Lajavaness | 42.47 | n_tasks=167; scope=eng-Latn tasks |
| 97 | jinaai/jina-embeddings-v3 | jinaai | 42.41 | n_tasks=198; scope=eng-Latn tasks |
| 98 | Salesforce/blip-itm-base-flickr | Salesforce | 42.37 | n_tasks=132; scope=eng-Latn tasks |
| 99 | QuanSun/EVA02-CLIP-B-16 | QuanSun | 42.23 | n_tasks=132; scope=eng-Latn tasks |
| 100 | McGill-NLP/LLM2Vec-Mistral-7B-Instruct-v2-mntp-supervised | McGill-NLP | 42.19 | n_tasks=141; scope=eng-Latn tasks |
| 101 | BAAI/bge-visualized-base | BAAI | 42.18 | n_tasks=132; scope=eng-Latn tasks |
| 102 | ICT-TIME-and-Querit/BOOM_4B_v1 | ICT-TIME-and-Querit | 42.08 | n_tasks=169; scope=eng-Latn tasks |
| 103 | ICT-TIME-and-Querit/ICT-TIME-and-Querit-embedding-v1 | ICT-TIME-and-Querit | 41.89 | n_tasks=159; scope=eng-Latn tasks |
| 104 | Salesforce/blip2-opt-2.7b | Salesforce | 41.52 | n_tasks=132; scope=eng-Latn tasks |
| 105 | jinaai/jina-embeddings-v5-text-nano | jinaai | 41.45 | n_tasks=155; scope=eng-Latn tasks |
| 106 | openai/clip-vit-base-patch16 | openai | 41.44 | n_tasks=182; scope=eng-Latn tasks |
| 107 | GritLM/GritLM-8x7B | GritLM | 41.4 | n_tasks=163; scope=eng-Latn tasks |
| 108 | ai-sage/Giga-Embeddings-instruct-3B-0826 | ai-sage | 41.37 | n_tasks=144; scope=eng-Latn tasks |
| 109 | Snowflake/snowflake-arctic-embed-l-v2.0 | Snowflake | 41.32 | n_tasks=210; scope=eng-Latn tasks |
| 110 | laion/CLIP-ViT-B-32-laion2B-s34B-b79K | laion | 41.31 | n_tasks=173; scope=eng-Latn tasks |
| 111 | BAAI/bge-visualized-m3 | BAAI | 41.3 | n_tasks=132; scope=eng-Latn tasks |
| 112 | nomic-ai/nomic-embed-vision-v1.5 | nomic-ai | 41.22 | n_tasks=132; scope=eng-Latn tasks |
| 113 | codefuse-ai/F2LLM-v2-160M | codefuse-ai | 41.14 | n_tasks=244; scope=eng-Latn tasks |
| 114 | Salesforce/blip2-opt-6.7b-coco | Salesforce | 41.07 | n_tasks=132; scope=eng-Latn tasks |
| 115 | Omartificial-Intelligence-Space/Arabic-labse-Matryoshka | Omartificial-Intelligence-Space | 40.68 | n_tasks=170; scope=eng-Latn tasks |
| 116 | jinaai/jina-embeddings-v5-omni-nano | jinaai | 40.64 | n_tasks=513; scope=eng-Latn tasks |
| 117 | HIT-TMG/KaLM-embedding-multilingual-mini-v1 | HIT-TMG | 40.52 | n_tasks=186; scope=eng-Latn tasks |
| 118 | google/embeddinggemma-300m | google | 40.48 | n_tasks=237; scope=eng-Latn tasks |
| 119 | mteb/baseline-bm25s | mteb | 40.37 | n_tasks=264; scope=eng-Latn tasks |
| 120 | Cohere/Cohere-embed-multilingual-light-v3.0 | Cohere | 39.76 | n_tasks=165; scope=eng-Latn tasks |
| 121 | google/embeddinggemma-2 | google | 39.44 | n_tasks=167; scope=eng-Latn tasks |
| 122 | openai/clip-vit-base-patch32 | openai | 39.23 | n_tasks=148; scope=eng-Latn tasks |
| 123 | minishlab/potion-base-32M | minishlab | 39.18 | n_tasks=176; scope=eng-Latn tasks |
| 124 | Alibaba-NLP/gte-Qwen2-1.5B-instruct | Alibaba-NLP | 38.62 | n_tasks=232; scope=eng-Latn tasks |
| 125 | codefuse-ai/F2LLM-v2-80M | codefuse-ai | 38.55 | n_tasks=350; scope=eng-Latn tasks |
| 126 | openai/text-embedding-3-large | openai | 38.1 | n_tasks=196; scope=eng-Latn tasks |
| 127 | VPLabs/SearchMap_Preview | VPLabs | 37.94 | n_tasks=306; scope=eng-Latn tasks |
| 128 | HIT-TMG/KaLM-embedding-multilingual-mini-instruct-v1 | HIT-TMG | 37.6 | n_tasks=169; scope=eng-Latn tasks |
| 129 | nomic-ai/nomic-embed-text-v2-moe | nomic-ai | 37.53 | n_tasks=126; scope=eng-Latn tasks |
| 130 | mongodb/voyage-3 | mongodb | 36.7 | n_tasks=130; scope=eng-Latn tasks |
| 131 | nvidia/NV-Embed-v2 | nvidia | 36.65 | n_tasks=198; scope=eng-Latn tasks |
| 132 | ibm-granite/granite-embedding-278m-multilingual | ibm-granite | 36.51 | n_tasks=194; scope=eng-Latn tasks |
| 133 | ibm-granite/granite-embedding-311m-multilingual-r2 | ibm-granite | 36.46 | n_tasks=187; scope=eng-Latn tasks |
| 134 | NovaSearch/jasper_en_vision_language_v1 | NovaSearch | 36.04 | n_tasks=168; scope=eng-Latn tasks |
| 135 | mongodb/voyage-multilingual-2 | mongodb | 35.22 | n_tasks=105; scope=eng-Latn tasks |
| 136 | mongodb/voyage-3-lite | mongodb | 34.96 | n_tasks=126; scope=eng-Latn tasks |
| 137 | sentence-transformers/static-retrieval-mrl-en-v1 | sentence-transformers | 34.85 | n_tasks=117; scope=eng-Latn tasks |
| 138 | Alibaba-NLP/gte-Qwen1.5-7B-instruct | Alibaba-NLP | 34.65 | n_tasks=166; scope=eng-Latn tasks |
| 139 | omarelshehy/arabic-english-sts-matryoshka | omarelshehy | 33.88 | n_tasks=169; scope=eng-Latn tasks |
| 140 | NovaSearch/stella_en_1.5B_v5 | NovaSearch | 33.82 | n_tasks=198; scope=eng-Latn tasks |
| 141 | sentence-transformers/paraphrase-multilingual-mpnet-base-v2 | sentence-transformers | 33.67 | n_tasks=344; scope=eng-Latn tasks |
| 142 | deepvk/USER-bge-m3 | deepvk | 33.55 | n_tasks=150; scope=eng-Latn tasks |
| 143 | ibm-granite/granite-embedding-107m-multilingual | ibm-granite | 32.91 | n_tasks=194; scope=eng-Latn tasks |
| 144 | Snowflake/snowflake-arctic-embed-m-v2.0 | Snowflake | 32.3 | n_tasks=195; scope=eng-Latn tasks |
| 145 | Omartificial-Intelligence-Space/Arabic-all-nli-triplet-Matryoshka | Omartificial-Intelligence-Space | 31.99 | n_tasks=170; scope=eng-Latn tasks |
| 146 | sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | sentence-transformers | 30.05 | n_tasks=377; scope=eng-Latn tasks |
| 147 | Gameselo/STS-multilingual-mpnet-base-v2 | Gameselo | 29.69 | n_tasks=169; scope=eng-Latn tasks |
| 148 | nvidia/NV-Embed-v1 | nvidia | 29.49 | n_tasks=154; scope=eng-Latn tasks |
| 149 | Salesforce/blip-image-captioning-large | Salesforce | 28.92 | n_tasks=126; scope=eng-Latn tasks |
| 150 | openai/text-embedding-3-small | openai | 28.52 | n_tasks=191; scope=eng-Latn tasks |
| 151 | sentence-transformers/static-similarity-mrl-multilingual-v1 | sentence-transformers | 27.97 | n_tasks=350; scope=eng-Latn tasks |
| 152 | ibm-granite/granite-embedding-97m-multilingual-r2 | ibm-granite | 27.86 | n_tasks=187; scope=eng-Latn tasks |
| 153 | Omartificial-Intelligence-Space/Arabic-MiniLM-L12-v2-all-nli-triplet | Omartificial-Intelligence-Space | 27.37 | n_tasks=170; scope=eng-Latn tasks |
| 154 | sergeyzh/LaBSE-ru-turbo | sergeyzh | 27.03 | n_tasks=168; scope=eng-Latn tasks |
| 155 | Salesforce/blip-image-captioning-base | Salesforce | 25.4 | n_tasks=126; scope=eng-Latn tasks |
| 156 | cointegrated/LaBSE-en-ru | cointegrated | 25.28 | n_tasks=168; scope=eng-Latn tasks |
| 157 | hotchpotch/bekko-static-embedding-v1 | hotchpotch | 24.87 | n_tasks=126; scope=eng-Latn tasks |
| 158 | McGill-NLP/LLM2Vec-Mistral-7B-Instruct-v2-mntp-unsup-simcse | McGill-NLP | 24.44 | n_tasks=141; scope=eng-Latn tasks |
| 159 | minishlab/potion-multilingual-128M | minishlab | 23.69 | n_tasks=346; scope=eng-Latn tasks |
| 160 | sergeyzh/rubert-tiny-turbo | sergeyzh | 23.52 | n_tasks=292; scope=eng-Latn tasks |
| 161 | mongodb/voyage-large-2-instruct | mongodb | 23.07 | n_tasks=128; scope=eng-Latn tasks |
| 162 | NovaSearch/stella_en_400M_v5 | NovaSearch | 22.73 | n_tasks=205; scope=eng-Latn tasks |
| 163 | shibing624/text2vec-base-multilingual | shibing624 | 20.05 | n_tasks=174; scope=eng-Latn tasks |
| 164 | deepvk/USER-base | deepvk | 19.26 | n_tasks=168; scope=eng-Latn tasks |
| 165 | intfloat/e5-large-v2 | intfloat | 19.26 | n_tasks=240; scope=eng-Latn tasks |
| 166 | intfloat/e5-base-v2 | intfloat | 17.75 | n_tasks=253; scope=eng-Latn tasks |
| 167 | intfloat/e5-large | intfloat | 17.42 | n_tasks=223; scope=eng-Latn tasks |
| 168 | ibm-granite/granite-embedding-125m-english | ibm-granite | 16.76 | n_tasks=192; scope=eng-Latn tasks |
| 169 | intfloat/e5-base | intfloat | 16.29 | n_tasks=219; scope=eng-Latn tasks |
| 170 | intfloat/e5-small-v2 | intfloat | 15.99 | n_tasks=235; scope=eng-Latn tasks |
| 171 | nomic-ai/nomic-embed-text-v1 | nomic-ai | 15.88 | n_tasks=219; scope=eng-Latn tasks |
| 172 | BAAI/bge-large-en-v1.5 | BAAI | 15.77 | n_tasks=289; scope=eng-Latn tasks |
| 173 | WhereIsAI/UAE-Large-V1 | WhereIsAI | 15.68 | n_tasks=206; scope=eng-Latn tasks |
| 174 | mixedbread-ai/mxbai-embed-large-v1 | mixedbread-ai | 15.53 | n_tasks=225; scope=eng-Latn tasks |
| 175 | BAAI/bge-base-en-v1.5 | BAAI | 15.49 | n_tasks=257; scope=eng-Latn tasks |
| 176 | thenlper/gte-large | thenlper | 15.48 | n_tasks=195; scope=eng-Latn tasks |
| 177 | sentence-transformers/all-mpnet-base-v2 | sentence-transformers | 15.45 | n_tasks=410; scope=eng-Latn tasks |
| 178 | ibm-granite/granite-embedding-30m-english | ibm-granite | 15.4 | n_tasks=192; scope=eng-Latn tasks |
| 179 | avsolatorio/GIST-large-Embedding-v0 | avsolatorio | 15.35 | n_tasks=196; scope=eng-Latn tasks |
| 180 | Cohere/Cohere-embed-english-v3.0 | Cohere | 15.09 | n_tasks=179; scope=eng-Latn tasks |
| 181 | bigscience/sgpt-bloom-7b1-msmarco | bigscience | 15.05 | n_tasks=170; scope=eng-Latn tasks |
| 182 | intfloat/e5-small | intfloat | 15.02 | n_tasks=226; scope=eng-Latn tasks |
| 183 | nomic-ai/nomic-embed-text-v1.5 | nomic-ai | 14.78 | n_tasks=221; scope=eng-Latn tasks |
| 184 | sentence-transformers/all-MiniLM-L12-v2 | sentence-transformers | 14.77 | n_tasks=358; scope=eng-Latn tasks |
| 185 | deepfile/embedder-100p | deepfile | 14.71 | n_tasks=166; scope=eng-Latn tasks |
| 186 | thenlper/gte-base | thenlper | 14.63 | n_tasks=191; scope=eng-Latn tasks |
| 187 | sentence-transformers/all-MiniLM-L6-v2 | sentence-transformers | 14.58 | n_tasks=384; scope=eng-Latn tasks |
| 188 | avsolatorio/GIST-Embedding-v0 | avsolatorio | 14.54 | n_tasks=197; scope=eng-Latn tasks |
| 189 | BAAI/bge-small-en-v1.5 | BAAI | 14.25 | n_tasks=258; scope=eng-Latn tasks |
| 190 | manu/sentence_croissant_alpha_v0.2 | manu | 14.06 | n_tasks=167; scope=eng-Latn tasks |
| 191 | manu/sentence_croissant_alpha_v0.4 | manu | 14.06 | n_tasks=167; scope=eng-Latn tasks |
| 192 | manu/sentence_croissant_alpha_v0.3 | manu | 14.02 | n_tasks=171; scope=eng-Latn tasks |
| 193 | avsolatorio/GIST-small-Embedding-v0 | avsolatorio | 13.94 | n_tasks=247; scope=eng-Latn tasks |
| 194 | Snowflake/snowflake-arctic-embed-l | Snowflake | 13.74 | n_tasks=207; scope=eng-Latn tasks |
| 195 | thenlper/gte-small | thenlper | 13.55 | n_tasks=196; scope=eng-Latn tasks |
| 196 | Snowflake/snowflake-arctic-embed-s | Snowflake | 13.3 | n_tasks=194; scope=eng-Latn tasks |
| 197 | Snowflake/snowflake-arctic-embed-m | Snowflake | 13.01 | n_tasks=207; scope=eng-Latn tasks |
| 198 | Snowflake/snowflake-arctic-embed-m-v1.5 | Snowflake | 12.99 | n_tasks=193; scope=eng-Latn tasks |
| 199 | Qwen/Qwen2.5-Omni-7B | Qwen | 12.93 | n_tasks=205; scope=eng-Latn tasks |
| 200 | Qwen/Qwen2.5-Omni-3B | Qwen | 12.8 | n_tasks=205; scope=eng-Latn tasks |
| 201 | nomic-ai/nomic-embed-text-v1-unsupervised | nomic-ai | 12.66 | n_tasks=170; scope=eng-Latn tasks |
| 202 | sdadas/mmlw-e5-large | sdadas | 12.59 | n_tasks=169; scope=eng-Latn tasks |
| 203 | nomic-ai/nomic-embed-text-v1-ablated | nomic-ai | 12.29 | n_tasks=151; scope=eng-Latn tasks |
| 204 | avsolatorio/GIST-all-MiniLM-L6-v2 | avsolatorio | 12.28 | n_tasks=192; scope=eng-Latn tasks |
| 205 | Snowflake/snowflake-arctic-embed-xs | Snowflake | 11.89 | n_tasks=207; scope=eng-Latn tasks |
| 206 | dwzhu/e5-base-4k | dwzhu | 11.84 | n_tasks=170; scope=eng-Latn tasks |
| 207 | Cohere/Cohere-embed-english-light-v3.0 | Cohere | 11.81 | n_tasks=167; scope=eng-Latn tasks |
| 208 | sdadas/mmlw-e5-base | sdadas | 11.71 | n_tasks=170; scope=eng-Latn tasks |
| 209 | infgrad/stella-base-en-v2 | infgrad | 11.61 | n_tasks=170; scope=eng-Latn tasks |
| 210 | sdadas/mmlw-roberta-large | sdadas | 11.07 | n_tasks=170; scope=eng-Latn tasks |
| 211 | sdadas/mmlw-roberta-base | sdadas | 10.79 | n_tasks=170; scope=eng-Latn tasks |
| 212 | sdadas/mmlw-e5-small | sdadas | 10.06 | n_tasks=170; scope=eng-Latn tasks |
| 213 | Snowflake/snowflake-arctic-embed-m-long | Snowflake | 10.01 | n_tasks=165; scope=eng-Latn tasks |
| 214 | jinaai/jina-embedding-b-en-v1 | jinaai | 9.9 | n_tasks=161; scope=eng-Latn tasks |
| 215 | Haon-Chen/speed-embedding-7b-instruct | Haon-Chen | 9.82 | n_tasks=163; scope=eng-Latn tasks |
| 216 | avsolatorio/NoInstruct-small-Embedding-v0 | avsolatorio | 9.81 | n_tasks=161; scope=eng-Latn tasks |
| 217 | ai-forever/ru-en-RoSBERTa | ai-forever | 9.63 | n_tasks=170; scope=eng-Latn tasks |
| 218 | abhinand/MedEmbed-small-v0.1 | abhinand | 9.44 | n_tasks=170; scope=eng-Latn tasks |
| 219 | izhx/udever-bloom-1b1 | izhx | 9.41 | n_tasks=139; scope=eng-Latn tasks |
| 220 | Mihaiii/Ivysaur | Mihaiii | 9.33 | n_tasks=170; scope=eng-Latn tasks |
| 221 | DeepPavlov/rubert-base-cased-sentence | DeepPavlov | 9.08 | n_tasks=169; scope=eng-Latn tasks |
| 222 | Mihaiii/gte-micro-v4 | Mihaiii | 8.94 | n_tasks=225; scope=eng-Latn tasks |
| 223 | silma-ai/silma-embeddding-matryoshka-v0.1 | silma-ai | 8.88 | n_tasks=170; scope=eng-Latn tasks |
| 224 | brahmairesearch/slx-v0.1 | brahmairesearch | 8.69 | n_tasks=169; scope=eng-Latn tasks |
| 225 | DeepPavlov/rubert-base-cased | DeepPavlov | 8.62 | n_tasks=167; scope=eng-Latn tasks |
| 226 | Mihaiii/Bulbasaur | Mihaiii | 8.44 | n_tasks=225; scope=eng-Latn tasks |
| 227 | aari1995/German_Semantic_STS_V2 | aari1995 | 8.42 | n_tasks=170; scope=eng-Latn tasks |
| 228 | izhx/udever-bloom-7b1 | izhx | 8.3 | n_tasks=142; scope=eng-Latn tasks |
| 229 | jinaai/jina-embedding-s-en-v1 | jinaai | 8.29 | n_tasks=161; scope=eng-Latn tasks |
| 230 | DeepPavlov/distilrubert-small-cased-conversational | DeepPavlov | 7.68 | n_tasks=169; scope=eng-Latn tasks |
| 231 | Omartificial-Intelligence-Space/Arabert-all-nli-triplet-Matryoshka | Omartificial-Intelligence-Space | 6.94 | n_tasks=170; scope=eng-Latn tasks |
| 232 | minishlab/M2V_base_glove | minishlab | 6.7 | n_tasks=177; scope=eng-Latn tasks |
| 233 | Mihaiii/gte-micro | Mihaiii | 6.64 | n_tasks=170; scope=eng-Latn tasks |
| 234 | Mihaiii/Wartortle | Mihaiii | 6.4 | n_tasks=170; scope=eng-Latn tasks |
| 235 | deepvk/deberta-v1-base | deepvk | 6.4 | n_tasks=169; scope=eng-Latn tasks |
| 236 | jinaai/jina-embeddings-v2-small-en | jinaai | 6.08 | n_tasks=196; scope=eng-Latn tasks |
| 237 | Mihaiii/Venusaur | Mihaiii | 5.79 | n_tasks=170; scope=eng-Latn tasks |
| 238 | cointegrated/rubert-tiny2 | cointegrated | 5.78 | n_tasks=169; scope=eng-Latn tasks |
| 239 | jinaai/jina-embeddings-v2-base-en | jinaai | 5.45 | n_tasks=197; scope=eng-Latn tasks |
| 240 | minishlab/potion-base-8M | minishlab | 5.39 | n_tasks=177; scope=eng-Latn tasks |
| 241 | consciousAI/cai-lunaris-text-embeddings | consciousAI | 5.28 | n_tasks=169; scope=eng-Latn tasks |
| 242 | Mihaiii/Squirtle | Mihaiii | 5.16 | n_tasks=170; scope=eng-Latn tasks |
| 243 | izhx/udever-bloom-3b | izhx | 5.1 | n_tasks=143; scope=eng-Latn tasks |
| 244 | minishlab/potion-base-4M | minishlab | 4.73 | n_tasks=177; scope=eng-Latn tasks |
| 245 | Hum-Works/lodestone-base-4096-v1 | Hum-Works | 4.39 | n_tasks=102; scope=eng-Latn tasks |
| 246 | minishlab/M2V_base_glove_subword | minishlab | 4.37 | n_tasks=177; scope=eng-Latn tasks |
| 247 | minishlab/M2V_base_output | minishlab | 4.12 | n_tasks=177; scope=eng-Latn tasks |
| 248 | minishlab/potion-base-2M | minishlab | 3.78 | n_tasks=178; scope=eng-Latn tasks |
| 249 | Omartificial-Intelligence-Space/Marbert-all-nli-triplet-Matryoshka | Omartificial-Intelligence-Space | 3.71 | n_tasks=170; scope=eng-Latn tasks |
| 250 | Omartificial-Intelligence-Space/Arabic-mpnet-base-all-nli-triplet | Omartificial-Intelligence-Space | 3.23 | n_tasks=170; scope=eng-Latn tasks |
| 251 | izhx/udever-bloom-560m | izhx | 3.19 | n_tasks=139; scope=eng-Latn tasks |
| 252 | cointegrated/rubert-tiny | cointegrated | 2.97 | n_tasks=169; scope=eng-Latn tasks |
| 253 | ai-forever/sbert_large_mt_nlu_ru | ai-forever | 2.36 | n_tasks=167; scope=eng-Latn tasks |
| 254 | ai-forever/sbert_large_nlu_ru | ai-forever | 2.12 | n_tasks=168; scope=eng-Latn tasks |
| 255 | Jaume/gemma-2b-embeddings | Jaume | 1.88 | n_tasks=148; scope=eng-Latn tasks |
| 256 | malenia1/ternary-weight-embedding | malenia1 | 1.72 | n_tasks=166; scope=eng-Latn tasks |
| 257 | mteb/baseline-random-encoder | mteb | 0.75 | n_tasks=109; scope=eng-Latn tasks |

## 2. 文本检索（MTEB Retrieval 任务均值）

- **category_id**: `mteb_retrieval_mean`
- **来源**: [MTEB / MMTEB Leaderboard](https://huggingface.co/datasets/mteb/results)
- **指标**: Mean retrieval score (0-100)
- **数据日期 (as_of)**: 2026-11-07
- **行数**: 379
- **口径说明**: 聚合口径（可复现）：数据源 dataset mteb/results 全量 8,926,278 行；筛选 is_public==True 且 score 非空、**剔除速度类任务**（GPU/CPU/Speed/Throughput）并只保留 score∈[-0.5,1.5]，且 task_name 含 'Retrieval'（检索类任务，覆盖全部语言）；算法：对每个模型在全部检索任务上的 score 求算术平均（按 task_name 去重），要求覆盖 ≥20 个不同检索任务才进入排名；共 479 个检索任务参与。分值为 0–100 折算（原始均值 ×100）。本表为自算聚合口径，非 MTEB 官方页面数值。注：另有『多语言任务（language 字段 >1 种语言）』切片，但该切片以语言识别类任务（NordicLangClassification / IndicLangClassification 等）为绝对主体，不构成有意义的检索能力排名，故未单独出表。

| Rank | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | google/gemini-embedding-001 | google | 86.45 | n_tasks=40; scope=Retrieval tasks (all languages) |
| 2 | tencent/KaLM-Embedding-Gemma3-12B-2511 | tencent | 85.88 | n_tasks=21; scope=Retrieval tasks (all languages) |
| 3 | Octen/Octen-Embedding-8B | Octen | 85.46 | n_tasks=32; scope=Retrieval tasks (all languages) |
| 4 | nvidia/llama-embed-nemotron-8b | nvidia | 83.99 | n_tasks=23; scope=Retrieval tasks (all languages) |
| 5 | Qwen/Qwen3-Embedding-8B | Qwen | 80.71 | n_tasks=126; scope=Retrieval tasks (all languages) |
| 6 | mongodb/voyage-3-large | mongodb | 80.0 | n_tasks=22; scope=Retrieval tasks (all languages) |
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
| 31 | DataScience-UIBK/Argus-Colqwen3.5-4b-v0-bf16 | DataScience-UIBK | 73.68 | n_tasks=62; scope=Retrieval tasks (all languages) |
| 32 | jinaai/jina-embeddings-v5-text-nano | jinaai | 73.61 | n_tasks=62; scope=Retrieval tasks (all languages) |
| 33 | lightonai/GTE-ModernColBERT-v1 | lightonai | 73.31 | n_tasks=20; scope=Retrieval tasks (all languages) |
| 34 | lightonai/mLateOn | lightonai | 73.3 | n_tasks=21; scope=Retrieval tasks (all languages) |
| 35 | microsoft/harrier-oss-v1-0.6b | microsoft | 73.27 | n_tasks=78; scope=Retrieval tasks (all languages) |
| 36 | Lajavaness/bilingual-embedding-large | Lajavaness | 73.13 | n_tasks=63; scope=Retrieval tasks (all languages) |
| 37 | intfloat/multilingual-e5-large-instruct | intfloat | 72.51 | n_tasks=118; scope=Retrieval tasks (all languages) |
| 38 | codefuse-ai/F2LLM-v2-1.7B | codefuse-ai | 72.43 | n_tasks=139; scope=Retrieval tasks (all languages) |
| 39 | webAI-Official/webAI-ColVec1-9b | webAI-Official | 72.31 | n_tasks=63; scope=Retrieval tasks (all languages) |
| 40 | OrdalieTech/Solon-embeddings-large-0.1 | OrdalieTech | 72.28 | n_tasks=68; scope=Retrieval tasks (all languages) |
| 41 | infly/inf-retriever-v1 | infly | 72.02 | n_tasks=112; scope=Retrieval tasks (all languages) |
| 42 | lightonai/mSlideOn | lightonai | 71.85 | n_tasks=30; scope=Retrieval tasks (all languages) |
| 43 | vultr/VultronRetrieverPrime-Qwen3.5-8B-v2 | vultr | 71.84 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 44 | ai-sage/Giga-Embeddings-instruct-3B-0826 | ai-sage | 71.83 | n_tasks=44; scope=Retrieval tasks (all languages) |
| 45 | ApsaraStackMaaS/EvoQwen2.5-VL-Retriever-7B-v1 | ApsaraStackMaaS | 71.78 | n_tasks=63; scope=Retrieval tasks (all languages) |
| 46 | perplexity-ai/pplx-embed-v2-late-9b | perplexity-ai | 71.67 | n_tasks=72; scope=Retrieval tasks (all languages) |
| 47 | webAI-Official/webAI-ColVec1-4b | webAI-Official | 71.54 | n_tasks=64; scope=Retrieval tasks (all languages) |
| 48 | DataScience-UIBK/Argus-Colqwen3.5-2b-v0 | DataScience-UIBK | 71.38 | n_tasks=62; scope=Retrieval tasks (all languages) |
| 49 | DataScience-UIBK/Argus-Colqwen3.5-2b-v0-bf16 | DataScience-UIBK | 71.37 | n_tasks=62; scope=Retrieval tasks (all languages) |
| 50 | athrael-soju/ColQwen3.5-4.5B-v4 | athrael-soju | 70.96 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 51 | Snowflake/snowflake-arctic-embed-l-v2.0 | Snowflake | 70.74 | n_tasks=89; scope=Retrieval tasks (all languages) |
| 52 | jinaai/jina-embeddings-v3 | jinaai | 70.56 | n_tasks=105; scope=Retrieval tasks (all languages) |
| 53 | BAAI/bge-m3 | BAAI | 70.53 | n_tasks=136; scope=Retrieval tasks (all languages) |
| 54 | manu/bge-m3-custom-fr | manu | 70.26 | n_tasks=63; scope=Retrieval tasks (all languages) |
| 55 | mongodb/voyage-3-lite | mongodb | 70.11 | n_tasks=35; scope=Retrieval tasks (all languages) |
| 56 | bflhc/MoD-Embedding | bflhc | 70.0 | n_tasks=20; scope=Retrieval tasks (all languages) |
| 57 | zhibinlan/UME-R1-7B | zhibinlan | 69.91 | n_tasks=24; scope=Retrieval tasks (all languages) |
| 58 | nomic-ai/nomic-embed-text-v2-moe | nomic-ai | 69.83 | n_tasks=34; scope=Retrieval tasks (all languages) |
| 59 | codefuse-ai/F2LLM-v2-0.6B | codefuse-ai | 69.47 | n_tasks=138; scope=Retrieval tasks (all languages) |
| 60 | Alibaba-NLP/gte-Qwen2-7B-instruct | Alibaba-NLP | 69.44 | n_tasks=130; scope=Retrieval tasks (all languages) |
| 61 | athrael-soju/colqwen3.5-4.5B-v3 | athrael-soju | 69.17 | n_tasks=72; scope=Retrieval tasks (all languages) |
| 62 | google/embeddinggemma-300m | google | 68.99 | n_tasks=107; scope=Retrieval tasks (all languages) |
| 63 | BAAI/bge-multilingual-gemma2 | BAAI | 68.97 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 64 | intfloat/multilingual-e5-large | intfloat | 68.95 | n_tasks=168; scope=Retrieval tasks (all languages) |
| 65 | BidirLM/BidirLM-Omni-2.5B-Embedding | BidirLM | 68.95 | n_tasks=113; scope=Retrieval tasks (all languages) |
| 66 | Octen/Octen-Embedding-4B | Octen | 68.94 | n_tasks=20; scope=Retrieval tasks (all languages) |
| 67 | Lajavaness/bilingual-embedding-base | Lajavaness | 68.83 | n_tasks=65; scope=Retrieval tasks (all languages) |
| 68 | nvidia/NV-Embed-v2 | nvidia | 68.71 | n_tasks=64; scope=Retrieval tasks (all languages) |
| 69 | GritLM/GritLM-8x7B | GritLM | 68.54 | n_tasks=49; scope=Retrieval tasks (all languages) |
| 70 | jinaai/jina-embeddings-v5-omni-small | jinaai | 67.95 | n_tasks=242; scope=Retrieval tasks (all languages) |
| 71 | nanovdr/ColNanoVDR-Q-Ettin150M-ColVec8B-640-ML | nanovdr | 67.94 | n_tasks=64; scope=Retrieval tasks (all languages) |
| 72 | perplexity-ai/pplx-embed-v2-late-0.6b | perplexity-ai | 67.91 | n_tasks=78; scope=Retrieval tasks (all languages) |
| 73 | Linq-AI-Research/Linq-Embed-Mistral | Linq-AI-Research | 67.62 | n_tasks=68; scope=Retrieval tasks (all languages) |
| 74 | nvidia/nemotron-colembed-vl-8b-v2 | nvidia | 67.6 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 75 | microsoft/harrier-oss-v1-270m | microsoft | 67.58 | n_tasks=116; scope=Retrieval tasks (all languages) |
| 76 | nvidia/Nemotron-3-Embed-8B-BF16 | nvidia | 67.14 | n_tasks=28; scope=Retrieval tasks (all languages) |
| 77 | Cohere/Cohere-embed-multilingual-light-v3.0 | Cohere | 66.74 | n_tasks=57; scope=Retrieval tasks (all languages) |
| 78 | openai/text-embedding-3-large | openai | 66.71 | n_tasks=73; scope=Retrieval tasks (all languages) |
| 79 | LCO-Embedding/LCO-Embedding-Omni-3B | LCO-Embedding | 66.58 | n_tasks=136; scope=Retrieval tasks (all languages) |
| 80 | HIT-TMG/KaLM-embedding-multilingual-mini-v1 | HIT-TMG | 66.5 | n_tasks=70; scope=Retrieval tasks (all languages) |
| 81 | OpenSearch-AI/Ops-Colqwen3-4B | OpenSearch-AI | 66.44 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 82 | BidirLM/BidirLM-0.6B-Embedding | BidirLM | 66.42 | n_tasks=23; scope=Retrieval tasks (all languages) |
| 83 | jinaai/jina-embeddings-v4 | jinaai | 66.38 | n_tasks=120; scope=Retrieval tasks (all languages) |
| 84 | hotchpotch/bekko-embedding-v1-a25m | hotchpotch | 66.05 | n_tasks=160; scope=Retrieval tasks (all languages) |
| 85 | TomoroAI/tomoro-colqwen3-embed-8b | TomoroAI | 65.96 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 86 | nvidia/nemotron-colembed-vl-4b-v2 | nvidia | 65.94 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 87 | codefuse-ai/F2LLM-v2-330M | codefuse-ai | 65.88 | n_tasks=136; scope=Retrieval tasks (all languages) |
| 88 | Qwen/Qwen3-Embedding-0.6B | Qwen | 65.82 | n_tasks=136; scope=Retrieval tasks (all languages) |
| 89 | nanovdr/ColNanoVDR-Q-Ettin150M-ColVec4B-640-ML | nanovdr | 65.75 | n_tasks=64; scope=Retrieval tasks (all languages) |
| 90 | codefuse-ai/F2LLM-4B | codefuse-ai | 65.72 | n_tasks=28; scope=Retrieval tasks (all languages) |
| 91 | GritLM/GritLM-7B | GritLM | 65.53 | n_tasks=106; scope=Retrieval tasks (all languages) |
| 92 | nvidia/NV-Embed-v1 | nvidia | 65.51 | n_tasks=42; scope=Retrieval tasks (all languages) |
| 93 | Salesforce/SFR-Embedding-Mistral | Salesforce | 65.44 | n_tasks=72; scope=Retrieval tasks (all languages) |
| 94 | TencentBAC/Conan-embedding-v2 | TencentBAC | 65.41 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 95 | codefuse-ai/F2LLM-1.7B | codefuse-ai | 65.39 | n_tasks=31; scope=Retrieval tasks (all languages) |
| 96 | LCO-Embedding/LCO-Embedding-Omni-7B | LCO-Embedding | 65.12 | n_tasks=132; scope=Retrieval tasks (all languages) |
| 97 | zhibinlan/UME-R1-2B | zhibinlan | 65.1 | n_tasks=24; scope=Retrieval tasks (all languages) |
| 98 | ibm-granite/granite-embedding-311m-multilingual-r2 | ibm-granite | 64.99 | n_tasks=65; scope=Retrieval tasks (all languages) |
| 99 | jinaai/jina-embeddings-v5-omni-nano | jinaai | 64.94 | n_tasks=234; scope=Retrieval tasks (all languages) |
| 100 | TomoroAI/tomoro-colqwen3-embed-4b | TomoroAI | 64.85 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 101 | intfloat/multilingual-e5-base | intfloat | 64.82 | n_tasks=138; scope=Retrieval tasks (all languages) |
| 102 | Alibaba-NLP/gte-Qwen2-1.5B-instruct | Alibaba-NLP | 64.63 | n_tasks=95; scope=Retrieval tasks (all languages) |
| 103 | infly/inf-retriever-v1-1.5b | infly | 64.53 | n_tasks=112; scope=Retrieval tasks (all languages) |
| 104 | vidore/colqwen2.5-v0.2 | vidore | 64.53 | n_tasks=64; scope=Retrieval tasks (all languages) |
| 105 | Lajavaness/bilingual-embedding-small | Lajavaness | 64.49 | n_tasks=65; scope=Retrieval tasks (all languages) |
| 106 | nvidia/llama-nemotron-colembed-vl-3b-v2 | nvidia | 64.47 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 107 | Octen/Octen-Embedding-0.6B | Octen | 64.45 | n_tasks=25; scope=Retrieval tasks (all languages) |
| 108 | encord-team/ebind-points-vision | encord-team | 64.18 | n_tasks=24; scope=Retrieval tasks (all languages) |
| 109 | nvidia/Nemotron-3-Embed-1B-BF16 | nvidia | 64.14 | n_tasks=28; scope=Retrieval tasks (all languages) |
| 110 | telepix/PIXIE-Rune-v1.0 | telepix | 63.53 | n_tasks=21; scope=Retrieval tasks (all languages) |
| 111 | VAGOsolutions/SauerkrautLM-ColQwen3-8b-v0.1 | VAGOsolutions | 63.49 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 112 | topk-io/topk-embed-v1-small | topk-io | 63.25 | n_tasks=26; scope=Retrieval tasks (all languages) |
| 113 | Alibaba-NLP/gte-multilingual-base | Alibaba-NLP | 63.17 | n_tasks=112; scope=Retrieval tasks (all languages) |
| 114 | Salesforce/SFR-Embedding-2_R | Salesforce | 63.04 | n_tasks=81; scope=Retrieval tasks (all languages) |
| 115 | lightonai/mDenseOn | lightonai | 62.93 | n_tasks=21; scope=Retrieval tasks (all languages) |
| 116 | Haon-Chen/e5-omni-7B | Haon-Chen | 62.78 | n_tasks=105; scope=Retrieval tasks (all languages) |
| 117 | nvidia/llama-nemoretriever-colembed-3b-v1 | nvidia | 62.48 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 118 | nomic-ai/colnomic-embed-multimodal-7b | nomic-ai | 62.28 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 119 | Qwen/Qwen3-VL-Embedding-8B | Qwen | 61.97 | n_tasks=46; scope=Retrieval tasks (all languages) |
| 120 | Snowflake/snowflake-arctic-embed-m-v2.0 | Snowflake | 61.88 | n_tasks=62; scope=Retrieval tasks (all languages) |
| 121 | intfloat/e5-mistral-7b-instruct | intfloat | 61.84 | n_tasks=147; scope=Retrieval tasks (all languages) |
| 122 | hotchpotch/bekko-embedding-v1-a8m | hotchpotch | 61.68 | n_tasks=161; scope=Retrieval tasks (all languages) |
| 123 | vultr/VultronRetrieverFlash-Qwen3.5-0.8B | vultr | 61.41 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 124 | dnotitia/DNA-VL-STEER-2B | dnotitia | 61.36 | n_tasks=112; scope=Retrieval tasks (all languages) |
| 125 | VAGOsolutions/SauerkrautLM-ColQwen3-4b-v0.1 | VAGOsolutions | 61.24 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 126 | nvidia/llama-nemoretriever-colembed-1b-v1 | nvidia | 61.22 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 127 | NovaSearch/jasper_en_vision_language_v1 | NovaSearch | 61.17 | n_tasks=56; scope=Retrieval tasks (all languages) |
| 128 | nomic-ai/colnomic-embed-multimodal-3b | nomic-ai | 60.92 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 129 | topk-io/topk-embed-v1-xsmall | topk-io | 60.17 | n_tasks=26; scope=Retrieval tasks (all languages) |
| 130 | VLM2Vec/VLM2Vec-V2.0 | VLM2Vec | 60.13 | n_tasks=24; scope=Retrieval tasks (all languages) |
| 131 | google/text-embedding-005 | google | 60.11 | n_tasks=29; scope=Retrieval tasks (all languages) |
| 132 | ibm-granite/granite-embedding-748m-vision-r2 | ibm-granite | 60.07 | n_tasks=64; scope=Retrieval tasks (all languages) |
| 133 | codefuse-ai/F2LLM-v2-160M | codefuse-ai | 59.91 | n_tasks=137; scope=Retrieval tasks (all languages) |
| 134 | VAGOsolutions/SauerkrautLM-ColQwen3-2b-v0.1 | VAGOsolutions | 59.62 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 135 | IEITYuan/Yuan-embedding-2.0-en | IEITYuan | 59.58 | n_tasks=67; scope=Retrieval tasks (all languages) |
| 136 | Alibaba-NLP/gte-Qwen1.5-7B-instruct | Alibaba-NLP | 59.44 | n_tasks=63; scope=Retrieval tasks (all languages) |
| 137 | ibm-granite/granite-embedding-278m-multilingual | ibm-granite | 59.34 | n_tasks=77; scope=Retrieval tasks (all languages) |
| 138 | facebook/pe-av-large | facebook | 58.31 | n_tasks=74; scope=Retrieval tasks (all languages) |
| 139 | BidirLM/BidirLM-270M-Embedding | BidirLM | 57.98 | n_tasks=31; scope=Retrieval tasks (all languages) |
| 140 | vidore/colpali-v1.2 | vidore | 57.64 | n_tasks=56; scope=Retrieval tasks (all languages) |
| 141 | Haon-Chen/e5-omni-3B | Haon-Chen | 57.35 | n_tasks=105; scope=Retrieval tasks (all languages) |
| 142 | Qwen/Qwen3-VL-Embedding-2B | Qwen | 57.33 | n_tasks=46; scope=Retrieval tasks (all languages) |
| 143 | encord-team/ebind-audio-vision | encord-team | 57.2 | n_tasks=74; scope=Retrieval tasks (all languages) |
| 144 | NovaSearch/stella_en_1.5B_v5 | NovaSearch | 57.02 | n_tasks=68; scope=Retrieval tasks (all languages) |
| 145 | mongodb/voyage-multimodal-3 | mongodb | 56.86 | n_tasks=110; scope=Retrieval tasks (all languages) |
| 146 | HIT-TMG/KaLM-embedding-multilingual-mini-instruct-v1 | HIT-TMG | 56.78 | n_tasks=75; scope=Retrieval tasks (all languages) |
| 147 | HIT-TMG/KaLM-embedding-multilingual-mini-instruct-v2 | HIT-TMG | 56.43 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 148 | intfloat/multilingual-e5-small | intfloat | 56.07 | n_tasks=220; scope=Retrieval tasks (all languages) |
| 149 | Alibaba-NLP/gme-Qwen2-VL-7B-Instruct | Alibaba-NLP | 56.03 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 150 | infgrad/Jasper-Token-Compression-600M | infgrad | 55.82 | n_tasks=74; scope=Retrieval tasks (all languages) |
| 151 | eagerworks/eager-embed-v1 | eagerworks | 55.8 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 152 | facebook/pe-av-base | facebook | 55.55 | n_tasks=74; scope=Retrieval tasks (all languages) |
| 153 | HIT-TMG/KaLM-embedding-multilingual-mini-instruct-v1.5 | HIT-TMG | 55.53 | n_tasks=35; scope=Retrieval tasks (all languages) |
| 154 | openai/text-embedding-3-small | openai | 55.16 | n_tasks=76; scope=Retrieval tasks (all languages) |
| 155 | athrael-soju/ColUltraVBERT | athrael-soju | 54.71 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 156 | vidore/colpali-v1.3 | vidore | 54.61 | n_tasks=73; scope=Retrieval tasks (all languages) |
| 157 | VAGOsolutions/SauerkrautLM-ColQwen3-1.7b-Turbo-v0.1 | VAGOsolutions | 54.46 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 158 | ibm-granite/granite-embedding-97m-multilingual-r2 | ibm-granite | 54.33 | n_tasks=81; scope=Retrieval tasks (all languages) |
| 159 | facebook/pe-av-small | facebook | 54.25 | n_tasks=74; scope=Retrieval tasks (all languages) |
| 160 | ibm-granite/granite-embedding-107m-multilingual | ibm-granite | 54.23 | n_tasks=74; scope=Retrieval tasks (all languages) |
| 161 | Omartificial-Intelligence-Space/Arabic-labse-Matryoshka | Omartificial-Intelligence-Space | 53.76 | n_tasks=69; scope=Retrieval tasks (all languages) |
| 162 | BAAI/bge-m3-unsupervised | BAAI | 53.74 | n_tasks=36; scope=Retrieval tasks (all languages) |
| 163 | nanovdr/NanoVDR-S-Multi | nanovdr | 53.48 | n_tasks=64; scope=Retrieval tasks (all languages) |
| 164 | DataScience-UIBK/uibk-embedding-v1 | DataScience-UIBK | 53.31 | n_tasks=69; scope=Retrieval tasks (all languages) |
| 165 | vidore/colqwen2-v1.0 | vidore | 52.87 | n_tasks=23; scope=Retrieval tasks (all languages) |
| 166 | Alibaba-NLP/gme-Qwen2-VL-2B-Instruct | Alibaba-NLP | 52.87 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 167 | ibm-granite/granite-embedding-english-r2 | ibm-granite | 52.63 | n_tasks=27; scope=Retrieval tasks (all languages) |
| 168 | codefuse-ai/F2LLM-v2-80M | codefuse-ai | 52.32 | n_tasks=204; scope=Retrieval tasks (all languages) |
| 169 | KaLM-Embedding/KaLM-embedding-multilingual-mini-instruct-v2.5 | KaLM-Embedding | 52.06 | n_tasks=65; scope=Retrieval tasks (all languages) |
| 170 | Hcompany/NeoMME-800M-Retriever | Hcompany | 51.94 | n_tasks=36; scope=Retrieval tasks (all languages) |
| 171 | royokong/e5-v | royokong | 51.87 | n_tasks=62; scope=Retrieval tasks (all languages) |
| 172 | ibm-granite/granite-embedding-small-english-r2 | ibm-granite | 51.75 | n_tasks=27; scope=Retrieval tasks (all languages) |
| 173 | openai/text-embedding-ada-002 | openai | 51.29 | n_tasks=29; scope=Retrieval tasks (all languages) |
| 174 | w601sxs/b1ade-embed | w601sxs | 50.98 | n_tasks=27; scope=Retrieval tasks (all languages) |
| 175 | mongodb/voyage-large-2-instruct | mongodb | 50.83 | n_tasks=33; scope=Retrieval tasks (all languages) |
| 176 | VAGOsolutions/SauerkrautLM-ColLFM2-450M-v0.1 | VAGOsolutions | 50.29 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 177 | Omartificial-Intelligence-Space/Arabic-all-nli-triplet-Matryoshka | Omartificial-Intelligence-Space | 50.23 | n_tasks=69; scope=Retrieval tasks (all languages) |
| 178 | sentence-transformers/LaBSE | sentence-transformers | 49.31 | n_tasks=127; scope=Retrieval tasks (all languages) |
| 179 | sentence-transformers/paraphrase-multilingual-mpnet-base-v2 | sentence-transformers | 49.0 | n_tasks=103; scope=Retrieval tasks (all languages) |
| 180 | Tevatron/OmniEmbed-v0.1 | Tevatron | 48.33 | n_tasks=105; scope=Retrieval tasks (all languages) |
| 181 | Hcompany/NeoMME-260M-Retriever | Hcompany | 48.29 | n_tasks=36; scope=Retrieval tasks (all languages) |
| 182 | hotchpotch/bekko-static-embedding-v1 | hotchpotch | 47.75 | n_tasks=73; scope=Retrieval tasks (all languages) |
| 183 | VAGOsolutions/SauerkrautLM-ColMinistral3-3b-v0.1 | VAGOsolutions | 47.58 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 184 | omarelshehy/arabic-english-sts-matryoshka | omarelshehy | 47.0 | n_tasks=63; scope=Retrieval tasks (all languages) |
| 185 | RiverRider/motherlode-code-small-en-v0.1 | RiverRider | 46.77 | n_tasks=41; scope=Retrieval tasks (all languages) |
| 186 | sentence-transformers/gtr-t5-large | sentence-transformers | 43.52 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 187 | mteb/baseline-bm25s-subword | mteb | 43.04 | n_tasks=33; scope=Retrieval tasks (all languages) |
| 188 | Omartificial-Intelligence-Space/Arabic-MiniLM-L12-v2-all-nli-triplet | Omartificial-Intelligence-Space | 42.67 | n_tasks=66; scope=Retrieval tasks (all languages) |
| 189 | Gameselo/STS-multilingual-mpnet-base-v2 | Gameselo | 42.2 | n_tasks=64; scope=Retrieval tasks (all languages) |
| 190 | google/text-embedding-004 | google | 42.0 | n_tasks=29; scope=Retrieval tasks (all languages) |
| 191 | minishlab/potion-base-32M | minishlab | 41.18 | n_tasks=58; scope=Retrieval tasks (all languages) |
| 192 | MCINext/Hakim-unsup | MCINext | 41.16 | n_tasks=27; scope=Retrieval tasks (all languages) |
| 193 | prdev/mini-gte | prdev | 41.15 | n_tasks=58; scope=Retrieval tasks (all languages) |
| 194 | sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | sentence-transformers | 40.91 | n_tasks=151; scope=Retrieval tasks (all languages) |
| 195 | MongoDB/mdbr-leaf-mt | MongoDB | 40.45 | n_tasks=58; scope=Retrieval tasks (all languages) |
| 196 | nvidia/omni-embed-nemotron-3b | nvidia | 40.36 | n_tasks=74; scope=Retrieval tasks (all languages) |
| 197 | sentence-transformers/sentence-t5-large | sentence-transformers | 40.27 | n_tasks=27; scope=Retrieval tasks (all languages) |
| 198 | McGill-NLP/LLM2Vec-Mistral-7B-Instruct-v2-mntp-supervised | McGill-NLP | 40.25 | n_tasks=56; scope=Retrieval tasks (all languages) |
| 199 | VPLabs/SearchMap_Preview | VPLabs | 40.15 | n_tasks=37; scope=Retrieval tasks (all languages) |
| 200 | deepvk/USER-bge-m3 | deepvk | 39.57 | n_tasks=68; scope=Retrieval tasks (all languages) |
| 201 | microsoft/xclip-large-patch14 | microsoft | 39.47 | n_tasks=24; scope=Retrieval tasks (all languages) |
| 202 | MCINext/Hakim | MCINext | 39.15 | n_tasks=27; scope=Retrieval tasks (all languages) |
| 203 | athrael-soju/BiUltraVBERT | athrael-soju | 38.82 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 204 | PartAI/Tooka-SBERT-V2-Large | PartAI | 38.72 | n_tasks=27; scope=Retrieval tasks (all languages) |
| 205 | mteb/baseline-bm25s | mteb | 38.68 | n_tasks=212; scope=Retrieval tasks (all languages) |
| 206 | yibinlei/LENS-d8000 | yibinlei | 38.2 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 207 | PartAI/Tooka-SBERT-V2-Small | PartAI | 37.86 | n_tasks=27; scope=Retrieval tasks (all languages) |
| 208 | yibinlei/LENS-d4000 | yibinlei | 37.32 | n_tasks=22; scope=Retrieval tasks (all languages) |
| 209 | minishlab/potion-multilingual-128M | minishlab | 37.15 | n_tasks=204; scope=Retrieval tasks (all languages) |
| 210 | sentence-transformers/sentence-t5-base | sentence-transformers | 37.15 | n_tasks=27; scope=Retrieval tasks (all languages) |
| 211 | sentence-transformers/static-similarity-mrl-multilingual-v1 | sentence-transformers | 36.93 | n_tasks=206; scope=Retrieval tasks (all languages) |
| 212 | MCINext/Hakim-small | MCINext | 36.89 | n_tasks=27; scope=Retrieval tasks (all languages) |
| 213 | Cohere/Cohere-embed-english-v3.0 | Cohere | 35.72 | n_tasks=66; scope=Retrieval tasks (all languages) |
| 214 | BAAI/bge-base-en | BAAI | 35.12 | n_tasks=30; scope=Retrieval tasks (all languages) |
| 215 | manu/sentence_croissant_alpha_v0.3 | manu | 35.06 | n_tasks=59; scope=Retrieval tasks (all languages) |
| 216 | manu/sentence_croissant_alpha_v0.4 | manu | 34.93 | n_tasks=58; scope=Retrieval tasks (all languages) |
| 217 | NovaSearch/stella_en_400M_v5 | NovaSearch | 34.63 | n_tasks=67; scope=Retrieval tasks (all languages) |
| 218 | intfloat/e5-large-v2 | intfloat | 34.55 | n_tasks=84; scope=Retrieval tasks (all languages) |
| 219 | BAAI/bge-visualized-m3 | BAAI | 34.5 | n_tasks=58; scope=Retrieval tasks (all languages) |
| 220 | microsoft/xclip-base-patch16 | microsoft | 33.98 | n_tasks=24; scope=Retrieval tasks (all languages) |
| 221 | manu/sentence_croissant_alpha_v0.2 | manu | 33.49 | n_tasks=57; scope=Retrieval tasks (all languages) |
| 222 | manveertamber/cadet-embed-base-v1 | manveertamber | 33.37 | n_tasks=50; scope=Retrieval tasks (all languages) |
| 223 | intfloat/e5-base-v2 | intfloat | 32.9 | n_tasks=94; scope=Retrieval tasks (all languages) |
| 224 | google/siglip-large-patch16-256 | google | 32.82 | n_tasks=112; scope=Retrieval tasks (all languages) |
| 225 | nomic-ai/nomic-embed-text-v1-unsupervised | nomic-ai | 32.62 | n_tasks=59; scope=Retrieval tasks (all languages) |
| 226 | google/siglip-large-patch16-384 | google | 32.46 | n_tasks=120; scope=Retrieval tasks (all languages) |
| 227 | Snowflake/snowflake-arctic-embed-l | Snowflake | 32.45 | n_tasks=77; scope=Retrieval tasks (all languages) |
| 228 | Alibaba-NLP/gte-base-en-v1.5 | Alibaba-NLP | 32.44 | n_tasks=25; scope=Retrieval tasks (all languages) |
| 229 | ibm-granite/granite-embedding-125m-english | ibm-granite | 32.4 | n_tasks=69; scope=Retrieval tasks (all languages) |
| 230 | PartAI/Tooka-SBERT | PartAI | 32.38 | n_tasks=28; scope=Retrieval tasks (all languages) |
| 231 | thenlper/gte-large | thenlper | 32.34 | n_tasks=58; scope=Retrieval tasks (all languages) |
| 232 | microsoft/xclip-base-patch32 | microsoft | 31.63 | n_tasks=24; scope=Retrieval tasks (all languages) |
| 233 | BAAI/bge-large-en-v1.5 | BAAI | 31.44 | n_tasks=130; scope=Retrieval tasks (all languages) |
| 234 | intfloat/e5-large | intfloat | 31.33 | n_tasks=71; scope=Retrieval tasks (all languages) |
| 235 | WhereIsAI/UAE-Large-V1 | WhereIsAI | 31.16 | n_tasks=78; scope=Retrieval tasks (all languages) |
| 236 | BAAI/bge-large-en | BAAI | 30.93 | n_tasks=38; scope=Retrieval tasks (all languages) |
| 237 | avsolatorio/GIST-large-Embedding-v0 | avsolatorio | 30.91 | n_tasks=69; scope=Retrieval tasks (all languages) |
| 238 | BAAI/bge-base-en-v1.5 | BAAI | 30.83 | n_tasks=94; scope=Retrieval tasks (all languages) |
| 239 | QuanSun/EVA02-CLIP-bigE-14-plus | QuanSun | 30.78 | n_tasks=58; scope=Retrieval tasks (all languages) |
| 240 | Snowflake/snowflake-arctic-embed-m-long | Snowflake | 30.75 | n_tasks=49; scope=Retrieval tasks (all languages) |
| 241 | google/siglip-so400m-patch14-384 | google | 30.68 | n_tasks=120; scope=Retrieval tasks (all languages) |
| 242 | mixedbread-ai/mxbai-embed-large-v1 | mixedbread-ai | 30.45 | n_tasks=78; scope=Retrieval tasks (all languages) |
| 243 | Snowflake/snowflake-arctic-embed-m | Snowflake | 30.39 | n_tasks=81; scope=Retrieval tasks (all languages) |
| 244 | nomic-ai/nomic-embed-text-v1-ablated | nomic-ai | 30.39 | n_tasks=35; scope=Retrieval tasks (all languages) |
| 245 | Cohere/Cohere-embed-english-light-v3.0 | Cohere | 30.25 | n_tasks=56; scope=Retrieval tasks (all languages) |
| 246 | TIGER-Lab/VLM2Vec-Full | TIGER-Lab | 30.05 | n_tasks=62; scope=Retrieval tasks (all languages) |
| 247 | thenlper/gte-base | thenlper | 30.03 | n_tasks=57; scope=Retrieval tasks (all languages) |
| 248 | TIGER-Lab/VLM2Vec-LoRA | TIGER-Lab | 29.97 | n_tasks=58; scope=Retrieval tasks (all languages) |
| 249 | laion/CLIP-ViT-bigG-14-laion2B-39B-b160k | laion | 29.78 | n_tasks=112; scope=Retrieval tasks (all languages) |
| 250 | deepfile/embedder-100p | deepfile | 29.76 | n_tasks=62; scope=Retrieval tasks (all languages) |
| 251 | google/siglip-base-patch16-512 | google | 29.5 | n_tasks=120; scope=Retrieval tasks (all languages) |
| 252 | intfloat/e5-small-v2 | intfloat | 29.21 | n_tasks=83; scope=Retrieval tasks (all languages) |
| 253 | QuanSun/EVA02-CLIP-bigE-14 | QuanSun | 29.12 | n_tasks=58; scope=Retrieval tasks (all languages) |
| 254 | nomic-ai/nomic-embed-text-v1 | nomic-ai | 28.98 | n_tasks=61; scope=Retrieval tasks (all languages) |
| 255 | intfloat/e5-base | intfloat | 28.94 | n_tasks=70; scope=Retrieval tasks (all languages) |
| 256 | google/siglip-base-patch16-256-multilingual | google | 28.84 | n_tasks=120; scope=Retrieval tasks (all languages) |
| 257 | avsolatorio/GIST-Embedding-v0 | avsolatorio | 28.83 | n_tasks=69; scope=Retrieval tasks (all languages) |
| 258 | Snowflake/snowflake-arctic-embed-m-v1.5 | Snowflake | 28.48 | n_tasks=68; scope=Retrieval tasks (all languages) |
| 259 | ibm-granite/granite-embedding-30m-english | ibm-granite | 28.17 | n_tasks=69; scope=Retrieval tasks (all languages) |
| 260 | sdadas/mmlw-e5-large | sdadas | 28.16 | n_tasks=63; scope=Retrieval tasks (all languages) |
| 261 | Snowflake/snowflake-arctic-embed-s | Snowflake | 27.96 | n_tasks=68; scope=Retrieval tasks (all languages) |
| 262 | BAAI/bge-small-en-v1.5 | BAAI | 27.87 | n_tasks=101; scope=Retrieval tasks (all languages) |
| 263 | Haon-Chen/speed-embedding-7b-instruct | Haon-Chen | 27.82 | n_tasks=50; scope=Retrieval tasks (all languages) |
| 264 | vidore/colSmol-256M | vidore | 27.8 | n_tasks=30; scope=Retrieval tasks (all languages) |
| 265 | sentence-transformers/static-retrieval-mrl-en-v1 | sentence-transformers | 27.77 | n_tasks=39; scope=Retrieval tasks (all languages) |
| 266 | google/siglip-base-patch16-384 | google | 27.74 | n_tasks=120; scope=Retrieval tasks (all languages) |
| 267 | thenlper/gte-small | thenlper | 27.57 | n_tasks=63; scope=Retrieval tasks (all languages) |
| 268 | sentence-transformers/multi-qa-MiniLM-L6-cos-v1 | sentence-transformers | 27.46 | n_tasks=25; scope=Retrieval tasks (all languages) |
| 269 | infgrad/stella-base-en-v2 | infgrad | 27.4 | n_tasks=62; scope=Retrieval tasks (all languages) |
| 270 | dwzhu/e5-base-4k | dwzhu | 27.37 | n_tasks=62; scope=Retrieval tasks (all languages) |
| 271 | sergeyzh/LaBSE-ru-turbo | sergeyzh | 26.93 | n_tasks=70; scope=Retrieval tasks (all languages) |
| 272 | avsolatorio/NoInstruct-small-Embedding-v0 | avsolatorio | 26.91 | n_tasks=50; scope=Retrieval tasks (all languages) |
| 273 | avsolatorio/GIST-small-Embedding-v0 | avsolatorio | 26.83 | n_tasks=96; scope=Retrieval tasks (all languages) |
| 274 | laion/CLIP-ViT-H-14-laion2B-s32B-b79K | laion | 26.71 | n_tasks=112; scope=Retrieval tasks (all languages) |
| 275 | intfloat/e5-small | intfloat | 26.62 | n_tasks=71; scope=Retrieval tasks (all languages) |
| 276 | laion/CLIP-ViT-g-14-laion2B-s34B-b88K | laion | 26.55 | n_tasks=112; scope=Retrieval tasks (all languages) |
| 277 | shibing624/text2vec-base-multilingual | shibing624 | 26.4 | n_tasks=72; scope=Retrieval tasks (all languages) |
| 278 | jinaai/jina-embedding-b-en-v1 | jinaai | 26.04 | n_tasks=68; scope=Retrieval tasks (all languages) |
| 279 | laion/CLIP-ViT-L-14-DataComp.XL-s13B-b90K | laion | 25.98 | n_tasks=112; scope=Retrieval tasks (all languages) |
| 280 | nomic-ai/nomic-embed-text-v1.5 | nomic-ai | 25.95 | n_tasks=66; scope=Retrieval tasks (all languages) |
| 281 | abhinand/MedEmbed-small-v0.1 | abhinand | 25.75 | n_tasks=68; scope=Retrieval tasks (all languages) |
| 282 | QuanSun/EVA02-CLIP-L-14 | QuanSun | 25.74 | n_tasks=58; scope=Retrieval tasks (all languages) |
| 283 | kakaobrain/align-base | kakaobrain | 25.22 | n_tasks=58; scope=Retrieval tasks (all languages) |
| 284 | cointegrated/LaBSE-en-ru | cointegrated | 24.51 | n_tasks=69; scope=Retrieval tasks (all languages) |
| 285 | laion/CLIP-ViT-L-14-laion2B-s32B-b82K | laion | 24.49 | n_tasks=112; scope=Retrieval tasks (all languages) |
| 286 | Snowflake/snowflake-arctic-embed-xs | Snowflake | 24.22 | n_tasks=81; scope=Retrieval tasks (all languages) |
| 287 | sdadas/mmlw-roberta-large | sdadas | 24.17 | n_tasks=65; scope=Retrieval tasks (all languages) |
| 288 | google/siglip-base-patch16-256 | google | 24.15 | n_tasks=120; scope=Retrieval tasks (all languages) |
| 289 | Mihaiii/Ivysaur | Mihaiii | 24.05 | n_tasks=62; scope=Retrieval tasks (all languages) |
| 290 | bigscience/sgpt-bloom-7b1-msmarco | bigscience | 23.98 | n_tasks=57; scope=Retrieval tasks (all languages) |
| 291 | sdadas/mmlw-e5-base | sdadas | 23.69 | n_tasks=68; scope=Retrieval tasks (all languages) |
| 292 | sentence-transformers/all-mpnet-base-v2 | sentence-transformers | 23.56 | n_tasks=140; scope=Retrieval tasks (all languages) |
| 293 | sentence-transformers/all-MiniLM-L12-v2 | sentence-transformers | 23.41 | n_tasks=100; scope=Retrieval tasks (all languages) |
| 294 | google/siglip-base-patch16-224 | google | 22.89 | n_tasks=120; scope=Retrieval tasks (all languages) |
| 295 | avsolatorio/GIST-all-MiniLM-L6-v2 | avsolatorio | 22.72 | n_tasks=68; scope=Retrieval tasks (all languages) |
| 296 | ai-forever/ru-en-RoSBERTa | ai-forever | 22.65 | n_tasks=65; scope=Retrieval tasks (all languages) |
| 297 | Salesforce/blip-itm-large-coco | Salesforce | 22.63 | n_tasks=58; scope=Retrieval tasks (all languages) |
| 298 | laion/CLIP-ViT-B-32-DataComp.XL-s13B-b90K | laion | 22.41 | n_tasks=58; scope=Retrieval tasks (all languages) |
| 299 | sdadas/mmlw-roberta-base | sdadas | 22.09 | n_tasks=65; scope=Retrieval tasks (all languages) |
| 300 | Salesforce/blip-itm-large-flickr | Salesforce | 22.01 | n_tasks=58; scope=Retrieval tasks (all languages) |
| 301 | jinaai/jina-embedding-s-en-v1 | jinaai | 21.99 | n_tasks=68; scope=Retrieval tasks (all languages) |
| 302 | sdadas/mmlw-e5-small | sdadas | 21.52 | n_tasks=68; scope=Retrieval tasks (all languages) |
| 303 | brahmairesearch/slx-v0.1 | brahmairesearch | 21.41 | n_tasks=62; scope=Retrieval tasks (all languages) |
| 304 | QuanSun/EVA02-CLIP-B-16 | QuanSun | 21.41 | n_tasks=58; scope=Retrieval tasks (all languages) |
| 305 | sentence-transformers/all-MiniLM-L6-v2 | sentence-transformers | 21.24 | n_tasks=106; scope=Retrieval tasks (all languages) |
| 306 | laion/CLIP-ViT-B-16-DataComp.XL-s13B-b90K | laion | 21.18 | n_tasks=112; scope=Retrieval tasks (all languages) |
| 307 | Salesforce/blip-itm-base-coco | Salesforce | 21.1 | n_tasks=58; scope=Retrieval tasks (all languages) |
| 308 | openai/clip-vit-large-patch14 | openai | 21.09 | n_tasks=120; scope=Retrieval tasks (all languages) |
| 309 | jinaai/jina-clip-v1 | jinaai | 20.89 | n_tasks=62; scope=Retrieval tasks (all languages) |
| 310 | Mihaiii/gte-micro-v4 | Mihaiii | 20.32 | n_tasks=90; scope=Retrieval tasks (all languages) |
| 311 | McGill-NLP/LLM2Vec-Mistral-7B-Instruct-v2-mntp-unsup-simcse | McGill-NLP | 20.16 | n_tasks=56; scope=Retrieval tasks (all languages) |
| 312 | Mihaiii/Bulbasaur | Mihaiii | 19.82 | n_tasks=90; scope=Retrieval tasks (all languages) |
| 313 | nomic-ai/nomic-embed-vision-v1.5 | nomic-ai | 19.19 | n_tasks=58; scope=Retrieval tasks (all languages) |
| 314 | encord-team/ebind-full | encord-team | 18.55 | n_tasks=105; scope=Retrieval tasks (all languages) |
| 315 | Salesforce/blip-itm-base-flickr | Salesforce | 18.24 | n_tasks=58; scope=Retrieval tasks (all languages) |
| 316 | laion/CLIP-ViT-B-32-laion2B-s34B-b79K | laion | 17.84 | n_tasks=112; scope=Retrieval tasks (all languages) |
| 317 | Salesforce/blip2-opt-2.7b | Salesforce | 17.6 | n_tasks=58; scope=Retrieval tasks (all languages) |
| 318 | deepvk/USER-base | deepvk | 17.34 | n_tasks=60; scope=Retrieval tasks (all languages) |
| 319 | BAAI/bge-visualized-base | BAAI | 17.07 | n_tasks=58; scope=Retrieval tasks (all languages) |
| 320 | openai/clip-vit-base-patch16 | openai | 16.68 | n_tasks=121; scope=Retrieval tasks (all languages) |
| 321 | Salesforce/blip2-opt-6.7b-coco | Salesforce | 16.66 | n_tasks=58; scope=Retrieval tasks (all languages) |
| 322 | Mihaiii/Wartortle | Mihaiii | 16.36 | n_tasks=68; scope=Retrieval tasks (all languages) |
| 323 | sbunlp/fabert | sbunlp | 16.33 | n_tasks=28; scope=Retrieval tasks (all languages) |
| 324 | izhx/udever-bloom-1b1 | izhx | 15.91 | n_tasks=50; scope=Retrieval tasks (all languages) |
| 325 | Mihaiii/Venusaur | Mihaiii | 15.05 | n_tasks=62; scope=Retrieval tasks (all languages) |
| 326 | minishlab/potion-base-8M | minishlab | 15.01 | n_tasks=67; scope=Retrieval tasks (all languages) |
| 327 | aari1995/German_Semantic_STS_V2 | aari1995 | 14.45 | n_tasks=62; scope=Retrieval tasks (all languages) |
| 328 | izhx/udever-bloom-7b1 | izhx | 14.25 | n_tasks=41; scope=Retrieval tasks (all languages) |
| 329 | sergeyzh/rubert-tiny-turbo | sergeyzh | 14.24 | n_tasks=70; scope=Retrieval tasks (all languages) |
| 330 | Mihaiii/Squirtle | Mihaiii | 14.23 | n_tasks=68; scope=Retrieval tasks (all languages) |
| 331 | Mihaiii/gte-micro | Mihaiii | 13.73 | n_tasks=62; scope=Retrieval tasks (all languages) |
| 332 | facebook/SONAR | facebook | 13.48 | n_tasks=24; scope=Retrieval tasks (all languages) |
| 333 | minishlab/potion-base-4M | minishlab | 13.44 | n_tasks=67; scope=Retrieval tasks (all languages) |
| 334 | consciousAI/cai-lunaris-text-embeddings | consciousAI | 13.31 | n_tasks=62; scope=Retrieval tasks (all languages) |
| 335 | minishlab/M2V_base_glove_subword | minishlab | 12.97 | n_tasks=67; scope=Retrieval tasks (all languages) |
| 336 | LanguageBind/LanguageBind_Omni | LanguageBind | 12.79 | n_tasks=44; scope=Retrieval tasks (all languages) |
| 337 | minishlab/M2V_base_glove | minishlab | 12.45 | n_tasks=61; scope=Retrieval tasks (all languages) |
| 338 | minishlab/M2V_base_output | minishlab | 12.19 | n_tasks=67; scope=Retrieval tasks (all languages) |
| 339 | silma-ai/silma-embeddding-matryoshka-v0.1 | silma-ai | 12.16 | n_tasks=62; scope=Retrieval tasks (all languages) |
| 340 | openai/clip-vit-base-patch32 | openai | 11.31 | n_tasks=74; scope=Retrieval tasks (all languages) |
| 341 | m3hrdadfi/roberta-zwnj-wnli-mean-tokens | m3hrdadfi | 11.11 | n_tasks=28; scope=Retrieval tasks (all languages) |
| 342 | m3hrdadfi/bert-zwnj-wnli-mean-tokens | m3hrdadfi | 11.04 | n_tasks=28; scope=Retrieval tasks (all languages) |
| 343 | PartAI/TookaBERT-Base | PartAI | 10.97 | n_tasks=28; scope=Retrieval tasks (all languages) |
| 344 | HooshvareLab/bert-base-parsbert-uncased | HooshvareLab | 10.72 | n_tasks=28; scope=Retrieval tasks (all languages) |
| 345 | minishlab/potion-base-2M | minishlab | 10.68 | n_tasks=67; scope=Retrieval tasks (all languages) |
| 346 | izhx/udever-bloom-3b | izhx | 10.28 | n_tasks=42; scope=Retrieval tasks (all languages) |
| 347 | myrkur/sentence-transformer-parsbert-fa | myrkur | 9.88 | n_tasks=28; scope=Retrieval tasks (all languages) |
| 348 | Omartificial-Intelligence-Space/Arabert-all-nli-triplet-Matryoshka | Omartificial-Intelligence-Space | 9.7 | n_tasks=69; scope=Retrieval tasks (all languages) |
| 349 | cointegrated/rubert-tiny2 | cointegrated | 7.92 | n_tasks=68; scope=Retrieval tasks (all languages) |
| 350 | Omartificial-Intelligence-Space/Arabic-mpnet-base-all-nli-triplet | Omartificial-Intelligence-Space | 7.75 | n_tasks=69; scope=Retrieval tasks (all languages) |
| 351 | Jaume/gemma-2b-embeddings | Jaume | 6.75 | n_tasks=48; scope=Retrieval tasks (all languages) |
| 352 | DeepPavlov/rubert-base-cased-sentence | DeepPavlov | 6.27 | n_tasks=69; scope=Retrieval tasks (all languages) |
| 353 | Omartificial-Intelligence-Space/Marbert-all-nli-triplet-Matryoshka | Omartificial-Intelligence-Space | 6.08 | n_tasks=69; scope=Retrieval tasks (all languages) |
| 354 | cointegrated/rubert-tiny | cointegrated | 4.95 | n_tasks=68; scope=Retrieval tasks (all languages) |
| 355 | izhx/udever-bloom-560m | izhx | 4.94 | n_tasks=50; scope=Retrieval tasks (all languages) |
| 356 | Salesforce/blip-image-captioning-large | Salesforce | 4.81 | n_tasks=52; scope=Retrieval tasks (all languages) |
| 357 | ai-forever/sbert_large_mt_nlu_ru | ai-forever | 4.48 | n_tasks=68; scope=Retrieval tasks (all languages) |
| 358 | jinaai/jina-embeddings-v2-small-en | jinaai | 4.18 | n_tasks=59; scope=Retrieval tasks (all languages) |
| 359 | Salesforce/blip-image-captioning-base | Salesforce | 4.18 | n_tasks=52; scope=Retrieval tasks (all languages) |
| 360 | Qwen/Qwen2.5-Omni-3B | Qwen | 4.16 | n_tasks=83; scope=Retrieval tasks (all languages) |
| 361 | DeepPavlov/distilrubert-small-cased-conversational | DeepPavlov | 4.15 | n_tasks=69; scope=Retrieval tasks (all languages) |
| 362 | DeepPavlov/rubert-base-cased | DeepPavlov | 3.78 | n_tasks=63; scope=Retrieval tasks (all languages) |
| 363 | malenia1/ternary-weight-embedding | malenia1 | 3.76 | n_tasks=68; scope=Retrieval tasks (all languages) |
| 364 | jinaai/jina-embeddings-v2-base-en | jinaai | 3.61 | n_tasks=62; scope=Retrieval tasks (all languages) |
| 365 | ai-forever/sbert_large_nlu_ru | ai-forever | 3.47 | n_tasks=68; scope=Retrieval tasks (all languages) |
| 366 | laion/larger_clap_general | laion | 3.43 | n_tasks=36; scope=Retrieval tasks (all languages) |
| 367 | Qwen/Qwen2-Audio-7B | Qwen | 3.28 | n_tasks=36; scope=Retrieval tasks (all languages) |
| 368 | laion/larger_clap_music_and_speech | laion | 3.26 | n_tasks=36; scope=Retrieval tasks (all languages) |
| 369 | laion/clap-htsat-unfused | laion | 3.25 | n_tasks=36; scope=Retrieval tasks (all languages) |
| 370 | microsoft/msclap-2023 | microsoft | 3.22 | n_tasks=36; scope=Retrieval tasks (all languages) |
| 371 | Qwen/Qwen2.5-Omni-7B | Qwen | 3.19 | n_tasks=83; scope=Retrieval tasks (all languages) |
| 372 | laion/clap-htsat-fused | laion | 3.09 | n_tasks=36; scope=Retrieval tasks (all languages) |
| 373 | microsoft/msclap-2022 | microsoft | 3.01 | n_tasks=36; scope=Retrieval tasks (all languages) |
| 374 | microsoft/speecht5_multimodal | microsoft | 2.56 | n_tasks=36; scope=Retrieval tasks (all languages) |
| 375 | OpenMuQ/MuQ-MuLan-large | OpenMuQ | 2.45 | n_tasks=36; scope=Retrieval tasks (all languages) |
| 376 | deepvk/deberta-v1-base | deepvk | 2.44 | n_tasks=69; scope=Retrieval tasks (all languages) |
| 377 | lyrebird/wav2clip | lyrebird | 2.22 | n_tasks=36; scope=Retrieval tasks (all languages) |
| 378 | laion/larger_clap_music | laion | 2.07 | n_tasks=36; scope=Retrieval tasks (all languages) |
| 379 | mteb/baseline-random-encoder | mteb | 0.91 | n_tasks=38; scope=Retrieval tasks (all languages) |

## 3. 表格机器学习（TabArena Elo）

- **category_id**: `tabarena_elo`
- **来源**: [TabArena Leaderboard](https://huggingface.co/spaces/TabArena/leaderboard)
- **指标**: Elo (pairwise rating)
- **数据日期 (as_of)**: 2026-11-06
- **行数**: 114
- **口径说明**: 来源：Space 仓库内公开 CSV data/entrants_models/imputation_yes/splits_all/tasks_all/datasets_all/website_leaderboard.csv（Space lastModified 2026-11-06，现役榜）。口径：entrants=models（仅基础模型，不含 open/llm/api 组合池），imputation=yes，splits=all，tasks=all，datasets=all。排名按 Elo 降序自行编号（榜单自身另有 Rank 列，该列含义为平均排名而非本表顺序）。Elo 是对参与模型两两比较得出的评分，因此不同 entrants 池不可直接横向比较。

| Rank | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | Causilo 1.5 (default) | Nums AI | 2026.0 | elo_ci_95_band=+175/-104; improvability_pct=3.317; type=Foundation Model; hardware=GPU; verified=True |
| 2 | LimiX-2-1016 (default) | Stable AI & Tsinghua University | 2004.0 | elo_ci_95_band=+139/-85; improvability_pct=4.227; type=Foundation Model; hardware=GPU; verified=True |
| 3 | Kumo-Tabular (default) | NVIDIA | 1973.0 | elo_ci_95_band=+151/-94; improvability_pct=5.165; type=Foundation Model; hardware=GPU; verified=True |
| 4 | Kumo-Tabular-Medium (default) | NVIDIA | 1910.0 | elo_ci_95_band=+98/-73; improvability_pct=6.55; type=Foundation Model; hardware=GPU; verified=True |
| 5 | Seldon (default) | Neuralk-AI | 1908.0 | elo_ci_95_band=+149/-95; improvability_pct=6.024; type=Foundation Model; hardware=GPU; verified=True |
| 6 | TabPFN-3.5 (default) | Prior Labs | 1868.0 | elo_ci_95_band=+98/-62; improvability_pct=8.123; type=Foundation Model; hardware=GPU; verified=True |
| 7 | Inpriora (default) | Ant Group | 1835.0 | elo_ci_95_band=+95/-64; improvability_pct=8.087; type=Foundation Model; hardware=GPU; verified=True |
| 8 | Seldon-Mini (default) | Neuralk-AI | 1818.0 | elo_ci_95_band=+81/-62; improvability_pct=8.827; type=Foundation Model; hardware=GPU; verified=True |
| 9 | Kumo-Tabular-Small (default) | NVIDIA | 1800.0 | elo_ci_95_band=+75/-54; improvability_pct=9.455; type=Foundation Model; hardware=GPU; verified=True |
| 10 | Lattice (default) | Nanjing University | 1798.0 | elo_ci_95_band=+82/-57; improvability_pct=8.893; type=Foundation Model; hardware=GPU; verified=True |
| 11 | TabFM (default) | Google Research | 1795.0 | elo_ci_95_band=+99/-95; improvability_pct=7.281; type=Foundation Model; hardware=GPU; verified=True |
| 12 | Causilo (default) | Nums AI | 1782.0 | elo_ci_95_band=+73/-48; improvability_pct=9.633; type=Foundation Model; hardware=GPU; verified=True |
| 13 | TabPFN-3.5-Fast (default) | Prior Labs | 1780.0 | elo_ci_95_band=+87/-54; improvability_pct=9.5; type=Foundation Model; hardware=GPU; verified=True |
| 14 | Mitra-v2 (default) | Amazon | 1770.0 | elo_ci_95_band=+88/-64; improvability_pct=8.975; type=Foundation Model; hardware=GPU; verified=True |
| 15 | EXAONE-Tabular (default) | LG AI Research | 1744.0 | elo_ci_95_band=+67/-47; improvability_pct=10.208; type=Foundation Model; hardware=GPU; verified=True |
| 16 | TabSil (default) | Aiden-Jeon | 1726.0 | elo_ci_95_band=+76/-54; improvability_pct=9.67; type=Foundation Model; hardware=GPU; verified=True |
| 17 | Lattice-tiny (default) | Nanjing University | 1679.0 | elo_ci_95_band=+62/-40; improvability_pct=10.97; type=Foundation Model; hardware=GPU; verified=True |
| 18 | TabAbax (default) | TabAbax | 1674.0 | elo_ci_95_band=+71/-56; improvability_pct=11.667; type=Foundation Model; hardware=GPU; verified=True |
| 19 | TabPFN-3 (default) | Prior Labs | 1629.0 | elo_ci_95_band=+56/-46; improvability_pct=12.197; type=Foundation Model; hardware=GPU; verified=True |
| 20 | Xiaomi-TabLDM (default) | Xiaomi | 1590.0 | elo_ci_95_band=+56/-55; improvability_pct=12.675; type=Foundation Model; hardware=GPU; verified=True |
| 21 | TabPFN-2.6 (default) | Prior Labs | 1580.0 | elo_ci_95_band=+48/-36; improvability_pct=13.408; type=Foundation Model; hardware=GPU; verified=True |
| 22 | TabICLv2 (default) | Inria | 1567.0 | elo_ci_95_band=+51/-50; improvability_pct=12.949; type=Foundation Model; hardware=GPU; verified=True |
| 23 | TabH2O (default) | H2O.ai | 1566.0 | elo_ci_95_band=+48/-52; improvability_pct=13.562; type=Foundation Model; hardware=GPU; verified=True |
| 24 | RealTabPFN-2.5 (tuned + ensembled) | Prior Labs | 1565.0 | elo_ci_95_band=+51/-40; improvability_pct=13.132; type=Foundation Model; hardware=GPU; verified=True |
| 25 | RealTabPFN-2.5 (tuned) | Prior Labs | 1532.0 | elo_ci_95_band=+47/-40; improvability_pct=13.791; type=Foundation Model; hardware=GPU; verified=True |
| 26 | TabDPT-1.3 (default) | Layer 6 AI | 1523.0 | elo_ci_95_band=+56/-39; improvability_pct=14.639; type=Foundation Model; hardware=GPU; verified=True |
| 27 | TabM-A (tuned + ensembled) | Yandex Research | 1515.0 | elo_ci_95_band=+34/-28; improvability_pct=15.146; type=Neural Network; hardware=GPU; verified=True |
| 28 | RealTabPFN-2.5 (default) | Prior Labs | 1503.0 | elo_ci_95_band=+48/-38; improvability_pct=14.348; type=Foundation Model; hardware=GPU; verified=True |
| 29 | FTFM (default) | University of Technology Nuremberg | 1499.0 | elo_ci_95_band=+95/-101; improvability_pct=13.843; type=Foundation Model; hardware=GPU; verified=True |
| 30 | RealMLP (tuned + ensembled) | University of Stuttgart & Inria | 1480.0 | elo_ci_95_band=+39/-42; improvability_pct=15.453; type=Neural Network; hardware=GPU; verified=True |
| 31 | TabDPT-Turbo (default) | Layer 6 AI | 1437.0 | elo_ci_95_band=+52/-42; improvability_pct=16.471; type=Foundation Model; hardware=GPU |
| 32 | TabDPT (tuned + ensembled) | Layer 6 AI | 1435.0 | elo_ci_95_band=+50/-45; improvability_pct=16.351; type=Foundation Model; hardware=GPU; verified=True |
| 33 | MLP-A (tuned + ensembled) | Yandex Research | 1426.0 | elo_ci_95_band=+31/-28; improvability_pct=16.697; type=Neural Network; hardware=GPU; verified=True |
| 34 | LightPFN (default) | — | 1426.0 | elo_ci_95_band=+49/-56; improvability_pct=16.522; type=Foundation Model; hardware=GPU; verified=True |
| 35 | TabM (tuned + ensembled) | Yandex Research | 1426.0 | elo_ci_95_band=+43/-36; improvability_pct=16.564; type=Neural Network; hardware=GPU; verified=True |
| 36 | TabM-A (tuned) | Yandex Research | 1418.0 | elo_ci_95_band=+35/-34; improvability_pct=16.742; type=Neural Network; hardware=GPU; verified=True |
| 37 | RealMLP (tuned) | University of Stuttgart & Inria | 1411.0 | elo_ci_95_band=+38/-46; improvability_pct=16.69; type=Neural Network; hardware=GPU; verified=True |
| 38 | LightGBM (tuned + ensembled) | Microsoft | 1410.0 | elo_ci_95_band=+25/-29; improvability_pct=17.453; type=Tree-based; hardware=CPU; verified=True |
| 39 | CatBoost (tuned + ensembled) | Yandex | 1401.0 | elo_ci_95_band=+31/-35; improvability_pct=17.095; type=Tree-based; hardware=CPU; verified=True |
| 40 | CatBoost (tuned) | Yandex | 1390.0 | elo_ci_95_band=+31/-31; improvability_pct=17.311; type=Tree-based; hardware=CPU; verified=True |
| 41 | TabDPT (tuned) | Layer 6 AI | 1387.0 | elo_ci_95_band=+49/-52; improvability_pct=17.396; type=Foundation Model; hardware=GPU; verified=True |
| 42 | iLTM (tuned + ensembled) | Stanford University | 1385.0 | elo_ci_95_band=+36/-40; improvability_pct=17.748; type=Foundation Model; hardware=GPU; verified=True |
| 43 | TabM (tuned) | Yandex Research | 1375.0 | elo_ci_95_band=+43/-33; improvability_pct=17.395; type=Neural Network; hardware=GPU; verified=True |
| 44 | ModernNCA (tuned + ensembled) | Nanjing University | 1372.0 | elo_ci_95_band=+58/-48; improvability_pct=18.09; type=Neural Network; hardware=GPU; verified=True |
| 45 | LightGBM (tuned) | Microsoft | 1367.0 | elo_ci_95_band=+26/-28; improvability_pct=18.074; type=Tree-based; hardware=CPU; verified=True |
| 46 | ChimeraBoost (tuned + ensembled) | — | 1367.0 | elo_ci_95_band=+44/-50; improvability_pct=18.391; type=Tree-based; hardware=CPU; verified=True |
| 47 | CatBoost (default) | Yandex | 1363.0 | elo_ci_95_band=+40/-39; improvability_pct=17.919; type=Tree-based; hardware=CPU; verified=True |
| 48 | TabPack (default) | Yandex Research | 1360.0 | elo_ci_95_band=+42/-37; improvability_pct=17.61; type=Neural Network; hardware=GPU; verified=True |
| 49 | XGBoost (tuned + ensembled) | University of Washington | 1359.0 | elo_ci_95_band=+28/-30; improvability_pct=18.181; type=Tree-based; hardware=CPU; verified=True |
| 50 | LimiX (default) | Stable AI & Tsinghua University | 1351.0 | elo_ci_95_band=+73/-58; improvability_pct=17.927; type=Foundation Model; hardware=GPU |
| 51 | ModernNCA (tuned) | Nanjing University | 1342.0 | elo_ci_95_band=+36/-37; improvability_pct=18.418; type=Neural Network; hardware=GPU; verified=True |
| 52 | ChimeraBoost (tuned) | — | 1341.0 | elo_ci_95_band=+46/-50; improvability_pct=18.822; type=Tree-based; hardware=CPU; verified=True |
| 53 | xRFM (tuned + ensembled) | UC San Diego | 1339.0 | elo_ci_95_band=+44/-46; improvability_pct=18.686; type=Other; hardware=GPU; verified=True |
| 54 | TabSwift (default) | Nanjing University | 1337.0 | elo_ci_95_band=+63/-49; improvability_pct=18.531; type=Foundation Model; hardware=GPU |
| 55 | XGBoost (tuned) | University of Washington | 1335.0 | elo_ci_95_band=+28/-29; improvability_pct=18.483; type=Tree-based; hardware=CPU; verified=True |
| 56 | TabPFNv2 (tuned + ensembled) | University of Freiburg | 1334.0 | elo_ci_95_band=+61/-66; improvability_pct=18.992; type=Foundation Model; hardware=GPU; verified=True |
| 57 | CTBoost (tuned + ensembled) | — | 1328.0 | elo_ci_95_band=+41/-51; improvability_pct=19.108; type=Tree-based; hardware=CPU; verified=True |
| 58 | Mitra (default) | Amazon | 1323.0 | elo_ci_95_band=+65/-62; improvability_pct=19.501; type=Foundation Model; hardware=GPU; verified=True |
| 59 | TabDPT (default) | Layer 6 AI | 1316.0 | elo_ci_95_band=+57/-56; improvability_pct=19.551; type=Foundation Model; hardware=GPU; verified=True |
| 60 | TabICL (default) | Inria | 1307.0 | elo_ci_95_band=+48/-59; improvability_pct=19.447; type=Foundation Model; hardware=GPU; verified=True |
| 61 | ChimeraBoost (default) | — | 1306.0 | elo_ci_95_band=+46/-56; improvability_pct=19.625; type=Tree-based; hardware=CPU; verified=True |
| 62 | MLP-A (tuned) | Yandex Research | 1301.0 | elo_ci_95_band=+34/-35; improvability_pct=19.197; type=Neural Network; hardware=GPU; verified=True |
| 63 | CTBoost (tuned) | — | 1298.0 | elo_ci_95_band=+42/-55; improvability_pct=19.631; type=Tree-based; hardware=CPU; verified=True |
| 64 | xRFM (tuned) | UC San Diego | 1294.0 | elo_ci_95_band=+44/-52; improvability_pct=19.767; type=Other; hardware=GPU; verified=True |
| 65 | TabM (default) | Yandex Research | 1286.0 | elo_ci_95_band=+41/-42; improvability_pct=19.349; type=Neural Network; hardware=GPU; verified=True |
| 66 | iLTM (tuned) | Stanford University | 1285.0 | elo_ci_95_band=+37/-38; improvability_pct=19.506; type=Foundation Model; hardware=GPU; verified=True |
| 67 | TabPFNv2 (tuned) | University of Freiburg | 1281.0 | elo_ci_95_band=+58/-58; improvability_pct=20.425; type=Foundation Model; hardware=GPU; verified=True |
| 68 | BetaTabPFN (default) | — | 1275.0 | elo_ci_95_band=+61/-65; improvability_pct=20.778; type=Foundation Model; hardware=GPU |
| 69 | SAP-RPT-OSS (default) | SAP | 1273.0 | elo_ci_95_band=+65/-64; improvability_pct=20.669; type=Foundation Model; hardware=GPU |
| 70 | TorchMLP (tuned + ensembled) | Amazon | 1270.0 | elo_ci_95_band=+37/-47; improvability_pct=19.543; type=Neural Network; hardware=CPU; verified=True |
| 71 | TabM-A (default) | Yandex Research | 1268.0 | elo_ci_95_band=+39/-44; improvability_pct=19.596; type=Neural Network; hardware=GPU; verified=True |
| 72 | EBM (tuned + ensembled) | Microsoft | 1257.0 | elo_ci_95_band=+43/-44; improvability_pct=20.932; type=Tree-based; hardware=CPU; verified=True |
| 73 | TabPFNv2 (default) | University of Freiburg | 1253.0 | elo_ci_95_band=+62/-70; improvability_pct=21.209; type=Foundation Model; hardware=GPU; verified=True |
| 74 | ModernNCA (default) | Nanjing University | 1242.0 | elo_ci_95_band=+41/-39; improvability_pct=21.429; type=Neural Network; hardware=GPU; verified=True |
| 75 | EBM (tuned) | Microsoft | 1223.0 | elo_ci_95_band=+49/-45; improvability_pct=21.544; type=Tree-based; hardware=CPU; verified=True |
| 76 | RealMLP (default) | University of Stuttgart & Inria | 1218.0 | elo_ci_95_band=+37/-40; improvability_pct=20.845; type=Neural Network; hardware=GPU; verified=True |
| 77 | PrismBoost (tuned + ensembled) | — | 1215.0 | elo_ci_95_band=+48/-51; improvability_pct=22.905; type=Tree-based; hardware=CPU; verified=True |
| 78 | XGBoost (default) | University of Washington | 1207.0 | elo_ci_95_band=+31/-38; improvability_pct=21.106; type=Tree-based; hardware=CPU; verified=True |
| 79 | MLP-A (default) | Yandex Research | 1206.0 | elo_ci_95_band=+42/-51; improvability_pct=21.607; type=Neural Network; hardware=GPU; verified=True |
| 80 | ExtraTrees (tuned + ensembled) | scikit-learn | 1205.0 | elo_ci_95_band=+45/-52; improvability_pct=21.974; type=Tree-based; hardware=CPU; verified=True |
| 81 | TorchMLP (tuned) | Amazon | 1201.0 | elo_ci_95_band=+47/-46; improvability_pct=21.163; type=Neural Network; hardware=CPU; verified=True |
| 82 | FastaiMLP (tuned + ensembled) | fast.ai | 1195.0 | elo_ci_95_band=+57/-65; improvability_pct=21.886; type=Neural Network; hardware=CPU; verified=True |
| 83 | EBM (default) | Microsoft | 1195.0 | elo_ci_95_band=+53/-59; improvability_pct=22.443; type=Tree-based; hardware=CPU; verified=True |
| 84 | APLR (tuned + ensembled) | — | 1187.0 | elo_ci_95_band=+43/-66; improvability_pct=22.538; type=Other; hardware=CPU; verified=True |
| 85 | TabSTAR-v1.1 (default) | Technion | 1183.0 | elo_ci_95_band=+71/-86; improvability_pct=23.752; type=Foundation Model; hardware=GPU; verified=True |
| 86 | LightGBM (default) | Microsoft | 1182.0 | elo_ci_95_band=+35/-33; improvability_pct=21.593; type=Tree-based; hardware=CPU; verified=True |
| 87 | ExtraTrees (tuned) | scikit-learn | 1182.0 | elo_ci_95_band=+49/-66; improvability_pct=22.692; type=Tree-based; hardware=CPU; verified=True |
| 88 | PrismBoost (tuned) | — | 1182.0 | elo_ci_95_band=+44/-49; improvability_pct=23.453; type=Tree-based; hardware=CPU; verified=True |
| 89 | CTBoost (default) | — | 1178.0 | elo_ci_95_band=+66/-66; improvability_pct=23.479; type=Tree-based; hardware=CPU; verified=True |
| 90 | RandomForest (tuned + ensembled) | scikit-learn | 1172.0 | elo_ci_95_band=+53/-55; improvability_pct=22.968; type=Tree-based; hardware=CPU; verified=True |
| 91 | Nori-30M (default) | Synthefy | 1170.0 | elo_ci_95_band=+74/-86; improvability_pct=25.225; type=Foundation Model; hardware=GPU; verified=True |
| 92 | Nori (default) | Synthefy | 1159.0 | elo_ci_95_band=+71/-81; improvability_pct=25.464; type=Foundation Model; hardware=GPU; verified=True |
| 93 | APLR (tuned) | — | 1145.0 | elo_ci_95_band=+53/-68; improvability_pct=23.615; type=Other; hardware=CPU; verified=True |
| 94 | RandomForest (tuned) | scikit-learn | 1139.0 | elo_ci_95_band=+51/-57; improvability_pct=23.643; type=Tree-based; hardware=CPU; verified=True |
| 95 | FastaiMLP (tuned) | fast.ai | 1138.0 | elo_ci_95_band=+59/-69; improvability_pct=23.228; type=Neural Network; hardware=CPU; verified=True |
| 96 | PrismBoost (default) | — | 1126.0 | elo_ci_95_band=+53/-60; improvability_pct=25.073; type=Tree-based; hardware=CPU; verified=True |
| 97 | PerpetualBooster (tuned + ensembled) | Perpetual ML | 1092.0 | elo_ci_95_band=+42/-48; improvability_pct=28.249; type=Tree-based; hardware=CPU; verified=True |
| 98 | OrionMSP (default) | Lexsi Labs | 1087.0 | elo_ci_95_band=+56/-63; improvability_pct=25.711; type=Foundation Model; hardware=GPU |
| 99 | iLTM (default) | Stanford University | 1085.0 | elo_ci_95_band=+52/-64; improvability_pct=25.119; type=Foundation Model; hardware=GPU; verified=True |
| 100 | APLR (default) | — | 1078.0 | elo_ci_95_band=+56/-94; improvability_pct=26.449; type=Other; hardware=CPU; verified=True |
| 101 | TorchMLP (default) | Amazon | 1069.0 | elo_ci_95_band=+42/-54; improvability_pct=24.92; type=Neural Network; hardware=CPU; verified=True |
| 102 | PerpetualBooster (tuned) | Perpetual ML | 1058.0 | elo_ci_95_band=+39/-50; improvability_pct=29.529; type=Tree-based; hardware=CPU; verified=True |
| 103 | xRFM (default) | UC San Diego | 1044.0 | elo_ci_95_band=+56/-70; improvability_pct=28.449; type=Other; hardware=GPU; verified=True |
| 104 | TabFlex (default) | Microsoft | 1012.0 | elo_ci_95_band=+72/-82; improvability_pct=29.498; type=Foundation Model; hardware=GPU |
| 105 | ExtraTrees (default) | scikit-learn | 1011.0 | elo_ci_95_band=+48/-62; improvability_pct=28.111; type=Tree-based; hardware=CPU; verified=True |
| 106 | FastaiMLP (default) | fast.ai | 1004.0 | elo_ci_95_band=+64/-68; improvability_pct=27.625; type=Neural Network; hardware=CPU; verified=True |
| 107 | RandomForest (default) | scikit-learn | 1000.0 | elo_ci_95_band=+43/-51; improvability_pct=28.22; type=Tree-based; hardware=CPU; verified=True |
| 108 | KNN (tuned + ensembled) | scikit-learn | 995.0 | elo_ci_95_band=+68/-90; improvability_pct=29.656; type=Baseline; hardware=CPU; verified=True |
| 109 | Linear (tuned + ensembled) | scikit-learn | 992.0 | elo_ci_95_band=+72/-111; improvability_pct=33.975; type=Baseline; hardware=CPU; verified=True |
| 110 | Linear (tuned) | scikit-learn | 953.0 | elo_ci_95_band=+71/-122; improvability_pct=34.761; type=Baseline; hardware=CPU; verified=True |
| 111 | PerpetualBooster (default) | Perpetual ML | 934.0 | elo_ci_95_band=+42/-69; improvability_pct=33.322; type=Tree-based; hardware=CPU; verified=True |
| 112 | KNN (tuned) | scikit-learn | 892.0 | elo_ci_95_band=+65/-107; improvability_pct=34.389; type=Baseline; hardware=CPU; verified=True |
| 113 | Linear (default) | scikit-learn | 864.0 | elo_ci_95_band=+71/-134; improvability_pct=38.347; type=Baseline; hardware=CPU; verified=True |
| 114 | KNN (default) | scikit-learn | 636.0 | elo_ci_95_band=+93/-111; improvability_pct=47.161; type=Baseline; hardware=CPU; verified=True |

## 4. 自然语言推理 NLI（OpenNLI 综合 skill 分）

- **category_id**: `opennli_overall`
- **来源**: [OpenNLI Leaderboard](https://huggingface.co/spaces/dleemiller/open-nli-leaderboard)
- **指标**: Skill score (calibrated, 0-100)
- **数据日期 (as_of)**: 2026-11-18
- **行数**: 56
- **口径说明**: 来源：静态 Space 的 data/board.json（edition 0.2.11，updated=2026-11-18，现役榜）。口径：44 个数据集（sets）覆盖 4 大类 ['NLI', 'Reasoning', 'Grounding', 'Domain']；skill_method=brier_calibrated，即对原始准确率做校准后的 skill 分数（overall 字段）。排名按 overall 降序自行编号（该榜页面未提供显式 rank 字段）。污染处理规则：flagged cells: min(raw, mean(z-score, kNN-3) imputation from clean cells); sets with < 8 clean models dropped。榜单全部 56 个模型，本表收录前 56 个。

| Rank | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | AbsoluteZero-nli-9b | dleemiller | 84.86 | arch=Qwen3.5; params_approx=8953827840; dataset_mean=85.08; nli=85.46; source=run |
| 2 | AbsoluteZero-nli-4b | dleemiller | 83.72 | arch=Qwen3.5; params_approx=4205766656; dataset_mean=83.94; nli=84.24; source=run |
| 3 | finecat-nli-v2-xl | dleemiller | 82.63 | arch=ModernBERT; params_approx=1031269123; dataset_mean=82.78; nli=83.07; source=run |
| 4 | AbsoluteZero-nli-2b | dleemiller | 82.62 | arch=Qwen3.5; params_approx=1881837376; dataset_mean=82.86; nli=82.46; source=run |
| 5 | finecat-nli-ultra-l | dleemiller | 82.13 | arch=UltraBERT; params_approx=377540611; dataset_mean=82.3; nli=82.27; source=run |
| 6 | finecat-nli-dbv3-l | dleemiller | 81.99 | arch=DeBERTa-v3; params_approx=435064835; dataset_mean=82.12; nli=83.9; source=run |
| 7 | finecat-nli-v2-l | dleemiller | 81.82 | arch=ModernBERT; params_approx=395834371; dataset_mean=82.0; nli=81.88; source=run |
| 8 | finecat-nli-ultra-m | dleemiller | 79.6 | arch=UltraBERT; params_approx=151034883; dataset_mean=79.74; nli=79.08; source=run |
| 9 | finecat-nli-v2-m | dleemiller | 79.42 | arch=ModernBERT; params_approx=149607171; dataset_mean=79.63; nli=78.36; source=run |
| 10 | finecat-nli-dbv3-m | dleemiller | 79.38 | arch=DeBERTa-v3; params_approx=184424451; dataset_mean=79.53; nli=80.47; source=run |
| 11 | pplx-decider-flash-v1.2 | perplexity-ai | 77.79 | arch=Qwen3.5; params_approx=4539265536; dataset_mean=77.89; nli=79.08; source=run |
| 12 | d3-mini | vllm-sr | 77.71 | arch=Qwen3.5; params_approx=4539265536; dataset_mean=77.55; nli=79.42; source=run |
| 13 | finecat-nli-v2-s | dleemiller | 76.93 | arch=ModernBERT; params_approx=68408835; dataset_mean=77.14; nli=75.7; source=run |
| 14 | finecat-nli-v2-s-wsp | dleemiller | 76.79 | arch=ModernBERT; params_approx=68408835; dataset_mean=76.98; nli=75.63; source=run |
| 15 | finecat-nli-dbv3-s | dleemiller | 76.64 | arch=DeBERTa-v3; params_approx=70831107; dataset_mean=76.79; nli=76.97; source=run |
| 16 | finecat-nli-l | dleemiller | 72.92 | arch=ModernBERT; params_approx=395834371; dataset_mean=73.12; nli=77.64; source=run |
| 17 | deberta-base-long-nli | tasksource | 72.84 | arch=DeBERTa-v3; params_approx=184424451; dataset_mean=72.61; nli=75.83; source=run |
| 18 | ModernBERT-large-nli | tasksource | 72.52 | arch=ModernBERT; params_approx=395834371; dataset_mean=72.49; nli=75.11; source=run |
| 19 | finecat-nli-v2-xs | dleemiller | 72.33 | arch=ModernBERT; params_approx=32032131; dataset_mean=72.61; nli=71.34; source=run |
| 20 | d1-3B | LiquidAI | 70.4 | arch=LFM2.5; params_approx=3123483888; dataset_mean=70.84; nli=74.67; source=run |
| 21 | finecat-nli-v2-xxs-wsp | dleemiller | 69.01 | arch=ModernBERT; params_approx=16864003; dataset_mean=69.38; nli=66.87; source=run |
| 22 | finecat-nli-v2-xxs | dleemiller | 68.84 | arch=ModernBERT; params_approx=16864003; dataset_mean=69.21; nli=66.8; source=run |
| 23 | ModernCE-large-nli | dleemiller | 67.84 | arch=ModernBERT; params_approx=395834371; dataset_mean=68.28; nli=72.43; source=run |
| 24 | finecat-nli-m | dleemiller | 67.8 | arch=ModernBERT; params_approx=149607171; dataset_mean=68.05; nli=73.69; source=run |
| 25 | UltraBERT-150M-nli | tasksource | 67.69 | arch=UltraBERT; params_approx=151034883; dataset_mean=67.34; nli=75.35; source=run |
| 26 | DeBERTa-v3-large-mnli-fever-anli-ling-wanli | MoritzLaurer | 67.67 | arch=DeBERTa-v3; params_approx=435065347; dataset_mean=67.89; nli=79.54; source=run |
| 27 | ModernBERT-base-nli | tasksource | 67.24 | arch=ModernBERT; params_approx=149607171; dataset_mean=67.34; nli=71.3; source=run |
| 28 | deberta-small-long-nli | tasksource | 64.73 | arch=DeBERTa-v3; params_approx=141897219; dataset_mean=64.68; nli=69.79; source=run |
| 29 | deberta-v3-large-tasksource-nli | sileod | 63.45 | arch=DeBERTa-v3; params_approx=435065347; dataset_mean=63.53; nli=76.12; source=run |
| 30 | albert-xxlarge-v2-snli_mnli_fever_anli_R1_R2_R3-nli | ynie | 62.76 | arch=ALBERT; params_approx=222607875; dataset_mean=63.16; nli=74.35; source=run |
| 31 | ModernCE-base-nli | dleemiller | 62.73 | arch=ModernBERT; params_approx=149607171; dataset_mean=63.2; nli=68.35; source=run |
| 32 | deberta-v3-base-tasksource-nli | sileod | 62.13 | arch=DeBERTa-v3; params_approx=184424963; dataset_mean=62.4; nli=73.22; source=run |
| 33 | DeBERTa-v3-base-mnli-fever-anli | MoritzLaurer | 61.61 | arch=DeBERTa-v3; params_approx=184424963; dataset_mean=62.11; nli=72.73; source=run |
| 34 | deberta-v3-xsmall-tasksource-nli | sileod | 61.43 | arch=DeBERTa-v3; params_approx=70831107; dataset_mean=61.39; nli=67.91; source=run |
| 35 | bart-large-snli_mnli_fever_anli_R1_R2_R3-nli | ynie | 60.9 | arch=BART; params_approx=407344131; dataset_mean=61.38; nli=72.74; source=run |
| 36 | deberta-v2-xlarge-mnli | microsoft | 60.26 | arch=DeBERTa-v2; params_approx=886958595; dataset_mean=60.76; nli=70.35; source=run |
| 37 | deberta-v2-xxlarge-mnli | microsoft | 59.86 | arch=DeBERTa-v2; params_approx=1566915075; dataset_mean=60.39; nli=71.23; source=run |
| 38 | nli-deberta-v3-large | cross-encoder | 59.1 | arch=DeBERTa-v3; params_approx=435065347; dataset_mean=59.44; nli=69.62; source=run |
| 39 | deberta-xlarge-mnli | microsoft | 59.03 | arch=DeBERTa; params_approx=758856707; dataset_mean=59.47; nli=68.74; source=run |
| 40 | deberta-large-mnli | microsoft | 58.98 | arch=DeBERTa; params_approx=406215683; dataset_mean=59.44; nli=67.95; source=run |
| 41 | electra-large-discriminator-snli_mnli_fever_anli_R1_R2_R3-nli | ynie | 58.87 | arch=ELECTRA; params_approx=335144963; dataset_mean=59.42; nli=70.97; source=run |
| 42 | roberta-large-snli_mnli_fever_anli_R1_R2_R3-nli | ynie | 58.81 | arch=RoBERTa; params_approx=356412419; dataset_mean=59.24; nli=72.78; source=run |
| 43 | bart-large-mnli | facebook | 58.27 | arch=BART; params_approx=407344133; dataset_mean=58.71; nli=66.2; source=run |
| 44 | nli-deberta-v3-base | cross-encoder | 55.99 | arch=DeBERTa-v3; params_approx=184424963; dataset_mean=56.34; nli=66.93; source=run |
| 45 | DeBERTa-v3-base-mnli | MoritzLaurer | 55.39 | arch=DeBERTa-v3; params_approx=184424963; dataset_mean=55.76; nli=66.3; source=run |
| 46 | roberta-large-mnli | FacebookAI | 55.07 | arch=RoBERTa; params_approx=356412419; dataset_mean=55.5; nli=65.07; source=run |
| 47 | distilbart-mnli-12-3 | valhalla | 54.71 | arch=BART; params_approx=256174083; dataset_mean=55.14; nli=64.63; source=run |
| 48 | EttinX-nli-s | dleemiller | 54.68 | arch=ModernBERT; params_approx=68408835; dataset_mean=55.0; nli=64.13; source=run |
| 49 | nli-deberta-base | cross-encoder | 53.41 | arch=DeBERTa; params_approx=139195139; dataset_mean=53.74; nli=63.97; source=run |
| 50 | nli-deberta-v3-xsmall | cross-encoder | 53.01 | arch=DeBERTa-v3; params_approx=70831619; dataset_mean=53.34; nli=64.27; source=run |
| 51 | EttinX-nli-xs | dleemiller | 52.78 | arch=ModernBERT; params_approx=32032131; dataset_mean=53.04; nli=60.53; source=run |
| 52 | nli-deberta-v3-small | cross-encoder | 52.58 | arch=DeBERTa-v3; params_approx=141897731; dataset_mean=52.96; nli=63.53; source=run |
| 53 | nli-roberta-base | cross-encoder | 51.54 | arch=RoBERTa; params_approx=124648453; dataset_mean=51.84; nli=62.84; source=run |
| 54 | nli-MiniLM2-L6-H768 | cross-encoder | 51.26 | arch=RoBERTa; params_approx=82121221; dataset_mean=51.64; nli=62.34; source=run |
| 55 | EttinX-nli-xxs | dleemiller | 50.1 | arch=ModernBERT; params_approx=16864003; dataset_mean=50.4; nli=58.78; source=run |
| 56 | nli-distilroberta-base | cross-encoder | 48.99 | arch=RoBERTa; params_approx=82121221; dataset_mean=49.4; nli=60.22; source=run |

## 5. 视频生成（VBench 文生视频总分）

- **category_id**: `vbench_t2v_total`
- **来源**: [VBench Leaderboard](https://huggingface.co/spaces/Vchitect/VBench_Leaderboard)
- **指标**: Total Score (%)
- **数据日期 (as_of)**: 2026-12-02
- **行数**: 75
- **口径说明**: 来源：Space 的 Gradio 接口 POST https://vchitect-vbench-leaderboard.hf.space/run/get_baseline_df（无参数），返回 Dataframe；排名按该表 Total Score 降序自行编号（榜单页面按字母序展示，无显式 rank 列）。as_of 取本表收录行中最大的 Date 字段（榜内模型提交/评测日期），即 2026-12-02。现役榜：Space lastModified 2026-04-01，但表内存在 2026 年提交记录，仍接受新提交。认证等级含义：🥇 Gold=建模与评测均由 VBench 团队完成；🥈 Silver=合作方采样、VBench 团队评测；🥉 Bronze=模型方自行采样、VBench 团队评测。该表为 VBench 1.0 文生视频（T2V）主榜，含 16 个细粒度维度列，本表仅保留总分及少量汇总列于 extra。本表收录 75 行（榜单全表 75 行）。

| Rank | 模型 | 机构 | 分数 | 备注 |
|---:|---|---|---:|---|
| 1 | HiDream-O1-Video | HiDream.ai | 89.74 | certification=🥈 Silver; sampled_by=HiDream.ai; evaluated_by=VBench Team; date=2026-08-07; quality_score=89.43%; semantic_score=90.99% |
| 2 | LakeMeow | User Upload | 89.71 | certification=🥈 Silver; sampled_by=User Upload; evaluated_by=VBench Team; date=2026-12-02; quality_score=89.42%; semantic_score=90.88% |
| 3 | Vivy-R-Vision-3B | User Upload | 89.69 | certification=🥈 Silver; sampled_by=User Upload; evaluated_by=VBench Team; date=2026-10-19; quality_score=89.37%; semantic_score=90.98% |
| 4 | IPOW | IPOW | 88.26 | certification=🥈 Silver; sampled_by=IPOW; evaluated_by=VBench Team; date=2025-08-06; quality_score=87.83%; semantic_score=90.01% |
| 5 | Vidu Q1 (2025-04-17) | ShengShu Team | 87.41 | certification=🥈 Silver; sampled_by=ShengShu Team; evaluated_by=VBench Team; date=2025-04-21; quality_score=87.28%; semantic_score=87.94% |
| 6 | IPOC (2025-04-14) | IPOC Team | 86.57 | certification=🥈 Silver; sampled_by=IPOC Team; evaluated_by=VBench Team; date=2025-04-14; quality_score=87.00%; semantic_score=84.84% |
| 7 | JT3.5 | JiuTianCV | 86.47 | certification=🥈 Silver; sampled_by=JiuTianCV; evaluated_by=VBench Team; date=2025-07-30; quality_score=87.04%; semantic_score=84.19% |
| 8 | Wan2.1 (2025-02-24) | Wan Team | 86.22 | certification=🥈 Silver; sampled_by=Wan Team; evaluated_by=VBench Team; date=2025-02-24; quality_score=86.67%; semantic_score=84.44% |
| 9 | IPOC | IPOC Team | 85.71 | certification=🥈 Silver; sampled_by=IPOC Team; evaluated_by=VBench Team; date=2025-02-28; quality_score=86.12%; semantic_score=84.09% |
| 10 | MiracleVision V5 | MVV Team | 85.23 | certification=🥈 Silver; sampled_by=MVV Team; evaluated_by=VBench Team; date=2025-01-21; quality_score=86.68%; semantic_score=79.43% |
| 11 | Veo 3 | VBench Team | 85.06 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2025-08-06; quality_score=85.70%; semantic_score=82.49% |
| 12 | LanDiff | LanDiff Team | 84.87 | certification=🥈 Silver; sampled_by=LanDiff Team; evaluated_by=VBench Team; date=2025-08-06; quality_score=85.41%; semantic_score=82.72% |
| 13 | Wan2.1 | Wan Team | 84.7 | certification=🥈 Silver; sampled_by=Wan Team; evaluated_by=VBench Team; date=2025-01-08; quality_score=85.64%; semantic_score=80.95% |
| 14 | Open-Sora-2.0 (2025-03-18) | Open-Sora Team | 84.34 | certification=🥈 Silver; sampled_by=Open-Sora Team; evaluated_by=VBench Team; date=2025-03-31; quality_score=85.40%; semantic_score=80.12% |
| 15 | Sora | VBench Team | 84.28 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2025-01-14; quality_score=85.51%; semantic_score=79.35% |
| 16 | CausVid(2025-01-02 5s) | CausVid Team | 84.27 | certification=🥈 Silver; sampled_by=CausVid Team; evaluated_by=VBench Team; date=2025-01-02; quality_score=85.65%; semantic_score=78.75% |
| 17 | Wan2.1-T2V-1.3B | Wan Team | 84.26 | certification=🥈 Silver; sampled_by=Wan Team; evaluated_by=VBench Team; date=2025-03-13; quality_score=85.30%; semantic_score=80.09% |
| 18 | Wan2.2-T2V-A14B (Qwen prompt-optimized) | VBench Team | 84.23 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2026-02-18; quality_score=85.42%; semantic_score=79.50% |
| 19 | CausVid | CausVid Team | 83.88 | certification=🥈 Silver; sampled_by=CausVid Team; evaluated_by=VBench Team; date=2024-12-07; quality_score=85.21%; semantic_score=78.57% |
| 20 | Wan2.1-T2V-14B | VBench Team | 83.69 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2025-07-25; quality_score=85.59%; semantic_score=76.11% |
| 21 | Luma | VBench Team | 83.61 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2025-01-14; quality_score=83.47%; semantic_score=84.17% |
| 22 | Hunyuan Video (2025-05-22) | VBench Team | 83.43 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2025-05-22; quality_score=85.07%; semantic_score=76.88% |
| 23 | EasyAnimateV5.1 | EasyAnimate Team | 83.42 | certification=🥈 Silver; sampled_by=EasyAnimate Team; evaluated_by=VBench Team; date=2025-01-22; quality_score=85.03%; semantic_score=77.01% |
| 24 | MiniMax-Video-01 | VBench Team | 83.41 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-10-01; quality_score=84.85%; semantic_score=77.65% |
| 25 | Kling 1.6 | VBench Team | 83.4 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2025-05-08; quality_score=85.00%; semantic_score=76.99% |
| 26 | STIV (Apple) | Apple Team | 83.35 | certification=🥈 Silver; sampled_by=Apple Team; evaluated_by=VBench Team; date=2024-12-19; quality_score=84.80%; semantic_score=77.57% |
| 27 | Wan2.1-T2V-1.3B (2025-05-03) | VBench Team | 83.31 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2025-05-03; quality_score=85.23%; semantic_score=75.65% |
| 28 | AccVideo | AccVideo Team | 83.28 | certification=🥈 Silver; sampled_by=AccVideo Team; evaluated_by=VBench Team; date=2025-03-31; quality_score=84.58%; semantic_score=78.06% |
| 29 | HunyuanVideo (Open-Source Version) | VBench Team | 83.24 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-12-16; quality_score=85.09%; semantic_score=75.82% |
| 30 | Wan2.2-T2V-A14B (w/o prompt-optimized) | VBench Team | 82.61 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2026-02-18; quality_score=85.03%; semantic_score=72.92% |
| 31 | Gen-3 (2024-07) | VBench Team | 82.32 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-07-25; quality_score=84.11%; semantic_score=75.17% |
| 32 | Vchitect-2.0 (VEnhancer) | VBench Team | 82.24 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-09-20; quality_score=83.54%; semantic_score=77.06% |
| 33 | CogVideoX1.5-5B (5s SAT prompt-optimized) | VBench Team | 82.17 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-11-15; quality_score=82.78%; semantic_score=79.76% |
| 34 | CogVideoX1.5-5B | VBench Team | 82.01 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2025-04-21; quality_score=82.72%; semantic_score=79.17% |
| 35 | Jimeng | VBench Team | 81.97 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-11-15; quality_score=83.29%; semantic_score=76.69% |
| 36 | RepVideo | VBench Team | 81.94 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2025-01-16; quality_score=82.70%; semantic_score=78.91% |
| 37 | CogVideoX-5B (Diffusers) | VBench Team | 81.91 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2025-03-04; quality_score=83.05%; semantic_score=77.33% |
| 38 | Vidu | VBench Team | 81.89 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-11-15; quality_score=83.85%; semantic_score=74.04% |
| 39 | Kling (2024-07 high-performance mode) | VBench Team | 81.85 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-08-01; quality_score=83.39%; semantic_score=75.68% |
| 40 | Step-Video-T2V | VBench Team | 81.83 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2025-03-13; quality_score=84.46%; semantic_score=71.28% |
| 41 | MAGI-T2V-24B-distill | VBench Team | 81.83 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2025-08-06; quality_score=84.69%; semantic_score=70.37% |
| 42 | Open-Sora-2.0 | Open-Sora Team | 81.71 | certification=🥈 Silver; sampled_by=Open-Sora Team; evaluated_by=VBench Team; date=2025-03-14; quality_score=82.10%; semantic_score=80.14% |
| 43 | CogVideoX-5B (SAT prompt-optimized) | VBench Team | 81.61 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-09-02; quality_score=82.75%; semantic_score=77.04% |
| 44 | Vchitect-2.0-2B | VBench Team | 81.57 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-09-16; quality_score=82.51%; semantic_score=77.79% |
| 45 | CogVideoX-2B (Diffusers) | VBench Team | 81.55 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2025-03-03; quality_score=82.48%; semantic_score=77.81% |
| 46 | CogVideoX-2B (SAT prompt-optimized) | VBench Team | 80.91 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-08-19; quality_score=82.18%; semantic_score=75.83% |
| 47 | Pika-1.0 (2024-06) | VBench Team | 80.69 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-07-29; quality_score=82.92%; semantic_score=71.77% |
| 48 | Gen-2 (2023-12) | VBench Team | 80.58 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-01-19; quality_score=82.47%; semantic_score=73.03% |
| 49 | VideoCrafter-2.0 | VBench Team | 80.44 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-04-19; quality_score=82.20%; semantic_score=73.42% |
| 50 | Pika Beta (2023-12) | VBench Team | 80.4 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-01-19; quality_score=82.68%; semantic_score=71.26% |
| 51 | AnimateDiff-V2 | VBench Team | 80.27 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-06-03; quality_score=82.90%; semantic_score=69.75% |
| 52 | Mochi-1 | VBench Team | 80.13 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-11-07; quality_score=82.64%; semantic_score=70.08% |
| 53 | LTX-Video (5s 768×512) | VBench Team | 80.0 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-12-02; quality_score=82.30%; semantic_score=70.79% |
| 54 | OpenSora V1.2 (8s) | VBench Team | 79.76 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-09-02; quality_score=81.35%; semantic_score=73.39% |
| 55 | VideoCrafter-1.0 | VBench Team | 79.72 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-01-19; quality_score=81.59%; semantic_score=72.22% |
| 56 | AnimateLCM | VBench Team | 79.42 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-06-28; quality_score=82.36%; semantic_score=67.65% |
| 57 | LTX-2 (Diffusers) (w/o prompt-optimized) | VBench Team | 79.35 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2026-02-04; quality_score=84.10%; semantic_score=60.34% |
| 58 | Show-1 | VBench Team | 78.93 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-01-19; quality_score=80.42%; semantic_score=72.98% |
| 59 | OpenSoraPlan V1.1 | VBench Team | 78.0 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-07-17; quality_score=80.91%; semantic_score=66.38% |
| 60 | MAGI-T2V-4.5B-distill | VBench Team | 77.92 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2025-06-10; quality_score=80.98%; semantic_score=65.68% |
| 61 | AnimateDiff-V1 | VBench Team | 77.46 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-08-02; quality_score=80.24%; semantic_score=66.32% |
| 62 | HiGen | VBench Team | 77.34 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-06-20; quality_score=80.35%; semantic_score=65.27% |
| 63 | Latte-1 | VBench Team | 77.29 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-06-05; quality_score=79.72%; semantic_score=67.58% |
| 64 | OpenSoraPlan V1.3 | VBench Team | 77.23 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-11-07; quality_score=80.14%; semantic_score=65.62% |
| 65 | LaVie-Interpolation | VBench Team | 77.11 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-02-17; quality_score=79.06%; semantic_score=69.28% |
| 66 | LaVie | VBench Team | 77.08 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2023-11-23; quality_score=78.78%; semantic_score=70.31% |
| 67 | InstructVideo (ModelScope) | VBench Team | 76.61 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-07-09; quality_score=81.56%; semantic_score=56.81% |
| 68 | OpenSoraPlan V1.2 | VBench Team | 75.98 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-10-29; quality_score=81.51%; semantic_score=53.88% |
| 69 | Open-Sora | VBench Team | 75.91 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-04-20; quality_score=78.82%; semantic_score=64.28% |
| 70 | ModelScope | VBench Team | 75.75 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2023-11-23; quality_score=78.05%; semantic_score=66.54% |
| 71 | OpenSora V1.1 | VBench Team | 75.66 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-07-17; quality_score=77.74%; semantic_score=67.36% |
| 72 | TF-T2V | VBench Team | 75.38 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-06-20; quality_score=80.05%; semantic_score=56.69% |
| 73 | VideoCrafter-0.9 | VBench Team | 73.02 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2023-11-23; quality_score=74.91%; semantic_score=65.46% |
| 74 | Mira | VBench Team | 71.87 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2024-07-17; quality_score=78.78%; semantic_score=44.21% |
| 75 | CogVideo | VBench Team | 67.01 | certification=🥇 Gold; sampled_by=VBench Team; evaluated_by=VBench Team; date=2023-11-23; quality_score=72.06%; semantic_score=46.83% |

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
