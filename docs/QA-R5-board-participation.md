# QA 对照表 · 主榜实际参与度与强度对账（TASK-CATALOG-v2）

- 生成时间：2026-11-12 16:18　锚日期 `2026-11-11`　3 个月 cutoff `2026-08-11`
- 算法：每榜前 30 行 / ≥2 榜才入选 / 展示 Top30（与目录 §2 一致）
- 口径：**死榜**= 榜上没有任何模型能与本场景其它榜同名（对合成零影响，须清/换）；**截断出局**= 有可合成模型但未进 Top30（影响了 avg，属正常截断，不应删）

## 0. 汇总

| 项 | 值 |
|---|---|
| 场景数 | 50 |
| 窗口内主榜 | 240 |
| 贡献榜（有模型进 Top30） | 239 |
| **死榜**（零影响） | **1**（1 个场景受影响） |
| 截断出局榜（正常） | 0 |
| 强度不符·纯榜数口径(A) | 0 / 50 |
| 强度不符·§1.5 原文口径(B) | 10 / 50 |

> `synth`（合成参与）与 `disp`（展示参与）在本数据下逐场景相同；两者都列出是为契约留证。

## 1. 全表（50 行）

| 场景 | 中文名 | 口径 | 窗内榜 | synth | disp | Top 条数 | 声明 | 按A | 按B |
|---|---|---|---|---|---|---|---|---|---|
| `writing-en` | 英文写作 | preference | 4 | 4 | 4 | 30 | strong | strong | medium |
| `writing-zh` | 中文写作 | preference | 4 | 4 | 4 | 30 | strong | strong | medium |
| `creative-writing` | 创意写作 | preference | 3 | 3 | 3 | 29 | medium | medium | medium |
| `long-form` | 长文写作与长查询 | preference | 5 | 5 | 5 | 30 | strong | strong | medium |
| `instruction-following` | 指令遵循 | mixed | 5 | 5 | 5 | 30 | strong | strong | strong |
| `factuality` | 事实性与纠错 | mixed | 5 | 5 | 5 | 30 | strong | strong | strong |
| `multilingual-writing` | 多语言写作 | preference | 8 | 8 | 8 | 30 | strong | strong | medium |
| `multilingual-qa` | 多语言问答 | mixed | 7 | 7 | 7 | 30 | strong | strong | strong |
| `east-asian-langs` | 日韩语言任务 | preference | 6 | 6 | 6 | 30 | strong | strong | medium |
| `european-langs` | 欧洲语言任务 | preference | 8 | 8 | 8 | 30 | strong | strong | medium |
| `web-search` | 联网检索与研究 | mixed | 5 | 5 | 5 | 30 | strong | strong | strong |
| `deep-research` | 复杂浏览与深度研究 | mixed | 5 | 5 | 5 | 30 | strong | strong | strong |
| `document-qa` | 文档问答与信息抽取 | objective | 4 | 4 | 4 | 24 | strong | strong | strong |
| `knowledge-qa` | 百科知识问答 | objective | 6 | 6 | 6 | 15 | strong | strong | strong |
| `code-generation` | 通用代码生成 | mixed | 3 | 3 | 3 | 24 | medium | medium | medium |
| `code-fix` | 代码修复与缺陷解决 | objective | 6 | 6 | 6 | 30 | strong | strong | strong |
| `code-agent` | 编程与终端 Agent | objective | 5 | 5 | 5 | 30 | strong | strong | strong |
| `polyglot-code` | 多语言代码编辑 | objective | 6 | 5 | 5 | 13 | strong | strong | strong |
| `code-security` | 安全编码与漏洞修复 | objective | 3 | 3 | 3 | 19 | medium | medium | medium |
| `frontend-web` | 前端与网页开发 | mixed | 4 | 4 | 4 | 30 | strong | strong | strong |
| `scientific-code` | 科研与科学计算代码 | objective | 5 | 5 | 5 | 22 | strong | strong | strong |
| `math-competition` | 竞赛数学 | objective | 6 | 6 | 6 | 27 | strong | strong | strong |
| `math-basic` | 基础数学应用 | mixed | 3 | 3 | 3 | 24 | medium | medium | medium |
| `science-reasoning` | 科学推理 | objective | 6 | 6 | 6 | 27 | strong | strong | strong |
| `abstract-reasoning` | 抽象与空间推理 | objective | 3 | 3 | 3 | 16 | medium | medium | medium |
| `general-reasoning` | 通用推理 | mixed | 5 | 5 | 5 | 30 | strong | strong | strong |
| `tabular-analysis` | 表格数据分析 | mixed | 3 | 3 | 3 | 24 | medium | medium | medium |
| `data-viz` | 数据可视化 | mixed | 4 | 4 | 4 | 30 | strong | strong | strong |
| `retrieval-rag` | 检索增强与语义召回 | objective | 6 | 6 | 6 | 28 | strong | strong | strong |
| `finance-quant` | 金融建模与量化分析 | mixed | 8 | 8 | 8 | 30 | strong | strong | strong |
| `legal` | 法律文书与合规 | mixed | 5 | 5 | 5 | 26 | strong | strong | strong |
| `healthcare` | 医疗健康咨询 | mixed | 4 | 4 | 4 | 29 | strong | strong | strong |
| `education` | 教学与作业辅导 | mixed | 4 | 4 | 4 | 30 | strong | strong | strong |
| `science-research` | 科研辅助 | objective | 5 | 5 | 5 | 22 | strong | strong | strong |
| `business-ops` | 商业分析与运营 | preference | 3 | 3 | 3 | 30 | medium | medium | medium |
| `meeting-notes` | 会议纪要与摘要 | mixed | 3 | 3 | 3 | 28 | medium | medium | medium |
| `slides` | 演示文稿生成 | preference | 5 | 5 | 5 | 24 | strong | strong | medium |
| `spreadsheets` | 电子表格与办公自动化 | preference | 4 | 4 | 4 | 27 | strong | strong | medium |
| `pdf-workflow` | PDF 与表单处理 | objective | 3 | 3 | 3 | 13 | medium | medium | medium |
| `tool-calling` | 函数调用与工具使用 | objective | 4 | 4 | 4 | 24 | strong | strong | strong |
| `computer-use` | GUI 与计算机操作 Agent | objective | 4 | 4 | 4 | 13 | strong | strong | strong |
| `terminal-agent` | 终端与系统操作 | objective | 8 | 8 | 8 | 30 | strong | strong | strong |
| `long-horizon` | 长程任务协调编排 | mixed | 6 | 6 | 6 | 29 | strong | strong | strong |
| `customer-service` | 客服与对话 Agent | mixed | 5 | 5 | 5 | 30 | strong | strong | strong |
| `vision-understanding` | 图像理解与 VQA | mixed | 4 | 4 | 4 | 30 | strong | strong | strong |
| `ocr-doc` | OCR 与图表解析 | mixed | 4 | 4 | 4 | 30 | strong | strong | strong |
| `image-generation` | 文生图 | preference | 5 | 5 | 5 | 30 | strong | strong | medium |
| `image-edit` | 图像编辑 | preference | 4 | 4 | 4 | 29 | strong | strong | medium |
| `video` | 视频生成与理解 | mixed | 4 | 4 | 4 | 23 | strong | strong | strong |
| `speech` | 语音识别与理解 | objective | 5 | 5 | 5 | 18 | strong | strong | strong |

## 2. 死榜明细（须从目录剔除或同族替换）

| 场景 | 窗内榜 | 死榜 | 说明 |
|---|---|---|---|
| `polyglot-code` | 6 | `rh_swe_bench_verified` | 清理后窗内榜 5 张 |

## 3. 强度对账面（声明 ≠ 口径）

| 场景 | 声明 | synth | 按A(纯榜数) | 按B(§1.5 原文) | caliber |
|---|---|---|---|---|---|
| `writing-en` | strong | 4 | strong | medium | preference |
| `writing-zh` | strong | 4 | strong | medium | preference |
| `long-form` | strong | 5 | strong | medium | preference |
| `multilingual-writing` | strong | 8 | strong | medium | preference |
| `east-asian-langs` | strong | 6 | strong | medium | preference |
| `european-langs` | strong | 8 | strong | medium | preference |
| `slides` | strong | 5 | strong | medium | preference |
| `spreadsheets` | strong | 4 | strong | medium | preference |
| `image-generation` | strong | 5 | strong | medium | preference |
| `image-edit` | strong | 4 | strong | medium | preference |

## 4. 定稿顺序建议（避免返工）

1. **先清死榜**（§2）：剔除后每场景 `synth` 会下降，强度必须按清理后的值再定；
2. **再定 A/B 口径**：两种读法相差 10 个场景，差异全在「纯偏好 4+ 榜是否可 strong」；
3. **最后一次性改声明值**，Backend 再 `--sync-catalog` 重建，QA 复核一致性归零。
