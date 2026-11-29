# 大模型能力排行榜 Top30 · 交付说明（HF + LLM Stats + OpenRouter + Artificial Analysis 四数据源）

本目录是「从 Hugging Face、LLM Stats、OpenRouter 与 Artificial Analysis 获取大模型各能力分类排名」任务的完整交付物，
并提供**可视化界面**（下拉筛选 + 多源对照 + 一键更新）。

> **取数口径**：`raw/` 与 `csv/` 保存源方**全量**榜单（抓取器默认不限行数），**不是** Top30 切片；
> 报告与界面默认每榜展示 **Top30**，界面另有「Top10 / Top30 / 全部」选择器可看全量。窗口过滤按表级 `as_of`。

> **2026-11-14 起为四数据源、9 个分组**：第〇～五组来自 Hugging Face；第六组来自 **LLM Stats**
> （经 Stats API 获取）；第七组来自 **OpenRouter**（模型目录 + 其聚合的 Artificial Analysis / Design Arena 第三方评测）；
> 第八组来自 **Artificial Analysis**（Data API **免费档**：headline 指数、价格与平均性能）。
> **同源不互证**：AA 组与 OpenRouter 内嵌的 `openrouter_aa_*` 三指数**同源**（都出自 Artificial Analysis），
> 不构成独立交叉验证；且 AA 指数为上游稀疏覆盖（各指数只收非 null 模型，见 §7）。
> 同基准交叉验证（Spearman ρ）只在 **HF × LLM Stats** 之间计算；OpenRouter / AA 仅作并列属性展示。

> **可插拔多源架构（ADR-001）**：分组清单的唯一真源是 `source_registry.py`；新增数据源 = 注册表加一条 + 写一个 fetcher，
> 不用再改 `refresh_data.py` / `build_report.py` / `build_ui_data.py` / `ui/serve_ui.py` 里的任何清单。

## 1. 主交付物

| 文件 | 说明 |
|---|---|
| **`ui/index.html`** | **可视化界面（推荐入口）**：能力排行 Top30 / 任务场景 Top30 / 派工速查 / **多源对照** / 模型查询 / 数据总览，含一键更新按钮 |
| **`模型能力排行榜-Top30.md`** | **最终报告**：核心结论速览 → 数据源总览 → 口径与可比性 → **多源对照** → 目录 → 各能力分类明细表 → 附录（未取数来源 / 数据校验告警） |
| **`任务派工速查表.md`** | **40 个派工场景** → 首选模型 + 分数 + 信号性质 + CI 显著性标注（含 LLM Stats 补的函数调用场景） |
| **`任务场景.md`** | **50 个任务场景**合成榜：每场景 **Top30**（每榜**全量行** → 平均名次，**≥2 榜**才入选，并列按入选榜数↓、模型名字典序↑）；界面存全部达标模型，可按 Top10 / Top30 / 全部切换 |
| `csv/all-rankings.csv` | 全部榜单的长表（一行一个模型条目，含来源/日期/口径字段），便于二次分析 |
| `csv/<group>__<category>.csv` | 按榜单拆分的 **328 个** CSV（**全量**，不受时间窗口影响；加 `all-rankings.csv` 共 329 个文件） |

## 2. 可视化界面（推荐）

### 启动

```powershell
# 推荐：本地原生 uv（非 Docker；本机不要轻易启动 Docker）
cd llm-rankings
uv run ui/serve_ui.py                 # 打开 http://127.0.0.1:8765
uv run ui/serve_ui.py --open          # 启动并自动打开浏览器
uv run ui/serve_ui.py --port 8883     # 自定义端口
```

也可以直接双击 `ui/index.html`（file:// 静态模式）：数据与图表全部可用，
但「一键更新」需要本地服务（页面会给出启动命令）。

> **Docker 仅用于云端部署**（见本节末「云端公开只读模式」）。本机排查问题时优先只读诊断，确需启动 Docker 前先征得用户同意。

### 幂等重启

```powershell
pwsh -File .\restart_ui.ps1        # 停旧 → 文件重定向启动 → 健康检查，可重复运行（幂等）
```

脚本用**文件重定向**（`cmd /c … 1>> logs\ui-8765.out.log 2>> logs\ui-8765.err.log`）启动服务，**禁用管道启动**：管道方式在父进程消失后 stdout 写满会永久阻塞（端口 LISTEN 但 HTTP 000，QA 2026-11-26 定案），文件重定向根除该故障模式。

回滚方式：删除 `restart_ui.ps1` 并按上方「### 启动」原命令 `uv run ui/serve_ui.py` 手动重启即可；脚本本身 `git revert` 即回滚（`logs/` 为 gitignore 生成物，零残留）。

### 界面功能

| 标签页 | 内容 |
|---|---|
| ⏱ **时间窗口（全局）** | 顶栏选择器：**1 / 3 / 6 / 12 个月 / 全部** + 自定义（1–36 个月），默认 **3 个月**。状态由单一真源管理，同步到 `localStorage["hfui.win"]` 与 hash（`#win=3` / `#win=all`），分享链接即分享窗口视角。六个 tab 统一按「表集合 → 视图」过滤，页头显示「有效基础 N/M 张榜 · 窗口外 X 张」；窗口外数据不静默消失（计数/折叠/横幅） |
| 📊 能力排行 Top30 | **三级下拉筛选**：分组（**9 组**：HF 6 组 + LLM Stats + OpenRouter + Artificial Analysis）→ 榜单（**328 张**，支持关键词过滤；按顶栏时间窗口显示「有效基础」）→ 显示条数（Top10/30/全部）；名次条形图 + 完整表 + 指标/日期/来源/口径说明；⚠️ 陈旧榜、CI 重叠、越低越好、自报未审计等标记；导出 CSV、复制直链 |
| 🎯 任务场景 Top30 | **50 个场景选择器**（可搜索）→ 合成 Top30（平均名次 + 入选榜数 + 逐榜证据，可点击跳转）；合成口径为**每榜全量行 + ≥2 榜门槛**；达标不足 30 个时按实际行数展示并标注；单榜突出未达门槛名单；补充证据榜前三 |
| 🧭 派工速查 | **40 个派工场景** → 首选/第2/第3 + 数据日期 + 信号性质 + 备注；按信号性质筛选、关键词搜索、导出 CSV |
| 🔀 **多源对照** | **四源覆盖度 + HF × LLM Stats 同基准交叉验证**：覆盖度（HF **1,959** / LLM Stats **395** / OpenRouter **378** 个模型，OR 目录 **470** 条含 `:free`/`:batch` 端点变体 / AA **461** 个模型）+ 交集（HF∩LS **206** / HF∩OR **165** / LS∩OR **166** / HF∩AA **142** / LS∩AA **86** / OR∩AA **73**；三源 **116** / 四源 **41** / ≥2 源 **305**——其中「≥2 源 305」与「三源 116」都是 **HF/LS/OR 三源口径**，**AA 不计入**，AA 只参与上述两两配对与「四源」计数）+ 15 组配对总览（Spearman ρ）+ 逐模型名次对照（Δ名次）+ 跨源并列属性表（榜数按不同榜去重、变体计数、价格、AA 指数、上下文、各源原始名）；导出 CSV。**OR / AA 只并列展示，不与 HF/LS 算 ρ；AA 与 `openrouter_aa_*` 同源不互证** |
| 🔍 模型查询 | 输入模型名（**3,392 个原始名 → 2,470 个能力模型 + 127 个仅价格目录条目 = 2,597 个归一身份**，支持模糊匹配）→ 不同榜数、前 3/前 10 次数、平均名次、逐榜表现；**支持多模型对比**（4–6 个，指标为行、模型为列） |
| ℹ️ 数据总览 | 数据规模统计、**9 个分组**分布、各能力维度冠军速览、数据源清单、未取数来源、口径与可比性、更新记录；**数据源署名**（有 `attribution` 的分组显示署名与链接） |

其他细节：深链（`#tab=cap&id=arena_text_overall` / `#tab=cross`）、快捷键（`1`–`6` 切页 / `/` 聚焦筛选 / `U` 打开更新）、
筛选状态本地记忆、点击任意模型名进入该模型画像。界面截图见 `ui/preview/`。

### 界面数据结构（`ui/data.js`）

- **`meta.model_stats` 是模型身份的权威口径**：`counts.capability = 2,470`、`counts.price_only = 127`、`models` 共 **2,597** 个归一身份。价格目录条目不参与能力统计（`note` / `note_en` 已写明）。
- **`meta.stats.n_models = 3,392`** 是「全库不同**原始模型名**」数；与 `model_stats.models = 2,597` 是两个口径（原始名 vs 跨源归一身份），不要混用。
- **`tasks[].top` 已从 `data.js` 移除**（浏览器 payload 只保留 `top_total` 计数）；完整 `top` 仍保留在 `ui/data.json`（对账源，50 场景合计 **7,500 行**），供 QA/工具逐行比对。`model_stats` 为权威统计源。
- `build_ui_data.py --split`：输出 core（`tables` 不含 rows）+ `ui/data/rows/<id>.js` **328 个单表分片**，另出两个元数据分片 `ui/data/model_stats.js` / `ui/data/crosssource.js`（契约与实测见 §5「构建形态」）；本地默认输出全量 `data.js`（**10,261,488 B**，SHA256 前缀 `7EFAB45D…`，已含 `coverage.win`）。`data.json` 始终全量。
- **任务口径（UI 与 MD 报告的差异）**：`data.js` 的任务合成榜按**全量榜口径**存储（不按窗口裁、不截 30），任务场景页的窗口过滤与显示条数由前端在**视图期**重算；而《任务场景.md》《任务派工速查表.md》在**构建期**按 `--window-months`（默认 3 个月）过滤。模型对比表的「任务执行能力」分组行取**全量榜口径、不按时间窗口过滤**（行内已加注记）。两者算法同源（`task_defs.compute_task`），差异只在过滤时机。
- 生成命令：`uv run build_ui_data.py`（勿手改 `data.js` / `data.json`）。

### 一键更新

界面右上角「🔄 一键更新数据」：

1. 弹窗选择要重拉的分组（默认 = LMArena + HF 官方基准 + **LLM Stats** + **OpenRouter** + **Artificial Analysis**，5 个取数单元）；
2. 显示逐步进度与实时日志（拉取 → 重建报告 → 重建派工表 → 重建任务场景榜 → 重建界面数据）；
3. 完成后自动刷新页面。

实测耗时（2026-11-14 增量改造后）：全量 **107.6s**（改造前 343s）；数据未变时 **12.6s / 0 请求**（条件请求 + 表级 diff，`as_of` 不重置）。

> **分源更新节奏（按源方真实周期设置最小重取间隔）**：`official` / `LLM Stats` / `OpenRouter` / `Artificial Analysis` = **1 天**、`LMArena` = **3 天**、其他专项（MTEB 等）= **7 天**、代码榜 = **30 天**、语音组 = 不调度（快照）。未到期的分组会在进度里显示「skipped: unchanged within min_interval（0 请求）」，这是**预期行为不是故障**；需要强制重取时用 `--force` 或 `LLM_RANK_FORCE_FETCH=1` 绕过。**单次取数失败或部分降级（`failed` / `degraded`）的分组一定重探、不跳过**；只有**连续两次失败**的「稳定失败」单元才会在间隔期内跳过（`LLM_RANK_L3=0` 可关闭该行为，`LLM_RANK_L3_MIN_FAILURES` 调门槛，默认 2）。

命令行等价方式：

```powershell
uv run refresh_data.py                    # 快速更新（LMArena + 官方基准 + LLM Stats + OpenRouter + AA）
uv run refresh_data.py --all              # 全部可自动重拉的分组（含代码/MTEB，较慢）
uv run refresh_data.py --groups llmstats  # 只更新 LLM Stats
uv run refresh_data.py --groups openrouter # 只更新 OpenRouter（目录 + AA 指数 + Design Arena）
uv run refresh_data.py --groups artificialanalysis # 只更新 AA 免费档（4 请求/轮）
uv run refresh_data.py --no-fetch         # 只重建派生文件（不联网）
uv run refresh_data.py --window-months 6  # 一键更新 + 用 6 个月窗口重建报告类派生物（raw/csv 仍全量）
```

安全边界：本地服务只绑定 `127.0.0.1`、校验 Host 与 Origin、只接受白名单分组，
只执行本项目固定的数据管线命令，不执行任意输入。

### 云端公开只读模式（`PUBLIC_READONLY` / `PUBLIC_HOSTS`）

云端部署把服务以「匿名只读」形态公开（Tailscale Funnel 子路径）。**两个变量都不设置时，
行为与本节其余部分逐项一致**，本地一键更新完全不受影响（改造的回归红线）。

| 变量 | 作用 |
|---|---|
| `PUBLIC_READONLY=1` | ① `POST /api/update`、`GET /api/status` 一律返回 **404**（不广播端点存在，POST 会在容器日志留一行取证）；② `/api/ping` 精简为 `{ok, app, version, readonly: true}`（去 `pid`/`data_js` mtime）；③ 静态文件转**正向白名单**：仅 `index.html`、`data.js`、`data.json`、`preview/` 下的 `*.png`、`data/rows/*.js` 单表分片，其余路径一律 404（不区分 403，避免探测信息）；④ 响应追加 `X-Content-Type-Options: nosniff`、`Referrer-Policy: no-referrer` |
| `PUBLIC_HOSTS=h1,h2` | 逗号分隔，**追加**进 Host 白名单（默认回环 `127.0.0.1`/`localhost`/`::1`）。Funnel 会把自身域名作为 `Host` 转发进来，不加入会被 403 |

启动横幅会打印「模式：公开只读 / 本地」与最终 Host 白名单。
云端 compose 与之配套：**不挂 bind mount、不透传任何 key env**，容器内取数永不运行
（数据更新 = 本地生成 → 发布新镜像）；`.dockerignore` 已排除 `.env`、`.env.*`、`*.key`、`secrets.env`、`archive/`、`csv/`，防止机密误入镜像。

## 3. 目录结构与处置说明

```
llm-rankings/
├── README.md                  # 本说明
├── Dockerfile                 # 容器化（python:3.12-slim + uv，仅云端部署用，见 §2）
├── docker-compose.yml         # 服务编排：127.0.0.1 端口发布 + 工作区 bind mount + uv 缓存卷
├── .dockerignore              # 构建上下文排除项
├── ui/                        # 可视化界面
│   ├── index.html             #   单文件应用（零外部依赖，离线可用）
│   ├── data.js                #   界面数据（build_ui_data.py 生成，勿手改）
│   ├── data.json              #   同上（JSON 版，全量对账源）
│   ├── data/rows/             #   --split 模式的单表行分片（328 个 .js，gitignore，云端用）
│   ├── data/model_stats.js    #   --split 模式的元数据分片（只补 meta.model_stats.models）
│   ├── data/crosssource.js    #   --split 模式的元数据分片（整体赋值 crosssource）
│   ├── serve_ui.py            #   本地服务：静态托管 + 一键更新 API（--host 0.0.0.0 供容器使用）
│   └── preview/               #   界面截图
├── build_ui_data.py           # raw/*.json → ui/data.js（含任务场景全量合成榜与多源对照程序化重算）
├── build_index.py             # ★D2：raw/*.json → index/llm-rankings.db（SQLite 派生索引，stdlib sqlite3）
├── refresh_data.py            # 一键更新管线：重拉数据 → 重建报告/派工表/界面数据（取数单元并发）
├── index/                     # 派生层（gitignore，删掉即回滚）：llm-rankings.db + fetch-state.json
├── fetchers/                  # 各组取数脚本（PEP 723，可单独 uv run）
│   ├── fetch_lmarena.py       #   LMArena 全部 config → arena-text / arena-media
│   ├── collect_code_bench.py  #   代码与软件工程榜
│   ├── build_misc.py          #   嵌入/检索与其他专项（MTEB / TabArena / VBench 等）
│   ├── fetch_llmstats.py      #   ★LLM Stats：30 综合榜 + 40 基准榜（REST / MCP 双传输）
│   ├── fetch_openrouter.py    #   ★OpenRouter：价格目录 + AA 3 指数 + Design Arena 各榜
│   ├── fetch_artificialanalysis.py # ★AA 免费档：7 指数 + 价格目录 + 性能（9 表）
│   └── lmarena_selfheal.py    #   LMArena arena-text 自愈（config=text 探测/补抓）
├── 模型能力排行榜-Top30.md     # 主报告（窗口 3 个月：296 张表 / 40,295 条；全量 328/41,411）
├── 任务派工速查表.md           # 派工速查（40 场景）
├── 任务场景.md               # 任务场景合成榜（50 场景）
├── build_report.py            # 报告 + CSV 生成（含多源对照章节）
├── build_routing.py           # 派工速查表生成
├── build_task_matrix.py       # 任务场景 Top30 生成
├── fetch_official_bench.py    # 重拉 HF 官方基准榜（按 eval_results 自动发现）
├── verify_sample.py           # 独立抽样校验（区分转录错误 vs 上游漂移）
├── scan_norm_unknown.py       # 归一新写法巡检（未知括号 / 未签字裸名别名 / 疑似多 key 家族）
├── report_update_cadence.py   # 各源更新节奏报表（fetch-state 历史）
├── source_registry.py         # ★数据源单一注册表（分组清单唯一真源，ADR-001；含窗口日期工具 ADR-002）
├── model_norm.py              # ★模型名归一/身份解析单一真源（跨源匹配共用）
├── task_routes.py             # ★派工 ROUTES 单一真源（40 场景，build_routing / build_ui_data 共用）
├── task_defs.py               # ★任务场景定义 + Top30 合成单一真源（50 场景，md 与 UI 共用，含一致性断言）
├── en_labels.py               # ★EN 模式字段单一真源（分组/表名/metric/signal，含「非空且无 CJK」断言）
├── inventory.py / family_analysis.py / find_deepseek.py
├── raw/                       # 溯源层：9 组原始提取数据（9 个 JSON 文件，勿手改）
├── csv/                       # 329 个 CSV（all-rankings + 328 张表各一份全量）
└── archive/                   # 中间产物归档（可整体删除）
```

> **处置原则（2026-11-07 清理，2026-11-08 增加界面，2026-11-11 多源，2026-11-14 四源 + D2）**：
> 交付物与维护工具链留在根目录；`raw/` 是溯源层永不改动；探测性临时脚本移入 `archive/`，
> 确认最终报告无误后可整体删除，不影响任何交付物与复现（`fetchers/` 与 `refresh_data.py` 可重新生成全部数据）。

## 4. 数据规模（全量库，2026-11-14）

| 分组 | 表数 | 条目数 | 覆盖能力 |
|---|---:|---:|---|
| **〇、HF 官方基准实测榜** | **54** | **1,304** | AIME/HMMT/GSM8K（数学）、GPQA/MMLU-Pro/HLE（知识）、SWE-bench 全家族/DeepSWE/CWE（代码）、Terminal-Bench 全家族/Toolathlon（终端 Agent）、olmOCR/MDPBench/ParseBench（文档 OCR）、MMMU-Pro/ScreenSpot/Video-MME（视觉）、ASR 官方聚合、LEXam（法律）、BRIGHT（检索）等 |
| 一、文本对话与知识推理 | 98 | 27,004 | LMArena 文本主榜/风格控制/事实性 × 29 个子类（综合、编程、数学、创意写作、难题、指令遵循、多轮、11 个语种、8 个行业）+ 搜索、文档、Agent 族 |
| 二、多模态理解与生成 | 47 | 4,021 | 视觉理解（综合/OCR/图表/作业/幽默…）、网页开发、图像编辑、文生图、文生视频、图生视频、视频编辑、OpenVLM 交叉参考 |
| 三、代码与软件工程 | 10 | 557 | SWE-Arena（Model/Agent）、BigCodeBench（complete/instruct/Elo）、Big Code Models、Red Hat 编码 Agent 榜（SWE-Bench Verified / Pro Ansible / Terminal-Bench 2）、CWE-bench v2 |
| 四、语音识别与合成 | 3 | 90 | ASR 英文主榜、ASR 多语言榜、TTS 英文主榜 |
| 五、嵌入检索与其他专项 | 5 | 864 | MTEB 英文均值、MTEB Retrieval、TabArena（表格）、OpenNLI、VBench（文生视频） |
| **六、LLM Stats 第二数据源** | **70** | **3,782** | **30 张跨榜 TrueSkill 综合榜** + **40 张单基准实测榜**（SWE-Bench 全家族/Terminal-Bench 2.0-2.1/DeepSWE/LiveCodeBench/HumanEval/Aider-Polyglot/GPQA/MMLU 家族/AIME 2024-2026/HLE/SimpleQA/IFEval/LiveBench/MMMU/CharXiv-R/DocVQA 族/**BFCL v4 函数调用**/MCP Atlas/Toolathlon/tau2/tau3/OSWorld/Arena-Hard v2/ARC-AGI v2/AA-LCR/BrowseComp/Finance Agent v2） |
| **七、OpenRouter 第三数据源** | **32** | **2,038** | **1 张价格目录**（470 个模型全量，按输入价升序）+ **3 张 Artificial Analysis 指数榜**（智能/编码/Agent，Top 30）+ **28 张 Design Arena 榜**（website/codecategories/gamedev/uicomponent/dataviz/3d/svg/asciiart + agents 系列，组合门槛 ≥5 模型） |
| **八、Artificial Analysis 第四数据源（免费档）** | **9** | **1,751** | **7 张指数榜**（综合智能 + 金融与会计 / 战略与运营 / 法律 / 医疗健康 / 工程 / 经济六项 Capability；coding/agentic 官方已停发恒 null，不出榜）+ **1 张价格目录**（455 模型，按输出价升序）+ **1 张性能榜**（398 模型，`performance_v3` mean 口径）。免费档共 739 个模型 |
| **合计（全量库）** | **328** | **41,411** | 9 个分组 / 3,392 个原始模型名（2,597 个归一身份）；≥2 源可对照模型 **305** 个（**HF/LS/OR 三源口径**；四源 **41** 个）。**窗口 3 个月的有效基础：296 表 / 40,295 条（窗口外 32 张）** |

## 5. 可复现（命令行）

```powershell
uv run refresh_data.py                     # 一键更新：重拉数据 + 重建全部派生文件
uv run build_ui_data.py                    # raw/*.json → ui/data.js（界面数据）
uv run build_ui_data.py --split            # 云端模式：core + 328 单表行分片 + 2 个元数据分片
uv run build_report.py                     # 从 raw/*.json 重新生成报告 + CSV
uv run build_report.py --check             # 只校验（schema/行数/空值/rank 连续性）
uv run build_report.py --window-months 3    # 有效数据基础=最近 3 个月（默认）；附录 C 列窗口外表
uv run build_report.py --window-months 0    # 全量口径（不过滤，328 表）
uv run build_routing.py --window-months 3    # 派工表按引用榜 as_of 过滤，窗口外行进附录
uv run build_task_matrix.py --window-months 3  # 任务场景 Top30 只在窗口内榜合成
uv run task_defs.py --verify               # 校验《任务场景.md》↔ data.json ↔ 重算 Top30 逐项一致
uv run build_index.py                      # D2：从 raw/*.json 全量重建 SQLite 派生索引
uv run build_index.py --check              # raw ↔ SQLite 对账（sources/tables/rows/models）
uv run build_index.py --stats              # 只打印库统计
uv run build_index.py --model "glm-4.5v"   # 按模型查询，并对比 JSON 全表扫耗时
uv run fetch_official_bench.py             # 重新拉取 HF 官方基准榜（写入 raw/official-bench.json）
uv run fetchers/fetch_lmarena.py           # 重新拉取 LMArena 全部 config（arena-text/media）
uv run fetchers/collect_code_bench.py      # 重新拉取代码榜
uv run fetchers/build_misc.py              # 重新拉取嵌入/检索/其他专项（MTEB 全量，较慢）
uv run fetchers/fetch_llmstats.py          # ★重新拉取 LLM Stats（默认 REST，70 表约 2 分钟）
uv run fetchers/fetch_llmstats.py --resume # 断点续跑：复用当日已抓取的表，只补缺失（省额度）
uv run fetchers/fetch_llmstats.py --transport mcp   # 分类榜改走 MCP 端点（基准榜回退 REST）
uv run fetchers/fetch_llmstats.py --verify-mcp      # MCP 与 REST 前 5 名逐行比对
uv run fetchers/fetch_llmstats.py --dry-run         # 只看取数计划，不联网
uv run fetchers/fetch_openrouter.py         # ★重新拉取 OpenRouter（32 张表，秒级，免 key 可跑）
uv run fetchers/fetch_openrouter.py --dry-run  # 只看端点计划，不联网
uv run fetchers/fetch_artificialanalysis.py # ★重新拉取 AA 免费档（9 张表 / 4 请求）
uv run fetchers/fetch_artificialanalysis.py --dry-run  # 只抓取并打印统计，不写 raw/state
uv run build_routing.py                    # 重新生成《任务派工速查表》
uv run inventory.py                        # 打印各表清单与榜首
uv run verify_sample.py                    # 独立抽样校验（换一条取数路径回比源站；区分漂移与转录错误）
uv run verify_sample.py --selftest         # 校验判别逻辑本身（离线，6 个合成用例）
uv run source_registry.py                  # 数据源注册表自检（组清单 vs raw 落盘）
uv run source_registry.py --strict         # 缺任一登记组 raw / 存在未登记组 → exit 1
uv run family_analysis.py                  # 家族 dominance 与 CI 重叠分析
```

### 构建形态：本地 full / 云端 `--split`（S4 首屏瘦身）

| 形态 | 命令 | 用途 |
|---|---|---|
| **full（本地默认）** | `uv run build_ui_data.py` | 本机回环无传输瓶颈，少一层分片依赖，开发/调试直接 |
| **split（部署/性能验证）** | `uv run build_ui_data.py --split` | 云端首屏；`index.html` 按 `meta.shards` 按需注入分片 |

`--split` 产物清单：

- `ui/data.js`（core）：不含 `tasks[].top`、不含 `crosssource`、`model_stats` 不含 `models`，带 `meta.shards = {"model_stats":"data/model_stats.js","crosssource":"data/crosssource.js"}`；
- `ui/data/rows/<id>.js`：328 个单表行分片（原有能力）；
- `ui/data/model_stats.js`：`window.__LLM_DATA__.meta.model_stats.models = [...]`（**只补 `.models`**，core 保留其余键；整体覆盖会丢键）；
- `ui/data/crosssource.js`：`window.__LLM_DATA__.crosssource = {...}`（**整体赋值**；core 里连空对象都没有）。

**首屏实测（gzip -9）**：core **73,885 B（≈72.2 KB）**，较 full 全量 `data.js` 的 **2,059,722 B** **降 96.4%**；按需分片 `model_stats.js` 1,003,627 B（gzip 223,865 B）、`crosssource.js` **163,387 B**（gzip 20,894 B）。浏览器行为（真 split 产物）：能力榜只取 core、**零分片预取**；点「模型查询」才取 `model_stats.js`（2,597 模型 / 2,156 选项）；点「多源对照」才取 `crosssource.js`（15 组配对 / **22 个**覆盖度键，含 `win`，且不连带 `model_stats`）；console 0。

- **跨源覆盖度两形态同口径（方案 C）**：构建期预计算 `crosssource.coverage.win`（五档 × 七字段），split 侧优先读 `win[窗口]`、缺失时回退并标注口径——full 与 split 的五档数字因此逐项相等（1/3/6/12/all = **1815 / 1942 / 1952 / 2107 / 2278**；`ls=395`、`orTables=32`、`orModels=378` 恒定）；该字段进 payload 只增约 471 B（构建 `9c5ff41` + 读取 `288061e`）。

- **数据等价**：split 与 full 的数据内容一致——`crosssource` 整块 JSON 相同、`model_stats.models` 2,597 条逐行相同，差异只在加载方式；
- **两种形态都必须 `uv run selfcheck.py` 10/10**：split 断言 `meta.shards` 恰两键、两文件存在且非空、core 不含 `crosssource`/`model_stats.models`；full 断言两者内嵌且无 `meta.shards`；
- `ui/data.js` 与 `ui/data/` 均在 `.gitignore`（产物不入库）；切回 full 只需重跑不带 `--split` 的命令。

### 运维/巡检工具（三个新工具）

| 工具 | 命令 | 说明 |
|---|---|---|
| 归一新写法巡检 | `uv run scan_norm_unknown.py --days 14` | 扫最近 14 天 raw 的未知括号 / 未签字裸名别名 / 疑似多 key 家族；`--all` 扫全部，`--strict` 有发现即 exit 1。提交版基线 **39 / 0 / 9**（清单 `archive/norm-unknown-scan.txt`） |
| 更新节奏报表 | `uv run report_update_cadence.py` | 基于 `index/fetch-state.json` 历史，按源输出更新间隔/样本数；`--json` 输出机器可读，`--min-samples` 调判定门槛 |
| LMArena 自愈 | `uv run fetchers/lmarena_selfheal.py --probe-only` | 探测 `config=text` 是否恢复；恢复后去掉 `--probe-only` 执行补抓并清 `degraded` |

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
| LMArena（文本/多模态） | ✅ | `fetchers/fetch_lmarena.py` | 全部 config 的 parquet，约 1–3 分钟 |
| HF 官方基准 | ✅ | `fetch_official_bench.py` | HF 全部官方榜，约 1–2 分钟 |
| 代码与软件工程 | ✅ | `fetchers/collect_code_bench.py` | SWE-Arena / BigCodeBench / 红帽榜等 |
| 嵌入检索与其他专项 | ✅ | `fetchers/build_misc.py` | MTEB 全量较慢（数分钟） |
| **LLM Stats** | ✅ | `fetchers/fetch_llmstats.py` | 70 张表（30 综合 + 40 基准），约 2 分钟；`LLMSTAT_API_KEY` → `LLMSTAT_API_KEY1`（仅 429 配额回退） |
| **OpenRouter** | ✅ | `fetchers/fetch_openrouter.py` | 32 张表（1 价格目录 + 3 AA 指数 + 28 Design Arena）；目录公开免 key |
| **Artificial Analysis** | ✅ | `fetchers/fetch_artificialanalysis.py` | 免费档 9 表，4 请求/轮；`ArtificialAnalysis_API_KEY` → `_KEY1` → `_KEY2`（三 key 各 100 次/24h 独立配额，仅 429 配额回退；401/403 fatal） |
| 语音识别与合成 | ❌ 快照保留 | — | 官方 Space 仅提供 Gradio 端点、无静态数据文件，暂未做自动重拉；界面与报告中保留 2026-11-07 快照并标注日期 |

## 6. 质量保证（已执行）

1. **Schema 校验**：**328** 张表全部具备 `category_id/category_name/source_name/source_url/metric/as_of/rows`，row 具备 `rank/model`。
2. **独立抽样回比（2026-11-11 改造，审计 M3 / b14 联网实跑）**：用**另一条取数路径**（datasets-server `/rows`，而提取时用 parquet）重新拉取 9 张表（覆盖文本、Agent、视觉、视觉风格控制、网页开发、文生图、视频编辑）。判定分流：模型名不在源侧板上 / 分数差超容差（前提：快照 ≤ `--fresh-hours`，默认 6h）→ **FAIL（STRUCT）**；位次变化、模型进出前 N、分数小幅变动 → **DRIFT（不报告失败）**。判别逻辑有离线合成用例自证（`--selftest`）。
3. **空值/名次一致性**：发现并修正了一处「空比较假通过」；`asr_multilingual` 23 行无官方名次，已在报告中与有名次的行**物理分离**并标注。
4. **数值合理性**：拦截了 MTEB 聚合中「速度任务吞吐量污染均值」的真实数据 bug（修正后 Top1 为 bge-m3 77.75）。
5. **机器可判定的风险标记**：数据日期距今 >180 天的榜单自动打 **⚠️ 陈旧** 标记（当前 **24** 张）；无分数行自动分离并告警。
6. **界面数据一致性**：`build_ui_data.py` 直接消费 `raw/*.json`，任务场景全量合成榜与真源逐项一致（`task_defs.py --verify`）；一键更新后界面自动重建。
7. **HF × LLM Stats 同基准交叉验证**：15 组配对中多数有可比样本，同基准 Spearman ρ 高（SWE-Bench Pro / Multilingual / DeepSWE / GPQA / MMLU-Pro / MMMU-Pro / Terminal-Bench 2.0 / ScreenSpot Pro 等 ρ≈1.000），唯一低相关的是「HF 人类偏好 vs LLM Stats 跨榜综合」的编程能力对照，属**口径差异**而非数据错误。
8. **LLM Stats 数据清洗**：同一模型多个版本/提供方条目按模型名去重后重排名次，并在表 notes 标注原始条数与去重后条数。
9. **D2 SQLite 派生索引**：`build_index.py --check` 对账 `sources/tables/rows/models` 与 raw 一致；DB 只读派生、删 `index/` 即回滚，**不在构建关键路径**。

## 7. 已知局限（请务必与报告「口径与可比性」同读）

- **不可横向比较**：Arena Score（Bradley-Terry）、IPS 分、WER、pass@1、Elo、MTEB mean、**TrueSkill 保守评分**、AA 指数是不同量纲，**跨榜不可比**。
- **LLM Stats 的边界**：① 仅 **395** 个模型（HF **1,959** 个），覆盖窄；② 单基准分数全部 `is_self_reported=true / verified=false`，与 HF 官方榜同属自报口径、未经独立审计；③ 综合榜是跨榜 TrueSkill 聚合，不能与单基准分数比数值；④ 小模型可能在某个综合榜排前列（样本/基准数少时 TrueSkill 噪声大）——请同时看 `benchmarks_evaluated` 字段。
- **Artificial Analysis（免费档）的边界**：① 免费档只有约 **739** 个模型，**不是完整目录**（全量目录需 Pro）；② **上游稀疏覆盖**：`aa_intelligence` 仅 **126/739 ≈ 17%** 非空，`aa_performance` 仅 **398/739 ≈ 53.9%** 非空（`performance_v3` mean 口径；旧 `performance` 官方自 2026-12-10 起返回 null）；③ `coding_index` / `agentic_index` 官方已停发，恒 null，不展示；④ **AA 与 OpenRouter 内嵌的 `openrouter_aa_*` 三指数同源，不构成独立互证**；⑤ AA 价格/性能表 `as_of`=抓取日（源方无逐榜日期）。
- **部分 HF 榜单已停更**：BigCodeBench（2025-04）、Big Code Models（2024-11）、OpenVLM（2025-04）等；HF 上代码类榜单整体更新慢于 LMArena。
- **不足 30 条的真实榜单**：image_edit/agentic、multi_image_edit/agentic、text_to_image/agentic、video_edit、swe_arena_agent、swe_arena_model、rh_terminal_bench_2、cwe_bench_v2 等——均全量收录并在 notes 写明。
- **`asr_multilingual` 只有 7 条官方名次**：该榜仅对覆盖全部 9 种语言的模型给均值；其余 23 行在报告中单独列出（附每语言真实 WER），**不构成排名**。上游结构性缺指标（非采集丢失/解析漏字段），`build_report` 告警同此口径。
- **能力维度缺口**：HF 侧「函数调用/工具使用」无含分数的官方榜（BFCL 分数在站外）——**已由 LLM Stats 的 BFCL v4 / tau2 / tau3 补齐**。
- **语音组暂不支持自动更新**：见 §5 表格说明。
- **时间窗口（有效数据基础，ADR-002）**：默认 **3 个月**，按**表级 `as_of`** 过滤（行级日期不成规模且会破坏 Top30 名次语义）。无日期/不可解析的表在窗口内**剔除并计数**（切「全部」可找回）。窗口是**派生视图**：`raw/`、`csv/` 与 `data.js` 的 `tables[]` 始终全量，报告类派生物用 `--window-months` 控制；窗口外榜单逐张列在报告附录 C，不删除。
  - `as_of` 取值按三级：**上游内容时间戳（HF `lastModified`）> 我方表级内容变化日 > 抓取日兜底**，且**只在内容真正变化时前进**（内容未变时连续刷新 `as_of` 不重置）。openrouter 组 `as_of`=目录抓取日（源方无逐榜日期），属「刷新即新鲜」的已知口径限制。
- **跨源匹配是启发式的**：模型名归一化后匹配（五段式身份：base / 日期 / 参数量 / 推理档 / 打包形态），同名不同版本可能误配；多源对照页给出各源原始名与名次、分数可人工核对。
- **OpenRouter 的口径边界**（第三数据源）：① 它的 Artificial Analysis / Design Arena 是**第三方评测经 OpenRouter 目录聚合**，不是 OpenRouter 自评测，与 HF / LLM Stats 不可横向比较；② OpenRouter **没有官方排名 API**，价格表 `rank` 是**本项目按输入价升序**编的位次，Design Arena 的 `rank` 来自源方字段；③ 源方 Design Arena `rank` 有并列，本表 `rank` 为 1..N 位次、源方原始名次保留在 `extra.source_rank`；④ 目录把 `:batch` / `:free` 端点作为独立 id（同分）——AA 指数榜与 Design Arena 榜已按 base slug 去重；价格目录**不去重**（不同端点价格可能不同）；⑤ 在「多源对照」C 区**并列展示**，因量纲不同**不与 HF / LLM Stats 计算 Spearman ρ**。
- **归一化巡检遗留**：`scan_norm_unknown.py` 当前基线 **39 / 0 / 9**；剩余 9 个「疑似多 key 家族」为已知「同榜共存、不并」家族（hunyuanstandard / rekaflash / seedream40 等），留作人工巡检项。

## 8. 数据来源

- **Hugging Face**（第〇～五组）：
  - LMArena 官方数据集：https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset
  - 其余：Open ASR / Open TTS / MTEB(results) / TabArena / OpenNLI / VBench / OpenVLM / SWE-Arena / BigCodeBench / Big Code Models / Red Hat Coding Agent / CWE-bench（各表均标注 URL 与日期）
- **LLM Stats**（第六组）：
  - 官网：https://llm-stats.com　｜　MCP 端点：`https://mcp.llm-stats.com/mcp`　｜　Stats API：`https://api.llm-stats.com/stats/v1`
  - 文档：https://docs.llm-stats.com/api-reference/mcp
  - 取数口径：`/rankings`（TrueSkill 综合榜）+ `/scores`（单基准实测榜），每表标注 `as_of` 与传输方式
  - 凭据（**双槽位**）：主 `LLMSTAT_API_KEY` → 备用 `LLMSTAT_API_KEY1`，均按
    环境变量 → `~/.dsh/.env` → `AI-settings/secrets/secrets.env` 解析（`--key-file` 仅覆盖主 key）；本项目不保存明文。
  - **回退策略（仅配额）**：只有主 key 返回 `HTTP 429 quota_exceeded` 才切到备用槽位并重试同一请求；
    `401/403/5xx/普通 429 限流` 一律**不回退、不掩盖**（避免把权限/故障问题伪装成配额问题）。
  - **取证字段**：`raw/llm-stats.json` 的 `transport` 里记录 `key_slots`（每个槽位的来源与请求数）、
    `key_slot_used`、`fallback{triggered,from,to,reason}`、`requests_by_slot`、`key_error` —— 均**不含 key 本体**。
  - `uv run fetchers/fetch_llmstats.py --probe-keys`：只读探测两个槽位状态（HTTP/错误码），不写任何文件。
- **OpenRouter**（第七组）：
  - 官网 / 目录 API：https://openrouter.ai/api/v1/models （公开，免 key）
  - 第三方评测来源：Artificial Analysis（三指数）与 Design Arena（Elo / win_rate / rank），经 OpenRouter 目录 `benchmarks` 字段聚合转发
  - 凭据：`OPENROUTER_API_KEY` 仅用于 `GET /api/v1/auth/key` 刷新前健康检查（目录端点公开免 key）。
  - **读取顺序（b4 收敛，仅两级）**：① 环境变量 `OPENROUTER_API_KEY` → ② `<项目>/../../AI-settings/secrets/secrets.env`。本项目不保存明文，任何输出只出现「来源 + 长度」。
- **Artificial Analysis**（第八组，Data API 免费档）：
  - 官网 / 文档：https://artificialanalysis.ai　｜　Data API 文档：https://artificialanalysis.ai/data-api/docs
  - 取数端点：`GET https://artificialanalysis.ai/api/v2/language/models/free?page=1..4`（`page_size=200`、4 页、**4 请求/轮**）；`x-api-key` 头
  - 字段：`evaluations` 9 键（综合智能 + 6 个 Capability + coding/agentic 恒 null）、`pricing` 4 键（input/output/cache_hit/cache_write）、`performance_v3` 3 键（mean 口径）；免费档共约 739 个模型
  - 凭据（**三槽位**）：`ArtificialAnalysis_API_KEY` → `ArtificialAnalysis_API_KEY1` → `ArtificialAnalysis_API_KEY2`，按 环境变量 → `AI-settings/secrets/secrets.env` 解析；三 key 各 100 次/24h **独立配额**（实测 96/98/98），**仅 429 quota_exceeded 回退，401/403 记 fatal 不盲切**
  - **署名**：使用 AA API 数据须署名（官方条款：visible byline 或 footer link 即可）。本项目在**数据总览页**显示「数据来自 Artificial Analysis（Data API）」+ 官网链接（由 `source_registry` 的 `attribution` 字段驱动，数据驱动渲染，不针对 AA 写死）

> HF 部分全部为 Hugging Face 站内公开数据，未使用任何私有令牌；`raw/` 与 `csv/` 保留完整溯源链。
> LLM Stats 与 AA 部分经 API key 访问（免费档），额度与调用方式见 §5。

## 9. 版本控制与回滚

本项目已初始化 Git（`main` 分支）。标签：**`v2.0.0`**（双数据源版）、**`v2.1.0`**（多源重构前的冻结基线，含审计与 ADR 文档）。

```powershell
git log --oneline --decorate        # 查看历史
git diff                            # 查看未提交改动
git checkout -- <file>              # 回滚单个文件
git reset --hard v2.1.0             # 回到多源重构前的冻结基线（`v2.0.0` 为更早的双数据源版）
git clean -fd                       # 清理未跟踪的新文件（谨慎）
```

**入库范围**（`.gitignore` 已配置）：

| 入库 | 不入库（可再生成 / 可删除） |
|---|---|
| 全部源码、Docker/Compose、README、`.gitignore`/`.gitattributes` | `csv/`（329 个 CSV，可由 `raw/` 重建） |
| `raw/` 全部原始数据与快照（溯源层，数据变更即产生 diff） | `ui/data.js`、`ui/data.json`、`ui/data/`（生成物：rows 分片 + S4 元数据分片） |
| 三份 Markdown 交付物（能力报告 / 派工表 / 任务场景榜） | `index/`（SQLite 派生索引 + fetch-state.json，删掉即回滚） |
| `ui/index.html`、`ui/serve_ui.py`、`ui/preview/*.png` | `archive/`（归档区，可整体删除） |

> 建议每次改完数据管线后 `git add -A && git commit -m "..."`；重新拉数据前先提交，便于对比与回滚。
