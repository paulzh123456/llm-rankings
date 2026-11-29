# 周期#2 Stage1 契约与根因定性（Architect · 2026-11-29）

实测基线：HEAD `802fd52`；`任务场景Top30.md` 当前有未提交修改（git status M）；raw/audio-bench.json asr_multilingual 表 30 行、23 行 score=null；ui/data.json meta.failed_sources 恰 16 条。

## ① 改名契约：「任务场景Top30.md」→「任务场景.md」

**命名理由**：与既有「任务派工速查表.md」同风格（中文名、无冗余限定）；页面标签与刷新步骤标签均已去 Top30（「任务场景」「重建任务场景」）；「每场景展示 Top30」是视图参数非文件属性。否决「任务场景合成榜.md」（更长，README 描述已含「合成榜」）。**不动 `模型能力排行榜-Top30.md`**（另一产物，不在范围）。

**全域引用扫描结果（实测）**：库内 16 处 + 库外 1 处；wiki/门禁断言/跨机共享登记 **零命中**（AI-workspace 全域 + AI-projects 其余 24 个根目录均扫过）；`selfcheck.py` 无文件名断言（「任务场景不变量」经 task_defs 间接依赖 MD 常量，改常量自动跟随）；cicheck（AI-settings 仓）零命中。

**逐点改法清单**：

| # | 文件:行 | 现状 | 改法 |
|---|---|---|---|
| 1 | build_task_matrix.py:26 | `OUT = HERE / "任务场景Top30.md"` | 改字符串（产物名唯一写真源） |
| 2 | task_defs.py:55 | `MD = HERE / "任务场景Top30.md"` | 改字符串（verify 契约输入） |
| 3 | task_defs.py:33 | docstring 三方一致说明 | 改文案 |
| 4 | task_defs.py:486 | docstring「从《任务场景Top30.md》解析」 | 改文案 |
| 5-8 | README.md:26/78/153/203 | 表格/口径说明/目录树/verify 命令 | 改文件名引用 |
| 9-11 | build_ui_data.py:593/1022/1324 | 三处注释 | 改文案 |
| 12 | docs/TASK-CATALOG-v2.md:46 | 报告文件名说明 | 改（「报告仍只展示前 30 名」事实保留） |
| 13-16 | docs/QA-R6:85 / QA-R7:93 / QA-R11:21 / QA-R21:80 | 历史证据中的文件名+hash | 改文件名字符串（hash 对内容不对文件名，不失效；改后全域 grep 零残留） |
| 17 | 文件本身 | git 跟踪、当前有未提交修改 | `git mv 任务场景Top30.md 任务场景.md`，与引用更新同一 commit（保留历史、含当前未提交修改） |
| 18 | **库外** ops\llm-infra\evidence\P1-10\role-matrix-draft-2026-11-17.md:9 | 他线（Chief-LLM/Scout）草案，2 处提及（v0.2 复算范围 + 口径三源） | **跨线文档，本线不擅动**：由 Chief-Dev 协调 Chief-LLM 确认后改（草案性质低风险），或授权本线改后通知。二选一 Chief-Dev 裁决 |

**验收**：改名后 `grep -r "任务场景Top30"` 全域（含库外 #18）零命中；`uv run task_defs.py --verify` 三方一致仍过；`uv run selfcheck.py` 10/10。

## ② asr_multilingual 23/30 空 score 根因定性

**结论：上游数据结构性缺综合指标，非采集丢失、非解析漏字段。**

证据（raw/audio-bench.json，实测）：
- 表 notes 原文（节选）：「合并视图仅在模型覆盖全部 9 种语言时才给出 Average WER —— latest 版本 51 行中仅 7 行覆盖 9/9 且有均值/名次，其余 44 行均值与名次均为空」「score = 合并榜 Average WER (%)，仅有均值的行有值，其余为 null（**不自行计算跨语言平均，避免自造指标**）」。
- 行样本：`elevenlabs/scribe_v2` score=4.04（有均值）；`microsoft/azure-speech-09-2026` score=null 但 `extra` 含 `coverage/lang_ranks/wer_by_lang`（逐语言真实 WER 与名次都在，**字段没丢**）。
- 采集侧为 fetchers/fetch_llmstats.py（audio 组 → audio-bench）；告警生成在 build_report.py:141。

**处置口径（实现阶段照此，不得静默过滤 23 行）**：
1. 保留 23 行 score=null，不删行、不造指标（不自行算跨语言平均）；
2. 告警**保留但改文案**：区分「上游结构性缺指标（合并榜仅对 9/9 覆盖行给均值，23 行有逐语言 WER 见 extra.wer_by_lang）」与「异常缺失」，使读者不误判为 bug；
3. README §7 / docs 披露措辞同步（现已如实披露，仅对齐新文案）。

## ③ 16 个未取数来源分类（ui/data.json meta.failed_sources，实测逐条）

| 类 | 条数 | 明细（url 简写） | 处置口径 |
|---|---|---|---|
| **待上游（刷新自动重试）** | 6 | nanofold-public / MoveBench / mercor-ACE / decision-index-vision / PBench / vals-ai-finance_agent，均「排行榜为空（尚无 .eval_results 条目）」 | 上游尚无数据，非配置排除；每次全量刷新自动重探，上游出数即入库。**当前零动作** |
| **确实取不到（HF-only 口径内无分数数据）** | 3 | SWE-rebench（HF 只有评测任务，分数在 swe-rebench.com 网站）；BFCL（分数在 berkeley 网页，datasets-server 500）；galileo agent-leaderboard（15 config 全是题集无分数列） | 保持记录，不以他榜冒充；扩口径（爬非 HF 网站）需新数据源审批，超出本轮 |
| **确实取不到（需登录态）** | 1 | GAIA leaderboard（hf_oauth: true，公开无 token 取不到） | 保持记录；补取需用户 HF token——**涉凭据，按无凭据纪律不引入**，如用户愿意提供另报 Chief-Dev 裁决 |
| **确实取不到（无公开端点/停更）** | 2 | hf-vision object_detection（无数据端点，2024-07 停更）；Real-TSF TIME（Docker SDK，全 404） | 保持记录 |
| **确实取不到（上游结构性不足）** | 1 | VBench 子榜（仅 10 行<30、无 Date、2023-24 早期模型，不构成可交付 Top30） | 保持记录 |
| **已用替代来源并标注（处置已完成）** | 2 | Terminal-Bench 2.0（改用红帽编码 Agent 榜条目并单独标注不混充）；vbench submission（401，改用公开 Gradio 端点取数） | 无遗留动作 |
| **门槛规则** | 1 | openrouter（去重后仅 1 模型 <5 门槛不成榜） | 门槛是既有规则，**改门槛需 Chief-Dev 裁决**，本轮不动 |

**总结**：**0 条需要现在补取**；6 条待上游自动重试；9 条确实取不到（含 2 条已完成替代处置）；1 条门槛规则维持。16 条每条都有结构化 reason（fetcher 逐条写入），非静默忽略。
