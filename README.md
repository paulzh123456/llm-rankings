<div align="center">

# 大模型能力排行榜

### 四个数据源，一张双语排行榜

**Hugging Face · LLM Stats · OpenRouter · Artificial Analysis**，一次聚合、**334 张榜 / 42,256 条**全量收录，中英双语界面，下拉筛选 + 多源对照 + 一键更新。<br>
每个数据源有自己的口径与量纲——**跨源对照**才能看出「同一基准下谁真的强」。

[📊 界面](ui/index.html) · [模型能力排行榜-Top30.md 报告](模型能力排行榜-Top30.md) · [任务场景.md](任务场景.md) · [任务派工速查表.md](任务派工速查表.md) · [公开仓库](https://github.com/paulzh123456/llm-rankings)

> 文件名含 Top30 为历史命名，内容是**全量榜单报告**，不是只含 Top30 切片。

**简体中文**（本页）· [English](README.en.md)

</div>

<br>

## 为谁而做

模型能力排名散在四个数据源里：HF 官方基准与 LMArena（人类偏好）、LLM Stats（跨榜综合 + 单基准实测）、OpenRouter（价格目录 + 第三方评测聚合）、Artificial Analysis（指数与性能）。各家口径不同、量纲不同、覆盖面不同，单看任何一家都会以偏概全。

- **四源聚合 + 同基准交叉验证**：HF × LLM Stats 的 15 组同基准配对给 Spearman ρ，同基准名次一致 → 结果可信；口径不同（偏好/跨榜综合/价格与 Elo）→ 名次差异是口径，不是数据错误。
- **时间窗口是视图，不是删除**：默认 3 个月（表级 `as_of` 过滤），`raw/`/`csv/`/`tables[]` 始终全量；窗口外榜单计数、折叠、附录列名，不静默消失。
- **一键刷新**：界面右上角一个按钮或一条 `uv run refresh_data.py`，按源方真实周期自动跳过未到期分组，单次失败一定重探、连续两次失败才在间隔期跳过。
- **中英双语、口径一致**：两个语言版本同一套数据与术语（按钮/标签的英文写法与 UI 实际 i18n 一致），右上分段控件一键切换。

如果你要跨多个数据源比较模型能力、核对同一基准下谁真的强、或追踪榜单随时间的变化，它就是为你做的；只想要某一家源头的快照，直接用那家的官网即可。

> **取数口径**：`raw/` 与 `csv/` 保存源方**全量**榜单（抓取器默认不限行数）；报告与界面默认每榜展示 Top30，另有「Top10 / Top30 / 全部」选择器看全量。
> **可插拔架构（ADR-001）**：分组清单唯一真源是 `source_registry.py`——新增数据源 = 注册表加一条 + 写一个 fetcher，不改其余脚本。
> **同源不互证**：AA 与 OpenRouter 内嵌的 `openrouter_aa_*` 三指数同源，不构成独立交叉验证。

## 快速开始

**1 · 运行界面。** 克隆仓库，起本地服务：

```powershell
git clone https://github.com/paulzh123456/llm-rankings
cd llm-rankings
uv run ui/serve_ui.py          # 打开 http://127.0.0.1:8765
```

也可双击 `ui/index.html` 直接打开（`file://` 静态模式，数据与图表全可用，只是「一键更新」需要本地服务）。

**2 · 用界面。** 顶栏切时间窗口（1/3/6/12 个月/全部 + 自定义），右上切语言（中文 | EN）；六个 tab：能力排行 / 任务执行 / 派工速查 / 多源对照 / 模型对比 / 数据总览。快捷键 `1`–`6` 切页、`/` 聚焦筛选、`U` 打开更新。

**3 · 刷新数据。**

```powershell
uv run refresh_data.py         # 重拉 5 个取数单元 + 重建全部派生文件
```

幂等重启（停旧 → 文件重定向启动 → 健康检查，可重复运行）：`pwsh -File .\restart_ui.ps1`。

## 怎么拼起来的

```
raw/*.json（9 组源方全量，溯源层，勿手改）
  └→ build_ui_data.py  → ui/data.js（界面数据，含 50 场景全量合成榜 + 多源对照重算）
  └→ build_report.py   → 模型能力排行榜-Top30.md + csv/（334 张表各一份全量 CSV + all-rankings.csv）
  └→ build_routing.py  → 任务派工速查表.md
  └→ build_task_matrix.py → 任务场景.md
  └→ build_index.py    → index/llm-rankings.db（SQLite 派生索引，只读，删了即回滚）
```

`uv run ui/serve_ui.py` 本地回环服务（默认 8765）：静态托管 + 一键更新 API（只绑 127.0.0.1、校验 Host/Origin、只跑固定管线命令）。云端用 Docker 以**公开只读**形态发布（见「云端公开只读模式」）。

```
llm-rankings/
├── ui/index.html          # 单文件界面（零外部依赖，离线可用）
├── source_registry.py     # ★数据源注册表（分组清单唯一真源）
├── fetchers/              # 各组取数脚本（PEP 723，可单独 uv run）
├── refresh_data.py        # 一键更新管线（取数单元并发）
├── build_*.py             # 报告/派工/任务场景/界面数据/SQLite 索引
├── task_defs.py / task_routes.py   # ★任务场景(50) 与 派工(40) 单一真源
├── en_labels.py           # ★EN 字段单一真源（含「非空且无 CJK」断言）
├── raw/                   # 溯源层（9 个 JSON，勿手改）
├── csv/                   # 334 个全量 CSV（gitignore，可重建）
└── ui/data/               # --split 云端分片（gitignore，可重建）
```

## 能做什么

### 📊 能力排行

三级下拉：**分组**（9 组）→ **榜单**（334 张，关键词过滤）→ **显示条数**（Top10 / 30 / 全部）。名次条形图 + 完整表，指标/日期/来源/口径说明随表展开；⚠️ 陈旧榜（>180 天）、榜首 CI 重叠、越低越好、自报未审计等标记；导出 CSV、复制直链。

### 🎯 任务执行

**50 个任务场景**（可搜索）→ 合成榜：每榜**全量行**参与、≥2 榜才入选、平均名次排序；默认展示 Top30（可切 Top10/全部），逐榜证据可点跳。单榜突出但没达门槛的模型单独列出不参与排名。

### 🧭 派工速查

**40 个派工场景** → 首选 / 第 2 / 第 3 + 数据日期 + 信号性质（客观/偏好/混合）+ 备注；按信号性质筛选、关键词搜索、导出 CSV。

### 🔀 多源对照

四源**覆盖度**（HF 2,017 / LLM Stats 403 / OpenRouter 375 / AA 485 个模型；≥2 源 **306**、三源 117、四源 39）+ **HF × LLM Stats 同基准 15 组配对** Spearman ρ + 逐模型名次对照（Δ名次）+ 跨源并列属性表（价格、AA 指数、上下文、各源原始名）。OR / AA 只并列展示不算 ρ。

### 🔍 模型对比

输入模型名（**3,478 个原始名 → 2,670 个归一身份**，模糊 + 跨源归一匹配）→ 不同榜数、前 3/前 10 次数、平均名次、逐榜表现；支持 **4–6 个模型同屏对比**（指标为行、模型为列，首行冻结、垂直滚动）。**模型对比含「综合能力榜」列（221 类综合能力榜 · 8 维：文本 / 推理 / 编码 / 数学 / Agent / 视觉理解 / 文档理解 / 指令遵循；全量榜口径、与免费池管线同口径，不随窗口变化）**。跨线只读参考：`ops\llm-infra\config\daily-free-models.json` 的 `ranking` 节（只读不改）。

### ℹ️ 数据总览

数据规模、9 组分布、各能力维度冠军速览、数据源清单（含署名）、口径与可比性、更新记录。点任意模型名 → 该模型画像。

## 四个数据源

| 组 | 来源 | 榜表 | 条目 |
|---|---|---:|---:|
| 0. HF 官方基准 | Hugging Face | 60 | 1,487 |
| 1. 文本对话与知识推理 | LMArena (HF) | 98 | 27,466 |
| 2. 多模态理解与生成 | LMArena (HF) | 47 | 4,102 |
| 3. 代码与软件工程 | HF | 10 | 557 |
| 4. 语音识别与合成 | HF（快照） | 3 | 90 |
| 5. 嵌入检索与专项 | HF | 5 | 879 |
| 6. LLM Stats | LLM Stats | 70 | 3,810 |
| 7. OpenRouter | OpenRouter | 32 | 1,868 |
| 8. Artificial Analysis（免费档） | AA | 9 | 1,997 |
| **合计** | **四源 9 组** | **334** | **42,256** |

凭据从环境变量 / `AI-settings/secrets/secrets.env` 解析（**本项目不保存明文**，输出只出现「来源 + 长度」）；多槽位 key **仅 429 配额回退**，401/403/5xx 不回退不掩盖。AA 数据按官方条款在「数据总览」页署名。

## 命令参考

| 命令 | 用途 |
|---|---|
| `uv run ui/serve_ui.py [--open] [--port N]` | 本地服务（默认 8765） |
| `uv run refresh_data.py [--all] [--groups X] [--no-fetch] [--window-months N]` | 一键更新（5 单元 / 全部 / 单组 / 仅重建 / 指定窗口） |
| `uv run build_ui_data.py [--split]` | 界面数据（full / 云端分片） |
| `uv run build_report.py [--check] [--window-months N]` | 报告 + CSV（`--check` 只校验） |
| `uv run build_routing.py` / `build_task_matrix.py` | 派工速查 / 任务场景合成榜 |
| `uv run task_defs.py --verify` | 任务场景三方一致性校验（md ↔ data.json ↔ 重算） |
| `uv run build_index.py [--check] [--stats]` | SQLite 派生索引与对账 |
| `uv run selfcheck.py` | 自检 10 项（schema/行数/身份/任务场景/产物结构），须 10/10 |
| `uv run fetchers/fetch_llmstats.py` | 重拉 LLM Stats（`--transport mcp` / `--resume` / `--dry-run`） |
| `uv run fetchers/fetch_openrouter.py` / `fetch_artificialanalysis.py` | 重拉 OpenRouter / AA 免费档 |

## 环境变量

| 变量 | 作用 |
|---|---|
| `LLM_RANK_FORCE_FETCH=1` | 绕过最小重取间隔，强制重拉 |
| `LLM_RANK_L3=0` | 关闭「连续两次失败才跳过」的稳定失败门槛 |
| `LLM_RANK_L3_MIN_FAILURES=N` | 调该门槛（默认 2） |
| `PUBLIC_READONLY=1` | 云端公开只读（写端点 404、静态白名单、ping 精简） |
| `PUBLIC_HOSTS=h1,h2` | 追加 Host 白名单（Funnel 转发自身域名用） |

## 时间窗口（有效数据基础）

默认 **3 个月**，按**表级 `as_of`** 过滤；无日期表窗口内剔除并计数，切「全部」找回。窗口是**派生视图**——`raw/`、`csv/`、`tables[]` 始终全量，窗口外榜单逐张列在报告附录 C。当前 3 个月窗口：**有效基础 299 张 / 窗口外 35 张**（2026-11-30 刷新）。

## 常见问题

- **榜单之间能比吗？** 不能。Arena Score、WER、pass@1、Elo、MTEB mean、TrueSkill、AA 指数是不同量纲；能比的是**同一基准的两个源**（HF × LLM Stats 配对 ρ）。
- **「Top30」是什么？** 报告与界面默认每榜展示前 30 名；界面可切 Top10 / 全部看全量，`raw/`/`csv/` 始终是全量。
- **某组显示「skipped: unchanged within min_interval」？** 预期行为：未到该组最小重取间隔。`--force` 或 `LLM_RANK_FORCE_FETCH=1` 强制重取。
- **云端为什么不能更新数据？** 公开只读模式写入口 fail-closed：`POST /api/update` 返回 404、「一键更新」按钮不显示；数据更新 = 本地生成 → 发布新镜像。
- **LLM Stats / AA 能自动更新吗？** 能，走 API key（免费档）；语音组是快照（官方无静态数据文件）。

## 已知局限

- **跨源匹配是启发式的**：五段式身份归一（base/日期/参数量/推理档/打包形态），同名不同版本可能误配；多源对照页给各源原始名供人工核对。
- **LLM Stats**：403 个模型、覆盖窄；单基准分全为自报口径未独立审计；综合榜是 TrueSkill 聚合，不能与单基准比数值。
- **AA 免费档**：485 个模型非完整目录；指数上游稀疏覆盖（`aa_intelligence` 仅 158/485 非空）；coding/agentic 指数官方已停发恒 null；与 `openrouter_aa_*` 同源不互证。
- **部分 HF 榜已停更**（BigCodeBench 2025-04、Big Code Models 2024-11、OpenVLM 2025-04 等）。

## 云端公开只读模式

`PUBLIC_READONLY=1` + `PUBLIC_HOSTS`：写端点一律 404、静态文件正向白名单（`index.html`/`data.js`/`data.json`/`preview/*.png`/`data/rows/*.js`）、ping 精简、`nosniff` + `no-referrer`。两变量都不设时与本地逐项一致（回归红线）。compose 不挂 bind mount、不透传 key env；`.dockerignore` 排除 `.env`/`secrets.env`/`*.key`/`archive/`/`csv/`。

## 仓库与版本

公开仓库 https://github.com/paulzh123456/llm-rankings（`main`）。入库：源码、README、`raw/` 溯源层、三份 Markdown 交付物、`ui/index.html`/`serve_ui.py`/`preview/`；不入库（可再生成）：`csv/`、`ui/data.js`/`data.json`/`data/`、`index/`、`archive/`。

```powershell
git log --oneline --decorate    # 历史
git reset --hard <tag>          # 回到冻结基线
```
