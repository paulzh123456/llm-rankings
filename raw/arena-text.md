# LMArena 文本族能力榜单 Top 30

- 数据来源：[LMArena Leaderboard](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)（HF 官方数据集 `lmarena-ai/leaderboard-dataset`，`split=latest`）
- 生成时间：2026-11-07T14:54:38+08:00
- 表数量：98（文本 29 + 风格控制 29 + 事实性 29 + 文档 1 + 文档风格控制 1 + 搜索 1 + 搜索事实性 1 + 搜索风格控制 1 + Agent 6）
- 说明：排名取榜单自身 `rank` 字段；`评分` 列在文本族为 `rating`（Arena Score，Elo 风格），在 Agent 族为 `score`（原始打分尺度，可为负）。

> 所有数值均直接取自上述数据集，未做任何推算或估算；字段缺失则写 null。

## 目录

1. [LMArena 文本·主榜·中文(Chinese)](#1-arena_text_chinese) — 30 行，as_of=2026-11-06
2. [LMArena 文本·主榜·编程(Coding)](#2-arena_text_coding) — 30 行，as_of=2026-11-06
3. [LMArena 文本·主榜·创意写作(Creative Writing)](#3-arena_text_creative_writing) — 30 行，as_of=2026-11-06
4. [LMArena 文本·主榜·英语(English)](#4-arena_text_english) — 30 行，as_of=2026-11-06
5. [LMArena 文本·主榜·去并列(Exclude Ties)](#5-arena_text_exclude_ties) — 30 行，as_of=2026-11-06
6. [LMArena 文本·主榜·专家级(Expert)](#6-arena_text_expert) — 30 行，as_of=2026-11-06
7. [LMArena 文本·主榜·法语(French)](#7-arena_text_french) — 30 行，as_of=2026-11-06
8. [LMArena 文本·主榜·德语(German)](#8-arena_text_german) — 30 行，as_of=2026-11-06
9. [LMArena 文本·主榜·难题(Hard Prompts)](#9-arena_text_hard_prompts) — 30 行，as_of=2026-11-06
10. [LMArena 文本·主榜·难题·英文(Hard Prompts English)](#10-arena_text_hard_prompts_english) — 30 行，as_of=2026-11-06
11. [LMArena 文本·主榜·行业·商业/管理/金融运营](#11-arena_text_industry_business_and_management_and_financial_operations) — 30 行，as_of=2026-11-06
12. [LMArena 文本·主榜·行业·娱乐/体育/传媒](#12-arena_text_industry_entertainment_and_sports_and_media) — 30 行，as_of=2026-11-06
13. [LMArena 文本·主榜·行业·法律与政府](#13-arena_text_industry_legal_and_government) — 30 行，as_of=2026-11-06
14. [LMArena 文本·主榜·行业·生命/物理/社会科学](#14-arena_text_industry_life_and_physical_and_social_science) — 30 行，as_of=2026-11-06
15. [LMArena 文本·主榜·行业·数学](#15-arena_text_industry_mathematical) — 30 行，as_of=2026-11-06
16. [LMArena 文本·主榜·行业·医疗健康](#16-arena_text_industry_medicine_and_healthcare) — 30 行，as_of=2026-11-06
17. [LMArena 文本·主榜·行业·软件与 IT 服务](#17-arena_text_industry_software_and_it_services) — 30 行，as_of=2026-11-06
18. [LMArena 文本·主榜·行业·写作/文学/语言](#18-arena_text_industry_writing_and_literature_and_language) — 30 行，as_of=2026-11-06
19. [LMArena 文本·主榜·指令遵循(Instruction Following)](#19-arena_text_instruction_following) — 30 行，as_of=2026-11-06
20. [LMArena 文本·主榜·日语(Japanese)](#20-arena_text_japanese) — 30 行，as_of=2026-11-06
21. [LMArena 文本·主榜·韩语(Korean)](#21-arena_text_korean) — 30 行，as_of=2026-11-06
22. [LMArena 文本·主榜·长查询(Longer Query)](#22-arena_text_longer_query) — 30 行，as_of=2026-11-06
23. [LMArena 文本·主榜·数学(Math)](#23-arena_text_math) — 30 行，as_of=2026-11-06
24. [LMArena 文本·主榜·多轮对话(Multi-Turn)](#24-arena_text_multi_turn) — 30 行，as_of=2026-11-06
25. [LMArena 文本·主榜·非英语(Non-English)](#25-arena_text_non_english) — 30 行，as_of=2026-11-06
26. [LMArena 文本·综合(Overall)](#26-arena_text_overall) — 30 行，as_of=2026-11-06
27. [LMArena 文本·主榜·波兰语(Polish)](#27-arena_text_polish) — 30 行，as_of=2026-11-06
28. [LMArena 文本·主榜·俄语(Russian)](#28-arena_text_russian) — 30 行，as_of=2026-11-06
29. [LMArena 文本·主榜·西班牙语(Spanish)](#29-arena_text_spanish) — 30 行，as_of=2026-11-06
30. [LMArena 文本·风格控制·中文(Chinese)](#30-arena_text_style_control_chinese) — 30 行，as_of=2026-11-06
31. [LMArena 文本·风格控制·编程(Coding)](#31-arena_text_style_control_coding) — 30 行，as_of=2026-11-06
32. [LMArena 文本·风格控制·创意写作(Creative Writing)](#32-arena_text_style_control_creative_writing) — 30 行，as_of=2026-11-06
33. [LMArena 文本·风格控制·英语(English)](#33-arena_text_style_control_english) — 30 行，as_of=2026-11-06
34. [LMArena 文本·风格控制·去并列(Exclude Ties)](#34-arena_text_style_control_exclude_ties) — 30 行，as_of=2026-11-06
35. [LMArena 文本·风格控制·专家级(Expert)](#35-arena_text_style_control_expert) — 30 行，as_of=2026-11-06
36. [LMArena 文本·风格控制·法语(French)](#36-arena_text_style_control_french) — 30 行，as_of=2026-11-06
37. [LMArena 文本·风格控制·德语(German)](#37-arena_text_style_control_german) — 30 行，as_of=2026-11-06
38. [LMArena 文本·风格控制·难题(Hard Prompts)](#38-arena_text_style_control_hard_prompts) — 30 行，as_of=2026-11-06
39. [LMArena 文本·风格控制·难题·英文(Hard Prompts English)](#39-arena_text_style_control_hard_prompts_english) — 30 行，as_of=2026-11-06
40. [LMArena 文本·风格控制·行业·商业/管理/金融运营](#40-arena_text_style_control_industry_business_and_management_and_financial_operations) — 30 行，as_of=2026-11-06
41. [LMArena 文本·风格控制·行业·娱乐/体育/传媒](#41-arena_text_style_control_industry_entertainment_and_sports_and_media) — 30 行，as_of=2026-11-06
42. [LMArena 文本·风格控制·行业·法律与政府](#42-arena_text_style_control_industry_legal_and_government) — 30 行，as_of=2026-11-06
43. [LMArena 文本·风格控制·行业·生命/物理/社会科学](#43-arena_text_style_control_industry_life_and_physical_and_social_science) — 30 行，as_of=2026-11-06
44. [LMArena 文本·风格控制·行业·数学](#44-arena_text_style_control_industry_mathematical) — 30 行，as_of=2026-11-06
45. [LMArena 文本·风格控制·行业·医疗健康](#45-arena_text_style_control_industry_medicine_and_healthcare) — 30 行，as_of=2026-11-06
46. [LMArena 文本·风格控制·行业·软件与 IT 服务](#46-arena_text_style_control_industry_software_and_it_services) — 30 行，as_of=2026-11-06
47. [LMArena 文本·风格控制·行业·写作/文学/语言](#47-arena_text_style_control_industry_writing_and_literature_and_language) — 30 行，as_of=2026-11-06
48. [LMArena 文本·风格控制·指令遵循(Instruction Following)](#48-arena_text_style_control_instruction_following) — 30 行，as_of=2026-11-06
49. [LMArena 文本·风格控制·日语(Japanese)](#49-arena_text_style_control_japanese) — 30 行，as_of=2026-11-06
50. [LMArena 文本·风格控制·韩语(Korean)](#50-arena_text_style_control_korean) — 30 行，as_of=2026-11-06
51. [LMArena 文本·风格控制·长查询(Longer Query)](#51-arena_text_style_control_longer_query) — 30 行，as_of=2026-11-06
52. [LMArena 文本·风格控制·数学(Math)](#52-arena_text_style_control_math) — 30 行，as_of=2026-11-06
53. [LMArena 文本·风格控制·多轮对话(Multi-Turn)](#53-arena_text_style_control_multi_turn) — 30 行，as_of=2026-11-06
54. [LMArena 文本·风格控制·非英语(Non-English)](#54-arena_text_style_control_non_english) — 30 行，as_of=2026-11-06
55. [LMArena 文本·风格控制·综合(Overall)](#55-arena_text_style_control_overall) — 30 行，as_of=2026-11-06
56. [LMArena 文本·风格控制·波兰语(Polish)](#56-arena_text_style_control_polish) — 30 行，as_of=2026-11-06
57. [LMArena 文本·风格控制·俄语(Russian)](#57-arena_text_style_control_russian) — 30 行，as_of=2026-11-06
58. [LMArena 文本·风格控制·西班牙语(Spanish)](#58-arena_text_style_control_spanish) — 30 行，as_of=2026-11-06
59. [LMArena 文本·事实性·中文(Chinese)](#59-arena_text_factuality_chinese) — 30 行，as_of=2026-11-06
60. [LMArena 文本·事实性·编程(Coding)](#60-arena_text_factuality_coding) — 30 行，as_of=2026-11-06
61. [LMArena 文本·事实性·创意写作(Creative Writing)](#61-arena_text_factuality_creative_writing) — 30 行，as_of=2026-11-06
62. [LMArena 文本·事实性·英语(English)](#62-arena_text_factuality_english) — 30 行，as_of=2026-11-06
63. [LMArena 文本·事实性·去并列(Exclude Ties)](#63-arena_text_factuality_exclude_ties) — 30 行，as_of=2026-11-06
64. [LMArena 文本·事实性·专家级(Expert)](#64-arena_text_factuality_expert) — 30 行，as_of=2026-11-06
65. [LMArena 文本·事实性·法语(French)](#65-arena_text_factuality_french) — 30 行，as_of=2026-11-06
66. [LMArena 文本·事实性·德语(German)](#66-arena_text_factuality_german) — 30 行，as_of=2026-11-06
67. [LMArena 文本·事实性·难题(Hard Prompts)](#67-arena_text_factuality_hard_prompts) — 30 行，as_of=2026-11-06
68. [LMArena 文本·事实性·难题·英文(Hard Prompts English)](#68-arena_text_factuality_hard_prompts_english) — 30 行，as_of=2026-11-06
69. [LMArena 文本·事实性·行业·商业/管理/金融运营](#69-arena_text_factuality_industry_business_and_management_and_financial_operations) — 30 行，as_of=2026-11-06
70. [LMArena 文本·事实性·行业·娱乐/体育/传媒](#70-arena_text_factuality_industry_entertainment_and_sports_and_media) — 30 行，as_of=2026-11-06
71. [LMArena 文本·事实性·行业·法律与政府](#71-arena_text_factuality_industry_legal_and_government) — 30 行，as_of=2026-11-06
72. [LMArena 文本·事实性·行业·生命/物理/社会科学](#72-arena_text_factuality_industry_life_and_physical_and_social_science) — 30 行，as_of=2026-11-06
73. [LMArena 文本·事实性·行业·数学](#73-arena_text_factuality_industry_mathematical) — 30 行，as_of=2026-11-06
74. [LMArena 文本·事实性·行业·医疗健康](#74-arena_text_factuality_industry_medicine_and_healthcare) — 30 行，as_of=2026-11-06
75. [LMArena 文本·事实性·行业·软件与 IT 服务](#75-arena_text_factuality_industry_software_and_it_services) — 30 行，as_of=2026-11-06
76. [LMArena 文本·事实性·行业·写作/文学/语言](#76-arena_text_factuality_industry_writing_and_literature_and_language) — 30 行，as_of=2026-11-06
77. [LMArena 文本·事实性·指令遵循(Instruction Following)](#77-arena_text_factuality_instruction_following) — 30 行，as_of=2026-11-06
78. [LMArena 文本·事实性·日语(Japanese)](#78-arena_text_factuality_japanese) — 30 行，as_of=2026-11-06
79. [LMArena 文本·事实性·韩语(Korean)](#79-arena_text_factuality_korean) — 30 行，as_of=2026-11-06
80. [LMArena 文本·事实性·长查询(Longer Query)](#80-arena_text_factuality_longer_query) — 30 行，as_of=2026-11-06
81. [LMArena 文本·事实性·数学(Math)](#81-arena_text_factuality_math) — 30 行，as_of=2026-11-06
82. [LMArena 文本·事实性·多轮对话(Multi-Turn)](#82-arena_text_factuality_multi_turn) — 30 行，as_of=2026-11-06
83. [LMArena 文本·事实性·非英语(Non-English)](#83-arena_text_factuality_non_english) — 30 行，as_of=2026-11-06
84. [LMArena 文本·事实性·综合(Overall)](#84-arena_text_factuality_overall) — 30 行，as_of=2026-11-06
85. [LMArena 文本·事实性·波兰语(Polish)](#85-arena_text_factuality_polish) — 30 行，as_of=2026-11-06
86. [LMArena 文本·事实性·俄语(Russian)](#86-arena_text_factuality_russian) — 30 行，as_of=2026-11-06
87. [LMArena 文本·事实性·西班牙语(Spanish)](#87-arena_text_factuality_spanish) — 30 行，as_of=2026-11-06
88. [LMArena 文档处理·综合(Overall)](#88-arena_document_overall) — 30 行，as_of=2026-11-06
89. [LMArena 文档·风格控制·综合(Overall)](#89-arena_document_style_control_overall) — 30 行，as_of=2026-11-06
90. [LMArena 搜索/联网·综合(Overall)](#90-arena_search_overall) — 30 行，as_of=2026-11-06
91. [LMArena 搜索·事实性·综合(Overall)](#91-arena_search_factuality_overall) — 30 行，as_of=2026-11-06
92. [LMArena 搜索·风格控制·综合(Overall)](#92-arena_search_style_control_overall) — 30 行，as_of=2026-11-06
93. [LMArena Agent 综合能力](#93-arena_agent) — 30 行，as_of=2026-11-04
94. [LMArena Agent·Shell/环境操作可靠性](#94-arena_agent_bash_reliability) — 30 行，as_of=2026-11-04
95. [LMArena Agent·任务结果明确性](#95-arena_agent_task_outcome_explicit) — 30 行，as_of=2026-11-04
96. [LMArena Agent·可操控性](#96-arena_agent_steerability) — 30 行，as_of=2026-11-04
97. [LMArena Agent·工具调用幻觉](#97-arena_agent_tool_hallucination) — 30 行，as_of=2026-11-04
98. [LMArena Agent·赞誉/抱怨表达](#98-arena_agent_praise_complaint) — 30 行，as_of=2026-11-04

## 1. LMArena 文本·主榜·中文(Chinese)

- category_id: `arena_text_chinese`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=chinese, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 395 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1618.8486861721397 | 453 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1602.5182601266515 | 1474 | Proprietary |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1582.689055481293 | 1594 | Proprietary |
| 4 | Claude Opus 5.5 (High) | anthropic | 1578.638011780891 | 1296 | Proprietary |
| 5 | Claude Opus 5 (Max) | anthropic | 1574.8653791857523 | 2916 | Proprietary |
| 6 | Claude Opus 5 (High) | anthropic | 1569.156173242048 | 6080 | Proprietary |
| 7 | Gemini 3.8 Flash (High) | google | 1551.975288844949 | 4911 | Proprietary |
| 8 | Claude Opus 4.6 (High) | anthropic | 1550.6923013428068 | 6004 | Proprietary |
| 9 | Gemini 3.7 Flash (High) | google | 1549.984099154054 | 2748 | Proprietary |
| 10 | Claude Opus 4.6 | anthropic | 1545.8882967656216 | 6240 | Proprietary |
| 11 | Claude Fable 5 (High) | anthropic | 1545.1640531612634 | 3458 | Proprietary |
| 12 | Muse Wonder (Max) | meta | 1541.6684747153317 | 911 | Proprietary |
| 13 | Qwen3.8-Max | alibaba | 1541.6119219987897 | 2729 | Proprietary |
| 14 | GPT-5.5 | openai | 1534.0575256313455 | 4447 | Proprietary |
| 15 | Claude Sonnet 5.5 (xHigh) | anthropic | 1533.8108832673379 | 1128 | Proprietary |
| 16 | Qwen3.5-Max-Preview | alibaba | 1533.0050031288329 | 1585 | Proprietary |
| 17 | GLM-5.3 (Max) | zai | 1532.6252405445327 | 2408 | MIT |
| 18 | MiMo-V2.6-Pro | xiaomi | 1531.943085794601 | 302 | MIT |
| 19 | Claude Opus 4.7 (High) | anthropic | 1531.4715151075432 | 4164 | Proprietary |
| 20 | Gemini 3.6 Flash (High) | google | 1531.3838782971784 | 2678 | Proprietary |
| 21 | Claude Opus 4.7 | anthropic | 1530.7023338178074 | 4123 | Proprietary |
| 22 | GLM-5.3-Flash | zai | 1528.9587115162547 | 3900 | MIT |
| 23 | Kimi K3 (Max) | moonshot | 1527.0104678275973 | 2990 | Kimi K3 license |
| 24 | Gemini 3.1 Pro Preview | google | 1526.9019422394415 | 9291 | Proprietary |
| 25 | Gemini 3.5 Flash (Medium) | google | 1525.9329505969183 | 3429 | Proprietary |
| 26 | GPT-5.5 (High) | openai | 1525.657497253544 | 4483 | Proprietary |
| 27 | Qwen3.7-Max-Preview | alibaba | 1525.6100863174106 | 321 | Proprietary |
| 28 | Gemini 3.5 Flash (High) | google | 1525.231173287326 | 3578 | Proprietary |
| 29 | Muse Spark 1.3 (Max) | meta | 1525.2308327192127 | 2004 | Proprietary |
| 30 | GPT-5.6 Sol (xHigh) | openai | 1524.50134172963 | 3522 | Proprietary |

## 2. LMArena 文本·主榜·编程(Coding)

- category_id: `arena_text_coding`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=coding, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 414 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1564.6661364905365 | 1129 | Proprietary |
| 2 | Claude Opus 5.5 (High) | anthropic | 1545.5423233021509 | 3360 | Proprietary |
| 3 | Gemini 4 Argon (High) | google | 1539.65454532086 | 4459 | Proprietary |
| 4 | Claude Opus 4.6 | anthropic | 1533.6520730984635 | 24960 | Proprietary |
| 5 | Claude Opus 5 (Max) | anthropic | 1532.6781354264217 | 9119 | Proprietary |
| 6 | Claude Opus 5 (High) | anthropic | 1532.0634551250225 | 19417 | Proprietary |
| 7 | Claude Opus 4.6 (High) | anthropic | 1530.9829244409082 | 22053 | Proprietary |
| 8 | MiMo-V2.6-Pro | xiaomi | 1530.8178523227398 | 1136 | MIT |
| 9 | Claude Fable 5.1 (Max) | anthropic | 1529.8837846852523 | 3948 | Proprietary |
| 10 | Muse Wonder (Max) | meta | 1520.9059481250822 | 2801 | Proprietary |
| 11 | Claude Opus 4.7 (High) | anthropic | 1518.7458099479309 | 18564 | Proprietary |
| 12 | Claude Fable 5 (High) | anthropic | 1518.713332755632 | 11974 | Proprietary |
| 13 | Claude Opus 4.7 | anthropic | 1515.0919159530858 | 18782 | Proprietary |
| 14 | GLM-5.3-Flash | zai | 1510.6692122134846 | 12782 | MIT |
| 15 | Gemini 3.8 Flash (High) | google | 1509.5782771337874 | 15469 | Proprietary |
| 16 | Muse Spark 1.2 (xHigh) | meta | 1508.208692663014 | 3732 | Proprietary |
| 17 | Muse Spark 1.3 (Max) | meta | 1507.9825709358702 | 6690 | Proprietary |
| 18 | Kimi K3 (Max) | moonshot | 1506.5460621747152 | 10238 | Kimi K3 license |
| 19 | Claude Sonnet 5.5 (xHigh) | anthropic | 1505.4727650436282 | 3190 | Proprietary |
| 20 | Claude Sonnet 4.6 | anthropic | 1503.6534718104288 | 19686 | Proprietary |
| 21 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1503.3886284226446 | 7778 | Proprietary |
| 22 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1502.9699762624284 | 3855 | MIT |
| 23 | Qwen3.8-Max | alibaba | 1502.2200127078233 | 9760 | Proprietary |
| 24 | Gemini 3.7 Flash (High) | google | 1500.6770551589257 | 9322 | Proprietary |
| 25 | MiMo-V2.5-Pro | xiaomi | 1500.5993587027913 | 20963 | MIT |
| 26 | Claude Opus 4.5 (20251101) | anthropic | 1498.5877170577255 | 17938 | Proprietary |
| 27 | GLM-5.3 (Max) | zai | 1498.2902024075183 | 7286 | MIT |
| 28 | Muse Spark 1.1 | meta | 1497.7498255916419 | 12872 | Proprietary |
| 29 | Qwen3.7-Max-Preview | alibaba | 1497.7416656454193 | 1156 | Proprietary |
| 30 | MiMo-V2.6-Flash | xiaomi | 1496.8279145983706 | 5095 | MIT |

## 3. LMArena 文本·主榜·创意写作(Creative Writing)

- category_id: `arena_text_creative_writing`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=creative_writing, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 417 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1535.9188775197888 | 4299 | Proprietary |
| 2 | Claude Opus 5.5 (High) | anthropic | 1531.9856630079153 | 3536 | Proprietary |
| 3 | Gemini 4 Carbon (High) | google | 1531.244409612171 | 1040 | Proprietary |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1514.329393007705 | 4541 | Proprietary |
| 5 | Claude Opus 4.6 (High) | anthropic | 1504.6609493460198 | 15863 | Proprietary |
| 6 | Claude Fable 5 (High) | anthropic | 1494.6016106273514 | 10085 | Proprietary |
| 7 | Claude Opus 5 (Max) | anthropic | 1494.2945492694942 | 8398 | Proprietary |
| 8 | Muse Wonder (Max) | meta | 1493.4212843277992 | 2556 | Proprietary |
| 9 | Gemini 3.8 Flash (High) | google | 1493.125790217949 | 13414 | Proprietary |
| 10 | Claude Opus 5 (High) | anthropic | 1486.7685656296856 | 16988 | Proprietary |
| 11 | Claude Opus 4.7 (High) | anthropic | 1485.838574291377 | 11748 | Proprietary |
| 12 | Gemini 3.7 Flash (High) | google | 1485.0160317434375 | 7641 | Proprietary |
| 13 | Claude Opus 4.6 | anthropic | 1483.0043262800132 | 16093 | Proprietary |
| 14 | Gemini 3.1 Pro Preview | google | 1482.6925409100425 | 25045 | Proprietary |
| 15 | Gemini 3 Pro | google | 1482.074212375717 | 6536 | Proprietary |
| 16 | Qwen3.8-Max | alibaba | 1480.461016130004 | 7292 | Proprietary |
| 17 | Claude Opus 4.7 | anthropic | 1480.076922294519 | 11972 | Proprietary |
| 18 | Gemini 3.5 Flash (Medium) | google | 1471.034200358999 | 9453 | Proprietary |
| 19 | Gemini 3.5 Flash (High) | google | 1468.2748833772798 | 9458 | Proprietary |
| 20 | Muse Spark 1.3 (Max) | meta | 1466.1437044009558 | 5677 | Proprietary |
| 21 | MiMo-V2.6-Pro | xiaomi | 1465.8253498075774 | 831 | MIT |
| 22 | Claude Sonnet 5.5 (xHigh) | anthropic | 1465.3261300454064 | 3081 | Proprietary |
| 23 | Gemini 3.6 Flash (High) | google | 1465.2314875340976 | 7548 | Proprietary |
| 24 | Qwen3.5-Max-Preview | alibaba | 1464.1498175828222 | 3310 | Proprietary |
| 25 | GLM-5.3 (Max) | zai | 1460.1174187786844 | 7019 | MIT |
| 26 | GLM-5.2 (Max) | zai | 1459.3350218192895 | 11087 | MIT |
| 27 | Muse Spark | meta | 1458.5196623223458 | 2030 | Proprietary |
| 28 | Gemini 3 Flash | google | 1456.3452167966675 | 4819 | Proprietary |
| 29 | Claude Opus 4.8 (High) | anthropic | 1455.2633355168107 | 12766 | Proprietary |
| 30 | GPT-5.5 (High) | openai | 1455.0550259209965 | 13100 | Proprietary |

## 4. LMArena 文本·主榜·英语(English)

- category_id: `arena_text_english`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1531.5920982020752 | 1575 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1529.3808860555475 | 7066 | Proprietary |
| 3 | Claude Opus 5.5 (High) | anthropic | 1521.323888791146 | 5556 | Proprietary |
| 4 | Claude Opus 4.6 (High) | anthropic | 1511.9787071849316 | 37341 | Proprietary |
| 5 | Muse Wonder (Max) | meta | 1509.054778100167 | 4361 | Proprietary |
| 6 | Claude Fable 5.1 (Max) | anthropic | 1508.61270175782 | 7856 | Proprietary |
| 7 | Claude Opus 5 (Max) | anthropic | 1506.9123758747626 | 14635 | Proprietary |
| 8 | Claude Opus 4.6 | anthropic | 1506.332504396528 | 40051 | Proprietary |
| 9 | Claude Opus 5 (High) | anthropic | 1502.4161165660921 | 30510 | Proprietary |
| 10 | MiMo-V2.6-Pro | xiaomi | 1502.2146357834852 | 1536 | MIT |
| 11 | Gemini 3.8 Flash (High) | google | 1500.5227516568125 | 23144 | Proprietary |
| 12 | Claude Fable 5 (High) | anthropic | 1498.3826509555154 | 19694 | Proprietary |
| 13 | Claude Opus 4.7 (High) | anthropic | 1496.130012506893 | 30128 | Proprietary |
| 14 | Muse Spark 1.3 (Max) | meta | 1493.0732675333177 | 9911 | Proprietary |
| 15 | Qwen3.8-Max | alibaba | 1492.4848648041063 | 13451 | Proprietary |
| 16 | Claude Opus 4.7 | anthropic | 1487.3599313419859 | 30471 | Proprietary |
| 17 | Gemini 3.7 Flash (High) | google | 1484.5091728015134 | 13593 | Proprietary |
| 18 | Muse Spark 1.2 (xHigh) | meta | 1484.2918524729098 | 5594 | Proprietary |
| 19 | GLM-5.3 (Max) | zai | 1483.2552529429238 | 12156 | MIT |
| 20 | Gemini 3.6 Flash (High) | google | 1481.101890637963 | 15169 | Proprietary |
| 21 | Gemini 3.5 Flash (High) | google | 1480.9717268114862 | 20589 | Proprietary |
| 22 | Muse Spark | meta | 1480.1543946916408 | 6669 | Proprietary |
| 23 | Kimi K3 (Max) | moonshot | 1479.8634703821 | 15247 | Kimi K3 license |
| 24 | Claude Sonnet 5.5 (xHigh) | anthropic | 1478.9255406578545 | 4982 | Proprietary |
| 25 | Gemini 3.1 Pro Preview | google | 1478.3135942815709 | 58579 | Proprietary |
| 26 | Gemini 3 Pro | google | 1477.8619482806555 | 16929 | Proprietary |
| 27 | ERNIE 5.1 | baidu | 1477.493338539769 | 17966 | Proprietary |
| 28 | Muse Spark 1.1 | meta | 1477.199678300501 | 18851 | Proprietary |
| 29 | MiMo-V2.5-Pro | xiaomi | 1476.6508569205391 | 32525 | MIT |
| 30 | GLM-5.3-Flash | zai | 1476.2462792123142 | 17987 | MIT |

## 5. LMArena 文本·主榜·去并列(Exclude Ties)

- category_id: `arena_text_exclude_ties`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=exclude_ties, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1565.8866385155354 | 3451 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1555.810058819166 | 13969 | Proprietary |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1533.7226977001544 | 14871 | Proprietary |
| 4 | Claude Opus 5.5 (High) | anthropic | 1532.8527997555861 | 11119 | Proprietary |
| 5 | Claude Opus 5 (Max) | anthropic | 1524.3756312734513 | 27734 | Proprietary |
| 6 | Muse Wonder (Max) | meta | 1521.9938301486595 | 8312 | Proprietary |
| 7 | Claude Opus 5 (High) | anthropic | 1519.0244557477433 | 57331 | Proprietary |
| 8 | Claude Opus 4.6 (High) | anthropic | 1517.018748368384 | 65230 | Proprietary |
| 9 | Gemini 3.8 Flash (High) | google | 1516.1829150322149 | 44646 | Proprietary |
| 10 | Claude Opus 4.6 | anthropic | 1511.7308650395605 | 68733 | Proprietary |
| 11 | Claude Fable 5 (High) | anthropic | 1504.2829947814234 | 35210 | Proprietary |
| 12 | Muse Spark 1.3 (Max) | meta | 1503.4336443187601 | 19040 | Proprietary |
| 13 | MiMo-V2.6-Pro | xiaomi | 1502.3272913690553 | 3071 | MIT |
| 14 | Claude Opus 4.7 (High) | anthropic | 1501.6220808129451 | 49546 | Proprietary |
| 15 | Gemini 3.7 Flash (High) | google | 1499.7500431857463 | 25776 | Proprietary |
| 16 | Qwen3.8-Max | alibaba | 1495.1006878600647 | 26692 | Proprietary |
| 17 | Muse Spark 1.2 (xHigh) | meta | 1492.8481632402506 | 10766 | Proprietary |
| 18 | Claude Opus 4.7 | anthropic | 1492.2579831504938 | 50587 | Proprietary |
| 19 | Gemini 3 Pro | google | 1491.2037149469106 | 30170 | Proprietary |
| 20 | Gemini 3.5 Flash (High) | google | 1491.0925682684415 | 36681 | Proprietary |
| 21 | Gemini 3.1 Pro Preview | google | 1489.503371234966 | 101068 | Proprietary |
| 22 | Gemini 3.6 Flash (High) | google | 1487.605787125323 | 26976 | Proprietary |
| 23 | Gemini 3.5 Flash (Medium) | google | 1486.3597817458115 | 35593 | Proprietary |
| 24 | Muse Spark 1.1 | meta | 1485.9258717929767 | 34794 | Proprietary |
| 25 | Kimi K3 (Max) | moonshot | 1482.8662273030318 | 30213 | Kimi K3 license |
| 26 | GLM-5.3 (Max) | zai | 1482.2167383537756 | 22872 | MIT |
| 27 | Qwen3.7-Max-Preview | alibaba | 1479.6417105601818 | 3014 | Proprietary |
| 28 | Muse Spark | meta | 1479.4111018929138 | 10699 | Proprietary |
| 29 | Qwen3.5-Max-Preview | alibaba | 1478.6476286855461 | 16511 | Proprietary |
| 30 | GLM-5.3-Flash | zai | 1478.1672193588254 | 36919 | MIT |

## 6. LMArena 文本·主榜·专家级(Expert)

- category_id: `arena_text_expert`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=expert, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 369 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1586.6991668025316 | 439 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1553.6434359878303 | 1929 | Proprietary |
| 3 | Claude Opus 5 (High) | anthropic | 1553.1392177427988 | 8333 | Proprietary |
| 4 | Claude Opus 5 (Max) | anthropic | 1552.843565736851 | 3859 | Proprietary |
| 5 | Claude Opus 5.5 (High) | anthropic | 1550.6931482558775 | 1518 | Proprietary |
| 6 | Claude Fable 5.1 (Max) | anthropic | 1544.5871923110954 | 1748 | Proprietary |
| 7 | Claude Opus 4.6 (High) | anthropic | 1543.2793359307047 | 7784 | Proprietary |
| 8 | MiMo-V2.6-Pro | xiaomi | 1541.2380394647048 | 468 | MIT |
| 9 | Claude Opus 4.6 | anthropic | 1537.4712853807318 | 9283 | Proprietary |
| 10 | Claude Fable 5 (High) | anthropic | 1535.2540650914416 | 5140 | Proprietary |
| 11 | Gemini 3.8 Flash (High) | google | 1526.8270261063362 | 6832 | Proprietary |
| 12 | Claude Opus 4.7 | anthropic | 1520.3078111634436 | 7069 | Proprietary |
| 13 | Claude Opus 4.7 (High) | anthropic | 1519.4514298918511 | 6893 | Proprietary |
| 14 | GLM-5.3 (Max) | zai | 1518.8488218269636 | 2956 | MIT |
| 15 | Muse Wonder (Max) | meta | 1517.9342039453022 | 1174 | Proprietary |
| 16 | Kimi K3 (Max) | moonshot | 1517.6684398689881 | 3694 | Kimi K3 license |
| 17 | GPT-5.6 Sol (xHigh) | openai | 1516.003795123429 | 5003 | Proprietary |
| 18 | Gemini 3.7 Flash (High) | google | 1514.5778574526116 | 3909 | Proprietary |
| 19 | Muse Spark 1.3 (Max) | meta | 1511.8376099920902 | 2743 | Proprietary |
| 20 | Claude Sonnet 5.5 (xHigh) | anthropic | 1511.7864562813515 | 1337 | Proprietary |
| 21 | GLM-5.3-Flash | zai | 1511.1799458787896 | 5069 | MIT |
| 22 | GPT-5.5 (High) | openai | 1507.374715122197 | 7375 | Proprietary |
| 23 | GPT-5.4 (High) | openai | 1506.0613784310171 | 6354 | Proprietary |
| 24 | Qwen3.8-Max | alibaba | 1505.9266702933937 | 3861 | Proprietary |
| 25 | amazon-nova-experimental-chat (26-02-10) | amazon | 1505.4896155788629 | 305 | Proprietary |
| 26 | GPT-5.5 | openai | 1503.3965341274038 | 7668 | Proprietary |
| 27 | Claude Opus 4.8 (High) | anthropic | 1502.4826950733905 | 7054 | Proprietary |
| 28 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1501.3163731942936 | 1518 | MIT |
| 29 | MiMo-V2.5-Pro | xiaomi | 1501.2189948537302 | 7650 | MIT |
| 30 | MiMo-V2.6-Flash | xiaomi | 1500.2242654975348 | 2047 | MIT |

## 7. LMArena 文本·主榜·法语(French)

- category_id: `arena_text_french`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=french, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 301 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1555.7006469024996 | 720 | Proprietary |
| 2 | Claude Opus 5 (High) | anthropic | 1519.4569518707717 | 2419 | Proprietary |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1515.6311107775318 | 701 | Proprietary |
| 4 | Claude Opus 4.6 (High) | anthropic | 1512.049449199812 | 2812 | Proprietary |
| 5 | Claude Fable 5 (High) | anthropic | 1507.4591734262763 | 1614 | Proprietary |
| 6 | Muse Spark 1.3 (Max) | meta | 1506.923786900411 | 862 | Proprietary |
| 7 | Gemini 3.6 Flash (High) | google | 1502.8989748884285 | 1159 | Proprietary |
| 8 | Claude Opus 4.7 (High) | anthropic | 1502.7359902471794 | 2299 | Proprietary |
| 9 | Claude Opus 5.5 (High) | anthropic | 1500.8201644364233 | 516 | Proprietary |
| 10 | Qwen3.8-Max | alibaba | 1500.2973521152826 | 1297 | Proprietary |
| 11 | GLM-5.3 (Max) | zai | 1499.268729041187 | 1071 | MIT |
| 12 | Claude Opus 5 (Max) | anthropic | 1499.0408651323125 | 1190 | Proprietary |
| 13 | Claude Opus 4.6 | anthropic | 1498.998753304186 | 3015 | Proprietary |
| 14 | Muse Spark 1.2 (xHigh) | meta | 1498.6138455382606 | 510 | Proprietary |
| 15 | Claude Opus 4.7 | anthropic | 1497.3626710094038 | 2378 | Proprietary |
| 16 | Muse Spark | meta | 1495.520108609144 | 479 | Proprietary |
| 17 | Muse Wonder (Max) | meta | 1495.294610419674 | 443 | Proprietary |
| 18 | Gemini 3.8 Flash (High) | google | 1493.6135118023274 | 2049 | Proprietary |
| 19 | GPT-5.4 (High) | openai | 1493.5426852945084 | 2396 | Proprietary |
| 20 | Gemini 3 Pro | google | 1493.197816761759 | 967 | Proprietary |
| 21 | Gemini 3.7 Flash (High) | google | 1492.6612207873366 | 1095 | Proprietary |
| 22 | Muse Spark 1.1 | meta | 1490.9681352784432 | 1620 | Proprietary |
| 23 | Claude Sonnet 5.5 (xHigh) | anthropic | 1490.3191239515752 | 503 | Proprietary |
| 24 | Gemini 3.5 Flash (High) | google | 1490.2764774320792 | 1548 | Proprietary |
| 25 | GLM-5.3-Flash | zai | 1489.2141644873982 | 1838 | MIT |
| 26 | Gemini 3.1 Pro Preview | google | 1487.7176903723962 | 4475 | Proprietary |
| 27 | ERNIE 5.1 | baidu | 1486.6548914690761 | 1506 | Proprietary |
| 28 | MiMo-V2.5-Pro | xiaomi | 1486.1835700058205 | 2890 | MIT |
| 29 | GPT-5.5 | openai | 1484.9534931168478 | 2515 | Proprietary |
| 30 | Qwen3.5-Max-Preview | alibaba | 1484.389571692872 | 749 | Proprietary |

## 8. LMArena 文本·主榜·德语(German)

- category_id: `arena_text_german`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=german, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 320 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1562.2349221033764 | 266 | Proprietary |
| 2 | Claude Opus 5 (Max) | anthropic | 1521.7168039274907 | 640 | Proprietary |
| 3 | Gemini 3.7 Flash (High) | google | 1517.5157611478053 | 518 | Proprietary |
| 4 | Gemini 3 Pro | google | 1515.637802308871 | 812 | Proprietary |
| 5 | Claude Opus 5.5 (High) | anthropic | 1504.8657031986738 | 213 | Proprietary |
| 6 | Muse Spark 1.3 (Max) | meta | 1504.4909706392043 | 375 | Proprietary |
| 7 | Gemini 3.8 Flash (High) | google | 1503.7754661488596 | 909 | Proprietary |
| 8 | Claude Opus 4.6 (High) | anthropic | 1502.549932471534 | 1361 | Proprietary |
| 9 | Claude Fable 5.1 (Max) | anthropic | 1502.289662509138 | 355 | Proprietary |
| 10 | Claude Opus 5 (High) | anthropic | 1501.5185906746406 | 1194 | Proprietary |
| 11 | Muse Spark | meta | 1498.1834821536133 | 236 | Proprietary |
| 12 | GLM-5.3 (Max) | zai | 1497.532245179165 | 464 | MIT |
| 13 | Gemini 3 Flash | google | 1497.1640635054591 | 573 | Proprietary |
| 14 | Claude Opus 4.7 (High) | anthropic | 1496.345432850393 | 1025 | Proprietary |
| 15 | Gemini 3.5 Flash (Medium) | google | 1493.4019193555594 | 761 | Proprietary |
| 16 | Gemini 3.5 Flash (High) | google | 1491.298494084903 | 773 | Proprietary |
| 17 | Gemini 3.1 Pro Preview | google | 1490.9380067532984 | 2238 | Proprietary |
| 18 | Claude Opus 4.6 | anthropic | 1489.4931128198766 | 1420 | Proprietary |
| 19 | Qwen3.5-Max-Preview | alibaba | 1487.5406520554084 | 383 | Proprietary |
| 20 | Gemini 2.5 Pro | google | 1487.0270934600362 | 2652 | Proprietary |
| 21 | Claude Opus 4.7 | anthropic | 1485.8235346399854 | 1046 | Proprietary |
| 22 | Kimi K3 (Max) | moonshot | 1483.8778186545167 | 781 | Kimi K3 license |
| 23 | Claude Fable 5 (High) | anthropic | 1483.2139897563052 | 727 | Proprietary |
| 24 | Muse Spark 1.2 (xHigh) | meta | 1481.9894796093708 | 216 | Proprietary |
| 25 | GPT-5.5 | openai | 1481.4706761957384 | 1115 | Proprietary |
| 26 | Gemini 3.6 Flash (High) | google | 1480.4023554360845 | 593 | Proprietary |
| 27 | GPT-5.6 Sol (xHigh) | openai | 1474.8136523284063 | 713 | Proprietary |
| 28 | Qwen3.8-Max | alibaba | 1473.997259488569 | 548 | Proprietary |
| 29 | GPT-5.4 (High) | openai | 1472.0730151249688 | 1093 | Proprietary |
| 30 | NVIDIA-Nemotron-3-Ultra-550B-A55B (NVFP4) | nvidia | 1472.0075683018056 | 212 | OpenMDW-1.1 |

## 9. LMArena 文本·主榜·难题(Hard Prompts)

- category_id: `arena_text_hard_prompts`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=hard_prompts, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1551.6825625297865 | 2815 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1543.1478069182886 | 11788 | Proprietary |
| 3 | Claude Opus 5.5 (High) | anthropic | 1531.8873073826144 | 9364 | Proprietary |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1527.741793657874 | 11643 | Proprietary |
| 5 | Claude Opus 5 (Max) | anthropic | 1525.574431950166 | 23643 | Proprietary |
| 6 | Claude Opus 4.6 (High) | anthropic | 1524.675728428026 | 54422 | Proprietary |
| 7 | Claude Opus 5 (High) | anthropic | 1522.7495672735777 | 49337 | Proprietary |
| 8 | Claude Opus 4.6 | anthropic | 1521.9596307154998 | 58681 | Proprietary |
| 9 | Muse Wonder (Max) | meta | 1516.1681731411518 | 7153 | Proprietary |
| 10 | Gemini 3.8 Flash (High) | google | 1510.8965966006194 | 38719 | Proprietary |
| 11 | MiMo-V2.6-Pro | xiaomi | 1509.292404468877 | 2706 | MIT |
| 12 | Claude Fable 5 (High) | anthropic | 1507.8811137244898 | 30305 | Proprietary |
| 13 | Claude Opus 4.7 (High) | anthropic | 1505.6613239327098 | 43596 | Proprietary |
| 14 | Muse Spark 1.3 (Max) | meta | 1501.841421058632 | 16740 | Proprietary |
| 15 | Claude Opus 4.7 | anthropic | 1499.7767228560474 | 44314 | Proprietary |
| 16 | Gemini 3.7 Flash (High) | google | 1497.5183242245375 | 22428 | Proprietary |
| 17 | Qwen3.8-Max | alibaba | 1497.4901618190497 | 23653 | Proprietary |
| 18 | Kimi K3 (Max) | moonshot | 1494.7969633349244 | 26119 | Kimi K3 license |
| 19 | Muse Spark 1.2 (xHigh) | meta | 1493.8729462023884 | 9229 | Proprietary |
| 20 | GLM-5.3 (Max) | zai | 1492.3368941700546 | 19359 | MIT |
| 21 | GLM-5.3-Flash | zai | 1491.673235854052 | 31982 | MIT |
| 22 | GPT-5.5 (High) | openai | 1488.8793741081931 | 45435 | Proprietary |
| 23 | Gemini 3.5 Flash (High) | google | 1488.381045614704 | 32412 | Proprietary |
| 24 | Claude Sonnet 5.5 (xHigh) | anthropic | 1488.3687179967237 | 8410 | Proprietary |
| 25 | GPT-5.5 | openai | 1485.7640363177393 | 47178 | Proprietary |
| 26 | Muse Spark 1.1 | meta | 1485.7439580535602 | 30864 | Proprietary |
| 27 | Gemini 3.6 Flash (High) | google | 1485.4744972273006 | 24168 | Proprietary |
| 28 | MiMo-V2.5-Pro | xiaomi | 1485.4430993216956 | 50885 | MIT |
| 29 | Gemini 3.5 Flash (Medium) | google | 1485.2276801512035 | 31556 | Proprietary |
| 30 | GPT-5.4 (High) | openai | 1485.0544107994979 | 42065 | Proprietary |

## 10. LMArena 文本·主榜·难题·英文(Hard Prompts English)

- category_id: `arena_text_hard_prompts_english`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=hard_prompts_english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 417 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1545.5744532415335 | 1040 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1539.6634201933769 | 4579 | Proprietary |
| 3 | Claude Opus 5.5 (High) | anthropic | 1538.172092853886 | 3562 | Proprietary |
| 4 | Claude Opus 4.6 (High) | anthropic | 1530.8476887465827 | 24272 | Proprietary |
| 5 | Claude Opus 4.6 | anthropic | 1527.9538538327959 | 26548 | Proprietary |
| 6 | Claude Fable 5.1 (Max) | anthropic | 1523.4236542867318 | 4652 | Proprietary |
| 7 | Claude Opus 5 (Max) | anthropic | 1522.4421476043274 | 9434 | Proprietary |
| 8 | Claude Opus 5 (High) | anthropic | 1518.274157471211 | 19830 | Proprietary |
| 9 | Muse Wonder (Max) | meta | 1517.7334453793003 | 2841 | Proprietary |
| 10 | MiMo-V2.6-Pro | xiaomi | 1515.520029916952 | 964 | MIT |
| 11 | Claude Fable 5 (High) | anthropic | 1509.948599040199 | 12901 | Proprietary |
| 12 | Claude Opus 4.7 (High) | anthropic | 1507.7937123708296 | 20822 | Proprietary |
| 13 | Gemini 3.8 Flash (High) | google | 1507.2370362065092 | 15093 | Proprietary |
| 14 | Qwen3.8-Max | alibaba | 1503.4090727720084 | 8942 | Proprietary |
| 15 | Claude Opus 4.7 | anthropic | 1500.9865381876732 | 21129 | Proprietary |
| 16 | Muse Spark 1.3 (Max) | meta | 1499.5568868119074 | 6451 | Proprietary |
| 17 | GLM-5.3 (Max) | zai | 1498.3293158911727 | 7693 | MIT |
| 18 | Kimi K3 (Max) | moonshot | 1494.9647202886865 | 9847 | Kimi K3 license |
| 19 | Claude Sonnet 5.5 (xHigh) | anthropic | 1494.5965332999585 | 3213 | Proprietary |
| 20 | MiMo-V2.5-Pro | xiaomi | 1493.7827388397402 | 21911 | MIT |
| 21 | Claude Sonnet 4.6 | anthropic | 1493.3849562814858 | 21341 | Proprietary |
| 22 | Muse Spark 1.2 (xHigh) | meta | 1492.6510166136204 | 3635 | Proprietary |
| 23 | MiMo-V2.6-Flash | xiaomi | 1491.7776122650937 | 4879 | MIT |
| 24 | GLM-5.3-Flash | zai | 1490.8484666274264 | 11736 | MIT |
| 25 | Gemini 3.7 Flash (High) | google | 1488.7558312806723 | 8948 | Proprietary |
| 26 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1487.809240573356 | 3381 | MIT |
| 27 | Claude Opus 4.8 (High) | anthropic | 1487.110045892615 | 18810 | Proprietary |
| 28 | ERNIE 5.1 | baidu | 1484.7462712237996 | 12411 | Proprietary |
| 29 | Gemini 3.6 Flash (High) | google | 1483.8839082357745 | 10160 | Proprietary |
| 30 | Gemini 3.5 Flash (High) | google | 1482.9847953724777 | 13818 | Proprietary |

## 11. LMArena 文本·主榜·行业·商业/管理/金融运营

- category_id: `arena_text_industry_business_and_management_and_financial_operations`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=industry_business_and_management_and_financial_operations, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 412 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1521.6540607306245 | 751 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1521.013698327323 | 3103 | Proprietary |
| 3 | Claude Opus 5 (Max) | anthropic | 1498.3849092271878 | 6793 | Proprietary |
| 4 | Claude Opus 4.6 (High) | anthropic | 1497.0286401365113 | 16699 | Proprietary |
| 5 | Claude Opus 5 (High) | anthropic | 1496.751702328439 | 14115 | Proprietary |
| 6 | Claude Opus 5.5 (High) | anthropic | 1495.9548743929818 | 2624 | Proprietary |
| 7 | Claude Opus 4.6 | anthropic | 1495.732793880285 | 17749 | Proprietary |
| 8 | Muse Wonder (Max) | meta | 1495.012858399368 | 1926 | Proprietary |
| 9 | Claude Fable 5.1 (Max) | anthropic | 1494.208709881266 | 3547 | Proprietary |
| 10 | Claude Opus 4.7 (High) | anthropic | 1490.2893168405867 | 13010 | Proprietary |
| 11 | Gemini 3.8 Flash (High) | google | 1485.4807994126058 | 10678 | Proprietary |
| 12 | Muse Spark 1.3 (Max) | meta | 1484.3578362351539 | 4627 | Proprietary |
| 13 | Muse Spark 1.2 (xHigh) | meta | 1484.1052498969689 | 2563 | Proprietary |
| 14 | Claude Fable 5 (High) | anthropic | 1480.1118992291294 | 9169 | Proprietary |
| 15 | Gemini 3.7 Flash (High) | google | 1480.1049475958707 | 6183 | Proprietary |
| 16 | Qwen3.8-Max | alibaba | 1478.5234451196166 | 6579 | Proprietary |
| 17 | GPT-5.5 (High) | openai | 1478.253175439538 | 13688 | Proprietary |
| 18 | Claude Opus 4.7 | anthropic | 1477.765705473559 | 13217 | Proprietary |
| 19 | GPT-5.4 (High) | openai | 1474.8325559179207 | 13070 | Proprietary |
| 20 | ERNIE 5.1 | baidu | 1473.693413221024 | 7798 | Proprietary |
| 21 | GPT-5.5 | openai | 1472.7553244049984 | 14065 | Proprietary |
| 22 | Muse Spark 1.1 | meta | 1469.1297659234026 | 8885 | Proprietary |
| 23 | Kimi K3 (Max) | moonshot | 1468.7110463561132 | 7588 | Kimi K3 license |
| 24 | Gemini 3.5 Flash (High) | google | 1466.7921661574685 | 9386 | Proprietary |
| 25 | MiMo-V2.6-Pro | xiaomi | 1466.6087566539684 | 746 | MIT |
| 26 | MiMo-V2.5-Pro | xiaomi | 1466.3913202411545 | 14980 | MIT |
| 27 | Gemini 3.6 Flash (High) | google | 1465.184336947504 | 6842 | Proprietary |
| 28 | Claude Sonnet 4.6 | anthropic | 1463.4183488588458 | 14044 | Proprietary |
| 29 | Qwen3.5-Max-Preview | alibaba | 1462.6907139917612 | 4504 | Proprietary |
| 30 | GLM-5.3-Flash | zai | 1462.1156123722378 | 9035 | MIT |

## 12. LMArena 文本·主榜·行业·娱乐/体育/传媒

- category_id: `arena_text_industry_entertainment_and_sports_and_media`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=industry_entertainment_and_sports_and_media, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 417 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1526.8905256669607 | 1236 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1525.0822700303527 | 4987 | Proprietary |
| 3 | Claude Opus 5.5 (High) | anthropic | 1508.601042546994 | 4060 | Proprietary |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1499.4753352900555 | 5108 | Proprietary |
| 5 | Claude Opus 4.6 (High) | anthropic | 1492.3120012799843 | 19482 | Proprietary |
| 6 | Muse Wonder (Max) | meta | 1486.814534716844 | 3002 | Proprietary |
| 7 | Gemini 3.8 Flash (High) | google | 1484.1259691536727 | 16031 | Proprietary |
| 8 | Claude Fable 5 (High) | anthropic | 1482.8666534446472 | 12245 | Proprietary |
| 9 | Claude Opus 5 (Max) | anthropic | 1480.6232511046749 | 9872 | Proprietary |
| 10 | Claude Opus 4.6 | anthropic | 1478.0501435040069 | 20374 | Proprietary |
| 11 | Claude Opus 5 (High) | anthropic | 1477.0174295909897 | 20247 | Proprietary |
| 12 | Claude Opus 4.7 (High) | anthropic | 1473.7379931007345 | 15096 | Proprietary |
| 13 | Gemini 3.7 Flash (High) | google | 1473.517634417896 | 9203 | Proprietary |
| 14 | Qwen3.8-Max | alibaba | 1468.713422586189 | 9105 | Proprietary |
| 15 | Claude Opus 4.7 | anthropic | 1466.6458255722405 | 15507 | Proprietary |
| 16 | Gemini 3.1 Pro Preview | google | 1465.1993033108474 | 31357 | Proprietary |
| 17 | Gemini 3 Pro | google | 1464.476606266065 | 7897 | Proprietary |
| 18 | Muse Spark 1.3 (Max) | meta | 1461.2516701427908 | 6698 | Proprietary |
| 19 | MiMo-V2.6-Pro | xiaomi | 1459.7316434973416 | 978 | MIT |
| 20 | Gemini 3.5 Flash (Medium) | google | 1459.3446348453706 | 12079 | Proprietary |
| 21 | Gemini 3.5 Flash (High) | google | 1459.0267189701692 | 11896 | Proprietary |
| 22 | Qwen3.5-Max-Preview | alibaba | 1455.970867708723 | 4267 | Proprietary |
| 23 | Gemini 3.6 Flash (High) | google | 1455.614343544012 | 9301 | Proprietary |
| 24 | Claude Sonnet 5.5 (xHigh) | anthropic | 1453.5294317796445 | 3546 | Proprietary |
| 25 | Kimi K3 (Max) | moonshot | 1449.5721764453576 | 10170 | Kimi K3 license |
| 26 | GPT-5.6 Sol (xHigh) | openai | 1448.9338618930424 | 11573 | Proprietary |
| 27 | GPT-5.5 (High) | openai | 1448.6876175587395 | 16677 | Proprietary |
| 28 | Muse Spark | meta | 1448.5929762297196 | 2632 | Proprietary |
| 29 | Gemini 3 Flash | google | 1448.4747475576073 | 5712 | Proprietary |
| 30 | GLM-5.3 (Max) | zai | 1448.4599371853733 | 8169 | MIT |

## 13. LMArena 文本·主榜·行业·法律与政府

- category_id: `arena_text_industry_legal_and_government`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=industry_legal_and_government, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 392 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1546.481686711021 | 297 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1540.4228043522678 | 1481 | Proprietary |
| 3 | Claude Opus 5 (Max) | anthropic | 1526.593685183579 | 3139 | Proprietary |
| 4 | Claude Opus 5 (High) | anthropic | 1520.990366227578 | 6407 | Proprietary |
| 5 | Claude Opus 5.5 (High) | anthropic | 1519.4636301299754 | 1205 | Proprietary |
| 6 | Muse Wonder (Max) | meta | 1515.2292789629257 | 926 | Proprietary |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1514.9708973010847 | 1617 | Proprietary |
| 8 | Claude Opus 4.6 (High) | anthropic | 1511.4172235474148 | 6980 | Proprietary |
| 9 | Claude Opus 4.6 | anthropic | 1508.600790534545 | 7210 | Proprietary |
| 10 | Muse Spark 1.2 (xHigh) | meta | 1504.644117813061 | 1115 | Proprietary |
| 11 | Claude Opus 4.7 (High) | anthropic | 1504.5267187454813 | 5243 | Proprietary |
| 12 | Gemini 3.8 Flash (High) | google | 1503.3379961457647 | 5057 | Proprietary |
| 13 | Kimi K3 (Max) | moonshot | 1499.5394027469263 | 3163 | Kimi K3 license |
| 14 | Claude Fable 5 (High) | anthropic | 1499.0523933922834 | 3888 | Proprietary |
| 15 | Muse Spark 1.3 (Max) | meta | 1498.6750590451154 | 2129 | Proprietary |
| 16 | Gemini 3.7 Flash (High) | google | 1496.2240319884359 | 2859 | Proprietary |
| 17 | Qwen3.8-Max | alibaba | 1494.8378014581654 | 2659 | Proprietary |
| 18 | GPT-5.5 (High) | openai | 1491.7815709244137 | 5612 | Proprietary |
| 19 | Gemini 3 Pro | google | 1491.3894463412198 | 3029 | Proprietary |
| 20 | GLM-5.2 (Max) | zai | 1488.9146315844318 | 4459 | MIT |
| 21 | MiMo-V2.6-Pro | xiaomi | 1488.6590969501028 | 348 | MIT |
| 22 | Claude Opus 4.7 | anthropic | 1488.313096680123 | 5430 | Proprietary |
| 23 | Gemini 3.5 Flash (Medium) | google | 1486.867019251032 | 3856 | Proprietary |
| 24 | Gemini 3.5 Flash (High) | google | 1486.717170605535 | 4074 | Proprietary |
| 25 | Gemini 3.1 Pro Preview | google | 1485.9384182433678 | 11049 | Proprietary |
| 26 | GPT-5.4 (High) | openai | 1485.779005407535 | 5233 | Proprietary |
| 27 | Muse Spark | meta | 1484.6483741689913 | 1020 | Proprietary |
| 28 | Qwen3.5-Max-Preview | alibaba | 1483.809520598966 | 1741 | Proprietary |
| 29 | GPT-5.5 | openai | 1481.9299062782927 | 5918 | Proprietary |
| 30 | Muse Spark 1.1 | meta | 1480.7527372231732 | 4004 | Proprietary |

## 14. LMArena 文本·主榜·行业·生命/物理/社会科学

- category_id: `arena_text_industry_life_and_physical_and_social_science`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=industry_life_and_physical_and_social_science, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 417 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1545.495186204528 | 2996 | Proprietary |
| 2 | Gemini 4 Carbon (High) | google | 1536.3990739947521 | 667 | Proprietary |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1534.731328484263 | 3299 | Proprietary |
| 4 | Claude Opus 5 (Max) | anthropic | 1533.1431687049328 | 6142 | Proprietary |
| 5 | Gemini 3.8 Flash (High) | google | 1523.4101907127947 | 9845 | Proprietary |
| 6 | Claude Opus 5.5 (High) | anthropic | 1522.585876094192 | 2470 | Proprietary |
| 7 | Claude Opus 5 (High) | anthropic | 1520.345268370981 | 12930 | Proprietary |
| 8 | Claude Opus 4.6 (High) | anthropic | 1518.4845248116064 | 14204 | Proprietary |
| 9 | Qwen3.8-Max | alibaba | 1512.7243047478594 | 5559 | Proprietary |
| 10 | Muse Wonder (Max) | meta | 1511.9329969038556 | 1831 | Proprietary |
| 11 | Claude Opus 4.6 | anthropic | 1511.031236922162 | 15009 | Proprietary |
| 12 | Gemini 3.7 Flash (High) | google | 1509.9593503953342 | 5749 | Proprietary |
| 13 | Muse Spark 1.3 (Max) | meta | 1508.1162622244815 | 4148 | Proprietary |
| 14 | Claude Opus 4.7 (High) | anthropic | 1508.0261946011367 | 11032 | Proprietary |
| 15 | Claude Fable 5 (High) | anthropic | 1506.7757977961787 | 7563 | Proprietary |
| 16 | MiMo-V2.6-Pro | xiaomi | 1506.4433646291632 | 613 | MIT |
| 17 | Kimi K3 (Max) | moonshot | 1506.3804905803602 | 6337 | Kimi K3 license |
| 18 | GLM-5.3 (Max) | zai | 1498.8738697274719 | 5156 | MIT |
| 19 | Claude Opus 4.7 | anthropic | 1497.3012178227905 | 11180 | Proprietary |
| 20 | Qwen3.5-Max-Preview | alibaba | 1497.2508447900595 | 3727 | Proprietary |
| 21 | Muse Spark 1.2 (xHigh) | meta | 1496.9652833627756 | 2253 | Proprietary |
| 22 | Gemini 3.1 Pro Preview | google | 1496.2042979735165 | 22350 | Proprietary |
| 23 | Gemini 3.5 Flash (Medium) | google | 1495.6042449328613 | 7807 | Proprietary |
| 24 | Gemini 3.5 Flash (High) | google | 1493.505321443509 | 8032 | Proprietary |
| 25 | Gemini 3.6 Flash (High) | google | 1489.5491648168545 | 5835 | Proprietary |
| 26 | GLM-5.2 (Max) | zai | 1488.406834543934 | 9195 | MIT |
| 27 | GLM-5.3-Flash | zai | 1486.2715187193223 | 8132 | MIT |
| 28 | GPT-5.5 (High) | openai | 1485.655797641281 | 11596 | Proprietary |
| 29 | Gemini 3 Pro | google | 1485.1466112973462 | 6955 | Proprietary |
| 30 | GPT-5.5 | openai | 1484.9064184112126 | 11783 | Proprietary |

## 15. LMArena 文本·主榜·行业·数学

- category_id: `arena_text_industry_mathematical`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=industry_mathematical, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 402 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1553.0972940543822 | 1122 | Proprietary |
| 2 | Claude Opus 5 (High) | anthropic | 1543.7693017147126 | 4288 | Proprietary |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1541.314694140506 | 1098 | Proprietary |
| 4 | Claude Opus 5 (Max) | anthropic | 1540.9654981866313 | 2065 | Proprietary |
| 5 | Gemini 4 Carbon (High) | google | 1536.1641253210119 | 241 | Proprietary |
| 6 | Claude Opus 5.5 (High) | anthropic | 1535.5270281425574 | 836 | Proprietary |
| 7 | Claude Opus 4.6 (High) | anthropic | 1524.9716198381823 | 4449 | Proprietary |
| 8 | Gemini 3.8 Flash (High) | google | 1518.9796419929844 | 3518 | Proprietary |
| 9 | Claude Fable 5 (High) | anthropic | 1517.1939105666427 | 2702 | Proprietary |
| 10 | Claude Opus 4.6 | anthropic | 1516.1826168098298 | 5094 | Proprietary |
| 11 | MiMo-V2.6-Pro | xiaomi | 1515.6303335674536 | 232 | MIT |
| 12 | Claude Opus 4.7 (High) | anthropic | 1508.9596313467007 | 3653 | Proprietary |
| 13 | Kimi K3 (Max) | moonshot | 1507.429181853306 | 2144 | Kimi K3 license |
| 14 | Claude Sonnet 5.5 (xHigh) | anthropic | 1506.3203046668168 | 681 | Proprietary |
| 15 | GPT-6.1 Sol (Max) | openai | 1502.7537749222008 | 677 | Proprietary |
| 16 | GLM-5.3 (Max) | zai | 1501.626974118697 | 1623 | MIT |
| 17 | Gemini 3.7 Flash (High) | google | 1500.5267418506558 | 2115 | Proprietary |
| 18 | Muse Wonder (Max) | meta | 1499.562563465449 | 648 | Proprietary |
| 19 | GPT-5.4 (High) | openai | 1496.2825490521218 | 3544 | Proprietary |
| 20 | Qwen3.8-Max | alibaba | 1496.0642629900608 | 2082 | Proprietary |
| 21 | amazon-nova-experimental-chat (26-02-10) | amazon | 1496.0255485398939 | 201 | Proprietary |
| 22 | Claude Opus 4.8 (High) | anthropic | 1496.0144964947108 | 3474 | Proprietary |
| 23 | Claude Opus 4.7 | anthropic | 1495.6354316008903 | 3858 | Proprietary |
| 24 | GPT-5.5 (High) | openai | 1495.0295118394647 | 3969 | Proprietary |
| 25 | Gemini 3.5 Flash (Medium) | google | 1494.306064441903 | 2694 | Proprietary |
| 26 | GPT-5.6 Sol (xHigh) | openai | 1493.9258538582126 | 2519 | Proprietary |
| 27 | GLM-5.3-Flash | zai | 1493.8038829227116 | 2826 | MIT |
| 28 | Muse Spark 1.3 (Max) | meta | 1493.435355343382 | 1480 | Proprietary |
| 29 | ERNIE 5.1 | baidu | 1491.094519076281 | 2042 | Proprietary |
| 30 | MiMo-V2.5-Pro | xiaomi | 1490.7721822814049 | 4231 | MIT |

## 16. LMArena 文本·主榜·行业·医疗健康

- category_id: `arena_text_industry_medicine_and_healthcare`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=industry_medicine_and_healthcare, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 390 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1534.6986228079754 | 1234 | Proprietary |
| 2 | Claude Fable 5.1 (Max) | anthropic | 1533.089889943826 | 1492 | Proprietary |
| 3 | Claude Opus 5 (Max) | anthropic | 1526.068267306462 | 2775 | Proprietary |
| 4 | Gemini 4 Carbon (High) | google | 1520.6324675446288 | 293 | Proprietary |
| 5 | Qwen3.8-Max | alibaba | 1510.5968096182485 | 2348 | Proprietary |
| 6 | Claude Opus 5 (High) | anthropic | 1509.9524345424213 | 5630 | Proprietary |
| 7 | Claude Opus 5.5 (High) | anthropic | 1507.7117671767155 | 998 | Proprietary |
| 8 | Gemini 3.8 Flash (High) | google | 1505.788386785577 | 4128 | Proprietary |
| 9 | Muse Wonder (Max) | meta | 1504.2117738140316 | 756 | Proprietary |
| 10 | Claude Opus 4.6 (High) | anthropic | 1504.1455460548386 | 6432 | Proprietary |
| 11 | Gemini 3.7 Flash (High) | google | 1498.7324699311425 | 2482 | Proprietary |
| 12 | Qwen3.5-Max-Preview | alibaba | 1497.5898190106557 | 1644 | Proprietary |
| 13 | Claude Opus 4.6 | anthropic | 1497.0200409373967 | 6699 | Proprietary |
| 14 | Claude Opus 4.7 (High) | anthropic | 1495.7068188300836 | 4943 | Proprietary |
| 15 | Muse Spark 1.3 (Max) | meta | 1495.4970626630932 | 1741 | Proprietary |
| 16 | Gemini 3 Pro | google | 1492.3328131290446 | 2659 | Proprietary |
| 17 | MiMo-V2.6-Pro | xiaomi | 1491.7625312835007 | 262 | MIT |
| 18 | Claude Opus 4.7 | anthropic | 1490.5245909230096 | 4986 | Proprietary |
| 19 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1489.5811149816507 | 942 | MIT |
| 20 | Kimi K3 (Max) | moonshot | 1488.3590895276682 | 2732 | Kimi K3 license |
| 21 | ERNIE 5.1 | baidu | 1488.0385271948949 | 2902 | Proprietary |
| 22 | Gemini 3.1 Pro Preview | google | 1485.6945535239183 | 10029 | Proprietary |
| 23 | Muse Spark 1.2 (xHigh) | meta | 1484.9888293628271 | 971 | Proprietary |
| 24 | Gemini 3.5 Flash (High) | google | 1483.8699192842898 | 3561 | Proprietary |
| 25 | Gemini 3.5 Flash (Medium) | google | 1482.9362103546375 | 3452 | Proprietary |
| 26 | Claude Fable 5 (High) | anthropic | 1481.5086132349568 | 3318 | Proprietary |
| 27 | GLM-5.3 (Max) | zai | 1481.120944765258 | 2288 | MIT |
| 28 | Qwen3.7-Max-Preview | alibaba | 1479.0531766201493 | 324 | Proprietary |
| 29 | Muse Spark 1.1 | meta | 1478.3828622212973 | 3435 | Proprietary |
| 30 | GLM-5.3-Flash | zai | 1477.5106152068367 | 3334 | MIT |

## 17. LMArena 文本·主榜·行业·软件与 IT 服务

- category_id: `arena_text_industry_software_and_it_services`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=industry_software_and_it_services, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1553.0447183769834 | 1661 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1542.9080120539995 | 6588 | Proprietary |
| 3 | Claude Opus 5.5 (High) | anthropic | 1534.5482206440497 | 5097 | Proprietary |
| 4 | Claude Opus 5 (Max) | anthropic | 1527.5236473697219 | 13264 | Proprietary |
| 5 | Claude Opus 5 (High) | anthropic | 1527.22022235747 | 27974 | Proprietary |
| 6 | Claude Opus 4.6 | anthropic | 1526.398902296719 | 35189 | Proprietary |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1526.350682047008 | 6549 | Proprietary |
| 8 | MiMo-V2.6-Pro | xiaomi | 1526.1416437222158 | 1688 | MIT |
| 9 | Claude Opus 4.6 (High) | anthropic | 1525.353451234948 | 32370 | Proprietary |
| 10 | Muse Wonder (Max) | meta | 1521.6323602182222 | 4107 | Proprietary |
| 11 | Claude Opus 4.7 (High) | anthropic | 1516.1706833031762 | 26151 | Proprietary |
| 12 | Claude Fable 5 (High) | anthropic | 1511.9681436230196 | 17246 | Proprietary |
| 13 | Gemini 3.8 Flash (High) | google | 1509.8707252774816 | 22275 | Proprietary |
| 14 | Muse Spark 1.3 (Max) | meta | 1508.4685213311454 | 9612 | Proprietary |
| 15 | Muse Spark 1.2 (xHigh) | meta | 1507.8392935910254 | 5391 | Proprietary |
| 16 | Claude Opus 4.7 | anthropic | 1506.3072475505712 | 26477 | Proprietary |
| 17 | GLM-5.3-Flash | zai | 1501.93803110335 | 18749 | MIT |
| 18 | Gemini 3.7 Flash (High) | google | 1500.0520128069816 | 13155 | Proprietary |
| 19 | Qwen3.8-Max | alibaba | 1499.49622201983 | 14059 | Proprietary |
| 20 | Claude Sonnet 5.5 (xHigh) | anthropic | 1498.7470644626187 | 4696 | Proprietary |
| 21 | Muse Spark 1.1 | meta | 1498.5093256053144 | 18057 | Proprietary |
| 22 | Kimi K3 (Max) | moonshot | 1498.0065710551303 | 15425 | Kimi K3 license |
| 23 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1496.3557932235653 | 5493 | MIT |
| 24 | GLM-5.3 (Max) | zai | 1495.4884591521432 | 11173 | MIT |
| 25 | Qwen3.7-Max-Preview | alibaba | 1494.719882136235 | 1613 | Proprietary |
| 26 | MiMo-V2.5-Pro | xiaomi | 1494.5544857879377 | 30534 | MIT |
| 27 | Gemini 3.5 Flash (High) | google | 1493.5934009810248 | 19397 | Proprietary |
| 28 | MiMo-V2.6-Flash | xiaomi | 1493.324858608297 | 7899 | MIT |
| 29 | GPT-5.5 (High) | openai | 1492.7317057591902 | 27394 | Proprietary |
| 30 | Gemini 3.6 Flash (High) | google | 1492.0681643647436 | 14535 | Proprietary |

## 18. LMArena 文本·主榜·行业·写作/文学/语言

- category_id: `arena_text_industry_writing_and_literature_and_language`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=industry_writing_and_literature_and_language, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 418 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1543.04884731907 | 1330 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1535.7806211029197 | 5518 | Proprietary |
| 3 | Claude Opus 5.5 (High) | anthropic | 1528.7901382797843 | 4518 | Proprietary |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1514.301545451881 | 5814 | Proprietary |
| 5 | Claude Opus 4.6 (High) | anthropic | 1502.1242554185237 | 22320 | Proprietary |
| 6 | Claude Fable 5 (High) | anthropic | 1501.8285455407045 | 13162 | Proprietary |
| 7 | Claude Opus 5 (Max) | anthropic | 1498.6083110635434 | 10706 | Proprietary |
| 8 | Gemini 3.8 Flash (High) | google | 1496.634381464188 | 17308 | Proprietary |
| 9 | Muse Wonder (Max) | meta | 1496.0262127912358 | 3364 | Proprietary |
| 10 | Claude Opus 5 (High) | anthropic | 1493.9962480545805 | 21750 | Proprietary |
| 11 | Claude Opus 4.7 (High) | anthropic | 1492.3982224752167 | 16535 | Proprietary |
| 12 | Claude Opus 4.6 | anthropic | 1491.8504445346127 | 22708 | Proprietary |
| 13 | Gemini 3.7 Flash (High) | google | 1487.795450321205 | 9682 | Proprietary |
| 14 | Gemini 3.1 Pro Preview | google | 1481.1178122463793 | 34587 | Proprietary |
| 15 | Claude Opus 4.7 | anthropic | 1479.2495282907523 | 16949 | Proprietary |
| 16 | Gemini 3.5 Flash (High) | google | 1478.4531831448246 | 12658 | Proprietary |
| 17 | Qwen3.8-Max | alibaba | 1478.1602239251947 | 9643 | Proprietary |
| 18 | Gemini 3 Pro | google | 1477.986772937651 | 9560 | Proprietary |
| 19 | Muse Spark 1.3 (Max) | meta | 1474.8309587847718 | 7343 | Proprietary |
| 20 | Gemini 3.5 Flash (Medium) | google | 1473.2044577881263 | 12825 | Proprietary |
| 21 | Claude Sonnet 5.5 (xHigh) | anthropic | 1471.0326759739105 | 3899 | Proprietary |
| 22 | Gemini 3.6 Flash (High) | google | 1470.084510181244 | 9831 | Proprietary |
| 23 | GLM-5.3 (Max) | zai | 1469.9313236546595 | 8929 | MIT |
| 24 | MiMo-V2.6-Pro | xiaomi | 1469.2704529866196 | 1050 | MIT |
| 25 | Kimi K3 (Max) | moonshot | 1468.1970560298687 | 11077 | Kimi K3 license |
| 26 | GPT-5.5 (High) | openai | 1466.0263800567668 | 18124 | Proprietary |
| 27 | Qwen3.5-Max-Preview | alibaba | 1465.9069893492563 | 5162 | Proprietary |
| 28 | GPT-5.6 Sol (xHigh) | openai | 1464.0853134658018 | 12399 | Proprietary |
| 29 | GPT-5.5 | openai | 1463.7963783088042 | 18484 | Proprietary |
| 30 | Claude Opus 4.8 (High) | anthropic | 1462.1643819342205 | 17270 | Proprietary |

## 19. LMArena 文本·主榜·指令遵循(Instruction Following)

- category_id: `arena_text_instruction_following`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=instruction_following, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1539.4699696671983 | 1509 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1536.162488975709 | 6671 | Proprietary |
| 3 | Claude Opus 5.5 (High) | anthropic | 1535.6565003417795 | 5185 | Proprietary |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1521.1071348115133 | 6050 | Proprietary |
| 5 | Claude Opus 4.6 (High) | anthropic | 1520.97283862684 | 27631 | Proprietary |
| 6 | Claude Opus 5 (Max) | anthropic | 1517.256440655754 | 12780 | Proprietary |
| 7 | Claude Opus 5 (High) | anthropic | 1515.158405980171 | 26817 | Proprietary |
| 8 | Claude Opus 4.6 | anthropic | 1509.5241092570773 | 30308 | Proprietary |
| 9 | Claude Fable 5 (High) | anthropic | 1502.812400481649 | 16481 | Proprietary |
| 10 | Claude Opus 4.7 (High) | anthropic | 1498.0489745575157 | 22696 | Proprietary |
| 11 | Muse Wonder (Max) | meta | 1496.5713944706858 | 3987 | Proprietary |
| 12 | Gemini 3.8 Flash (High) | google | 1494.38231587128 | 21742 | Proprietary |
| 13 | MiMo-V2.6-Pro | xiaomi | 1491.1617132568338 | 1438 | MIT |
| 14 | Claude Opus 4.7 | anthropic | 1488.7149264474642 | 23252 | Proprietary |
| 15 | Claude Sonnet 5.5 (xHigh) | anthropic | 1486.4787108696562 | 4611 | Proprietary |
| 16 | Gemini 3.7 Flash (High) | google | 1484.7429174488777 | 12404 | Proprietary |
| 17 | Kimi K3 (Max) | moonshot | 1484.2049536114107 | 13643 | Kimi K3 license |
| 18 | GPT-5.6 Sol (xHigh) | openai | 1482.9341715847554 | 15762 | Proprietary |
| 19 | GLM-5.3 (Max) | zai | 1482.6138608390722 | 10275 | MIT |
| 20 | Qwen3.8-Max | alibaba | 1480.9943196412823 | 12740 | Proprietary |
| 21 | GLM-5.3-Flash | zai | 1480.2725962229829 | 17395 | MIT |
| 22 | GPT-5.5 (High) | openai | 1478.5305927733668 | 23933 | Proprietary |
| 23 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1478.1711181472306 | 9872 | Proprietary |
| 24 | Muse Spark 1.3 (Max) | meta | 1477.891220484673 | 9271 | Proprietary |
| 25 | Claude Opus 4.8 (High) | anthropic | 1476.9836335915759 | 22647 | Proprietary |
| 26 | Claude Sonnet 4.6 | anthropic | 1475.63982827886 | 23621 | Proprietary |
| 27 | MiMo-V2.5-Pro | xiaomi | 1475.4392967802655 | 26120 | MIT |
| 28 | GPT-5.5 | openai | 1475.08859227659 | 24741 | Proprietary |
| 29 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1473.8856824745512 | 4920 | MIT |
| 30 | Claude Opus 4.5 (20251101) | anthropic | 1472.5484982618507 | 21790 | Proprietary |

## 20. LMArena 文本·主榜·日语(Japanese)

- category_id: `arena_text_japanese`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=japanese, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 288 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Claude Fable 5.1 (Max) | anthropic | 1560.7922256106317 | 360 | Proprietary |
| 2 | Muse Wonder (Max) | meta | 1537.199842301349 | 199 | Proprietary |
| 3 | Claude Opus 5.5 (High) | anthropic | 1535.8748929593621 | 245 | Proprietary |
| 4 | Gemini 4 Argon (High) | google | 1531.0705015175006 | 269 | Proprietary |
| 5 | Claude Opus 5 (Max) | anthropic | 1520.6962299504696 | 650 | Proprietary |
| 6 | Claude Opus 5 (High) | anthropic | 1515.8821864871034 | 1258 | Proprietary |
| 7 | Gemini 3.8 Flash (High) | google | 1512.0882709478647 | 1003 | Proprietary |
| 8 | Gemini 3.7 Flash (High) | google | 1510.0940712163467 | 568 | Proprietary |
| 9 | Gemini 3 Pro | google | 1509.4784422559726 | 475 | Proprietary |
| 10 | Claude Fable 5 (High) | anthropic | 1503.6002004685206 | 689 | Proprietary |
| 11 | GPT-5.5 (High) | openai | 1500.1755346916043 | 904 | Proprietary |
| 12 | Qwen3.5-Max-Preview | alibaba | 1494.4342352939207 | 209 | Proprietary |
| 13 | Kimi K3 (Max) | moonshot | 1494.4302820272526 | 766 | Kimi K3 license |
| 14 | Gemini 3.1 Pro Preview | google | 1493.4679035028757 | 1667 | Proprietary |
| 15 | Gemini 3.5 Flash (High) | google | 1490.139424214493 | 705 | Proprietary |
| 16 | Gemini 3 Flash | google | 1489.7236331242061 | 339 | Proprietary |
| 17 | Claude Opus 4.6 (High) | anthropic | 1487.3641538270363 | 991 | Proprietary |
| 18 | GPT-5.4 (High) | openai | 1483.2641646058369 | 676 | Proprietary |
| 19 | Muse Spark 1.3 (Max) | meta | 1480.3407361840736 | 419 | Proprietary |
| 20 | Gemini 3.6 Flash (High) | google | 1477.4565834002428 | 631 | Proprietary |
| 21 | Muse Spark 1.2 (xHigh) | meta | 1475.0094484276722 | 233 | Proprietary |
| 22 | GPT-5.5 | openai | 1473.3338587417506 | 809 | Proprietary |
| 23 | Claude Opus 4.6 | anthropic | 1472.704416303221 | 1040 | Proprietary |
| 24 | Claude Opus 4.7 (High) | anthropic | 1471.8561006159744 | 714 | Proprietary |
| 25 | GPT-5.6 Sol (xHigh) | openai | 1471.4558581591848 | 726 | Proprietary |
| 26 | GLM-5.3 (Max) | zai | 1467.7906426417758 | 536 | MIT |
| 27 | Qwen3.8-Max | alibaba | 1466.3650186049747 | 626 | Proprietary |
| 28 | Claude Sonnet 5.5 (xHigh) | anthropic | 1463.334359768358 | 238 | Proprietary |
| 29 | Claude Opus 4.7 | anthropic | 1462.3557680277254 | 811 | Proprietary |
| 30 | Gemini 3.5 Flash (Medium) | google | 1461.7296281227743 | 692 | Proprietary |

## 21. LMArena 文本·主榜·韩语(Korean)

- category_id: `arena_text_korean`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=korean, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 290 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Claude Opus 5 (Max) | anthropic | 1515.126060543281 | 723 | Proprietary |
| 2 | Claude Fable 5.1 (Max) | anthropic | 1510.930473582666 | 297 | Proprietary |
| 3 | Claude Opus 5 (High) | anthropic | 1509.279758539273 | 1474 | Proprietary |
| 4 | Claude Opus 5.5 (High) | anthropic | 1505.5387271286859 | 238 | Proprietary |
| 5 | Gemini 4 Argon (High) | google | 1502.9511372072134 | 255 | Proprietary |
| 6 | Muse Spark 1.3 (Max) | meta | 1493.526905405613 | 455 | Proprietary |
| 7 | Claude Fable 5 (High) | anthropic | 1490.9849373543964 | 884 | Proprietary |
| 8 | Gemini 3.7 Flash (High) | google | 1482.2632073868572 | 641 | Proprietary |
| 9 | Gemini 3.8 Flash (High) | google | 1475.545468037466 | 1041 | Proprietary |
| 10 | Claude Opus 4.7 | anthropic | 1463.4084886056085 | 1153 | Proprietary |
| 11 | Claude Opus 4.6 | anthropic | 1461.8695078815435 | 1598 | Proprietary |
| 12 | GPT-5.5 (High) | openai | 1460.2871650507982 | 1185 | Proprietary |
| 13 | Muse Spark | meta | 1458.9558962920594 | 252 | Proprietary |
| 14 | Qwen3.8-Max | alibaba | 1458.4628590491184 | 718 | Proprietary |
| 15 | Kimi K3 (Max) | moonshot | 1457.099795811273 | 835 | Kimi K3 license |
| 16 | Muse Spark 1.1 | meta | 1457.0476054240698 | 885 | Proprietary |
| 17 | Muse Spark 1.2 (xHigh) | meta | 1455.7764929421392 | 279 | Proprietary |
| 18 | Gemini 3.1 Pro Preview | google | 1455.6305713245447 | 2398 | Proprietary |
| 19 | Claude Opus 4.7 (High) | anthropic | 1453.3378239277663 | 1115 | Proprietary |
| 20 | Claude Opus 4.6 (High) | anthropic | 1451.8722634612348 | 1447 | Proprietary |
| 21 | GPT-5.4 (High) | openai | 1449.2570259681393 | 1120 | Proprietary |
| 22 | Gemini 3 Pro | google | 1448.5366955927427 | 722 | Proprietary |
| 23 | GPT-5.6 Sol (xHigh) | openai | 1448.4619335122884 | 870 | Proprietary |
| 24 | Gemini 3.5 Flash (Medium) | google | 1447.34062191055 | 882 | Proprietary |
| 25 | DeepSeek-V4-Pro (High, 20260813) | deepseek | 1446.9730506074209 | 198 | MIT |
| 26 | GPT-5.5 | openai | 1445.4707342483202 | 1186 | Proprietary |
| 27 | Gemini 3.5 Flash (High) | google | 1444.5447157950396 | 985 | Proprietary |
| 28 | GLM-5.3 (Max) | zai | 1444.1472178042923 | 523 | MIT |
| 29 | GPT-6.1 Sol (Max) | openai | 1443.8443985285244 | 234 | Proprietary |
| 30 | Gemini 3 Flash | google | 1443.7490841843555 | 582 | Proprietary |

## 22. LMArena 文本·主榜·长查询(Longer Query)

- category_id: `arena_text_longer_query`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=longer_query, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 397 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1549.5250353677256 | 1999 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1545.4938271176952 | 8243 | Proprietary |
| 3 | Claude Opus 5.5 (High) | anthropic | 1528.2753377265176 | 6548 | Proprietary |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1525.3618460353969 | 8346 | Proprietary |
| 5 | Claude Opus 4.6 (High) | anthropic | 1517.6253249034662 | 36348 | Proprietary |
| 6 | Claude Opus 5 (Max) | anthropic | 1516.966939595197 | 17263 | Proprietary |
| 7 | Claude Opus 4.6 | anthropic | 1514.5553457154992 | 39385 | Proprietary |
| 8 | Claude Opus 5 (High) | anthropic | 1513.147524740979 | 35611 | Proprietary |
| 9 | Claude Fable 5 (High) | anthropic | 1510.3427047725158 | 21727 | Proprietary |
| 10 | Gemini 3.8 Flash (High) | google | 1509.539843899408 | 27797 | Proprietary |
| 11 | Claude Opus 4.7 (High) | anthropic | 1505.2715017940036 | 30039 | Proprietary |
| 12 | MiMo-V2.6-Pro | xiaomi | 1501.0966146860073 | 1714 | MIT |
| 13 | Muse Wonder (Max) | meta | 1500.4557897293507 | 5081 | Proprietary |
| 14 | Claude Opus 4.7 | anthropic | 1499.2205084717793 | 30804 | Proprietary |
| 15 | Gemini 3.7 Flash (High) | google | 1493.4246960268579 | 15996 | Proprietary |
| 16 | Kimi K3 (Max) | moonshot | 1491.5571631428238 | 17777 | Kimi K3 license |
| 17 | Qwen3.8-Max | alibaba | 1489.7808217946495 | 15966 | Proprietary |
| 18 | Muse Spark 1.3 (Max) | meta | 1487.2167479604022 | 11658 | Proprietary |
| 19 | Claude Sonnet 5.5 (xHigh) | anthropic | 1487.0767246835485 | 5844 | Proprietary |
| 20 | GLM-5.3 (Max) | zai | 1486.1924703525638 | 14002 | MIT |
| 21 | GPT-5.5 (High) | openai | 1484.075424423083 | 31940 | Proprietary |
| 22 | Claude Opus 4.8 (High) | anthropic | 1483.9761082954042 | 30236 | Proprietary |
| 23 | Gemini 3.5 Flash (High) | google | 1483.1018810327691 | 22869 | Proprietary |
| 24 | GPT-5.5 | openai | 1482.4559921314112 | 33332 | Proprietary |
| 25 | GLM-5.3-Flash | zai | 1482.1203263391185 | 22188 | MIT |
| 26 | Gemini 3.1 Pro Preview | google | 1481.8511296355405 | 59544 | Proprietary |
| 27 | Qwen3.7-Max-Preview | alibaba | 1481.4962857756823 | 1709 | Proprietary |
| 28 | MiMo-V2.5-Pro | xiaomi | 1480.6023010205568 | 34685 | MIT |
| 29 | GPT-5.6 Sol (xHigh) | openai | 1480.4611253744943 | 20796 | Proprietary |
| 30 | Claude Opus 4.8 | anthropic | 1479.7007283750622 | 30940 | Proprietary |

## 23. LMArena 文本·主榜·数学(Math)

- category_id: `arena_text_math`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=math, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 404 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1542.15797254536 | 982 | Proprietary |
| 2 | Claude Opus 5 (Max) | anthropic | 1532.2820403165179 | 1754 | Proprietary |
| 3 | Claude Opus 5 (High) | anthropic | 1531.108616787706 | 3624 | Proprietary |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1527.114177397258 | 976 | Proprietary |
| 5 | Gemini 3.8 Flash (High) | google | 1523.3070816056838 | 3002 | Proprietary |
| 6 | Claude Opus 5.5 (High) | anthropic | 1522.2011500200726 | 751 | Proprietary |
| 7 | Claude Opus 4.6 (High) | anthropic | 1517.4598014275953 | 4365 | Proprietary |
| 8 | Claude Fable 5 (High) | anthropic | 1516.7353062487707 | 2311 | Proprietary |
| 9 | Claude Opus 4.6 | anthropic | 1509.4272464804937 | 4886 | Proprietary |
| 10 | Qwen3.8-Max | alibaba | 1508.1639018094752 | 1815 | Proprietary |
| 11 | Gemini 3.7 Flash (High) | google | 1507.5107991345994 | 1746 | Proprietary |
| 12 | Gemini 3.6 Flash (High) | google | 1506.5891843694453 | 1758 | Proprietary |
| 13 | Gemini 3.5 Flash (High) | google | 1503.5890340354938 | 2378 | Proprietary |
| 14 | GLM-5.3-Flash | zai | 1502.0955529603618 | 2482 | MIT |
| 15 | Claude Opus 4.7 (High) | anthropic | 1498.0856380674418 | 3269 | Proprietary |
| 16 | GLM-5.3 (Max) | zai | 1496.1290698527487 | 1331 | MIT |
| 17 | Muse Spark 1.3 (Max) | meta | 1495.5763559053282 | 1273 | Proprietary |
| 18 | Kimi K3 (Max) | moonshot | 1495.434101586089 | 1843 | Kimi K3 license |
| 19 | Claude Opus 4.7 | anthropic | 1489.3676243684079 | 3376 | Proprietary |
| 20 | MiMo-V2.6-Pro | xiaomi | 1488.7441813872485 | 217 | MIT |
| 21 | GPT-5.4 (High) | openai | 1487.7710845826807 | 3375 | Proprietary |
| 22 | Qwen3.7-Max-Preview | alibaba | 1487.7182060668385 | 233 | Proprietary |
| 23 | Gemini 3.5 Flash (Medium) | google | 1486.7411874737077 | 2212 | Proprietary |
| 24 | GPT-5.5 | openai | 1486.4777032563175 | 3506 | Proprietary |
| 25 | Gemini 3.1 Pro Preview | google | 1485.3798273887498 | 6994 | Proprietary |
| 26 | GLM-5.2 (Max) | zai | 1484.8243554638523 | 2484 | MIT |
| 27 | Claude Sonnet 5.5 (xHigh) | anthropic | 1484.3551418194904 | 637 | Proprietary |
| 28 | Claude Opus 4.8 (High) | anthropic | 1484.2059752188206 | 2970 | Proprietary |
| 29 | ERNIE 5.1 | baidu | 1481.7004473331624 | 1978 | Proprietary |
| 30 | Muse Wonder (Max) | meta | 1481.4082833260863 | 591 | Proprietary |

## 24. LMArena 文本·主榜·多轮对话(Multi-Turn)

- category_id: `arena_text_multi_turn`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=multi_turn, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 417 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1565.4446296321637 | 638 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1542.2226345875442 | 2623 | Proprietary |
| 3 | Muse Wonder (Max) | meta | 1513.7352841777915 | 1657 | Proprietary |
| 4 | Claude Opus 4.6 (High) | anthropic | 1512.0538408176897 | 14484 | Proprietary |
| 5 | Claude Opus 4.6 | anthropic | 1505.5322404133535 | 15779 | Proprietary |
| 6 | Claude Opus 4.7 (High) | anthropic | 1505.2753627316852 | 11416 | Proprietary |
| 7 | Claude Fable 5 (High) | anthropic | 1504.4453306710927 | 7577 | Proprietary |
| 8 | Claude Opus 4.7 | anthropic | 1504.2523109717035 | 11700 | Proprietary |
| 9 | Gemini 3.8 Flash (High) | google | 1503.654865839978 | 9099 | Proprietary |
| 10 | Claude Opus 5 (Max) | anthropic | 1499.4553427930912 | 5511 | Proprietary |
| 11 | Muse Spark 1.2 (xHigh) | meta | 1499.439644583014 | 2197 | Proprietary |
| 12 | Claude Opus 5.5 (High) | anthropic | 1498.4194260657996 | 2056 | Proprietary |
| 13 | Claude Fable 5.1 (Max) | anthropic | 1495.709718883859 | 2680 | Proprietary |
| 14 | Qwen3.8-Max | alibaba | 1493.5356938873354 | 5453 | Proprietary |
| 15 | Claude Opus 5 (High) | anthropic | 1493.3251675752228 | 11838 | Proprietary |
| 16 | Kimi K3 (Max) | moonshot | 1488.8455731703675 | 6251 | Kimi K3 license |
| 17 | Muse Spark 1.3 (Max) | meta | 1486.3992655312227 | 3873 | Proprietary |
| 18 | Gemini 3.1 Pro Preview | google | 1486.0180636608495 | 22673 | Proprietary |
| 19 | Gemini 3.7 Flash (High) | google | 1485.3653879317608 | 5311 | Proprietary |
| 20 | Muse Spark 1.1 | meta | 1484.6386779400025 | 7174 | Proprietary |
| 21 | Gemini 3 Pro | google | 1484.0969519377027 | 6849 | Proprietary |
| 22 | Gemini 3.6 Flash (High) | google | 1482.7599271807264 | 5831 | Proprietary |
| 23 | GPT-5.4 (High) | openai | 1482.246057463277 | 11966 | Proprietary |
| 24 | Gemini 3.5 Flash (High) | google | 1481.4029359741585 | 8128 | Proprietary |
| 25 | Qwen3.7-Max-Preview | alibaba | 1479.5165227190282 | 698 | Proprietary |
| 26 | Qwen3.5-Max-Preview | alibaba | 1477.6695252854922 | 3818 | Proprietary |
| 27 | Gemini 3.5 Flash (Medium) | google | 1477.5301657377113 | 7687 | Proprietary |
| 28 | Muse Spark | meta | 1477.2357006143232 | 2280 | Proprietary |
| 29 | GPT-5.5 (High) | openai | 1476.127915305993 | 11815 | Proprietary |
| 30 | Claude Opus 4.8 (High) | anthropic | 1475.8773114575795 | 11210 | Proprietary |

## 25. LMArena 文本·主榜·非英语(Non-English)

- category_id: `arena_text_non_english`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=non_english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1534.2753734154821 | 2908 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1523.9366323628951 | 11333 | Proprietary |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1508.6743799146911 | 12034 | Proprietary |
| 4 | Claude Opus 5.5 (High) | anthropic | 1501.7476244585032 | 9290 | Proprietary |
| 5 | Claude Opus 5 (Max) | anthropic | 1500.7604086901106 | 22045 | Proprietary |
| 6 | Claude Opus 5 (High) | anthropic | 1496.1584561704803 | 45217 | Proprietary |
| 7 | Gemini 3.8 Flash (High) | google | 1493.0649755456989 | 36533 | Proprietary |
| 8 | Muse Wonder (Max) | meta | 1492.8809614855545 | 6868 | Proprietary |
| 9 | Claude Opus 4.6 (High) | anthropic | 1487.2323646136824 | 48204 | Proprietary |
| 10 | Gemini 3.7 Flash (High) | google | 1484.7698623576407 | 20751 | Proprietary |
| 11 | Claude Opus 4.6 | anthropic | 1483.9996812218556 | 50434 | Proprietary |
| 12 | Muse Spark 1.3 (Max) | meta | 1482.336067823017 | 15757 | Proprietary |
| 13 | Claude Fable 5 (High) | anthropic | 1482.1253916939022 | 26904 | Proprietary |
| 14 | Claude Opus 4.7 (High) | anthropic | 1480.380702224149 | 34877 | Proprietary |
| 15 | Muse Spark 1.2 (xHigh) | meta | 1476.3758549250938 | 8842 | Proprietary |
| 16 | Gemini 3.1 Pro Preview | google | 1475.827162286916 | 75697 | Proprietary |
| 17 | Gemini 3.5 Flash (High) | google | 1475.5813457464042 | 27911 | Proprietary |
| 18 | MiMo-V2.6-Pro | xiaomi | 1474.5486636396613 | 2649 | MIT |
| 19 | Gemini 3 Pro | google | 1474.3396691041976 | 25087 | Proprietary |
| 20 | Claude Opus 4.7 | anthropic | 1474.2917757115042 | 35621 | Proprietary |
| 21 | Qwen3.8-Max | alibaba | 1474.080135390902 | 22577 | Proprietary |
| 22 | Qwen3.7-Max-Preview | alibaba | 1472.6893026022303 | 2043 | Proprietary |
| 23 | Gemini 3.5 Flash (Medium) | google | 1472.0134438540722 | 27241 | Proprietary |
| 24 | Muse Spark 1.1 | meta | 1471.800955946076 | 27862 | Proprietary |
| 25 | Gemini 3.6 Flash (High) | google | 1469.8855373033957 | 20945 | Proprietary |
| 26 | GPT-5.5 (High) | openai | 1467.1774809477051 | 37733 | Proprietary |
| 27 | Kimi K3 (Max) | moonshot | 1465.7857227908148 | 25561 | Kimi K3 license |
| 28 | Qwen3.5-Max-Preview | alibaba | 1465.2102967965752 | 12409 | Proprietary |
| 29 | GPT-5.4 (High) | openai | 1465.0984906047688 | 35381 | Proprietary |
| 30 | Muse Spark | meta | 1463.6060596995167 | 7450 | Proprietary |

## 26. LMArena 文本·综合(Overall)

- category_id: `arena_text_overall`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1539.077948051864 | 4483 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1530.3608071364822 | 18399 | Proprietary |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1513.45871924281 | 19892 | Proprietary |
| 4 | Claude Opus 5.5 (High) | anthropic | 1512.2748674596626 | 14849 | Proprietary |
| 5 | Claude Opus 5 (Max) | anthropic | 1506.833725235481 | 36681 | Proprietary |
| 6 | Muse Wonder (Max) | meta | 1505.1195618761026 | 11229 | Proprietary |
| 7 | Claude Opus 5 (High) | anthropic | 1502.8371076048454 | 75732 | Proprietary |
| 8 | Claude Opus 4.6 (High) | anthropic | 1501.7257258972131 | 85548 | Proprietary |
| 9 | Gemini 3.8 Flash (High) | google | 1500.5434039395386 | 59680 | Proprietary |
| 10 | Claude Opus 4.6 | anthropic | 1496.532690642485 | 90487 | Proprietary |
| 11 | Claude Fable 5 (High) | anthropic | 1491.7837143679953 | 46601 | Proprietary |
| 12 | MiMo-V2.6-Pro | xiaomi | 1490.9614498482088 | 4189 | MIT |
| 13 | Muse Spark 1.3 (Max) | meta | 1490.6610244517217 | 25672 | Proprietary |
| 14 | Claude Opus 4.7 (High) | anthropic | 1489.7034643572908 | 65007 | Proprietary |
| 15 | Gemini 3.7 Flash (High) | google | 1488.359211614609 | 34346 | Proprietary |
| 16 | Qwen3.8-Max | alibaba | 1484.12729261351 | 36028 | Proprietary |
| 17 | Muse Spark 1.2 (xHigh) | meta | 1483.581739302105 | 14436 | Proprietary |
| 18 | Claude Opus 4.7 | anthropic | 1483.185302716492 | 66092 | Proprietary |
| 19 | Gemini 3.5 Flash (High) | google | 1482.3255415509836 | 48503 | Proprietary |
| 20 | Gemini 3.1 Pro Preview | google | 1480.03117267829 | 134284 | Proprietary |
| 21 | Gemini 3 Pro | google | 1479.5804323711639 | 42019 | Proprietary |
| 22 | Gemini 3.6 Flash (High) | google | 1479.1774912115811 | 36116 | Proprietary |
| 23 | Muse Spark 1.1 | meta | 1478.2399219575875 | 46714 | Proprietary |
| 24 | Gemini 3.5 Flash (Medium) | google | 1478.0893780695649 | 47284 | Proprietary |
| 25 | GLM-5.3 (Max) | zai | 1475.8955432898135 | 30776 | MIT |
| 26 | Kimi K3 (Max) | moonshot | 1475.436486575478 | 40814 | Kimi K3 license |
| 27 | Qwen3.7-Max-Preview | alibaba | 1474.9068413283785 | 3926 | Proprietary |
| 28 | Muse Spark | meta | 1474.1244940614479 | 14119 | Proprietary |
| 29 | GLM-5.3-Flash | zai | 1472.4328778416277 | 49824 | MIT |
| 30 | GPT-5.5 (High) | openai | 1471.4245164694507 | 69197 | Proprietary |

## 27. LMArena 文本·主榜·波兰语(Polish)

- category_id: `arena_text_polish`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=polish, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 244 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Muse Wonder (Max) | meta | 1561.5719950702482 | 181 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1539.107910109196 | 274 | Proprietary |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1536.304216611127 | 307 | Proprietary |
| 4 | Claude Opus 5 (Max) | anthropic | 1521.6505305928767 | 582 | Proprietary |
| 5 | Claude Opus 5 (High) | anthropic | 1518.6703770870772 | 1149 | Proprietary |
| 6 | Gemini 3.5 Flash (High) | google | 1515.236883040959 | 814 | Proprietary |
| 7 | Gemini 3.8 Flash (High) | google | 1509.0142189701821 | 894 | Proprietary |
| 8 | Muse Spark 1.2 (xHigh) | meta | 1508.4965544992115 | 201 | Proprietary |
| 9 | Gemini 3.7 Flash (High) | google | 1506.7574286252795 | 552 | Proprietary |
| 10 | Gemini 3 Pro | google | 1503.1867538287395 | 1354 | Proprietary |
| 11 | Muse Spark 1.1 | meta | 1501.5656543152527 | 740 | Proprietary |
| 12 | Claude Opus 5.5 (High) | anthropic | 1499.963818594576 | 188 | Proprietary |
| 13 | Gemini 3.5 Flash (Medium) | google | 1499.4209528640492 | 699 | Proprietary |
| 14 | Muse Spark 1.3 (Max) | meta | 1499.3615295426628 | 387 | Proprietary |
| 15 | Gemini 3.1 Pro Preview | google | 1497.7431804916148 | 2559 | Proprietary |
| 16 | Claude Opus 4.6 (High) | anthropic | 1496.6812821794244 | 1634 | Proprietary |
| 17 | Gemini 3 Flash | google | 1494.4075259874433 | 974 | Proprietary |
| 18 | Claude Opus 4.7 | anthropic | 1490.1184567932469 | 1121 | Proprietary |
| 19 | Claude Fable 5 (High) | anthropic | 1489.3809148587006 | 701 | Proprietary |
| 20 | Claude Opus 4.6 | anthropic | 1488.763269556551 | 1665 | Proprietary |
| 21 | Dola Seed 2.0 Pro | bytedance | 1486.411987487128 | 1652 | Proprietary |
| 22 | Claude Sonnet 5.5 (xHigh) | anthropic | 1484.9934456978779 | 211 | Proprietary |
| 23 | ERNIE-5.0-Preview (1022) | baidu | 1482.9294306221702 | 216 | Proprietary |
| 24 | ERNIE-5.0-Preview (1203) | baidu | 1482.8336325096282 | 355 | Proprietary |
| 25 | Claude Opus 4.7 (High) | anthropic | 1479.1359459743567 | 1198 | Proprietary |
| 26 | Gemini 2.5 Pro | google | 1478.9321386403926 | 6495 | Proprietary |
| 27 | Qwen3.8-Max | alibaba | 1477.943088679137 | 534 | Proprietary |
| 28 | Gemini 3.6 Flash (High) | google | 1476.3623449684771 | 542 | Proprietary |
| 29 | Muse Spark | meta | 1474.3296260242907 | 315 | Proprietary |
| 30 | GPT-5.4 (High) | openai | 1472.5740791160767 | 1319 | Proprietary |

## 28. LMArena 文本·主榜·俄语(Russian)

- category_id: `arena_text_russian`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=russian, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 383 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1560.8034876791064 | 662 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1542.0476136805107 | 2584 | Proprietary |
| 3 | Gemini 3.8 Flash (High) | google | 1519.0381768442437 | 8159 | Proprietary |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1517.902016478849 | 2704 | Proprietary |
| 5 | Muse Wonder (Max) | meta | 1516.586021460473 | 1614 | Proprietary |
| 6 | Claude Opus 5.5 (High) | anthropic | 1514.4711833895171 | 2123 | Proprietary |
| 7 | Gemini 3.7 Flash (High) | google | 1511.3847904927068 | 4460 | Proprietary |
| 8 | Claude Opus 5 (Max) | anthropic | 1506.9535332765238 | 4564 | Proprietary |
| 9 | Claude Opus 5 (High) | anthropic | 1506.5224678991283 | 9403 | Proprietary |
| 10 | Claude Fable 5 (High) | anthropic | 1502.189904240665 | 5404 | Proprietary |
| 11 | Gemini 3.1 Pro Preview | google | 1496.397752698491 | 15534 | Proprietary |
| 12 | Claude Opus 4.6 | anthropic | 1494.714056811114 | 10380 | Proprietary |
| 13 | Claude Opus 4.7 (High) | anthropic | 1494.4122414951269 | 6843 | Proprietary |
| 14 | Claude Opus 4.6 (High) | anthropic | 1494.3715570188774 | 10002 | Proprietary |
| 15 | Gemini 3.5 Flash (High) | google | 1493.7915405902995 | 5451 | Proprietary |
| 16 | Muse Spark 1.3 (Max) | meta | 1493.2762538077648 | 3588 | Proprietary |
| 17 | Gemini 3.5 Flash (Medium) | google | 1492.6975406127935 | 5408 | Proprietary |
| 18 | Gemini 3 Pro | google | 1492.2440189886606 | 5063 | Proprietary |
| 19 | Gemini 3.6 Flash (High) | google | 1488.2291113654114 | 4156 | Proprietary |
| 20 | Qwen3.8-Max | alibaba | 1485.5389698379092 | 4999 | Proprietary |
| 21 | Muse Spark 1.2 (xHigh) | meta | 1485.1633690140284 | 1957 | Proprietary |
| 22 | Claude Opus 4.7 | anthropic | 1484.3516205339458 | 7002 | Proprietary |
| 23 | Muse Spark 1.1 | meta | 1483.0567749772727 | 5547 | Proprietary |
| 24 | Kimi K3 (Max) | moonshot | 1482.6860271827088 | 5395 | Kimi K3 license |
| 25 | GPT-5.4 (High) | openai | 1480.4104938473538 | 7184 | Proprietary |
| 26 | Gemini 3 Flash | google | 1480.293462054321 | 4144 | Proprietary |
| 27 | Qwen3.7-Max-Preview | alibaba | 1479.9725009990734 | 403 | Proprietary |
| 28 | MiMo-V2.6-Pro | xiaomi | 1477.417040342247 | 617 | MIT |
| 29 | Claude Opus 4.8 (High) | anthropic | 1475.1857556252378 | 7126 | Proprietary |
| 30 | GPT-5.5 | openai | 1473.0154657370065 | 7389 | Proprietary |

## 29. LMArena 文本·主榜·西班牙语(Spanish)

- category_id: `arena_text_spanish`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text, category=spanish, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 302 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Claude Opus 5 (Max) | anthropic | 1521.7548188783205 | 1112 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1514.1954951630664 | 702 | Proprietary |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1512.7847111674462 | 661 | Proprietary |
| 4 | Claude Opus 4.6 | anthropic | 1506.6864046960216 | 3024 | Proprietary |
| 5 | Claude Opus 5 (High) | anthropic | 1504.7971263378388 | 2330 | Proprietary |
| 6 | Claude Opus 4.6 (High) | anthropic | 1503.8398704974122 | 2902 | Proprietary |
| 7 | Claude Opus 5.5 (High) | anthropic | 1503.1415111394795 | 488 | Proprietary |
| 8 | Claude Opus 4.7 (High) | anthropic | 1494.6835462406636 | 2051 | Proprietary |
| 9 | Qwen3.8-Max | alibaba | 1492.5500913851317 | 1184 | Proprietary |
| 10 | Gemini 3.8 Flash (High) | google | 1490.2665977877705 | 2040 | Proprietary |
| 11 | Claude Fable 5 (High) | anthropic | 1489.3002069950926 | 1474 | Proprietary |
| 12 | Muse Spark 1.3 (Max) | meta | 1488.6184079068357 | 869 | Proprietary |
| 13 | Muse Spark 1.2 (xHigh) | meta | 1485.8103863429558 | 481 | Proprietary |
| 14 | Gemini 3.7 Flash (High) | google | 1485.0578996353165 | 1097 | Proprietary |
| 15 | GLM-5.2 (Max) | zai | 1481.529285701909 | 1708 | MIT |
| 16 | Gemini 3.5 Flash (High) | google | 1480.8253699299642 | 1435 | Proprietary |
| 17 | Gemini 3.1 Pro Preview | google | 1479.5150661518353 | 4311 | Proprietary |
| 18 | Gemini 3.5 Flash (Medium) | google | 1477.242019483712 | 1299 | Proprietary |
| 19 | Kimi K3 (Max) | moonshot | 1476.3824935399941 | 1287 | Kimi K3 license |
| 20 | Gemini 2.5 Pro | google | 1473.7011656797754 | 3451 | Proprietary |
| 21 | Gemini 3.6 Flash (High) | google | 1473.2198915240115 | 952 | Proprietary |
| 22 | GLM-5.3-Flash | zai | 1473.2192000573148 | 1844 | MIT |
| 23 | ERNIE-5.0-Preview (1203) | baidu | 1472.7445111175157 | 239 | Proprietary |
| 24 | ERNIE 5.1 | baidu | 1472.4668555656265 | 1293 | Proprietary |
| 25 | Claude Opus 4.7 | anthropic | 1472.25877645639 | 2094 | Proprietary |
| 26 | GLM-5.3 (Max) | zai | 1470.4929216025637 | 993 | MIT |
| 27 | Qwen3.5-Max-Preview | alibaba | 1470.3006171887248 | 801 | Proprietary |
| 28 | Gemini 3 Pro | google | 1469.561419742222 | 1227 | Proprietary |
| 29 | GLM-5.1 | zai | 1469.3427468094992 | 2284 | MIT |
| 30 | Gemini 3 Flash | google | 1469.3170248096972 | 1006 | Proprietary |

## 30. LMArena 文本·风格控制·中文(Chinese)

- category_id: `arena_text_style_control_chinese`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=chinese, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 395 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1590.0929915603876 | 453 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1580.1911336081837 | 1474 | Proprietary |
| 3 | Claude Opus 5.5 (High) | anthropic | 1570.5489157297213 | 1296 | Proprietary |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1566.0661808222483 | 1594 | Proprietary |
| 5 | Claude Fable 5 (High) | anthropic | 1556.582195297678 | 3458 | Proprietary |
| 6 | Claude Opus 4.6 (High) | anthropic | 1550.2478789555603 | 6004 | Proprietary |
| 7 | Claude Opus 5 (High) | anthropic | 1548.2147656469533 | 6080 | Proprietary |
| 8 | Claude Opus 5 (Max) | anthropic | 1546.8112989057042 | 2916 | Proprietary |
| 9 | Muse Wonder (Max) | meta | 1545.0191223632025 | 911 | Proprietary |
| 10 | Gemini 3.7 Flash (High) | google | 1543.5239555688945 | 2748 | Proprietary |
| 11 | Claude Opus 4.6 | anthropic | 1543.445127557647 | 6240 | Proprietary |
| 12 | Claude Sonnet 5.5 (xHigh) | anthropic | 1541.6535361677827 | 1128 | Proprietary |
| 13 | Qwen3.8-Max | alibaba | 1539.95720324856 | 2729 | Proprietary |
| 14 | Kimi K3 (Max) | moonshot | 1539.8861649429025 | 2990 | Kimi K3 license |
| 15 | GPT-5.6 Sol (xHigh) | openai | 1539.2701841950445 | 3522 | Proprietary |
| 16 | GLM-5.3 (Max) | zai | 1538.7909932461107 | 2408 | MIT |
| 17 | Gemini 3.8 Flash (High) | google | 1538.4692977451734 | 4911 | Proprietary |
| 18 | Claude Opus 4.7 (High) | anthropic | 1537.446220383455 | 4164 | Proprietary |
| 19 | Claude Opus 4.7 | anthropic | 1535.7520128589172 | 4123 | Proprietary |
| 20 | Gemini 3.6 Flash (High) | google | 1530.8176862181535 | 2678 | Proprietary |
| 21 | GLM-5.3-Flash | zai | 1529.7484069360287 | 3900 | MIT |
| 22 | Muse Spark 1.1 | meta | 1529.5418053037808 | 3660 | Proprietary |
| 23 | Muse Spark 1.3 (Max) | meta | 1528.9435439528595 | 2004 | Proprietary |
| 24 | GPT-6.1 Sol (Max) | openai | 1527.7113262247274 | 1133 | Proprietary |
| 25 | Gemini 3.1 Pro Preview | google | 1526.6833801043283 | 9291 | Proprietary |
| 26 | Muse Spark | meta | 1526.0891602873926 | 975 | Proprietary |
| 27 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1525.7426856111513 | 1053 | MIT |
| 28 | GPT-5.5 | openai | 1525.634289501963 | 4447 | Proprietary |
| 29 | GLM-5.2 (Max) | zai | 1525.5076018910686 | 4000 | MIT |
| 30 | Claude Opus 4.8 (High) | anthropic | 1525.33190700914 | 4354 | Proprietary |

## 31. LMArena 文本·风格控制·编程(Coding)

- category_id: `arena_text_style_control_coding`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=coding, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 414 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1568.153204336839 | 1129 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1552.585970534894 | 4459 | Proprietary |
| 3 | Claude Fable 5 (High) | anthropic | 1551.3714980183086 | 11974 | Proprietary |
| 4 | Claude Opus 4.7 (High) | anthropic | 1550.80867637179 | 18564 | Proprietary |
| 5 | Claude Opus 5.5 (High) | anthropic | 1549.243579925205 | 3360 | Proprietary |
| 6 | Muse Wonder (Max) | meta | 1548.0869492160846 | 2801 | Proprietary |
| 7 | GPT-6 Astra (Max) | openai | 1547.9427941555418 | 4152 | Proprietary |
| 8 | Claude Opus 4.6 (High) | anthropic | 1547.494335868049 | 22053 | Proprietary |
| 9 | Claude Opus 4.6 | anthropic | 1546.6431024200297 | 24960 | Proprietary |
| 10 | Claude Opus 4.7 | anthropic | 1546.4064363258924 | 18782 | Proprietary |
| 11 | GPT-6.1 Sol (Max) | openai | 1544.3116007091353 | 2698 | Proprietary |
| 12 | Muse Spark 1.2 (xHigh) | meta | 1544.1273027864559 | 3732 | Proprietary |
| 13 | Kimi K3 (Max) | moonshot | 1538.2501101094726 | 10238 | Kimi K3 license |
| 14 | Claude Fable 5.1 (Max) | anthropic | 1536.253722508068 | 3948 | Proprietary |
| 15 | MiMo-V2.6-Pro | xiaomi | 1536.1797824884884 | 1136 | MIT |
| 16 | Claude Opus 5 (High) | anthropic | 1533.6049427669618 | 19417 | Proprietary |
| 17 | Claude Opus 4.8 (High) | anthropic | 1533.5281749714118 | 17422 | Proprietary |
| 18 | GPT-5.6 Sol (xHigh) | openai | 1533.1979510099816 | 11955 | Proprietary |
| 19 | Muse Spark 1.3 (Max) | meta | 1532.9733393837287 | 6690 | Proprietary |
| 20 | Muse Spark 1.1 | meta | 1532.8362081796113 | 12872 | Proprietary |
| 21 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1530.5075609247303 | 7778 | Proprietary |
| 22 | Gemini 3.8 Flash (High) | google | 1530.3709309193996 | 15469 | Proprietary |
| 23 | Claude Opus 4.8 | anthropic | 1529.563073557787 | 18110 | Proprietary |
| 24 | Claude Opus 5 (Max) | anthropic | 1529.2564864819842 | 9119 | Proprietary |
| 25 | Claude Sonnet 4.6 | anthropic | 1528.6605027574155 | 19686 | Proprietary |
| 26 | Muse Spark | meta | 1528.5264482275275 | 3941 | Proprietary |
| 27 | GLM-5.3-Flash | zai | 1527.6876366684505 | 12782 | MIT |
| 28 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1524.8106325798922 | 3855 | MIT |
| 29 | Qwen3.7-Max-Preview | alibaba | 1524.6717202753302 | 1156 | Proprietary |
| 30 | Qwen3.8-Max | alibaba | 1523.7209690866628 | 9760 | Proprietary |

## 32. LMArena 文本·风格控制·创意写作(Creative Writing)

- category_id: `arena_text_style_control_creative_writing`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=creative_writing, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 417 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1525.2869852248248 | 4299 | Proprietary |
| 2 | Claude Opus 5.5 (High) | anthropic | 1517.8346476819213 | 3536 | Proprietary |
| 3 | Gemini 4 Carbon (High) | google | 1514.3493875314323 | 1040 | Proprietary |
| 4 | Claude Fable 5 (High) | anthropic | 1501.5346821218434 | 10085 | Proprietary |
| 5 | Claude Opus 4.6 (High) | anthropic | 1499.1721464349603 | 15863 | Proprietary |
| 6 | Muse Wonder (Max) | meta | 1492.3781746041823 | 2556 | Proprietary |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1490.2431446406815 | 4541 | Proprietary |
| 8 | Claude Opus 4.7 (High) | anthropic | 1488.692830258739 | 11748 | Proprietary |
| 9 | Gemini 3.8 Flash (High) | google | 1488.6064664879757 | 13414 | Proprietary |
| 10 | Gemini 3.7 Flash (High) | google | 1487.3893498352218 | 7641 | Proprietary |
| 11 | Gemini 3 Pro | google | 1484.458455792158 | 6536 | Proprietary |
| 12 | Claude Opus 4.7 | anthropic | 1482.3961684120156 | 11972 | Proprietary |
| 13 | Gemini 3.1 Pro Preview | google | 1481.7333063293352 | 25045 | Proprietary |
| 14 | Claude Opus 4.6 | anthropic | 1477.424155463466 | 16093 | Proprietary |
| 15 | Claude Opus 5 (Max) | anthropic | 1473.438051526558 | 8398 | Proprietary |
| 16 | Claude Opus 5 (High) | anthropic | 1471.4426807776138 | 16988 | Proprietary |
| 17 | GPT-5.6 Sol (xHigh) | openai | 1470.5598057941909 | 9515 | Proprietary |
| 18 | Gemini 3.6 Flash (High) | google | 1470.494338506616 | 7548 | Proprietary |
| 19 | Qwen3.8-Max | alibaba | 1470.0285927832508 | 7292 | Proprietary |
| 20 | Claude Opus 4.8 (High) | anthropic | 1469.9647740840408 | 12766 | Proprietary |
| 21 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1469.7429666458765 | 5686 | Proprietary |
| 22 | Gemini 3.5 Flash (Medium) | google | 1469.6188485697617 | 9453 | Proprietary |
| 23 | Muse Spark 1.3 (Max) | meta | 1466.685683250341 | 5677 | Proprietary |
| 24 | Gemini 3.5 Flash (High) | google | 1464.360739243733 | 9458 | Proprietary |
| 25 | Muse Spark | meta | 1464.0500717695184 | 2030 | Proprietary |
| 26 | Grok 4.20 Beta 1 | xai | 1463.7129059739932 | 4162 | Proprietary |
| 27 | Claude Opus 4.8 | anthropic | 1463.5440371863758 | 12806 | Proprietary |
| 28 | Claude Sonnet 5.5 (xHigh) | anthropic | 1462.7229129184934 | 3081 | Proprietary |
| 29 | Claude Opus 4.5 (20251101) | anthropic | 1461.3036779863744 | 11380 | Proprietary |
| 30 | Kimi K3 (Max) | moonshot | 1460.509744971636 | 8383 | Kimi K3 license |

## 33. LMArena 文本·风格控制·英语(English)

- category_id: `arena_text_style_control_english`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1524.901214969802 | 7066 | Proprietary |
| 2 | Gemini 4 Carbon (High) | google | 1523.506397006921 | 1575 | Proprietary |
| 3 | Muse Wonder (Max) | meta | 1518.8473048086644 | 4361 | Proprietary |
| 4 | Claude Opus 5.5 (High) | anthropic | 1515.3286438428354 | 5556 | Proprietary |
| 5 | Claude Opus 4.6 (High) | anthropic | 1513.564128336719 | 37341 | Proprietary |
| 6 | Claude Fable 5 (High) | anthropic | 1511.908723303552 | 19694 | Proprietary |
| 7 | Claude Opus 4.7 (High) | anthropic | 1509.701399394723 | 30128 | Proprietary |
| 8 | Claude Opus 4.6 | anthropic | 1506.5733507877294 | 40051 | Proprietary |
| 9 | Claude Fable 5.1 (Max) | anthropic | 1502.6105847124031 | 7856 | Proprietary |
| 10 | Muse Spark 1.3 (Max) | meta | 1500.4640632787527 | 9911 | Proprietary |
| 11 | Gemini 3.8 Flash (High) | google | 1500.332012623432 | 23144 | Proprietary |
| 12 | Claude Opus 4.7 | anthropic | 1500.0877764244283 | 30471 | Proprietary |
| 13 | Muse Spark | meta | 1496.334215174998 | 6669 | Proprietary |
| 14 | GPT-6.1 Sol (Max) | openai | 1493.9393967477918 | 4693 | Proprietary |
| 15 | Claude Opus 5 (High) | anthropic | 1493.72628789402 | 30510 | Proprietary |
| 16 | Kimi K3 (Max) | moonshot | 1493.3515544798115 | 15247 | Kimi K3 license |
| 17 | Muse Spark 1.2 (xHigh) | meta | 1493.3205331628506 | 5594 | Proprietary |
| 18 | MiMo-V2.6-Pro | xiaomi | 1493.3072870973942 | 1536 | MIT |
| 19 | Claude Opus 5 (Max) | anthropic | 1492.8197532558993 | 14635 | Proprietary |
| 20 | Qwen3.8-Max | alibaba | 1491.2888897146909 | 13451 | Proprietary |
| 21 | GLM-5.3 (Max) | zai | 1491.0169990750915 | 12156 | MIT |
| 22 | Claude Opus 4.8 (High) | anthropic | 1490.1411645811331 | 28017 | Proprietary |
| 23 | Gemini 3.1 Pro Preview | google | 1490.09331309021 | 58579 | Proprietary |
| 24 | GPT-5.6 Sol (xHigh) | openai | 1489.9710002721686 | 17973 | Proprietary |
| 25 | Muse Spark 1.1 | meta | 1489.79535117473 | 18851 | Proprietary |
| 26 | Gemini 3 Pro | google | 1487.4711054427235 | 16929 | Proprietary |
| 27 | Gemini 3.7 Flash (High) | google | 1486.3034046623743 | 13593 | Proprietary |
| 28 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1486.0980967031514 | 5132 | MIT |
| 29 | Gemini 3.6 Flash (High) | google | 1485.994716132409 | 15169 | Proprietary |
| 30 | GPT-6 Astra (Max) | openai | 1485.0636397278872 | 7102 | Proprietary |

## 34. LMArena 文本·风格控制·去并列(Exclude Ties)

- category_id: `arena_text_style_control_exclude_ties`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=exclude_ties, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1551.2455814632372 | 3451 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1548.2518988778788 | 13969 | Proprietary |
| 3 | Muse Wonder (Max) | meta | 1536.0981281552968 | 8312 | Proprietary |
| 4 | Claude Opus 5.5 (High) | anthropic | 1524.5800709987948 | 11119 | Proprietary |
| 5 | Claude Fable 5 (High) | anthropic | 1523.2430154246513 | 35210 | Proprietary |
| 6 | Claude Opus 4.6 (High) | anthropic | 1522.153141761251 | 65230 | Proprietary |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1522.0274095256063 | 14871 | Proprietary |
| 8 | Claude Opus 4.7 (High) | anthropic | 1518.6432392976062 | 49546 | Proprietary |
| 9 | Gemini 3.8 Flash (High) | google | 1515.505459977829 | 44646 | Proprietary |
| 10 | Claude Opus 4.6 | anthropic | 1514.895741751454 | 68733 | Proprietary |
| 11 | Muse Spark 1.3 (Max) | meta | 1512.9266700694857 | 19040 | Proprietary |
| 12 | Muse Spark 1.2 (xHigh) | meta | 1509.5438626187101 | 10766 | Proprietary |
| 13 | Claude Opus 4.7 | anthropic | 1508.2788424432265 | 50587 | Proprietary |
| 14 | Muse Spark 1.1 | meta | 1505.5621556135393 | 34794 | Proprietary |
| 15 | Claude Opus 5 (High) | anthropic | 1504.8602747564487 | 57331 | Proprietary |
| 16 | Gemini 3.7 Flash (High) | google | 1503.3731060919872 | 25776 | Proprietary |
| 17 | Claude Opus 5 (Max) | anthropic | 1503.3640433152782 | 27734 | Proprietary |
| 18 | Muse Spark | meta | 1502.315267809117 | 10699 | Proprietary |
| 19 | Kimi K3 (Max) | moonshot | 1502.0039672857815 | 30213 | Kimi K3 license |
| 20 | Gemini 3.1 Pro Preview | google | 1501.3351175113603 | 101068 | Proprietary |
| 21 | Gemini 3 Pro | google | 1501.3332836993518 | 30170 | Proprietary |
| 22 | GPT-5.6 Sol (xHigh) | openai | 1500.8038403518426 | 33978 | Proprietary |
| 23 | GPT-6.1 Sol (Max) | openai | 1496.7852593342209 | 9216 | Proprietary |
| 24 | Qwen3.8-Max | alibaba | 1496.4014244473124 | 26692 | Proprietary |
| 25 | Gemini 3.6 Flash (High) | google | 1494.8130152461654 | 26976 | Proprietary |
| 26 | Claude Opus 4.8 (High) | anthropic | 1493.9001856637615 | 48226 | Proprietary |
| 27 | GLM-5.3 (Max) | zai | 1492.1543008888152 | 22872 | MIT |
| 28 | GPT-5.5 (High) | openai | 1492.0415113044578 | 52621 | Proprietary |
| 29 | MiMo-V2.6-Pro | xiaomi | 1488.4767925858164 | 3071 | MIT |
| 30 | GPT-6 Astra (Max) | openai | 1487.7547629362725 | 13439 | Proprietary |

## 35. LMArena 文本·风格控制·专家级(Expert)

- category_id: `arena_text_style_control_expert`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=expert, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 369 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1571.9607946990407 | 439 | Proprietary |
| 2 | Claude Fable 5 (High) | anthropic | 1550.6473451622378 | 5140 | Proprietary |
| 3 | Gemini 4 Argon (High) | google | 1546.383805188273 | 1929 | Proprietary |
| 4 | Claude Opus 4.6 (High) | anthropic | 1544.0837774221225 | 7784 | Proprietary |
| 5 | Claude Opus 5.5 (High) | anthropic | 1540.8458251098627 | 1518 | Proprietary |
| 6 | Claude Opus 5 (High) | anthropic | 1537.5482230139305 | 8333 | Proprietary |
| 7 | Claude Opus 4.7 (High) | anthropic | 1534.0434348214526 | 6893 | Proprietary |
| 8 | Claude Opus 4.6 | anthropic | 1533.9108332237704 | 9283 | Proprietary |
| 9 | Claude Opus 4.7 | anthropic | 1533.695029031248 | 7069 | Proprietary |
| 10 | GPT-5.6 Sol (xHigh) | openai | 1532.159843715212 | 5003 | Proprietary |
| 11 | Claude Fable 5.1 (Max) | anthropic | 1531.781595659646 | 1748 | Proprietary |
| 12 | Claude Opus 5 (Max) | anthropic | 1531.0001884105795 | 3859 | Proprietary |
| 13 | Kimi K3 (Max) | moonshot | 1530.2647648219604 | 3694 | Kimi K3 license |
| 14 | Muse Wonder (Max) | meta | 1528.528340756789 | 1174 | Proprietary |
| 15 | MiMo-V2.6-Pro | xiaomi | 1527.6977928763192 | 468 | MIT |
| 16 | Gemini 3.8 Flash (High) | google | 1527.028753942092 | 6832 | Proprietary |
| 17 | Claude Opus 4.8 (High) | anthropic | 1525.7810100314973 | 7054 | Proprietary |
| 18 | Muse Spark 1.3 (Max) | meta | 1523.242602611006 | 2743 | Proprietary |
| 19 | GPT-6.1 Sol (Max) | openai | 1522.9031456027603 | 1162 | Proprietary |
| 20 | GLM-5.3 (Max) | zai | 1522.562624778472 | 2956 | MIT |
| 21 | GPT-6 Astra (Max) | openai | 1518.6064592386097 | 1721 | Proprietary |
| 22 | Gemini 3.7 Flash (High) | google | 1518.503432329511 | 3909 | Proprietary |
| 23 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1516.041870159826 | 1518 | MIT |
| 24 | Claude Sonnet 5.5 (xHigh) | anthropic | 1516.001165466801 | 1337 | Proprietary |
| 25 | Claude Opus 4.8 | anthropic | 1514.5551493282314 | 7401 | Proprietary |
| 26 | GPT-5.4 (High) | openai | 1513.7933431350514 | 6354 | Proprietary |
| 27 | GPT-5.5 (High) | openai | 1512.2509616019017 | 7375 | Proprietary |
| 28 | Qwen3.8-Max | alibaba | 1510.975712582001 | 3861 | Proprietary |
| 29 | GLM-5.3-Flash | zai | 1510.3851185882256 | 5069 | MIT |
| 30 | GPT-5.5 | openai | 1509.9810332455024 | 7668 | Proprietary |

## 36. LMArena 文本·风格控制·法语(French)

- category_id: `arena_text_style_control_french`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=french, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 301 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1553.992846165018 | 720 | Proprietary |
| 2 | Claude Fable 5 (High) | anthropic | 1525.161772116437 | 1614 | Proprietary |
| 3 | Muse Spark | meta | 1519.5613685547282 | 479 | Proprietary |
| 4 | Muse Spark 1.2 (xHigh) | meta | 1517.0079307000592 | 510 | Proprietary |
| 5 | Claude Opus 4.7 (High) | anthropic | 1516.8137704797791 | 2299 | Proprietary |
| 6 | Muse Spark 1.3 (Max) | meta | 1516.0811082279174 | 862 | Proprietary |
| 7 | GLM-5.3 (Max) | zai | 1513.2186123501306 | 1071 | MIT |
| 8 | Gemini 3.6 Flash (High) | google | 1512.3759434060316 | 1159 | Proprietary |
| 9 | Muse Spark 1.1 | meta | 1511.5801998081824 | 1620 | Proprietary |
| 10 | Claude Opus 4.7 | anthropic | 1510.3939669039205 | 2378 | Proprietary |
| 11 | Claude Opus 4.6 (High) | anthropic | 1509.299928016338 | 2812 | Proprietary |
| 12 | Muse Wonder (Max) | meta | 1508.931527915588 | 443 | Proprietary |
| 13 | Claude Opus 4.8 (High) | anthropic | 1507.8584642483966 | 2200 | Proprietary |
| 14 | Claude Opus 5 (High) | anthropic | 1506.9956063949217 | 2419 | Proprietary |
| 15 | Gemini 3 Pro | google | 1506.7219859262377 | 967 | Proprietary |
| 16 | GPT-5.6 Sol (xHigh) | openai | 1506.1751988182937 | 1520 | Proprietary |
| 17 | Claude Opus 4.8 | anthropic | 1505.9015466395804 | 2250 | Proprietary |
| 18 | Claude Fable 5.1 (Max) | anthropic | 1504.636527473997 | 701 | Proprietary |
| 19 | Qwen3.8-Max | alibaba | 1503.2399087848999 | 1297 | Proprietary |
| 20 | Grok 4.20 Beta (Reasoning, 0309) | xai | 1503.054235842621 | 2220 | Proprietary |
| 21 | Gemini 3.1 Pro Preview | google | 1502.1094340155105 | 4475 | Proprietary |
| 22 | Kimi K3 (Max) | moonshot | 1501.8919467133032 | 1560 | Kimi K3 license |
| 23 | GPT-5.4 (High) | openai | 1500.8717906723236 | 2396 | Proprietary |
| 24 | Claude Opus 5.5 (High) | anthropic | 1500.0149707799137 | 516 | Proprietary |
| 25 | GPT-5.5 | openai | 1499.8468932415017 | 2515 | Proprietary |
| 26 | Gemini 3.7 Flash (High) | google | 1499.1776511821913 | 1095 | Proprietary |
| 27 | GLM-5.3-Flash | zai | 1498.8382832319212 | 1838 | MIT |
| 28 | Gemini 3.8 Flash (High) | google | 1497.6201031100663 | 2049 | Proprietary |
| 29 | GPT-6.1 Sol (Max) | openai | 1497.2451069801023 | 470 | Proprietary |
| 30 | Claude Sonnet 5.5 (xHigh) | anthropic | 1497.1446589203847 | 503 | Proprietary |

## 37. LMArena 文本·风格控制·德语(German)

- category_id: `arena_text_style_control_german`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=german, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 320 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1554.8787046677005 | 266 | Proprietary |
| 2 | Gemini 3 Pro | google | 1521.1431762801737 | 812 | Proprietary |
| 3 | Gemini 3.7 Flash (High) | google | 1513.4800169850334 | 518 | Proprietary |
| 4 | Muse Spark | meta | 1512.0115975673623 | 236 | Proprietary |
| 5 | GLM-5.3 (Max) | zai | 1510.5397034605119 | 464 | MIT |
| 6 | Muse Spark 1.3 (Max) | meta | 1508.6583937745083 | 375 | Proprietary |
| 7 | Claude Opus 4.6 (High) | anthropic | 1508.0605267564122 | 1361 | Proprietary |
| 8 | Claude Opus 4.7 (High) | anthropic | 1505.939153501961 | 1025 | Proprietary |
| 9 | GPT-5.6 Sol (xHigh) | openai | 1504.9517770856362 | 713 | Proprietary |
| 10 | Claude Opus 5 (Max) | anthropic | 1503.2235868341847 | 640 | Proprietary |
| 11 | Claude Opus 5.5 (High) | anthropic | 1500.8734693941358 | 213 | Proprietary |
| 12 | Gemini 3 Flash | google | 1499.4954096288172 | 573 | Proprietary |
| 13 | Kimi K3 (Max) | moonshot | 1499.489655631976 | 781 | Kimi K3 license |
| 14 | Claude Fable 5 (High) | anthropic | 1498.3373963156566 | 727 | Proprietary |
| 15 | Gemini 3.8 Flash (High) | google | 1497.283988451795 | 909 | Proprietary |
| 16 | Claude Opus 4.7 | anthropic | 1496.926362040589 | 1046 | Proprietary |
| 17 | GPT-6 Astra (Max) | openai | 1494.499042007594 | 277 | Proprietary |
| 18 | Gemini 3.1 Pro Preview | google | 1494.4916942874024 | 2238 | Proprietary |
| 19 | Claude Opus 4.6 | anthropic | 1493.8575524005248 | 1420 | Proprietary |
| 20 | Claude Fable 5.1 (Max) | anthropic | 1493.0833176389995 | 355 | Proprietary |
| 21 | Gemini 3.5 Flash (Medium) | google | 1491.453444994499 | 761 | Proprietary |
| 22 | Claude Opus 4.8 (High) | anthropic | 1491.396763944022 | 1086 | Proprietary |
| 23 | GPT-5.5 | openai | 1491.3551594413705 | 1115 | Proprietary |
| 24 | Muse Spark 1.2 (xHigh) | meta | 1489.291404894259 | 216 | Proprietary |
| 25 | Grok 4.20 Beta 1 | xai | 1488.9384671002388 | 443 | Proprietary |
| 26 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1488.148310299373 | 252 | MIT |
| 27 | Claude Opus 5 (High) | anthropic | 1487.7186918211423 | 1194 | Proprietary |
| 28 | Gemini 3.5 Flash (High) | google | 1484.1973867529116 | 773 | Proprietary |
| 29 | Gemini 3.6 Flash (High) | google | 1483.6099012097545 | 593 | Proprietary |
| 30 | Muse Spark 1.1 | meta | 1481.769459749594 | 861 | Proprietary |

## 38. LMArena 文本·风格控制·难题(Hard Prompts)

- category_id: `arena_text_style_control_hard_prompts`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=hard_prompts, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1547.0806853761146 | 2815 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1545.8680686397602 | 11788 | Proprietary |
| 3 | Muse Wonder (Max) | meta | 1533.2982790864116 | 7153 | Proprietary |
| 4 | Claude Opus 5.5 (High) | anthropic | 1530.6908206379173 | 9364 | Proprietary |
| 5 | Claude Opus 4.6 (High) | anthropic | 1530.6852851793249 | 54422 | Proprietary |
| 6 | Claude Fable 5 (High) | anthropic | 1529.5852841426956 | 30305 | Proprietary |
| 7 | Claude Opus 4.6 | anthropic | 1526.17194115943 | 58681 | Proprietary |
| 8 | Claude Opus 4.7 (High) | anthropic | 1525.2642036683076 | 43596 | Proprietary |
| 9 | Claude Fable 5.1 (Max) | anthropic | 1522.2843414722245 | 11643 | Proprietary |
| 10 | Gemini 3.8 Flash (High) | google | 1519.4119825779717 | 38719 | Proprietary |
| 11 | Claude Opus 4.7 | anthropic | 1519.016484741377 | 44314 | Proprietary |
| 12 | Kimi K3 (Max) | moonshot | 1516.295943641842 | 26119 | Kimi K3 license |
| 13 | Claude Opus 5 (High) | anthropic | 1515.9196150469586 | 49337 | Proprietary |
| 14 | Muse Spark 1.3 (Max) | meta | 1515.9099462512966 | 16740 | Proprietary |
| 15 | Muse Spark 1.2 (xHigh) | meta | 1515.553730021434 | 9229 | Proprietary |
| 16 | Claude Opus 5 (Max) | anthropic | 1513.7454897544133 | 23643 | Proprietary |
| 17 | Claude Opus 4.8 (High) | anthropic | 1513.0381321368216 | 42553 | Proprietary |
| 18 | GPT-5.6 Sol (xHigh) | openai | 1510.9073078247793 | 29257 | Proprietary |
| 19 | Muse Spark 1.1 | meta | 1510.489085108654 | 30864 | Proprietary |
| 20 | Gemini 3.7 Flash (High) | google | 1509.4803900640582 | 22428 | Proprietary |
| 21 | GPT-6.1 Sol (Max) | openai | 1507.9375653294483 | 7529 | Proprietary |
| 22 | Gemini 3.1 Pro Preview | google | 1507.3973904193745 | 87329 | Proprietary |
| 23 | GLM-5.3 (Max) | zai | 1506.6752768629253 | 19359 | MIT |
| 24 | Muse Spark | meta | 1505.8931401675811 | 9142 | Proprietary |
| 25 | Claude Opus 4.8 | anthropic | 1505.051830095595 | 43437 | Proprietary |
| 26 | Qwen3.8-Max | alibaba | 1504.7258101968425 | 23653 | Proprietary |
| 27 | Claude Sonnet 4.6 | anthropic | 1503.1563058904512 | 46162 | Proprietary |
| 28 | MiMo-V2.6-Pro | xiaomi | 1502.697431037266 | 2706 | MIT |
| 29 | Gemini 3 Pro | google | 1502.3798957129113 | 23159 | Proprietary |
| 30 | GLM-5.3-Flash | zai | 1501.449721683708 | 31982 | MIT |

## 39. LMArena 文本·风格控制·难题·英文(Hard Prompts English)

- category_id: `arena_text_style_control_hard_prompts_english`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=hard_prompts_english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 417 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1543.8405173846938 | 4579 | Proprietary |
| 2 | Gemini 4 Carbon (High) | google | 1543.5010762456322 | 1040 | Proprietary |
| 3 | Claude Opus 5.5 (High) | anthropic | 1536.3892047991058 | 3562 | Proprietary |
| 4 | Claude Opus 4.6 (High) | anthropic | 1535.491976648822 | 24272 | Proprietary |
| 5 | Muse Wonder (Max) | meta | 1535.4697946476422 | 2841 | Proprietary |
| 6 | Claude Fable 5 (High) | anthropic | 1531.4555860917412 | 12901 | Proprietary |
| 7 | Claude Opus 4.6 | anthropic | 1530.6190964337682 | 26548 | Proprietary |
| 8 | Claude Opus 4.7 (High) | anthropic | 1528.116654776576 | 20822 | Proprietary |
| 9 | Claude Fable 5.1 (Max) | anthropic | 1521.0804624483792 | 4652 | Proprietary |
| 10 | Claude Opus 4.7 | anthropic | 1520.529446055162 | 21129 | Proprietary |
| 11 | Claude Opus 4.8 (High) | anthropic | 1517.166586640289 | 18810 | Proprietary |
| 12 | GPT-6.1 Sol (Max) | openai | 1516.9799799151858 | 2884 | Proprietary |
| 13 | Gemini 3.8 Flash (High) | google | 1516.8948711351054 | 15093 | Proprietary |
| 14 | Kimi K3 (Max) | moonshot | 1516.0090440086003 | 9847 | Kimi K3 license |
| 15 | Muse Spark 1.3 (Max) | meta | 1515.6857304452028 | 6451 | Proprietary |
| 16 | Claude Opus 5 (High) | anthropic | 1513.4137095139165 | 19830 | Proprietary |
| 17 | GLM-5.3 (Max) | zai | 1512.679640524508 | 7693 | MIT |
| 18 | Muse Spark 1.2 (xHigh) | meta | 1512.2610895687508 | 3635 | Proprietary |
| 19 | Claude Opus 5 (Max) | anthropic | 1512.0179594702986 | 9434 | Proprietary |
| 20 | GPT-5.6 Sol (xHigh) | openai | 1510.2039029033347 | 11684 | Proprietary |
| 21 | MiMo-V2.6-Pro | xiaomi | 1508.8963512162372 | 964 | MIT |
| 22 | Qwen3.8-Max | alibaba | 1508.8181786589175 | 8942 | Proprietary |
| 23 | Muse Spark | meta | 1508.1810446342126 | 4501 | Proprietary |
| 24 | GPT-6 Astra (Max) | openai | 1507.3402261658837 | 4380 | Proprietary |
| 25 | Gemini 3.1 Pro Preview | google | 1506.8415827592141 | 38961 | Proprietary |
| 26 | Claude Sonnet 4.6 | anthropic | 1506.2683299552866 | 21341 | Proprietary |
| 27 | Claude Opus 4.8 | anthropic | 1506.1763408462477 | 19516 | Proprietary |
| 28 | Claude Sonnet 5.5 (xHigh) | anthropic | 1505.7575681917483 | 3213 | Proprietary |
| 29 | Muse Spark 1.1 | meta | 1504.452017838173 | 12446 | Proprietary |
| 30 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1503.6933987186821 | 3381 | MIT |

## 40. LMArena 文本·风格控制·行业·商业/管理/金融运营

- category_id: `arena_text_style_control_industry_business_and_management_and_financial_operations`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=industry_business_and_management_and_financial_operations, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 412 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1517.8803745904356 | 3103 | Proprietary |
| 2 | Gemini 4 Carbon (High) | google | 1513.9408964929885 | 751 | Proprietary |
| 3 | Muse Wonder (Max) | meta | 1510.0741996165161 | 1926 | Proprietary |
| 4 | Claude Opus 4.7 (High) | anthropic | 1507.9704629694907 | 13010 | Proprietary |
| 5 | Muse Spark 1.2 (xHigh) | meta | 1502.0003596074512 | 2563 | Proprietary |
| 6 | Claude Fable 5 (High) | anthropic | 1501.2844675265596 | 9169 | Proprietary |
| 7 | Claude Opus 4.6 (High) | anthropic | 1499.7048638738997 | 16699 | Proprietary |
| 8 | Claude Opus 4.6 | anthropic | 1499.216659462798 | 17749 | Proprietary |
| 9 | Muse Spark 1.3 (Max) | meta | 1496.7282909736418 | 4627 | Proprietary |
| 10 | Claude Opus 4.7 | anthropic | 1495.0053003056742 | 13217 | Proprietary |
| 11 | Claude Opus 5.5 (High) | anthropic | 1494.6001178046731 | 2624 | Proprietary |
| 12 | Muse Spark 1.1 | meta | 1490.0320295511415 | 8885 | Proprietary |
| 13 | GPT-5.5 (High) | openai | 1490.0211960123934 | 13688 | Proprietary |
| 14 | Muse Spark | meta | 1489.2579030039428 | 2862 | Proprietary |
| 15 | Claude Opus 4.8 (High) | anthropic | 1488.1982400090087 | 12761 | Proprietary |
| 16 | Gemini 3.8 Flash (High) | google | 1487.7568672647867 | 10678 | Proprietary |
| 17 | Claude Fable 5.1 (Max) | anthropic | 1487.5539756322491 | 3547 | Proprietary |
| 18 | Kimi K3 (Max) | moonshot | 1487.535400269394 | 7588 | Kimi K3 license |
| 19 | GPT-5.6 Sol (xHigh) | openai | 1486.218660601411 | 8275 | Proprietary |
| 20 | Claude Opus 4.8 | anthropic | 1485.6944040110848 | 12803 | Proprietary |
| 21 | Claude Opus 5 (High) | anthropic | 1485.1975077726725 | 14115 | Proprietary |
| 22 | Gemini 3.7 Flash (High) | google | 1484.9928827830272 | 6183 | Proprietary |
| 23 | GPT-5.5 | openai | 1484.8459771875541 | 14065 | Proprietary |
| 24 | GPT-5.2 Chat (20260210) | openai | 1484.5715790993427 | 7002 | Proprietary |
| 25 | Claude Opus 5 (Max) | anthropic | 1482.3083862405574 | 6793 | Proprietary |
| 26 | Qwen3.8-Max | alibaba | 1482.1738040810196 | 6579 | Proprietary |
| 27 | GPT-5.4 (High) | openai | 1481.801658449036 | 13070 | Proprietary |
| 28 | GPT-6.1 Sol (Max) | openai | 1481.5282555255535 | 2039 | Proprietary |
| 29 | Claude Sonnet 4.6 | anthropic | 1481.2691946180357 | 14044 | Proprietary |
| 30 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1477.739987540324 | 2452 | MIT |

## 41. LMArena 文本·风格控制·行业·娱乐/体育/传媒

- category_id: `arena_text_style_control_industry_entertainment_and_sports_and_media`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=industry_entertainment_and_sports_and_media, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 417 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1516.9787581545372 | 4987 | Proprietary |
| 2 | Gemini 4 Carbon (High) | google | 1509.0915348672859 | 1236 | Proprietary |
| 3 | Claude Opus 5.5 (High) | anthropic | 1496.6606216220553 | 4060 | Proprietary |
| 4 | Claude Fable 5 (High) | anthropic | 1493.7835053255071 | 12245 | Proprietary |
| 5 | Muse Wonder (Max) | meta | 1491.1011734568635 | 3002 | Proprietary |
| 6 | Claude Opus 4.6 (High) | anthropic | 1491.0992590411852 | 19482 | Proprietary |
| 7 | Gemini 3.8 Flash (High) | google | 1480.805522886834 | 16031 | Proprietary |
| 8 | Claude Opus 4.7 (High) | anthropic | 1480.3766890030522 | 15096 | Proprietary |
| 9 | Claude Fable 5.1 (Max) | anthropic | 1479.8667335522744 | 5108 | Proprietary |
| 10 | Claude Opus 4.6 | anthropic | 1475.7916994285 | 20374 | Proprietary |
| 11 | Gemini 3.7 Flash (High) | google | 1474.8501469872892 | 9203 | Proprietary |
| 12 | Claude Opus 4.7 | anthropic | 1472.7904840043018 | 15507 | Proprietary |
| 13 | GPT-5.6 Sol (xHigh) | openai | 1470.0165391308676 | 11573 | Proprietary |
| 14 | Gemini 3.1 Pro Preview | google | 1469.4039265972349 | 31357 | Proprietary |
| 15 | Gemini 3 Pro | google | 1469.092666796097 | 7897 | Proprietary |
| 16 | Claude Opus 5 (High) | anthropic | 1463.622737906444 | 20247 | Proprietary |
| 17 | Muse Spark 1.3 (Max) | meta | 1463.6033955402215 | 6698 | Proprietary |
| 18 | Qwen3.8-Max | alibaba | 1462.9478810808903 | 9105 | Proprietary |
| 19 | Claude Opus 5 (Max) | anthropic | 1462.1300446377825 | 9872 | Proprietary |
| 20 | Muse Spark | meta | 1461.48868018659 | 2632 | Proprietary |
| 21 | Claude Opus 4.8 (High) | anthropic | 1460.9678300571443 | 16205 | Proprietary |
| 22 | Gemini 3.6 Flash (High) | google | 1460.5212829149737 | 9301 | Proprietary |
| 23 | Kimi K3 (Max) | moonshot | 1459.0393233350555 | 10170 | Kimi K3 license |
| 24 | Gemini 3.5 Flash (Medium) | google | 1457.53770878088 | 12079 | Proprietary |
| 25 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1456.2663354132442 | 6920 | Proprietary |
| 26 | GPT-6 Astra (Max) | openai | 1455.7019434780711 | 4634 | Proprietary |
| 27 | Claude Sonnet 5.5 (xHigh) | anthropic | 1454.7892762952918 | 3546 | Proprietary |
| 28 | Gemini 3.5 Flash (High) | google | 1454.4582290979738 | 11896 | Proprietary |
| 29 | Claude Opus 4.5 (20251101) | anthropic | 1454.34317371163 | 14052 | Proprietary |
| 30 | Claude Opus 4.8 | anthropic | 1454.177596128521 | 16042 | Proprietary |

## 42. LMArena 文本·风格控制·行业·法律与政府

- category_id: `arena_text_style_control_industry_legal_and_government`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=industry_legal_and_government, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 392 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1529.9607106235233 | 297 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1526.349464664571 | 1481 | Proprietary |
| 3 | Muse Wonder (Max) | meta | 1519.564402397887 | 926 | Proprietary |
| 4 | Muse Spark 1.2 (xHigh) | meta | 1514.1285332814687 | 1115 | Proprietary |
| 5 | Claude Fable 5 (High) | anthropic | 1510.9550709799526 | 3888 | Proprietary |
| 6 | Claude Opus 4.7 (High) | anthropic | 1510.7873221545794 | 5243 | Proprietary |
| 7 | Claude Opus 4.6 (High) | anthropic | 1509.1392387161486 | 6980 | Proprietary |
| 8 | GPT-6.1 Sol (Max) | openai | 1508.0631840216456 | 1008 | Proprietary |
| 9 | Claude Opus 5.5 (High) | anthropic | 1507.2330666503901 | 1205 | Proprietary |
| 10 | Kimi K3 (Max) | moonshot | 1507.1423813745394 | 3163 | Kimi K3 license |
| 11 | Claude Opus 4.6 | anthropic | 1507.0502936551143 | 7210 | Proprietary |
| 12 | Muse Spark 1.3 (Max) | meta | 1502.038894007694 | 2129 | Proprietary |
| 13 | Claude Opus 5 (Max) | anthropic | 1501.354523747719 | 3139 | Proprietary |
| 14 | Gemini 3 Pro | google | 1501.125306247342 | 3029 | Proprietary |
| 15 | Muse Spark | meta | 1500.3088854755492 | 1020 | Proprietary |
| 16 | Claude Opus 5 (High) | anthropic | 1499.6435672266136 | 6407 | Proprietary |
| 17 | Gemini 3.1 Pro Preview | google | 1497.8491401680917 | 11049 | Proprietary |
| 18 | Claude Opus 4.8 | anthropic | 1497.5692170935101 | 5519 | Proprietary |
| 19 | GPT-5.6 Sol (xHigh) | openai | 1496.689305925381 | 3777 | Proprietary |
| 20 | Muse Spark 1.1 | meta | 1496.3691396446152 | 4004 | Proprietary |
| 21 | Gemini 3.8 Flash (High) | google | 1496.132367567245 | 5057 | Proprietary |
| 22 | GPT-5.5 (High) | openai | 1495.8099477503356 | 5612 | Proprietary |
| 23 | Claude Opus 4.8 (High) | anthropic | 1495.049578683495 | 5441 | Proprietary |
| 24 | Gemini 3.7 Flash (High) | google | 1494.9013058144117 | 2859 | Proprietary |
| 25 | Claude Opus 4.7 | anthropic | 1494.7722123900282 | 5430 | Proprietary |
| 26 | Claude Fable 5.1 (Max) | anthropic | 1494.3629754575938 | 1617 | Proprietary |
| 27 | GLM-5.2 (Max) | zai | 1493.8535520887156 | 4459 | MIT |
| 28 | Qwen3.8-Max | alibaba | 1490.464232532825 | 2659 | Proprietary |
| 29 | GPT-5.4 (High) | openai | 1490.051837086402 | 5233 | Proprietary |
| 30 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1486.9503911625814 | 2777 | Proprietary |

## 43. LMArena 文本·风格控制·行业·生命/物理/社会科学

- category_id: `arena_text_style_control_industry_life_and_physical_and_social_science`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=industry_life_and_physical_and_social_science, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 417 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1536.1714696785364 | 2996 | Proprietary |
| 2 | Claude Opus 4.6 (High) | anthropic | 1526.828638235352 | 14204 | Proprietary |
| 3 | Claude Fable 5 (High) | anthropic | 1525.6680107663879 | 7563 | Proprietary |
| 4 | Muse Wonder (Max) | meta | 1525.5907013167434 | 1831 | Proprietary |
| 5 | Claude Opus 4.7 (High) | anthropic | 1525.3974114924085 | 11032 | Proprietary |
| 6 | Gemini 4 Carbon (High) | google | 1523.5682577158261 | 667 | Proprietary |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1523.5209302398605 | 3299 | Proprietary |
| 8 | Kimi K3 (Max) | moonshot | 1522.6516743610312 | 6337 | Kimi K3 license |
| 9 | Gemini 3.8 Flash (High) | google | 1519.3352799202353 | 9845 | Proprietary |
| 10 | Claude Opus 5.5 (High) | anthropic | 1518.6326933909468 | 2470 | Proprietary |
| 11 | Claude Opus 4.6 | anthropic | 1518.2152870965713 | 15009 | Proprietary |
| 12 | Claude Opus 5 (Max) | anthropic | 1515.6140027907365 | 6142 | Proprietary |
| 13 | Qwen3.8-Max | alibaba | 1514.481872349571 | 5559 | Proprietary |
| 14 | Muse Spark 1.3 (Max) | meta | 1514.1091769279737 | 4148 | Proprietary |
| 15 | Claude Opus 4.7 | anthropic | 1513.4895962616968 | 11180 | Proprietary |
| 16 | Gemini 3.7 Flash (High) | google | 1511.7656149798056 | 5749 | Proprietary |
| 17 | Claude Opus 5 (High) | anthropic | 1509.6330969611186 | 12930 | Proprietary |
| 18 | Gemini 3.1 Pro Preview | google | 1509.4714413578095 | 22350 | Proprietary |
| 19 | Muse Spark 1.2 (xHigh) | meta | 1508.1280499188563 | 2253 | Proprietary |
| 20 | GLM-5.3 (Max) | zai | 1507.6286284406322 | 5156 | MIT |
| 21 | Claude Opus 4.8 (High) | anthropic | 1504.1444185863281 | 10459 | Proprietary |
| 22 | Muse Spark 1.1 | meta | 1501.4224382643908 | 7836 | Proprietary |
| 23 | Claude Sonnet 4.6 | anthropic | 1499.4645785360199 | 11633 | Proprietary |
| 24 | Claude Opus 4.8 | anthropic | 1499.3400062214157 | 10762 | Proprietary |
| 25 | GPT-6.1 Sol (Max) | openai | 1498.7870193263789 | 2101 | Proprietary |
| 26 | MiMo-V2.6-Pro | xiaomi | 1498.19171792 | 613 | MIT |
| 27 | GPT-5.5 (High) | openai | 1498.1183169072146 | 11596 | Proprietary |
| 28 | Gemini 3 Pro | google | 1497.671884236195 | 6955 | Proprietary |
| 29 | GLM-5.2 (Max) | zai | 1497.6624024957027 | 9195 | MIT |
| 30 | Gemini 3.5 Flash (Medium) | google | 1496.836179169197 | 7807 | Proprietary |

## 44. LMArena 文本·风格控制·行业·数学

- category_id: `arena_text_style_control_industry_mathematical`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=industry_mathematical, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 402 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1542.2362217847806 | 1122 | Proprietary |
| 2 | Claude Fable 5.1 (Max) | anthropic | 1533.1491337112552 | 1098 | Proprietary |
| 3 | Claude Opus 5 (High) | anthropic | 1531.6548003778112 | 4288 | Proprietary |
| 4 | Claude Opus 5.5 (High) | anthropic | 1526.792222538536 | 836 | Proprietary |
| 5 | GPT-6.1 Sol (Max) | openai | 1525.5066052054894 | 677 | Proprietary |
| 6 | Claude Opus 5 (Max) | anthropic | 1524.2107733528778 | 2065 | Proprietary |
| 7 | Claude Opus 4.6 (High) | anthropic | 1523.823786466645 | 4449 | Proprietary |
| 8 | Gemini 4 Carbon (High) | google | 1521.512510303798 | 241 | Proprietary |
| 9 | Claude Fable 5 (High) | anthropic | 1520.7077000590011 | 2702 | Proprietary |
| 10 | Claude Opus 4.7 (High) | anthropic | 1514.437794270317 | 3653 | Proprietary |
| 11 | Gemini 3.8 Flash (High) | google | 1512.1227013618832 | 3518 | Proprietary |
| 12 | Kimi K3 (Max) | moonshot | 1511.4051372384552 | 2144 | Kimi K3 license |
| 13 | Claude Opus 4.6 | anthropic | 1511.379220487329 | 5094 | Proprietary |
| 14 | GPT-5.6 Sol (xHigh) | openai | 1511.3569622534762 | 2519 | Proprietary |
| 15 | Muse Wonder (Max) | meta | 1508.8596224280018 | 648 | Proprietary |
| 16 | GPT-6 Astra (Max) | openai | 1508.2135710768966 | 1029 | Proprietary |
| 17 | Claude Sonnet 5.5 (xHigh) | anthropic | 1507.854191131252 | 681 | Proprietary |
| 18 | MiMo-V2.6-Pro | xiaomi | 1506.0572077430215 | 232 | MIT |
| 19 | Claude Opus 4.8 (High) | anthropic | 1505.357194257579 | 3474 | Proprietary |
| 20 | GPT-5.5 (High) | openai | 1505.1869182658606 | 3969 | Proprietary |
| 21 | GLM-5.3 (Max) | zai | 1500.9203290292792 | 1623 | MIT |
| 22 | Muse Spark 1.3 (Max) | meta | 1500.6664538982095 | 1480 | Proprietary |
| 23 | GPT-5.5 | openai | 1499.224456933283 | 4060 | Proprietary |
| 24 | GPT-5.4 (High) | openai | 1498.175298301106 | 3544 | Proprietary |
| 25 | Claude Opus 4.7 | anthropic | 1497.6843225858843 | 3858 | Proprietary |
| 26 | Muse Spark 1.1 | meta | 1496.8716952759453 | 2689 | Proprietary |
| 27 | Gemini 3.7 Flash (High) | google | 1496.2877247611952 | 2115 | Proprietary |
| 28 | Qwen3.8-Max | alibaba | 1494.1823045423532 | 2082 | Proprietary |
| 29 | GLM-5.2 (Max) | zai | 1493.782802758806 | 2995 | MIT |
| 30 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1492.8895573173959 | 879 | MIT |

## 45. LMArena 文本·风格控制·行业·医疗健康

- category_id: `arena_text_style_control_industry_medicine_and_healthcare`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=industry_medicine_and_healthcare, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 390 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1530.7667586016103 | 1234 | Proprietary |
| 2 | Claude Fable 5.1 (Max) | anthropic | 1526.788628686762 | 1492 | Proprietary |
| 3 | Muse Wonder (Max) | meta | 1521.0598959378228 | 756 | Proprietary |
| 4 | Claude Opus 4.7 (High) | anthropic | 1517.32804436343 | 4943 | Proprietary |
| 5 | Claude Opus 4.6 (High) | anthropic | 1517.1554442946249 | 6432 | Proprietary |
| 6 | Qwen3.8-Max | alibaba | 1516.912326029808 | 2348 | Proprietary |
| 7 | Kimi K3 (Max) | moonshot | 1513.7406679383214 | 2732 | Kimi K3 license |
| 8 | Claude Opus 5 (Max) | anthropic | 1513.3242059792037 | 2775 | Proprietary |
| 9 | Claude Opus 4.7 | anthropic | 1512.1602188658105 | 4986 | Proprietary |
| 10 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1511.827638608287 | 942 | MIT |
| 11 | Gemini 4 Carbon (High) | google | 1510.9426650635078 | 293 | Proprietary |
| 12 | Claude Opus 4.6 | anthropic | 1510.7205226763717 | 6699 | Proprietary |
| 13 | Gemini 3 Pro | google | 1509.6045208985975 | 2659 | Proprietary |
| 14 | Claude Opus 5.5 (High) | anthropic | 1508.643577584588 | 998 | Proprietary |
| 15 | Gemini 3.8 Flash (High) | google | 1507.2479722504593 | 4128 | Proprietary |
| 16 | Claude Fable 5 (High) | anthropic | 1506.7246070149533 | 3318 | Proprietary |
| 17 | Gemini 3.7 Flash (High) | google | 1505.992642287605 | 2482 | Proprietary |
| 18 | Gemini 3.1 Pro Preview | google | 1504.4600739007858 | 10029 | Proprietary |
| 19 | Claude Opus 5 (High) | anthropic | 1504.3821201476026 | 5630 | Proprietary |
| 20 | Muse Spark 1.3 (Max) | meta | 1502.9789957181497 | 1741 | Proprietary |
| 21 | Muse Spark 1.2 (xHigh) | meta | 1501.231763018732 | 971 | Proprietary |
| 22 | Claude Opus 4.8 (High) | anthropic | 1500.1941274229473 | 4778 | Proprietary |
| 23 | Grok 4.1 (Thinking) | xai | 1499.4868170820778 | 4466 | Proprietary |
| 24 | GLM-5.3 (Max) | zai | 1499.2957267264305 | 2288 | MIT |
| 25 | Muse Spark 1.1 | meta | 1499.1236416334207 | 3435 | Proprietary |
| 26 | Muse Spark | meta | 1497.4000170487022 | 987 | Proprietary |
| 27 | Grok 4.20 Beta 1 | xai | 1497.1346294825044 | 2012 | Proprietary |
| 28 | GPT-5.2 Chat (20260210) | openai | 1497.0465160288736 | 2596 | Proprietary |
| 29 | Claude Opus 4.8 | anthropic | 1496.9969677265453 | 4764 | Proprietary |
| 30 | ERNIE 5.1 | baidu | 1493.642977502265 | 2902 | Proprietary |

## 46. LMArena 文本·风格控制·行业·软件与 IT 服务

- category_id: `arena_text_style_control_industry_software_and_it_services`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=industry_software_and_it_services, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1550.0209223159977 | 1661 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1548.9028937256212 | 6588 | Proprietary |
| 3 | Muse Wonder (Max) | meta | 1541.8480678685964 | 4107 | Proprietary |
| 4 | Claude Opus 4.7 (High) | anthropic | 1540.4869904079242 | 26151 | Proprietary |
| 5 | Claude Fable 5 (High) | anthropic | 1537.9673535994816 | 17246 | Proprietary |
| 6 | Claude Opus 4.6 (High) | anthropic | 1537.3247286192925 | 32370 | Proprietary |
| 7 | Claude Opus 5.5 (High) | anthropic | 1534.9864256234816 | 5097 | Proprietary |
| 8 | Claude Opus 4.6 | anthropic | 1534.4536095654087 | 35189 | Proprietary |
| 9 | Muse Spark 1.2 (xHigh) | meta | 1533.7055572014676 | 5391 | Proprietary |
| 10 | GPT-6.1 Sol (Max) | openai | 1531.5684893612847 | 4379 | Proprietary |
| 11 | Claude Opus 4.7 | anthropic | 1530.6076732449646 | 26477 | Proprietary |
| 12 | MiMo-V2.6-Pro | xiaomi | 1526.9058854420343 | 1688 | MIT |
| 13 | Claude Fable 5.1 (Max) | anthropic | 1526.700141502658 | 6549 | Proprietary |
| 14 | GPT-6 Astra (Max) | openai | 1526.1524112351801 | 6489 | Proprietary |
| 15 | Muse Spark 1.3 (Max) | meta | 1525.8576952522533 | 9612 | Proprietary |
| 16 | Muse Spark 1.1 | meta | 1525.3748380529307 | 18057 | Proprietary |
| 17 | Claude Opus 5 (High) | anthropic | 1523.4292889674525 | 27974 | Proprietary |
| 18 | Kimi K3 (Max) | moonshot | 1523.227008907451 | 15425 | Kimi K3 license |
| 19 | Claude Opus 4.8 (High) | anthropic | 1523.0918318070662 | 25138 | Proprietary |
| 20 | Muse Spark | meta | 1522.4248892390287 | 5552 | Proprietary |
| 21 | GPT-5.6 Sol (xHigh) | openai | 1522.0739577702725 | 17347 | Proprietary |
| 22 | Gemini 3.8 Flash (High) | google | 1521.5319344840116 | 22275 | Proprietary |
| 23 | Claude Opus 5 (Max) | anthropic | 1518.5649433906206 | 13264 | Proprietary |
| 24 | Claude Opus 4.8 | anthropic | 1517.3042351100173 | 25783 | Proprietary |
| 25 | GLM-5.3-Flash | zai | 1515.7912465385898 | 18749 | MIT |
| 26 | GLM-5.3 (Max) | zai | 1515.001367002692 | 11173 | MIT |
| 27 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1514.5869515443806 | 5493 | MIT |
| 28 | Claude Sonnet 4.6 | anthropic | 1514.323642971096 | 27725 | Proprietary |
| 29 | Qwen3.8-Max | alibaba | 1513.1306524079298 | 14059 | Proprietary |
| 30 | Gemini 3.7 Flash (High) | google | 1512.6974823747935 | 13155 | Proprietary |

## 47. LMArena 文本·风格控制·行业·写作/文学/语言

- category_id: `arena_text_style_control_industry_writing_and_literature_and_language`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=industry_writing_and_literature_and_language, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 418 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1528.980727123054 | 1330 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1527.246819707174 | 5518 | Proprietary |
| 3 | Claude Opus 5.5 (High) | anthropic | 1516.959607957035 | 4518 | Proprietary |
| 4 | Claude Fable 5 (High) | anthropic | 1508.2524095072708 | 13162 | Proprietary |
| 5 | Claude Opus 4.6 (High) | anthropic | 1499.831758409583 | 22320 | Proprietary |
| 6 | Muse Wonder (Max) | meta | 1499.4357562521438 | 3364 | Proprietary |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1496.834223537727 | 5814 | Proprietary |
| 8 | Claude Opus 4.7 (High) | anthropic | 1496.811634860435 | 16535 | Proprietary |
| 9 | Gemini 3.8 Flash (High) | google | 1492.9409194145915 | 17308 | Proprietary |
| 10 | Gemini 3.7 Flash (High) | google | 1489.631000631384 | 9682 | Proprietary |
| 11 | Claude Opus 4.6 | anthropic | 1489.0707363528247 | 22708 | Proprietary |
| 12 | Claude Opus 4.7 | anthropic | 1483.0468229719995 | 16949 | Proprietary |
| 13 | GPT-5.6 Sol (xHigh) | openai | 1482.777982808408 | 12399 | Proprietary |
| 14 | Gemini 3.1 Pro Preview | google | 1482.111924983906 | 34587 | Proprietary |
| 15 | Gemini 3 Pro | google | 1481.2511731465834 | 9560 | Proprietary |
| 16 | Claude Opus 5 (High) | anthropic | 1481.1189827427147 | 21750 | Proprietary |
| 17 | Claude Opus 5 (Max) | anthropic | 1480.7542255138649 | 10706 | Proprietary |
| 18 | Muse Spark 1.3 (Max) | meta | 1478.0948576944836 | 7343 | Proprietary |
| 19 | Claude Opus 4.8 (High) | anthropic | 1476.0082483202318 | 17270 | Proprietary |
| 20 | Gemini 3.5 Flash (High) | google | 1474.65008677593 | 12658 | Proprietary |
| 21 | Qwen3.8-Max | alibaba | 1474.5856216115542 | 9643 | Proprietary |
| 22 | Kimi K3 (Max) | moonshot | 1474.2364050155982 | 11077 | Kimi K3 license |
| 23 | Gemini 3.6 Flash (High) | google | 1474.0749029250258 | 9831 | Proprietary |
| 24 | Gemini 3.5 Flash (Medium) | google | 1472.5102061115979 | 12825 | Proprietary |
| 25 | GPT-6.1 Sol (Max) | openai | 1470.4273806895271 | 3598 | Proprietary |
| 26 | GPT-5.5 (High) | openai | 1468.9416812380302 | 18124 | Proprietary |
| 27 | Claude Sonnet 5.5 (xHigh) | anthropic | 1468.837338238732 | 3899 | Proprietary |
| 28 | GLM-5.3 (Max) | zai | 1468.3793450122014 | 8929 | MIT |
| 29 | Claude Opus 4.8 | anthropic | 1467.9049681895272 | 17416 | Proprietary |
| 30 | Claude Opus 4.5 (20251101) | anthropic | 1466.6087913031558 | 16880 | Proprietary |

## 48. LMArena 文本·风格控制·指令遵循(Instruction Following)

- category_id: `arena_text_style_control_instruction_following`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=instruction_following, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1527.6383708511428 | 6671 | Proprietary |
| 2 | Gemini 4 Carbon (High) | google | 1524.4262670034327 | 1509 | Proprietary |
| 3 | Claude Opus 5.5 (High) | anthropic | 1518.4874571933092 | 5185 | Proprietary |
| 4 | Claude Opus 4.6 (High) | anthropic | 1510.937870564648 | 27631 | Proprietary |
| 5 | Claude Fable 5 (High) | anthropic | 1508.6951713541696 | 16481 | Proprietary |
| 6 | Claude Opus 4.7 (High) | anthropic | 1502.363163750761 | 22696 | Proprietary |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1502.296169827675 | 6050 | Proprietary |
| 8 | Muse Wonder (Max) | meta | 1500.8615553756488 | 3987 | Proprietary |
| 9 | Claude Opus 4.6 | anthropic | 1497.9922319884952 | 30308 | Proprietary |
| 10 | Claude Opus 5 (High) | anthropic | 1496.271545899793 | 26817 | Proprietary |
| 11 | Claude Opus 5 (Max) | anthropic | 1493.6079924974506 | 12780 | Proprietary |
| 12 | Gemini 3.8 Flash (High) | google | 1492.8815539686345 | 21742 | Proprietary |
| 13 | Claude Opus 4.7 | anthropic | 1492.8290682845088 | 23252 | Proprietary |
| 14 | Claude Opus 4.8 (High) | anthropic | 1491.5107966526512 | 22647 | Proprietary |
| 15 | GPT-5.6 Sol (xHigh) | openai | 1490.713873738713 | 15762 | Proprietary |
| 16 | Kimi K3 (Max) | moonshot | 1489.138726532447 | 13643 | Kimi K3 license |
| 17 | Gemini 3.7 Flash (High) | google | 1485.9895687610324 | 12404 | Proprietary |
| 18 | GPT-6.1 Sol (Max) | openai | 1485.0439784210757 | 3988 | Proprietary |
| 19 | Muse Spark 1.3 (Max) | meta | 1483.6621808986915 | 9271 | Proprietary |
| 20 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1483.6442806062462 | 9872 | Proprietary |
| 21 | Claude Sonnet 5.5 (xHigh) | anthropic | 1480.9645476444598 | 4611 | Proprietary |
| 22 | GLM-5.3 (Max) | zai | 1480.2946855698754 | 10275 | MIT |
| 23 | Gemini 3.1 Pro Preview | google | 1479.7564016536564 | 46069 | Proprietary |
| 24 | Muse Spark 1.2 (xHigh) | meta | 1478.7652702950982 | 5092 | Proprietary |
| 25 | Claude Opus 4.8 | anthropic | 1478.1538174514894 | 23285 | Proprietary |
| 26 | GPT-5.5 (High) | openai | 1477.4923744074397 | 23933 | Proprietary |
| 27 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1476.458431313187 | 4920 | MIT |
| 28 | Qwen3.8-Max | alibaba | 1475.4595627316762 | 12740 | Proprietary |
| 29 | GPT-5.5 | openai | 1474.7779534623442 | 24741 | Proprietary |
| 30 | Claude Opus 4.5 (20251101) | anthropic | 1474.3743030704436 | 21790 | Proprietary |

## 49. LMArena 文本·风格控制·日语(Japanese)

- category_id: `arena_text_style_control_japanese`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=japanese, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 288 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Claude Fable 5.1 (Max) | anthropic | 1552.6076474975716 | 360 | Proprietary |
| 2 | Muse Wonder (Max) | meta | 1547.6671859264811 | 199 | Proprietary |
| 3 | Claude Opus 5.5 (High) | anthropic | 1532.9834966682351 | 245 | Proprietary |
| 4 | Gemini 4 Argon (High) | google | 1520.1565803352423 | 269 | Proprietary |
| 5 | Claude Fable 5 (High) | anthropic | 1517.4721775366133 | 689 | Proprietary |
| 6 | Gemini 3.7 Flash (High) | google | 1511.42639632688 | 568 | Proprietary |
| 7 | Kimi K3 (Max) | moonshot | 1508.0357087663156 | 766 | Kimi K3 license |
| 8 | Gemini 3.8 Flash (High) | google | 1507.5258006379363 | 1003 | Proprietary |
| 9 | Claude Opus 5 (Max) | anthropic | 1507.0838114403032 | 650 | Proprietary |
| 10 | Claude Opus 5 (High) | anthropic | 1507.063230024928 | 1258 | Proprietary |
| 11 | GPT-5.5 (High) | openai | 1505.9163813211844 | 904 | Proprietary |
| 12 | Gemini 3 Pro | google | 1503.305858676125 | 475 | Proprietary |
| 13 | Claude Opus 4.6 (High) | anthropic | 1497.852176057559 | 991 | Proprietary |
| 14 | Gemini 3.1 Pro Preview | google | 1496.4835162934796 | 1667 | Proprietary |
| 15 | GPT-5.6 Sol (xHigh) | openai | 1494.9874597477738 | 726 | Proprietary |
| 16 | Muse Spark 1.3 (Max) | meta | 1490.6029584118742 | 419 | Proprietary |
| 17 | Gemini 3 Flash | google | 1488.0492207546772 | 339 | Proprietary |
| 18 | Claude Opus 4.7 (High) | anthropic | 1487.2023264210857 | 714 | Proprietary |
| 19 | Qwen3.5-Max-Preview | alibaba | 1483.2109734007927 | 209 | Proprietary |
| 20 | Gemini 3.5 Flash (High) | google | 1482.5846925029532 | 705 | Proprietary |
| 21 | Muse Spark 1.2 (xHigh) | meta | 1479.4479790426617 | 233 | Proprietary |
| 22 | Claude Opus 4.6 | anthropic | 1479.1430778821468 | 1040 | Proprietary |
| 23 | Gemini 3.6 Flash (High) | google | 1478.7776084586917 | 631 | Proprietary |
| 24 | GPT-5.4 (High) | openai | 1477.9165625407927 | 676 | Proprietary |
| 25 | GLM-5.3 (Max) | zai | 1477.7402352887098 | 536 | MIT |
| 26 | GPT-5.5 | openai | 1476.633256522532 | 809 | Proprietary |
| 27 | Grok 4.20 Beta 1 | xai | 1476.0507483060765 | 226 | Proprietary |
| 28 | Claude Opus 4.7 | anthropic | 1473.3028064040072 | 811 | Proprietary |
| 29 | Claude Sonnet 5.5 (xHigh) | anthropic | 1470.5262616509353 | 238 | Proprietary |
| 30 | Qwen3.8-Max | alibaba | 1469.4671224061112 | 626 | Proprietary |

## 50. LMArena 文本·风格控制·韩语(Korean)

- category_id: `arena_text_style_control_korean`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=korean, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 290 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Claude Fable 5 (High) | anthropic | 1499.1347984823333 | 884 | Proprietary |
| 2 | Claude Fable 5.1 (Max) | anthropic | 1493.384032611404 | 297 | Proprietary |
| 3 | Claude Opus 5.5 (High) | anthropic | 1493.3092993081755 | 238 | Proprietary |
| 4 | Claude Opus 5 (Max) | anthropic | 1492.9959416206966 | 723 | Proprietary |
| 5 | Claude Opus 5 (High) | anthropic | 1490.5717211060787 | 1474 | Proprietary |
| 6 | Muse Spark 1.3 (Max) | meta | 1490.0305922267703 | 455 | Proprietary |
| 7 | Gemini 4 Argon (High) | google | 1486.9425079173343 | 255 | Proprietary |
| 8 | Gemini 3.7 Flash (High) | google | 1477.4233116117143 | 641 | Proprietary |
| 9 | Muse Spark 1.1 | meta | 1473.8196994060372 | 885 | Proprietary |
| 10 | Muse Spark | meta | 1473.7547720874268 | 252 | Proprietary |
| 11 | GPT-6.1 Sol (Max) | openai | 1470.4471234369207 | 234 | Proprietary |
| 12 | Claude Opus 4.7 | anthropic | 1470.2048054279735 | 1153 | Proprietary |
| 13 | Kimi K3 (Max) | moonshot | 1469.7539207610362 | 835 | Kimi K3 license |
| 14 | DeepSeek-V4-Pro (High, 20260813) | deepseek | 1464.8397370160187 | 198 | MIT |
| 15 | Gemini 3.8 Flash (High) | google | 1463.852263415255 | 1041 | Proprietary |
| 16 | Claude Opus 4.7 (High) | anthropic | 1463.5371676040463 | 1115 | Proprietary |
| 17 | Muse Spark 1.2 (xHigh) | meta | 1463.0976118603621 | 279 | Proprietary |
| 18 | GPT-5.6 Sol (xHigh) | openai | 1461.6326863698819 | 870 | Proprietary |
| 19 | Claude Opus 4.6 | anthropic | 1461.3241773256855 | 1598 | Proprietary |
| 20 | Gemini 3.1 Pro Preview | google | 1454.886361611274 | 2398 | Proprietary |
| 21 | Qwen3.8-Max | alibaba | 1453.0520422744903 | 718 | Proprietary |
| 22 | GPT-6 Astra (Max) | openai | 1451.7989636453235 | 302 | Proprietary |
| 23 | GPT-5.5 Instant | openai | 1451.3425669105318 | 431 | Proprietary |
| 24 | Gemini 3 Pro | google | 1449.118352089121 | 722 | Proprietary |
| 25 | Claude Opus 4.5 (20251101) | anthropic | 1448.6080026458721 | 1169 | Proprietary |
| 26 | Claude Opus 4.6 (High) | anthropic | 1448.0829204079314 | 1447 | Proprietary |
| 27 | GLM-5.3 (Max) | zai | 1447.2464068585896 | 523 | MIT |
| 28 | Claude Opus 4.8 (High) | anthropic | 1446.3992237127009 | 1121 | Proprietary |
| 29 | Gemini 3 Flash | google | 1445.4358489885185 | 582 | Proprietary |
| 30 | Grok 4.20 Beta 1 | xai | 1444.090684087275 | 469 | Proprietary |

## 51. LMArena 文本·风格控制·长查询(Longer Query)

- category_id: `arena_text_style_control_longer_query`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=longer_query, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 397 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1542.6154878460504 | 8243 | Proprietary |
| 2 | Gemini 4 Carbon (High) | google | 1538.1334551957364 | 1999 | Proprietary |
| 3 | Claude Fable 5 (High) | anthropic | 1522.1501411330871 | 21727 | Proprietary |
| 4 | Claude Opus 4.6 (High) | anthropic | 1521.6130181125277 | 36348 | Proprietary |
| 5 | Claude Opus 5.5 (High) | anthropic | 1520.5197489055583 | 6548 | Proprietary |
| 6 | Claude Opus 4.6 | anthropic | 1516.236354779331 | 39385 | Proprietary |
| 7 | Claude Opus 4.7 (High) | anthropic | 1515.073768926244 | 30039 | Proprietary |
| 8 | Gemini 3.8 Flash (High) | google | 1512.5069120229255 | 27797 | Proprietary |
| 9 | Claude Fable 5.1 (Max) | anthropic | 1511.5317399622306 | 8346 | Proprietary |
| 10 | Muse Wonder (Max) | meta | 1510.6438838626032 | 5081 | Proprietary |
| 11 | Claude Opus 4.7 | anthropic | 1507.681501936341 | 30804 | Proprietary |
| 12 | Claude Opus 4.8 (High) | anthropic | 1503.1884491143662 | 30236 | Proprietary |
| 13 | Claude Opus 5 (High) | anthropic | 1502.9431443665462 | 35611 | Proprietary |
| 14 | Claude Opus 5 (Max) | anthropic | 1502.3865452853763 | 17263 | Proprietary |
| 15 | Kimi K3 (Max) | moonshot | 1501.4050959708725 | 17777 | Kimi K3 license |
| 16 | Gemini 3.7 Flash (High) | google | 1500.4319456860553 | 15996 | Proprietary |
| 17 | Claude Opus 4.8 | anthropic | 1498.9692603338617 | 30940 | Proprietary |
| 18 | Gemini 3.1 Pro Preview | google | 1498.7057262694398 | 59544 | Proprietary |
| 19 | GPT-5.6 Sol (xHigh) | openai | 1498.120683598427 | 20796 | Proprietary |
| 20 | Muse Spark 1.3 (Max) | meta | 1496.2347933283654 | 11658 | Proprietary |
| 21 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1495.1493536943394 | 9822 | Proprietary |
| 22 | MiMo-V2.6-Pro | xiaomi | 1494.2893654795055 | 1714 | MIT |
| 23 | Qwen3.8-Max | alibaba | 1492.9389902460266 | 15966 | Proprietary |
| 24 | Claude Opus 4.5 (20251101) | anthropic | 1492.5317978505648 | 24197 | Proprietary |
| 25 | Claude Sonnet 4.6 | anthropic | 1492.133454013128 | 31020 | Proprietary |
| 26 | Muse Spark 1.2 (xHigh) | meta | 1490.9454849886317 | 6432 | Proprietary |
| 27 | Gemini 3 Pro | google | 1490.6706941519096 | 11153 | Proprietary |
| 28 | GPT-6.1 Sol (Max) | openai | 1490.6652426696044 | 5240 | Proprietary |
| 29 | Qwen3.7-Max-Preview | alibaba | 1490.5545547393874 | 1709 | Proprietary |
| 30 | Claude Sonnet 5.5 (xHigh) | anthropic | 1490.4924166237554 | 5844 | Proprietary |

## 52. LMArena 文本·风格控制·数学(Math)

- category_id: `arena_text_style_control_math`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=math, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 404 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1535.4916547559824 | 982 | Proprietary |
| 2 | Claude Fable 5.1 (Max) | anthropic | 1523.5044739148914 | 976 | Proprietary |
| 3 | Claude Fable 5 (High) | anthropic | 1520.8144746233056 | 2311 | Proprietary |
| 4 | Claude Opus 5 (High) | anthropic | 1520.3640916436102 | 3624 | Proprietary |
| 5 | Gemini 3.8 Flash (High) | google | 1517.3827258864787 | 3002 | Proprietary |
| 6 | Claude Opus 5.5 (High) | anthropic | 1516.746896062385 | 751 | Proprietary |
| 7 | Claude Opus 5 (Max) | anthropic | 1516.4810062351605 | 1754 | Proprietary |
| 8 | Claude Opus 4.6 (High) | anthropic | 1516.152786353867 | 4365 | Proprietary |
| 9 | Qwen3.8-Max | alibaba | 1504.9870672856973 | 1815 | Proprietary |
| 10 | GPT-6.1 Sol (Max) | openai | 1504.13690382701 | 653 | Proprietary |
| 11 | GLM-5.3-Flash | zai | 1503.6291339181491 | 2482 | MIT |
| 12 | Muse Spark 1.3 (Max) | meta | 1503.5518749417727 | 1273 | Proprietary |
| 13 | Gemini 3.6 Flash (High) | google | 1503.3665440761033 | 1758 | Proprietary |
| 14 | Claude Opus 4.6 | anthropic | 1503.3199125602612 | 4886 | Proprietary |
| 15 | Claude Opus 4.7 (High) | anthropic | 1503.1226547737708 | 3269 | Proprietary |
| 16 | Gemini 3.7 Flash (High) | google | 1502.6772885592297 | 1746 | Proprietary |
| 17 | Kimi K3 (Max) | moonshot | 1501.553544503816 | 1843 | Kimi K3 license |
| 18 | GPT-5.5 | openai | 1499.728750574508 | 3506 | Proprietary |
| 19 | GLM-5.3 (Max) | zai | 1498.1438682397381 | 1331 | MIT |
| 20 | Gemini 3.5 Flash (High) | google | 1496.6463482490067 | 2378 | Proprietary |
| 21 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1496.6424841683981 | 730 | MIT |
| 22 | GPT-5.6 Sol (xHigh) | openai | 1493.7456478877602 | 2164 | Proprietary |
| 23 | Muse Wonder (Max) | meta | 1493.683358082143 | 591 | Proprietary |
| 24 | GPT-5.5 (High) | openai | 1492.1047946536653 | 3459 | Proprietary |
| 25 | Muse Spark 1.1 | meta | 1491.7411195581644 | 2169 | Proprietary |
| 26 | Claude Opus 4.8 (High) | anthropic | 1491.6808256506022 | 2970 | Proprietary |
| 27 | GPT-5.4 (High) | openai | 1491.1362115959403 | 3375 | Proprietary |
| 28 | Claude Opus 4.7 | anthropic | 1491.1111573469607 | 3376 | Proprietary |
| 29 | Muse Spark 1.2 (xHigh) | meta | 1489.5059001276982 | 744 | Proprietary |
| 30 | GLM-5.2 (Max) | zai | 1488.2227141619892 | 2484 | MIT |

## 53. LMArena 文本·风格控制·多轮对话(Multi-Turn)

- category_id: `arena_text_style_control_multi_turn`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=multi_turn, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 417 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1560.0265730437131 | 638 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1539.628323163815 | 2623 | Proprietary |
| 3 | Muse Wonder (Max) | meta | 1524.8316203769243 | 1657 | Proprietary |
| 4 | Claude Fable 5 (High) | anthropic | 1517.0642961733638 | 7577 | Proprietary |
| 5 | Claude Opus 4.6 (High) | anthropic | 1516.689933719912 | 14484 | Proprietary |
| 6 | Claude Opus 4.7 (High) | anthropic | 1515.7425593032153 | 11416 | Proprietary |
| 7 | Claude Opus 4.7 | anthropic | 1513.97971600414 | 11700 | Proprietary |
| 8 | Muse Spark 1.2 (xHigh) | meta | 1511.9319743007457 | 2197 | Proprietary |
| 9 | Claude Opus 4.6 | anthropic | 1509.8081529001543 | 15779 | Proprietary |
| 10 | Gemini 3.8 Flash (High) | google | 1505.1990727406076 | 9099 | Proprietary |
| 11 | Kimi K3 (Max) | moonshot | 1501.4954420577349 | 6251 | Kimi K3 license |
| 12 | Claude Opus 5.5 (High) | anthropic | 1497.2880486759334 | 2056 | Proprietary |
| 13 | Claude Opus 4.8 (High) | anthropic | 1496.8758023841353 | 11210 | Proprietary |
| 14 | Muse Spark 1.1 | meta | 1496.4537752836761 | 7174 | Proprietary |
| 15 | Qwen3.8-Max | alibaba | 1496.3394694414549 | 5453 | Proprietary |
| 16 | Gemini 3.1 Pro Preview | google | 1495.7305251221312 | 22673 | Proprietary |
| 17 | Gemini 3 Pro | google | 1495.7217373312888 | 6849 | Proprietary |
| 18 | GPT-5.2 Chat (20260210) | openai | 1494.318882227332 | 6796 | Proprietary |
| 19 | Claude Opus 4.8 | anthropic | 1493.8344585816474 | 11434 | Proprietary |
| 20 | Muse Spark | meta | 1493.3270201589264 | 2280 | Proprietary |
| 21 | GPT-5.4 (High) | openai | 1492.896999904188 | 11966 | Proprietary |
| 22 | Muse Spark 1.3 (Max) | meta | 1491.8734943616237 | 3873 | Proprietary |
| 23 | GPT-5.6 Sol (xHigh) | openai | 1490.487403542071 | 7387 | Proprietary |
| 24 | Gemini 3.6 Flash (High) | google | 1489.2693957052713 | 5831 | Proprietary |
| 25 | Claude Fable 5.1 (Max) | anthropic | 1488.9940001051366 | 2680 | Proprietary |
| 26 | Gemini 3.7 Flash (High) | google | 1488.243900505844 | 5311 | Proprietary |
| 27 | GPT-5.5 (High) | openai | 1487.417883539523 | 11815 | Proprietary |
| 28 | GPT-6.1 Sol (Max) | openai | 1487.082785881998 | 1822 | Proprietary |
| 29 | Claude Opus 5 (Max) | anthropic | 1486.8424548205337 | 5511 | Proprietary |
| 30 | Claude Opus 5 (High) | anthropic | 1485.6554203690905 | 11838 | Proprietary |

## 54. LMArena 文本·风格控制·非英语(Non-English)

- category_id: `arena_text_style_control_non_english`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=non_english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1518.2067229062984 | 2908 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1513.4713535245928 | 11333 | Proprietary |
| 3 | Muse Wonder (Max) | meta | 1499.5498061577844 | 6868 | Proprietary |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1496.0536787802155 | 12034 | Proprietary |
| 5 | Claude Fable 5 (High) | anthropic | 1493.2049801879807 | 26904 | Proprietary |
| 6 | Claude Opus 5.5 (High) | anthropic | 1492.9587481120166 | 9290 | Proprietary |
| 7 | Claude Opus 4.7 (High) | anthropic | 1489.5438673609121 | 34877 | Proprietary |
| 8 | Gemini 3.8 Flash (High) | google | 1488.1863178748658 | 36533 | Proprietary |
| 9 | Claude Opus 4.6 (High) | anthropic | 1488.1565164512135 | 48204 | Proprietary |
| 10 | Muse Spark 1.2 (xHigh) | meta | 1486.0716020681064 | 8842 | Proprietary |
| 11 | Muse Spark 1.3 (Max) | meta | 1485.136177693676 | 15757 | Proprietary |
| 12 | Gemini 3.7 Flash (High) | google | 1483.8855635685293 | 20751 | Proprietary |
| 13 | Muse Spark 1.1 | meta | 1483.4034324243562 | 27862 | Proprietary |
| 14 | Claude Opus 4.6 | anthropic | 1483.1597151819656 | 50434 | Proprietary |
| 15 | Claude Opus 4.7 | anthropic | 1482.8399321454606 | 35621 | Proprietary |
| 16 | Claude Opus 5 (Max) | anthropic | 1480.7308589840059 | 22045 | Proprietary |
| 17 | Claude Opus 5 (High) | anthropic | 1480.6417545002073 | 45217 | Proprietary |
| 18 | Gemini 3.1 Pro Preview | google | 1478.5399534487076 | 75697 | Proprietary |
| 19 | Muse Spark | meta | 1477.4922932737277 | 7450 | Proprietary |
| 20 | Gemini 3 Pro | google | 1477.4689102770183 | 25087 | Proprietary |
| 21 | Kimi K3 (Max) | moonshot | 1477.2343381629714 | 25561 | Kimi K3 license |
| 22 | GPT-5.6 Sol (xHigh) | openai | 1475.2602305600835 | 27105 | Proprietary |
| 23 | GPT-5.5 (High) | openai | 1473.8205962208526 | 37733 | Proprietary |
| 24 | Qwen3.8-Max | alibaba | 1472.7655041071414 | 22577 | Proprietary |
| 25 | Gemini 3.6 Flash (High) | google | 1471.801967305121 | 20945 | Proprietary |
| 26 | GPT-5.5 Instant | openai | 1469.7420614689336 | 14190 | Proprietary |
| 27 | GPT-6.1 Sol (Max) | openai | 1469.470179004707 | 7846 | Proprietary |
| 28 | Claude Opus 4.8 (High) | anthropic | 1469.44100354704 | 36064 | Proprietary |
| 29 | Qwen3.7-Max-Preview | alibaba | 1468.8831714084313 | 2043 | Proprietary |
| 30 | Gemini 3.5 Flash (High) | google | 1468.7756343444196 | 27911 | Proprietary |

## 55. LMArena 文本·风格控制·综合(Overall)

- category_id: `arena_text_style_control_overall`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 419 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1526.4956666412315 | 4483 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1522.6255199849918 | 18399 | Proprietary |
| 3 | Muse Wonder (Max) | meta | 1513.1135741274156 | 11229 | Proprietary |
| 4 | Claude Opus 5.5 (High) | anthropic | 1505.098435698874 | 14849 | Proprietary |
| 5 | Claude Fable 5 (High) | anthropic | 1504.0257377594933 | 46601 | Proprietary |
| 6 | Claude Fable 5.1 (Max) | anthropic | 1503.650831622843 | 19892 | Proprietary |
| 7 | Claude Opus 4.6 (High) | anthropic | 1503.171725570598 | 85548 | Proprietary |
| 8 | Claude Opus 4.7 (High) | anthropic | 1500.9895965487062 | 65007 | Proprietary |
| 9 | Gemini 3.8 Flash (High) | google | 1497.7816012774576 | 59680 | Proprietary |
| 10 | Claude Opus 4.6 | anthropic | 1496.312497579901 | 90487 | Proprietary |
| 11 | Muse Spark 1.3 (Max) | meta | 1495.481779954959 | 25672 | Proprietary |
| 12 | Claude Opus 4.7 | anthropic | 1493.835403020005 | 66092 | Proprietary |
| 13 | Muse Spark 1.2 (xHigh) | meta | 1493.304458636958 | 14436 | Proprietary |
| 14 | Claude Opus 5 (High) | anthropic | 1490.384778088122 | 75732 | Proprietary |
| 15 | Muse Spark 1.1 | meta | 1490.2349647307715 | 46714 | Proprietary |
| 16 | Claude Opus 5 (Max) | anthropic | 1489.3719421686262 | 36681 | Proprietary |
| 17 | Muse Spark | meta | 1489.150113567003 | 14119 | Proprietary |
| 18 | Gemini 3.7 Flash (High) | google | 1488.9127417656534 | 34346 | Proprietary |
| 19 | Kimi K3 (Max) | moonshot | 1488.0627812015412 | 40814 | Kimi K3 license |
| 20 | Gemini 3.1 Pro Preview | google | 1486.8061428551505 | 134284 | Proprietary |
| 21 | Gemini 3 Pro | google | 1485.5923791847629 | 42019 | Proprietary |
| 22 | GPT-5.6 Sol (xHigh) | openai | 1485.4244161222227 | 45082 | Proprietary |
| 23 | Qwen3.8-Max | alibaba | 1483.030472973248 | 36028 | Proprietary |
| 24 | GPT-6.1 Sol (Max) | openai | 1482.7999756591882 | 12539 | Proprietary |
| 25 | Gemini 3.6 Flash (High) | google | 1482.5763775863038 | 36116 | Proprietary |
| 26 | GLM-5.3 (Max) | zai | 1482.4488309594171 | 30776 | MIT |
| 27 | Claude Opus 4.8 (High) | anthropic | 1481.7105057588378 | 64088 | Proprietary |
| 28 | GPT-5.5 (High) | openai | 1481.4777359271382 | 69197 | Proprietary |
| 29 | MiMo-V2.6-Pro | xiaomi | 1479.4627950621652 | 4189 | MIT |
| 30 | Gemini 3.5 Flash (High) | google | 1477.7349500338903 | 48503 | Proprietary |

## 56. LMArena 文本·风格控制·波兰语(Polish)

- category_id: `arena_text_style_control_polish`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=polish, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 244 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Muse Wonder (Max) | meta | 1569.783578129368 | 181 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1528.0520388549803 | 274 | Proprietary |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1525.6489237790502 | 307 | Proprietary |
| 4 | Muse Spark 1.2 (xHigh) | meta | 1521.4107051260971 | 201 | Proprietary |
| 5 | Muse Spark 1.1 | meta | 1513.9527075759224 | 740 | Proprietary |
| 6 | Claude Fable 5 (High) | anthropic | 1508.374718980653 | 701 | Proprietary |
| 7 | Gemini 3 Pro | google | 1505.2520488815298 | 1354 | Proprietary |
| 8 | Gemini 3.8 Flash (High) | google | 1504.8108750896592 | 894 | Proprietary |
| 9 | Gemini 3.7 Flash (High) | google | 1504.4243050952869 | 552 | Proprietary |
| 10 | Gemini 3.5 Flash (High) | google | 1504.2192928006866 | 814 | Proprietary |
| 11 | Claude Opus 5 (High) | anthropic | 1502.2597285105303 | 1149 | Proprietary |
| 12 | Claude Opus 4.7 | anthropic | 1502.191675964793 | 1121 | Proprietary |
| 13 | Claude Opus 4.6 (High) | anthropic | 1501.4982283689544 | 1634 | Proprietary |
| 14 | Claude Opus 5 (Max) | anthropic | 1500.3512571467272 | 582 | Proprietary |
| 15 | GPT-5.6 Sol (xHigh) | openai | 1499.4293344369653 | 695 | Proprietary |
| 16 | Muse Spark 1.3 (Max) | meta | 1499.3129282024101 | 387 | Proprietary |
| 17 | Gemini 3 Flash | google | 1496.9833878542215 | 974 | Proprietary |
| 18 | Gemini 3.5 Flash (Medium) | google | 1496.934295946799 | 699 | Proprietary |
| 19 | Gemini 3.1 Pro Preview | google | 1496.3658907616336 | 2559 | Proprietary |
| 20 | Claude Opus 5.5 (High) | anthropic | 1494.4813117031138 | 188 | Proprietary |
| 21 | Claude Opus 4.6 | anthropic | 1494.3107570474533 | 1665 | Proprietary |
| 22 | GPT-6.1 Sol (Max) | openai | 1492.4027730651305 | 194 | Proprietary |
| 23 | Claude Sonnet 5.5 (xHigh) | anthropic | 1491.6233644418767 | 211 | Proprietary |
| 24 | Claude Opus 4.7 (High) | anthropic | 1490.5320882637382 | 1198 | Proprietary |
| 25 | Dola Seed 2.0 Pro | bytedance | 1486.5614827948061 | 1652 | Proprietary |
| 26 | Grok 4.1 (Thinking) | xai | 1486.2635126060864 | 1939 | Proprietary |
| 27 | Muse Spark | meta | 1485.966958614942 | 315 | Proprietary |
| 28 | Claude Opus 4.8 (High) | anthropic | 1485.915240081974 | 1084 | Proprietary |
| 29 | ERNIE-5.0-Preview (1203) | baidu | 1485.392616294484 | 355 | Proprietary |
| 30 | Claude Opus 4.8 | anthropic | 1483.7678820897206 | 1107 | Proprietary |

## 57. LMArena 文本·风格控制·俄语(Russian)

- category_id: `arena_text_style_control_russian`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=russian, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 383 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1548.6102735776437 | 662 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1534.3338690348182 | 2584 | Proprietary |
| 3 | Muse Wonder (Max) | meta | 1525.922444826848 | 1614 | Proprietary |
| 4 | Gemini 3.8 Flash (High) | google | 1518.4550023253425 | 8159 | Proprietary |
| 5 | Claude Fable 5 (High) | anthropic | 1514.714419451136 | 5404 | Proprietary |
| 6 | Gemini 3.7 Flash (High) | google | 1513.9917350284463 | 4460 | Proprietary |
| 7 | Claude Opus 5.5 (High) | anthropic | 1510.5381819135148 | 2123 | Proprietary |
| 8 | Claude Fable 5.1 (Max) | anthropic | 1506.6891832870579 | 2704 | Proprietary |
| 9 | Claude Opus 4.7 (High) | anthropic | 1505.0689833453773 | 6843 | Proprietary |
| 10 | Claude Opus 4.6 (High) | anthropic | 1504.336917370602 | 10002 | Proprietary |
| 11 | Claude Opus 4.6 | anthropic | 1502.9484068373642 | 10380 | Proprietary |
| 12 | Gemini 3.1 Pro Preview | google | 1500.6908553828578 | 15534 | Proprietary |
| 13 | Gemini 3 Pro | google | 1499.242505629372 | 5063 | Proprietary |
| 14 | Muse Spark 1.3 (Max) | meta | 1498.8816537049554 | 3588 | Proprietary |
| 15 | GPT-5.6 Sol (xHigh) | openai | 1497.7665761675612 | 5424 | Proprietary |
| 16 | Claude Opus 5 (High) | anthropic | 1497.127349070749 | 9403 | Proprietary |
| 17 | Claude Opus 4.8 (High) | anthropic | 1495.7031447392394 | 7126 | Proprietary |
| 18 | Muse Spark 1.2 (xHigh) | meta | 1495.2841177519201 | 1957 | Proprietary |
| 19 | Kimi K3 (Max) | moonshot | 1495.2124710419387 | 5395 | Kimi K3 license |
| 20 | Muse Spark 1.1 | meta | 1494.622525144131 | 5547 | Proprietary |
| 21 | Claude Opus 4.7 | anthropic | 1493.3005602958995 | 7002 | Proprietary |
| 22 | Gemini 3.6 Flash (High) | google | 1492.9079005347696 | 4156 | Proprietary |
| 23 | Claude Opus 5 (Max) | anthropic | 1492.4878695961895 | 4564 | Proprietary |
| 24 | Gemini 3.5 Flash (Medium) | google | 1491.9763118495725 | 5408 | Proprietary |
| 25 | Gemini 3.5 Flash (High) | google | 1491.1115139662684 | 5451 | Proprietary |
| 26 | GPT-6.1 Sol (Max) | openai | 1489.9608008752352 | 1862 | Proprietary |
| 27 | Qwen3.8-Max | alibaba | 1488.523341569222 | 4999 | Proprietary |
| 28 | GPT-5.4 (High) | openai | 1486.8104796210112 | 7184 | Proprietary |
| 29 | Gemini 3 Flash | google | 1486.5675952379245 | 4144 | Proprietary |
| 30 | Claude Opus 4.8 | anthropic | 1485.9635695421446 | 7107 | Proprietary |

## 58. LMArena 文本·风格控制·西班牙语(Spanish)

- category_id: `arena_text_style_control_spanish`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_style_control, category=spanish, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 302 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1505.867138902491 | 702 | Proprietary |
| 2 | Claude Opus 4.7 (High) | anthropic | 1498.4233695106655 | 2051 | Proprietary |
| 3 | Claude Opus 4.6 | anthropic | 1496.0224538909986 | 3024 | Proprietary |
| 4 | Claude Fable 5 (High) | anthropic | 1495.6321877470598 | 1474 | Proprietary |
| 5 | Claude Opus 4.6 (High) | anthropic | 1492.6495071616532 | 2902 | Proprietary |
| 6 | Claude Fable 5.1 (Max) | anthropic | 1491.9959847891762 | 661 | Proprietary |
| 7 | Claude Opus 5 (Max) | anthropic | 1489.595137865276 | 1112 | Proprietary |
| 8 | Muse Spark 1.2 (xHigh) | meta | 1489.5317033612664 | 481 | Proprietary |
| 9 | Claude Opus 5.5 (High) | anthropic | 1487.7357052398058 | 488 | Proprietary |
| 10 | Muse Spark 1.3 (Max) | meta | 1486.3087250815363 | 869 | Proprietary |
| 11 | Kimi K3 (Max) | moonshot | 1484.2162058923818 | 1287 | Kimi K3 license |
| 12 | GPT-5.5 Instant | openai | 1483.6544139086907 | 806 | Proprietary |
| 13 | Gemini 3.8 Flash (High) | google | 1483.4901324503585 | 2040 | Proprietary |
| 14 | GLM-5.2 (Max) | zai | 1482.4413269628815 | 1708 | MIT |
| 15 | Gemini 3.1 Pro Preview | google | 1482.2624458532737 | 4311 | Proprietary |
| 16 | Gemini 3.7 Flash (High) | google | 1480.2563996714646 | 1097 | Proprietary |
| 17 | Claude Opus 4.8 (High) | anthropic | 1479.8683200048915 | 1870 | Proprietary |
| 18 | Qwen3.8-Max | alibaba | 1478.8328363687094 | 1184 | Proprietary |
| 19 | Gemini 3 Flash | google | 1477.9563254554691 | 1006 | Proprietary |
| 20 | Muse Spark | meta | 1477.6316600959367 | 510 | Proprietary |
| 21 | Claude Opus 5 (High) | anthropic | 1476.9047163056946 | 2330 | Proprietary |
| 22 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1476.5064201265966 | 1146 | Proprietary |
| 23 | Muse Spark 1.1 | meta | 1474.8300338951965 | 1492 | Proprietary |
| 24 | Muse Wonder (Max) | meta | 1474.6313525340051 | 406 | Proprietary |
| 25 | Gemini 3.6 Flash (High) | google | 1473.9524151698654 | 952 | Proprietary |
| 26 | GLM-5.3 (Max) | zai | 1473.8262491437065 | 993 | MIT |
| 27 | Claude Opus 4.7 | anthropic | 1473.816186122923 | 2094 | Proprietary |
| 28 | GPT-5.2 Chat (20260210) | openai | 1473.3848071095392 | 1203 | Proprietary |
| 29 | Gemini 3.5 Flash (High) | google | 1473.3098958811333 | 1435 | Proprietary |
| 30 | Gemini 3 Pro | google | 1473.264430708198 | 1227 | Proprietary |

## 59. LMArena 文本·事实性·中文(Chinese)

- category_id: `arena_text_factuality_chinese`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=chinese, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 123 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1560.7702252871197 | 1275 | Proprietary |
| 2 | Claude Opus 5.5 (High) | anthropic | 1556.8843779954007 | 1112 | Proprietary |
| 3 | Claude Opus 5 (Max) | anthropic | 1556.2975440984476 | 2459 | Proprietary |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1549.1252795767034 | 1352 | Proprietary |
| 5 | Claude Opus 4.6 (High) | anthropic | 1545.607241826047 | 4591 | Proprietary |
| 6 | Claude Opus 5 (High) | anthropic | 1543.6623047482049 | 5134 | Proprietary |
| 7 | Claude Fable 5 (High) | anthropic | 1542.590098502371 | 2929 | Proprietary |
| 8 | Claude Opus 4.6 | anthropic | 1542.4362777181354 | 4808 | Proprietary |
| 9 | GPT-6 Astra (Max) | openai | 1539.5191081686003 | 1171 | Proprietary |
| 10 | GPT-5.6 Sol (xHigh) | openai | 1538.449451452 | 2964 | Proprietary |
| 11 | Claude Sonnet 5.5 (xHigh) | anthropic | 1537.8995064262454 | 944 | Proprietary |
| 12 | GPT-5.5 | openai | 1537.3466643803845 | 3725 | Proprietary |
| 13 | GPT-5.5 (High) | openai | 1535.0400906069888 | 3754 | Proprietary |
| 14 | Gemini 3.7 Flash (High) | google | 1533.6862617736706 | 2354 | Proprietary |
| 15 | Gemini 3 Pro | google | 1532.8497943128843 | 1786 | Proprietary |
| 16 | GPT-5.4 (High) | openai | 1532.5648323497344 | 3319 | Proprietary |
| 17 | Gemini 3.8 Flash (High) | google | 1531.5228336391692 | 4326 | Proprietary |
| 18 | Qwen3.8-Max | alibaba | 1529.6479240449878 | 2300 | Proprietary |
| 19 | Muse Wonder (Max) | meta | 1528.3732253454373 | 783 | Proprietary |
| 20 | Claude Opus 4.7 (High) | anthropic | 1528.036732273249 | 3473 | Proprietary |
| 21 | Claude Opus 4.7 | anthropic | 1527.2251119430346 | 3463 | Proprietary |
| 22 | GLM-5.3 (Max) | zai | 1526.941878018589 | 2005 | MIT |
| 23 | Gemini 3.5 Flash (High) | google | 1525.4907621212378 | 3033 | Proprietary |
| 24 | GPT-5.6 Terra (xHigh) | openai | 1525.3570156582002 | 3407 | Proprietary |
| 25 | GPT-5.4 | openai | 1525.2040983991176 | 3525 | Proprietary |
| 26 | Kimi K3 (Max) | moonshot | 1523.6657084494664 | 2542 | Kimi K3 license |
| 27 | GLM-5 | zai | 1523.6361610417773 | 1419 | MIT |
| 28 | Gemini 3.5 Flash (Medium) | google | 1523.5483633306276 | 2873 | Proprietary |
| 29 | Gemini 3.1 Pro Preview | google | 1522.8780428390542 | 7565 | Proprietary |
| 30 | Gemini 3.6 Flash (High) | google | 1522.4033870950313 | 2293 | Proprietary |

## 60. LMArena 文本·事实性·编程(Coding)

- category_id: `arena_text_factuality_coding`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=coding, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 168 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1567.2813640399704 | 1129 | Proprietary |
| 2 | Claude Opus 5.5 (High) | anthropic | 1566.5867765956268 | 3322 | Proprietary |
| 3 | Claude Opus 4.6 (High) | anthropic | 1550.7272546297984 | 19904 | Proprietary |
| 4 | Gemini 4 Argon (High) | google | 1548.0367312910882 | 4436 | Proprietary |
| 5 | Claude Opus 4.6 | anthropic | 1547.0176339229677 | 22579 | Proprietary |
| 6 | Claude Opus 5 (Max) | anthropic | 1546.6546523628995 | 9019 | Proprietary |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1546.5863391476917 | 3887 | Proprietary |
| 8 | Muse Wonder (Max) | meta | 1546.4925597533604 | 2785 | Proprietary |
| 9 | MiMo-V2.6-Pro | xiaomi | 1546.1256286941011 | 1130 | MIT |
| 10 | Claude Fable 5 (High) | anthropic | 1537.3532615378776 | 11848 | Proprietary |
| 11 | Claude Opus 5 (High) | anthropic | 1536.3696857713703 | 19191 | Proprietary |
| 12 | Claude Opus 4.7 (High) | anthropic | 1534.5015782265525 | 17691 | Proprietary |
| 13 | GPT-5.4 (High) | openai | 1533.886283967132 | 16285 | Proprietary |
| 14 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1533.4738335345378 | 4777 | Proprietary |
| 15 | GPT-6 Astra (Max) | openai | 1533.3967061472688 | 4069 | Proprietary |
| 16 | Muse Spark 1.2 (xHigh) | meta | 1533.2420575042115 | 3689 | Proprietary |
| 17 | GPT-5.6 Sol (xHigh) | openai | 1532.9108828615279 | 11845 | Proprietary |
| 18 | Muse Spark 1.3 (Max) | meta | 1532.7786022203884 | 6594 | Proprietary |
| 19 | Claude Opus 4.7 | anthropic | 1532.5973573025126 | 17906 | Proprietary |
| 20 | GPT-5.5 (High) | openai | 1532.4091972473893 | 18410 | Proprietary |
| 21 | Claude Opus 4.5 (20251101) | anthropic | 1531.8244098319892 | 13213 | Proprietary |
| 22 | GPT-6.1 Sol (Max) | openai | 1530.6615910606736 | 2658 | Proprietary |
| 23 | Kimi K3 (Max) | moonshot | 1530.570559338213 | 10141 | Kimi K3 license |
| 24 | Claude Sonnet 5.5 (xHigh) | anthropic | 1530.479821534231 | 3165 | Proprietary |
| 25 | GLM-5.3-Flash | zai | 1530.1368967128592 | 12672 | MIT |
| 26 | Claude Sonnet 4.6 | anthropic | 1529.4184629413733 | 18078 | Proprietary |
| 27 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1528.2247360449574 | 3782 | MIT |
| 28 | MiMo-V2.5-Pro | xiaomi | 1528.0469643403146 | 20246 | MIT |
| 29 | GPT-5.5 | openai | 1525.2435109082317 | 19246 | Proprietary |
| 30 | Gemini 3.7 Flash (High) | google | 1524.6629724740078 | 9240 | Proprietary |

## 61. LMArena 文本·事实性·创意写作(Creative Writing)

- category_id: `arena_text_factuality_creative_writing`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=creative_writing, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 155 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Claude Opus 5.5 (High) | anthropic | 1509.778616910046 | 3459 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1507.6152154104698 | 4202 | Proprietary |
| 3 | Gemini 4 Carbon (High) | google | 1501.4635387566668 | 1034 | Proprietary |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1497.3248523948878 | 4340 | Proprietary |
| 5 | Claude Opus 4.6 (High) | anthropic | 1490.5804800026513 | 13283 | Proprietary |
| 6 | Muse Wonder (Max) | meta | 1481.2069411377138 | 2477 | Proprietary |
| 7 | Gemini 3 Pro | google | 1479.0210040048955 | 3900 | Proprietary |
| 8 | Claude Fable 5 (High) | anthropic | 1478.439361960996 | 9504 | Proprietary |
| 9 | Claude Opus 5 (Max) | anthropic | 1477.9450859019294 | 8008 | Proprietary |
| 10 | Claude Opus 4.7 (High) | anthropic | 1472.7283455829206 | 10285 | Proprietary |
| 11 | Gemini 3.7 Flash (High) | google | 1470.1526123763351 | 7378 | Proprietary |
| 12 | Gemini 3.8 Flash (High) | google | 1469.9300265913012 | 13052 | Proprietary |
| 13 | Claude Opus 4.6 | anthropic | 1468.3573672416305 | 13494 | Proprietary |
| 14 | Claude Opus 4.7 | anthropic | 1467.8051037512619 | 10521 | Proprietary |
| 15 | Claude Opus 5 (High) | anthropic | 1467.767605119166 | 16200 | Proprietary |
| 16 | Qwen3.8-Max | alibaba | 1467.511207205911 | 6946 | Proprietary |
| 17 | Gemini 3.5 Flash (High) | google | 1466.5898770261701 | 8845 | Proprietary |
| 18 | Gemini 3.1 Pro Preview | google | 1465.6317156492805 | 22100 | Proprietary |
| 19 | Gemini 3 Flash | google | 1462.053579529645 | 3138 | Proprietary |
| 20 | MiMo-V2.6-Pro | xiaomi | 1461.0427425328048 | 824 | MIT |
| 21 | Gemini 3.5 Flash (Medium) | google | 1460.9604323658123 | 8852 | Proprietary |
| 22 | Muse Spark 1.3 (Max) | meta | 1460.5011684838605 | 5415 | Proprietary |
| 23 | Qwen3.5-Max-Preview | alibaba | 1460.3563850553783 | 2496 | Proprietary |
| 24 | Claude Sonnet 5.5 (xHigh) | anthropic | 1457.1944574482918 | 3028 | Proprietary |
| 25 | GPT-5.5 (High) | openai | 1456.732050782391 | 11735 | Proprietary |
| 26 | Gemini 3.6 Flash (High) | google | 1455.885100852623 | 7139 | Proprietary |
| 27 | Claude Opus 4.8 (High) | anthropic | 1455.4183279450426 | 11761 | Proprietary |
| 28 | GLM-5.3 (Max) | zai | 1454.86747888142 | 6718 | MIT |
| 29 | GPT-5.5 | openai | 1454.791864819646 | 11970 | Proprietary |
| 30 | GPT-5.6 Sol (xHigh) | openai | 1453.4443982515818 | 9004 | Proprietary |

## 62. LMArena 文本·事实性·英语(English)

- category_id: `arena_text_factuality_english`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 183 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Claude Opus 5.5 (High) | anthropic | 1518.8648416360795 | 5537 | Proprietary |
| 2 | Gemini 4 Carbon (High) | google | 1518.3002573698486 | 1575 | Proprietary |
| 3 | Gemini 4 Argon (High) | google | 1509.952443921902 | 7050 | Proprietary |
| 4 | Muse Wonder (Max) | meta | 1507.4629550345444 | 4344 | Proprietary |
| 5 | Claude Opus 4.6 (High) | anthropic | 1504.5353517248475 | 36654 | Proprietary |
| 6 | Claude Fable 5.1 (Max) | anthropic | 1501.9553034727753 | 7843 | Proprietary |
| 7 | Claude Opus 4.6 | anthropic | 1500.7022606081864 | 39340 | Proprietary |
| 8 | MiMo-V2.6-Pro | xiaomi | 1496.7777435962653 | 1536 | MIT |
| 9 | Claude Opus 5 (Max) | anthropic | 1494.2461996462616 | 14630 | Proprietary |
| 10 | Claude Fable 5 (High) | anthropic | 1494.0026197667075 | 19678 | Proprietary |
| 11 | Muse Spark 1.2 (xHigh) | meta | 1489.861339501497 | 5568 | Proprietary |
| 12 | Muse Spark 1.3 (Max) | meta | 1489.7555023297155 | 9894 | Proprietary |
| 13 | Claude Opus 5 (High) | anthropic | 1487.9157483355975 | 30499 | Proprietary |
| 14 | Claude Opus 4.7 (High) | anthropic | 1487.6259516545035 | 30014 | Proprietary |
| 15 | GPT-5.5 | openai | 1487.458683074564 | 32057 | Proprietary |
| 16 | GPT-5.4 (High) | openai | 1487.4131391163303 | 29042 | Proprietary |
| 17 | GPT-5.5 (High) | openai | 1487.3476134083592 | 31357 | Proprietary |
| 18 | Qwen3.8-Max | alibaba | 1487.3470454952703 | 13433 | Proprietary |
| 19 | Claude Sonnet 5.5 (xHigh) | anthropic | 1485.2923898298186 | 4971 | Proprietary |
| 20 | Qwen3.5-Max-Preview | alibaba | 1483.9638072485243 | 10046 | Proprietary |
| 21 | Claude Opus 4.7 | anthropic | 1483.380043318878 | 30347 | Proprietary |
| 22 | Gemini 3.5 Flash (High) | google | 1482.8676564562177 | 20578 | Proprietary |
| 23 | Gemini 3 Pro | google | 1482.5768736772268 | 15014 | Proprietary |
| 24 | Kimi K3 (Max) | moonshot | 1481.6417735975067 | 15226 | Kimi K3 license |
| 25 | MiMo-V2.5-Pro | xiaomi | 1480.5711969688089 | 32432 | MIT |
| 26 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1480.4666859425738 | 5132 | MIT |
| 27 | GPT-5.6 Sol (xHigh) | openai | 1480.2225062590294 | 17958 | Proprietary |
| 28 | Gemini 3.7 Flash (High) | google | 1479.5411067289322 | 13591 | Proprietary |
| 29 | GLM-5.3 (Max) | zai | 1479.196066947464 | 12144 | MIT |
| 30 | Claude Opus 4.8 (High) | anthropic | 1479.151108632807 | 27987 | Proprietary |

## 63. LMArena 文本·事实性·去并列(Exclude Ties)

- category_id: `arena_text_factuality_exclude_ties`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=exclude_ties, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 187 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1546.2839618065827 | 3451 | Proprietary |
| 2 | Claude Opus 5.5 (High) | anthropic | 1521.6921374509545 | 11119 | Proprietary |
| 3 | Gemini 4 Argon (High) | google | 1516.8573843791996 | 13969 | Proprietary |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1516.1458892775302 | 14871 | Proprietary |
| 5 | Muse Wonder (Max) | meta | 1510.0457108781175 | 8312 | Proprietary |
| 6 | Claude Opus 4.6 (High) | anthropic | 1505.667805640112 | 64981 | Proprietary |
| 7 | Claude Opus 5 (Max) | anthropic | 1501.1975480025562 | 27734 | Proprietary |
| 8 | Claude Opus 4.6 | anthropic | 1500.7372535069883 | 68443 | Proprietary |
| 9 | MiMo-V2.6-Pro | xiaomi | 1497.4782075983537 | 3071 | MIT |
| 10 | Gemini 3 Pro | google | 1494.0735688834288 | 29390 | Proprietary |
| 11 | Claude Fable 5 (High) | anthropic | 1491.4601545801393 | 35210 | Proprietary |
| 12 | GPT-5.5 (High) | openai | 1491.2123198610436 | 52588 | Proprietary |
| 13 | GPT-5.4 (High) | openai | 1490.4456851692835 | 49488 | Proprietary |
| 14 | Muse Spark 1.3 (Max) | meta | 1490.2096255660272 | 19040 | Proprietary |
| 15 | Muse Spark 1.2 (xHigh) | meta | 1489.496231907377 | 10766 | Proprietary |
| 16 | Qwen3.7-Max-Preview | alibaba | 1488.2699427713465 | 3014 | Proprietary |
| 17 | Claude Opus 5 (High) | anthropic | 1487.734892357995 | 57331 | Proprietary |
| 18 | GPT-5.5 | openai | 1487.3181380796846 | 54023 | Proprietary |
| 19 | Claude Opus 4.7 (High) | anthropic | 1486.7318862452344 | 49471 | Proprietary |
| 20 | Gemini 3.5 Flash (High) | google | 1486.4257144696617 | 36681 | Proprietary |
| 21 | Qwen3.5-Max-Preview | alibaba | 1485.7077066043912 | 16481 | Proprietary |
| 22 | Claude Opus 4.7 | anthropic | 1484.5555969534307 | 50519 | Proprietary |
| 23 | Gemini 3.7 Flash (High) | google | 1484.3094909048507 | 25776 | Proprietary |
| 24 | Gemini 3.8 Flash (High) | google | 1482.355027763314 | 44646 | Proprietary |
| 25 | Qwen3.8-Max | alibaba | 1481.9538936459433 | 26692 | Proprietary |
| 26 | GPT-5.6 Sol (xHigh) | openai | 1480.6181283684382 | 33978 | Proprietary |
| 27 | Gemini 3.6 Flash (High) | google | 1479.5888193097448 | 26976 | Proprietary |
| 28 | Gemini 3.1 Pro Preview | google | 1479.2837961946548 | 100804 | Proprietary |
| 29 | Claude Sonnet 5.5 (xHigh) | anthropic | 1479.048742115561 | 9934 | Proprietary |
| 30 | Kimi K3 (Max) | moonshot | 1478.2907382795172 | 30213 | Kimi K3 license |

## 64. LMArena 文本·事实性·专家级(Expert)

- category_id: `arena_text_factuality_expert`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=expert, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 130 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Claude Opus 5.5 (High) | anthropic | 1554.2489462008793 | 1317 | Proprietary |
| 2 | Claude Opus 5 (Max) | anthropic | 1543.86325398896 | 3374 | Proprietary |
| 3 | Claude Opus 4.6 (High) | anthropic | 1543.2182934407451 | 6336 | Proprietary |
| 4 | Gemini 4 Argon (High) | google | 1540.766356730081 | 1702 | Proprietary |
| 5 | Claude Opus 4.6 | anthropic | 1535.4007074375863 | 7515 | Proprietary |
| 6 | Claude Fable 5 (High) | anthropic | 1534.5100664911301 | 4478 | Proprietary |
| 7 | Claude Opus 5 (High) | anthropic | 1534.4970334632844 | 7306 | Proprietary |
| 8 | GPT-5.5 (High) | openai | 1531.980669127894 | 6278 | Proprietary |
| 9 | GPT-5.6 Sol (xHigh) | openai | 1531.036967273306 | 4360 | Proprietary |
| 10 | GPT-5.4 (High) | openai | 1529.1253394862947 | 5238 | Proprietary |
| 11 | GPT-6.1 Sol (Max) | openai | 1527.2098241818726 | 1007 | Proprietary |
| 12 | Claude Sonnet 5.5 (xHigh) | anthropic | 1525.4931783706961 | 1160 | Proprietary |
| 13 | Claude Fable 5.1 (Max) | anthropic | 1524.7670143542628 | 1484 | Proprietary |
| 14 | GPT-5.5 | openai | 1523.6295707203685 | 6550 | Proprietary |
| 15 | Muse Wonder (Max) | meta | 1522.299046928145 | 1060 | Proprietary |
| 16 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1521.5665717948223 | 1376 | MIT |
| 17 | Kimi K3 (Max) | moonshot | 1519.8759744938084 | 3237 | Kimi K3 license |
| 18 | Claude Opus 4.7 | anthropic | 1519.7416940012104 | 5998 | Proprietary |
| 19 | Claude Opus 4.7 (High) | anthropic | 1518.9718884070253 | 5856 | Proprietary |
| 20 | GPT-5.6 Terra (xHigh) | openai | 1516.779639861456 | 5037 | Proprietary |
| 21 | GLM-5.3 (Max) | zai | 1515.9240398088964 | 2536 | MIT |
| 22 | GPT-6 Astra (Max) | openai | 1515.390729421009 | 1432 | Proprietary |
| 23 | Claude Opus 4.8 (High) | anthropic | 1515.3664674601182 | 6189 | Proprietary |
| 24 | Gemini 3.8 Flash (High) | google | 1512.046668187173 | 6172 | Proprietary |
| 25 | Gemini 3.7 Flash (High) | google | 1511.9882739873988 | 3509 | Proprietary |
| 26 | GLM-5.3-Flash | zai | 1511.5972186024628 | 4548 | MIT |
| 27 | Muse Spark 1.3 (Max) | meta | 1510.9474332077916 | 2390 | Proprietary |
| 28 | MiMo-V2.5-Pro | xiaomi | 1510.628744515714 | 6516 | MIT |
| 29 | GPT-5.4 | openai | 1509.6812311484573 | 5481 | Proprietary |
| 30 | Claude Sonnet 4.6 | anthropic | 1508.4824638206242 | 5965 | Proprietary |

## 65. LMArena 文本·事实性·法语(French)

- category_id: `arena_text_factuality_french`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=french, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 93 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Claude Opus 4.6 (High) | anthropic | 1529.5053551951037 | 2222 | Proprietary |
| 2 | Claude Opus 5 (High) | anthropic | 1524.4816454402376 | 1904 | Proprietary |
| 3 | GPT-5.4 (High) | openai | 1521.371671602375 | 1950 | Proprietary |
| 4 | GPT-5.5 (High) | openai | 1514.6855629574375 | 2092 | Proprietary |
| 5 | Claude Fable 5 (High) | anthropic | 1513.6801991107027 | 1349 | Proprietary |
| 6 | Claude Opus 4.7 (High) | anthropic | 1513.0809547019835 | 1930 | Proprietary |
| 7 | Qwen3.8-Max | alibaba | 1511.8520121173906 | 1018 | Proprietary |
| 8 | Gemini 3.6 Flash (High) | google | 1511.8188972348194 | 949 | Proprietary |
| 9 | Gemini 3.7 Flash (High) | google | 1511.6054820546478 | 839 | Proprietary |
| 10 | GPT-5.5 | openai | 1510.7615672827492 | 2122 | Proprietary |
| 11 | GLM-5.3 (Max) | zai | 1507.8465345851005 | 785 | MIT |
| 12 | Claude Opus 4.6 | anthropic | 1506.613274060856 | 2401 | Proprietary |
| 13 | Gemini 3.5 Flash (High) | google | 1506.548893894836 | 1276 | Proprietary |
| 14 | GPT-5.4 | openai | 1506.114555076219 | 1916 | Proprietary |
| 15 | Claude Opus 4.8 (High) | anthropic | 1502.0619667092692 | 1861 | Proprietary |
| 16 | GPT-5.6 Terra (xHigh) | openai | 1501.8309456333154 | 1304 | Proprietary |
| 17 | Claude Opus 4.8 | anthropic | 1501.6667894010807 | 1911 | Proprietary |
| 18 | Claude Opus 4.7 | anthropic | 1501.1414721277301 | 1940 | Proprietary |
| 19 | MiMo-V2.5-Pro | xiaomi | 1499.8326067424746 | 2381 | MIT |
| 20 | Gemini 3.1 Pro Preview | google | 1499.0061535703562 | 3563 | Proprietary |
| 21 | Claude Opus 5 (Max) | anthropic | 1498.434900864133 | 959 | Proprietary |
| 22 | GPT-5.6 Luna (xHigh) | openai | 1497.9859988510188 | 1142 | Proprietary |
| 23 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1496.83151685263 | 575 | Proprietary |
| 24 | GLM-5.3-Flash | zai | 1495.9838651978814 | 1318 | MIT |
| 25 | Kimi K3 (Max) | moonshot | 1495.6369038228027 | 1209 | Kimi K3 license |
| 26 | GPT-5.6 Sol (xHigh) | openai | 1493.8483041662057 | 1227 | Proprietary |
| 27 | Grok 4.20 Beta (Reasoning, 0309) | xai | 1492.5268339475965 | 1756 | Proprietary |
| 28 | Kimi K2.6 | moonshot | 1489.6400043247518 | 1282 | Modified MIT |
| 29 | DeepSeek-V4-Pro | deepseek | 1489.4187451560501 | 1864 | MIT |
| 30 | Gemini 3.8 Flash (High) | google | 1488.4786213379934 | 1487 | Proprietary |

## 66. LMArena 文本·事实性·德语(German)

- category_id: `arena_text_factuality_german`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=german, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 56 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 3 Pro | google | 1476.5671862476552 | 393 | Proprietary |
| 2 | GPT-5.5 | openai | 1472.775876775237 | 636 | Proprietary |
| 3 | Claude Opus 4.6 (High) | anthropic | 1472.6829844430522 | 746 | Proprietary |
| 4 | GPT-5.4 (High) | openai | 1466.7352304355868 | 653 | Proprietary |
| 5 | GPT-5.5 (High) | openai | 1464.37330116951 | 589 | Proprietary |
| 6 | GPT-5.6 Sol (xHigh) | openai | 1464.056766588712 | 277 | Proprietary |
| 7 | Claude Opus 4.7 (High) | anthropic | 1461.4856374034857 | 597 | Proprietary |
| 8 | Claude Opus 5 (High) | anthropic | 1461.1088952864097 | 459 | Proprietary |
| 9 | Claude Opus 4.7 | anthropic | 1455.5304084673508 | 611 | Proprietary |
| 10 | Claude Opus 4.6 | anthropic | 1452.9224682097624 | 779 | Proprietary |
| 11 | Gemini 3.1 Pro Preview | google | 1452.0974535513865 | 1197 | Proprietary |
| 12 | Claude Sonnet 5 (High) | anthropic | 1447.5963150281377 | 404 | Proprietary |
| 13 | Gemini 2.5 Pro | google | 1447.363080749618 | 585 | Proprietary |
| 14 | Claude Opus 4.8 (High) | anthropic | 1445.3630966981827 | 543 | Proprietary |
| 15 | Gemini 3 Flash (Minimal) | google | 1443.423843294208 | 899 | Proprietary |
| 16 | DeepSeek-V4-Pro | deepseek | 1439.3252847216768 | 564 | MIT |
| 17 | Inkling | thinky | 1436.9670364262356 | 314 | Apache 2.0 |
| 18 | Grok 4.20 Multi-Agent Beta (0309) | xai | 1435.753790511012 | 639 | Proprietary |
| 19 | Claude Opus 4.8 | anthropic | 1435.2309924796923 | 578 | Proprietary |
| 20 | MiMo-V2.5-Pro | xiaomi | 1426.8026169876605 | 699 | MIT |
| 21 | Kimi K3 (Max) | moonshot | 1426.6839663117578 | 317 | Kimi K3 license |
| 22 | GPT-5.4 | openai | 1423.8391268480766 | 628 | Proprietary |
| 23 | Claude Opus 4.5 (20251101) | anthropic | 1423.14893312179 | 608 | Proprietary |
| 24 | Grok 4.1 | xai | 1422.9208730219452 | 718 | Proprietary |
| 25 | GLM-5.1 | zai | 1422.1004556259088 | 504 | MIT |
| 26 | GPT-5.2 | openai | 1421.2223381170527 | 726 | Proprietary |
| 27 | GLM-5.3-Flash | zai | 1419.7360282362824 | 280 | MIT |
| 28 | GPT-5.1 (High) | openai | 1419.4149553731 | 381 | Proprietary |
| 29 | Qwen3.5-397B-A17B | alibaba | 1415.3149352167807 | 778 | Apache 2.0 |
| 30 | Qwen3-235B-A22B-Instruct (2507) | alibaba | 1414.3604218304686 | 605 | Apache 2.0 |

## 67. LMArena 文本·事实性·难题(Hard Prompts)

- category_id: `arena_text_factuality_hard_prompts`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=hard_prompts, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 186 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1545.6159008511327 | 2815 | Proprietary |
| 2 | Claude Opus 5.5 (High) | anthropic | 1533.041300881841 | 9364 | Proprietary |
| 3 | Gemini 4 Argon (High) | google | 1526.280099486903 | 11788 | Proprietary |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1523.4626670601333 | 11643 | Proprietary |
| 5 | Claude Opus 4.6 (High) | anthropic | 1522.5645922944354 | 54137 | Proprietary |
| 6 | Muse Wonder (Max) | meta | 1521.9357041286717 | 7153 | Proprietary |
| 7 | Claude Opus 4.6 | anthropic | 1519.9381596082958 | 58339 | Proprietary |
| 8 | Claude Opus 5 (Max) | anthropic | 1514.5553928144477 | 23643 | Proprietary |
| 9 | GPT-5.5 (High) | openai | 1513.0378436829983 | 45399 | Proprietary |
| 10 | MiMo-V2.6-Pro | xiaomi | 1511.6878662423087 | 2706 | MIT |
| 11 | GPT-5.5 | openai | 1510.7713241957017 | 47143 | Proprietary |
| 12 | GPT-5.4 (High) | openai | 1509.7046534619335 | 41979 | Proprietary |
| 13 | GPT-5.6 Sol (xHigh) | openai | 1509.3305559802525 | 29257 | Proprietary |
| 14 | Claude Fable 5 (High) | anthropic | 1508.6574239161027 | 30305 | Proprietary |
| 15 | Claude Opus 5 (High) | anthropic | 1505.5527394738742 | 49337 | Proprietary |
| 16 | Muse Spark 1.3 (Max) | meta | 1501.9822715415517 | 16740 | Proprietary |
| 17 | Muse Spark 1.2 (xHigh) | meta | 1501.8263838661137 | 9229 | Proprietary |
| 18 | Claude Opus 4.7 (High) | anthropic | 1501.5667806847314 | 43540 | Proprietary |
| 19 | GPT-5.4 | openai | 1501.276388806279 | 44548 | Proprietary |
| 20 | Claude Opus 4.7 | anthropic | 1500.9277528967755 | 44251 | Proprietary |
| 21 | Claude Sonnet 5.5 (xHigh) | anthropic | 1500.6585041452336 | 8410 | Proprietary |
| 22 | Qwen3.7-Max-Preview | alibaba | 1499.1991464921734 | 2668 | Proprietary |
| 23 | Claude Opus 4.8 (High) | anthropic | 1499.0824459297723 | 42519 | Proprietary |
| 24 | Qwen3.5-Max-Preview | alibaba | 1499.0085983984195 | 14460 | Proprietary |
| 25 | GPT-5.6 Terra (xHigh) | openai | 1498.4004120530317 | 32694 | Proprietary |
| 26 | Kimi K3 (Max) | moonshot | 1498.234176206925 | 26119 | Kimi K3 license |
| 27 | GPT-6.1 Sol (Max) | openai | 1498.0172779220748 | 7529 | Proprietary |
| 28 | GPT-6 Luna (Max) | openai | 1497.9105642956947 | 67747 | Proprietary |
| 29 | Gemini 3 Pro | google | 1497.5880684133672 | 22360 | Proprietary |
| 30 | Gemini 3.5 Flash (High) | google | 1496.689218714499 | 32412 | Proprietary |

## 68. LMArena 文本·事实性·难题·英文(Hard Prompts English)

- category_id: `arena_text_factuality_hard_prompts_english`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=hard_prompts_english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 171 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Claude Opus 5.5 (High) | anthropic | 1549.059492354127 | 3524 | Proprietary |
| 2 | Gemini 4 Carbon (High) | google | 1544.7262718177094 | 1040 | Proprietary |
| 3 | Gemini 4 Argon (High) | google | 1539.115010114374 | 4558 | Proprietary |
| 4 | Muse Wonder (Max) | meta | 1534.1229873664765 | 2817 | Proprietary |
| 5 | Claude Opus 4.6 (High) | anthropic | 1533.8276373844292 | 22184 | Proprietary |
| 6 | Claude Fable 5.1 (Max) | anthropic | 1532.5948631950214 | 4598 | Proprietary |
| 7 | Claude Opus 4.6 | anthropic | 1531.270311977988 | 24289 | Proprietary |
| 8 | Claude Opus 5 (Max) | anthropic | 1525.5054309362959 | 9350 | Proprietary |
| 9 | Claude Fable 5 (High) | anthropic | 1520.8997858973125 | 12814 | Proprietary |
| 10 | MiMo-V2.6-Pro | xiaomi | 1520.2813404459084 | 964 | MIT |
| 11 | Claude Opus 5 (High) | anthropic | 1517.9376557366763 | 19680 | Proprietary |
| 12 | Claude Sonnet 5.5 (xHigh) | anthropic | 1515.7192500687588 | 3188 | Proprietary |
| 13 | GPT-5.5 | openai | 1514.7106465943725 | 21231 | Proprietary |
| 14 | Qwen3.8-Max | alibaba | 1514.5996046207538 | 8859 | Proprietary |
| 15 | GPT-5.5 (High) | openai | 1513.1045004652474 | 20533 | Proprietary |
| 16 | Muse Spark 1.3 (Max) | meta | 1512.8507953434182 | 6379 | Proprietary |
| 17 | Muse Spark 1.2 (xHigh) | meta | 1512.5578537770275 | 3598 | Proprietary |
| 18 | Kimi K3 (Max) | moonshot | 1511.8985518767772 | 9773 | Kimi K3 license |
| 19 | GPT-5.4 (High) | openai | 1511.7779816458756 | 18364 | Proprietary |
| 20 | Claude Opus 4.7 (High) | anthropic | 1511.26092228267 | 20078 | Proprietary |
| 21 | Claude Opus 4.8 (High) | anthropic | 1510.209803700951 | 18720 | Proprietary |
| 22 | Claude Opus 4.7 | anthropic | 1509.5101052581795 | 20357 | Proprietary |
| 23 | MiMo-V2.5-Pro | xiaomi | 1509.4264650960795 | 21283 | MIT |
| 24 | GPT-5.6 Sol (xHigh) | openai | 1509.1879366893036 | 11603 | Proprietary |
| 25 | GPT-6.1 Sol (Max) | openai | 1509.0542100825064 | 2843 | Proprietary |
| 26 | Qwen3.5-Max-Preview | alibaba | 1508.9767386598332 | 5718 | Proprietary |
| 27 | Claude Sonnet 4.6 | anthropic | 1507.5973726919956 | 19926 | Proprietary |
| 28 | GLM-5.3 (Max) | zai | 1507.255897270316 | 7633 | MIT |
| 29 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1506.100380158332 | 3344 | MIT |
| 30 | MiMo-V2.6-Flash | xiaomi | 1505.3147632997452 | 4829 | MIT |

## 69. LMArena 文本·事实性·行业·商业/管理/金融运营

- category_id: `arena_text_factuality_industry_business_and_management_and_financial_operations`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=industry_business_and_management_and_financial_operations, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 162 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1512.3364517030277 | 2930 | Proprietary |
| 2 | Muse Wonder (Max) | meta | 1504.3551344858886 | 1792 | Proprietary |
| 3 | Claude Opus 5.5 (High) | anthropic | 1500.5341043222695 | 2422 | Proprietary |
| 4 | Claude Opus 4.6 (High) | anthropic | 1499.9049462280689 | 14011 | Proprietary |
| 5 | GPT-5.5 (High) | openai | 1499.8921461364987 | 12308 | Proprietary |
| 6 | GPT-5.4 (High) | openai | 1499.79574054294 | 11243 | Proprietary |
| 7 | Claude Fable 5.1 (Max) | anthropic | 1498.9856293209602 | 3230 | Proprietary |
| 8 | Claude Opus 5 (Max) | anthropic | 1498.1510213139868 | 6266 | Proprietary |
| 9 | GPT-5.5 | openai | 1495.6139056783131 | 12734 | Proprietary |
| 10 | Claude Fable 5 (High) | anthropic | 1492.5071780012734 | 8483 | Proprietary |
| 11 | Claude Opus 4.6 | anthropic | 1492.381110539908 | 15055 | Proprietary |
| 12 | Muse Spark 1.2 (xHigh) | meta | 1490.4196499048705 | 2361 | Proprietary |
| 13 | Claude Opus 4.7 (High) | anthropic | 1488.1941316730288 | 11615 | Proprietary |
| 14 | Muse Spark 1.3 (Max) | meta | 1487.1497061133014 | 4263 | Proprietary |
| 15 | Claude Opus 5 (High) | anthropic | 1486.872037322311 | 13086 | Proprietary |
| 16 | GPT-5.4 | openai | 1484.9655693468076 | 11919 | Proprietary |
| 17 | Claude Opus 4.7 | anthropic | 1484.376132391096 | 11840 | Proprietary |
| 18 | Qwen3.5-Max-Preview | alibaba | 1483.5014096816515 | 3475 | Proprietary |
| 19 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1482.4834847788827 | 2310 | MIT |
| 20 | Qwen3.8-Max | alibaba | 1482.4691159244721 | 6085 | Proprietary |
| 21 | GPT-5.6 Sol (xHigh) | openai | 1481.9027658958516 | 7714 | Proprietary |
| 22 | Gemini 3.7 Flash (High) | google | 1481.2293223509075 | 5808 | Proprietary |
| 23 | Kimi K3 (Max) | moonshot | 1478.759643888355 | 7044 | Kimi K3 license |
| 24 | Claude Opus 4.8 (High) | anthropic | 1478.5140635153482 | 11934 | Proprietary |
| 25 | Gemini 3.8 Flash (High) | google | 1478.4145162111938 | 10124 | Proprietary |
| 26 | Gemini 3.5 Flash (High) | google | 1478.0910524836509 | 8781 | Proprietary |
| 27 | MiMo-V2.6-Pro | xiaomi | 1476.981621191619 | 734 | MIT |
| 28 | Gemini 3.6 Flash (High) | google | 1476.6545165834389 | 6403 | Proprietary |
| 29 | GPT-5.6 Terra (xHigh) | openai | 1475.889940418222 | 8640 | Proprietary |
| 30 | Gemini 3 Pro | google | 1475.1243841131445 | 4824 | Proprietary |

## 70. LMArena 文本·事实性·行业·娱乐/体育/传媒

- category_id: `arena_text_factuality_industry_entertainment_and_sports_and_media`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=industry_entertainment_and_sports_and_media, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 163 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1504.9804602795684 | 1236 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1501.767042805554 | 4951 | Proprietary |
| 3 | Claude Opus 5.5 (High) | anthropic | 1496.6438488903668 | 4005 | Proprietary |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1489.2007687340745 | 5026 | Proprietary |
| 5 | Claude Opus 4.6 (High) | anthropic | 1483.2205090011216 | 17281 | Proprietary |
| 6 | Muse Wonder (Max) | meta | 1479.6749994972486 | 2960 | Proprietary |
| 7 | Claude Fable 5 (High) | anthropic | 1474.0681182812739 | 12070 | Proprietary |
| 8 | Claude Opus 4.6 | anthropic | 1469.0319416920763 | 18181 | Proprietary |
| 9 | Claude Opus 5 (Max) | anthropic | 1468.8937246420585 | 9786 | Proprietary |
| 10 | Gemini 3.7 Flash (High) | google | 1465.172390346125 | 9126 | Proprietary |
| 11 | Gemini 3.8 Flash (High) | google | 1464.4228441729747 | 15926 | Proprietary |
| 12 | Qwen3.8-Max | alibaba | 1464.3300387043034 | 9004 | Proprietary |
| 13 | Claude Opus 4.7 (High) | anthropic | 1464.1478037383868 | 14168 | Proprietary |
| 14 | Gemini 3 Pro | google | 1463.176158527263 | 4872 | Proprietary |
| 15 | Claude Opus 4.7 | anthropic | 1462.9629475461775 | 14548 | Proprietary |
| 16 | Qwen3.5-Max-Preview | alibaba | 1462.7774954088338 | 3347 | Proprietary |
| 17 | Claude Opus 5 (High) | anthropic | 1462.720798651815 | 20030 | Proprietary |
| 18 | Gemini 3.5 Flash (High) | google | 1462.4593363522752 | 11671 | Proprietary |
| 19 | Muse Spark 1.3 (Max) | meta | 1460.7587448288548 | 6589 | Proprietary |
| 20 | GPT-5.6 Sol (xHigh) | openai | 1459.8053910650563 | 11415 | Proprietary |
| 21 | Gemini 3.1 Pro Preview | google | 1458.5834265038557 | 29057 | Proprietary |
| 22 | GPT-5.5 | openai | 1458.130475071807 | 16357 | Proprietary |
| 23 | GPT-5.5 (High) | openai | 1456.5382134202991 | 15839 | Proprietary |
| 24 | MiMo-V2.6-Pro | xiaomi | 1456.36898746613 | 970 | MIT |
| 25 | Claude Sonnet 5.5 (xHigh) | anthropic | 1455.886097634237 | 3523 | Proprietary |
| 26 | Gemini 3.6 Flash (High) | google | 1454.6427149080666 | 9180 | Proprietary |
| 27 | Gemini 3.5 Flash (Medium) | google | 1453.6836688770281 | 11892 | Proprietary |
| 28 | GPT-5.4 (High) | openai | 1452.630398849543 | 12659 | Proprietary |
| 29 | Muse Spark | meta | 1450.6158098204305 | 2181 | Proprietary |
| 30 | Muse Spark 1.2 (xHigh) | meta | 1450.0614443133672 | 3684 | Proprietary |

## 71. LMArena 文本·事实性·行业·法律与政府

- category_id: `arena_text_factuality_industry_legal_and_government`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=industry_legal_and_government, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 129 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1525.2545961992967 | 1287 | Proprietary |
| 2 | Claude Opus 5 (High) | anthropic | 1521.9981393183646 | 5539 | Proprietary |
| 3 | Claude Opus 5.5 (High) | anthropic | 1521.2801384786173 | 1033 | Proprietary |
| 4 | Claude Opus 5 (Max) | anthropic | 1521.0670666636554 | 2753 | Proprietary |
| 5 | GPT-5.5 (High) | openai | 1518.332592678253 | 4676 | Proprietary |
| 6 | Claude Opus 4.6 (High) | anthropic | 1517.148868603589 | 5499 | Proprietary |
| 7 | Claude Opus 4.6 | anthropic | 1513.1934937481954 | 5721 | Proprietary |
| 8 | Muse Spark 1.2 (xHigh) | meta | 1512.9180070537293 | 988 | Proprietary |
| 9 | Claude Fable 5.1 (Max) | anthropic | 1512.3529783917638 | 1330 | Proprietary |
| 10 | GPT-5.4 (High) | openai | 1510.647229573727 | 4234 | Proprietary |
| 11 | Claude Opus 4.7 (High) | anthropic | 1508.4043656688818 | 4373 | Proprietary |
| 12 | Claude Fable 5 (High) | anthropic | 1508.3699523655328 | 3311 | Proprietary |
| 13 | GPT-5.6 Sol (xHigh) | openai | 1505.6846444144642 | 3259 | Proprietary |
| 14 | Gemini 3 Pro | google | 1505.0505255274693 | 1702 | Proprietary |
| 15 | GPT-5.5 | openai | 1502.241050429456 | 4962 | Proprietary |
| 16 | Kimi K3 (Max) | moonshot | 1502.0552795889405 | 2700 | Kimi K3 license |
| 17 | Gemini 3.5 Flash (High) | google | 1500.1021042743905 | 3530 | Proprietary |
| 18 | GPT-6 Astra (Max) | openai | 1498.242398466471 | 1230 | Proprietary |
| 19 | Qwen3.5-Max-Preview | alibaba | 1498.1921657426508 | 1309 | Proprietary |
| 20 | GPT-5.4 | openai | 1497.7477333874474 | 4329 | Proprietary |
| 21 | Gemini 3.7 Flash (High) | google | 1497.457569013045 | 2526 | Proprietary |
| 22 | Claude Sonnet 5.5 (xHigh) | anthropic | 1497.3121680861414 | 911 | Proprietary |
| 23 | Claude Opus 4.7 | anthropic | 1497.2908856727645 | 4597 | Proprietary |
| 24 | Muse Spark 1.3 (Max) | meta | 1496.4954436595528 | 1844 | Proprietary |
| 25 | Claude Opus 4.8 (High) | anthropic | 1494.640544139899 | 4700 | Proprietary |
| 26 | Gemini 3.1 Pro Preview | google | 1494.4887953870523 | 9190 | Proprietary |
| 27 | GPT-5.6 Terra (xHigh) | openai | 1494.3572271543248 | 3641 | Proprietary |
| 28 | Claude Opus 4.8 | anthropic | 1492.9455010548768 | 4754 | Proprietary |
| 29 | Gemini 3.8 Flash (High) | google | 1491.9081130314546 | 4492 | Proprietary |
| 30 | Gemini 3.5 Flash (Medium) | google | 1491.701771266409 | 3349 | Proprietary |

## 72. LMArena 文本·事实性·行业·生命/物理/社会科学

- category_id: `arena_text_factuality_industry_life_and_physical_and_social_science`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=industry_life_and_physical_and_social_science, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 153 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1532.1103170476404 | 2723 | Proprietary |
| 2 | Claude Opus 5.5 (High) | anthropic | 1530.4464593908178 | 2234 | Proprietary |
| 3 | Claude Opus 5 (Max) | anthropic | 1528.124304647573 | 5589 | Proprietary |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1526.7209938638207 | 2947 | Proprietary |
| 5 | Claude Opus 4.6 (High) | anthropic | 1520.9613184386699 | 11666 | Proprietary |
| 6 | Muse Wonder (Max) | meta | 1517.5293568920265 | 1651 | Proprietary |
| 7 | Claude Fable 5 (High) | anthropic | 1513.109973508601 | 6914 | Proprietary |
| 8 | Qwen3.5-Max-Preview | alibaba | 1512.2071485266442 | 2846 | Proprietary |
| 9 | Claude Opus 5 (High) | anthropic | 1511.8947363913205 | 11787 | Proprietary |
| 10 | Claude Opus 4.6 | anthropic | 1511.7963057787715 | 12359 | Proprietary |
| 11 | Qwen3.8-Max | alibaba | 1510.689634253673 | 5035 | Proprietary |
| 12 | Gemini 3.7 Flash (High) | google | 1508.3832000326179 | 5309 | Proprietary |
| 13 | Kimi K3 (Max) | moonshot | 1507.2419205684992 | 5770 | Kimi K3 license |
| 14 | Gemini 3.8 Flash (High) | google | 1506.8083336662842 | 9091 | Proprietary |
| 15 | GPT-5.5 | openai | 1506.738031074667 | 10490 | Proprietary |
| 16 | GPT-5.5 (High) | openai | 1506.6142382091095 | 10269 | Proprietary |
| 17 | Claude Opus 4.7 (High) | anthropic | 1505.1706898505352 | 9679 | Proprietary |
| 18 | Gemini 3.5 Flash (High) | google | 1503.9079751712102 | 7388 | Proprietary |
| 19 | Muse Spark 1.3 (Max) | meta | 1503.7715517585043 | 3728 | Proprietary |
| 20 | Claude Opus 4.7 | anthropic | 1499.8927603711415 | 9833 | Proprietary |
| 21 | Gemini 3 Pro | google | 1499.8897160266283 | 4239 | Proprietary |
| 22 | Muse Spark 1.2 (xHigh) | meta | 1499.4651292265185 | 2086 | Proprietary |
| 23 | GPT-5.4 (High) | openai | 1499.1449431369836 | 8976 | Proprietary |
| 24 | GLM-5.3 (Max) | zai | 1497.4349292985314 | 4630 | MIT |
| 25 | Claude Opus 4.8 (High) | anthropic | 1497.1097951558438 | 9560 | Proprietary |
| 26 | Gemini 3.5 Flash (Medium) | google | 1495.5781272034117 | 7202 | Proprietary |
| 27 | Gemini 3.1 Pro Preview | google | 1494.7947695825503 | 19386 | Proprietary |
| 28 | Claude Sonnet 5.5 (xHigh) | anthropic | 1493.9398677014874 | 2021 | Proprietary |
| 29 | Gemini 3.6 Flash (High) | google | 1492.7765258212723 | 5412 | Proprietary |
| 30 | GLM-5.2 (Max) | zai | 1492.1974719297777 | 8514 | MIT |

## 73. LMArena 文本·事实性·行业·数学

- category_id: `arena_text_factuality_industry_mathematical`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=industry_mathematical, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 116 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Claude Opus 5 (High) | anthropic | 1520.9879043317187 | 3635 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1513.0678555955546 | 891 | Proprietary |
| 3 | Claude Opus 5.5 (High) | anthropic | 1509.8729800273409 | 696 | Proprietary |
| 4 | Claude Opus 5 (Max) | anthropic | 1508.6685856551699 | 1743 | Proprietary |
| 5 | Claude Opus 4.6 (High) | anthropic | 1506.390589872406 | 3471 | Proprietary |
| 6 | Claude Fable 5.1 (Max) | anthropic | 1502.0601864598605 | 905 | Proprietary |
| 7 | Claude Opus 4.6 | anthropic | 1499.9416316711545 | 4021 | Proprietary |
| 8 | GPT-5.4 (High) | openai | 1497.6911878759545 | 2835 | Proprietary |
| 9 | Claude Fable 5 (High) | anthropic | 1496.9414264403533 | 2280 | Proprietary |
| 10 | GPT-5.5 (High) | openai | 1492.7154011398045 | 3296 | Proprietary |
| 11 | GPT-5.6 Sol (xHigh) | openai | 1489.7245687417858 | 2115 | Proprietary |
| 12 | Gemini 3.8 Flash (High) | google | 1488.9413364871518 | 2983 | Proprietary |
| 13 | Kimi K3 (Max) | moonshot | 1488.7886362259358 | 1796 | Kimi K3 license |
| 14 | GPT-6 Astra (Max) | openai | 1488.7648244552527 | 825 | Proprietary |
| 15 | Claude Opus 4.7 (High) | anthropic | 1487.2137400159195 | 2993 | Proprietary |
| 16 | GPT-5.5 | openai | 1485.39733236709 | 3382 | Proprietary |
| 17 | Claude Opus 4.8 (High) | anthropic | 1485.0320579383722 | 3034 | Proprietary |
| 18 | GPT-5.6 Terra (xHigh) | openai | 1483.9070097914193 | 2393 | Proprietary |
| 19 | ERNIE 5.1 | baidu | 1483.6102669099948 | 1712 | Proprietary |
| 20 | Gemini 3.5 Flash (Medium) | google | 1482.579944281256 | 2282 | Proprietary |
| 21 | Claude Opus 4.7 | anthropic | 1482.3912131398008 | 3217 | Proprietary |
| 22 | MiMo-V2.5-Pro | xiaomi | 1481.6102392438304 | 3542 | MIT |
| 23 | Grok 4.5 | xai | 1481.2136242639228 | 1849 | Proprietary |
| 24 | Muse Spark 1.3 (Max) | meta | 1480.8527257342912 | 1214 | Proprietary |
| 25 | Claude Opus 4.8 | anthropic | 1480.835185915381 | 3152 | Proprietary |
| 26 | Gemini 3.7 Flash (High) | google | 1480.7342691510157 | 1815 | Proprietary |
| 27 | Gemini 3.6 Flash (High) | google | 1479.011647812863 | 1873 | Proprietary |
| 28 | Claude Sonnet 5 (High) | anthropic | 1477.38164578804 | 2539 | Proprietary |
| 29 | GLM-5.3-Flash | zai | 1476.6320047642341 | 2363 | MIT |
| 30 | GLM-5.3 (Max) | zai | 1476.5470433072637 | 1344 | MIT |

## 74. LMArena 文本·事实性·行业·医疗健康

- category_id: `arena_text_factuality_industry_medicine_and_healthcare`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=industry_medicine_and_healthcare, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 125 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1534.2246273981132 | 1043 | Proprietary |
| 2 | Claude Opus 5 (Max) | anthropic | 1525.8943428647246 | 2417 | Proprietary |
| 3 | Qwen3.5-Max-Preview | alibaba | 1525.2775817529773 | 1208 | Proprietary |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1523.2706827586699 | 1263 | Proprietary |
| 5 | Claude Opus 5.5 (High) | anthropic | 1521.2727277481576 | 822 | Proprietary |
| 6 | Gemini 3 Pro | google | 1518.9835756658483 | 1472 | Proprietary |
| 7 | Claude Opus 4.6 (High) | anthropic | 1518.441431762828 | 4971 | Proprietary |
| 8 | Claude Opus 5 (High) | anthropic | 1517.4439450023451 | 4795 | Proprietary |
| 9 | Qwen3.8-Max | alibaba | 1516.2128779411544 | 2021 | Proprietary |
| 10 | Claude Opus 4.7 | anthropic | 1514.7043555192354 | 4122 | Proprietary |
| 11 | Kimi K3 (Max) | moonshot | 1514.5141675983834 | 2334 | Kimi K3 license |
| 12 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1514.1107211249919 | 836 | MIT |
| 13 | Claude Opus 4.6 | anthropic | 1511.9940293376555 | 5249 | Proprietary |
| 14 | Claude Opus 4.7 (High) | anthropic | 1510.5012336306072 | 4037 | Proprietary |
| 15 | Muse Spark 1.3 (Max) | meta | 1507.701024551967 | 1470 | Proprietary |
| 16 | Claude Fable 5 (High) | anthropic | 1505.786147319991 | 2827 | Proprietary |
| 17 | Gemini 3.5 Flash (High) | google | 1505.0514771255891 | 3070 | Proprietary |
| 18 | Gemini 3.8 Flash (High) | google | 1504.5259437622422 | 3587 | Proprietary |
| 19 | GPT-5.5 (High) | openai | 1503.5828309004019 | 4352 | Proprietary |
| 20 | GLM-5.3 (Max) | zai | 1503.3923188944666 | 1917 | MIT |
| 21 | ERNIE 5.1 | baidu | 1502.3189507189636 | 2393 | Proprietary |
| 22 | Gemini 2.5 Pro | google | 1502.2115746504203 | 2618 | Proprietary |
| 23 | Gemini 3.7 Flash (High) | google | 1501.9581939029188 | 2133 | Proprietary |
| 24 | GPT-5.4 (High) | openai | 1501.6278686313162 | 3863 | Proprietary |
| 25 | GPT-5.5 | openai | 1500.7353374513543 | 4421 | Proprietary |
| 26 | Claude Opus 4.8 (High) | anthropic | 1500.2618919841527 | 4111 | Proprietary |
| 27 | Gemini 3.5 Flash (Medium) | google | 1500.2173713129212 | 2949 | Proprietary |
| 28 | MiMo-V2.5-Pro | xiaomi | 1500.0657541415203 | 4510 | MIT |
| 29 | GPT-6.1 Sol (Max) | openai | 1499.4818155013086 | 720 | Proprietary |
| 30 | Gemini 3.1 Pro Preview | google | 1499.001743758357 | 8227 | Proprietary |

## 75. LMArena 文本·事实性·行业·软件与 IT 服务

- category_id: `arena_text_factuality_industry_software_and_it_services`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=industry_software_and_it_services, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 176 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1548.2291016512656 | 1661 | Proprietary |
| 2 | Claude Opus 5.5 (High) | anthropic | 1546.5412693887013 | 5088 | Proprietary |
| 3 | Gemini 4 Argon (High) | google | 1537.3721493829648 | 6582 | Proprietary |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1533.4045731071615 | 6548 | Proprietary |
| 5 | Claude Opus 4.6 (High) | anthropic | 1532.889537362487 | 31107 | Proprietary |
| 6 | Claude Opus 4.6 | anthropic | 1532.8769617018597 | 33900 | Proprietary |
| 7 | Muse Wonder (Max) | meta | 1532.2013687371361 | 4105 | Proprietary |
| 8 | MiMo-V2.6-Pro | xiaomi | 1529.7679981499339 | 1688 | MIT |
| 9 | Claude Opus 5 (Max) | anthropic | 1527.4486848183442 | 13257 | Proprietary |
| 10 | GPT-5.5 (High) | openai | 1522.5185212917518 | 27070 | Proprietary |
| 11 | Claude Fable 5 (High) | anthropic | 1520.6072195847169 | 17228 | Proprietary |
| 12 | GPT-5.4 (High) | openai | 1519.5255337294445 | 24632 | Proprietary |
| 13 | Claude Opus 5 (High) | anthropic | 1519.444469512977 | 27962 | Proprietary |
| 14 | Muse Spark 1.2 (xHigh) | meta | 1519.3942916637875 | 5387 | Proprietary |
| 15 | Claude Opus 4.7 (High) | anthropic | 1519.3909028226888 | 25681 | Proprietary |
| 16 | GPT-5.6 Sol (xHigh) | openai | 1518.362638624885 | 17325 | Proprietary |
| 17 | GPT-5.5 | openai | 1516.8228752513917 | 27928 | Proprietary |
| 18 | Claude Sonnet 5.5 (xHigh) | anthropic | 1516.6999589854167 | 4691 | Proprietary |
| 19 | Muse Spark 1.3 (Max) | meta | 1516.389277669338 | 9607 | Proprietary |
| 20 | Qwen3.7-Max-Preview | alibaba | 1515.7219614407068 | 1613 | Proprietary |
| 21 | GPT-6 Astra (Max) | openai | 1514.8578507106336 | 6485 | Proprietary |
| 22 | GPT-6.1 Sol (Max) | openai | 1513.8652775301528 | 4373 | Proprietary |
| 23 | Claude Opus 4.7 | anthropic | 1513.34536720362 | 26027 | Proprietary |
| 24 | Kimi K3 (Max) | moonshot | 1511.8350413543703 | 15409 | Kimi K3 license |
| 25 | GPT-5.6 Terra (xHigh) | openai | 1511.4307582300821 | 19261 | Proprietary |
| 26 | GPT-5.4 | openai | 1510.8250758713211 | 26087 | Proprietary |
| 27 | GPT-6 Luna (Max) | openai | 1510.3741724102597 | 38630 | Proprietary |
| 28 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1509.8352692658461 | 5493 | MIT |
| 29 | Gemini 3.7 Flash (High) | google | 1509.7359459594934 | 13152 | Proprietary |
| 30 | Claude Opus 4.8 (High) | anthropic | 1509.289787176613 | 25106 | Proprietary |

## 76. LMArena 文本·事实性·行业·写作/文学/语言

- category_id: `arena_text_factuality_industry_writing_and_literature_and_language`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=industry_writing_and_literature_and_language, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 168 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1522.408234160523 | 1330 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1513.1120070212482 | 5433 | Proprietary |
| 3 | Claude Opus 5.5 (High) | anthropic | 1512.846908423849 | 4455 | Proprietary |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1500.6156103629246 | 5746 | Proprietary |
| 5 | Claude Opus 4.6 (High) | anthropic | 1489.6130088781897 | 19786 | Proprietary |
| 6 | Claude Fable 5 (High) | anthropic | 1489.5158377100247 | 13027 | Proprietary |
| 7 | Muse Wonder (Max) | meta | 1484.268505102194 | 3305 | Proprietary |
| 8 | Claude Opus 5 (Max) | anthropic | 1483.7327160411492 | 10650 | Proprietary |
| 9 | Claude Opus 4.6 | anthropic | 1481.0578063338526 | 20220 | Proprietary |
| 10 | Claude Opus 4.7 (High) | anthropic | 1480.308139512345 | 15591 | Proprietary |
| 11 | Gemini 3.5 Flash (High) | google | 1477.1458366856432 | 12515 | Proprietary |
| 12 | Gemini 3 Pro | google | 1476.3415926652397 | 6120 | Proprietary |
| 13 | Gemini 3.7 Flash (High) | google | 1474.666993648741 | 9648 | Proprietary |
| 14 | Gemini 3.8 Flash (High) | google | 1474.5766271918887 | 17193 | Proprietary |
| 15 | Claude Opus 5 (High) | anthropic | 1474.4809000486703 | 21608 | Proprietary |
| 16 | Claude Opus 4.7 | anthropic | 1472.1170270069997 | 15958 | Proprietary |
| 17 | Qwen3.8-Max | alibaba | 1470.621323853386 | 9548 | Proprietary |
| 18 | GPT-5.5 (High) | openai | 1470.4584053300318 | 17354 | Proprietary |
| 19 | Gemini 3.1 Pro Preview | google | 1470.3084276291438 | 32081 | Proprietary |
| 20 | Claude Sonnet 5.5 (xHigh) | anthropic | 1469.6208494129423 | 3862 | Proprietary |
| 21 | GPT-5.5 | openai | 1469.2689601531852 | 17710 | Proprietary |
| 22 | Muse Spark 1.3 (Max) | meta | 1469.2301017675122 | 7274 | Proprietary |
| 23 | GPT-5.6 Sol (xHigh) | openai | 1468.9667637374987 | 12279 | Proprietary |
| 24 | Qwen3.5-Max-Preview | alibaba | 1468.032335941156 | 4065 | Proprietary |
| 25 | Claude Opus 4.8 (High) | anthropic | 1466.336627526803 | 17073 | Proprietary |
| 26 | GPT-5.4 (High) | openai | 1464.157882863476 | 14687 | Proprietary |
| 27 | Kimi K3 (Max) | moonshot | 1463.9763736018654 | 10974 | Kimi K3 license |
| 28 | Gemini 3.6 Flash (High) | google | 1463.6137798210102 | 9756 | Proprietary |
| 29 | Gemini 3.5 Flash (Medium) | google | 1463.1036937724357 | 12693 | Proprietary |
| 30 | Gemini 3 Flash | google | 1462.9653903911426 | 4767 | Proprietary |

## 77. LMArena 文本·事实性·指令遵循(Instruction Following)

- category_id: `arena_text_factuality_instruction_following`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=instruction_following, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 173 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Claude Opus 5.5 (High) | anthropic | 1525.2445333352532 | 5168 | Proprietary |
| 2 | Gemini 4 Carbon (High) | google | 1524.5874266172784 | 1509 | Proprietary |
| 3 | Gemini 4 Argon (High) | google | 1517.0804944407057 | 6667 | Proprietary |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1511.1628402097447 | 6033 | Proprietary |
| 5 | Claude Opus 4.6 (High) | anthropic | 1508.0595053316376 | 25443 | Proprietary |
| 6 | Claude Opus 5 (Max) | anthropic | 1500.3559109422156 | 12768 | Proprietary |
| 7 | Claude Opus 4.6 | anthropic | 1498.1615900336708 | 27913 | Proprietary |
| 8 | Muse Wonder (Max) | meta | 1496.5675792573372 | 3983 | Proprietary |
| 9 | Claude Fable 5 (High) | anthropic | 1494.9035184526542 | 16453 | Proprietary |
| 10 | Claude Opus 5 (High) | anthropic | 1494.7475149005359 | 26783 | Proprietary |
| 11 | GPT-5.6 Sol (xHigh) | openai | 1492.2299192511666 | 15735 | Proprietary |
| 12 | GPT-5.5 (High) | openai | 1491.1775539452246 | 23289 | Proprietary |
| 13 | GPT-5.5 | openai | 1488.9086850313881 | 24092 | Proprietary |
| 14 | Claude Opus 4.7 (High) | anthropic | 1487.5671273026276 | 21933 | Proprietary |
| 15 | Claude Sonnet 5.5 (xHigh) | anthropic | 1486.399313163282 | 4605 | Proprietary |
| 16 | MiMo-V2.6-Pro | xiaomi | 1484.8640616925827 | 1428 | MIT |
| 17 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1483.7203847710919 | 6636 | Proprietary |
| 18 | GPT-5.4 (High) | openai | 1483.706764513298 | 20400 | Proprietary |
| 19 | Claude Opus 4.7 | anthropic | 1482.8308091419492 | 22473 | Proprietary |
| 20 | Claude Opus 4.8 (High) | anthropic | 1482.342511740775 | 22608 | Proprietary |
| 21 | GPT-6.1 Sol (Max) | openai | 1481.3817834079537 | 3986 | Proprietary |
| 22 | Kimi K3 (Max) | moonshot | 1480.8072503355386 | 13620 | Kimi K3 license |
| 23 | Muse Spark 1.3 (Max) | meta | 1480.0555594337732 | 9257 | Proprietary |
| 24 | DeepSeek-V4.1-Flash-20260910 (Max) | deepseek | 1479.610822524347 | 4912 | MIT |
| 25 | Qwen3.5-Max-Preview | alibaba | 1477.9803552388573 | 6262 | Proprietary |
| 26 | Gemini 3.7 Flash (High) | google | 1477.903636427798 | 12395 | Proprietary |
| 27 | GLM-5.3 (Max) | zai | 1477.853938028212 | 10264 | MIT |
| 28 | Claude Opus 4.5 (20251101) | anthropic | 1477.8277394763186 | 16765 | Proprietary |
| 29 | Gemini 3.8 Flash (High) | google | 1477.1751672826128 | 21720 | Proprietary |
| 30 | Claude Sonnet 4.6 | anthropic | 1476.1583431070003 | 22072 | Proprietary |

## 78. LMArena 文本·事实性·日语(Japanese)

- category_id: `arena_text_factuality_japanese`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=japanese, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 51 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Claude Opus 5 (High) | anthropic | 1519.096774261804 | 578 | Proprietary |
| 2 | Gemini 3.8 Flash (High) | google | 1513.6501847478087 | 399 | Proprietary |
| 3 | GPT-5.5 (High) | openai | 1506.4842496942113 | 596 | Proprietary |
| 4 | Kimi K3 (Max) | moonshot | 1491.349409818033 | 379 | Kimi K3 license |
| 5 | GPT-5.5 | openai | 1489.5543184114827 | 550 | Proprietary |
| 6 | Claude Fable 5 (High) | anthropic | 1484.5284153448267 | 413 | Proprietary |
| 7 | Gemini 3.1 Pro Preview | google | 1483.96601886141 | 954 | Proprietary |
| 8 | GPT-5.4 (High) | openai | 1482.648260192701 | 475 | Proprietary |
| 9 | Claude Opus 4.6 (High) | anthropic | 1478.1649796803645 | 632 | Proprietary |
| 10 | Claude Opus 4.7 (High) | anthropic | 1476.638159202503 | 500 | Proprietary |
| 11 | Claude Opus 4.6 | anthropic | 1473.90375476388 | 642 | Proprietary |
| 12 | Claude Opus 4.7 | anthropic | 1466.775819873497 | 568 | Proprietary |
| 13 | GPT-5.4 | openai | 1466.7276926771378 | 467 | Proprietary |
| 14 | Gemini 3.5 Flash (Medium) | google | 1460.3362359642128 | 391 | Proprietary |
| 15 | GLM-5.3-Flash | zai | 1459.4064427145436 | 338 | MIT |
| 16 | DeepSeek-V4-Pro | deepseek | 1459.1824216627767 | 531 | MIT |
| 17 | GPT-5.6 Terra (xHigh) | openai | 1458.9297579633303 | 418 | Proprietary |
| 18 | Claude Opus 4.8 | anthropic | 1458.1240725272373 | 546 | Proprietary |
| 19 | Claude Sonnet 4.6 | anthropic | 1456.529742392459 | 558 | Proprietary |
| 20 | GLM-5.2 (Max) | zai | 1450.3004219768104 | 515 | MIT |
| 21 | Muse Spark 1.1 | meta | 1446.232867114146 | 440 | Proprietary |
| 22 | GLM-5.1 | zai | 1442.4636355818807 | 548 | MIT |
| 23 | Claude Sonnet 5 (High) | anthropic | 1441.063486711792 | 467 | Proprietary |
| 24 | Kimi K2.6 | moonshot | 1440.7918689124501 | 383 | Modified MIT |
| 25 | Claude Opus 4.8 (High) | anthropic | 1439.6811082264362 | 561 | Proprietary |
| 26 | Qwen3.5-397B-A17B | alibaba | 1434.4441575976414 | 656 | Apache 2.0 |
| 27 | DeepSeek-V4-Pro Preview (High) | deepseek | 1431.5707484892846 | 506 | MIT |
| 28 | Grok 4.20 Multi-Agent Beta (0309) | xai | 1428.2152476389808 | 442 | Proprietary |
| 29 | Grok 4.20 Beta (Reasoning, 0309) | xai | 1426.9809980809057 | 502 | Proprietary |
| 30 | Gemini 3 Flash (Minimal) | google | 1424.2481198045834 | 503 | Proprietary |

## 79. LMArena 文本·事实性·韩语(Korean)

- category_id: `arena_text_factuality_korean`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=korean, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 60 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Claude Opus 5 (Max) | anthropic | 1516.8207541981965 | 363 | Proprietary |
| 2 | Gemini 3.8 Flash (High) | google | 1495.8541567851587 | 446 | Proprietary |
| 3 | Claude Opus 5 (High) | anthropic | 1485.7017631727622 | 733 | Proprietary |
| 4 | Claude Fable 5 (High) | anthropic | 1475.5108204406235 | 525 | Proprietary |
| 5 | GPT-5.5 (High) | openai | 1463.0353144843539 | 739 | Proprietary |
| 6 | Claude Opus 4.7 | anthropic | 1461.9214166879292 | 715 | Proprietary |
| 7 | Claude Opus 4.6 | anthropic | 1461.5613761565132 | 984 | Proprietary |
| 8 | Gemini 3.1 Pro Preview | google | 1457.109430601144 | 1404 | Proprietary |
| 9 | GPT-5.6 Sol (xHigh) | openai | 1454.752762462311 | 446 | Proprietary |
| 10 | GPT-5.5 | openai | 1453.641207471149 | 749 | Proprietary |
| 11 | Gemini 3 Pro | google | 1452.1852763952968 | 340 | Proprietary |
| 12 | Claude Opus 4.6 (High) | anthropic | 1450.0603463321208 | 868 | Proprietary |
| 13 | Gemini 3.5 Flash (Medium) | google | 1444.2526580798487 | 499 | Proprietary |
| 14 | DeepSeek-V4-Pro Preview (High) | deepseek | 1440.7734895050683 | 631 | MIT |
| 15 | GPT-5.4 | openai | 1440.2411819048114 | 727 | Proprietary |
| 16 | Muse Spark 1.1 | meta | 1437.720829834499 | 464 | Proprietary |
| 17 | GPT-5.6 Terra (xHigh) | openai | 1432.4088270017132 | 492 | Proprietary |
| 18 | Claude Opus 4.7 (High) | anthropic | 1431.1429184315227 | 686 | Proprietary |
| 19 | GLM-5.2 (Max) | zai | 1430.9801572287802 | 596 | MIT |
| 20 | Claude Opus 4.8 | anthropic | 1428.4723169168294 | 645 | Proprietary |
| 21 | Claude Sonnet 5 (High) | anthropic | 1426.4340214578483 | 518 | Proprietary |
| 22 | Kimi K3 (Max) | moonshot | 1426.0381306560405 | 435 | Kimi K3 license |
| 23 | Gemini 3 Flash (Minimal) | google | 1421.754501989998 | 845 | Proprietary |
| 24 | GLM-5.3-Flash | zai | 1419.7646392841625 | 360 | MIT |
| 25 | Kimi K2.5 (Thinking) | moonshot | 1417.7716711489247 | 805 | Modified MIT |
| 26 | Gemini 2.5 Pro | google | 1417.590801941632 | 568 | Proprietary |
| 27 | MiMo-V2.5-Pro | xiaomi | 1416.9330114728239 | 840 | MIT |
| 28 | DeepSeek-V4-Pro | deepseek | 1415.961160433461 | 698 | MIT |
| 29 | Claude Opus 4.5 (20251101) | anthropic | 1414.6871303479911 | 613 | Proprietary |
| 30 | GLM-5.1 | zai | 1414.1936563532304 | 744 | MIT |

## 80. LMArena 文本·事实性·长查询(Longer Query)

- category_id: `arena_text_factuality_longer_query`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=longer_query, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 173 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1539.6796460236856 | 1999 | Proprietary |
| 2 | Gemini 4 Argon (High) | google | 1533.9452668750275 | 8243 | Proprietary |
| 3 | Claude Opus 5.5 (High) | anthropic | 1524.8719967775246 | 6548 | Proprietary |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1518.6784481203995 | 8346 | Proprietary |
| 5 | Claude Opus 4.6 (High) | anthropic | 1513.4641931776537 | 34047 | Proprietary |
| 6 | Claude Opus 4.6 | anthropic | 1510.5441856761386 | 37035 | Proprietary |
| 7 | Claude Opus 5 (Max) | anthropic | 1506.9025865425624 | 17263 | Proprietary |
| 8 | Muse Wonder (Max) | meta | 1506.7161434804416 | 5081 | Proprietary |
| 9 | Claude Fable 5 (High) | anthropic | 1504.9331730684005 | 21720 | Proprietary |
| 10 | MiMo-V2.6-Pro | xiaomi | 1502.6034740383368 | 1714 | MIT |
| 11 | GPT-5.5 (High) | openai | 1500.3952565688435 | 31352 | Proprietary |
| 12 | Claude Opus 4.7 (High) | anthropic | 1499.9008026589931 | 29254 | Proprietary |
| 13 | Claude Opus 5 (High) | anthropic | 1499.2458991349627 | 35611 | Proprietary |
| 14 | GPT-5.5 | openai | 1498.1946294247555 | 32737 | Proprietary |
| 15 | Qwen3.7-Max-Preview | alibaba | 1495.3203076907125 | 1709 | Proprietary |
| 16 | Gemini 3.8 Flash (High) | google | 1495.2667430403967 | 27797 | Proprietary |
| 17 | GPT-5.6 Sol (xHigh) | openai | 1495.1070518886029 | 20782 | Proprietary |
| 18 | Claude Opus 4.7 | anthropic | 1494.6716770151982 | 30042 | Proprietary |
| 19 | Kimi K3 (Max) | moonshot | 1492.5696527627624 | 17767 | Kimi K3 license |
| 20 | Claude Opus 4.8 (High) | anthropic | 1491.9594335343006 | 30211 | Proprietary |
| 21 | Claude Sonnet 5.5 (xHigh) | anthropic | 1491.8375005826472 | 5844 | Proprietary |
| 22 | Qwen3.5-Max-Preview | alibaba | 1491.6511708044916 | 7870 | Proprietary |
| 23 | Claude Opus 4.5 (20251101) | anthropic | 1491.447261846439 | 19275 | Proprietary |
| 24 | GPT-5.4 (High) | openai | 1491.2516549133077 | 27007 | Proprietary |
| 25 | Gemini 3.7 Flash (High) | google | 1490.7716355481857 | 15996 | Proprietary |
| 26 | Gemini 3.5 Flash (High) | google | 1490.713328423026 | 22828 | Proprietary |
| 27 | Muse Spark 1.3 (Max) | meta | 1490.5362713091483 | 11658 | Proprietary |
| 28 | Claude Opus 4.5 (High, 32K, 20251101) | anthropic | 1489.268378881308 | 6506 | Proprietary |
| 29 | Qwen3.8-Max | alibaba | 1488.9744242746835 | 15966 | Proprietary |
| 30 | Claude Opus 4.8 | anthropic | 1488.2824995119497 | 30902 | Proprietary |

## 81. LMArena 文本·事实性·数学(Math)

- category_id: `arena_text_factuality_math`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=math, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 121 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Claude Opus 5.5 (High) | anthropic | 1521.9629758817098 | 604 | Proprietary |
| 2 | Claude Opus 5 (Max) | anthropic | 1516.0451813431512 | 1473 | Proprietary |
| 3 | Claude Opus 5 (High) | anthropic | 1515.214359216033 | 3052 | Proprietary |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1513.6025554934265 | 789 | Proprietary |
| 5 | Claude Fable 5 (High) | anthropic | 1508.763277723463 | 1990 | Proprietary |
| 6 | Claude Opus 4.6 (High) | anthropic | 1505.8872490585172 | 3374 | Proprietary |
| 7 | Gemini 4 Argon (High) | google | 1505.4808648575665 | 738 | Proprietary |
| 8 | Gemini 3.8 Flash (High) | google | 1502.6506809125399 | 2484 | Proprietary |
| 9 | Muse Spark 1.3 (Max) | meta | 1501.615227159692 | 1060 | Proprietary |
| 10 | Gemini 3.7 Flash (High) | google | 1495.7755669064652 | 1507 | Proprietary |
| 11 | Claude Sonnet 5.5 (xHigh) | anthropic | 1495.7665268645787 | 489 | Proprietary |
| 12 | GPT-5.5 | openai | 1494.5951703885082 | 2993 | Proprietary |
| 13 | Claude Opus 4.6 | anthropic | 1494.1007423069786 | 3793 | Proprietary |
| 14 | Qwen3.8-Max | alibaba | 1491.6955576606322 | 1496 | Proprietary |
| 15 | GPT-6 Astra (Max) | openai | 1491.3114945342193 | 757 | Proprietary |
| 16 | Gemini 3.5 Flash (High) | google | 1490.747441320089 | 2074 | Proprietary |
| 17 | Gemini 3.6 Flash (High) | google | 1490.4385197237546 | 1538 | Proprietary |
| 18 | GPT-5.4 (High) | openai | 1490.2391301522518 | 2758 | Proprietary |
| 19 | Claude Opus 4.7 (High) | anthropic | 1488.996175465121 | 2723 | Proprietary |
| 20 | GLM-5.3-Flash | zai | 1488.8386594013384 | 2039 | MIT |
| 21 | GPT-5.5 (High) | openai | 1486.5183107753091 | 2918 | Proprietary |
| 22 | GPT-5.6 Sol (xHigh) | openai | 1485.6029864184318 | 1827 | Proprietary |
| 23 | Gemini 3.5 Flash (Medium) | google | 1485.3951915619743 | 1914 | Proprietary |
| 24 | Inkling | thinky | 1481.024908983709 | 1938 | Apache 2.0 |
| 25 | GPT-5.6 Terra (xHigh) | openai | 1480.212460700684 | 1921 | Proprietary |
| 26 | Claude Opus 4.8 (High) | anthropic | 1478.579360229566 | 2650 | Proprietary |
| 27 | Kimi K3 (Max) | moonshot | 1478.3421178209812 | 1540 | Kimi K3 license |
| 28 | Claude Opus 4.7 | anthropic | 1477.5729003590732 | 2857 | Proprietary |
| 29 | MiMo-V2.5-Pro | xiaomi | 1476.942457370086 | 3194 | MIT |
| 30 | Gemini 3 Pro | google | 1476.128117296917 | 1557 | Proprietary |

## 82. LMArena 文本·事实性·多轮对话(Multi-Turn)

- category_id: `arena_text_factuality_multi_turn`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=multi_turn, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 156 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1527.0849422264055 | 2381 | Proprietary |
| 2 | Muse Wonder (Max) | meta | 1511.8771482951424 | 1519 | Proprietary |
| 3 | Claude Opus 5.5 (High) | anthropic | 1507.2375065164056 | 1862 | Proprietary |
| 4 | Claude Opus 4.6 (High) | anthropic | 1507.0967944666927 | 11926 | Proprietary |
| 5 | Claude Fable 5 (High) | anthropic | 1503.8994389239851 | 6788 | Proprietary |
| 6 | Claude Opus 4.6 | anthropic | 1502.3025620329267 | 12975 | Proprietary |
| 7 | GPT-5.4 (High) | openai | 1499.6967025419085 | 10077 | Proprietary |
| 8 | Claude Opus 4.7 (High) | anthropic | 1497.5547197138021 | 9882 | Proprietary |
| 9 | Claude Opus 5 (Max) | anthropic | 1497.091604838824 | 4941 | Proprietary |
| 10 | Claude Opus 4.7 | anthropic | 1495.925536262117 | 10196 | Proprietary |
| 11 | Muse Spark 1.2 (xHigh) | meta | 1494.6314810918175 | 2016 | Proprietary |
| 12 | Gemini 3.8 Flash (High) | google | 1492.5186521020114 | 8432 | Proprietary |
| 13 | GPT-5.5 (High) | openai | 1492.464990097842 | 10354 | Proprietary |
| 14 | Gemini 3 Pro | google | 1492.0126919596255 | 4277 | Proprietary |
| 15 | GPT-5.5 | openai | 1490.7986220554071 | 10827 | Proprietary |
| 16 | Claude Fable 5.1 (Max) | anthropic | 1490.3488524374725 | 2376 | Proprietary |
| 17 | Kimi K3 (Max) | moonshot | 1490.3140539601482 | 5648 | Kimi K3 license |
| 18 | Gemini 3.5 Flash (High) | google | 1490.2212198912798 | 7360 | Proprietary |
| 19 | Muse Spark 1.3 (Max) | meta | 1490.0857001050367 | 3504 | Proprietary |
| 20 | Claude Opus 4.8 (High) | anthropic | 1489.8728402185734 | 10126 | Proprietary |
| 21 | Qwen3.8-Max | alibaba | 1489.510818013849 | 4889 | Proprietary |
| 22 | GPT-5.4 | openai | 1488.355962805932 | 10589 | Proprietary |
| 23 | Qwen3.5-Max-Preview | alibaba | 1486.872120818331 | 3031 | Proprietary |
| 24 | Claude Opus 5 (High) | anthropic | 1486.1666911732846 | 10679 | Proprietary |
| 25 | Gemini 3.7 Flash (High) | google | 1484.291205485028 | 4857 | Proprietary |
| 26 | Claude Opus 4.8 | anthropic | 1483.5482328336757 | 10260 | Proprietary |
| 27 | Gemini 3.6 Flash (High) | google | 1483.1715885004714 | 5301 | Proprietary |
| 28 | Gemini 3.1 Pro Preview | google | 1482.3182369329515 | 19444 | Proprietary |
| 29 | GPT-5.6 Sol (xHigh) | openai | 1481.946222888983 | 6624 | Proprietary |
| 30 | GPT-5.6 Terra (xHigh) | openai | 1480.7349461231074 | 7316 | Proprietary |

## 83. LMArena 文本·事实性·非英语(Non-English)

- category_id: `arena_text_factuality_non_english`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=non_english, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 186 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1512.56375421117 | 2908 | Proprietary |
| 2 | Claude Opus 5.5 (High) | anthropic | 1492.0759957685968 | 9290 | Proprietary |
| 3 | Gemini 4 Argon (High) | google | 1490.5700815495406 | 11333 | Proprietary |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1489.7929911356377 | 12034 | Proprietary |
| 5 | Muse Wonder (Max) | meta | 1483.7649952340084 | 6868 | Proprietary |
| 6 | Claude Opus 5 (Max) | anthropic | 1479.2824036633137 | 22045 | Proprietary |
| 7 | GPT-5.5 (High) | openai | 1478.8959800014372 | 37710 | Proprietary |
| 8 | Claude Opus 4.6 (High) | anthropic | 1478.4858783882319 | 47920 | Proprietary |
| 9 | Qwen3.7-Max-Preview | alibaba | 1475.4264702563119 | 2043 | Proprietary |
| 10 | GPT-5.4 (High) | openai | 1475.3426749735208 | 35310 | Proprietary |
| 11 | Claude Opus 4.6 | anthropic | 1474.5592506700277 | 50128 | Proprietary |
| 12 | Gemini 3 Pro | google | 1474.017540799226 | 24317 | Proprietary |
| 13 | Claude Fable 5 (High) | anthropic | 1471.6139845025882 | 26904 | Proprietary |
| 14 | GPT-5.5 | openai | 1471.5598166763007 | 38634 | Proprietary |
| 15 | Gemini 3.5 Flash (High) | google | 1468.5059225803084 | 27911 | Proprietary |
| 16 | Gemini 3.7 Flash (High) | google | 1467.9230175785979 | 20751 | Proprietary |
| 17 | Claude Opus 5 (High) | anthropic | 1467.6578272670727 | 45217 | Proprietary |
| 18 | Muse Spark 1.3 (Max) | meta | 1467.5017539713072 | 15757 | Proprietary |
| 19 | GPT-5.6 Sol (xHigh) | openai | 1467.4628231769157 | 27105 | Proprietary |
| 20 | Claude Opus 4.7 (High) | anthropic | 1467.323009996881 | 34826 | Proprietary |
| 21 | Qwen3.5-Max-Preview | alibaba | 1466.3311701748903 | 12348 | Proprietary |
| 22 | Claude Opus 4.7 | anthropic | 1465.907439152605 | 35569 | Proprietary |
| 23 | MiMo-V2.6-Pro | xiaomi | 1465.766845090518 | 2649 | MIT |
| 24 | Gemini 3.8 Flash (High) | google | 1465.7573652012939 | 36533 | Proprietary |
| 25 | Muse Spark 1.2 (xHigh) | meta | 1464.9788784181183 | 8842 | Proprietary |
| 26 | GPT-5.4 | openai | 1464.9243841549733 | 36829 | Proprietary |
| 27 | Gemini 3.1 Pro Preview | google | 1463.0929629465068 | 75451 | Proprietary |
| 28 | Gemini 3.6 Flash (High) | google | 1461.736904571856 | 20945 | Proprietary |
| 29 | GPT-6 Luna (Max) | openai | 1460.5298374806393 | 67061 | Proprietary |
| 30 | Gemini 3.5 Flash (Medium) | google | 1458.5870491610071 | 27241 | Proprietary |

## 84. LMArena 文本·事实性·综合(Overall)

- category_id: `arena_text_factuality_overall`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 188 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 1521.6115925303784 | 4483 | Proprietary |
| 2 | Claude Opus 5.5 (High) | anthropic | 1505.3758633079751 | 14849 | Proprietary |
| 3 | Claude Fable 5.1 (Max) | anthropic | 1499.3713007951937 | 19892 | Proprietary |
| 4 | Gemini 4 Argon (High) | google | 1499.039329784453 | 18399 | Proprietary |
| 5 | Muse Wonder (Max) | meta | 1497.1450515701017 | 11229 | Proprietary |
| 6 | Claude Opus 4.6 (High) | anthropic | 1492.7964209690635 | 85218 | Proprietary |
| 7 | Claude Opus 4.6 | anthropic | 1487.7123001877726 | 90114 | Proprietary |
| 8 | Claude Opus 5 (Max) | anthropic | 1487.6616212679883 | 36681 | Proprietary |
| 9 | GPT-5.5 (High) | openai | 1485.5956777847905 | 69151 | Proprietary |
| 10 | MiMo-V2.6-Pro | xiaomi | 1484.5347410091672 | 4189 | MIT |
| 11 | GPT-5.4 (High) | openai | 1484.345671988035 | 64578 | Proprietary |
| 12 | Claude Fable 5 (High) | anthropic | 1483.1497039092983 | 46601 | Proprietary |
| 13 | GPT-5.5 | openai | 1481.9170445189602 | 70771 | Proprietary |
| 14 | Gemini 3 Pro | google | 1481.522834715669 | 41084 | Proprietary |
| 15 | Qwen3.7-Max-Preview | alibaba | 1479.8669395834158 | 3926 | Proprietary |
| 16 | Muse Spark 1.3 (Max) | meta | 1479.4736607018954 | 25672 | Proprietary |
| 17 | Muse Spark 1.2 (xHigh) | meta | 1479.1987406832163 | 14436 | Proprietary |
| 18 | Claude Opus 4.7 (High) | anthropic | 1477.5357862924207 | 64912 | Proprietary |
| 19 | Claude Opus 5 (High) | anthropic | 1477.4977668793663 | 75732 | Proprietary |
| 20 | Gemini 3.5 Flash (High) | google | 1477.4750596154727 | 48503 | Proprietary |
| 21 | GPT-5.6 Sol (xHigh) | openai | 1476.9355259044692 | 45082 | Proprietary |
| 22 | Claude Opus 4.7 | anthropic | 1475.8165666705672 | 65994 | Proprietary |
| 23 | Gemini 3.7 Flash (High) | google | 1475.2510825554918 | 34346 | Proprietary |
| 24 | GPT-5.4 | openai | 1474.7993791040858 | 67609 | Proprietary |
| 25 | Qwen3.5-Max-Preview | alibaba | 1474.6657466387137 | 22516 | Proprietary |
| 26 | Claude Sonnet 5.5 (xHigh) | anthropic | 1472.7393102644478 | 13410 | Proprietary |
| 27 | Qwen3.8-Max | alibaba | 1472.2732393660872 | 36028 | Proprietary |
| 28 | Gemini 3.6 Flash (High) | google | 1471.810535239366 | 36116 | Proprietary |
| 29 | Gemini 3.8 Flash (High) | google | 1471.6903968750257 | 59680 | Proprietary |
| 30 | Gemini 3.1 Pro Preview | google | 1471.5053020340683 | 133945 | Proprietary |

## 85. LMArena 文本·事实性·波兰语(Polish)

- category_id: `arena_text_factuality_polish`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=polish, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 70 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Claude Opus 5 (Max) | anthropic | 1493.1951871354954 | 264 | Proprietary |
| 2 | Gemini 3 Pro | google | 1488.614945966477 | 868 | Proprietary |
| 3 | Claude Opus 4.6 (High) | anthropic | 1482.5219938420955 | 1029 | Proprietary |
| 4 | GPT-5.5 (High) | openai | 1479.1478126069737 | 711 | Proprietary |
| 5 | GPT-5.4 (High) | openai | 1477.3665411508987 | 876 | Proprietary |
| 6 | Gemini 3 Flash | google | 1476.4710778266162 | 708 | Proprietary |
| 7 | Gemini 3.1 Pro Preview | google | 1474.5214964487927 | 1617 | Proprietary |
| 8 | Claude Opus 5 (High) | anthropic | 1469.5294562625313 | 524 | Proprietary |
| 9 | Gemini 3.5 Flash (Medium) | google | 1468.380820474279 | 382 | Proprietary |
| 10 | GPT-5.6 Sol (xHigh) | openai | 1467.5453993241222 | 320 | Proprietary |
| 11 | GPT-5.5 | openai | 1467.1719842784828 | 766 | Proprietary |
| 12 | Claude Opus 4.7 | anthropic | 1467.0368412161379 | 703 | Proprietary |
| 13 | Claude Opus 4.6 | anthropic | 1465.012372687061 | 1073 | Proprietary |
| 14 | Claude Opus 4.7 (High) | anthropic | 1464.1449719202888 | 766 | Proprietary |
| 15 | GPT-5.4 | openai | 1457.602284405607 | 877 | Proprietary |
| 16 | Claude Opus 4.8 (High) | anthropic | 1456.9742679025471 | 643 | Proprietary |
| 17 | Gemini 2.5 Pro | google | 1455.7155940249327 | 1124 | Proprietary |
| 18 | Gemini 3 Flash (Minimal) | google | 1455.474080040843 | 1273 | Proprietary |
| 19 | Claude Opus 4.8 | anthropic | 1454.950622674444 | 671 | Proprietary |
| 20 | MiMo-V2.5-Pro | xiaomi | 1454.7211634921882 | 823 | MIT |
| 21 | Gemini 3.8 Flash (High) | google | 1452.097518023486 | 324 | Proprietary |
| 22 | Grok 4.5 | xai | 1451.2024450187932 | 306 | Proprietary |
| 23 | GPT-5.6 Terra (xHigh) | openai | 1447.8865654343288 | 400 | Proprietary |
| 24 | GPT-5.1 | openai | 1445.0193088320939 | 891 | Proprietary |
| 25 | ChatGPT-4o Latest (20250326) | openai | 1444.5651698057677 | 804 | Proprietary |
| 26 | GPT-5.2 | openai | 1441.1246231061518 | 1075 | Proprietary |
| 27 | Qwen3.5-397B-A17B | alibaba | 1440.2335517707456 | 1035 | Apache 2.0 |
| 28 | Qwen3.7-Plus | alibaba | 1439.5962805251634 | 494 | Proprietary |
| 29 | Dola Seed 2.0 Pro | bytedance | 1438.920702921545 | 1092 | Proprietary |
| 30 | GLM-5.1 | zai | 1438.844674560043 | 712 | MIT |

## 86. LMArena 文本·事实性·俄语(Russian)

- category_id: `arena_text_factuality_russian`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=russian, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 141 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Argon (High) | google | 1528.1415982624872 | 2345 | Proprietary |
| 2 | Muse Wonder (Max) | meta | 1516.3115935249584 | 1454 | Proprietary |
| 3 | Claude Opus 5.5 (High) | anthropic | 1515.3598965035494 | 1878 | Proprietary |
| 4 | Claude Fable 5.1 (Max) | anthropic | 1511.6314189314912 | 2323 | Proprietary |
| 5 | Claude Fable 5 (High) | anthropic | 1507.347142282756 | 4738 | Proprietary |
| 6 | Gemini 3.8 Flash (High) | google | 1507.039108709887 | 7472 | Proprietary |
| 7 | Gemini 3.7 Flash (High) | google | 1505.0683225576236 | 4036 | Proprietary |
| 8 | Claude Opus 5 (Max) | anthropic | 1504.0444194294014 | 4078 | Proprietary |
| 9 | Claude Opus 5 (High) | anthropic | 1500.3513503824074 | 8319 | Proprietary |
| 10 | GPT-5.4 (High) | openai | 1497.8562318394047 | 5713 | Proprietary |
| 11 | Gemini 3.5 Flash (High) | google | 1497.756628391911 | 4792 | Proprietary |
| 12 | Claude Opus 4.6 | anthropic | 1497.709327554141 | 8183 | Proprietary |
| 13 | Gemini 3.1 Pro Preview | google | 1496.1799174447938 | 12940 | Proprietary |
| 14 | Claude Opus 4.6 (High) | anthropic | 1495.1767908395 | 7880 | Proprietary |
| 15 | Claude Opus 4.7 (High) | anthropic | 1494.2829908043923 | 5659 | Proprietary |
| 16 | GPT-5.5 | openai | 1492.4251982421383 | 6250 | Proprietary |
| 17 | Muse Spark 1.3 (Max) | meta | 1492.2510514763999 | 3178 | Proprietary |
| 18 | Gemini 3 Pro | google | 1492.2503416737704 | 2834 | Proprietary |
| 19 | Qwen3.5-Max-Preview | alibaba | 1489.1182841453005 | 1952 | Proprietary |
| 20 | Claude Opus 4.7 | anthropic | 1489.0768583692475 | 5863 | Proprietary |
| 21 | GPT-5.6 Sol (xHigh) | openai | 1488.977848032594 | 4785 | Proprietary |
| 22 | Gemini 3.5 Flash (Medium) | google | 1488.1522292007726 | 4764 | Proprietary |
| 23 | Gemini 3.6 Flash (High) | google | 1487.954577552754 | 3676 | Proprietary |
| 24 | GPT-5.5 (High) | openai | 1486.6851289624724 | 6166 | Proprietary |
| 25 | Qwen3.8-Max | alibaba | 1486.4009711582084 | 4430 | Proprietary |
| 26 | Kimi K3 (Max) | moonshot | 1485.5403774341275 | 4791 | Kimi K3 license |
| 27 | Claude Opus 4.8 (High) | anthropic | 1484.6404545924952 | 6228 | Proprietary |
| 28 | MiMo-V2.6-Pro | xiaomi | 1483.5289030573053 | 603 | MIT |
| 29 | GPT-6.1 Sol (Max) | openai | 1482.7053833833734 | 1685 | Proprietary |
| 30 | Muse Spark 1.2 (xHigh) | meta | 1482.1786594353948 | 1801 | Proprietary |

## 87. LMArena 文本·事实性·西班牙语(Spanish)

- category_id: `arena_text_factuality_spanish`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=text_factuality, category=spanish, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 96 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Claude Opus 4.6 | anthropic | 1499.7481014482462 | 2357 | Proprietary |
| 2 | Claude Opus 5 (Max) | anthropic | 1489.5397368792328 | 925 | Proprietary |
| 3 | Claude Opus 4.6 (High) | anthropic | 1487.0982644316093 | 2254 | Proprietary |
| 4 | Claude Opus 4.7 (High) | anthropic | 1485.2515202129766 | 1708 | Proprietary |
| 5 | Gemini 4 Argon (High) | google | 1483.1543559185989 | 477 | Proprietary |
| 6 | Gemini 3 Pro | google | 1483.088600021993 | 775 | Proprietary |
| 7 | GPT-5.5 (High) | openai | 1481.7200058545866 | 1597 | Proprietary |
| 8 | Gemini 3.6 Flash (High) | google | 1481.3769481752965 | 807 | Proprietary |
| 9 | Claude Fable 5 (High) | anthropic | 1479.8287675574204 | 1265 | Proprietary |
| 10 | Claude Opus 5 (High) | anthropic | 1479.7127073887154 | 1936 | Proprietary |
| 11 | Gemini 3.8 Flash (High) | google | 1479.3411796134742 | 1549 | Proprietary |
| 12 | GLM-5.2 (Max) | zai | 1474.1312714752405 | 1455 | MIT |
| 13 | Gemini 3.5 Flash (Medium) | google | 1472.9692161727357 | 1139 | Proprietary |
| 14 | Gemini 3.5 Flash (High) | google | 1472.0082372315173 | 1196 | Proprietary |
| 15 | Qwen3.8-Max | alibaba | 1471.79322081817 | 918 | Proprietary |
| 16 | Gemini 3.1 Pro Preview | google | 1471.7521444424076 | 3394 | Proprietary |
| 17 | Grok 4.5 | xai | 1471.3736801493917 | 907 | Proprietary |
| 18 | Claude Opus 4.8 (High) | anthropic | 1470.9897498369967 | 1618 | Proprietary |
| 19 | Gemini 2.5 Pro | google | 1470.7516348778815 | 1285 | Proprietary |
| 20 | Claude Opus 4.7 | anthropic | 1469.7084109383516 | 1738 | Proprietary |
| 21 | Gemini 3.7 Flash (High) | google | 1469.0507425996916 | 869 | Proprietary |
| 22 | GPT-5.6 Terra (xHigh) | openai | 1468.4159903899847 | 1254 | Proprietary |
| 23 | Kimi K3 (Max) | moonshot | 1465.960421696533 | 1037 | Kimi K3 license |
| 24 | MiMo-V2.5-Pro | xiaomi | 1465.5447619509598 | 2037 | MIT |
| 25 | GPT-5.4 | openai | 1465.4043277045878 | 1643 | Proprietary |
| 26 | GPT-5.6 Sol (xHigh) | openai | 1464.6388673095755 | 1127 | Proprietary |
| 27 | GPT-5.4 (High) | openai | 1462.7403076936346 | 1646 | Proprietary |
| 28 | GPT-5.6 Luna (xHigh) | openai | 1461.6230002284349 | 1013 | Proprietary |
| 29 | Muse Spark 1.3 (Max) | meta | 1460.5930518743762 | 668 | Proprietary |
| 30 | GPT-6 Astra (Max) | openai | 1459.0235174046925 | 444 | Proprietary |

## 88. LMArena 文档处理·综合(Overall)

- category_id: `arena_document_overall`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=document, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 46 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Claude Fable 5.1 (Max) | anthropic | 1515.502516959462 | 1476 | Proprietary |
| 2 | Claude Opus 5 (High) | anthropic | 1508.2128529690349 | 16659 | Proprietary |
| 3 | Claude Opus 4.6 (High) | anthropic | 1506.9078001778482 | 29695 | Proprietary |
| 4 | Claude Opus 4.6 | anthropic | 1505.7286790450491 | 47778 | Proprietary |
| 5 | Claude Fable 5 (High) | anthropic | 1496.1414316839425 | 12600 | Proprietary |
| 6 | Claude Opus 4.7 (High) | anthropic | 1495.7325042148016 | 23567 | Proprietary |
| 7 | Claude Opus 4.7 | anthropic | 1494.9506199184295 | 23830 | Proprietary |
| 8 | GPT-5.5 (High) | openai | 1484.8258015436882 | 27774 | Proprietary |
| 9 | Claude Sonnet 4.6 | anthropic | 1481.6388483231035 | 61511 | Proprietary |
| 10 | GPT-5.5 | openai | 1481.4791095661292 | 28182 | Proprietary |
| 11 | Gemini 3.8 Flash (High) | google | 1481.3431664340421 | 7085 | Proprietary |
| 12 | GPT-5.6 Sol (xHigh) | openai | 1479.5882426747885 | 9782 | Proprietary |
| 13 | Gemini 3.7 Flash (High) | google | 1476.2386168721357 | 7830 | Proprietary |
| 14 | Claude Opus 4.8 (High) | anthropic | 1474.6366542505987 | 12180 | Proprietary |
| 15 | GPT-5.4 | openai | 1472.9886029767208 | 35425 | Proprietary |
| 16 | Muse Spark 1.3 (Max) | meta | 1472.9492669888891 | 7332 | Proprietary |
| 17 | GPT-6 Astra (Max) | openai | 1470.4313052597522 | 5842 | Proprietary |
| 18 | GPT-5.6 Terra (xHigh) | openai | 1467.5762847736378 | 11769 | Proprietary |
| 19 | Claude Opus 4.5 (20251101) | anthropic | 1465.7938294012115 | 8364 | Proprietary |
| 20 | Claude Opus 4.8 | anthropic | 1464.651081667625 | 14938 | Proprietary |
| 21 | Muse Spark 1.1 | meta | 1463.2535179095094 | 9166 | Proprietary |
| 22 | Gemini 3.5 Flash (High) | google | 1461.2264675612078 | 4292 | Proprietary |
| 23 | Gemini 3.5 Flash (Medium) | google | 1460.249380391379 | 6908 | Proprietary |
| 24 | Claude Sonnet 5 (High) | anthropic | 1459.9698283773455 | 11270 | Proprietary |
| 25 | Gemini 3.6 Flash (High) | google | 1455.4214473074794 | 3075 | Proprietary |
| 26 | GPT-5.6 Luna (xHigh) | openai | 1453.5343931917455 | 9023 | Proprietary |
| 27 | Grok 4.5 | xai | 1451.5803434781872 | 7589 | Proprietary |
| 28 | Kimi K2.6 | moonshot | 1450.5966889155284 | 11909 | Modified MIT |
| 29 | Claude Sonnet 4.5 (20250929) | anthropic | 1449.463442499946 | 33166 | Proprietary |
| 30 | Muse Spark | meta | 1443.4156972165615 | 1130 | Proprietary |

## 89. LMArena 文档·风格控制·综合(Overall)

- category_id: `arena_document_style_control_overall`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=document_style_control, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 46 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Claude Fable 5 (High) | anthropic | 1499.4530579395935 | 12600 | Proprietary |
| 2 | Claude Fable 5.1 (Max) | anthropic | 1499.0329691688416 | 1476 | Proprietary |
| 3 | Claude Opus 4.6 (High) | anthropic | 1496.2538460765109 | 29695 | Proprietary |
| 4 | Claude Opus 4.6 | anthropic | 1495.2906338373443 | 47778 | Proprietary |
| 5 | Claude Opus 4.7 | anthropic | 1494.5522209146802 | 23830 | Proprietary |
| 6 | Claude Opus 4.7 (High) | anthropic | 1494.3885603919969 | 23567 | Proprietary |
| 7 | GPT-5.6 Sol (xHigh) | openai | 1485.9317947600045 | 9782 | Proprietary |
| 8 | Claude Opus 5 (High) | anthropic | 1485.7279772196391 | 16659 | Proprietary |
| 9 | Claude Opus 4.8 (High) | anthropic | 1485.5175455935766 | 12180 | Proprietary |
| 10 | GPT-5.5 (High) | openai | 1481.9405646101613 | 27774 | Proprietary |
| 11 | GPT-5.5 | openai | 1479.7781959681556 | 28182 | Proprietary |
| 12 | Muse Spark 1.1 | meta | 1479.3492827287746 | 9166 | Proprietary |
| 13 | Claude Sonnet 4.6 | anthropic | 1477.8876085790157 | 61511 | Proprietary |
| 14 | GPT-6 Astra (Max) | openai | 1477.0481244053553 | 5842 | Proprietary |
| 15 | Claude Opus 4.8 | anthropic | 1475.6446026453198 | 14938 | Proprietary |
| 16 | Muse Spark 1.3 (Max) | meta | 1474.3887111195613 | 7332 | Proprietary |
| 17 | GPT-5.6 Terra (xHigh) | openai | 1474.006362714844 | 11769 | Proprietary |
| 18 | GPT-5.4 | openai | 1471.3351254028669 | 35425 | Proprietary |
| 19 | Claude Sonnet 5 (High) | anthropic | 1469.2949994123092 | 11270 | Proprietary |
| 20 | Gemini 3.8 Flash (High) | google | 1468.8327826115503 | 7085 | Proprietary |
| 21 | Gemini 3.7 Flash (High) | google | 1467.9237663027907 | 7830 | Proprietary |
| 22 | Claude Opus 4.5 (20251101) | anthropic | 1467.8277467942414 | 8364 | Proprietary |
| 23 | Muse Spark | meta | 1466.4238116771576 | 1130 | Proprietary |
| 24 | Grok 4.5 | xai | 1466.210532495598 | 7589 | Proprietary |
| 25 | GPT-5.6 Luna (xHigh) | openai | 1459.7964324378636 | 9023 | Proprietary |
| 26 | GPT-5.5 Instant | openai | 1459.3822410431578 | 8884 | Proprietary |
| 27 | Gemini 3.1 Pro Preview | google | 1458.9351246582428 | 52634 | Proprietary |
| 28 | Gemini 3.5 Flash (Medium) | google | 1458.3539097974297 | 6908 | Proprietary |
| 29 | Gemini 3.5 Flash (High) | google | 1454.6291295736144 | 4292 | Proprietary |
| 30 | Gemini 3.6 Flash (High) | google | 1453.5593408309503 | 3075 | Proprietary |

## 90. LMArena 搜索/联网·综合(Overall)

- category_id: `arena_search_overall`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=search, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 42 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Qwen3.8-Max | alibaba | 1259.7195724552687 | 1922 | Proprietary |
| 2 | GPT-5.6 Sol (xHigh) | openai | 1258.5049354119033 | 65771 | Proprietary |
| 3 | Claude Opus 4.6 (Search) | anthropic | 1251.8326586917497 | 172545 | Proprietary |
| 4 | GPT-5.5 (Search) | openai | 1246.8592534853078 | 125866 | Proprietary |
| 5 | Claude Opus 5 (High) | anthropic | 1239.8939722124694 | 36480 | Proprietary |
| 6 | Claude Fable 5.1 (High) | anthropic | 1238.5751039119689 | 36045 | Proprietary |
| 7 | GPT-6 Astra (Max) | openai | 1232.281256955352 | 19011 | Proprietary |
| 8 | Claude Opus 4.7 | anthropic | 1231.035568747532 | 126869 | Proprietary |
| 9 | GPT-6.1 Sol (Max) | openai | 1229.2246854129198 | 28386 | Proprietary |
| 10 | Claude Fable 5 (High) | anthropic | 1229.109001846581 | 73418 | Proprietary |
| 11 | ERNIE 5.1 | baidu | 1227.0715457412462 | 4000 | Proprietary |
| 12 | Claude Sonnet 4.6 (Search) | anthropic | 1220.2256533598038 | 173339 | Proprietary |
| 13 | Grok 4.5 | xai | 1215.4999081911824 | 111628 | Proprietary |
| 14 | Claude Opus 5.5 (Medium) | anthropic | 1214.4806161882814 | 33971 | Proprietary |
| 15 | Gemini 3.1 Pro (Grounding) | google | 1209.445413230732 | 177691 | Proprietary |
| 16 | GPT-5.2 (Search) | openai | 1207.5712338283581 | 55522 | Proprietary |
| 17 | Gemini 3 Pro (Grounding) | google | 1206.2411264526877 | 38827 | Proprietary |
| 18 | Grok 4.20 Multi-Agent Beta (0309) | xai | 1204.4623390962993 | 124909 | Proprietary |
| 19 | Claude Opus 4.8 | anthropic | 1203.7441899229082 | 105915 | Proprietary |
| 20 | GPT-5.1 (Search) | openai | 1199.4206357271803 | 62908 | Proprietary |
| 21 | GPT-5.4 (Search) | openai | 1198.8834624216252 | 125354 | Proprietary |
| 22 | Gemini 3 Flash (Grounding) | google | 1194.9338584263458 | 195985 | Proprietary |
| 23 | Grok 4.20 Beta 1 | xai | 1190.2797611418594 | 56865 | Proprietary |
| 24 | Claude Sonnet 5 (Search) | anthropic | 1188.0446274773149 | 75456 | Proprietary |
| 25 | Claude Opus 4.5 (Search) | anthropic | 1179.1043589188316 | 64890 | Proprietary |
| 26 | GPT-6 Sol (Max) | openai | 1176.2260691931986 | 14833 | Proprietary |
| 27 | GPT-5.2 (Search, Non-Reasoning) | openai | 1171.395711916183 | 79591 | Proprietary |
| 28 | Grok 4.1 Fast (Search) | xai | 1171.0545416297537 | 85731 | Proprietary |
| 29 | Grok 4 Fast (Search) | xai | 1169.9970791426485 | 43050 | Proprietary |
| 30 | Grok 4.3 | xai | 1165.6153978196785 | 127879 | Proprietary |

## 91. LMArena 搜索·事实性·综合(Overall)

- category_id: `arena_search_factuality_overall`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=search_factuality, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 40 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | GPT-5.6 Sol (xHigh) | openai | 1249.4328202092577 | 65771 | Proprietary |
| 2 | GPT-5.5 (Search) | openai | 1247.4212203340683 | 125823 | Proprietary |
| 3 | Qwen3.8-Max | alibaba | 1240.529731782623 | 1922 | Proprietary |
| 4 | GPT-6 Astra (Max) | openai | 1239.3276860925077 | 19011 | Proprietary |
| 5 | GPT-6.1 Sol (Max) | openai | 1236.124021973409 | 28386 | Proprietary |
| 6 | Claude Opus 4.6 (Search) | anthropic | 1227.3399560417934 | 172496 | Proprietary |
| 7 | GPT-5.2 (Search) | openai | 1223.9655048322732 | 55352 | Proprietary |
| 8 | Grok 4.5 | xai | 1219.4878826728332 | 111628 | Proprietary |
| 9 | Claude Fable 5.1 (High) | anthropic | 1215.032845109311 | 36045 | Proprietary |
| 10 | ERNIE 5.1 | baidu | 1214.2020637494209 | 4000 | Proprietary |
| 11 | Claude Opus 5 (High) | anthropic | 1213.8824561114075 | 36480 | Proprietary |
| 12 | GPT-5.4 (Search) | openai | 1212.5895346035688 | 125296 | Proprietary |
| 13 | Claude Fable 5 (High) | anthropic | 1212.542835820695 | 73418 | Proprietary |
| 14 | Claude Opus 4.7 | anthropic | 1211.2051046372128 | 126835 | Proprietary |
| 15 | Claude Opus 5.5 (Medium) | anthropic | 1206.8704097560367 | 33971 | Proprietary |
| 16 | GPT-5.1 (Search) | openai | 1203.2507024042925 | 62735 | Proprietary |
| 17 | GPT-6 Sol (Max) | openai | 1202.3784243074026 | 14833 | Proprietary |
| 18 | Claude Sonnet 4.6 (Search) | anthropic | 1201.6791376971858 | 173283 | Proprietary |
| 19 | GPT-5.2 (Search, Non-Reasoning) | openai | 1197.7254713678133 | 79404 | Proprietary |
| 20 | Grok 4.20 Multi-Agent Beta (0309) | xai | 1197.4803914002373 | 124857 | Proprietary |
| 21 | Gemini 3.1 Pro (Grounding) | google | 1197.1943175784631 | 177635 | Proprietary |
| 22 | Claude Opus 4.8 | anthropic | 1196.5063991201714 | 105915 | Proprietary |
| 23 | Grok 4.20 Beta 1 | xai | 1195.5563024916053 | 56692 | Proprietary |
| 24 | Gemini 3 Pro (Grounding) | google | 1193.2876003570616 | 38699 | Proprietary |
| 25 | GPT-6 Luna (Max) | openai | 1186.0838182451275 | 48977 | Proprietary |
| 26 | Claude Opus 4.5 (Search) | anthropic | 1180.5031586690402 | 64703 | Proprietary |
| 27 | Claude Sonnet 5 (Search) | anthropic | 1179.1466847371341 | 75456 | Proprietary |
| 28 | Gemini 3 Flash (Grounding) | google | 1178.8802891731664 | 195802 | Proprietary |
| 29 | Grok 4.3 | xai | 1174.5707682055302 | 127879 | Proprietary |
| 30 | Claude Sonnet 4.5 (Search) | anthropic | 1162.0432559721532 | 142816 | Proprietary |

## 92. LMArena 搜索·风格控制·综合(Overall)

- category_id: `arena_search_style_control_overall`
- 指标: Arena Score (Elo 风格；rating 字段，越高越好)
- 数据日期 (as_of): 2026-11-06
- 可回溯: config=search_style_control, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 rating（Arena Score / Elo 风格，越高越好）; 该 category 共有 42 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | GPT-5.6 Sol (xHigh) | openai | 1255.2532637421596 | 65771 | Proprietary |
| 2 | GPT-6.1 Sol (Max) | openai | 1247.3533847687343 | 28386 | Proprietary |
| 3 | GPT-6 Astra (Max) | openai | 1245.423026600643 | 19011 | Proprietary |
| 4 | GPT-6 Sol (Max) | openai | 1229.8246009535278 | 14833 | Proprietary |
| 5 | Claude Fable 5 (High) | anthropic | 1229.3168043811852 | 73418 | Proprietary |
| 6 | Qwen3.8-Max | alibaba | 1227.9048568796484 | 1922 | Proprietary |
| 7 | Claude Fable 5.1 (High) | anthropic | 1227.4464303597888 | 36045 | Proprietary |
| 8 | GPT-5.5 (Search) | openai | 1227.0513139793431 | 125866 | Proprietary |
| 9 | Claude Opus 4.6 (Search) | anthropic | 1222.0807901556614 | 172545 | Proprietary |
| 10 | Claude Opus 5 (High) | anthropic | 1213.3702336963217 | 36480 | Proprietary |
| 11 | Claude Opus 5.5 (Medium) | anthropic | 1213.0036307551766 | 33971 | Proprietary |
| 12 | Claude Opus 4.7 | anthropic | 1210.403883603185 | 126869 | Proprietary |
| 13 | GPT-6 Luna (Max) | openai | 1210.097482376096 | 48977 | Proprietary |
| 14 | Gemini 3.1 Pro (Grounding) | google | 1207.500147244191 | 177691 | Proprietary |
| 15 | Grok 4.20 Multi-Agent Beta (0309) | xai | 1206.2467030412065 | 124909 | Proprietary |
| 16 | Grok 4.5 | xai | 1204.775330339519 | 111628 | Proprietary |
| 17 | Claude Sonnet 4.6 (Search) | anthropic | 1201.2475118944205 | 173339 | Proprietary |
| 18 | Gemini 3 Pro (Grounding) | google | 1200.4971454489284 | 38827 | Proprietary |
| 19 | Grok 4.20 Beta 1 | xai | 1199.3210691846389 | 56865 | Proprietary |
| 20 | o3 (Search) | openai | 1197.1931664700912 | 20766 | Proprietary |
| 21 | GPT-5.4 (Search) | openai | 1196.3349708603973 | 125354 | Proprietary |
| 22 | Grok 4.1 Fast (Search) | xai | 1195.3480189163427 | 85731 | Proprietary |
| 23 | Claude Opus 4.8 | anthropic | 1195.0255440041856 | 105915 | Proprietary |
| 24 | Grok 4.3 | xai | 1192.8078154513767 | 127879 | Proprietary |
| 25 | ERNIE 5.1 | baidu | 1192.1419060124076 | 4000 | Proprietary |
| 26 | Claude Sonnet 5 (Search) | anthropic | 1190.7826734751793 | 75456 | Proprietary |
| 27 | GPT-5 (Search) | openai | 1188.8643532746974 | 20857 | Proprietary |
| 28 | Gemini 3 Flash (Grounding) | google | 1187.8498523271073 | 195985 | Proprietary |
| 29 | Claude Opus 4.5 (Search) | anthropic | 1186.0578767286722 | 64890 | Proprietary |
| 30 | GPT-5.1 (Search) | openai | 1183.5210153344335 | 62908 | Proprietary |

## 93. LMArena Agent 综合能力

- category_id: `arena_agent`
- 指标: Arena agent score (越高越好)
- 数据日期 (as_of): 2026-11-04
- 可回溯: config=agent, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 score（Arena 原始打分尺度，可正可负，越高越好），rank 为榜单自身排名; 该 category 共有 58 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Claude Opus 5.5 (Max) | anthropic | 0.20144840119751856 | 14169（会话） | Proprietary |
| 2 | Gemini 4 Carbon (High) | google | 0.16716595213257168 | 44873（会话） | Proprietary |
| 3 | Claude Sonnet 5.5 (Max) | anthropic | 0.15423674759515776 | 8596（会话） | Proprietary |
| 4 | GPT-6 Astra (Max) | openai | 0.1469702596284481 | 15475（会话） | Proprietary |
| 5 | Claude Fable 5.1 (Max) | anthropic | 0.13857005028518268 | 17518（会话） | Proprietary |
| 6 | GPT-6.1 Sol (Max) | openai | 0.12513945767905282 | 30285（会话） | Proprietary |
| 7 | GPT-6.1 Terra (Max) | openai | 0.11396048113208619 | 21355（会话） | Proprietary |
| 8 | Gemini 4 Argon (High) | google | 0.10525164824272239 | 52818（会话） | Proprietary |
| 9 | Muse Wonder Full (Max) | meta | 0.09422636744409608 | 32592（会话） | Proprietary |
| 10 | Claude Fable 5 (High) | anthropic | 0.078224963210975 | 51251（会话） | Proprietary |
| 11 | Claude Opus 5 (Max) | anthropic | 0.07661953023610667 | 32048（会话） | Proprietary |
| 12 | GPT-6 Sol (Max) | openai | 0.06778131892924635 | 12670（会话） | Proprietary |
| 13 | Hy4 | tencent | 0.05392249728249619 | 12700（会话） | Proprietary |
| 14 | Kimi K3.1 Pro (Max) | moonshot | 0.052922199913780096 | 18045（会话） | Kimi K3.1 Pro License |
| 15 | GPT-5.6 Sol (xHigh) | openai | 0.04572267729564615 | 45533（会话） | Proprietary |
| 16 | MiMo-V2.6-Pro | xiaomi | 0.026810364256876926 | 48735（会话） | MIT |
| 17 | Grok 4.7 (xHigh) | xai | 0.02680192300589593 | 18917（会话） | Proprietary |
| 18 | Gemini 3.8 Flash (High) | google | 0.025819514653005995 | 53068（会话） | Proprietary |
| 19 | Muse Spark 1.3 (Max) | meta | 0.025113832728772198 | 81053（会话） | Proprietary |
| 20 | Claude Sonnet 5 (High) | anthropic | 0.024429680071076675 | 41857（会话） | Proprietary |
| 21 | Muse Wonder (Max) | meta | 0.024335809889644497 | 13368（会话） | Proprietary |
| 22 | DeepSeek-V4.1-Flash-20261017 (Max) | deepseek | 0.023700399579817785 | 70887（会话） | MIT |
| 23 | GPT-6 Luna (Max) | openai | 0.018937239039092082 | 226528（会话） | Proprietary |
| 24 | GLM-5.3 (Max) | zai | 0.010890920338008515 | 96282（会话） | MIT |
| 25 | Kimi K3 (Max) | moonshot | 0.008419453885193499 | 161333（会话） | Kimi K3 license |
| 26 | Hy4 preview | tencent | 0.007490202576772596 | 101478（会话） | Apache 2.0 |
| 27 | GLM-5.2 (Max) | zai | 0.0063863950447943145 | 99315（会话） | MIT |
| 28 | Claude Haiku 5.5 (High) | anthropic | 0.006244188898989065 | 31204（会话） | Proprietary |
| 29 | Qwen3.8-Max | alibaba | 0.004788293142734283 | 80210（会话） | Proprietary |
| 30 | Grok 4.6 (xHigh) | xai | 0.004542626115501247 | 30398（会话） | Proprietary |

## 94. LMArena Agent·Shell/环境操作可靠性

- category_id: `arena_agent_bash_reliability`
- 指标: Arena agent score (越高越好)
- 数据日期 (as_of): 2026-11-04
- 可回溯: config=agent_bash_reliability, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 score（Arena 原始打分尺度，可正可负，越高越好），rank 为榜单自身排名; 该 category 共有 58 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Claude Sonnet 5 (High) | anthropic | 0.1508228006557272 | 2623（会话） | Proprietary |
| 2 | Claude Opus 5.5 (Max) | anthropic | 0.15006150155739292 | 3188（会话） | Proprietary |
| 3 | GPT-6.1 Terra (Max) | openai | 0.13519894497043167 | 5901（会话） | Proprietary |
| 4 | Claude Sonnet 5.5 (Max) | anthropic | 0.12645116230327919 | 2017（会话） | Proprietary |
| 5 | GPT-5.6 Sol (xHigh) | openai | 0.11314201452552014 | 3216（会话） | Proprietary |
| 6 | GPT-6 Sol (Max) | openai | 0.1126766987284395 | 3203（会话） | Proprietary |
| 7 | Claude Fable 5 (High) | anthropic | 0.1019304008256458 | 2928（会话） | Proprietary |
| 8 | Claude Opus 5 (Max) | anthropic | 0.10026049976757415 | 3402（会话） | Proprietary |
| 9 | Claude Fable 5.1 (Max) | anthropic | 0.10021575155052387 | 1159（会话） | Proprietary |
| 10 | Gemini 3.8 Flash (High) | google | 0.09969412697854246 | 10183（会话） | Proprietary |
| 11 | Grok 4.6 (xHigh) | xai | 0.09816708307943925 | 1715（会话） | Proprietary |
| 12 | GPT-6 Luna (Max) | openai | 0.09595902935490164 | 46371（会话） | Proprietary |
| 13 | Grok 4.7 (xHigh) | xai | 0.09442562364210391 | 4506（会话） | Proprietary |
| 14 | Muse Wonder Full (Max) | meta | 0.08401119731523302 | 8692（会话） | Proprietary |
| 15 | GPT-6 Astra (Max) | openai | 0.08003329514903396 | 1221（会话） | Proprietary |
| 16 | Kimi K3.1 Pro (Max) | moonshot | 0.07794588433184671 | 4622（会话） | Kimi K3.1 Pro License |
| 17 | Claude Haiku 5.5 (High) | anthropic | 0.0736200850543069 | 6732（会话） | Proprietary |
| 18 | GPT-6 Luna (Medium) | openai | 0.06934343344417906 | 13210（会话） | Proprietary |
| 19 | Hy4 | tencent | 0.0661550685070105 | 2526（会话） | Proprietary |
| 20 | Gemini 3.7 Flash (High) | google | 0.06260792219261105 | 3685（会话） | Proprietary |
| 21 | GPT-6.1 Sol (Max) | openai | 0.05051596565205088 | 7143（会话） | Proprietary |
| 22 | Muse Wonder (Max) | meta | 0.04973851110097044 | 3577（会话） | Proprietary |
| 23 | Qwen3.7-Max | alibaba | 0.035785046749171046 | 1044（会话） | Proprietary |
| 24 | DeepSeek-V4.1-Flash-20261017 (Max) | deepseek | 0.03204124891338392 | 19836（会话） | MIT |
| 25 | Beam 1.0 501B A23B | reflection | 0.03067998150274953 | 2654（会话） | Apache 2.0 |
| 26 | MiMo-V2.6-Pro | xiaomi | 0.02227593726946403 | 11813（会话） | MIT |
| 27 | Inkling-Small | thinky | 0.0211740013312193 | 584（会话） | Apache 2.0 |
| 28 | GPT-6 Luna (Low) | openai | 0.01937155089566736 | 7213（会话） | Proprietary |
| 29 | Muse Spark 1.3 (Max) | meta | 0.018689522433702477 | 11332（会话） | Proprietary |
| 30 | DeepSeek-V4-Pro (High, 20260813) | deepseek | 0.017976244055739776 | 1600（会话） | MIT |

## 95. LMArena Agent·任务结果明确性

- category_id: `arena_agent_task_outcome_explicit`
- 指标: Arena agent score (越高越好)
- 数据日期 (as_of): 2026-11-04
- 可回溯: config=agent_task_outcome_explicit, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 score（Arena 原始打分尺度，可正可负，越高越好），rank 为榜单自身排名; 该 category 共有 58 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Claude Opus 5.5 (Max) | anthropic | 0.21149356176594047 | 3542（会话） | Proprietary |
| 2 | Claude Sonnet 5.5 (Max) | anthropic | 0.20209566377851307 | 1880（会话） | Proprietary |
| 3 | Gemini 4 Carbon (High) | google | 0.18021330451009543 | 16278（会话） | Proprietary |
| 4 | GPT-6 Astra (Max) | openai | 0.14168478239180493 | 5496（会话） | Proprietary |
| 5 | Gemini 4 Argon (High) | google | 0.13367054239686382 | 19353（会话） | Proprietary |
| 6 | Claude Fable 5.1 (Max) | anthropic | 0.13290452897514804 | 5422（会话） | Proprietary |
| 7 | GPT-6.1 Sol (Max) | openai | 0.12189536605953533 | 10496（会话） | Proprietary |
| 8 | Muse Wonder Full (Max) | meta | 0.11441618342358784 | 12332（会话） | Proprietary |
| 9 | Claude Opus 5 (Max) | anthropic | 0.11383359574643004 | 10758（会话） | Proprietary |
| 10 | GPT-6.1 Terra (Max) | openai | 0.11133568121676851 | 7874（会话） | Proprietary |
| 11 | Hy4 | tencent | 0.07395107067915485 | 4106（会话） | Proprietary |
| 12 | Muse Wonder (Max) | meta | 0.063306868138293 | 5497（会话） | Proprietary |
| 13 | Claude Fable 5 (High) | anthropic | 0.056482940642869295 | 20387（会话） | Proprietary |
| 14 | MiMo-V2.6-Flash | xiaomi | 0.055038666979800754 | 10762（会话） | MIT |
| 15 | Grok 4.7 (xHigh) | xai | 0.05340563607082549 | 6307（会话） | Proprietary |
| 16 | MiMo-V2.6-Pro | xiaomi | 0.05249096182145585 | 16740（会话） | MIT |
| 17 | Hy4 preview | tencent | 0.045471430230065835 | 27693（会话） | Apache 2.0 |
| 18 | Qwen3.8-Max | alibaba | 0.04337652472589215 | 29168（会话） | Proprietary |
| 19 | Kimi K3.1 Pro (Max) | moonshot | 0.040177311583900144 | 7318（会话） | Kimi K3.1 Pro License |
| 20 | Muse Spark 1.3 (Max) | meta | 0.03978172592860707 | 32352（会话） | Proprietary |
| 21 | Kimi K3 (Max) | moonshot | 0.03745844957598532 | 58499（会话） | Kimi K3 license |
| 22 | GPT-6 Sol (Max) | openai | 0.03537579593082363 | 4679（会话） | Proprietary |
| 23 | DeepSeek-V4.1-Flash-20261017 (Max) | deepseek | 0.033770635542903604 | 25524（会话） | MIT |
| 24 | GLM-5.3 (Max) | zai | 0.031921715064640144 | 34275（会话） | MIT |
| 25 | GLM-5.2 (Max) | zai | 0.025384904092306537 | 33513（会话） | MIT |
| 26 | GLM-5.3-Flash | zai | 0.02316026123458137 | 37774（会话） | MIT |
| 27 | GPT-5.6 Sol (xHigh) | openai | 0.01972641080506421 | 18142（会话） | Proprietary |
| 28 | Claude Haiku 5.5 (High) | anthropic | 0.014337576670139351 | 11564（会话） | Proprietary |
| 29 | Gemini 3.8 Flash (High) | google | 0.011984819854856 | 19448（会话） | Proprietary |
| 30 | MiniMax-M3.1-Flash | minimax | 0.010977437656641498 | 3835（会话） | MiniMax Community License |

## 96. LMArena Agent·可操控性

- category_id: `arena_agent_steerability`
- 指标: Arena agent score (越高越好)
- 数据日期 (as_of): 2026-11-04
- 可回溯: config=agent_steerability, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 score（Arena 原始打分尺度，可正可负，越高越好），rank 为榜单自身排名; 该 category 共有 58 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Gemini 4 Carbon (High) | google | 0.1931931290535741 | 25869（会话） | Proprietary |
| 2 | Claude Opus 5.5 (Max) | anthropic | 0.18428280355470372 | 7190（会话） | Proprietary |
| 3 | Claude Fable 5.1 (Max) | anthropic | 0.15315588959346205 | 10014（会话） | Proprietary |
| 4 | GPT-6.1 Terra (Max) | openai | 0.15182444034674886 | 13928（会话） | Proprietary |
| 5 | GPT-6 Astra (Max) | openai | 0.14333657038536468 | 9550（会话） | Proprietary |
| 6 | Gemini 4 Argon (High) | google | 0.13518304059907676 | 30537（会话） | Proprietary |
| 7 | GPT-6.1 Sol (Max) | openai | 0.13289150003053463 | 19075（会话） | Proprietary |
| 8 | Claude Sonnet 5.5 (Max) | anthropic | 0.1239930914047766 | 4533（会话） | Proprietary |
| 9 | Muse Wonder Full (Max) | meta | 0.10650764450790412 | 21298（会话） | Proprietary |
| 10 | GPT-6 Sol (Max) | openai | 0.09983330889605269 | 7938（会话） | Proprietary |
| 11 | Claude Fable 5 (High) | anthropic | 0.08792033856887327 | 15400（会话） | Proprietary |
| 12 | Hy4 | tencent | 0.06605197488285941 | 7617（会话） | Proprietary |
| 13 | Kimi K3.1 Pro (Max) | moonshot | 0.0655115026941604 | 12335（会话） | Kimi K3.1 Pro License |
| 14 | GPT-5.6 Sol (xHigh) | openai | 0.06341587906136442 | 15848（会话） | Proprietary |
| 15 | Claude Opus 5 (Max) | anthropic | 0.053154912798258735 | 10216（会话） | Proprietary |
| 16 | GPT-6 Luna (Max) | openai | 0.04194289523604683 | 137601（会话） | Proprietary |
| 17 | Claude Sonnet 5 (High) | anthropic | 0.040254461981612255 | 10445（会话） | Proprietary |
| 18 | DeepSeek-V4.1-Flash-20261017 (Max) | deepseek | 0.034243770914607174 | 45784（会话） | MIT |
| 19 | Muse Spark 1.3 (Max) | meta | 0.03398863118572004 | 52040（会话） | Proprietary |
| 20 | Claude Haiku 5.5 (High) | anthropic | 0.03314158377449633 | 21120（会话） | Proprietary |
| 21 | Muse Wonder (Max) | meta | 0.03122025319998345 | 8963（会话） | Proprietary |
| 22 | MiMo-V2.6-Flash | xiaomi | 0.021373458300103676 | 18623（会话） | MIT |
| 23 | MiMo-V2.6-Pro | xiaomi | 0.010053963136012478 | 30232（会话） | MIT |
| 24 | GPT-5.6 Terra (xHigh) | openai | 0.008166114110854328 | 20834（会话） | Proprietary |
| 25 | GPT-6 Luna (Medium) | openai | 0.0037866169800387928 | 45384（会话） | Proprietary |
| 26 | Kimi K3 (Max) | moonshot | 0.0013451613261555861 | 63917（会话） | Kimi K3 license |
| 27 | Hy4 preview | tencent | 0.0006774770208526348 | 52569（会话） | Apache 2.0 |
| 28 | Grok 4.6 (xHigh) | xai | 0.00012900471974397476 | 15859（会话） | Proprietary |
| 29 | Gemini 3.8 Flash (High) | google | -0.0024016685951619987 | 28262（会话） | Proprietary |
| 30 | Qwen3.8-Max | alibaba | -0.0024995895183771433 | 45995（会话） | Proprietary |

## 97. LMArena Agent·工具调用幻觉

- category_id: `arena_agent_tool_hallucination`
- 指标: Arena agent score (越高越好)
- 数据日期 (as_of): 2026-11-04
- 可回溯: config=agent_tool_hallucination, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 score（Arena 原始打分尺度，可正可负，越高越好），rank 为榜单自身排名; 该 category 共有 58 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | GLM-5.3-Flash | zai | 0.008902640510079607 | 93081（会话） | MIT |
| 2 | Grok 4.6 (xHigh) | xai | 0.008902640510001447 | 29676（会话） | Proprietary |
| 3 | GPT-6 Luna (Low) | openai | 0.00890264050962486 | 37622（会话） | Proprietary |
| 4 | GLM-5.3 (Max) | zai | 0.008902640509525384 | 93698（会话） | MIT |
| 5 | GPT-6.1 Sol (Max) | openai | 0.008902640509262483 | 28960（会话） | Proprietary |
| 6 | GPT-6 Astra (Max) | openai | 0.008902640509077742 | 14833（会话） | Proprietary |
| 7 | GPT-6.1 Terra (Max) | openai | 0.008902640509020898 | 20698（会话） | Proprietary |
| 8 | Kimi K3.1 Pro (Max) | moonshot | 0.008902640508736681 | 16896（会话） | Kimi K3.1 Pro License |
| 9 | DeepSeek-V4-Pro (High, 20260813) | deepseek | 0.00890264050870826 | 7453（会话） | MIT |
| 10 | GPT-5.6 Sol (xHigh) | openai | 0.008902640508154036 | 41593（会话） | Proprietary |
| 11 | GPT-6 Luna (Medium) | openai | 0.00890264050813272 | 62140（会话） | Proprietary |
| 12 | Kimi K3 (Max) | moonshot | 0.008902326598629884 | 145582（会话） | Kimi K3 license |
| 13 | GPT-6 Sol (Max) | openai | 0.008901059891449847 | 12029（会话） | Proprietary |
| 14 | Grok 4.7 (xHigh) | xai | 0.00888656313352243 | 18381（会话） | Proprietary |
| 15 | GPT-6 Luna (Max) | openai | 0.008877772236971282 | 212812（会话） | Proprietary |
| 16 | GLM-5.2 (Max) | zai | 0.008867736420469896 | 92398（会话） | MIT |
| 17 | GPT-5.6 Terra (xHigh) | openai | 0.00875409778973335 | 39914（会话） | Proprietary |
| 18 | Muse Spark 1.1 | meta | 0.008512184691632285 | 138941（会话） | Proprietary |
| 19 | Muse Spark 1.3 (Max) | meta | 0.008437635265977406 | 77492（会话） | Proprietary |
| 20 | Claude Opus 5 (Max) | anthropic | 0.008429781934204073 | 30333（会话） | Proprietary |
| 21 | Claude Fable 5.1 (Max) | anthropic | 0.0076794161975186626 | 16864（会话） | Proprietary |
| 22 | Claude Sonnet 5.5 (Max) | anthropic | 0.007632354061946955 | 8413（会话） | Proprietary |
| 23 | Muse Spark 1.2 (xHigh) | meta | 0.0072415743289937495 | 51582（会话） | Proprietary |
| 24 | Claude Opus 5.5 (Max) | anthropic | 0.006572867773321889 | 13773（会话） | Proprietary |
| 25 | Claude Fable 5 (High) | anthropic | 0.00612490514266284 | 45774（会话） | Proprietary |
| 26 | Gemini 3.7 Flash (High) | google | 0.005844766527140166 | 58377（会话） | Proprietary |
| 27 | Gemini 4 Carbon (High) | google | 0.005127644772258577 | 43320（会话） | Proprietary |
| 28 | Claude Sonnet 5 (High) | anthropic | 0.005118701087418742 | 37408（会话） | Proprietary |
| 29 | Gemini 4 Argon (High) | google | 0.004166124522534176 | 49433（会话） | Proprietary |
| 30 | Gemini 3.8 Flash (High) | google | 0.004115174279824885 | 50358（会话） | Proprietary |

## 98. LMArena Agent·赞誉/抱怨表达

- category_id: `arena_agent_praise_complaint`
- 指标: Arena agent score (越高越好)
- 数据日期 (as_of): 2026-11-04
- 可回溯: config=agent_praise_complaint, category=overall, split=latest; 来源 LMArena Leaderboard @ https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset; 分数列为 score（Arena 原始打分尺度，可正可负，越高越好），rank 为榜单自身排名; 该 category 共有 58 个模型，本表取 rank 1-30

| Rank | 模型 | 机构 | 评分 | 票数/会话数 | 许可证 |
|---:|---|---|---:|---:|---|
| 1 | Claude Opus 5.5 (Max) | anthropic | 0.42913782151617097 | 1543（会话） | Proprietary |
| 2 | Gemini 4 Carbon (High) | google | 0.40120405826089656 | 7885（会话） | Proprietary |
| 3 | GPT-6 Astra (Max) | openai | 0.32742552746725206 | 2407（会话） | Proprietary |
| 4 | Claude Sonnet 5.5 (Max) | anthropic | 0.29711867378133383 | 837（会话） | Proprietary |
| 5 | Claude Fable 5.1 (Max) | anthropic | 0.2797175157419315 | 2540（会话） | Proprietary |
| 6 | GPT-6.1 Sol (Max) | openai | 0.2741800701303798 | 4881（会话） | Proprietary |
| 7 | Gemini 4 Argon (High) | google | 0.22866079080954782 | 9433（会话） | Proprietary |
| 8 | GPT-6.1 Terra (Max) | openai | 0.1731599305366338 | 4427（会话） | Proprietary |
| 9 | Muse Wonder Full (Max) | meta | 0.16261485460466052 | 6825（会话） | Proprietary |
| 10 | Claude Fable 5 (High) | anthropic | 0.15051894968215918 | 8995（会话） | Proprietary |
| 11 | Claude Opus 5 (Max) | anthropic | 0.1192393456998001 | 5296（会话） | Proprietary |
| 12 | GPT-6 Sol (Max) | openai | 0.1045674210990627 | 2363（会话） | Proprietary |
| 13 | Kimi K3.1 Pro (Max) | moonshot | 0.08458550265928988 | 4201（会话） | Kimi K3.1 Pro License |
| 14 | Hy4 | tencent | 0.07327675694668812 | 1969（会话） | Proprietary |
| 15 | GPT-5.6 Sol (xHigh) | openai | 0.05713611019306497 | 8423（会话） | Proprietary |
| 16 | Gemini 3.8 Flash (High) | google | 0.05264242690973686 | 10541（会话） | Proprietary |
| 17 | MiMo-V2.6-Pro | xiaomi | 0.04753055784127913 | 9567（会话） | MIT |
| 18 | GLM-5.3 (Max) | zai | 0.04374919793525722 | 19494（会话） | MIT |
| 19 | Grok 4.7 (xHigh) | xai | 0.028641523155706894 | 3476（会话） | Proprietary |
| 20 | GLM-5.2 (Max) | zai | 0.023170351423320135 | 16093（会话） | MIT |
| 21 | Muse Spark 1.3 (Max) | meta | 0.021459493682319142 | 17274（会话） | Proprietary |
| 22 | DeepSeek-V4.1-Flash-20261017 (Max) | deepseek | 0.01913389733903359 | 15332（会话） | MIT |
| 23 | Kimi K3 (Max) | moonshot | 0.01367256262321026 | 30645（会话） | Kimi K3 license |
| 24 | DeepSeek-V4-Pro (High, 20260813) | deepseek | 0.007326621912662978 | 1419（会话） | MIT |
| 25 | Qwen3.8-Max | alibaba | 0.0023027190600241054 | 15951（会话） | Proprietary |
| 26 | Hy4 preview | tencent | 0.002148777291806958 | 14762（会话） | Apache 2.0 |
| 27 | Muse Wonder (Max) | meta | -0.002546705974754926 | 3221（会话） | Proprietary |
| 28 | MiMo-V2.6-Flash | xiaomi | -0.0048163613742124856 | 5859（会话） | MIT |
| 29 | Claude Sonnet 5 (High) | anthropic | -0.010620687415345609 | 6921（会话） | Proprietary |
| 30 | GPT-6 Luna (Max) | openai | -0.011909283261533954 | 41280（会话） | Proprietary |
