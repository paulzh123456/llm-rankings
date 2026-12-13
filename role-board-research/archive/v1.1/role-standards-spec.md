# 角色榜能力标准与权重规格（W486-③④ 定稿）

> Chief-LLM 定稿 · 2026-12-09 · **v1.1-20261209**（W489 三项裁定落地：D1 取消方向翻转 / D2 style_control 40→42 / D3 tiebreak「命中总行数」定义写死）。
> 依据 Scout resource-map.md 的 21 能力大类（§4）+ bot-classification-draft.md 的 12 角色类。
> 本文件是 Toolsmith 实现（W486-④）与 Verifier 复算的唯一规格真源；改口径须改本文件并留版本。
>
> **v1.1 变更记录（2026-12-09，Chief-LLM 裁定）**
> - D1：取消 5 个「低=强」类的方向翻转。实测 `asr_en_main` rank1=WER 4.28 < rank30=6.19、`vaani` rank1=11.4，**CSV 的 rank 列已是质量序（1=最好）**，基于 rank 的百分位折算无需再翻转；翻转会把方向反掉。全部 335−排除 的类统一 `value=100×(1−pct)`。
> - D2：排除计数由正文原写的 40 更正为 **42**（除 `arena_text_style_control_*` 29 + `arena_vision_style_control_*` 11 外，另有 `arena_document_style_control_overall`、`arena_search_style_control_overall`）；保留 **290** 类。
> - D3：§一.6 tiebreak 的「命中总行数」= **模型命中的条目数**（每榜 1 条，与命中类数等价）。

## 一、通用计算口径（所有角色榜共用）

1. **数据源**：`csv/all-rankings.csv`（2026-12-08 批次，42,564 行/335 类/9 组），只读。
2. **排除**：
   - Z0 价格目录（`openrouter_*` 价格序 2 类）与 Z1 性能/速度类——非能力，一律不计入任何标准；
   - `arena_text_style_control_*` 29 类、`arena_vision_style_control_*` 11 类、外加 `arena_document_style_control_overall` 与 `arena_search_style_control_overall`（**实测共 42 类**，D2），凡 category_id 含 `style_control` 一律排除（主榜副本，防权重翻倍）；
   - `rank` 为空或 `score` 为空的行**跳过**（空分≠0 分）。
3. **方向（v1.1 修正）**：**全部类一律「rank 1 = 最强」**，不做任何翻转。原因：这批原标为「低=强」（3 个 ASR/TTS WER + 2 个 official 语音榜）的榜，其 `rank` 列本身就是按指标升序排好的质量序（rank1 = WER 最低），再翻转会反号。
4. **单类→0–100 折算**：对该榜内有效行（有 rank）计算 `pct=(rank−1)/(n_valid−1)`（rank1=最强）；统一 `value=100×(1−pct)`。n_valid<2 的榜跳过。
5. **大类聚合（模型在某能力大类的分）**：大类内该模型命中的所有类 value 取 **median**（抗小榜极值）；命中类数 <2 时照用单类值但标注 `thin=true`；0 命中=该标准无分（不填 0）。
6. **角色加权分**：`board_score = Σ w_i × cluster_i`（w=0.5/0.3/0.2，无分标准**剔除后权重归一**再计，并标注缺哪项）。同分 tiebreak 按第二高分、再按**命中总行数**（= 该模型命中的条目数，每榜 1 条，与命中类数等价）、最后按模型名。
7. **模型 id 归一**：用 `model_norm.py` 的 `_norm_model`（五段式，唯一真源）把跨源同名模型归一为一条；输出同时给归一键与原始名。
8. **小榜标注**：类行数 <10 的榜计入但加 `small_board=true` 标注（不排除，12-10 后由用户决定）。
9. **产出不写 live、不动 pool.*、不动例行任务**；全部落 `role-board-research\boards\`。

## 二、12 角色类 × 3 标准 × 权重 × 映射

| 类 | 标准1 (0.5) | 标准2 (0.3) | 标准3 (0.2) | 理由摘要 |
|---|---|---|---|---|
| A 组长/编排决策（7） | 02 Agent/工具调用/终端 | 03 推理 | 05 指令遵循 | 编排=多步工具链+决策推理；派单/验收须严格守口径 |
| B 架构设计（2） | 03 推理 | 06 长上下文 | 01 编码 | 边界/契约=结构推理；读全仓定契约；懂代码才能设计 |
| C 软件工程/编码（4） | 01 编码 | 05 指令遵循 | 06 长上下文 | 按契约实现；大代码库上下文内改码 |
| D 独立评审/终审（4） | 03 推理 | 06 长上下文 | 01 编码 | 批判性推理找缺陷；精读大 diff/文档；代码类评审须懂码 |
| E 测试/验证/质检（5） | 05 指令遵循 | 03 推理 | 01 编码 | 逐条对列不抽样=指令遵循；复算=推理；QA 写/跑测试 |
| F 数据采集/数据工程（4） | 02 Agent/工具调用 | 05 指令遵循 | 06 长上下文 | 浏览器自动化/表单/熔断=工具链长流程；风控规则须精确执行 |
| G 研究/情报侦察（4） | 19 搜索与事实性 | 21 通用知识与QA | 06 长上下文 | 调研=检索+事实验证+综合；长报告精读 |
| H 分析/决策支持（3） | 03 推理 | 17 垂域知识(金融) | 21 通用知识与QA | 投研/JD 评估=推理+金融垂域；缺垂域榜的模型归一后如实标缺 |
| I 知识编译/沉淀（5） | 06 长上下文 | 05 指令遵循 | 21 通用知识与QA | 143 散件归档=超长上下文整理；编译规则逐条执行 |
| J 文书生产（1） | 07 创作写作 | 08 多语言/语言 | 05 指令遵循 | 简历/求职信=写作+中文语言质量+定制指令 |
| K 多模态图文（2） | 09 视觉与多模态理解 | 18 文档解析与OCR | 21 通用知识与QA | 读图转写；OCR 榜直接对口；转写后仍需知识 |
| L 交付/运维/配置（4） | 02 Agent/工具调用 | 05 指令遵循 | 03 推理 | CI/发布/配置=自动化工具链；回滚步骤零容差；排障=推理 |

（大类编号沿用 resource-map.md §4：01 编码 28 类 / 02 Agent 33 / 03 推理 12 / 05 指令遵循 7 / 06 长上下文 5 / 07 创作写作 4 / 08 多语言 21 / 09 视觉 33 / 17 垂域 18 / 18 OCR 9 / 19 搜索事实 29 / 21 知识QA 34。）

## 三、产出物清单（boards\ 目录）

- `role-boards.json`：机读主文件——每角色类一段：定义、成员、3 标准（大类号+权重+聚合口径）、逐模型 {norm_key, 原始名列表, board_score, 各标准分项, 命中类数与 thin/small_board 标注}，按 board_score 降序全量；
- `role-boards.csv`：长表（role_class, rank, norm_key, display_name, board_score, s1_score, s2_score, s3_score, boards_hit, missing）；
- `role-boards-summary.md`：人读汇总——每类 top20 表 + 口径说明 + 「尚不接入日更定时、等用户拍板」显式声明；
- `role_board_builder.py`：可复算脚本（读 csv、按本规格算、写以上三件），脚本头注释写死本规格版本 **v1.1-20261209**；
- 计算明细 `role-boards-detail.json`（逐模型逐大类 median 的来源类清单），供 Verifier 复算对数。

## 四、验收标准（Verifier 独立复算用）

1. 抽 3 个角色类 × 每类 5 个模型（含 1 个无分标准项的），用独立脚本（不复用 builder 的函数，直接读 csv）复算 board_score，与产出一致（±0.01）；
2. 归一键抽查 5 组跨源同名（如 deepseek-v4.1-flash 各写法、GLM 大小写）确实合并；
3. 证明排除项生效：产出中无 style_control/价格/性能类参与（**实测排除 42 类 style_control**，D2）；
4. **方向抽查（v1.1 改）**：原 5 个「低=强」类（`asr_en_main`、`asr_multilingual`、`tts_en_main`、`official_hf-audio-open-asr-leaderboard`、`official_artpark-iisc-vaani-benchmark-v1-0`）**rank1 必须得满分 100**（v1.1 取消翻转，D1）；
5. 各角色榜 top20 降序无乱序、缺失标准有标注。
