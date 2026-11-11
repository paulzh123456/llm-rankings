# LMArena 多模态视觉与生成媒体榜单（arena-media）

- 生成时间：2026-11-07T15:22:28+08:00
- 主数据源：LMArena Leaderboard（Hugging Face 数据集 `lmarena-ai/leaderboard-dataset`）
- 取数方式：datasets-server parquet（config 各一，split=latest）+ pandas 按 `rank` 取前 30
- 指标：`rating` 字段，即 Arena Score（Elo 风格，越高越好）

## LMArena 视觉理解·综合

- category_id：`arena_vision_overall`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=vision, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 167 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | Claude Fable 5 (High) | anthropic | 1325.58 | 15749 | Proprietary |
| 2 | Claude Opus 5.5 (High) | anthropic | 1324.15 | 4826 | Proprietary |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1320.69 | 6344 | Proprietary |
| 4 | Claude Opus 4.7 | anthropic | 1317.17 | 23806 | Proprietary |
| 5 | Claude Opus 5 (High) | anthropic | 1317.06 | 19766 | Proprietary |
| 6 | Gemini 3.8 Flash (High) | google | 1315.89 | 7683 | Proprietary |
| 7 | Claude Opus 4.6 (High) | anthropic | 1315.46 | 22250 | Proprietary |
| 8 | Claude Opus 4.7 (High) | anthropic | 1313.49 | 22718 | Proprietary |
| 9 | Gemini 3.7 Flash (High) | google | 1313.19 | 7062 | Proprietary |
| 10 | Qwen3.8-Max | alibaba | 1312.52 | 9958 | Proprietary |
| 11 | Claude Opus 4.6 | anthropic | 1312.18 | 26784 | Proprietary |
| 12 | Muse Spark 1.3 (Max) | meta | 1308.40 | 7785 | Proprietary |
| 13 | Gemini 3.5 Flash (High) | google | 1306.64 | 15644 | Proprietary |
| 14 | Gemini 3.5 Flash (Medium) | google | 1306.03 | 15724 | Proprietary |
| 15 | Muse Spark | meta | 1305.62 | 5866 | Proprietary |
| 16 | Gemini 3 Pro | google | 1304.69 | 13619 | Proprietary |
| 17 | Muse Spark 1.2 (xHigh) | meta | 1303.69 | 1945 | Proprietary |
| 18 | Muse Spark 1.3 (xHigh) | meta | 1302.56 | 7582 | Proprietary |
| 19 | GPT-5.4 (High) | openai | 1300.74 | 32402 | Proprietary |
| 20 | Gemini 3.6 Flash (High) | google | 1296.85 | 10604 | Proprietary |
| 21 | Gemini 3.1 Pro Preview | google | 1296.49 | 48690 | Proprietary |
| 22 | GPT-5.5 | openai | 1295.90 | 30436 | Proprietary |
| 23 | GLM-5.3-Flash | zai | 1295.31 | 32368 | MIT |
| 24 | Claude Opus 4.8 (High) | anthropic | 1295.06 | 18370 | Proprietary |
| 25 | GPT-5.5 (High) | openai | 1294.24 | 28727 | Proprietary |
| 26 | GPT-5.4 | openai | 1291.73 | 22763 | Proprietary |
| 27 | Muse Spark 1.1 | meta | 1291.29 | 13659 | Proprietary |
| 28 | Claude Opus 4.8 | anthropic | 1288.50 | 18889 | Proprietary |
| 29 | Grok 4.5 | xai | 1288.17 | 14290 | Proprietary |
| 30 | GPT-6.1 Sol (Max) | openai | 1286.25 | 3994 | Proprietary |

## LMArena 视觉理解·英文

- category_id：`arena_vision_english`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=vision, category=english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 167 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | Claude Fable 5 (High) | anthropic | 1324.22 | 6197 | Proprietary |
| 2 | Claude Opus 4.6 (High) | anthropic | 1323.97 | 9224 | Proprietary |
| 3 | Claude Opus 5.5 (High) | anthropic | 1321.55 | 1560 | Proprietary |
| 4 | Claude Opus 4.7 | anthropic | 1321.41 | 10022 | Proprietary |
| 5 | Claude Opus 4.7 (High) | anthropic | 1320.07 | 9692 | Proprietary |
| 6 | Claude Opus 4.6 | anthropic | 1318.56 | 11311 | Proprietary |
| 7 | Gemini 3.8 Flash (High) | google | 1313.73 | 2537 | Proprietary |
| 8 | Claude Fable 5.1 (Max) | anthropic | 1313.39 | 2224 | Proprietary |
| 9 | Qwen3.8-Max | alibaba | 1311.46 | 3284 | Proprietary |
| 10 | Claude Opus 5 (High) | anthropic | 1310.81 | 6887 | Proprietary |
| 11 | Gemini 3.7 Flash (High) | google | 1309.29 | 2407 | Proprietary |
| 12 | Muse Spark | meta | 1304.21 | 2428 | Proprietary |
| 13 | Gemini 3.5 Flash (High) | google | 1304.11 | 5591 | Proprietary |
| 14 | Gemini 3.5 Flash (Medium) | google | 1298.81 | 5554 | Proprietary |
| 15 | GLM-5.3-Flash | zai | 1298.79 | 9912 | MIT |
| 16 | GPT-5.4 (High) | openai | 1298.62 | 12692 | Proprietary |
| 17 | Claude Sonnet 4.6 | anthropic | 1297.69 | 11532 | Proprietary |
| 18 | Muse Spark 1.3 (Max) | meta | 1296.80 | 2666 | Proprietary |
| 19 | Muse Spark 1.3 (xHigh) | meta | 1294.08 | 2534 | Proprietary |
| 20 | Claude Opus 4.8 | anthropic | 1293.78 | 7331 | Proprietary |
| 21 | Dola Seed 2.0 Pro | bytedance | 1293.72 | 4042 | Proprietary |
| 22 | GPT-5.5 (High) | openai | 1293.02 | 11319 | Proprietary |
| 23 | GPT-5.5 | openai | 1292.41 | 11926 | Proprietary |
| 24 | Gemini 3 Pro | google | 1291.60 | 4709 | Proprietary |
| 25 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1291.16 | 1361 | MIT |
| 26 | Muse Spark 1.1 | meta | 1291.01 | 4551 | Proprietary |
| 27 | GPT-5.4 | openai | 1290.72 | 9572 | Proprietary |
| 28 | Claude Opus 4.8 (High) | anthropic | 1290.65 | 7231 | Proprietary |
| 29 | Muse Spark 1.2 (xHigh) | meta | 1290.61 | 694 | Proprietary |
| 30 | Gemini 3.6 Flash (High) | google | 1287.23 | 3641 | Proprietary |

## LMArena 视觉理解·中文

- category_id：`arena_vision_chinese`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=vision, category=chinese, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 135 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | Gemini 3.8 Flash (High) | google | 1407.78 | 364 | Proprietary |
| 2 | Claude Opus 5 (High) | anthropic | 1400.30 | 1175 | Proprietary |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1395.56 | 356 | Proprietary |
| 4 | Gemini 3.7 Flash (High) | google | 1390.48 | 401 | Proprietary |
| 5 | Claude Sonnet 5.5 (xHigh) | anthropic | 1384.09 | 250 | Proprietary |
| 6 | Claude Fable 5 (High) | anthropic | 1379.04 | 843 | Proprietary |
| 7 | Gemini 3.5 Flash (Medium) | google | 1375.75 | 918 | Proprietary |
| 8 | Claude Opus 5.5 (High) | anthropic | 1374.74 | 233 | Proprietary |
| 9 | Gemini 3.5 Flash (High) | google | 1372.18 | 980 | Proprietary |
| 10 | Claude Opus 4.7 | anthropic | 1372.09 | 1536 | Proprietary |
| 11 | Gemini 3 Pro | google | 1369.96 | 1687 | Proprietary |
| 12 | Claude Opus 4.6 | anthropic | 1369.86 | 1673 | Proprietary |
| 13 | Muse Spark 1.3 (Max) | meta | 1365.04 | 404 | Proprietary |
| 14 | Claude Opus 4.6 (High) | anthropic | 1364.95 | 1484 | Proprietary |
| 15 | Gemini 3.1 Pro Preview | google | 1361.67 | 3273 | Proprietary |
| 16 | Muse Spark 1.3 (xHigh) | meta | 1361.43 | 391 | Proprietary |
| 17 | GLM-5.3-Flash | zai | 1360.59 | 1422 | MIT |
| 18 | GPT-5.5 | openai | 1358.68 | 1880 | Proprietary |
| 19 | Gemini 3.6 Flash (High) | google | 1355.98 | 633 | Proprietary |
| 20 | GPT-5.5 (High) | openai | 1355.32 | 1709 | Proprietary |
| 21 | Claude Opus 4.7 (High) | anthropic | 1354.43 | 1386 | Proprietary |
| 22 | Qwen3.8-Max | alibaba | 1353.77 | 543 | Proprietary |
| 23 | GPT-5.4 (High) | openai | 1353.11 | 1937 | Proprietary |
| 24 | Muse Spark 1.1 | meta | 1350.29 | 827 | Proprietary |
| 25 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1347.63 | 225 | MIT |
| 26 | Muse Spark | meta | 1346.79 | 493 | Proprietary |
| 27 | Kimi K2.6 | moonshot | 1346.50 | 1026 | Modified MIT |
| 28 | Claude Opus 4.8 | anthropic | 1344.49 | 1137 | Proprietary |
| 29 | GPT-6.1 Sol (Max) | openai | 1343.07 | 180 | Proprietary |
| 30 | MiMo-V2.6-Flash | xiaomi | 1342.41 | 323 | MIT |

## LMArena 视觉理解·OCR

- category_id：`arena_vision_ocr`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=vision, category=ocr, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 123 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | Claude Fable 5 (High) | anthropic | 1336.56 | 11230 | Proprietary |
| 2 | Claude Opus 5.5 (High) | anthropic | 1332.40 | 3354 | Proprietary |
| 3 | Gemini 3.8 Flash (High) | google | 1331.76 | 5232 | Proprietary |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1327.98 | 4359 | Proprietary |
| 5 | Claude Opus 4.7 | anthropic | 1326.88 | 17192 | Proprietary |
| 6 | Claude Opus 4.6 | anthropic | 1326.02 | 19369 | Proprietary |
| 7 | Claude Opus 4.6 (High) | anthropic | 1325.58 | 15877 | Proprietary |
| 8 | Claude Opus 5 (High) | anthropic | 1325.50 | 13641 | Proprietary |
| 9 | Qwen3.8-Max | alibaba | 1322.17 | 6896 | Proprietary |
| 10 | Gemini 3.7 Flash (High) | google | 1321.97 | 4848 | Proprietary |
| 11 | Claude Opus 4.7 (High) | anthropic | 1320.57 | 16361 | Proprietary |
| 12 | Muse Spark 1.3 (Max) | meta | 1318.27 | 5379 | Proprietary |
| 13 | Gemini 3.5 Flash (Medium) | google | 1316.04 | 10837 | Proprietary |
| 14 | Muse Spark 1.2 (xHigh) | meta | 1311.33 | 1339 | Proprietary |
| 15 | GPT-5.4 (High) | openai | 1310.84 | 22922 | Proprietary |
| 16 | Gemini 3.5 Flash (High) | google | 1310.35 | 10816 | Proprietary |
| 17 | Gemini 3.6 Flash (High) | google | 1309.84 | 7204 | Proprietary |
| 18 | Gemini 3 Pro | google | 1309.63 | 8314 | Proprietary |
| 19 | Muse Spark 1.3 (xHigh) | meta | 1309.21 | 5131 | Proprietary |
| 20 | Muse Spark | meta | 1306.70 | 4221 | Proprietary |
| 21 | GPT-5.5 (High) | openai | 1305.07 | 20064 | Proprietary |
| 22 | Gemini 3.1 Pro Preview | google | 1304.53 | 33843 | Proprietary |
| 23 | GPT-5.5 | openai | 1303.77 | 21456 | Proprietary |
| 24 | Claude Opus 4.8 (High) | anthropic | 1303.76 | 13057 | Proprietary |
| 25 | GLM-5.3-Flash | zai | 1303.52 | 21874 | MIT |
| 26 | Muse Spark 1.1 | meta | 1300.01 | 9341 | Proprietary |
| 27 | GPT-5.4 | openai | 1298.91 | 16405 | Proprietary |
| 28 | Claude Opus 4.8 | anthropic | 1298.55 | 13315 | Proprietary |
| 29 | Claude Sonnet 4.6 | anthropic | 1295.22 | 19813 | Proprietary |
| 30 | Claude Sonnet 5.5 (xHigh) | anthropic | 1294.68 | 3017 | Proprietary |

## LMArena 视觉理解·图表理解

- category_id：`arena_vision_diagram`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=vision, category=diagram, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 123 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | Gemini 3.8 Flash (High) | google | 1353.86 | 1956 | Proprietary |
| 2 | Claude Opus 5.5 (High) | anthropic | 1353.82 | 1183 | Proprietary |
| 3 | Claude Fable 5 (High) | anthropic | 1353.12 | 4211 | Proprietary |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1345.75 | 1476 | Proprietary |
| 5 | Claude Opus 5 (High) | anthropic | 1344.94 | 5029 | Proprietary |
| 6 | Claude Opus 4.6 | anthropic | 1338.90 | 7221 | Proprietary |
| 7 | Claude Opus 4.7 (High) | anthropic | 1335.81 | 6237 | Proprietary |
| 8 | Claude Opus 4.7 | anthropic | 1335.13 | 6552 | Proprietary |
| 9 | Muse Spark 1.3 (Max) | meta | 1334.66 | 1907 | Proprietary |
| 10 | Claude Opus 4.6 (High) | anthropic | 1331.40 | 5976 | Proprietary |
| 11 | Gemini 3.7 Flash (High) | google | 1327.04 | 1767 | Proprietary |
| 12 | GPT-5.4 (High) | openai | 1324.94 | 8668 | Proprietary |
| 13 | Gemini 3.5 Flash (Medium) | google | 1322.72 | 4016 | Proprietary |
| 14 | GPT-5.5 | openai | 1322.00 | 8220 | Proprietary |
| 15 | Qwen3.8-Max | alibaba | 1321.67 | 2487 | Proprietary |
| 16 | GLM-5.3-Flash | zai | 1321.07 | 7924 | MIT |
| 17 | Gemini 3.5 Flash (High) | google | 1320.11 | 4046 | Proprietary |
| 18 | GPT-5.5 (High) | openai | 1317.47 | 7668 | Proprietary |
| 19 | Muse Spark 1.3 (xHigh) | meta | 1316.43 | 1869 | Proprietary |
| 20 | Claude Sonnet 5.5 (xHigh) | anthropic | 1315.56 | 1035 | Proprietary |
| 21 | GPT-5.4 | openai | 1315.37 | 6201 | Proprietary |
| 22 | Gemini 3.6 Flash (High) | google | 1313.96 | 2689 | Proprietary |
| 23 | Claude Opus 4.8 (High) | anthropic | 1313.94 | 4897 | Proprietary |
| 24 | Muse Spark 1.2 (xHigh) | meta | 1313.11 | 540 | Proprietary |
| 25 | GPT-6.1 Sol (Max) | openai | 1312.36 | 973 | Proprietary |
| 26 | Gemini 3.1 Pro Preview | google | 1311.26 | 12784 | Proprietary |
| 27 | Muse Spark | meta | 1309.10 | 1597 | Proprietary |
| 28 | GPT-5.6 Sol (xHigh) | openai | 1305.96 | 3162 | Proprietary |
| 29 | Claude Sonnet 4.6 | anthropic | 1305.03 | 7619 | Proprietary |
| 30 | Muse Spark 1.1 | meta | 1304.19 | 3558 | Proprietary |

## LMArena 视觉理解·作业题

- category_id：`arena_vision_homework`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=vision, category=homework, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 119 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | Claude Fable 5 (High) | anthropic | 1361.71 | 1896 | Proprietary |
| 2 | Claude Opus 5.5 (High) | anthropic | 1355.69 | 683 | Proprietary |
| 3 | GPT-6.1 Sol (Max) | openai | 1352.47 | 628 | Proprietary |
| 4 | Gemini 3.8 Flash (High) | google | 1349.05 | 1121 | Proprietary |
| 5 | Claude Fable 5.1 (Max) | anthropic | 1338.10 | 963 | Proprietary |
| 6 | Claude Opus 4.7 (High) | anthropic | 1337.46 | 3087 | Proprietary |
| 7 | Claude Opus 4.6 (High) | anthropic | 1336.95 | 2841 | Proprietary |
| 8 | Claude Opus 4.8 (High) | anthropic | 1336.55 | 2091 | Proprietary |
| 9 | Claude Opus 5 (High) | anthropic | 1336.52 | 2201 | Proprietary |
| 10 | Qwen3.8-Max | alibaba | 1335.77 | 903 | Proprietary |
| 11 | GPT-5.4 (High) | openai | 1335.39 | 4252 | Proprietary |
| 12 | Claude Opus 4.7 | anthropic | 1334.36 | 3246 | Proprietary |
| 13 | GPT-6 Astra (Max) | openai | 1332.00 | 778 | Proprietary |
| 14 | GPT-5.5 (High) | openai | 1331.46 | 3791 | Proprietary |
| 15 | Claude Opus 4.8 | anthropic | 1328.41 | 2244 | Proprietary |
| 16 | Gemini 3.5 Flash (Medium) | google | 1327.43 | 1807 | Proprietary |
| 17 | Claude Opus 4.6 | anthropic | 1326.25 | 3686 | Proprietary |
| 18 | GPT-5.5 | openai | 1326.00 | 3846 | Proprietary |
| 19 | Gemini 3.7 Flash (High) | google | 1324.56 | 939 | Proprietary |
| 20 | GLM-5.3-Flash | zai | 1322.84 | 4537 | MIT |
| 21 | Gemini 3.5 Flash (High) | google | 1322.45 | 1908 | Proprietary |
| 22 | Claude Sonnet 5.5 (xHigh) | anthropic | 1321.71 | 658 | Proprietary |
| 23 | Gemini 3.6 Flash (High) | google | 1317.42 | 1211 | Proprietary |
| 24 | Gemini 3.1 Pro Preview | google | 1316.75 | 6543 | Proprietary |
| 25 | Gemini 3 Pro | google | 1314.64 | 1776 | Proprietary |
| 26 | Gemini 3 Flash | google | 1313.11 | 5224 | Proprietary |
| 27 | Claude Sonnet 4.6 | anthropic | 1310.74 | 3689 | Proprietary |
| 28 | Claude Sonnet 5 (High) | anthropic | 1309.93 | 1646 | Proprietary |
| 29 | Kimi K2.6 | moonshot | 1309.81 | 2253 | Modified MIT |
| 30 | Gemma 4 31B | google | 1309.75 | 6725 | Apache 2.0 |

## LMArena 视觉理解·实体识别

- category_id：`arena_vision_entity_recognition`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=vision, category=entity_recognition, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 52 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | Gemini 3 Pro | google | 1345.96 | 248 | Proprietary |
| 2 | Gemini 3 Flash | google | 1335.13 | 369 | Proprietary |
| 3 | Gemini 3.1 Pro Preview | google | 1327.99 | 400 | Proprietary |
| 4 | Gemini 3 Flash (Minimal) | google | 1310.89 | 324 | Proprietary |
| 5 | Gemini 3.1 Flash-Lite Preview | google | 1306.63 | 259 | Proprietary |
| 6 | Grok 4 (0709) | xai | 1288.47 | 332 | Proprietary |
| 7 | Kimi K2.5 (Thinking) | moonshot | 1283.71 | 275 | Modified MIT |
| 8 | Gemini 2.5 Pro | google | 1282.81 | 915 | Proprietary |
| 9 | Claude Opus 4.7 (High) | anthropic | 1276.72 | 154 | Proprietary |
| 10 | Grok 4.20 Beta (Reasoning, 0309) | xai | 1275.55 | 173 | Proprietary |
| 11 | GLM-5.3-Flash | zai | 1274.77 | 57 | MIT |
| 12 | Claude Opus 4.6 | anthropic | 1274.61 | 190 | Proprietary |
| 13 | Claude Opus 4.6 (High) | anthropic | 1270.09 | 125 | Proprietary |
| 14 | Qwen3.5-397B-A17B | alibaba | 1264.50 | 230 | Apache 2.0 |
| 15 | GPT-5 (High) | openai | 1262.57 | 432 | Proprietary |
| 16 | Grok 4.20 Multi-Agent Beta (0309) | xai | 1261.66 | 170 | Proprietary |
| 17 | Gemini 2.5 Flash | google | 1251.36 | 628 | Proprietary |
| 18 | Grok 4.1 Fast (Reasoning) | xai | 1249.71 | 117 | Proprietary |
| 19 | GPT-5.4 | openai | 1247.34 | 137 | Proprietary |
| 20 | Qwen3-VL-235B-A22B-Instruct | alibaba | 1245.54 | 152 | Apache 2.0 |
| 21 | GPT-5.2 Chat (20260210) | openai | 1245.06 | 138 | Proprietary |
| 22 | ChatGPT-4o Latest (20250326) | openai | 1245.01 | 296 | Proprietary |
| 23 | GLM-5V-Turbo | zai | 1237.84 | 244 | Proprietary |
| 24 | o3 (2025-04-16) | openai | 1233.76 | 493 | Proprietary |
| 25 | GPT-5.2 (High) | openai | 1231.14 | 168 | Proprietary |
| 26 | GPT-5.1 (High) | openai | 1231.10 | 112 | Proprietary |
| 27 | Gemma 4 31B | google | 1226.15 | 374 | Apache 2.0 |
| 28 | GPT-5 mini (High) | openai | 1226.06 | 282 | Proprietary |
| 29 | Claude Opus 4.7 | anthropic | 1225.08 | 156 | Proprietary |
| 30 | GPT-5.5 (High) | openai | 1224.48 | 138 | Proprietary |

## LMArena 视觉理解·幽默

- category_id：`arena_vision_humor`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=vision, category=humor, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 102 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | Muse Spark | meta | 1344.48 | 237 | Proprietary |
| 2 | Claude Fable 5 (High) | anthropic | 1342.90 | 643 | Proprietary |
| 3 | Gemini 3 Pro | google | 1338.32 | 611 | Proprietary |
| 4 | Gemini 3.1 Pro Preview | google | 1323.46 | 1982 | Proprietary |
| 5 | Claude Fable 5.1 (Max) | anthropic | 1321.91 | 268 | Proprietary |
| 6 | Gemini 3.5 Flash (Medium) | google | 1321.39 | 641 | Proprietary |
| 7 | Gemini 3.8 Flash (High) | google | 1318.28 | 310 | Proprietary |
| 8 | Gemini 3.5 Flash (High) | google | 1318.04 | 674 | Proprietary |
| 9 | Claude Opus 4.6 | anthropic | 1314.45 | 1028 | Proprietary |
| 10 | Claude Opus 4.6 (High) | anthropic | 1312.97 | 865 | Proprietary |
| 11 | Claude Opus 4.7 (High) | anthropic | 1308.87 | 889 | Proprietary |
| 12 | Claude Opus 4.7 | anthropic | 1306.80 | 922 | Proprietary |
| 13 | Qwen3.8-Max | alibaba | 1306.08 | 447 | Proprietary |
| 14 | Gemini 3.7 Flash (High) | google | 1298.98 | 300 | Proprietary |
| 15 | Muse Spark 1.1 | meta | 1292.24 | 646 | Proprietary |
| 16 | GPT-5.5 (High) | openai | 1291.26 | 1175 | Proprietary |
| 17 | Gemini 3 Flash | google | 1290.78 | 1437 | Proprietary |
| 18 | Claude Opus 5 (High) | anthropic | 1289.54 | 1010 | Proprietary |
| 19 | GLM-5.3-Flash | zai | 1286.73 | 1350 | MIT |
| 20 | GPT-5.4 (High) | openai | 1284.37 | 1242 | Proprietary |
| 21 | Kimi K2.5 (Thinking) | moonshot | 1283.80 | 1080 | Modified MIT |
| 22 | Gemini 3.6 Flash (High) | google | 1283.73 | 522 | Proprietary |
| 23 | Claude Opus 4.8 (High) | anthropic | 1281.21 | 765 | Proprietary |
| 24 | Claude Opus 4.8 | anthropic | 1280.79 | 807 | Proprietary |
| 25 | Kimi K2.6 | moonshot | 1279.71 | 591 | Modified MIT |
| 26 | Grok 4.20 Multi-Agent Beta (0309) | xai | 1279.10 | 934 | Proprietary |
| 27 | Gemma 4 31B | google | 1278.95 | 1738 | Apache 2.0 |
| 28 | Gemini 3 Flash (Minimal) | google | 1278.28 | 1390 | Proprietary |
| 29 | Grok 4.20 Beta (Reasoning, 0309) | xai | 1278.08 | 1003 | Proprietary |
| 30 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1276.19 | 194 | MIT |

## LMArena 视觉理解·图像描述

- category_id：`arena_vision_captioning`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=vision, category=captioning, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 34 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | Gemini 3.1 Pro Preview | google | 1342.32 | 138 | Proprietary |
| 2 | Gemini 3 Pro | google | 1325.44 | 218 | Proprietary |
| 3 | Gemini 2.5 Pro | google | 1303.21 | 795 | Proprietary |
| 4 | Gemma 4 26B A4B | google | 1294.71 | 63 | Apache 2.0 |
| 5 | Gemini 3 Flash | google | 1282.61 | 190 | Proprietary |
| 6 | Qwen3-VL-235B-A22B-Instruct | alibaba | 1281.51 | 146 | Apache 2.0 |
| 7 | Gemini 2.5 Flash | google | 1276.13 | 581 | Proprietary |
| 8 | GPT-5.2 (High) | openai | 1265.95 | 94 | Proprietary |
| 9 | Kimi K2.5 (Thinking) | moonshot | 1258.84 | 124 | Modified MIT |
| 10 | GLM-5V-Turbo | zai | 1255.26 | 52 | Proprietary |
| 11 | Gemini 3.1 Flash-Lite Preview | google | 1252.18 | 72 | Proprietary |
| 12 | GPT-5.1 (High) | openai | 1251.75 | 101 | Proprietary |
| 13 | Grok 4 (0709) | xai | 1245.38 | 351 | Proprietary |
| 14 | Gemini 3 Flash (Minimal) | google | 1242.07 | 172 | Proprietary |
| 15 | Qwen3.5-397B-A17B | alibaba | 1228.48 | 78 | Apache 2.0 |
| 16 | ChatGPT-4o Latest (20250326) | openai | 1225.36 | 272 | Proprietary |
| 17 | GPT-5 mini (High) | openai | 1215.85 | 282 | Proprietary |
| 18 | Gemma 4 31B | google | 1215.75 | 105 | Apache 2.0 |
| 19 | GPT-5 Chat | openai | 1212.59 | 374 | Proprietary |
| 20 | o3 (2025-04-16) | openai | 1210.54 | 539 | Proprietary |
| 21 | GPT-4.1 (2025-04-14) | openai | 1207.65 | 421 | Proprietary |
| 22 | o4-mini (2025-04-16) | openai | 1204.04 | 421 | Proprietary |
| 23 | GPT-5 (High) | openai | 1202.87 | 355 | Proprietary |
| 24 | Gemini 2.5 Flash-Lite Preview (Thinking, 06-17) | google | 1184.06 | 384 | Proprietary |
| 25 | GPT-4.1 mini (2025-04-14) | openai | 1173.08 | 393 | Proprietary |
| 26 | GPT-5.2 | openai | 1168.67 | 106 | Proprietary |
| 27 | Qwen3.5-27B | alibaba | 1168.16 | 61 | Apache 2.0 |
| 28 | GPT-5.1 | openai | 1165.33 | 123 | Proprietary |
| 29 | Mistral Small 3.1 24B Instruct (2503) | mistral | 1152.97 | 258 | Apache 2.0 |
| 30 | Gemma 3 27B IT | google | 1151.35 | 258 | Gemma |

## LMArena 视觉理解·视觉创意写作

- category_id：`arena_vision_creative_writing_vision`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=vision, category=creative_writing_vision, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 106 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | Gemini 3 Pro | google | 1342.49 | 1096 | Proprietary |
| 2 | Claude Fable 5 (High) | anthropic | 1340.15 | 1258 | Proprietary |
| 3 | Claude Opus 4.6 (High) | anthropic | 1331.99 | 1403 | Proprietary |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1328.33 | 641 | Proprietary |
| 5 | Claude Opus 4.7 (High) | anthropic | 1326.84 | 1450 | Proprietary |
| 6 | Muse Spark | meta | 1326.35 | 348 | Proprietary |
| 7 | Gemini 3.1 Pro Preview | google | 1324.14 | 3414 | Proprietary |
| 8 | Gemini 3.7 Flash (High) | google | 1323.28 | 683 | Proprietary |
| 9 | Claude Opus 4.7 | anthropic | 1322.54 | 1454 | Proprietary |
| 10 | Claude Opus 4.6 | anthropic | 1319.85 | 1729 | Proprietary |
| 11 | Gemini 3.8 Flash (High) | google | 1318.55 | 723 | Proprietary |
| 12 | Claude Opus 5.5 (High) | anthropic | 1318.01 | 426 | Proprietary |
| 13 | Gemini 3 Flash | google | 1315.12 | 2960 | Proprietary |
| 14 | Qwen3.8-Max | alibaba | 1312.05 | 744 | Proprietary |
| 15 | Muse Spark 1.3 (Max) | meta | 1309.54 | 693 | Proprietary |
| 16 | Claude Opus 5 (High) | anthropic | 1308.30 | 1811 | Proprietary |
| 17 | GPT-5.5 (High) | openai | 1303.75 | 2190 | Proprietary |
| 18 | Claude Opus 4.8 (High) | anthropic | 1300.68 | 1394 | Proprietary |
| 19 | Gemini 3.5 Flash (Medium) | google | 1299.49 | 1287 | Proprietary |
| 20 | Gemini 3.5 Flash (High) | google | 1297.74 | 1307 | Proprietary |
| 21 | Gemini 3 Flash (Minimal) | google | 1295.97 | 2481 | Proprietary |
| 22 | Claude Opus 4.8 | anthropic | 1292.17 | 1401 | Proprietary |
| 23 | GPT-5.5 | openai | 1290.28 | 2269 | Proprietary |
| 24 | Grok 4.5 | xai | 1290.17 | 1235 | Proprietary |
| 25 | GPT-5.6 Sol (xHigh) | openai | 1286.14 | 1156 | Proprietary |
| 26 | Gemma 4 31B | google | 1285.95 | 2875 | Apache 2.0 |
| 27 | GPT-6.1 Sol (Max) | openai | 1285.51 | 392 | Proprietary |
| 28 | GPT-5.4 (High) | openai | 1285.29 | 2263 | Proprietary |
| 29 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1284.81 | 369 | MIT |
| 30 | Muse Spark 1.3 (xHigh) | meta | 1284.40 | 697 | Proprietary |

## LMArena 视觉理解·创意写作

- category_id：`arena_vision_creative_writing`
- 数据日期（as_of）：2026-01-09
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=vision, category=creative_writing, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 34 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | gemini-3-pro | google | 1390.64 | 766 | Proprietary |
| 2 | ernie-5.0-preview-1220 | baidu | 1336.08 | 176 | Proprietary |
| 3 | gemini-3-flash | google | 1306.36 | 217 | Proprietary |
| 4 | gpt-5.1 | openai | 1291.26 | 411 | Proprietary |
| 5 | gemini-2.5-flash-preview-09-2025 | google | 1288.64 | 555 | Proprietary |
| 6 | gpt-5.1-high | openai | 1282.41 | 385 | Proprietary |
| 7 | gemini-2.5-pro | google | 1277.36 | 2418 | Proprietary |
| 8 | grok-4-0709 | xai | 1265.34 | 1461 | Proprietary |
| 9 | claude-opus-4-20250514 | anthropic | 1253.43 | 192 | Proprietary |
| 10 | gemini-2.5-flash | google | 1253.05 | 1745 | Proprietary |
| 11 | chatgpt-4o-latest-20250326 | openai | 1247.84 | 1047 | Proprietary |
| 12 | gpt-5-chat | openai | 1239.48 | 1518 | Proprietary |
| 13 | qwen3-vl-235b-a22b-thinking | alibaba | 1229.91 | 219 | Apache 2.0 |
| 14 | qwen3-vl-235b-a22b-instruct | alibaba | 1224.79 | 690 | Apache 2.0 |
| 15 | mistral-medium-2508 | mistral | 1223.06 | 1365 | Proprietary |
| 16 | gpt-4.1-2025-04-14 | openai | 1222.90 | 1432 | Proprietary |
| 17 | gemini-2.5-flash-lite-preview-09-2025-no-thinking | google | 1220.10 | 565 | Proprietary |
| 18 | gemini-2.0-flash-001 | google | 1205.26 | 292 | Proprietary |
| 19 | o3-2025-04-16 | openai | 1197.19 | 1880 | Proprietary |
| 20 | claude-sonnet-4-20250514 | anthropic | 1191.33 | 156 | Proprietary |
| 21 | gpt-5-high | openai | 1188.83 | 1615 | Proprietary |
| 22 | gemini-2.5-flash-lite-preview-06-17-thinking | google | 1188.35 | 1311 | Proprietary |
| 23 | mistral-small-2506 | mistral | 1185.31 | 442 | Apache 2.0 |
| 24 | qwen-vl-max-2025-08-13 | alibaba | 1183.45 | 191 | Proprietary |
| 25 | gemma-3-27b-it | google | 1182.13 | 732 | Gemma |
| 26 | gpt-5-mini-high | openai | 1181.31 | 1108 | Proprietary |
| 27 | hunyuan-vision-1.5-thinking | tencent | 1175.71 | 275 | Proprietary |
| 28 | mistral-medium-2505 | mistral | 1168.64 | 518 | Proprietary |
| 29 | gpt-4.1-mini-2025-04-14 | openai | 1164.89 | 1276 | Proprietary |
| 30 | o4-mini-2025-04-16 | openai | 1161.10 | 1414 | Proprietary |

## LMArena 视觉理解·风格控制·综合

- category_id：`arena_vision_style_control_overall`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=vision_style_control, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 167 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | Claude Fable 5 (High) | anthropic | 1309.41 | 15749 | Proprietary |
| 2 | Qwen3.8-Max | alibaba | 1299.53 | 9958 | Proprietary |
| 3 | Claude Opus 4.7 | anthropic | 1298.80 | 23806 | Proprietary |
| 4 | Claude Opus 4.6 (High) | anthropic | 1298.67 | 22250 | Proprietary |
| 5 | Claude Opus 4.7 (High) | anthropic | 1297.91 | 22718 | Proprietary |
| 6 | Claude Opus 5.5 (High) | anthropic | 1295.64 | 4826 | Proprietary |
| 7 | Gemini 3.7 Flash (High) | google | 1294.08 | 7062 | Proprietary |
| 8 | Muse Spark | meta | 1293.95 | 5866 | Proprietary |
| 9 | Claude Opus 4.6 | anthropic | 1293.23 | 26784 | Proprietary |
| 10 | GPT-6.1 Sol (Max) | openai | 1292.79 | 3994 | Proprietary |
| 11 | Gemini 3.8 Flash (High) | google | 1292.53 | 7683 | Proprietary |
| 12 | Muse Spark 1.2 (xHigh) | meta | 1292.15 | 1945 | Proprietary |
| 13 | Muse Spark 1.3 (Max) | meta | 1290.42 | 7785 | Proprietary |
| 14 | Muse Spark 1.3 (xHigh) | meta | 1289.77 | 7582 | Proprietary |
| 15 | Gemini 3 Pro | google | 1289.22 | 13619 | Proprietary |
| 16 | Claude Fable 5.1 (Max) | anthropic | 1288.38 | 6344 | Proprietary |
| 17 | GPT-5.6 Sol (xHigh) | openai | 1287.75 | 12571 | Proprietary |
| 18 | Claude Opus 4.8 (High) | anthropic | 1286.29 | 18370 | Proprietary |
| 19 | Claude Opus 5 (High) | anthropic | 1285.14 | 19766 | Proprietary |
| 20 | GPT-6 Astra (Max) | openai | 1284.82 | 5565 | Proprietary |
| 21 | GPT-5.5 | openai | 1284.59 | 30436 | Proprietary |
| 22 | GPT-5.5 (High) | openai | 1282.95 | 28727 | Proprietary |
| 23 | GPT-5.4 (High) | openai | 1282.22 | 32402 | Proprietary |
| 24 | Gemini 3.5 Flash (Medium) | google | 1282.06 | 15724 | Proprietary |
| 25 | Grok 4.5 | xai | 1280.69 | 14290 | Proprietary |
| 26 | Gemini 3.1 Pro Preview | google | 1280.29 | 48690 | Proprietary |
| 27 | Gemini 3.5 Flash (High) | google | 1280.23 | 15644 | Proprietary |
| 28 | Gemini 3.6 Flash (High) | google | 1280.05 | 10604 | Proprietary |
| 29 | Muse Spark 1.1 | meta | 1278.77 | 13659 | Proprietary |
| 30 | Claude Opus 4.8 | anthropic | 1278.73 | 18889 | Proprietary |

## LMArena 视觉理解·风格控制·英文

- category_id：`arena_vision_style_control_english`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=vision_style_control, category=english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 167 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | Claude Fable 5 (High) | anthropic | 1304.49 | 6197 | Proprietary |
| 2 | Claude Opus 4.7 (High) | anthropic | 1301.95 | 9692 | Proprietary |
| 3 | Claude Opus 4.7 | anthropic | 1301.27 | 10022 | Proprietary |
| 4 | Claude Opus 4.6 (High) | anthropic | 1301.18 | 9224 | Proprietary |
| 5 | Claude Opus 4.6 | anthropic | 1295.11 | 11311 | Proprietary |
| 6 | Qwen3.8-Max | alibaba | 1294.90 | 3284 | Proprietary |
| 7 | Muse Spark | meta | 1290.26 | 2428 | Proprietary |
| 8 | GPT-6 Astra (Max) | openai | 1289.74 | 1840 | Proprietary |
| 9 | Claude Opus 5.5 (High) | anthropic | 1288.82 | 1560 | Proprietary |
| 10 | Gemini 3.8 Flash (High) | google | 1288.76 | 2537 | Proprietary |
| 11 | Gemini 3.7 Flash (High) | google | 1288.33 | 2407 | Proprietary |
| 12 | GPT-5.6 Sol (xHigh) | openai | 1287.82 | 4267 | Proprietary |
| 13 | GPT-6.1 Sol (Max) | openai | 1286.96 | 1326 | Proprietary |
| 14 | Claude Sonnet 4.6 | anthropic | 1282.15 | 11532 | Proprietary |
| 15 | Claude Opus 4.8 | anthropic | 1282.01 | 7331 | Proprietary |
| 16 | GPT-5.5 (High) | openai | 1281.67 | 11319 | Proprietary |
| 17 | GPT-5.5 | openai | 1281.12 | 11926 | Proprietary |
| 18 | Muse Spark 1.3 (xHigh) | meta | 1280.86 | 2534 | Proprietary |
| 19 | GPT-5.2 Chat (20260210) | openai | 1280.78 | 6378 | Proprietary |
| 20 | Claude Fable 5.1 (Max) | anthropic | 1279.63 | 2224 | Proprietary |
| 21 | Claude Opus 4.8 (High) | anthropic | 1279.62 | 7231 | Proprietary |
| 22 | Muse Spark 1.3 (Max) | meta | 1279.42 | 2666 | Proprietary |
| 23 | GPT-5.4 (High) | openai | 1278.82 | 12692 | Proprietary |
| 24 | GPT-5.5 Instant | openai | 1278.49 | 3325 | Proprietary |
| 25 | Dola Seed 2.0 Pro | bytedance | 1277.85 | 4042 | Proprietary |
| 26 | GPT-5.4 | openai | 1277.44 | 9572 | Proprietary |
| 27 | Claude Opus 5 (High) | anthropic | 1277.26 | 6887 | Proprietary |
| 28 | Gemini 3.5 Flash (High) | google | 1276.95 | 5591 | Proprietary |
| 29 | Muse Spark 1.1 | meta | 1274.99 | 4551 | Proprietary |
| 30 | Gemini 3 Pro | google | 1274.64 | 4709 | Proprietary |

## LMArena 视觉理解·风格控制·中文

- category_id：`arena_vision_style_control_chinese`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=vision_style_control, category=chinese, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 135 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | Gemini 3.8 Flash (High) | google | 1375.98 | 364 | Proprietary |
| 2 | Claude Sonnet 5.5 (xHigh) | anthropic | 1369.63 | 250 | Proprietary |
| 3 | Gemini 3.7 Flash (High) | google | 1364.35 | 401 | Proprietary |
| 4 | Claude Opus 5 (High) | anthropic | 1362.75 | 1175 | Proprietary |
| 5 | Claude Fable 5 (High) | anthropic | 1361.18 | 843 | Proprietary |
| 6 | Claude Fable 5.1 (Max) | anthropic | 1355.11 | 356 | Proprietary |
| 7 | Claude Opus 4.6 (High) | anthropic | 1349.42 | 1484 | Proprietary |
| 8 | GPT-6.1 Sol (Max) | openai | 1348.89 | 180 | Proprietary |
| 9 | Muse Spark 1.3 (xHigh) | meta | 1347.90 | 391 | Proprietary |
| 10 | Claude Opus 5.5 (High) | anthropic | 1347.60 | 233 | Proprietary |
| 11 | Claude Opus 4.6 | anthropic | 1347.06 | 1673 | Proprietary |
| 12 | Claude Opus 4.7 | anthropic | 1347.05 | 1536 | Proprietary |
| 13 | Qwen3.8-Max | alibaba | 1346.04 | 543 | Proprietary |
| 14 | Gemini 3.5 Flash (Medium) | google | 1344.25 | 918 | Proprietary |
| 15 | Muse Spark 1.3 (Max) | meta | 1342.52 | 404 | Proprietary |
| 16 | Gemini 3 Pro | google | 1341.70 | 1687 | Proprietary |
| 17 | Gemini 3.5 Flash (High) | google | 1340.17 | 980 | Proprietary |
| 18 | Muse Spark 1.1 | meta | 1337.64 | 827 | Proprietary |
| 19 | Gemini 3.1 Pro Preview | google | 1336.71 | 3273 | Proprietary |
| 20 | GLM-5.3-Flash | zai | 1335.63 | 1422 | MIT |
| 21 | Claude Opus 4.7 (High) | anthropic | 1334.83 | 1386 | Proprietary |
| 22 | Muse Spark | meta | 1333.06 | 493 | Proprietary |
| 23 | Gemini 3.6 Flash (High) | google | 1332.47 | 633 | Proprietary |
| 24 | Claude Opus 4.8 | anthropic | 1332.29 | 1137 | Proprietary |
| 25 | GPT-6 Astra (Max) | openai | 1331.69 | 345 | Proprietary |
| 26 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1331.49 | 225 | MIT |
| 27 | MiMo-V2.6-Flash | xiaomi | 1330.24 | 323 | MIT |
| 28 | Claude Opus 4.8 (High) | anthropic | 1330.22 | 1038 | Proprietary |
| 29 | GPT-5.5 | openai | 1328.51 | 1880 | Proprietary |
| 30 | Kimi K2.6 | moonshot | 1325.52 | 1026 | Modified MIT |

## LMArena 视觉理解·风格控制·OCR

- category_id：`arena_vision_style_control_ocr`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=vision_style_control, category=ocr, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 123 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | Claude Fable 5 (High) | anthropic | 1326.09 | 11230 | Proprietary |
| 2 | Qwen3.8-Max | alibaba | 1315.89 | 6896 | Proprietary |
| 3 | Gemini 3.8 Flash (High) | google | 1315.52 | 5232 | Proprietary |
| 4 | Claude Opus 4.7 | anthropic | 1314.28 | 17192 | Proprietary |
| 5 | Claude Opus 4.6 (High) | anthropic | 1313.17 | 15877 | Proprietary |
| 6 | Claude Opus 5.5 (High) | anthropic | 1311.80 | 3354 | Proprietary |
| 7 | Claude Opus 4.6 | anthropic | 1311.24 | 19369 | Proprietary |
| 8 | Claude Opus 4.7 (High) | anthropic | 1310.73 | 16361 | Proprietary |
| 9 | Gemini 3.7 Flash (High) | google | 1308.31 | 4848 | Proprietary |
| 10 | Muse Spark 1.3 (Max) | meta | 1307.39 | 5379 | Proprietary |
| 11 | Muse Spark 1.2 (xHigh) | meta | 1305.42 | 1339 | Proprietary |
| 12 | Claude Fable 5.1 (Max) | anthropic | 1303.45 | 4359 | Proprietary |
| 13 | Muse Spark | meta | 1302.69 | 4221 | Proprietary |
| 14 | Muse Spark 1.3 (xHigh) | meta | 1302.51 | 5131 | Proprietary |
| 15 | Gemini 3 Pro | google | 1302.28 | 8314 | Proprietary |
| 16 | GPT-6.1 Sol (Max) | openai | 1301.86 | 2792 | Proprietary |
| 17 | Claude Opus 5 (High) | anthropic | 1300.34 | 13641 | Proprietary |
| 18 | Claude Opus 4.8 (High) | anthropic | 1300.00 | 13057 | Proprietary |
| 19 | Gemini 3.6 Flash (High) | google | 1298.75 | 7204 | Proprietary |
| 20 | Gemini 3.5 Flash (Medium) | google | 1298.46 | 10837 | Proprietary |
| 21 | GPT-5.6 Sol (xHigh) | openai | 1298.38 | 8506 | Proprietary |
| 22 | GPT-5.4 (High) | openai | 1297.82 | 22922 | Proprietary |
| 23 | GPT-5.5 (High) | openai | 1297.69 | 20064 | Proprietary |
| 24 | GPT-6 Astra (Max) | openai | 1297.49 | 3823 | Proprietary |
| 25 | GPT-5.5 | openai | 1296.54 | 21456 | Proprietary |
| 26 | Gemini 3.1 Pro Preview | google | 1295.23 | 33843 | Proprietary |
| 27 | Muse Spark 1.1 | meta | 1293.49 | 9341 | Proprietary |
| 28 | Claude Opus 4.8 | anthropic | 1293.13 | 13315 | Proprietary |
| 29 | Claude Sonnet 4.6 | anthropic | 1290.32 | 19813 | Proprietary |
| 30 | Gemini 3.5 Flash (High) | google | 1290.26 | 10816 | Proprietary |

## LMArena 视觉理解·风格控制·图表理解

- category_id：`arena_vision_style_control_diagram`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=vision_style_control, category=diagram, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 123 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | Claude Fable 5 (High) | anthropic | 1349.08 | 4211 | Proprietary |
| 2 | Gemini 3.8 Flash (High) | google | 1342.63 | 1956 | Proprietary |
| 3 | Claude Opus 5.5 (High) | anthropic | 1338.52 | 1183 | Proprietary |
| 4 | Claude Opus 4.7 (High) | anthropic | 1332.86 | 6237 | Proprietary |
| 5 | Claude Opus 4.7 | anthropic | 1330.29 | 6552 | Proprietary |
| 6 | Claude Opus 4.6 | anthropic | 1329.97 | 7221 | Proprietary |
| 7 | Muse Spark 1.3 (Max) | meta | 1327.87 | 1907 | Proprietary |
| 8 | GPT-6.1 Sol (Max) | openai | 1327.62 | 973 | Proprietary |
| 9 | Claude Fable 5.1 (Max) | anthropic | 1325.96 | 1476 | Proprietary |
| 10 | Claude Opus 5 (High) | anthropic | 1325.63 | 5029 | Proprietary |
| 11 | Claude Opus 4.6 (High) | anthropic | 1323.71 | 5976 | Proprietary |
| 12 | Qwen3.8-Max | alibaba | 1321.70 | 2487 | Proprietary |
| 13 | GPT-5.5 | openai | 1320.37 | 8220 | Proprietary |
| 14 | GPT-5.6 Sol (xHigh) | openai | 1319.15 | 3162 | Proprietary |
| 15 | GPT-5.4 (High) | openai | 1318.75 | 8668 | Proprietary |
| 16 | Gemini 3.7 Flash (High) | google | 1318.47 | 1767 | Proprietary |
| 17 | Claude Opus 4.8 (High) | anthropic | 1317.64 | 4897 | Proprietary |
| 18 | Muse Spark 1.3 (xHigh) | meta | 1316.10 | 1869 | Proprietary |
| 19 | GPT-5.5 (High) | openai | 1315.23 | 7668 | Proprietary |
| 20 | GPT-6 Astra (Max) | openai | 1313.85 | 1341 | Proprietary |
| 21 | Muse Spark 1.2 (xHigh) | meta | 1313.12 | 540 | Proprietary |
| 22 | GPT-5.4 | openai | 1312.92 | 6201 | Proprietary |
| 23 | Muse Spark | meta | 1312.20 | 1597 | Proprietary |
| 24 | Gemini 3.5 Flash (Medium) | google | 1312.04 | 4016 | Proprietary |
| 25 | GLM-5.3-Flash | zai | 1310.30 | 7924 | MIT |
| 26 | GPT-5.5 Instant | openai | 1310.21 | 2196 | Proprietary |
| 27 | Gemini 3.6 Flash (High) | google | 1310.02 | 2689 | Proprietary |
| 28 | Gemini 3.1 Pro Preview | google | 1309.17 | 12784 | Proprietary |
| 29 | Claude Sonnet 5.5 (xHigh) | anthropic | 1307.04 | 1035 | Proprietary |
| 30 | Grok 4.5 | xai | 1306.96 | 3656 | Proprietary |

## LMArena 视觉理解·风格控制·作业题

- category_id：`arena_vision_style_control_homework`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=vision_style_control, category=homework, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 119 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | GPT-6.1 Sol (Max) | openai | 1356.38 | 628 | Proprietary |
| 2 | Claude Fable 5 (High) | anthropic | 1352.48 | 1896 | Proprietary |
| 3 | Claude Opus 5.5 (High) | anthropic | 1344.13 | 683 | Proprietary |
| 4 | GPT-6 Astra (Max) | openai | 1336.93 | 778 | Proprietary |
| 5 | Gemini 3.8 Flash (High) | google | 1336.54 | 1121 | Proprietary |
| 6 | GPT-5.5 (High) | openai | 1335.07 | 3791 | Proprietary |
| 7 | Qwen3.8-Max | alibaba | 1334.44 | 903 | Proprietary |
| 8 | Claude Opus 4.8 (High) | anthropic | 1331.23 | 2091 | Proprietary |
| 9 | Claude Opus 4.7 (High) | anthropic | 1330.67 | 3087 | Proprietary |
| 10 | GPT-5.5 | openai | 1329.43 | 3846 | Proprietary |
| 11 | GPT-5.4 (High) | openai | 1329.12 | 4252 | Proprietary |
| 12 | Claude Fable 5.1 (Max) | anthropic | 1327.00 | 963 | Proprietary |
| 13 | Claude Opus 4.7 | anthropic | 1325.22 | 3246 | Proprietary |
| 14 | Claude Opus 4.6 (High) | anthropic | 1324.50 | 2841 | Proprietary |
| 15 | Claude Opus 5 (High) | anthropic | 1322.33 | 2201 | Proprietary |
| 16 | Claude Opus 4.8 | anthropic | 1321.35 | 2244 | Proprietary |
| 17 | GPT-5.6 Terra (xHigh) | openai | 1318.88 | 1559 | Proprietary |
| 18 | Claude Sonnet 5.5 (xHigh) | anthropic | 1316.64 | 658 | Proprietary |
| 19 | GPT-5.6 Sol (xHigh) | openai | 1315.11 | 1365 | Proprietary |
| 20 | Gemini 3.5 Flash (Medium) | google | 1314.01 | 1807 | Proprietary |
| 21 | Gemini 3.7 Flash (High) | google | 1313.31 | 939 | Proprietary |
| 22 | GLM-5.3-Flash | zai | 1311.52 | 4537 | MIT |
| 23 | GPT-6 Sol (Max) | openai | 1311.50 | 825 | Proprietary |
| 24 | Claude Opus 4.6 | anthropic | 1311.32 | 3686 | Proprietary |
| 25 | Gemini 3.1 Pro Preview | google | 1310.86 | 6543 | Proprietary |
| 26 | Muse Spark 1.3 (xHigh) | meta | 1310.15 | 1051 | Proprietary |
| 27 | Grok 4.7 (xHigh) | xai | 1309.56 | 878 | Proprietary |
| 28 | Gemini 3 Flash | google | 1308.76 | 5224 | Proprietary |
| 29 | Gemini 3 Pro | google | 1308.57 | 1776 | Proprietary |
| 30 | Gemini 3.6 Flash (High) | google | 1307.46 | 1211 | Proprietary |

## LMArena 视觉理解·风格控制·实体识别

- category_id：`arena_vision_style_control_entity_recognition`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=vision_style_control, category=entity_recognition, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 52 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | Gemini 3 Pro | google | 1289.78 | 248 | Proprietary |
| 2 | Gemini 3 Flash | google | 1289.44 | 369 | Proprietary |
| 3 | Gemini 3.1 Pro Preview | google | 1281.94 | 400 | Proprietary |
| 4 | Gemini 3 Flash (Minimal) | google | 1273.39 | 324 | Proprietary |
| 5 | Gemini 3.1 Flash-Lite Preview | google | 1269.82 | 259 | Proprietary |
| 6 | GPT-5 (High) | openai | 1262.36 | 432 | Proprietary |
| 7 | Gemini 2.5 Pro | google | 1250.21 | 915 | Proprietary |
| 8 | Claude Opus 4.7 (High) | anthropic | 1241.19 | 154 | Proprietary |
| 9 | GPT-5.2 Chat (20260210) | openai | 1237.98 | 138 | Proprietary |
| 10 | Claude Opus 4.6 | anthropic | 1237.39 | 190 | Proprietary |
| 11 | Grok 4.20 Beta (Reasoning, 0309) | xai | 1236.48 | 173 | Proprietary |
| 12 | Grok 4 (0709) | xai | 1236.28 | 332 | Proprietary |
| 13 | Claude Opus 4.6 (High) | anthropic | 1233.86 | 125 | Proprietary |
| 14 | o3 (2025-04-16) | openai | 1231.84 | 493 | Proprietary |
| 15 | GLM-5.3-Flash | zai | 1231.36 | 57 | MIT |
| 16 | Kimi K2.5 (Thinking) | moonshot | 1230.84 | 275 | Modified MIT |
| 17 | GPT-5.1 (High) | openai | 1227.47 | 112 | Proprietary |
| 18 | Grok 4.20 Multi-Agent Beta (0309) | xai | 1223.47 | 170 | Proprietary |
| 19 | Gemini 2.5 Flash | google | 1220.71 | 628 | Proprietary |
| 20 | o4-mini (2025-04-16) | openai | 1220.46 | 388 | Proprietary |
| 21 | ChatGPT-4o Latest (20250326) | openai | 1217.95 | 296 | Proprietary |
| 22 | GPT-5.5 (High) | openai | 1217.93 | 138 | Proprietary |
| 23 | Grok 4.1 Fast (Reasoning) | xai | 1214.47 | 117 | Proprietary |
| 24 | GPT-5 mini (High) | openai | 1212.43 | 282 | Proprietary |
| 25 | GPT-5.4 | openai | 1211.52 | 137 | Proprietary |
| 26 | Qwen3.5-397B-A17B | alibaba | 1210.84 | 230 | Apache 2.0 |
| 27 | GPT-5.5 | openai | 1210.30 | 128 | Proprietary |
| 28 | Grok 4.3 | xai | 1208.82 | 152 | Proprietary |
| 29 | GPT-5.2 (High) | openai | 1200.03 | 168 | Proprietary |
| 30 | GPT-5.4 mini (High) | openai | 1198.59 | 185 | Proprietary |

## LMArena 视觉理解·风格控制·幽默

- category_id：`arena_vision_style_control_humor`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=vision_style_control, category=humor, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 102 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | Claude Fable 5 (High) | anthropic | 1326.24 | 643 | Proprietary |
| 2 | Muse Spark | meta | 1323.85 | 237 | Proprietary |
| 3 | Gemini 3 Pro | google | 1316.79 | 611 | Proprietary |
| 4 | Gemini 3.1 Pro Preview | google | 1300.88 | 1982 | Proprietary |
| 5 | Claude Opus 4.6 (High) | anthropic | 1296.97 | 865 | Proprietary |
| 6 | Claude Opus 4.6 | anthropic | 1295.30 | 1028 | Proprietary |
| 7 | Gemini 3.8 Flash (High) | google | 1294.97 | 310 | Proprietary |
| 8 | Gemini 3.5 Flash (Medium) | google | 1294.17 | 641 | Proprietary |
| 9 | Claude Fable 5.1 (Max) | anthropic | 1293.80 | 268 | Proprietary |
| 10 | Qwen3.8-Max | alibaba | 1291.71 | 447 | Proprietary |
| 11 | Claude Opus 4.7 (High) | anthropic | 1289.95 | 889 | Proprietary |
| 12 | Gemini 3.5 Flash (High) | google | 1289.86 | 674 | Proprietary |
| 13 | Claude Opus 4.7 | anthropic | 1287.66 | 922 | Proprietary |
| 14 | GPT-5.5 Instant | openai | 1287.17 | 241 | Proprietary |
| 15 | GPT-6.1 Sol (Max) | openai | 1286.63 | 187 | Proprietary |
| 16 | GPT-6 Astra (Max) | openai | 1282.92 | 239 | Proprietary |
| 17 | GPT-5.5 (High) | openai | 1280.31 | 1175 | Proprietary |
| 18 | Muse Spark 1.1 | meta | 1278.77 | 646 | Proprietary |
| 19 | Gemini 3.7 Flash (High) | google | 1277.64 | 300 | Proprietary |
| 20 | Claude Opus 4.8 (High) | anthropic | 1269.49 | 765 | Proprietary |
| 21 | Gemini 3 Flash | google | 1268.96 | 1437 | Proprietary |
| 22 | Claude Opus 4.8 | anthropic | 1267.20 | 807 | Proprietary |
| 23 | Gemini 3.5 Flash-Lite | google | 1266.25 | 501 | Proprietary |
| 24 | GLM-5.3-Flash | zai | 1264.55 | 1350 | MIT |
| 25 | GPT-5.4 (High) | openai | 1264.55 | 1242 | Proprietary |
| 26 | GPT-5.5 | openai | 1264.46 | 1224 | Proprietary |
| 27 | Gemini 3.6 Flash (High) | google | 1264.43 | 522 | Proprietary |
| 28 | GPT-5.1 | openai | 1264.06 | 376 | Proprietary |
| 29 | Gemini 3 Flash (Minimal) | google | 1262.99 | 1390 | Proprietary |
| 30 | Grok 4.20 Multi-Agent Beta (0309) | xai | 1262.40 | 934 | Proprietary |

## LMArena 视觉理解·风格控制·图像描述

- category_id：`arena_vision_style_control_captioning`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=vision_style_control, category=captioning, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 34 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | Gemini 3.1 Pro Preview | google | 1278.49 | 138 | Proprietary |
| 2 | Gemini 3 Pro | google | 1276.30 | 218 | Proprietary |
| 3 | GPT-5.2 (High) | openai | 1261.51 | 94 | Proprietary |
| 4 | Gemini 2.5 Pro | google | 1250.08 | 795 | Proprietary |
| 5 | GPT-5.1 (High) | openai | 1248.55 | 101 | Proprietary |
| 6 | Gemma 4 26B A4B | google | 1236.61 | 63 | Apache 2.0 |
| 7 | Gemini 3 Flash | google | 1234.74 | 190 | Proprietary |
| 8 | Gemini 3.1 Flash-Lite Preview | google | 1218.44 | 72 | Proprietary |
| 9 | ChatGPT-4o Latest (20250326) | openai | 1214.64 | 272 | Proprietary |
| 10 | GPT-4.1 (2025-04-14) | openai | 1211.12 | 421 | Proprietary |
| 11 | Qwen3-VL-235B-A22B-Instruct | alibaba | 1210.92 | 146 | Apache 2.0 |
| 12 | Gemini 3 Flash (Minimal) | google | 1210.62 | 172 | Proprietary |
| 13 | Gemini 2.5 Flash | google | 1210.29 | 581 | Proprietary |
| 14 | Kimi K2.5 (Thinking) | moonshot | 1199.13 | 124 | Modified MIT |
| 15 | GPT-5 (High) | openai | 1195.42 | 355 | Proprietary |
| 16 | GPT-5 Chat | openai | 1195.16 | 374 | Proprietary |
| 17 | GPT-4.1 mini (2025-04-14) | openai | 1192.47 | 393 | Proprietary |
| 18 | o4-mini (2025-04-16) | openai | 1185.10 | 421 | Proprietary |
| 19 | o3 (2025-04-16) | openai | 1183.46 | 539 | Proprietary |
| 20 | Gemini 2.5 Flash-Lite Preview (Thinking, 06-17) | google | 1182.43 | 384 | Proprietary |
| 21 | GPT-5 mini (High) | openai | 1173.74 | 282 | Proprietary |
| 22 | Qwen3.5-397B-A17B | alibaba | 1172.63 | 78 | Apache 2.0 |
| 23 | Grok 4 (0709) | xai | 1170.59 | 351 | Proprietary |
| 24 | GLM-5V-Turbo | zai | 1170.57 | 52 | Proprietary |
| 25 | Gemma 4 31B | google | 1167.67 | 105 | Apache 2.0 |
| 26 | GPT-5.2 | openai | 1166.44 | 106 | Proprietary |
| 27 | GPT-5.1 | openai | 1162.69 | 123 | Proprietary |
| 28 | Gemini 2.0 Flash (001) | google | 1150.13 | 106 | Proprietary |
| 29 | Mistral Small 3.1 24B Instruct (2503) | mistral | 1133.09 | 258 | Apache 2.0 |
| 30 | Mistral Medium 3.1 (2508) | mistral | 1129.24 | 401 | Proprietary |

## LMArena 视觉理解·风格控制·视觉创意写作

- category_id：`arena_vision_style_control_creative_writing_vision`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=vision_style_control, category=creative_writing_vision, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 106 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | Gemini 3 Pro | google | 1325.92 | 1096 | Proprietary |
| 2 | Claude Fable 5 (High) | anthropic | 1321.31 | 1258 | Proprietary |
| 3 | Claude Opus 4.6 (High) | anthropic | 1309.22 | 1403 | Proprietary |
| 4 | Gemini 3.7 Flash (High) | google | 1303.98 | 683 | Proprietary |
| 5 | Claude Opus 4.7 (High) | anthropic | 1303.33 | 1450 | Proprietary |
| 6 | Muse Spark | meta | 1302.52 | 348 | Proprietary |
| 7 | Gemini 3.1 Pro Preview | google | 1300.24 | 3414 | Proprietary |
| 8 | Claude Opus 4.7 | anthropic | 1299.39 | 1454 | Proprietary |
| 9 | Claude Opus 4.6 | anthropic | 1297.75 | 1729 | Proprietary |
| 10 | Gemini 3 Flash | google | 1296.95 | 2960 | Proprietary |
| 11 | GPT-6.1 Sol (Max) | openai | 1295.41 | 392 | Proprietary |
| 12 | Gemini 3.8 Flash (High) | google | 1293.81 | 723 | Proprietary |
| 13 | GPT-5.6 Sol (xHigh) | openai | 1291.65 | 1156 | Proprietary |
| 14 | GPT-6 Astra (Max) | openai | 1290.56 | 550 | Proprietary |
| 15 | Claude Opus 4.8 (High) | anthropic | 1288.78 | 1394 | Proprietary |
| 16 | Qwen3.8-Max | alibaba | 1288.44 | 744 | Proprietary |
| 17 | Claude Fable 5.1 (Max) | anthropic | 1287.67 | 641 | Proprietary |
| 18 | Muse Spark 1.3 (Max) | meta | 1287.55 | 693 | Proprietary |
| 19 | Gemini 3 Flash (Minimal) | google | 1285.21 | 2481 | Proprietary |
| 20 | Claude Opus 5.5 (High) | anthropic | 1283.10 | 426 | Proprietary |
| 21 | GPT-5.5 (High) | openai | 1282.99 | 2190 | Proprietary |
| 22 | Claude Opus 4.8 | anthropic | 1280.67 | 1401 | Proprietary |
| 23 | Grok 4.5 | xai | 1278.70 | 1235 | Proprietary |
| 24 | Gemini 3.5 Flash (Medium) | google | 1275.67 | 1287 | Proprietary |
| 25 | GPT-5.5 Instant | openai | 1272.07 | 361 | Proprietary |
| 26 | GPT-5.5 | openai | 1271.89 | 2269 | Proprietary |
| 27 | Gemini 3.5 Flash (High) | google | 1270.62 | 1307 | Proprietary |
| 28 | Claude Opus 5 (High) | anthropic | 1270.27 | 1811 | Proprietary |
| 29 | Muse Spark 1.3 (xHigh) | meta | 1268.61 | 697 | Proprietary |
| 30 | Claude Sonnet 4.6 | anthropic | 1266.79 | 1692 | Proprietary |

## LMArena 视觉理解·风格控制·创意写作

- category_id：`arena_vision_style_control_creative_writing`
- 数据日期（as_of）：2026-01-09
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=vision_style_control, category=creative_writing, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 34 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | gemini-3-pro | google | 1372.90 | 766 | Proprietary |
| 2 | ernie-5.0-preview-1220 | baidu | 1304.97 | 176 | Proprietary |
| 3 | gemini-3-flash | google | 1289.10 | 217 | Proprietary |
| 4 | gpt-5.1 | openai | 1284.60 | 411 | Proprietary |
| 5 | gpt-5.1-high | openai | 1268.79 | 385 | Proprietary |
| 6 | gemini-2.5-flash-preview-09-2025 | google | 1263.39 | 555 | Proprietary |
| 7 | gemini-2.5-pro | google | 1262.39 | 2418 | Proprietary |
| 8 | claude-opus-4-20250514 | anthropic | 1258.38 | 192 | Proprietary |
| 9 | chatgpt-4o-latest-20250326 | openai | 1249.29 | 1047 | Proprietary |
| 10 | grok-4-0709 | xai | 1236.82 | 1461 | Proprietary |
| 11 | gpt-4.1-2025-04-14 | openai | 1233.70 | 1432 | Proprietary |
| 12 | gpt-5-chat | openai | 1231.82 | 1518 | Proprietary |
| 13 | gemini-2.5-flash | google | 1230.89 | 1745 | Proprietary |
| 14 | qwen3-vl-235b-a22b-thinking | alibaba | 1217.58 | 219 | Apache 2.0 |
| 15 | gemini-2.0-flash-001 | google | 1209.11 | 292 | Proprietary |
| 16 | mistral-medium-2508 | mistral | 1204.12 | 1365 | Proprietary |
| 17 | gemini-2.5-flash-lite-preview-09-2025-no-thinking | google | 1201.63 | 565 | Proprietary |
| 18 | claude-sonnet-4-20250514 | anthropic | 1194.57 | 156 | Proprietary |
| 19 | qwen3-vl-235b-a22b-instruct | alibaba | 1193.50 | 690 | Apache 2.0 |
| 20 | o3-2025-04-16 | openai | 1191.82 | 1880 | Proprietary |
| 21 | gemini-2.5-flash-lite-preview-06-17-thinking | google | 1188.35 | 1311 | Proprietary |
| 22 | gpt-4.1-mini-2025-04-14 | openai | 1187.33 | 1276 | Proprietary |
| 23 | mistral-small-2506 | mistral | 1186.90 | 442 | Apache 2.0 |
| 24 | gpt-5-high | openai | 1175.69 | 1615 | Proprietary |
| 25 | gemma-3-27b-it | google | 1174.60 | 732 | Gemma |
| 26 | mistral-medium-2505 | mistral | 1165.67 | 518 | Proprietary |
| 27 | o4-mini-2025-04-16 | openai | 1163.70 | 1414 | Proprietary |
| 28 | qwen-vl-max-2025-08-13 | alibaba | 1159.35 | 191 | Proprietary |
| 29 | gpt-5-mini-high | openai | 1152.41 | 1108 | Proprietary |
| 30 | hunyuan-vision-1.5-thinking | tencent | 1145.55 | 275 | Proprietary |

## LMArena 网页开发·综合

- category_id：`arena_webdev_overall`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=webdev, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 153 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | Claude Opus 5.5 (Max) | anthropic | 1814.34 | 4132 | Proprietary |
| 2 | Claude Sonnet 5.5 (xHigh) | anthropic | 1772.02 | 5648 | Proprietary |
| 3 | GPT-6 Astra (Max) | openai | 1769.81 | 8364 | Proprietary |
| 4 | Gemini 4 Carbon (High) | google | 1767.21 | 2240 | Proprietary |
| 5 | Claude Fable 5.1 (Max) | anthropic | 1745.65 | 9764 | Proprietary |
| 6 | GPT-6.1 Sol (Max) | openai | 1741.81 | 5342 | Proprietary |
| 7 | Muse Wonder Full (Max) | meta | 1725.99 | 2280 | Proprietary |
| 8 | Claude Sonnet 5.5 (High) | anthropic | 1711.17 | 7777 | Proprietary |
| 9 | Claude Opus 5 (Max) | anthropic | 1691.31 | 20288 | Proprietary |
| 10 | Kimi K3.1 Pro (Max) | moonshot | 1683.94 | 4595 | Kimi K3.1 Pro License |
| 11 | Gemini 4 Argon (High) | google | 1682.73 | 4702 | Proprietary |
| 12 | GPT-6.1 Terra (Max) | openai | 1679.75 | 3603 | Proprietary |
| 13 | Qwen3.8-Max (0902) | alibaba | 1677.11 | 22197 | Proprietary |
| 14 | GPT-6 Sol (Max) | openai | 1674.40 | 7096 | Proprietary |
| 15 | Qwen3.8-Max | alibaba | 1671.41 | 3438 | Proprietary |
| 16 | DeepSeek-V4.1-Flash-20261017 (Max) | deepseek | 1665.14 | 13670 | MIT |
| 17 | Claude Opus 5 (High) | anthropic | 1657.36 | 28036 | Proprietary |
| 18 | Kimi K3 (Max) | moonshot | 1656.51 | 22846 | Kimi K3 license |
| 19 | Muse Spark 1.3 (Max) | meta | 1653.57 | 12103 | Proprietary |
| 20 | Muse Wonder (Max) | meta | 1649.47 | 5018 | Proprietary |
| 21 | Inkling 2 Small | thinky | 1647.77 | 831 | Proprietary |
| 22 | Grok 4.7 (xHigh) | xai | 1638.28 | 8077 | Proprietary |
| 23 | MiMo-V2.6-Flash | xiaomi | 1636.33 | 8904 | MIT |
| 24 | Hy4 preview | tencent | 1631.29 | 4781 | Apache 2.0 |
| 25 | Qwen3.8-Flash-Next | alibaba | 1625.13 | 11274 | qwen-community-1.0 |
| 26 | Claude Fable 5 (High) | anthropic | 1624.96 | 17608 | Proprietary |
| 27 | MiMo-V2.6-Pro | xiaomi | 1623.50 | 8647 | MIT |
| 28 | GLM-5.3 (Max) | zai | 1620.69 | 12658 | MIT |
| 29 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1619.14 | 3520 | MIT |
| 30 | Muse Spark 1.3 (xHigh) | meta | 1618.05 | 11618 | Proprietary |

## LMArena 网页开发·网页开发

- category_id：`arena_webdev_webdev`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=webdev, category=webdev, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 153 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | Claude Opus 5.5 (Max) | anthropic | 1814.34 | 4132 | Proprietary |
| 2 | Claude Sonnet 5.5 (xHigh) | anthropic | 1772.02 | 5648 | Proprietary |
| 3 | GPT-6 Astra (Max) | openai | 1769.81 | 8364 | Proprietary |
| 4 | Gemini 4 Carbon (High) | google | 1767.21 | 2240 | Proprietary |
| 5 | Claude Fable 5.1 (Max) | anthropic | 1745.65 | 9764 | Proprietary |
| 6 | GPT-6.1 Sol (Max) | openai | 1741.81 | 5342 | Proprietary |
| 7 | Muse Wonder Full (Max) | meta | 1725.99 | 2280 | Proprietary |
| 8 | Claude Sonnet 5.5 (High) | anthropic | 1711.17 | 7777 | Proprietary |
| 9 | Claude Opus 5 (Max) | anthropic | 1691.31 | 20288 | Proprietary |
| 10 | Kimi K3.1 Pro (Max) | moonshot | 1683.94 | 4595 | Kimi K3.1 Pro License |
| 11 | Gemini 4 Argon (High) | google | 1682.73 | 4702 | Proprietary |
| 12 | GPT-6.1 Terra (Max) | openai | 1679.75 | 3603 | Proprietary |
| 13 | Qwen3.8-Max (0902) | alibaba | 1677.11 | 22197 | Proprietary |
| 14 | GPT-6 Sol (Max) | openai | 1674.40 | 7096 | Proprietary |
| 15 | Qwen3.8-Max | alibaba | 1671.41 | 3438 | Proprietary |
| 16 | DeepSeek-V4.1-Flash-20261017 (Max) | deepseek | 1665.14 | 13670 | MIT |
| 17 | Claude Opus 5 (High) | anthropic | 1657.36 | 28036 | Proprietary |
| 18 | Kimi K3 (Max) | moonshot | 1656.51 | 22846 | Kimi K3 license |
| 19 | Muse Spark 1.3 (Max) | meta | 1653.57 | 12103 | Proprietary |
| 20 | Muse Wonder (Max) | meta | 1649.47 | 5018 | Proprietary |
| 21 | Inkling 2 Small | thinky | 1647.77 | 831 | Proprietary |
| 22 | Grok 4.7 (xHigh) | xai | 1638.28 | 8077 | Proprietary |
| 23 | MiMo-V2.6-Flash | xiaomi | 1636.33 | 8904 | MIT |
| 24 | Hy4 preview | tencent | 1631.29 | 4781 | Apache 2.0 |
| 25 | Qwen3.8-Flash-Next | alibaba | 1625.13 | 11274 | qwen-community-1.0 |
| 26 | Claude Fable 5 (High) | anthropic | 1624.96 | 17608 | Proprietary |
| 27 | MiMo-V2.6-Pro | xiaomi | 1623.50 | 8647 | MIT |
| 28 | GLM-5.3 (Max) | zai | 1620.69 | 12658 | MIT |
| 29 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1619.14 | 3520 | MIT |
| 30 | Muse Spark 1.3 (xHigh) | meta | 1618.05 | 11618 | Proprietary |

## LMArena 网页开发·网页开发·HTML

- category_id：`arena_webdev_webdev_html`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=webdev, category=webdev-html, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 152 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | GPT-6.1 Sol (Max) | openai | 1794.11 | 944 | Proprietary |
| 2 | GPT-6 Astra (Max) | openai | 1786.04 | 1611 | Proprietary |
| 3 | Gemini 4 Carbon (High) | google | 1778.38 | 238 | Proprietary |
| 4 | Claude Sonnet 5.5 (xHigh) | anthropic | 1749.99 | 771 | Proprietary |
| 5 | GPT-6.1 Terra (Max) | openai | 1740.87 | 614 | Proprietary |
| 6 | Claude Opus 5.5 (Max) | anthropic | 1736.59 | 195 | Proprietary |
| 7 | Muse Wonder Full (Max) | meta | 1727.20 | 315 | Proprietary |
| 8 | Claude Sonnet 5.5 (High) | anthropic | 1702.20 | 1185 | Proprietary |
| 9 | DeepSeek-V4.1-Flash-20261017 (Max) | deepseek | 1693.94 | 2310 | MIT |
| 10 | Kimi K3.1 Pro (Max) | moonshot | 1686.36 | 909 | Kimi K3.1 Pro License |
| 11 | Claude Fable 5.1 (Max) | anthropic | 1684.50 | 1161 | Proprietary |
| 12 | GPT-6 Sol (Max) | openai | 1680.77 | 1243 | Proprietary |
| 13 | Claude Opus 5 (Max) | anthropic | 1678.72 | 2613 | Proprietary |
| 14 | Gemini 4 Argon (High) | google | 1671.16 | 399 | Proprietary |
| 15 | Muse Wonder (Max) | meta | 1668.52 | 766 | Proprietary |
| 16 | Qwen3.8-Max (0902) | alibaba | 1654.35 | 4095 | Proprietary |
| 17 | Muse Spark 1.3 (Max) | meta | 1650.77 | 1677 | Proprietary |
| 18 | Claude Fable 5 (High) | anthropic | 1650.17 | 2470 | Proprietary |
| 19 | Claude Opus 5 (High) | anthropic | 1648.73 | 4046 | Proprietary |
| 20 | Inkling 2 Small | thinky | 1640.18 | 113 | Proprietary |
| 21 | Kimi K3 (Max) | moonshot | 1639.10 | 3237 | Kimi K3 license |
| 22 | MiMo-V2.6-Flash | xiaomi | 1633.69 | 1448 | MIT |
| 23 | Grok 4.7 (xHigh) | xai | 1631.35 | 1360 | Proprietary |
| 24 | Qwen3.8-Max | alibaba | 1624.51 | 424 | Proprietary |
| 25 | MiMo-V2.6-Pro | xiaomi | 1623.44 | 1342 | MIT |
| 26 | Hy4 preview | tencent | 1619.99 | 706 | Apache 2.0 |
| 27 | Muse Spark 1.3 (xHigh) | meta | 1617.69 | 1761 | Proprietary |
| 28 | GPT-5.6 Sol (xHigh, Codex Harness) | openai | 1613.31 | 2755 | Proprietary |
| 29 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1613.17 | 610 | MIT |
| 30 | Gemini 3.8 Flash (High) | google | 1605.86 | 2051 | Proprietary |

## LMArena 网页开发·网页开发·React

- category_id：`arena_webdev_webdev_react`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=webdev, category=webdev-react, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 137 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | Claude Opus 5.5 (Max) | anthropic | 1862.00 | 2846 | Proprietary |
| 2 | Claude Sonnet 5.5 (xHigh) | anthropic | 1820.06 | 3636 | Proprietary |
| 3 | Gemini 4 Carbon (High) | google | 1790.24 | 1635 | Proprietary |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1790.08 | 6532 | Proprietary |
| 5 | GPT-6 Astra (Max) | openai | 1783.49 | 5060 | Proprietary |
| 6 | Claude Sonnet 5.5 (High) | anthropic | 1746.76 | 5004 | Proprietary |
| 7 | GPT-6.1 Sol (Max) | openai | 1744.82 | 3355 | Proprietary |
| 8 | Muse Wonder Full (Max) | meta | 1741.66 | 1381 | Proprietary |
| 9 | Claude Opus 5 (Max) | anthropic | 1713.74 | 13138 | Proprietary |
| 10 | Gemini 4 Argon (High) | google | 1701.71 | 3186 | Proprietary |
| 11 | Qwen3.8-Max (0902) | alibaba | 1696.38 | 13655 | Proprietary |
| 12 | Kimi K3.1 Pro (Max) | moonshot | 1694.16 | 2909 | Kimi K3.1 Pro License |
| 13 | Qwen3.8-Max | alibaba | 1681.57 | 2495 | Proprietary |
| 14 | Claude Opus 5 (High) | anthropic | 1678.53 | 18268 | Proprietary |
| 15 | GPT-6 Sol (Max) | openai | 1676.59 | 4365 | Proprietary |
| 16 | DeepSeek-V4.1-Flash-20261017 (Max) | deepseek | 1674.58 | 8623 | MIT |
| 17 | Kimi K3 (Max) | moonshot | 1671.55 | 15004 | Kimi K3 license |
| 18 | Muse Spark 1.3 (Max) | meta | 1666.95 | 7800 | Proprietary |
| 19 | GPT-6.1 Terra (Max) | openai | 1663.58 | 2256 | Proprietary |
| 20 | Grok 4.7 (xHigh) | xai | 1660.90 | 4954 | Proprietary |
| 21 | Inkling 2 Small | thinky | 1659.44 | 533 | Proprietary |
| 22 | Qwen3.8-Flash-Next | alibaba | 1653.62 | 7142 | qwen-community-1.0 |
| 23 | Hy4 preview | tencent | 1652.75 | 3079 | Apache 2.0 |
| 24 | MiMo-V2.6-Flash | xiaomi | 1651.01 | 5542 | MIT |
| 25 | Muse Wonder (Max) | meta | 1649.33 | 3161 | Proprietary |
| 26 | GLM-5.3 (Max) | zai | 1640.89 | 8152 | MIT |
| 27 | MiMo-V2.6-Pro | xiaomi | 1634.30 | 5450 | MIT |
| 28 | Claude Fable 5 (High) | anthropic | 1631.42 | 12171 | Proprietary |
| 29 | Grok 4.6 (High) | xai | 1631.28 | 8212 | Proprietary |
| 30 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1628.52 | 2151 | MIT |

## LMArena 网页开发·图生网页

- category_id：`arena_webdev_image_to_webdev`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=webdev, category=image_to_webdev, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 64 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | Claude Opus 5.5 (Max) | anthropic | 1747.72 | 1275 | Proprietary |
| 2 | Claude Sonnet 5.5 (xHigh) | anthropic | 1744.56 | 2456 | Proprietary |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1724.90 | 3574 | Proprietary |
| 4 | GPT-6 Astra (Max) | openai | 1718.17 | 4104 | Proprietary |
| 5 | GPT-6.1 Sol (Max) | openai | 1694.52 | 2895 | Proprietary |
| 6 | Claude Opus 5 (Max) | anthropic | 1663.65 | 5299 | Proprietary |
| 7 | GPT-6 Sol (Max) | openai | 1656.52 | 3919 | Proprietary |
| 8 | Muse Spark 1.3 (Max) | meta | 1637.37 | 6916 | Proprietary |
| 9 | Qwen3.8-Max (0902) | alibaba | 1636.17 | 1154 | Proprietary |
| 10 | Claude Fable 5 (High) | anthropic | 1621.29 | 6374 | Proprietary |
| 11 | Qwen3.8-Max | alibaba | 1614.91 | 4192 | Proprietary |
| 12 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1607.42 | 762 | MIT |
| 13 | GPT-5.6 Sol (xHigh, Codex Harness) | openai | 1605.48 | 5681 | Proprietary |
| 14 | Grok 4.6 (High) | xai | 1605.01 | 4119 | Proprietary |
| 15 | Muse Spark 1.3 (xHigh) | meta | 1597.71 | 3521 | Proprietary |
| 16 | MiMo-V2.6-Pro | xiaomi | 1597.38 | 3842 | MIT |
| 17 | Gemini 3.7 Flash (High) | google | 1596.00 | 3276 | Proprietary |
| 18 | MiMo-V2.6-Flash | xiaomi | 1593.11 | 3457 | MIT |
| 19 | Gemini 3.8 Flash (High) | google | 1591.24 | 3445 | Proprietary |
| 20 | Grok 4.7 (xHigh) | xai | 1585.85 | 2052 | Proprietary |
| 21 | Kimi K3 (Max) | moonshot | 1583.85 | 4809 | Kimi K3 license |
| 22 | GLM-5.3-Flash | zai | 1581.44 | 8314 | MIT |
| 23 | Claude Opus 4.7 (High) | anthropic | 1577.70 | 6943 | Proprietary |
| 24 | Qwen3.8-27B | alibaba | 1574.68 | 8233 | Apache 2.0 |
| 25 | GPT-6 Luna (Max) | openai | 1566.83 | 7938 | Proprietary |
| 26 | Claude Opus 4.7 | anthropic | 1562.53 | 7468 | Proprietary |
| 27 | Grok 4.5 | xai | 1561.60 | 4828 | Proprietary |
| 28 | Step 5 Preview (High) | stepfun | 1549.64 | 4509 | Proprietary |
| 29 | Gemini 3.6 Flash (High) | google | 1545.47 | 1792 | Proprietary |
| 30 | Claude Opus 4.6 (High) | anthropic | 1543.05 | 7928 | Proprietary |

## LMArena 图像编辑·综合

- category_id：`arena_image_edit_overall`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=image_edit, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 63 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | GPT-Image-2.5 Sunburst | openai | 1517.42 | 125387 | Proprietary |
| 2 | GPT-Image-2.5 Flare | openai | 1483.08 | 122435 | Proprietary |
| 3 | GPT-Image-2.6 Sunburst (Medium) | openai | 1475.77 | 3843 | Proprietary |
| 4 | MAI-Image-2.7-Preview | microsoft-ai | 1467.19 | 19682 | Proprietary |
| 5 | GPT-Image-2.6 Flare (Medium) | openai | 1462.02 | 3852 | Proprietary |
| 6 | GPT-Image-2 (Medium) | openai | 1459.92 | 368928 | Proprietary |
| 7 | Grok Imagine Image 2.0 | xai | 1438.39 | 37184 | Proprietary |
| 8 | Gemini Nano Banana 2.1 | google | 1427.19 | 12864 | Proprietary |
| 9 | MAI-Image-2.6 | microsoft-ai | 1426.53 | 89086 | Proprietary |
| 10 | Grok Imagine Image 2.0 (20260801) | xai | 1416.51 | 127412 | Proprietary |
| 11 | Krea 3 Ultra | krea | 1411.08 | 2924 | null |
| 12 | MAI-Image-2.5 | microsoft-ai | 1400.35 | 190033 | Proprietary |
| 13 | Muse Image | meta | 1399.31 | 204472 | Proprietary |
| 14 | Seedream 5.0 Pro | bytedance | 1391.44 | 353731 | Proprietary |
| 15 | Grok Imagine Image (Quality, 20260519) | xai | 1390.74 | 38200 | Proprietary |
| 16 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1390.16 | 706596 | Proprietary |
| 17 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1386.63 | 283171 | Proprietary |
| 18 | ChatGPT Image Latest (High Fidelity, 20251216) | openai | 1386.38 | 678721 | Proprietary |
| 19 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1385.19 | 540474 | Proprietary |
| 20 | Reve 2.1 | reve | 1373.54 | 20800 | Proprietary |
| 21 | GPT-Image-1.5 (High Fidelity) | openai | 1367.93 | 704630 | Proprietary |
| 22 | Qwen-Image-2.1 | alibaba | 1363.94 | 41522 | qwen-research |
| 23 | Reve 2.0 | reve | 1358.23 | 19291 | Proprietary |
| 24 | Ideogram 4.5 | ideogram | 1345.29 | 100744 | Proprietary |
| 25 | UNI-1.1 Max | luma-ai | 1333.89 | 43463 | Proprietary |
| 26 | Grok Imagine Image | xai | 1328.50 | 860575 | Proprietary |
| 27 | UNI-1.1 | luma-ai | 1316.09 | 248603 | Proprietary |
| 28 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1312.95 | 65601 | Proprietary |
| 29 | Seedream 4.5 | bytedance | 1302.60 | 1406275 | Proprietary |
| 30 | Qwen-Image-2.0-Pro (2026-06-22) | alibaba | 1302.50 | 56679 | Proprietary |

## LMArena 图像编辑·多图编辑

- category_id：`arena_image_edit_multi_image_edit`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=image_edit, category=multi_image_edit, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 46 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | GPT-Image-2.5 Sunburst | openai | 1523.66 | 62687 | Proprietary |
| 2 | GPT-Image-2.5 Flare | openai | 1475.08 | 62046 | Proprietary |
| 3 | GPT-Image-2 (Medium) | openai | 1453.65 | 164664 | Proprietary |
| 4 | GPT-Image-2.6 Flare (Medium) | openai | 1438.87 | 4384 | Proprietary |
| 5 | Krea 3 Ultra | krea | 1432.11 | 9219 | null |
| 6 | Gemini Nano Banana 2.1 | google | 1431.15 | 10178 | Proprietary |
| 7 | Seedream 5.0 Pro | bytedance | 1412.63 | 113406 | Proprietary |
| 8 | Muse Image | meta | 1398.56 | 127619 | Proprietary |
| 9 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1370.21 | 137916 | Proprietary |
| 10 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1365.29 | 297970 | Proprietary |
| 11 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1363.42 | 289271 | Proprietary |
| 12 | ChatGPT Image Latest (High Fidelity, 20251216) | openai | 1350.34 | 276203 | Proprietary |
| 13 | Reve 2.0 | reve | 1344.01 | 10325 | Proprietary |
| 14 | GPT-Image-1.5 (High Fidelity) | openai | 1341.92 | 254156 | Proprietary |
| 15 | Ideogram 4.5 | ideogram | 1334.02 | 14019 | Proprietary |
| 16 | UNI-1.1 Max | luma-ai | 1308.00 | 21996 | Proprietary |
| 17 | Seedream 4.5 | bytedance | 1289.96 | 645309 | Proprietary |
| 18 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1289.35 | 29393 | Proprietary |
| 19 | Wan 2.7 Image Pro | alibaba | 1289.18 | 18012 | Proprietary |
| 20 | UNI-1.1 | luma-ai | 1287.01 | 110838 | Proprietary |
| 21 | Wan 2.7 Image | alibaba | 1279.84 | 19343 | Proprietary |
| 22 | Seedream 5.0 Lite | bytedance | 1266.44 | 411774 | Proprietary |
| 23 | Reve v1.1 | reve | 1261.62 | 271257 | Proprietary |
| 24 | Kling Image O1 | kling | 1253.04 | 48522 | Proprietary |
| 25 | FLUX.2 [max] | bfl | 1249.00 | 146031 | Proprietary |
| 26 | FLUX.2 [pro] | bfl | 1239.94 | 275666 | Proprietary |
| 27 | Gemini 2.5 Flash Image Preview (nano-banana) | google | 1234.94 | 4734100 | Proprietary |
| 28 | FLUX.2 [flex] | bfl | 1234.14 | 134549 | Proprietary |
| 29 | Reve v1 | reve | 1224.19 | 552635 | Proprietary |
| 30 | Wan 2.6 Image | alibaba | 1220.74 | 250330 | Proprietary |

## LMArena 图像编辑·智能体式

- category_id：`arena_image_edit_agentic`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=image_edit, category=agentic, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 23 个模型，本表取 rank 最小的 23 个; 该榜仅 23 行，已全量收录（不足 30）

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | GPT-Image-2.5 Sunburst | openai | 1539.97 | 6352 | Proprietary |
| 2 | GPT-Image-2.5 Flare | openai | 1492.91 | 6176 | Proprietary |
| 3 | MAI-Image-2.7-Preview | microsoft-ai | 1463.60 | 1413 | Proprietary |
| 4 | GPT-Image-2 (Medium) | openai | 1461.25 | 5979 | Proprietary |
| 5 | Grok Imagine Image 2.0 | xai | 1425.47 | 1942 | Proprietary |
| 6 | MAI-Image-2.6 | microsoft-ai | 1418.26 | 3550 | Proprietary |
| 7 | Grok Imagine Image 2.0 (20260801) | xai | 1412.58 | 6790 | Proprietary |
| 8 | Seedream 5.0 Pro | bytedance | 1410.42 | 6433 | Proprietary |
| 9 | ChatGPT Image Latest (High Fidelity, 20251216) | openai | 1405.39 | 4750 | Proprietary |
| 10 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1404.41 | 5341 | Proprietary |
| 11 | Muse Image | meta | 1387.94 | 5490 | Proprietary |
| 12 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1375.90 | 5213 | Proprietary |
| 13 | Qwen-Image-2.1 | alibaba | 1361.35 | 2093 | qwen-research |
| 14 | GPT-Image-1.5 (High Fidelity) | openai | 1359.62 | 4874 | Proprietary |
| 15 | Grok Imagine Image | xai | 1313.71 | 9163 | Proprietary |
| 16 | Ideogram 4.5 | ideogram | 1300.30 | 6572 | Proprietary |
| 17 | UNI-1.1 | luma-ai | 1296.72 | 3179 | Proprietary |
| 18 | Seedream 4.5 | bytedance | 1287.79 | 10280 | Proprietary |
| 19 | Seedream 5.0 Lite | bytedance | 1287.79 | 6065 | Proprietary |
| 20 | Gemini 2.5 Flash Image Preview (nano-banana) | google | 1286.50 | 10958 | Proprietary |
| 21 | Wan 2.5 Preview | alibaba | 1217.24 | 517 | Proprietary |
| 22 | FLUX.2 [pro] | bfl | 1212.06 | 4536 | Proprietary |
| 23 | Wan 2.6 Image | alibaba | 1195.40 | 4840 | Proprietary |

## LMArena 图像编辑·多图编辑·智能体式

- category_id：`arena_image_edit_multi_image_edit_agentic`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=image_edit, category=multi_image_edit_agentic, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 17 个模型，本表取 rank 最小的 17 个; 该榜仅 17 行，已全量收录（不足 30）

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | GPT-Image-2.5 Sunburst | openai | 1545.09 | 5678 | Proprietary |
| 2 | GPT-Image-2 (Medium) | openai | 1491.30 | 5353 | Proprietary |
| 3 | GPT-Image-2.5 Flare | openai | 1481.81 | 5565 | Proprietary |
| 4 | Seedream 5.0 Pro | bytedance | 1424.84 | 6406 | Proprietary |
| 5 | Muse Image | meta | 1406.75 | 4455 | Proprietary |
| 6 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1391.69 | 6070 | Proprietary |
| 7 | Krea 3 Ultra | krea | 1387.05 | 1005 | null |
| 8 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1387.05 | 4637 | Proprietary |
| 9 | ChatGPT Image Latest (High Fidelity, 20251216) | openai | 1369.64 | 4702 | Proprietary |
| 10 | GPT-Image-1.5 (High Fidelity) | openai | 1359.46 | 4023 | Proprietary |
| 11 | Ideogram 4.5 | ideogram | 1305.00 | 939 | Proprietary |
| 12 | UNI-1.1 | luma-ai | 1282.39 | 2266 | Proprietary |
| 13 | Seedream 4.5 | bytedance | 1280.31 | 9843 | Proprietary |
| 14 | Seedream 5.0 Lite | bytedance | 1249.98 | 9815 | Proprietary |
| 15 | Gemini 2.5 Flash Image Preview (nano-banana) | google | 1225.63 | 9919 | Proprietary |
| 16 | FLUX.2 [pro] | bfl | 1182.61 | 3692 | Proprietary |
| 17 | Wan 2.6 Image | alibaba | 1169.34 | 3701 | Proprietary |

## LMArena 文生图·综合

- category_id：`arena_text_to_image_overall`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=text_to_image, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 84 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | GPT-Image-2.5 Sunburst | openai | 1428.88 | 60081 | Proprietary |
| 2 | GPT-Image-2.6 Sunburst (Medium) | openai | 1408.86 | 2972 | Proprietary |
| 3 | GPT-Image-2.5 Flare | openai | 1401.76 | 59106 | Proprietary |
| 4 | GPT-Image-2.6 Flare (Medium) | openai | 1382.77 | 2796 | Proprietary |
| 5 | GPT-Image-2 (Medium) | openai | 1382.19 | 109042 | Proprietary |
| 6 | MAI-Image-2.6 | microsoft-ai | 1329.69 | 40495 | Proprietary |
| 7 | Gemini Nano Banana 2.1 | google | 1325.30 | 5242 | Proprietary |
| 8 | Grok Imagine Image 2.0 | xai | 1317.95 | 10832 | Proprietary |
| 9 | Reve 2.1 | reve | 1300.22 | 8238 | Proprietary |
| 10 | Grok Imagine Image 2.0 (20260801) | xai | 1288.89 | 33919 | Proprietary |
| 11 | Muse Image | meta | 1268.20 | 59930 | Proprietary |
| 12 | Reve 2.0 | reve | 1267.68 | 15756 | Proprietary |
| 13 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1257.19 | 80662 | Proprietary |
| 14 | Qwen-Image-3.0-Pro | alibaba | 1254.04 | 11406 | Proprietary |
| 15 | MAI-Image-2.5 | microsoft-ai | 1253.00 | 61217 | Proprietary |
| 16 | Seedream 5.0 Pro | bytedance | 1250.06 | 112585 | Proprietary |
| 17 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1249.37 | 17790 | Proprietary |
| 18 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1246.31 | 191259 | Proprietary |
| 19 | GPT-Image-1.5 (High Fidelity) | openai | 1236.32 | 173799 | Proprietary |
| 20 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1231.81 | 86445 | Proprietary |
| 21 | Qwen-Image-2.1 | alibaba | 1226.54 | 19390 | qwen-research |
| 22 | Ideogram 4.0 (Quality) | ideogram | 1199.36 | 80646 | Ideogram Open Model |
| 23 | Qwen-Image-2.0-Pro (2026-06-22) | alibaba | 1191.54 | 13079 | Proprietary |
| 24 | UNI-1.1 Max | luma-ai | 1188.75 | 14080 | Proprietary |
| 25 | MAI-Image-2 | microsoft-ai | 1183.37 | 51436 | Proprietary |
| 26 | UNI-1.1 | luma-ai | 1182.25 | 60970 | Proprietary |
| 27 | Grok Imagine Image | xai | 1168.97 | 296187 | Proprietary |
| 28 | Recraft V4.1 Utility Pro | recraft | 1168.89 | 2624 | Proprietary |
| 29 | Cosmos3-Super-Text2Image (Agentic) | nvidia | 1164.86 | 10751 | OpenMDW-1.1 |
| 30 | FLUX.2 [max] | bfl | 1161.47 | 123133 | Proprietary |

## LMArena 文生图·艺术

- category_id：`arena_text_to_image_art`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=text_to_image, category=art, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 84 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | GPT-Image-2.5 Sunburst | openai | 1411.72 | 8671 | Proprietary |
| 2 | GPT-Image-2.6 Sunburst (Medium) | openai | 1407.39 | 410 | Proprietary |
| 3 | GPT-Image-2.5 Flare | openai | 1387.33 | 8496 | Proprietary |
| 4 | GPT-Image-2.6 Flare (Medium) | openai | 1375.97 | 421 | Proprietary |
| 5 | GPT-Image-2 (Medium) | openai | 1371.22 | 14422 | Proprietary |
| 6 | MAI-Image-2.6 | microsoft-ai | 1338.76 | 5819 | Proprietary |
| 7 | Grok Imagine Image 2.0 | xai | 1328.91 | 1342 | Proprietary |
| 8 | Reve 2.1 | reve | 1291.36 | 1186 | Proprietary |
| 9 | Grok Imagine Image 2.0 (20260801) | xai | 1280.49 | 4562 | Proprietary |
| 10 | MAI-Image-2.5 | microsoft-ai | 1276.93 | 9113 | Proprietary |
| 11 | Gemini Nano Banana 2.1 | google | 1276.62 | 830 | Proprietary |
| 12 | Seedream 5.0 Pro | bytedance | 1261.72 | 15945 | Proprietary |
| 13 | Muse Image | meta | 1258.01 | 8426 | Proprietary |
| 14 | Reve 2.0 | reve | 1256.98 | 2151 | Proprietary |
| 15 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1255.83 | 2507 | Proprietary |
| 16 | Qwen-Image-3.0-Pro | alibaba | 1254.27 | 1671 | Proprietary |
| 17 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1239.75 | 11601 | Proprietary |
| 18 | Qwen-Image-2.1 | alibaba | 1235.03 | 2491 | qwen-research |
| 19 | GPT-Image-1.5 (High Fidelity) | openai | 1224.93 | 24643 | Proprietary |
| 20 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1224.49 | 27096 | Proprietary |
| 21 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1216.96 | 13146 | Proprietary |
| 22 | Ideogram 4.0 (Quality) | ideogram | 1199.12 | 11414 | Ideogram Open Model |
| 23 | UNI-1.1 Max | luma-ai | 1192.23 | 2024 | Proprietary |
| 24 | Cosmos3-Super-Text2Image (Agentic) | nvidia | 1192.04 | 1678 | OpenMDW-1.1 |
| 25 | UNI-1.1 | luma-ai | 1188.81 | 8829 | Proprietary |
| 26 | Qwen-Image-2.0-Pro (2026-06-22) | alibaba | 1179.50 | 1901 | Proprietary |
| 27 | Recraft V4.1 Utility Pro | recraft | 1178.58 | 405 | Proprietary |
| 28 | MAI-Image-2 | microsoft-ai | 1176.99 | 6408 | Proprietary |
| 29 | Grok Imagine Image | xai | 1175.93 | 39405 | Proprietary |
| 30 | Cosmos3-Super-Text2Image | nvidia | 1175.92 | 2574 | OpenMDW-1.1 |

## LMArena 文生图·写实

- category_id：`arena_text_to_image_photorealistic`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=text_to_image, category=photorealistic, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 84 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | GPT-Image-2.5 Sunburst | openai | 1435.11 | 20525 | Proprietary |
| 2 | GPT-Image-2.5 Flare | openai | 1417.09 | 19790 | Proprietary |
| 3 | GPT-Image-2.6 Sunburst (Medium) | openai | 1409.23 | 1060 | Proprietary |
| 4 | GPT-Image-2.6 Flare (Medium) | openai | 1386.57 | 981 | Proprietary |
| 5 | GPT-Image-2 (Medium) | openai | 1378.94 | 40533 | Proprietary |
| 6 | Gemini Nano Banana 2.1 | google | 1336.47 | 2014 | Proprietary |
| 7 | MAI-Image-2.6 | microsoft-ai | 1330.47 | 14102 | Proprietary |
| 8 | Grok Imagine Image 2.0 | xai | 1312.64 | 3823 | Proprietary |
| 9 | Reve 2.1 | reve | 1301.98 | 3315 | Proprietary |
| 10 | Grok Imagine Image 2.0 (20260801) | xai | 1298.96 | 12027 | Proprietary |
| 11 | Muse Image | meta | 1278.03 | 21854 | Proprietary |
| 12 | Reve 2.0 | reve | 1277.01 | 6551 | Proprietary |
| 13 | Seedream 5.0 Pro | bytedance | 1274.22 | 42793 | Proprietary |
| 14 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1261.41 | 30807 | Proprietary |
| 15 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1260.40 | 79831 | Proprietary |
| 16 | Qwen-Image-3.0-Pro | alibaba | 1260.18 | 4372 | Proprietary |
| 17 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1258.66 | 7441 | Proprietary |
| 18 | MAI-Image-2.5 | microsoft-ai | 1250.71 | 23660 | Proprietary |
| 19 | GPT-Image-1.5 (High Fidelity) | openai | 1246.76 | 68901 | Proprietary |
| 20 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1241.11 | 39139 | Proprietary |
| 21 | Qwen-Image-2.1 | alibaba | 1229.58 | 6811 | qwen-research |
| 22 | Qwen-Image-2.0-Pro (2026-06-22) | alibaba | 1208.40 | 5311 | Proprietary |
| 23 | MAI-Image-2 | microsoft-ai | 1203.23 | 20911 | Proprietary |
| 24 | Ideogram 4.0 (Quality) | ideogram | 1200.99 | 30848 | Ideogram Open Model |
| 25 | UNI-1.1 Max | luma-ai | 1187.58 | 5922 | Proprietary |
| 26 | UNI-1.1 | luma-ai | 1182.19 | 23535 | Proprietary |
| 27 | Recraft V4.1 Utility Pro | recraft | 1181.02 | 1020 | Proprietary |
| 28 | Grok Imagine Image | xai | 1176.95 | 119950 | Proprietary |
| 29 | Grok Imagine Image Pro | xai | 1170.30 | 41388 | Proprietary |
| 30 | Seedream 4.5 | bytedance | 1166.60 | 131928 | Proprietary |

## LMArena 文生图·人像

- category_id：`arena_text_to_image_portraits`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=text_to_image, category=portraits, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 84 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | GPT-Image-2.6 Sunburst (Medium) | openai | 1460.51 | 440 | Proprietary |
| 2 | GPT-Image-2.5 Sunburst | openai | 1459.75 | 9610 | Proprietary |
| 3 | GPT-Image-2.6 Flare (Medium) | openai | 1442.36 | 420 | Proprietary |
| 4 | GPT-Image-2.5 Flare | openai | 1439.57 | 9211 | Proprietary |
| 5 | GPT-Image-2 (Medium) | openai | 1425.10 | 20135 | Proprietary |
| 6 | MAI-Image-2.6 | microsoft-ai | 1342.76 | 7134 | Proprietary |
| 7 | Gemini Nano Banana 2.1 | google | 1336.18 | 1041 | Proprietary |
| 8 | Grok Imagine Image 2.0 | xai | 1332.52 | 2159 | Proprietary |
| 9 | Grok Imagine Image 2.0 (20260801) | xai | 1325.12 | 6150 | Proprietary |
| 10 | Reve 2.1 | reve | 1316.44 | 1653 | Proprietary |
| 11 | Muse Image | meta | 1289.38 | 11032 | Proprietary |
| 12 | Seedream 5.0 Pro | bytedance | 1287.65 | 22097 | Proprietary |
| 13 | Reve 2.0 | reve | 1281.85 | 3241 | Proprietary |
| 14 | Qwen-Image-3.0-Pro | alibaba | 1281.16 | 2352 | Proprietary |
| 15 | GPT-Image-1.5 (High Fidelity) | openai | 1258.93 | 33613 | Proprietary |
| 16 | Qwen-Image-2.1 | alibaba | 1255.85 | 3676 | qwen-research |
| 17 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1255.62 | 42564 | Proprietary |
| 18 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1254.90 | 15899 | Proprietary |
| 19 | MAI-Image-2.5 | microsoft-ai | 1254.88 | 11787 | Proprietary |
| 20 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1244.04 | 3721 | Proprietary |
| 21 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1231.88 | 21893 | Proprietary |
| 22 | Qwen-Image-2.0-Pro (2026-06-22) | alibaba | 1216.65 | 2571 | Proprietary |
| 23 | MAI-Image-2 | microsoft-ai | 1207.18 | 11493 | Proprietary |
| 24 | Ideogram 4.0 (Quality) | ideogram | 1194.12 | 16431 | Ideogram Open Model |
| 25 | Grok Imagine Image | xai | 1184.35 | 65404 | Proprietary |
| 26 | Cosmos3-Super-Text2Image (Agentic) | nvidia | 1183.19 | 2652 | OpenMDW-1.1 |
| 27 | UNI-1.1 | luma-ai | 1175.48 | 11874 | Proprietary |
| 28 | Grok Imagine Image Pro | xai | 1171.80 | 22462 | Proprietary |
| 29 | Recraft V4.1 Utility Pro | recraft | 1167.38 | 521 | Proprietary |
| 30 | Seedream 4.5 | bytedance | 1166.74 | 70829 | Proprietary |

## LMArena 文生图·卡通

- category_id：`arena_text_to_image_cartoon`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=text_to_image, category=cartoon, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 84 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | GPT-Image-2.6 Sunburst (Medium) | openai | 1466.00 | 1264 | Proprietary |
| 2 | GPT-Image-2.5 Sunburst | openai | 1458.67 | 23164 | Proprietary |
| 3 | GPT-Image-2.5 Flare | openai | 1428.28 | 23223 | Proprietary |
| 4 | GPT-Image-2.6 Flare (Medium) | openai | 1412.05 | 1147 | Proprietary |
| 5 | GPT-Image-2 (Medium) | openai | 1403.19 | 43497 | Proprietary |
| 6 | Grok Imagine Image 2.0 | xai | 1352.94 | 3887 | Proprietary |
| 7 | MAI-Image-2.6 | microsoft-ai | 1346.72 | 15532 | Proprietary |
| 8 | Gemini Nano Banana 2.1 | google | 1323.83 | 1884 | Proprietary |
| 9 | Reve 2.1 | reve | 1309.72 | 3189 | Proprietary |
| 10 | Grok Imagine Image 2.0 (20260801) | xai | 1303.25 | 12351 | Proprietary |
| 11 | Qwen-Image-3.0-Pro | alibaba | 1275.88 | 4266 | Proprietary |
| 12 | Reve 2.0 | reve | 1274.81 | 5969 | Proprietary |
| 13 | Muse Image | meta | 1274.64 | 22216 | Proprietary |
| 14 | MAI-Image-2.5 | microsoft-ai | 1268.59 | 24133 | Proprietary |
| 15 | Seedream 5.0 Pro | bytedance | 1263.22 | 40888 | Proprietary |
| 16 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1260.91 | 30148 | Proprietary |
| 17 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1255.93 | 6746 | Proprietary |
| 18 | GPT-Image-1.5 (High Fidelity) | openai | 1243.85 | 67293 | Proprietary |
| 19 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1243.82 | 76071 | Proprietary |
| 20 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1237.13 | 34876 | Proprietary |
| 21 | Qwen-Image-2.1 | alibaba | 1234.28 | 6739 | qwen-research |
| 22 | UNI-1.1 Max | luma-ai | 1193.28 | 5291 | Proprietary |
| 23 | Ideogram 4.0 (Quality) | ideogram | 1192.46 | 30804 | Ideogram Open Model |
| 24 | UNI-1.1 | luma-ai | 1192.11 | 22064 | Proprietary |
| 25 | Qwen-Image-2.0-Pro (2026-06-22) | alibaba | 1188.14 | 4904 | Proprietary |
| 26 | Cosmos3-Super-Text2Image (Agentic) | nvidia | 1184.64 | 4202 | OpenMDW-1.1 |
| 27 | MAI-Image-2 | microsoft-ai | 1180.37 | 21190 | Proprietary |
| 28 | Recraft V4.1 Utility Pro | recraft | 1177.01 | 979 | Proprietary |
| 29 | Cosmos3-Super-Text2Image | nvidia | 1175.52 | 7066 | OpenMDW-1.1 |
| 30 | Grok Imagine Image | xai | 1173.75 | 119225 | Proprietary |

## LMArena 文生图·3D 建模

- category_id：`arena_text_to_image_3d_modeling`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=text_to_image, category=3d_modeling, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 84 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | GPT-Image-2.5 Sunburst | openai | 1415.68 | 5599 | Proprietary |
| 2 | GPT-Image-2.6 Sunburst (Medium) | openai | 1401.79 | 249 | Proprietary |
| 3 | GPT-Image-2.5 Flare | openai | 1380.74 | 5575 | Proprietary |
| 4 | GPT-Image-2 (Medium) | openai | 1366.11 | 10228 | Proprietary |
| 5 | GPT-Image-2.6 Flare (Medium) | openai | 1360.43 | 249 | Proprietary |
| 6 | Gemini Nano Banana 2.1 | google | 1325.98 | 464 | Proprietary |
| 7 | MAI-Image-2.6 | microsoft-ai | 1323.33 | 3414 | Proprietary |
| 8 | Grok Imagine Image 2.0 | xai | 1292.95 | 744 | Proprietary |
| 9 | Reve 2.1 | reve | 1281.01 | 774 | Proprietary |
| 10 | Grok Imagine Image 2.0 (20260801) | xai | 1257.76 | 2883 | Proprietary |
| 11 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1255.33 | 7456 | Proprietary |
| 12 | MAI-Image-2.5 | microsoft-ai | 1251.38 | 5681 | Proprietary |
| 13 | Qwen-Image-3.0-Pro | alibaba | 1251.20 | 902 | Proprietary |
| 14 | Seedream 5.0 Pro | bytedance | 1246.25 | 9702 | Proprietary |
| 15 | Muse Image | meta | 1238.65 | 5145 | Proprietary |
| 16 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1232.44 | 18296 | Proprietary |
| 17 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1225.27 | 1757 | Proprietary |
| 18 | Reve 2.0 | reve | 1222.41 | 1453 | Proprietary |
| 19 | GPT-Image-1.5 (High Fidelity) | openai | 1217.73 | 17593 | Proprietary |
| 20 | Qwen-Image-2.1 | alibaba | 1213.59 | 1467 | qwen-research |
| 21 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1210.75 | 8756 | Proprietary |
| 22 | Qwen-Image-2.0-Pro (2026-06-22) | alibaba | 1195.36 | 1261 | Proprietary |
| 23 | MAI-Image-2 | microsoft-ai | 1179.57 | 5005 | Proprietary |
| 24 | Grok Imagine Image | xai | 1176.74 | 28204 | Proprietary |
| 25 | Cosmos3-Super-Text2Image | nvidia | 1175.83 | 1530 | OpenMDW-1.1 |
| 26 | FLUX.2 [flex] | bfl | 1173.08 | 15784 | Proprietary |
| 27 | Cosmos3-Super-Text2Image (Agentic) | nvidia | 1172.81 | 936 | OpenMDW-1.1 |
| 28 | UNI-1.1 Max | luma-ai | 1172.71 | 1164 | Proprietary |
| 29 | Ideogram 4.0 (Quality) | ideogram | 1170.22 | 7046 | Ideogram Open Model |
| 30 | UNI-1.1 | luma-ai | 1169.02 | 5108 | Proprietary |

## LMArena 文生图·商业设计

- category_id：`arena_text_to_image_commercial_design`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=text_to_image, category=commercial_design, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 84 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | GPT-Image-2.5 Sunburst | openai | 1416.56 | 19048 | Proprietary |
| 2 | GPT-Image-2.6 Sunburst (Medium) | openai | 1394.62 | 879 | Proprietary |
| 3 | GPT-Image-2.5 Flare | openai | 1387.41 | 18769 | Proprietary |
| 4 | GPT-Image-2 (Medium) | openai | 1385.62 | 39824 | Proprietary |
| 5 | GPT-Image-2.6 Flare (Medium) | openai | 1373.55 | 841 | Proprietary |
| 6 | MAI-Image-2.6 | microsoft-ai | 1332.25 | 12140 | Proprietary |
| 7 | Gemini Nano Banana 2.1 | google | 1327.65 | 1651 | Proprietary |
| 8 | Grok Imagine Image 2.0 | xai | 1325.37 | 2622 | Proprietary |
| 9 | Reve 2.1 | reve | 1315.30 | 2957 | Proprietary |
| 10 | Grok Imagine Image 2.0 (20260801) | xai | 1288.96 | 10176 | Proprietary |
| 11 | Reve 2.0 | reve | 1278.15 | 6029 | Proprietary |
| 12 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1266.88 | 25800 | Proprietary |
| 13 | MAI-Image-2.5 | microsoft-ai | 1259.23 | 22284 | Proprietary |
| 14 | Muse Image | meta | 1257.66 | 18831 | Proprietary |
| 15 | Qwen-Image-3.0-Pro | alibaba | 1255.45 | 3631 | Proprietary |
| 16 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1248.25 | 6339 | Proprietary |
| 17 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1245.42 | 65264 | Proprietary |
| 18 | GPT-Image-1.5 (High Fidelity) | openai | 1237.77 | 66216 | Proprietary |
| 19 | Qwen-Image-2.1 | alibaba | 1237.20 | 5375 | qwen-research |
| 20 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1235.53 | 27355 | Proprietary |
| 21 | Seedream 5.0 Pro | bytedance | 1235.48 | 35667 | Proprietary |
| 22 | Ideogram 4.0 (Quality) | ideogram | 1217.10 | 25775 | Ideogram Open Model |
| 23 | UNI-1.1 Max | luma-ai | 1197.12 | 5425 | Proprietary |
| 24 | Qwen-Image-2.0-Pro (2026-06-22) | alibaba | 1188.05 | 4863 | Proprietary |
| 25 | UNI-1.1 | luma-ai | 1183.85 | 20798 | Proprietary |
| 26 | Reve v1.5 | reve | 1182.69 | 15457 | Proprietary |
| 27 | MAI-Image-2 | microsoft-ai | 1176.14 | 19937 | Proprietary |
| 28 | Grok Imagine Image | xai | 1174.35 | 105842 | Proprietary |
| 29 | FLUX.2 [flex] | bfl | 1172.40 | 57795 | Proprietary |
| 30 | Grok Imagine Image Pro | xai | 1167.60 | 36637 | Proprietary |

## LMArena 文生图·文字渲染

- category_id：`arena_text_to_image_text_rendering`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=text_to_image, category=text_rendering, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 84 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | GPT-Image-2.5 Sunburst | openai | 1465.65 | 18503 | Proprietary |
| 2 | GPT-Image-2.5 Flare | openai | 1435.34 | 18183 | Proprietary |
| 3 | GPT-Image-2.6 Sunburst (Medium) | openai | 1432.96 | 876 | Proprietary |
| 4 | GPT-Image-2 (Medium) | openai | 1424.72 | 38727 | Proprietary |
| 5 | GPT-Image-2.6 Flare (Medium) | openai | 1402.92 | 861 | Proprietary |
| 6 | MAI-Image-2.6 | microsoft-ai | 1365.28 | 12381 | Proprietary |
| 7 | Gemini Nano Banana 2.1 | google | 1360.51 | 1581 | Proprietary |
| 8 | Grok Imagine Image 2.0 | xai | 1350.00 | 2814 | Proprietary |
| 9 | Reve 2.1 | reve | 1339.21 | 2739 | Proprietary |
| 10 | Grok Imagine Image 2.0 (20260801) | xai | 1328.38 | 10038 | Proprietary |
| 11 | Reve 2.0 | reve | 1298.09 | 5456 | Proprietary |
| 12 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1293.69 | 25003 | Proprietary |
| 13 | Muse Image | meta | 1292.61 | 18356 | Proprietary |
| 14 | Qwen-Image-3.0-Pro | alibaba | 1281.59 | 3610 | Proprietary |
| 15 | MAI-Image-2.5 | microsoft-ai | 1280.66 | 20836 | Proprietary |
| 16 | Gemini 3.1 Flash-Lite Image (nano-banana-2-lite) | google | 1273.51 | 5814 | Proprietary |
| 17 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1270.41 | 61600 | Proprietary |
| 18 | Gemini 3 Pro Image Preview (nano-banana-pro) | google | 1254.19 | 25700 | Proprietary |
| 19 | Seedream 5.0 Pro | bytedance | 1253.96 | 34929 | Proprietary |
| 20 | GPT-Image-1.5 (High Fidelity) | openai | 1251.42 | 61637 | Proprietary |
| 21 | Qwen-Image-2.1 | alibaba | 1250.47 | 5431 | qwen-research |
| 22 | Ideogram 4.0 (Quality) | ideogram | 1231.28 | 24928 | Ideogram Open Model |
| 23 | UNI-1.1 Max | luma-ai | 1218.35 | 4788 | Proprietary |
| 24 | UNI-1.1 | luma-ai | 1209.13 | 19316 | Proprietary |
| 25 | Qwen-Image-2.0-Pro (2026-06-22) | alibaba | 1202.38 | 4367 | Proprietary |
| 26 | Reve v1.5 | reve | 1186.79 | 13597 | Proprietary |
| 27 | Grok Imagine Image | xai | 1184.31 | 102967 | Proprietary |
| 28 | Grok Imagine Image Pro | xai | 1181.32 | 34994 | Proprietary |
| 29 | MAI-Image-2 | microsoft-ai | 1176.20 | 19379 | Proprietary |
| 30 | FLUX.2 [flex] | bfl | 1171.56 | 52304 | Proprietary |

## LMArena 文生图·智能体式

- category_id：`arena_text_to_image_agentic`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=text_to_image, category=agentic, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 27 个模型，本表取 rank 最小的 27 个; 该榜仅 27 行，已全量收录（不足 30）

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | GPT-Image-2.5 Sunburst | openai | 1397.98 | 9971 | Proprietary |
| 2 | GPT-Image-2.6 Sunburst (Medium) | openai | 1378.93 | 212 | Proprietary |
| 3 | GPT-Image-2.5 Flare | openai | 1364.42 | 9968 | Proprietary |
| 4 | GPT-Image-2 (Medium) | openai | 1339.56 | 3367 | Proprietary |
| 5 | MAI-Image-2.6 | microsoft-ai | 1319.12 | 3467 | Proprietary |
| 6 | Grok Imagine Image 2.0 | xai | 1288.62 | 1625 | Proprietary |
| 7 | Grok Imagine Image 2.0 (20260801) | xai | 1265.43 | 4200 | Proprietary |
| 8 | Gemini 3.1 Flash Image (nano-banana-2, Web Search) | google | 1257.42 | 4285 | Proprietary |
| 9 | Seedream 5.0 Pro | bytedance | 1239.69 | 4279 | Proprietary |
| 10 | GPT-Image-1.5 (High Fidelity) | openai | 1237.66 | 1214 | Proprietary |
| 11 | Gemini 3 Pro Image (nano-banana-pro, 2K) | google | 1237.12 | 3673 | Proprietary |
| 12 | Muse Image | meta | 1233.03 | 3861 | Proprietary |
| 13 | Qwen-Image-2.1 | alibaba | 1231.34 | 2162 | qwen-research |
| 14 | Grok Imagine Image | xai | 1169.51 | 5446 | Proprietary |
| 15 | Krea 2 Medium | krea | 1165.77 | 4013 | Proprietary |
| 16 | Krea 2 Turbo | krea | 1164.25 | 3482 | krea-2-community-license |
| 17 | Seedream 4.5 | bytedance | 1162.99 | 5612 | Proprietary |
| 18 | Wan 2.6 | alibaba | 1146.40 | 5058 | Proprietary |
| 19 | Ideogram 4.0 (Quality) | ideogram | 1143.02 | 4087 | Ideogram Open Model |
| 20 | Seedream 5.0 Lite | bytedance | 1142.96 | 4039 | Proprietary |
| 21 | Krea 2 Large | krea | 1141.78 | 3295 | Proprietary |
| 22 | Gemini 2.5 Flash Image Preview (nano-banana) | google | 1138.71 | 5473 | Proprietary |
| 23 | FLUX.2 [pro] | bfl | 1136.79 | 3051 | Proprietary |
| 24 | UNI-1.1 | luma-ai | 1134.52 | 2580 | Proprietary |
| 25 | Wan 2.5 Preview | alibaba | 1130.84 | 3341 | Proprietary |
| 26 | Recraft V4 | recraft | 1118.00 | 4082 | Proprietary |
| 27 | HiDream-O1-Image | hidream | 1111.30 | 2943 | MIT |

## LMArena 文生图·英文

- category_id：`arena_text_to_image_english`
- 数据日期（as_of）：2025-02-11
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=text_to_image, category=english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 8 个模型，本表取 rank 最小的 8 个; 该榜仅 8 行，已全量收录（不足 30）; 注意：该 category 数据日期停留在 2025-02-11，疑似停止更新，非当前最新榜单

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | imagen-3.0-generate-002 | google | 1114.93 | 20572 | Proprietary |
| 2 | flux-1.1-pro | bfl | 1054.77 | 21595 | Proprietary |
| 3 | recraft-v3 | recraft | 1033.86 | 23395 | Proprietary |
| 4 | ideogram-v2 | ideogram | 1033.15 | 23251 | Proprietary |
| 5 | photon | luma-ai | 1025.34 | 18265 | Proprietary |
| 6 | flux-1-dev-fp8 | bfl | 1004.53 | 23487 | Open |
| 7 | dall-e-3 | openai | 978.00 | 22242 | Proprietary |
| 8 | stable-diffusion-v35-large | Stability AI | 972.20 | 20253 | Open |

## LMArena 文生图·中文

- category_id：`arena_text_to_image_chinese`
- 数据日期（as_of）：2025-01-24
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=text_to_image, category=chinese, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 8 个模型，本表取 rank 最小的 8 个; 该榜仅 8 行，已全量收录（不足 30）; 注意：该 category 数据日期停留在 2025-01-24，疑似停止更新，非当前最新榜单

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | recraft-v3 | recraft | 1028.98 | 292 | Proprietary |
| 2 | photon | luma-ai | 1024.61 | 236 | Proprietary |
| 3 | ideogram-v2 | ideogram | 983.07 | 286 | Proprietary |
| 4 | dall-e-3 | openai | 978.00 | 296 | Proprietary |
| 5 | imagen-3.0-generate-002 | google | 775.37 | 54 | Proprietary |
| 6 | flux-1-dev-fp8 | bfl | 720.72 | 342 | Open |
| 7 | flux-1.1-pro | bfl | 719.90 | 277 | Proprietary |
| 8 | stable-diffusion-v35-large | Stability AI | 719.23 | 327 | Open |

## LMArena 文生图·俄语

- category_id：`arena_text_to_image_russian`
- 数据日期（as_of）：2025-01-24
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=text_to_image, category=russian, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 8 个模型，本表取 rank 最小的 8 个; 该榜仅 8 行，已全量收录（不足 30）; 注意：该 category 数据日期停留在 2025-01-24，疑似停止更新，非当前最新榜单

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | dall-e-3 | openai | 978.00 | 778 | Proprietary |
| 2 | photon | luma-ai | 960.70 | 754 | Proprietary |
| 3 | recraft-v3 | recraft | 941.89 | 816 | Proprietary |
| 4 | ideogram-v2 | ideogram | 933.70 | 785 | Proprietary |
| 5 | imagen-3.0-generate-002 | google | 904.54 | 160 | Proprietary |
| 6 | flux-1.1-pro | bfl | 685.88 | 791 | Proprietary |
| 7 | stable-diffusion-v35-large | Stability AI | 663.83 | 985 | Open |
| 8 | flux-1-dev-fp8 | bfl | 658.09 | 819 | Open |

## LMArena 文生视频·综合

- category_id：`arena_text_to_video_overall`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=text_to_video, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 50 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | Gemini Omni 1.2 Flash | google | 1541.41 | 1742 | Proprietary |
| 2 | Gemini Omni 1.1 Flash | google | 1513.58 | 1803 | Proprietary |
| 3 | gemini-omni-flash | google | 1509.46 | 46396 | Proprietary |
| 4 | FLUX 3 Video | bfl | 1490.55 | 1321 | Proprietary |
| 5 | Grok Imagine Video 1.5 | xai | 1486.28 | 1260 | Proprietary |
| 6 | Dreamina Seedance 2.0 (720p) | bytedance | 1481.31 | 72038 | Proprietary |
| 7 | Dreamina Seedance 2.5 (720p) | bytedance | 1480.38 | 25044 | Proprietary |
| 8 | Wan 3.0 | alibaba | 1477.28 | 3080 | Proprietary |
| 9 | SkyReels V4 | skyreel | 1457.67 | 1074 | Proprietary |
| 10 | Muse Video | meta | 1456.85 | 2241 | Proprietary |
| 11 | MiniMax H3 | minimax | 1456.58 | 28943 | minimax-h3-community-license-agreement |
| 12 | HappyHorse 1.0 | aorizon | 1428.47 | 23006 | Proprietary |
| 13 | Sora 2 Pro | openai | 1367.44 | 56208 | Proprietary |
| 14 | Veo 3.1 (Audio) | google | 1363.06 | 13819 | Proprietary |
| 15 | Veo 3.1 (Audio, 1080p) | google | 1362.61 | 25760 | Proprietary |
| 16 | Veo 3.1 Fast (Audio) | google | 1361.35 | 40389 | Proprietary |
| 17 | Veo 3.1 Fast (Audio, 1080p) | google | 1357.07 | 26595 | Proprietary |
| 18 | Veo 3 Fast (Audio) | google | 1347.45 | 25288 | Proprietary |
| 19 | Sora 2 | openai | 1342.64 | 74271 | Proprietary |
| 20 | Grok Imagine Video (720p) | xai | 1341.48 | 190307 | Proprietary |
| 21 | Veo 3 (Audio) | google | 1340.54 | 19041 | Proprietary |
| 22 | Wan 2.7 | alibaba | 1337.46 | 48201 | Proprietary |
| 23 | Wan 2.6 | alibaba | 1323.67 | 75458 | Proprietary |
| 24 | Seedance 1.5 Pro | bytedance | 1255.78 | 78309 | Proprietary |
| 25 | Veo 3 | google | 1254.63 | 15026 | Proprietary |
| 26 | Veo 3 Fast | google | 1250.56 | 15316 | Proprietary |
| 27 | Wan 2.5 Preview | alibaba | 1244.06 | 43432 | Proprietary |
| 28 | PixVerse V5.6 | None | 1237.89 | 33421 | Proprietary |
| 29 | Runway Gen-4.5 | runway | 1222.70 | 65833 | Proprietary |
| 30 | Kling 2.5 Turbo (1080p) | kling | 1219.55 | 2111 | Proprietary |

## LMArena 图生视频·综合

- category_id：`arena_image_to_video_overall`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=image_to_video, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 50 个模型，本表取 rank 最小的 30 个

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | Gemini Omni 1.2 Flash | google | 1502.44 | 2745 | Proprietary |
| 2 | MiniMax H3 | minimax | 1493.13 | 121819 | minimax-h3-community-license-agreement |
| 3 | Dreamina Seedance 2.5 (720p) | bytedance | 1488.16 | 42856 | Proprietary |
| 4 | Gemini Omni 1.1 Flash | google | 1486.47 | 3776 | Proprietary |
| 5 | Wan 3.0 | alibaba | 1480.88 | 3480 | Proprietary |
| 6 | Dreamina Seedance 2.0 (720p) | bytedance | 1478.53 | 148872 | Proprietary |
| 7 | SkyReels V4 | skyreel | 1475.90 | 1584 | Proprietary |
| 8 | gemini-omni-flash | google | 1463.15 | 136811 | Proprietary |
| 9 | HiDream-O1-Video-1.0 | hidream | 1455.11 | 25279 | Proprietary |
| 10 | Grok Imagine Video 1.5 (720p) | xai | 1453.90 | 198242 | Proprietary |
| 11 | FLUX 3 Video (20260811) | bfl | 1451.08 | 84740 | Proprietary |
| 12 | HappyHorse 1.0 | aorizon | 1443.24 | 73990 | Proprietary |
| 13 | Wan 2.7 | alibaba | 1428.23 | 109715 | Proprietary |
| 14 | Grok Imagine Video (720p) | xai | 1411.61 | 628186 | Proprietary |
| 15 | Veo 3.1 (Audio) | google | 1398.56 | 25283 | Proprietary |
| 16 | Veo 3.1 (Audio, 1080p) | google | 1388.67 | 55154 | Proprietary |
| 17 | Veo 3.1 Fast (Audio) | google | 1385.83 | 102935 | Proprietary |
| 18 | Grok Imagine Video (480p) | xai | 1385.00 | 19906 | Proprietary |
| 19 | Veo 3.1 Fast (Audio, 1080p) | google | 1372.33 | 56496 | Proprietary |
| 20 | Vidu Q3 Pro | shengshu | 1363.07 | 38707 | Proprietary |
| 21 | Kling 3.0 Pro | kling | 1353.36 | 264958 | Proprietary |
| 22 | Veo 3 (Audio) | google | 1331.71 | 32406 | Proprietary |
| 23 | Veo 3 Fast (Audio) | google | 1327.32 | 41245 | Proprietary |
| 24 | Wan 2.5 Preview | alibaba | 1321.94 | 17107 | Proprietary |
| 25 | Wan 2.6 | alibaba | 1308.99 | 143569 | Proprietary |
| 26 | Seedance 1.5 Pro | bytedance | 1306.80 | 254439 | Proprietary |
| 27 | PixVerse V5.6 | None | 1298.89 | 131286 | Proprietary |
| 28 | Kling 2.6 Pro | kling | 1293.99 | 210002 | Proprietary |
| 29 | Kling 2.5 Turbo (1080p) | kling | 1276.26 | 3801 | Proprietary |
| 30 | Seedance 1.0 Pro | bytedance | 1273.91 | 34026 | Proprietary |

## LMArena 视频编辑·综合

- category_id：`arena_video_edit_overall`
- 数据日期（as_of）：2026-11-06
- 来源：LMArena Leaderboard — <https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset>
- 说明：config=video_edit, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共 11 个模型，本表取 rank 最小的 11 个; 该榜仅 11 行，已全量收录（不足 30）

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | Wan 3.0 | alibaba | 1423.15 | 2081 | Proprietary |
| 2 | Dreamina Seedance 2.5 (720p) | bytedance | 1417.27 | 5049 | Proprietary |
| 3 | Gemini Omni 1.2 Flash | google | 1394.89 | 1197 | Proprietary |
| 4 | MiniMax H3 | minimax | 1384.46 | 8073 | minimax-h3-community-license-agreement |
| 5 | gemini-omni-flash | google | 1375.28 | 4916 | Proprietary |
| 6 | Dreamina Seedance 2.0 (720p) | bytedance | 1369.96 | 7285 | Proprietary |
| 7 | HappyHorse 1.0 | aorizon | 1305.99 | 3281 | Proprietary |
| 8 | Kling O3 Pro | kling | 1263.32 | 14386 | Proprietary |
| 9 | Grok Imagine Video | xai | 1249.08 | 18761 | Proprietary |
| 10 | Kling O1 Pro | kling | 1190.46 | 17648 | Proprietary |
| 11 | Runway Gen-4 Aleph | runway | 1181.36 | 10212 | Proprietary |

## OpenVLM Leaderboard（OpenCompass）·综合榜

- category_id：`openvlm_leaderboard_main`
- 数据日期（as_of）：2025/04/16
- 来源：OpenVLM Leaderboard (OpenCompass / VLMEvalKit) — <https://huggingface.co/spaces/opencompass/open_vlm_leaderboard>
- 说明：交叉参考（非 LMArena）。Space: https://huggingface.co/spaces/opencompass/open_vlm_leaderboard；Gradio 4.44.1，端点 POST /call/filter_df（SSE 流式返回 DataframeData），参数 fields=[Avg Score, Avg Rank, 19 个基准]、model_size/model_type 全选。Method 列为模型名（原为 HTML 链接，已剥离标签保留文本）；organization 该榜未提供，写 null。该榜共 285 个模型，本表取 Rank 1-30。Eval Date 取值区间：2024/05/15 ~ 2025/04/16。注意：该榜为静态评测榜，更新频率低于 LMArena。

| rank | model | organization | score | votes | license |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | InternVL3-78B | None | 81.30 | null | null |
| 2 | InternVL2.5-78B-MPO | None | 80.30 | null | null |
| 3 | InternVL3-38B | None | 79.90 | null | null |
| 4 | Step-1o | None | 79.90 | null | null |
| 5 | GPT-4.1-20250414 | None | 78.80 | null | null |
| 6 | InternVL2.5-38B-MPO | None | 78.30 | null | null |
| 7 | Qwen2.5-VL-72B | None | 78.10 | null | null |
| 8 | Ovis2-34B | None | 77.50 | null | null |
| 9 | GLM-4v-Plus-20250111 | None | 77.40 | null | null |
| 10 | InternVL3-14B | None | 77.00 | null | null |
| 11 | InternVL2.5-26B-MPO | None | 76.40 | null | null |
| 12 | Qwen2-VL-72B | None | 76.20 | null | null |
| 13 | InternVL3-8B | None | 75.80 | null | null |
| 14 | Qwen-VL-Max-0809 | None | 75.80 | null | null |
| 15 | InternVL2-Llama3-76B | None | 75.70 | null | null |
| 16 | Ovis2-16B | None | 75.60 | null | null |
| 17 | GPT-4o (0513, detail-high) | None | 75.50 | null | null |
| 18 | HunYuan-Standard-Vision | None | 75.40 | null | null |
| 19 | Taiyi | None | 75.30 | null | null |
| 20 | GPT-4o (0806, detail-high) | None | 75.10 | null | null |
| 21 | InternVL2.5-8B-MPO | None | 74.40 | null | null |
| 22 | BailingMM-Pro-0120 | None | 74.10 | null | null |
| 23 | Ovis2-8B | None | 73.80 | null | null |
| 24 | Ovis1.6-Gemma2-27B | None | 73.20 | null | null |
| 25 | GPT-4.1-mini-20250414 | None | 72.80 | null | null |
| 26 | abab7-preview | None | 72.80 | null | null |
| 27 | Qwen2.5-VL-7B | None | 72.70 | null | null |
| 28 | Kimi-VL-A3B-Instruct | None | 72.60 | null | null |
| 29 | GPT-4o (0513, detail-low) | None | 72.10 | null | null |
| 30 | MUG-U-7B | None | 72.00 | null | null |
