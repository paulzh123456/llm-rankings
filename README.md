# 大模型能力排行榜 Top30 · 交付说明（HF + LLM Stats 双数据源）

本目录是「从 Hugging Face 与 LLM Stats 获取大模型各能力分类排名（每类 Top 30）」任务的完整交付物，
并提供**可视化界面**（下拉筛选 + 双源对照 + 一键更新）。

> **2026-11-11 起为双数据源**：原有 6 组数据全部来自 Hugging Face；新增第 7 组来自 **LLM Stats**
> （经 MCP / Stats API 获取），并在界面与报告中提供**同基准交叉验证**（双源对照页）。

## 1. 主交付物

| 文件 | 说明 |
|---|---|
| **`ui/index.html`** | **可视化界面（推荐入口）**：能力排行 Top30 / 任务执行 Top10 / 派工速查 / **双源对照** / 模型查询 / 数据总览，含一键更新按钮 |
| **`模型能力排行榜-Top30.md`** | **最终报告**：核心结论速览 → 数据源总览 → 口径与可比性 → **双源对照** → 目录 → 各能力分类明细表 → 附录（未取数来源 / 数据校验告警） |
| **`任务派工速查表.md`** | 40 个任务场景 → 首选模型 + 分数 + 信号性质 + CI 显著性标注（含 LLM Stats 补的函数调用场景） |
| **`五大任务Top10.md`** | 5 个具体任务（英文简历 / 中文报告 / 资料整理 / 金融量化 / 长程编排）的 Top10 合成榜（多榜平均名次，≥2 榜门槛） |
| `csv/all-rankings.csv` | 全部榜单的长表（一行一个模型条目，含来源/日期/口径字段），便于二次分析 |
| `csv/<group>__<category>.csv` | 按榜单拆分的 285 个 CSV |

## 2. 可视化界面（推荐）

### 启动

```powershell
# 方式一：Docker（推荐，开机自启、环境隔离）
cd llm-rankings
docker compose up -d --build     # 打开 http://127.0.0.1:8765
docker compose logs -f           # 查看日志；docker compose down 停止

# 方式二：原生 uv
cd llm-rankings
uv run ui/serve_ui.py            # 打开 http://127.0.0.1:8765
uv run ui/serve_ui.py --open     # 启动并自动打开浏览器
```

也可以直接双击 `ui/index.html`（file:// 静态模式）：数据与图表全部可用，
但「一键更新」需要本地服务（页面会给出启动命令）。

### Docker 运行说明（已实测）

| 设计点 | 说明 |
|---|---|
| 数据写回 | 整个工作区 bind mount 为容器 `/app`：容器内「一键更新」写回的 raw/、csv/、ui/data.js 就是宿主机真实文件（实测验证） |
| 依赖缓存 | 镜像预装 uv 并预热 pandas/pyarrow/requests wheel；`uv-cache` 命名卷跨容器重建保留（实测首次容器内更新 0 下载） |
| 安全边界 | 端口只发布到宿主机 `127.0.0.1:8765`；容器内监听 `0.0.0.0`（端口映射所需），serve_ui 的 Host 校验保留为第二道防线 |
| 时区 | 容器 `TZ=Asia/Shanghai`，报告/派工表时间戳保持 UTC+8（实测与宿主机一致） |
| 自启 | `restart: unless-stopped`，Docker Desktop 启动后服务自动恢复；带 healthcheck（`docker ps` 显示 healthy） |
| LLM Stats 凭据 | 容器通过环境变量 `LLMSTAT_API_KEY` 透传（**不落盘**）。未设置时该分组告警并保留旧快照，其余分组不受影响 |

常用命令：

```powershell
docker compose up -d --build     # 构建/重建并启动
docker compose down              # 停止并移除容器（uv-cache 卷保留）
docker compose down -v           # 连同 uv 缓存卷一起删除
docker logs llm-rankings-ui      # 查看服务日志

# 容器内跑「一键更新」时若要含 LLM Stats，先注入 key（只影响当前进程，不写任何文件）
$env:LLMSTAT_API_KEY = ((Get-Content "$HOME\.dsh\.env" | Select-String '^LLMSTAT_API_KEY=').Line -split '=',2)[1]
docker compose up -d
```

### 界面功能

| 标签页 | 内容 |
|---|---|
| 📊 能力排行 Top30 | **三级下拉筛选**：分组（7 组：HF 6 组 + LLM Stats）→ 榜单（285 张，支持关键词过滤）→ 显示条数（Top10/30/全部）；名次条形图 + 完整表 + 指标/日期/来源/口径说明；⚠️ 陈旧榜、CI 重叠、越低越好、自报未审计等标记；导出 CSV、复制直链 |
| 🎯 任务执行 Top10 | **下拉选择 5 大任务** → 合成 Top10（平均名次 + 入选榜数 + 逐榜证据，可点击跳转）；单榜突出未达门槛名单；补充证据榜前三 |
| 🧭 派工速查 | 40 个任务场景 → 首选/第2/第3 + 数据日期 + 信号性质 + 备注；按信号性质筛选、关键词搜索、导出 CSV |
| 🔀 **双源对照** | **HF × LLM Stats 同基准交叉验证**：覆盖度（HF 861 / LS 327 / 共同 150 个模型）+ 15 组配对总览（Spearman ρ）+ 逐模型名次对照（Δ名次）；导出 CSV |
| 🔍 模型查询 | 输入模型名（1272 个模型，支持模糊匹配）→ 上榜次数、前 3/前 10 次数、平均名次、逐榜表现；**支持双模型对比**（名次差 + 逐榜并排） |
| ℹ️ 数据总览 | 数据规模统计、7 个分组分布、各能力维度冠军速览、数据源清单、未取数来源、口径与可比性、更新记录 |

其他细节：深链（`#tab=cap&id=arena_text_overall` / `#tab=cross`）、快捷键（`1`–`6` 切页 / `/` 聚焦筛选 / `U` 打开更新）、
筛选状态本地记忆、点击任意模型名进入该模型画像。界面截图见 `ui/preview/`。

### 一键更新

界面右上角「🔄 一键更新数据」：

1. 弹窗选择要重拉的分组（默认 = LMArena + HF 官方基准 + **LLM Stats**，约 2–5 分钟）；
2. 显示逐步进度与实时日志（拉取 → 重建报告 → 重建派工表 → 重建五大任务榜 → 重建界面数据）；
3. 完成后自动刷新页面。

命令行等价方式：

```powershell
uv run refresh_data.py                    # 快速更新（LMArena + 官方基准 + LLM Stats）
uv run refresh_data.py --all              # 全部可自动重拉的分组（含代码/MTEB，较慢）
uv run refresh_data.py --groups llmstats  # 只更新 LLM Stats
uv run refresh_data.py --no-fetch         # 只重建派生文件（不联网）
```

安全边界：本地服务只绑定 `127.0.0.1`、校验 Host 与 Origin、只接受白名单分组，
只执行本项目固定的数据管线命令，不执行任意输入。

## 3. 目录结构与处置说明

```
llm-rankings/
├── README.md                  # 本说明
├── Dockerfile                 # 容器化（python:3.12-slim + uv，见 §2）
├── docker-compose.yml         # 服务编排：127.0.0.1 端口发布 + 工作区 bind mount + uv 缓存卷
├── .dockerignore              # 构建上下文排除项
├── ui/                        # 可视化界面
│   ├── index.html             #   单文件应用（零外部依赖，离线可用）
│   ├── data.js                #   界面数据（build_ui_data.py 生成，勿手改）
│   ├── data.json              #   同上（JSON 版，便于排查）
│   ├── serve_ui.py            #   本地服务：静态托管 + 一键更新 API（--host 0.0.0.0 供容器使用）
│   └── preview/               #   界面截图
├── build_ui_data.py           # raw/*.json → ui/data.js（含五大任务 Top10 与双源对照程序化重算）
├── refresh_data.py            # 一键更新管线：重拉数据 → 重建报告/派工表/界面数据
├── fetchers/                  # 各组取数脚本（PEP 723，可单独 uv run）
│   ├── fetch_lmarena.py       #   LMArena 全部 22 个 config → arena-text / arena-media
│   ├── collect_code_bench.py  #   代码与软件工程榜
│   ├── build_misc.py          #   嵌入/检索与其他专项（MTEB / TabArena / VBench 等）
│   └── fetch_llmstats.py      #   ★LLM Stats：16 综合榜 + 20 基准榜（REST / MCP 双传输）
├── 模型能力排行榜-Top30.md     # 主报告（285 张表 / 7537 条）
├── 任务派工速查表.md           # 派工速查（40 场景）
├── 五大任务Top10.md           # 五大任务合成榜
├── build_report.py            # 报告 + CSV 生成（含双源对照章节）
├── build_routing.py           # 派工速查表生成
├── build_task_matrix.py       # 五大任务 Top10 生成
├── fetch_official_bench.py    # 重拉 HF 58 官方基准榜
├── verify_sample.py           # 独立抽样校验
├── inventory.py / family_analysis.py / find_deepseek.py
├── raw/                       # 溯源层：7 组原始提取数据（13 个文件，勿手改）
├── csv/                       # 286 个 CSV（主报告的机器可读版）
└── archive/                   # 中间产物归档（可整体删除）
    ├── teammate-scripts/      #   各组原始提取/校验脚本
    ├── _work/                 #   API 原始 payload、parquet 缓存、组内汇编脚本
    └── cleanup-2026-11-11/    #   本次双数据源改造的临时脚本与探测产物
```

> **处置原则（2026-11-07 清理，2026-11-08 增加界面，2026-11-11 双数据源 + 再清理）**：
> 交付物与维护工具链留在根目录；`raw/` 是溯源层永不改动；探测性临时脚本移入 `archive/`，
> 确认最终报告无误后可整体删除，不影响任何交付物与复现（`fetchers/` 与 `refresh_data.py` 可重新生成全部数据）。

## 4. 数据规模

| 分组 | 表数 | 条目数 | 覆盖能力 |
|---|---:|---:|---|
| **〇、HF 官方基准实测榜** | **52** | **828** | AIME/HMMT/GSM8K（数学）、GPQA/MMLU-Pro/HLE（知识）、SWE-bench 全家族/DeepSWE/CWE（代码）、Terminal-Bench 全家族/Toolathlon（终端 Agent）、olmOCR/MDPBench/ParseBench（文档 OCR）、MMMU-Pro/ScreenSpot/Video-MME（视觉）、ASR 官方聚合、LEXam（法律）、BRIGHT（检索）等 |
| 一、文本对话与知识推理 | 98 | 2940 | LMArena 文本主榜/风格控制/事实性 × 29 个子类（综合、编程、数学、创意写作、难题、指令遵循、多轮、11 个语种、8 个行业）+ 搜索、文档、Agent 族 |
| 二、多模态理解与生成 | 47 | 1302 | 视觉理解（综合/OCR/图表/作业/幽默…）、网页开发、图像编辑、文生图、文生视频、图生视频、视频编辑、OpenVLM 交叉参考 |
| 三、代码与软件工程 | 10 | 224 | SWE-Arena（Model/Agent）、BigCodeBench（complete/instruct/Elo）、Big Code Models、Red Hat 编码 Agent 榜（SWE-Bench Verified / Pro Ansible / Terminal-Bench 2）、CWE-bench v2 |
| 四、语音识别与合成 | 3 | 90 | ASR 英文主榜、ASR 多语言榜、TTS 英文主榜 |
| 五、嵌入检索与其他专项 | 5 | 150 | MTEB 英文均值、MTEB Retrieval、TabArena（表格）、OpenNLI、VBench（文生视频） |
| **六、LLM Stats 第二数据源** | **70** | **2003** | **30 张跨榜 TrueSkill 综合榜**（代码/数学/推理/通用/对话/长上下文/指令遵循/写作/Agent/工具调用/视觉/多模态/语音/金融/法律/医疗 + 科学/知识/安全/检索/空间推理/视频/生物/物理/结构化输出/创造力/经济学/图像转文字/视觉定位/前端开发）+ **40 张单基准实测榜**（SWE-Bench 全家族/Terminal-Bench 2.0-2.1/DeepSWE/LiveCodeBench/HumanEval/Aider-Polyglot/SciCode/GPQA/SuperGPQA/MMLU/MMLU-Pro/MMLU-Redux/AIME 2024-2026/HLE/SimpleQA/IFEval/LiveBench/MMMU/MMMU-Pro/CharXiv-R/DocVQA 族/**BFCL v4 函数调用**/MCP Atlas/Toolathlon/tau2-retail/telecom/tau3-banking/OSWorld/Arena-Hard v2/ARC-AGI v2/AA-LCR/BrowseComp/**Finance Agent v2**） |
| **合计** | **285** | **7537** | 速览覆盖 27+ 个维度 + 官方基准 52 榜 + LLM Stats 70 榜；双源可对照模型 150 个 |

## 5. 可复现（命令行）

```powershell
uv run refresh_data.py                     # 一键更新：重拉数据 + 重建全部派生文件
uv run build_ui_data.py                    # raw/*.json → ui/data.js（界面数据）
uv run build_report.py                     # 从 raw/*.json 重新生成报告 + CSV
uv run build_report.py --check             # 只校验（schema/行数/空值/rank 连续性）
uv run fetch_official_bench.py             # 重新拉取 HF 58 官方基准榜（写入 raw/official-bench.json）
uv run fetchers/fetch_lmarena.py           # 重新拉取 LMArena 22 个 config（arena-text/media）
uv run fetchers/collect_code_bench.py      # 重新拉取代码榜
uv run fetchers/build_misc.py              # 重新拉取嵌入/检索/其他专项（MTEB 全量，较慢）
uv run fetchers/fetch_llmstats.py          # ★重新拉取 LLM Stats（默认 REST，70 表约 2 分钟）
uv run fetchers/fetch_llmstats.py --resume # 断点续跑：复用当日已抓取的表，只补缺失（省额度）
uv run fetchers/fetch_llmstats.py --transport mcp   # 分类榜改走 MCP 端点（基准榜回退 REST）
uv run fetchers/fetch_llmstats.py --verify-mcp      # MCP 与 REST 前 5 名逐行比对
uv run fetchers/fetch_llmstats.py --dry-run         # 只看取数计划，不联网
uv run build_routing.py                    # 重新生成《任务派工速查表》
uv run inventory.py                        # 打印各表清单与榜首
uv run verify_sample.py                    # 独立抽样校验（换一条取数路径回比源站）
uv run family_analysis.py                  # 家族 dominance 与 CI 重叠分析
```

- `raw/*.json` 是**各分组的原始提取结果**（未被报告脚本改动，保留取证记录）。
- 报告与界面中的每个数字都直接来自 `raw/*.json`，脚本不做任何人工转录或推算。
- 《五大任务Top10》与 40 场景派工表由脚本**程序化重算**（`build_ui_data.py` / `build_routing.py`），
  数据更新后自动跟着变。

### LLM Stats 取数的两种传输（同一后端、同一额度池）

| 传输 | 用法 | 说明 |
|---|---|---|
| REST（默认） | `--transport rest` | 直连 `https://api.llm-stats.com/stats/v1/*`；`/rankings` 上限 50 条，`/scores` 500/页游标翻页 |
| MCP | `--transport mcp` | 走 `https://mcp.llm-stats.com/mcp`（streamable-http JSON-RPC）：`get-rankings` 读 `structuredContent`；`list-scores` 该工具**经实测 structuredContent.rows 为空、Markdown 仅 top 2**，无法取全量基准榜 → 基准榜自动回退 REST 并在表 notes 标注 |

> 官方说明：MCP 工具调用**就是** Stats API 请求，与 REST 共用组织级日额度（Community 250 响应/天、50 请求/分钟）。
> 每条 `rows[].extra.transport` 记录该表实际传输方式，界面「附加字段」可见。

### 各分组的更新能力

| 分组 | 可一键更新 | 脚本 | 说明 |
|---|---|---|---|
| LMArena（文本/多模态） | ✅ | `fetchers/fetch_lmarena.py` | 22 个 config 的 parquet，约 1–3 分钟 |
| HF 官方基准 | ✅ | `fetch_official_bench.py` | 58 个官方榜，约 1–2 分钟 |
| 代码与软件工程 | ✅ | `fetchers/collect_code_bench.py` | SWE-Arena / BigCodeBench / 红帽榜等 |
| 嵌入检索与其他专项 | ✅ | `fetchers/build_misc.py` | MTEB 全量较慢（数分钟） |
| **LLM Stats** | ✅ | `fetchers/fetch_llmstats.py` | 70 张表（30 综合 + 40 基准），约 2 分钟；需 `LLMSTAT_API_KEY`；额度紧张可 `--resume` 分批 |
| 语音识别与合成 | ❌ 快照保留 | — | 官方 Space 仅提供 Gradio 端点、无静态数据文件，暂未做自动重拉；界面与报告中保留 2026-11-07 快照并标注日期 |

## 6. 质量保证（已执行）

1. **Schema 校验**：251 张表全部具备 `category_id/category_name/source_name/source_url/metric/as_of/rows`，row 具备 `rank/model`。
2. **独立抽样回比**：用**另一条取数路径**（datasets-server `/rows`，而提取时用 parquet）重新拉取 9 张表（覆盖文本、Agent、视觉、视觉风格控制、网页开发、文生图、视频编辑），**逐行比对 rank/模型/分数 → 9/9 完全一致**。
3. **空值/名次一致性**：发现并修正了一处「空比较假通过」（校验脚本自身缺陷）；发现 `asr_multilingual` 23 行无官方名次，已在报告中与有名次的行**物理分离**并标注。
4. **数值合理性**：拦截了 MTEB 聚合中「速度任务吞吐量污染均值」的真实数据 bug（曾使 Top1 达到 9278.96，修正后为 bge-m3 77.75）。
5. **机器可判定的风险标记**：数据日期距今 >180 天的榜单自动打 **⚠️ 陈旧** 标记（当前 10 张）；无分数行自动分离并告警。
6. **界面数据一致性**：`build_ui_data.py` 直接消费 `raw/*.json`，五大任务 Top10 与原文逐名一致；一键更新后界面自动重建。
7. **双源交叉验证（2026-11-11 新增）**：15 组配对中 14 组有可比样本，同基准 Spearman ρ = 0.74–1.00（SWE-Bench Pro / Multilingual / DeepSWE / GPQA / MMLU-Pro / MMMU-Pro / Terminal-Bench 2.0 / ScreenSpot Pro 均 ρ=1.000），
   说明两源在客观基准上高度一致；唯一低相关的是「HF 人类偏好 vs LLM Stats 跨榜综合」的编程能力对照（ρ=0.236），属**口径差异**而非数据错误。
8. **LLM Stats 数据清洗**：该源对同一模型可能有多个版本/提供方条目（如 Claude Fable 5 出现 3 次同分），管线按模型名**去重后重排名次**（原始 48 条 → 24 个唯一模型），并在表 notes 标注原始条数与去重后条数。

## 7. 已知局限（请务必与报告「口径与可比性」同读）

- **不可横向比较**：Arena Score（Bradley-Terry）、IPS 分、WER、pass@1、Elo、MTEB mean、**TrueSkill 保守评分**是不同量纲，**跨榜不可比**。
- **LLM Stats 的边界**：① 仅 327 个模型（HF 861 个），覆盖窄；② 单基准分数全部 `is_self_reported=true / verified=false`，与 HF 官方榜同属自报口径、未经独立审计；③ 综合榜是跨榜 TrueSkill 聚合，不能与单基准分数比数值；④ 小模型可能在某个综合榜排前列（样本/基准数少时 TrueSkill 噪声大）——请同时看 `benchmarks_evaluated` 字段。
- **部分 HF 榜单已停更**：BigCodeBench（2025-04）、Big Code Models（2024-11）、OpenVLM（2025-04）等；HF 上代码类榜单整体更新慢于 LMArena。
- **不足 30 条的真实榜单**：image_edit/agentic（23）、multi_image_edit/agentic（17）、text_to_image/agentic（27）、video_edit（11）、swe_arena_agent（8）、swe_arena_model（23）、rh_terminal_bench_2（2）、cwe_bench_v2（11）、text_to_image 三语种子榜（各 8）、LLM Stats audio 综合榜（8）等——均全量收录并在 notes 写明。
- **`asr_multilingual` 只有 7 条官方名次**：该榜仅对覆盖全部 9 种语言的模型给均值；其余 23 行在报告中单独列出（附每语言真实 WER），**不构成排名**。
- **能力维度缺口**：HF 侧「函数调用/工具使用」无含分数的官方榜（BFCL 分数在站外）——**已由 LLM Stats 的 BFCL v4 / tau2 / tau3 补齐**。
- **语音组暂不支持自动更新**：见 §5 表格说明。
- **跨源匹配是启发式的**：模型名归一化后匹配，同名不同版本可能误配；双源对照页给出原始名次与分数可人工核对。

## 8. 数据来源

- **Hugging Face**（第〇～五组）：
  - LMArena 官方数据集：https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset （数据日期 2026-11-06 / Agent 2026-11-04）
  - 其余：Open ASR / Open TTS / MTEB(results) / TabArena / OpenNLI / VBench / OpenVLM / SWE-Arena / BigCodeBench / Big Code Models / Red Hat Coding Agent / CWE-bench（各表均标注 URL 与日期）
- **LLM Stats**（第六组）：
  - 官网：https://llm-stats.com　｜　MCP 端点：`https://mcp.llm-stats.com/mcp`　｜　Stats API：`https://api.llm-stats.com/stats/v1`
  - 文档：https://docs.llm-stats.com/api-reference/mcp
  - 取数口径：`/rankings`（TrueSkill 综合榜）+ `/scores`（单基准实测榜），每表标注 `as_of` 与传输方式
  - 凭据：`LLMSTAT_API_KEY`（`sk_ze_` 前缀），真源在 AI-settings 的 `secrets/secrets.env`；本项目不保存明文

> HF 部分全部为 Hugging Face 站内公开数据，未使用任何私有令牌；`raw/` 与 `csv/` 保留完整溯源链。
> LLM Stats 部分经 API key 访问（Community 免费档），额度与调用方式见 §5。

## 9. 版本控制与回滚（2026-11-11 起）

本项目已初始化 Git（`main` 分支），基线提交打了标签 **`v2.0.0`**（双数据源版）。

```powershell
git log --oneline --decorate        # 查看历史
git diff                            # 查看未提交改动
git checkout -- <file>              # 回滚单个文件
git reset --hard v2.0.0             # 整体回到双数据源基线
git clean -fd                       # 清理未跟踪的新文件（谨慎）
```

**入库范围**（`.gitignore` 已配置）：

| 入库 | 不入库（可再生成 / 可删除） |
|---|---|
| 全部源码、Docker/Compose、README、`.gitignore`/`.gitattributes` | `csv/`（286 个 CSV，可由 `raw/` 重建） |
| `raw/` 全部原始数据与快照（溯源层，数据变更即产生 diff） | `ui/data.js`、`ui/data.json`（`build_ui_data.py` 生成） |
| 三份 Markdown 交付物（报告 / 派工表 / 五大任务榜） | `archive/`（归档区，可整体删除） |
| `ui/index.html`、`ui/serve_ui.py`、`ui/preview/*.png` | `__pycache__/`、日志、`.env` 等 |

> 建议每次改完数据管线后 `git add -A && git commit -m "..."`；重新拉数据前先提交，便于对比与回滚。