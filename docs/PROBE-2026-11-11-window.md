# llm-rankings 时间窗口探测报告（2026-11-11 · ADR-002 依据）

- 探测人：Architect；全部数据来自真实运行脚本（命令附各节），非读代码推断
- 探测脚本：`archive/probe-window-2026-11-11.py`、`archive/probe-window-derive-2026-11-11.py`、`archive/probe-window-excluded-2026-11-11.py`、`archive/probe-routes-diff-2026-11-11.py`
- 结论先行：**as_of 是表级字段且覆盖 316/317，窗口用表级语义即可**；默认 3 个月下 307/317 张表存活，剔除的 10 张恰是 README 已标注的停更榜；派生视图（任务/派工/对照）当前全部在窗口内。另发现 **1 项新 Major（ROUTES 双份漂移，UI 派工缺 3 行）**。

## 1. as_of 覆盖与粒度（决定窗口语义）

实测（317 张表，2026-11-11 基准）：

| 组 | 表数 | as_of 覆盖 | 距今分桶 | 跨度 |
|---|---:|---:|---|---|
| official-bench | 52 | 52/52 | 全部 ≤90d | 2026-11-08 |
| arena-text | 98 | 98/98 | 全部 ≤90d | 2026-11-04~06 |
| arena-media | 47 | 46/47 | ≤90d:41 / 181-365d:2 / >365d:3 / null:1 | 2025-01-24~2026-11-06 |
| code-bench | 10 | 10/10 | ≤90d:6 / >365d:4 | 2024-11-11~2026-11-03 |
| audio-bench | 3 | 3/3 | 全部 ≤90d | 2026-11-03~06 |
| misc-bench | 5 | 5/5 | 全部 ≤90d | 2026-10-19~11-07 |
| llm-stats | 70 | 70/70 | 全部 ≤90d | 2026-11-11 |
| openrouter | 32 | 32/32 | 全部 ≤90d | 2026-11-11 |

- **as_of 是表级日期**（每表一个）。行级日期只零星存在：llm-stats `extra.scored_at` 1133/2003 行、code-bench `submission_date` 60 行、misc-bench `date` 30 行；openrouter 的 `knowledge_cutoff` 是**知识截止**，不是更新日期，不能当窗口键。
- **行级过滤不可行**：Top30 榜的 rank 是位置语义，抽掉部分行会破坏「榜」的定义（剩 18 行的 Top30 不是 Top30）；且仅 1 个组有成规模行级日期。→ 窗口语义取**表级**（ADR-002 §2.1）。
- as_of 语义按源不同（都合法，但要在文档写明）：HF 榜=上游数据日期；llm-stats=ranked_at/scored_at；official-bench=HF 聚合日期；**openrouter=目录抓取日**（源方无逐榜日期，ADR-001 已定）——意味着 OR 组在窗口语义下「刷新即新鲜」，属已知口径限制。
- 格式怪癖：`openvlm_leaderboard_main` 的 as_of 是 `2025/04/16`（斜杠格式），ISO 解析失败归为「无日期」。→ 次要修复项（构建层归一化，否则它永远进不了任何窗口）。

## 2. 窗口模拟（各档存活率）

> 模拟用 90/180/365 天近似；ADR-002 正式语义为日历月减法（2026-11-11−3m=2026-08-11）。被剔除表最新的为 2026-01-09，两种口径在当前数据下结果完全相同。

| 窗口 | 存活表 | 存活条目 | 剔除 |
|---|---:|---:|---|
| 3 个月（截止 2026-08-13） | **307/317** | 8550/8784 | 10 张（arena-media 6 + code-bench 4） |
| 6 个月 | 307/317 | 8550 | 同上（无 91-180d 段的表） |
| 12 个月 | 309/317 | 8610 | 8 张 |

3 个月窗口剔除的 10 张表逐张列出（`uv run archive/probe-window-excluded-2026-11-11.py`）：

```
arena-media  arena_vision_creative_writing                2026-01-09   30 行
arena-media  arena_vision_style_control_creative_writing  2026-01-09   30 行
arena-media  arena_text_to_image_english                  2025-02-11    8 行
arena-media  arena_text_to_image_chinese                  2025-01-24    8 行
arena-media  arena_text_to_image_russian                  2025-01-24    8 行
arena-media  openvlm_leaderboard_main                     2025/04/16   30 行
code-bench   bigcodebench_complete                        2025-04-14   30 行
code-bench   bigcodebench_instruct                        2025-04-14   30 行
code-bench   bigcodebench_elo                             2025-02-04   30 行
code-bench   big_code_models_multipl_e                    2024-11-11   30 行
```

**这 10 张正是 README §7 已标注的停更榜**（BigCodeBench/Big Code Models/OpenVLM/三语种子榜/2026-01 的两个 vision 榜）——窗口机制与「排除没有更新的旧数据」的用户意图完全吻合，且不需要为「哪些算停更」发明任何人工规则。

## 3. 派生视图的窗口影响（当前时点）

`uv run archive/probe-window-derive-2026-11-11.py`：

- **routes（派工）**：37/37 全部引用 2026-11-06/08 的榜 → 3 个月窗口内全存活（当前时点）。
- **tasks（五大任务）**：5 个任务的 boards（3/4/4/4/6 张）全部 2026-11-06~11-08 → 全存活。
- **crosssource pairs**：15/15 双板均在 3 个月内 → 全存活。
- 结论：**当前数据新鲜，窗口此刻只影响「能力榜/模型查询/总览」的表集合**；其长期价值是数据停止刷新后自动收缩有效基础（这正是用户要的语义）。

## 4. 既有 UI 数据流（实现落点）

`ui/data.json` 实测结构：`meta{groups[8], stats{n_tables:317, by_group, stale_tables, date_min/max…}}`；`tables[]` 每表已带 `as_of / stale / stale_days / lower / n / rows`；`tasks[5] / routes[37] / crosssource{coverage, note, pairs}` 为构建期预计算。`index.html` 已有 `parseHash()`（`#tab=…`）、`localStorage["hfui.cap"]`（筛选记忆）、`stale` 徽标链路（:823/:863/:1116 等）——**窗口过滤可在客户端由 as_of 直接计算，无需改 data.js 的表结构**（只需 meta 加窗口声明）。

## 5. backlog 现状核验（逐项，代码行号为今日实测）

| # | 项 | 现状（证据） | 处置建议 |
|---|---|---|---|
| b1 | 派工 ROUTES 双份漂移 | **新发现 Major**：`build_routing.py:25` ROUTES=40，`build_ui_data.py:281` ROUTES=37（注释声称「同源」，实为手抄副本）；md 40 行 vs data.js routes 37 行，缺「BFCL v4 / tau3-banking / 编程跨榜综合」3 条 LLM Stats 行（用户在 UI 看不到） | **修**：ROUTES 移入单一真源（source_registry 或独立模块），两个构建脚本 import；3 条缺失行自动回归 |
| b2 | modalities "text,text" | `fetch_openrouter.py:216-219` 输入+输出逗号拼接 | **修**：改 `in→out` 格式（相同时去重），fetcher 层一行级改动 |
| b3 | `:batch`/`:free` 变体占榜 | 实测 AA/DA 榜 3/3、4/4 并列来自 `:batch` 变体 | **修**：AA/DA 按 base slug 去重（保留首个/最优，原始条数记 notes）——与 llm-stats 既有去重约定一致；价格目录不去重（价格不同即不同行） |
| b4 | `~/.dsh/.env` 超范围读取 | `fetch_openrouter.py:116-121` 实际存在 | **修**：删除该步，收敛为 env → secrets.env（与本任务规则字面一致） |
| b5 | serve_ui 暴露 .py 源码 / IPv6 Host 失效 | `serve_ui.py:218-226` 任意 ui/ 文件 200；`:154` `split(":")[0]` 使 `[::1]` 白名单项永不命中 | **修**：`.py` 一律 404；`_host_ok` 改为取 `hostname` 正确解析 |
| b6 | 派工表头「OpenRouter 行」文案不符 | `任务派工速查表.md:3` 声称有 OR 行，实际 ROUTES 无 | **修**：文案改为条件式或删除（ROUTES 收敛后顺手改） |
| b7 | as_of 斜杠格式 | `openvlm_leaderboard_main` as_of=`2025/04/16` | **修**：构建层归一化为 ISO（否则该表永远「无日期」） |
| b8 | 报告 <30 行告警噪音 | `build_report.py:111` 78 条逐行告警 | **修**（低优先）：聚合为一行汇总 |
| b9 | 价格目录 469 行全量渲染 | UI 显示条数选择器已有 Top10/30/全部 | **修**（Frontend）：价格表默认生效「显示条数」（默认 30），不新造机制 |
| b10 | 模型查询跨源命名不统一 | OR 用 `org/model`，HF 用裸名 | **小修**：查询匹配用归一化名（复用 crosssource 的 `_norm_model` 口径），展示保留原 id；不强行改显示 |
| b11 | `source_registry.fetchers()` 死导出 | 无消费方 | **修**：窗口实现若不用则删除 |
| b12 | 旧 7 组未重拉 | 本轮 as_of 显示 official/llmstats/OR/audio/misc 均为 11-03~11-11 新鲜数据 | **不修**（合理豁免）：设计不依赖重拉；QA 阶段可选做一次全量重拉作为端到端验证 |
| b13 | Docker 镜像重建 | QA 已重建 v2.1.0 并冒烟 | **不修**：交付阶段 DevOps 常规事项 |
| b14 | verify_sample 联网复跑 | Reviewer 未独立复跑（仅 selftest 6/6） | QA 阶段纳入（DRIFT 判定已上线，正好用真实漂移复验） |

## 6. 给 ADR-002 的输入

1. 窗口=表级 as_of；默认 3 个月；档位 1/3/6/12/全部 + 自定义；「无日期」表在窗口视图剔除并计数（可切「全部」找回）。
2. 窗口是纯派生视图：raw/csv 全量保留，UI 客户端过滤 + md 报告构建期 `--window-months`（默认 3）。
3. b1 是本阶段必须一并修的 Major（它与窗口的派工过滤落在同一处代码，顺手根治）。
