# 大模型能力排行榜 Top30 · 交付说明（HF + LLM Stats + OpenRouter 三数据源）

本目录是「从 Hugging Face、LLM Stats 与 OpenRouter 获取大模型各能力分类排名（每类 Top 30）」任务的完整交付物，
并提供**可视化界面**（下拉筛选 + 多源对照 + 一键更新）。

> **取数口径**：`raw/` 与 `csv/` 保存源方**全量**榜单（抓取器默认不限行数），**不是** Top30 切片；
> 报告与界面默认每榜展示 **Top30**，界面另有「Top10 / Top30 / 全部」选择器可看全量。窗口过滤按表级 `as_of`。

> **2026-11-11 起为三数据源**：原有 6 组数据全部来自 Hugging Face；第 7 组来自 **LLM Stats**
> （经 MCP / Stats API 获取）；第 8 组来自 **OpenRouter**（模型目录 + 其聚合的 Artificial Analysis / Design Arena 第三方评测）。
> HF 与 LLM Stats 在界面与报告中提供**同基准交叉验证**（多源对照 B 区）；OpenRouter 在**多源对照 C 区并列展示**（价格 / AA 三指数 / 上下文 / 各源榜数），因量纲不同**不与 HF / LLM Stats 计算 Spearman ρ**。
>
> **可插拔多源架构（ADR-001）**：分组清单的唯一真源是 `source_registry.py`；新增数据源 = 注册表加一条 + 写一个 fetcher，
> 不用再改 `refresh_data.py` / `build_report.py` / `build_ui_data.py` / `ui/serve_ui.py` 里的任何清单。

## 1. 主交付物

| 文件 | 说明 |
|---|---|
| **`ui/index.html`** | **可视化界面（推荐入口）**：能力排行 Top30 / 任务场景 Top30 / 派工速查 / **多源对照** / 模型查询 / 数据总览，含一键更新按钮 |
| **`模型能力排行榜-Top30.md`** | **最终报告**：核心结论速览 → 数据源总览 → 口径与可比性 → **多源对照** → 目录 → 各能力分类明细表 → 附录（未取数来源 / 数据校验告警） |
| **`任务派工速查表.md`** | 40 个任务场景 → 首选模型 + 分数 + 信号性质 + CI 显著性标注（含 LLM Stats 补的函数调用场景） |
| **`任务场景Top30.md`** | 任务场景合成榜：报告展示每场景 **Top30**（每榜**全量行** → 平均名次，**≥2 榜**才入选，并列按入选榜数↓、模型名字典序↑）；界面存全部达标模型，可按 Top10 / Top30 / 全部切换 |
| `csv/all-rankings.csv` | 全部榜单的长表（一行一个模型条目，含来源/日期/口径字段），便于二次分析 |
| `csv/<group>__<category>.csv` | 按榜单拆分的 318 个 CSV（**全量**，不受时间窗口影响） |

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
| LLM Stats 凭据 | 容器通过环境变量 `LLMSTAT_API_KEY` / `LLMSTAT_API_KEY1` 透传（**不落盘**）。未设置时该分组告警并保留旧快照，其余分组不受影响 |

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
| ⏱ **时间窗口（全局）** | 顶栏选择器：**1 / 3 / 6 / 12 个月 / 全部** + 自定义（1–36 个月），默认 **3 个月**。状态由单一真源管理，同步到 `localStorage["hfui.win"]` 与 hash（`#win=3` / `#win=all`），分享链接即分享窗口视角。六个 tab 统一按「表集合 → 视图」过滤，页头显示「有效基础 N/M 张榜 · 窗口外 X 张」；窗口外数据不静默消失（计数/折叠/横幅） |
| 📊 能力排行 Top30 | **三级下拉筛选**：分组（8 组：HF 6 组 + LLM Stats + OpenRouter）→ 榜单（318 张，支持关键词过滤；按顶栏时间窗口显示「有效基础」）→ 显示条数（Top10/30/全部）；名次条形图 + 完整表 + 指标/日期/来源/口径说明；⚠️ 陈旧榜、CI 重叠、越低越好、自报未审计等标记；导出 CSV、复制直链 |
| 🎯 任务场景 Top30 | **场景选择器**（可搜索）→ 合成 Top30（平均名次 + 入选榜数 + 逐榜证据，可点击跳转）；达标不足 30 个时按实际行数展示并标注；单榜突出未达门槛名单；补充证据榜前三 |
| 🧭 派工速查 | 40 个任务场景 → 首选/第2/第3 + 数据日期 + 信号性质 + 备注；按信号性质筛选、关键词搜索、导出 CSV |
| 🔀 **多源对照** | **三源覆盖度 + HF × LLM Stats 同基准交叉验证**：覆盖度（HF 1846 / LLM Stats 387 / OpenRouter 367 个模型，OR 目录 469 条含 `:free`/`:batch` 端点变体）+ 交集（HF∩LS 253 / HF∩OR 196 / LS∩OR 166 / 三源 147 / ≥2 源 321）+ 15 组配对总览（Spearman ρ）+ 逐模型名次对照（Δ名次）+ 321 个 ≥2 源模型的跨源并列属性表（榜数按不同榜去重、变体计数、价格、AA 三指数、上下文、各源原始名）；导出 CSV。**OR 只并列展示，不与 HF/LS 算 ρ** |
| 🔍 模型查询 | 输入模型名（3025 个原始名 → 2012 个能力模型 + 120 个仅价格目录条目，支持模糊匹配）→ 不同榜数、前 3/前 10 次数、平均名次、逐榜表现；**支持多模型对比**（4–6 个，指标为行、模型为列） |
| ℹ️ 数据总览 | 数据规模统计、8 个分组分布、各能力维度冠军速览、数据源清单、未取数来源、口径与可比性、更新记录 |

其他细节：深链（`#tab=cap&id=arena_text_overall` / `#tab=cross`）、快捷键（`1`–`6` 切页 / `/` 聚焦筛选 / `U` 打开更新）、
筛选状态本地记忆、点击任意模型名进入该模型画像。界面截图见 `ui/preview/`。

### 一键更新

界面右上角「🔄 一键更新数据」：

1. 弹窗选择要重拉的分组（默认 = LMArena + HF 官方基准 + **LLM Stats** + **OpenRouter**，约 2–5 分钟）；
2. 显示逐步进度与实时日志（拉取 → 重建报告 → 重建派工表 → 重建任务场景榜 → 重建界面数据）；
3. 完成后自动刷新页面。

命令行等价方式：

```powershell
uv run refresh_data.py                    # 快速更新（LMArena + 官方基准 + LLM Stats + OpenRouter）
uv run refresh_data.py --all              # 全部可自动重拉的分组（含代码/MTEB，较慢）
uv run refresh_data.py --groups llmstats  # 只更新 LLM Stats
uv run refresh_data.py --groups openrouter # 只更新 OpenRouter（目录 + AA 指数 + Design Arena）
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
| `PUBLIC_READONLY=1` | ① `POST /api/update`、`GET /api/status` 一律返回 **404**（不广播端点存在，POST 会在容器日志留一行取证）；② `/api/ping` 精简为 `{ok, app, version, readonly: true}`（去 `pid`/`data_js` mtime）；③ 静态文件转**正向白名单**：仅 `index.html`、`data.js`、`data.json`、`preview/` 下的 `*.png`，其余路径一律 404（不区分 403，避免探测信息）；④ 响应追加 `X-Content-Type-Options: nosniff`、`Referrer-Policy: no-referrer` |
| `PUBLIC_HOSTS=h1,h2` | 逗号分隔，**追加**进 Host 白名单（默认回环 `127.0.0.1`/`localhost`/`::1`）。Funnel 会把自身域名作为 `Host` 转发进来，不加入会被 403 |

启动横幅会打印「模式：公开只读 / 本地」与最终 Host 白名单。
云端 compose 与之配套：**不挂 bind mount、不透传任何 key env**，容器内取数永不运行
（数据更新 = 本地生成 → 发布新镜像）；`.dockerignore` 已排除 `.env`、`.env.*`、`*.key`、`secrets.env`、`archive/`、`csv/`，防止机密误入镜像。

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
├── build_ui_data.py           # raw/*.json → ui/data.js（含任务场景 Top30 与多源对照程序化重算）
├── refresh_data.py            # 一键更新管线：重拉数据 → 重建报告/派工表/界面数据
├── fetchers/                  # 各组取数脚本（PEP 723，可单独 uv run）
│   ├── fetch_lmarena.py       #   LMArena 全部 22 个 config → arena-text / arena-media
│   ├── collect_code_bench.py  #   代码与软件工程榜
│   ├── build_misc.py          #   嵌入/检索与其他专项（MTEB / TabArena / VBench 等）
│   ├── fetch_llmstats.py      #   ★LLM Stats：30 综合榜 + 40 基准榜（REST / MCP 双传输）
│   └── fetch_openrouter.py    #   ★OpenRouter：价格目录 + AA 3 指数 + Design Arena 各榜（公开目录，免 key）
├── 模型能力排行榜-Top30.md     # 主报告（窗口 3 个月口径：308 张表 / 39,048 条；全量 318/39,621）
├── 任务派工速查表.md           # 派工速查（40 场景）
├── 任务场景Top30.md           # 任务场景合成榜（Top30）
├── build_report.py            # 报告 + CSV 生成（含多源对照章节）
├── build_routing.py           # 派工速查表生成
├── build_task_matrix.py       # 任务场景 Top30 生成
├── fetch_official_bench.py    # 重拉 HF 官方基准榜（按 eval_results 自动发现）
├── verify_sample.py           # 独立抽样校验（区分转录错误 vs 上游漂移）
├── source_registry.py         # ★数据源单一注册表（分组清单唯一真源，ADR-001；含窗口日期工具 ADR-002）
├── task_routes.py             # ★派工 ROUTES 单一真源（40 场景，build_routing / build_ui_data 共用）
├── task_defs.py               # ★任务场景定义 + Top30 合成单一真源（md 与 UI 共用，含一致性断言）
├── en_labels.py               # ★EN 模式字段单一真源（分组/表名/metric/signal，含「非空且无 CJK」断言）
├── inventory.py / family_analysis.py / find_deepseek.py
├── raw/                       # 溯源层：8 组原始提取数据（14 个文件，勿手改）
├── csv/                       # 318 个 CSV（主报告的机器可读版）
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
| **〇、HF 官方基准实测榜** | **54** | **1304** | AIME/HMMT/GSM8K（数学）、GPQA/MMLU-Pro/HLE（知识）、SWE-bench 全家族/DeepSWE/CWE（代码）、Terminal-Bench 全家族/Toolathlon（终端 Agent）、olmOCR/MDPBench/ParseBench（文档 OCR）、MMMU-Pro/ScreenSpot/Video-MME（视觉）、ASR 官方聚合、LEXam（法律）、BRIGHT（检索）等 |
| 一、文本对话与知识推理 | 98 | 26999 | LMArena 文本主榜/风格控制/事实性 × 29 个子类（综合、编程、数学、创意写作、难题、指令遵循、多轮、11 个语种、8 个行业）+ 搜索、文档、Agent 族 |
| 二、多模态理解与生成 | 47 | 4008 | 视觉理解（综合/OCR/图表/作业/幽默…）、网页开发、图像编辑、文生图、文生视频、图生视频、视频编辑、OpenVLM 交叉参考 |
| 三、代码与软件工程 | 10 | 556 | SWE-Arena（Model/Agent）、BigCodeBench（complete/instruct/Elo）、Big Code Models、Red Hat 编码 Agent 榜（SWE-Bench Verified / Pro Ansible / Terminal-Bench 2）、CWE-bench v2 |
| 四、语音识别与合成 | 3 | 90 | ASR 英文主榜、ASR 多语言榜、TTS 英文主榜 |
| 五、嵌入检索与其他专项 | 5 | 864 | MTEB 英文均值、MTEB Retrieval、TabArena（表格）、OpenNLI、VBench（文生视频） |
| **六、LLM Stats 第二数据源** | **70** | **3782** | **30 张跨榜 TrueSkill 综合榜**（代码/数学/推理/通用/对话/长上下文/指令遵循/写作/Agent/工具调用/视觉/多模态/语音/金融/法律/医疗 + 科学/知识/安全/检索/空间推理/视频/生物/物理/结构化输出/创造力/经济学/图像转文字/视觉定位/前端开发）+ **40 张单基准实测榜**（SWE-Bench 全家族/Terminal-Bench 2.0-2.1/DeepSWE/LiveCodeBench/HumanEval/Aider-Polyglot/SciCode/GPQA/SuperGPQA/MMLU/MMLU-Pro/MMLU-Redux/AIME 2024-2026/HLE/SimpleQA/IFEval/LiveBench/MMMU/MMMU-Pro/CharXiv-R/DocVQA 族/**BFCL v4 函数调用**/MCP Atlas/Toolathlon/tau2-retail/telecom/tau3-banking/OSWorld/Arena-Hard v2/ARC-AGI v2/AA-LCR/BrowseComp/**Finance Agent v2**） |
| **七、OpenRouter 第三数据源** | **32** | **2031** | **1 张价格目录**（469 个模型全量，按输入价升序；8 个路由模型 `pricing=-1` 哨兵无固定单价，score 置空不编名次）+ **3 张 Artificial Analysis 指数榜**（智能/编码/Agent，Top 30）+ **28 张 Design Arena 榜**（website/codecategories/gamedev/uicomponent/dataviz/3d/svg/asciiart + agents 系列，组合门槛 ≥5 模型）。价格表**越低越好**，其余越高越好 |
| **合计（全量库）** | **319** | **39660** | 速览覆盖 28 个维度 + 官方基准 54 榜 + LLM Stats 70 榜 + OpenRouter 32 榜；≥2 源可对照模型 321 个（其中三源 147 个）。**窗口 3 个月的有效基础：287 表 / 38,539 条（按各表真实 as_of）** |

## 5. 可复现（命令行）

```powershell
uv run refresh_data.py                     # 一键更新：重拉数据 + 重建全部派生文件
uv run build_ui_data.py                    # raw/*.json → ui/data.js（界面数据）
uv run build_report.py                     # 从 raw/*.json 重新生成报告 + CSV
uv run build_report.py --check             # 只校验（schema/行数/空值/rank 连续性）
uv run build_report.py --window-months 3    # 有效数据基础=最近 3 个月（默认）；附录 C 列窗口外表
uv run build_report.py --window-months 0    # 全量口径（不过滤，318 表）
uv run build_routing.py --window-months 3    # 派工表按引用榜 as_of 过滤，窗口外行进附录
uv run build_task_matrix.py --window-months 3  # 任务场景 Top30 只在窗口内榜合成
uv run task_defs.py --verify               # 校验《任务场景Top30.md》↔ data.json ↔ 重算 Top30 逐项一致
uv run fetch_official_bench.py             # 重新拉取 HF 官方基准榜（写入 raw/official-bench.json）
uv run fetchers/fetch_lmarena.py           # 重新拉取 LMArena 22 个 config（arena-text/media）
uv run fetchers/collect_code_bench.py      # 重新拉取代码榜
uv run fetchers/build_misc.py              # 重新拉取嵌入/检索/其他专项（MTEB 全量，较慢）
uv run fetchers/fetch_llmstats.py          # ★重新拉取 LLM Stats（默认 REST，70 表约 2 分钟）
uv run fetchers/fetch_llmstats.py --resume # 断点续跑：复用当日已抓取的表，只补缺失（省额度）
uv run fetchers/fetch_llmstats.py --transport mcp   # 分类榜改走 MCP 端点（基准榜回退 REST）
uv run fetchers/fetch_llmstats.py --verify-mcp      # MCP 与 REST 前 5 名逐行比对
uv run fetchers/fetch_llmstats.py --dry-run         # 只看取数计划，不联网
uv run fetchers/fetch_openrouter.py         # ★重新拉取 OpenRouter（32 张表，秒级，免 key 可跑）
uv run fetchers/fetch_openrouter.py --dry-run  # 只看端点计划，不联网
uv run build_routing.py                    # 重新生成《任务派工速查表》
uv run inventory.py                        # 打印各表清单与榜首
uv run verify_sample.py                    # 独立抽样校验（换一条取数路径回比源站；区分漂移与转录错误）
uv run scan_norm_unknown.py --days 14      # 归一新写法巡检：未知括号 / 未签字裸名别名 / 疑似多 key 家族
uv run report_update_cadence.py            # 各源更新节奏报表（fetch-state history + index/runs）
uv run fetchers/lmarena_selfheal.py --probe-only  # LMArena config=text 探测；恢复后去掉 --probe-only 自动补抓
uv run verify_sample.py --selftest         # 校验判别逻辑本身（离线，6 个合成用例）
uv run source_registry.py                  # 数据源注册表自检（组清单 vs raw 落盘）
uv run family_analysis.py                  # 家族 dominance 与 CI 重叠分析
```

- `raw/*.json` 是**各分组的原始提取结果**（未被报告脚本改动，保留取证记录）。
- 报告与界面中的每个数字都直接来自 `raw/*.json`，脚本不做任何人工转录或推算。
- 《任务场景Top30》与 40 场景派工表由脚本**程序化重算**（`build_ui_data.py` / `build_routing.py`），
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
| HF 官方基准 | ✅ | `fetch_official_bench.py` | HF 全部官方榜，约 1–2 分钟 |
| 代码与软件工程 | ✅ | `fetchers/collect_code_bench.py` | SWE-Arena / BigCodeBench / 红帽榜等 |
| 嵌入检索与其他专项 | ✅ | `fetchers/build_misc.py` | MTEB 全量较慢（数分钟） |
| **LLM Stats** | ✅ | `fetchers/fetch_llmstats.py` | 70 张表（30 综合 + 40 基准），约 2 分钟；需 `LLMSTAT_API_KEY`（配额耗尽时自动回退 `LLMSTAT_API_KEY1`）；额度紧张可 `--resume` 分批 |
| **OpenRouter** | ✅ | `fetchers/fetch_openrouter.py` | 32 张表（1 价格目录 + 3 AA 指数 + 28 Design Arena）；目录公开免 key，`OPENROUTER_API_KEY` 仅用于健康检查 |
| 语音识别与合成 | ❌ 快照保留 | — | 官方 Space 仅提供 Gradio 端点、无静态数据文件，暂未做自动重拉；界面与报告中保留 2026-11-07 快照并标注日期 |

## 6. 质量保证（已执行）

1. **Schema 校验**：318 张表全部具备 `category_id/category_name/source_name/source_url/metric/as_of/rows`，row 具备 `rank/model`。
2. **独立抽样回比（2026-11-11 改造，审计 M3 / b14 联网实跑）**：用**另一条取数路径**（datasets-server `/rows`，而提取时用 parquet）重新拉取 9 张表（覆盖文本、Agent、视觉、视觉风格控制、网页开发、文生图、视频编辑）。旧版要求「逐字节完全一致」，对**实时榜**永远 9/9 FAIL；现改为**分流判定**：模型名不在源侧板上 / 分数差超容差（前提：快照 ≤ `--fresh-hours`，默认 6h）→ **FAIL（STRUCT）**；位次变化、模型进出前 N、分数小幅变动 → **DRIFT（不判失败，仅报告）**。**实测结果（2026-11-11 20:5x，快照 0.4h、硬门禁开启）：PASS=9 DRIFT=0 FAIL=0**。判别逻辑有 7 个离线合成用例自证（`--selftest`）。> 期间发现并修复一个真实匹配 bug：同榜匹配若用「去括号归一化」，`X (High)` 与 `X (Max)` 会撞成同一键、拿 High 的分去比 Max 的行（实测假 FAIL 达 −71 Elo）；已改为**同榜精确名匹配**并加回归用例。
3. **空值/名次一致性**：发现并修正了一处「空比较假通过」（校验脚本自身缺陷）；发现 `asr_multilingual` 23 行无官方名次，已在报告中与有名次的行**物理分离**并标注。
4. **数值合理性**：拦截了 MTEB 聚合中「速度任务吞吐量污染均值」的真实数据 bug（曾使 Top1 达到 9278.96，修正后为 bge-m3 77.75）。
5. **机器可判定的风险标记**：数据日期距今 >180 天的榜单自动打 **⚠️ 陈旧** 标记（当前 10 张）；无分数行自动分离并告警。
6. **界面数据一致性**：`build_ui_data.py` 直接消费 `raw/*.json`，任务场景 Top30 与原文逐名一致；一键更新后界面自动重建。
7. **HF × LLM Stats 同基准交叉验证（2026-11-11 新增）**：15 组配对中 14 组有可比样本，同基准 Spearman ρ = 0.74–1.00（SWE-Bench Pro / Multilingual / DeepSWE / GPQA / MMLU-Pro / MMMU-Pro / Terminal-Bench 2.0 / ScreenSpot Pro 均 ρ=1.000），
   说明两源在客观基准上高度一致；唯一低相关的是「HF 人类偏好 vs LLM Stats 跨榜综合」的编程能力对照（ρ=0.236），属**口径差异**而非数据错误。
8. **LLM Stats 数据清洗**：该源对同一模型可能有多个版本/提供方条目（如 Claude Fable 5 出现 3 次同分），管线按模型名**去重后重排名次**（原始 48 条 → 24 个唯一模型），并在表 notes 标注原始条数与去重后条数。

## 7. 已知局限（请务必与报告「口径与可比性」同读）

- **不可横向比较**：Arena Score（Bradley-Terry）、IPS 分、WER、pass@1、Elo、MTEB mean、**TrueSkill 保守评分**是不同量纲，**跨榜不可比**。
- **LLM Stats 的边界**：① 仅 387 个模型（HF 1846 个），覆盖窄；② 单基准分数全部 `is_self_reported=true / verified=false`，与 HF 官方榜同属自报口径、未经独立审计；③ 综合榜是跨榜 TrueSkill 聚合，不能与单基准分数比数值；④ 小模型可能在某个综合榜排前列（样本/基准数少时 TrueSkill 噪声大）——请同时看 `benchmarks_evaluated` 字段。
- **部分 HF 榜单已停更**：BigCodeBench（2025-04）、Big Code Models（2024-11）、OpenVLM（2025-04）等；HF 上代码类榜单整体更新慢于 LMArena。
- **不足 30 条的真实榜单**：image_edit/agentic（23）、multi_image_edit/agentic（17）、text_to_image/agentic（27）、video_edit（11）、swe_arena_agent（8）、swe_arena_model（23）、rh_terminal_bench_2（2）、cwe_bench_v2（11）、text_to_image 三语种子榜（各 8）、LLM Stats audio 综合榜（8）等——均全量收录并在 notes 写明。
- **`asr_multilingual` 只有 7 条官方名次**：该榜仅对覆盖全部 9 种语言的模型给均值；其余 23 行在报告中单独列出（附每语言真实 WER），**不构成排名**。
- **能力维度缺口**：HF 侧「函数调用/工具使用」无含分数的官方榜（BFCL 分数在站外）——**已由 LLM Stats 的 BFCL v4 / tau2 / tau3 补齐**。
- **语音组暂不支持自动更新**：见 §5 表格说明。
- **时间窗口（有效数据基础，ADR-002）**：默认 **3 个月**，按**表级 `as_of`** 过滤（行级日期不成规模且会破坏 Top30 名次语义）。无日期/不可解析的表在窗口内**剔除并计数**（切「全部」可找回）。openrouter 组 `as_of`=目录抓取日（源方无逐榜日期），属「刷新即新鲜」的已知口径限制。窗口是**派生视图**：`raw/`、`csv/` 与 `data.js` 的 `tables[]` 始终全量，报告类派生物用 `--window-months` 控制；窗口外榜单逐张列在报告附录 C，不删除。
- **跨源匹配是启发式的**：模型名归一化后匹配，同名不同版本可能误配；多源对照页给出各源原始名与名次、分数可人工核对。
- **OpenRouter 的口径边界**（第三数据源）：① 它的 Artificial Analysis / Design Arena 是**第三方评测经 OpenRouter 目录聚合**，不是 OpenRouter 自评测，与 HF / LLM Stats 不可横向比较；② OpenRouter **没有官方排名 API**（`/api/v1/rankings` 实测 404），价格表的 `rank` 是**本项目按输入价升序**编的位次（notes/metric 已明示），Design Arena 的 `rank` 才来自源方字段；③ 源方 Design Arena `rank` **有并列**（同一名次多个模型），本表 `rank` 为 1..N 位次、源方原始名次保留在 `extra.source_rank`；④ 目录把 `:batch` / `:free` 端点作为独立 id（同分）——**AA 指数榜与 Design Arena 榜已按 base slug 去重**（保留无后缀 > `:free` > `:batch`，原始条数与移除数写进 notes），价格目录**不去重**（不同端点价格可能不同）；⑤ 在「多源对照」C 区**并列展示**（价格 / AA 三指数 / 上下文 / 各源榜数），因量纲不同**不与 HF / LLM Stats 计算 Spearman ρ**。

## 8. 数据来源

- **Hugging Face**（第〇～五组）：
  - LMArena 官方数据集：https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset （数据日期 2026-11-06 / Agent 2026-11-04）
  - 其余：Open ASR / Open TTS / MTEB(results) / TabArena / OpenNLI / VBench / OpenVLM / SWE-Arena / BigCodeBench / Big Code Models / Red Hat Coding Agent / CWE-bench（各表均标注 URL 与日期）
- **LLM Stats**（第六组）：
  - 官网：https://llm-stats.com　｜　MCP 端点：`https://mcp.llm-stats.com/mcp`　｜　Stats API：`https://api.llm-stats.com/stats/v1`
  - 文档：https://docs.llm-stats.com/api-reference/mcp
  - 取数口径：`/rankings`（TrueSkill 综合榜）+ `/scores`（单基准实测榜），每表标注 `as_of` 与传输方式
  - 凭据（**双槽位**）：主 `LLMSTAT_API_KEY` → 备用 `LLMSTAT_API_KEY1`，均按
  `环境变量 → ~/.dsh/.env → AI-settings/secrets/secrets.env` 解析（`--key-file` 仅覆盖主 key）；本项目不保存明文。
  - **回退策略（仅配额）**：只有主 key 返回 `HTTP 429 quota_exceeded` 才切到备用槽位并重试同一请求；
    `401/403/5xx/普通 429 限流` 一律**不回退、不掩盖**（避免把权限/故障问题伪装成配额问题）。
  - **取证字段**：`raw/llm-stats.json` 的 `transport` 里记录 `key_slots`（每个槽位的来源与请求数）、
    `key_slot_used`、`fallback{triggered,from,to,reason}`、`requests_by_slot`、`key_error` —— 均**不含 key 本体**，
    QA/运维可据此证明回退是否真的发生。
  - `uv run fetchers/fetch_llmstats.py --probe-keys`：只读探测两个槽位状态（HTTP/错误码），不写任何文件。
  - **取证口径**：上述 `transport` 取证字段仅在**成功产出新快照**时落盘；若取数整体失败（如备用槽位 403），raw 保留旧快照不改写，此时以 `--probe-keys` 输出与运行日志为准（`refresh_data` 只回显子进程末 12 行，完整日志请直接跑 fetcher）。

- **OpenRouter**（第七组）：
  - 官网 / 目录 API：https://openrouter.ai/api/v1/models （公开，免 key）
  - 第三方评测来源：Artificial Analysis（三指数）与 Design Arena（Elo / win_rate / rank），经 OpenRouter 目录 `benchmarks` 字段聚合转发
  - 凭据：`OPENROUTER_API_KEY` 仅用于 `GET /api/v1/auth/key` 刷新前健康检查（目录端点公开免 key）。
  - **读取顺序（b4 收敛，仅两级）**：① 环境变量 `OPENROUTER_API_KEY` → ② `<项目>/../../AI-settings/secrets/secrets.env`。
    不再读取 `~/.dsh/.env`（那是 LLM Stats 的历史兼容路径，与本任务「只从 secrets.env 或环境变量读取」的规则不符）。
    真源在 AI-settings 的 `secrets/secrets.env`，本项目不保存明文，任何输出只出现「来源 + 长度」。

> HF 部分全部为 Hugging Face 站内公开数据，未使用任何私有令牌；`raw/` 与 `csv/` 保留完整溯源链。
> LLM Stats 部分经 API key 访问（Community 免费档），额度与调用方式见 §5。

## 9. 版本控制与回滚（2026-11-11 起）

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
| 全部源码、Docker/Compose、README、`.gitignore`/`.gitattributes` | `csv/`（318 个 CSV，可由 `raw/` 重建） |
| `raw/` 全部原始数据与快照（溯源层，数据变更即产生 diff） | `ui/data.js`、`ui/data.json`（`build_ui_data.py` 生成） |
| 三份 Markdown 交付物（能力报告 / 派工表 / 任务场景榜） | `archive/`（归档区，可整体删除） |
| `ui/index.html`、`ui/serve_ui.py`、`ui/preview/*.png` | `__pycache__/`、日志、`.env` 等 |

> 建议每次改完数据管线后 `git add -A && git commit -m "..."`；重新拉数据前先提交，便于对比与回滚。




