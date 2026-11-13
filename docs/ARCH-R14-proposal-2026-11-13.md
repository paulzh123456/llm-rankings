# R14 架构方案（细化定稿 v2）：增量取数 / 存储选型 / 新源接入框架 / 窗口档位

- 状态：**细化定稿 v2，待用户批准后才实施**（本轮只改方案文档，零代码 / 零生成物改动）
- 作者：Architect（2026-11-13）；v1 = `51f15af`。v2 并入 Backend 三项探测与 Chief 的 AA 配额独立复核，按 Chief/Backend 授权修正两处被实测推翻的结论，供用户批复 Chief 决策稿 D1–D4。
- 探测脚本：`archive/probe-window-freq-2026-11-13.py`、`archive/probe-storage-baseline-2026-11-13.py`、`archive/probe-incremental-headers-2026-11-13.py`、`archive/probe-aa-api-2026-11-13.py`、`archive/probe-aa-free-2026-11-13.py`（Architect）；`archive/probe-data-cadence-2026-11-13.py`、`archive/probe-data-size-2026-11-13.py`、原始输出 `archive/probe-cadence-r19.txt`（Backend）
- 外部依据：[AA Data API 文档](https://artificialanalysis.ai/data-api/docs)、[AA v2 OpenAPI spec](https://artificialanalysis.ai/api/v2/openapi)

## 0. 结论先行

1. **比「增量逐步下载」更有效的是「条件请求 + 表级内容去重 + 按源调度」+「取数单元并发」，即 B+D**：实测这些上游几乎都没有行级增量 API（整体快照型），逐行增量无从谈起；真正省的是「没变就不传、不写、不重建」，外加把串行等待并发掉。推荐 **B+D**，并与第 4 条窗口语义联动（as_of 从「抓取日」改为「内容真正变化日」）。
2. **SQLite 推荐做「派生索引层」，不替换 raw/ 溯源层**：实测 SQLite 并不让构建更快（全量 JSON 解析 437ms vs 建库 753ms），但把「按模型查询 / 增量状态 / 去重 / 运行历史」从 437ms 全表扫描降到 7.3ms 索引查询，且零重型依赖（stdlib sqlite3）。raw/*.json 保持唯一真源，`index/*.db` 可一键重建、删掉即回滚。
3. **新源接入目标压缩为「1 个 fetcher 文件 + registry 1 行」**：把已验证的公共能力（KeyRing 多 key 回退、条件请求、表级 diff、raw 输出、DLP 断言）抽成 `source_kit.py`，AA 这类源只写字段映射。AA 免费端点实测可用（4 页 × 200 模型）。**v2 修正**：Chief 实测三把 AA key 配额**相互独立**（各 100 次/24h、`remaining` 96/98/98 互不影响），回退可扩容到 300 次/24h；v1「按 user/org scope 共享、回退未必扩容」被实测推翻，改按独立配额设计（§3.1）。官方 coding/agentic 指数恒 null 不变。
4. **窗口档位确实需要改，但 v1 低估了改动面**：实测 1/3/6/12 月四档存活表数 308/308/308/310，几乎无差异；日级档位 `1天/3天/7天/30天/12月/全部` = 155/168/301/308/310/318，差异明显。**但现行窗口是「整数月」制式，横跨 ≥6 处契约**（§4.3），改日级是**单位契约变更**，不是 v1 写的「只换 `WINDOW_OPTIONS` 取值集合」；S3 工作量据此上修。同时必须修 as_of 语义，否则每次刷新把 85 张表重置成「今天」，档位差异只是假象。
5. **v2 新增两项护栏**：① 并发只作用于取数单元，REBUILD 阶段保持串行（§1.5）；② 17 条 `failed_sources` 经 Backend 复核**无一条 429/额度**、稳定不自愈，不做重试、按 `min_interval` 到期重探（§1.3 L3）。

## 1. 增量取数（用户第 1 条）

### 1.1 现状与实测基线

- `refresh_data.py` 每次按取数单元**串行**全量重抓（v2 核：`:155` 为裸 `for key in groups`，无线程/进程池）；R13 全量实测 **343s / 6 源全 ok / 39,621 行 / raw 16.16 MiB**。
- 上游条件请求能力（2026-11-13 实测，`If-None-Match: W/"probe"`）：

| 端点 | ETag | Last-Modified | Cache-Control | 可用增量手段 |
|---|---|---|---|---|
| HF `/api/datasets/<id>/leaderboard` | ✅ `W/"4c6e-…"` | — | — | `If-None-Match` → 304 直接跳过 |
| HF `/api/datasets/<id>` | ✅ `W/"58a8-…"` | — | — | 同上 |
| HF datasets-server `/parquet` | ❌ | ❌ | `max-age=120` | 内容哈希（sha256 of body） |
| OpenRouter `/api/v1/models` | ❌ | ❌ | `max-age=120, stale-while-revalidate=3600` | 内容哈希 + 120s 内不重复请求 |
| AA `/api/v2/language/models/free` | ❌ | ❌ | 配额头 `X-RateLimit-*` | 分页 + 三 key 独立配额调度（§3.1） |
| LLM Stats REST | — | — | — | 已有 `--resume`（当日表级复用）与游标分页；Backend 确认日更 |
| AA 网页（非 API） | ✅ 页面 ETag | — | `max-age=0, must-revalidate` | 不采用（爬 HTML 无契约） |

- 体积/行数分布（Backend `probe-cadence-r19.txt` §1，单快照 318 表 / 39,621 行 / 16.16 MiB）：`arena-text 98/26,999/10.96MB`、`arena-media 47/4,008/1.66MB`、`llm-stats 70/3,782/1.61MB`、`openrouter 32/2,031/0.83MB`、`official 53/1,291/0.51MB`、`misc 5/864/0.26MB`、`code 10/556/0.27MB`、`audio 3/90/0.06MB`。**§2 的存储结论不受此分布影响**（总量小、单表粒度已足够）。
- **关键事实**：53 张 official 榜、32 张 openrouter 榜的 `as_of` 目前都写成「抓取日」（实测 today=0 天有 85 张表），这是窗口失效的根因，也说明「全量重抓」会把旧内容伪装成新数据。

### 1.2 三方案对比

| 维度 | A 现状全量重抓 | **B+D 条件请求+表级diff+按源调度+并发（推荐）** | C 快照式历史版本 |
|---|---|---|---|
| 网络/额度 | 每次全量（LLM Stats 71 次请求、AA 4 次、HF 58+） | 未变端点 304/哈希命中 → 0 传输；按源真实周期调度 | 与 A 相同或更多 |
| 耗时 | 343s 实测（串行） | 未变时接近 0；取数并发后全抓也显著低于 343s（**降幅待实测，不预估**） | 343s + 快照写入 |
| as_of 语义 | 抓取日（失真） | **表级内容变化日**（修正） | 可回放任意历史时点 |
| 对 data.js 管线 | 无影响 | **无影响**（raw/ 结构与输出完全不变） | 需引入版本选择参数 |
| 改动面 | 0 | 中：新增 `source_kit.py` 状态机 + `index/fetch_state` + 各 fetcher 3 钩子 + `refresh_data` 取数并发 | 大：raw 版本目录、GC、回放、报告口径 |
| 历史追溯 | 仅最新 | runs 表记 diff（轻量） | 完整快照（16MiB × N，膨胀快） |
| 风险 | 额度/时间随源数量线性增长 | ETag 实现差异、哈希必须覆盖完整 body、失败必须保留旧快照、并发下共享状态 | 存储膨胀、清理策略、误用旧版本 |
| 回滚 | — | 删 `index/` + `--jobs 1` 即回现状 | 需迁移 |

**推荐 B+D，并把 C 的最小部分并入**：runs 表只记「哪张表、何时、内容哈希、变化行数」，不存整份历史快照；将来确需回放再评估压缩快照。**替代方法说明（供用户批准）**：字面意义的「增量逐步下载」在这些上游不可行——它们返回整体 JSON/parquet 快照，没有 `?since=` 或行级水位线（只有 LLM Stats `/scores` 有游标，那是分页不是增量）；B 用「条件请求 + 内容哈希 + 表级 diff」达成同等或更好的效果，且能修正 as_of。D 是 Chief 发现的正交优化（见 §1.5），不依赖上游支持、风险最低，与 B 一并做。

### 1.3 B 的四级机制（设计）

1. **L0 调度**：`min_interval` 挂在**取数单元（`FetchUnit.key` / `fetch_key`）**上，不是 `SourceSpec.id`——`fetch_units()` 已按单元去重，LMArena 一个 fetcher 出 `arena-text` + `arena-media` 两组，挂分组会重复调度同一脚本（v2 核实 `source_registry.py:384-401`）。值按 Backend 节奏探测（下表，**初判/未验证**：git 内 raw 仅 2 天历史，见 §6 R8）：

| fetch_key | 覆盖 group | min_interval | 主要增量手段 |
|---|---|---|---|
| `official` | official-bench | 1d | ETag 优先 |
| `llmstats` | llm-stats | 1d | `--resume` + 内容哈希（额度受限） |
| `openrouter` | openrouter | 1d | 内容哈希 + `max-age=120` |
| `lmarena` | arena-text + arena-media | 3d（保守取两组下界） | HF leaderboard ETag / datasets-server 哈希 |
| `misc` | misc-bench | 7d | 直接按 `min_interval` 跳过 |
| `code` | code-bench | 30d | 直接按 `min_interval` 跳过 |
| `audio` | audio-bench | **不调度** | `fetcher=None` 快照组，无自动脚本 |
| `artificialanalysis`（新） | AA 免费档 | 1d | 4 请求/轮，独立配额头驱动 |

未到期跳过，`--force` 强制全抓。
2. **L1 条件**：`If-None-Match` / `If-Modified-Since`；无 ETag 的源用 body sha256；命中未变 → 不写 raw、不触发重建，`runs` 记 `unchanged`。
3. **L2 表级 diff**：变化响应按 `category_id` 与上一版逐表比内容哈希；**只对变化的表更新 `as_of`**，未变表保留原 as_of 与 rows 原样，合并写回 `raw/<group>.json`。失败降级沿用现状（warn + 保留旧快照）。
4. **L3 稳定失败缓存（v2 新增，采 Backend 复核）**：17 条 `failed_sources` 逐条归因为「空榜 7 / 源方本就不是排行榜 5 / 需登录 2 / 404 1 / 门槛不足 1 / 历史遗留 1」，**无一条 429/额度**，稳定复现、不会自愈。因此 fetch 层**不对它们重试**，把「失败原因 + 首次/最近失败时间」写入状态，仅在 `min_interval` 到期后重探一次；直接从 343s 基线里去掉这部分无效请求。重探仍失败则保留旧快照并刷新失败时间。

**状态存储**：`index/fetch_state.sqlite`（派生、gitignore、可由 raw 重建）：`fetch_state(source_id, endpoint, etag, content_hash, last_checked, last_changed, failure_reason, last_failed_at)`、`runs(id, source_id, started_at, status, requests, bytes, changed_tables, error)`。

### 1.4 对第 4 条的联动（重要）

窗口语义目前是「表级 as_of ∈ 最近 N 月」（ADR-002）。B 落地后 as_of 变成「内容真正变化日」，日级档位才有真实含义；**否则换档位只是把「抓取日」重新切一遍**。此项需 ADR-002 增补一节，由 Architect 负责。

### 1.5 附加优化 D：取数单元并发（v2 新增，Chief 发现）

- **现状**：`refresh_data.py:155-167` 串行 `for key in groups: run_script(...)`，343s 主要是 200+ 次请求排队等待。
- **方案**：把取数阶段改成有限并发（`--jobs N`，默认建议 4，保留 `--jobs 1` 作回滚），并发粒度 = `FetchUnit`。各单元写**不同的 `raw/<group>.json`**（LMArena 一个单元内部出两组，不与其它单元交叠），无写冲突；`fetch_llmstats` / `fetch_openrouter` 对 `secrets.env` 只读，无竞态。
- **边界（护栏，必须守）**：
  1. **REBUILD 阶段保持串行**——`build_report` / `build_routing` / `build_task_matrix` / `build_ui_data` 共用同一 `--stamp` 且都读全量 raw，并发会引入 stamp 漂移与产物依赖不确定；这一段耗时占比小，不值得冒险。
  2. 并发只减少「等待」，不改变任何 fetcher 的取数语义与 raw schema；`--force` / L0 跳过的单元不占并发槽。
  3. 失败隔离：单单元失败仍 warn + 保留旧快照，不 abort 其它单元；`fetched_any` 汇总后才决定是否推进 stamp。
- **验收**：`--jobs 4` 与 `--jobs 1` 两次全抓，raw 表数/行数/`data.js` 哈希完全一致（幂等）；实测记录耗时对比；`--no-fetch` 重建不受影响。
- **待验证**：各 fetcher 是否使用共享临时文件 / 共享缓存目录（如 HF `datasets` 缓存、uv 缓存锁）；并发首次运行的锁竞争。实现前由 Backend 逐个核，未核实前 `--jobs` 默认保守值。

## 2. 存储选型（用户第 2 条）

### 2.1 实测基线（只读，不落库）

| 项 | 实测 |
|---|---|
| raw/*.json | 8 文件 / **16.16 MiB** / 318 表 / 39,621 行 |
| 全量 JSON 解析（8 文件） | **437 ms** |
| SQLite 落盘（建表 + 插 39,621 行 + 2 索引） | **753 ms** / 文件 **11.71 MiB** |
| 按模型名 LIKE 查询 | **7.3 ms**（JSON 方案需全表扫描 437 ms 起） |
| 单表取行数 / 全库不同模型名 | 421 / **3,018** |

### 2.2 五维对比

| 维度 | 当前 JSON | SQLite（派生索引层） | 判定 |
|---|---|---|---|
| 体积 | 16.16 MiB 真源 | 11.71 MiB **额外副本**（gitignore） | JSON 胜（不增存储） |
| 查询速度 | 全表扫描 ≥437ms | 索引 7.3ms | **SQLite 胜**（模型级/跨源去重/增量 diff 刚需） |
| 构建速度 | 437ms 直读 | 首次导入 753ms，之后 build_* 仍直读 raw | 平手（关键：不让 build 走 DB） |
| 历史追溯 | 仅最新快照 | `runs` / `table_versions` / `fetch_state` 结构化 | **SQLite 胜** |
| 维护成本 | 零依赖、git 可 diff | schema 版本、重建命令、幂等校验、`index/` 清理 | JSON 胜 |

### 2.3 推荐：混合分层（最小且可回滚）

- **raw/*.json 继续是唯一真源**（溯源层、git 跟踪、所有 build_* 仍按 `raw.glob("*.json")` 读取）——不破坏既有生成模式与 Docker 部署。
- 新增 `index/llm-rankings.db`（派生、gitignore、一条 `uv run build_index.py` 从 raw 全量重建），只承载：
  - `sources(id, vendor, base_url, min_interval, key_slots_json)`
  - `tables(id, source_id, name, metric, as_of, content_hash, last_changed_at)`
  - `rows(id, table_id, rank, model, score, extra_json)`
  - `models(norm_key, display_name, vendor_id, first_seen, last_seen)` ← 新源去重 / 跨源匹配用
  - `runs(id, source_id, started_at, status, requests, bytes, changed_tables, error)`
  - `fetch_state(source_id, endpoint, etag, content_hash, last_checked, last_changed, failure_reason, last_failed_at)`
- 用途边界：增量状态、按模型查询、新源去重、运行历史、AA 接入；**不**作为 data.js/csv/md 的输入（避免双层真源）。
- 回滚：删 `index/` 即完全回到现状；raw 不受影响。
- 若用户偏好零新增存储，降级方案：`raw/_fetch_state.json`（单文件状态），但去重/查询仍需全表扫描，前瞻性弱。

## 3. 新源接入框架（用户第 3 条）

### 3.1 AA 实测（凭据只入内存，未打印值）

- `secrets.env` 中 `ArtificialAnalysis_API_KEY` / `ArtificialAnalysis_API_KEY1` / `ArtificialAnalysis_API_KEY2` **三槽位均存在**（各 35 字符，仅报长度）；路径与规则符合要求。（**v2 修正笔误**：v1 此处误写为 `OPENROUTER_API_KEY1/_KEY2`，串到了 OpenRouter；以 `archive/probe-aa-api-2026-11-13.py:16-18` 为准。）
- `GET /api/v2/language/models` → **三槽全 403**「requires a Pro subscription」（非额度问题，回退无用；**401/403 记 fatal 不盲切**）。
- `GET /api/v2/language/models/free?page=1` → **HTTP 200**，`tier=free`、`intelligence_index_version=5`、分页 `200 × 4 页`、`X-RateLimit-Limit=100`、`X-RateLimit-Remaining=98`；字段含 `id/name/slug/model_creator/release_date/evaluations(9 个指数)/pricing(4 项)/performance/performance_v3`。
- **配额（v2 修正，采 Chief 独立实测）**：三把 key 值互不相同（distinct=3），各自报 `limit=100`、`remaining` 分别 **96 / 98 / 98**，互不影响 → **三 key 配额相互独立，回退可扩容到 300 次/24h**。v1 依据官方文档写的「按 user/org scope 共享、同 scope 所有 key 共享 100 次/24h、回退未必能扩容」在本项目这三把 key 上**不成立**，改按独立配额设计：主 key 429 `quota_exceeded` → 切 KEY1 → 切 KEY2。日更 4 请求/轮，容量充裕。
  - **仍标未验证**：本轮是「各 key 打 1 次看响应头」的快照实测，**未把某 key 打到 0 验证真实回退链路**；官方「按 user/org scope」措辞与实测相左，可能是文档滞后或三 key 分属不同 scope。S4 验收需补「主 key 耗尽 → 回退成功」的端到端验证（用 `--dry-run` 或受控配额，不烧满 100 次），以及三 key 是否同一账号的确认。结论以实测为准，但不把单次快照说成铁证。
- 官方[文档](https://artificialanalysis.ai/data-api/docs)明确：`artificial_analysis_coding_index` / `agentic_index` **恒为 null**（AA 已停发），六个 Capability Indexes 有值。
- 与项目现有 `openrouter_aa_*` 三指数是 **OpenRouter 目录聚合的另一套数据**，口径不同：新源必须按 `source_id + AA slug/id` 去重，不能按模型名硬合、不能复用 AA 指数表名。
- 许可：AA 要求展示时署名（visible byline/footer link），需进 UI 与报告；**署名位置待用户答**（Chief 决策稿 D3：页脚 or 数据总览页）。Free 档 100 次/24h × 3 key，4 页全量 = 4 次/轮，日更完全够。

### 3.2 「加一个文件就跑通全链路」的必填契约

现状加源需要「fetcher + registry 一行 + extra_keep + EN 标签 + 断言」，且 KeyRing 内嵌在 `fetch_llmstats.py` 无法复用。目标形态：

| # | 契约 | 内容 | 现状缺口 |
|---|---|---|---|
| 1 | 身份/归属 | `SourceSpec` 一条：id、vendor、标题、short、report_note、分组、in_default_refresh、ui_allowed、extra_keep；`min_interval` 挂 `FetchUnit`（§1.3 L0） | registry 已具备，需给 `FetchUnit` 加 `min_interval` |
| 2 | 凭据轮换 | `key_slots` 有序名列表 + 解析顺序（env→secrets.env）+ 回退触发（**仅 429 quota_exceeded；401/403 记 fatal 不盲切**）+ 取证元数据（槽位/来源/请求数，**无值**） | **需把 KeyRing 抽到 `source_kit.py`**；AA 独立配额已实测，回退按「主→KEY1→KEY2」扩容 |
| 3 | 取数与增量 | endpoints、分页（page/cursor）、条件请求（etag/hash）、节流/重试/超时、`--dry-run`、`--force`、失败保留旧快照、稳定失败缓存（L3） | 各 fetcher 各写一套 |
| 4 | 字段映射 | JSON path → Table schema（category_id/name/source_url/metric/as_of/rows{rank,model,score,extra}）；**rank 来源必须声明**（源方 rank / 声明过的排序键 / 位次）与并列处理（source_rank） | 已有约定散在文档 |
| 5 | 归一化与去重 | 复用 `model_norm.py` 规则；去重键 = `source_id + 上游稳定 id`（AA 的 `id`/`slug`）；跨源匹配只在 `models()` 层启发式 | 现有 `_norm_model` 分散 3 处 |
| 6 | 输出与校验 | `raw/<id>.json` 固定 schema、`failed_sources`（带稳定失败原因分类）、构建期 REQUIRED_KEYS / DLP / EN / 幂等断言、`--verify-catalog` | 已有，需统一入口 |
| 7 | 注册与呈现 | registry 一行 + EN 标签 + 报告动态标题 + UI 分组自动出现 + 多源对照覆盖度自动纳入 | 大部分已由 registry 驱动 |

**落地形态**：`source_kit.py`（公共：KeyRing / 条件 HTTP / fetch_state / emit_raw / 断言）+ `fetchers/fetch_<id>.py`（只写映射与端点）+ `source_registry.py` 增加 1 条 `SourceSpec`。严格「只加一个文件」需让 fetcher 自带 `SPEC` 并被 registry 自动发现——这会改动 registry 发现机制，作为可选增强提交用户选择，不默认做。

**AA 接入草案（免费档）**：4 页目录 → 1 张价格目录表 + 1 张 Intelligence Index 榜 + 6 张 Capability Index 榜 + 1 张速度/延迟榜（约 9–10 表）；coding/agentic 恒 null 不出榜；`as_of` 用 `release_date`/响应日期需明示口径（源方无逐榜日期，与 OpenRouter 同样按抓取日并标注）；4 请求/轮，配额头驱动调度。

## 4. 时间窗口档位（用户第 4 条）

### 4.1 实测分布（2026-11-13，318 表全部有日期）

| 距今天数 | 表数 | 累计 |
|---:|---:|---:|
| 0 | 85 | 85 |
| 1 | 70 | 155 |
| 2 | 7 | 162 |
| 3 | 6 | 168 |
| 4 | 128 | 296 |
| 6–7 | 5 | 301 |
| 10 | 4 | 305 |
| 15–25 | 3 | 308 |
| 308 | 2 | 310 |
| 576–732 | 8 | 318 |

- 分位数：p50=2d、p90=4d、p95=10d、p99=647d；分布是「近 10 天 305 张 + 停更 10 张」的双峰。
- **现有档位失效实证**（Backend 二次独立复核一致）：1/3/6/12 月 → **308/308/308/310** 表、**39,048/39,048/39,048/39,116** 行；「全部」318。四档几乎不产生差异，用户观察属实。
- 按源：official(53)/openrouter(32)/llm-stats(70)/arena-text(98) 全部 ≤7 天；arena-media 有 6 张 181–732 天、code-bench 4 张 >365 天、misc 1 张 25 天、audio 3 张 7–10 天。

### 4.2 推荐档位（Backend 频率探测已确认，v2 定稿）

`1天 / 3天 / 7天 / 30天 / 12个月 / 全部` → 存活 **155 / 168 / 301 / 308 / 310 / 318**，前三档差异明显，长档保留停更榜可查。

> 口径说明：`155/168/301/308/310/318` 是 `probe-window-freq` 的**天数口径**；`1/3/6/12 月 = 308/308/308/310` 是 `build_report`/`build_ui_data` 的**月口径**。两者锚点不同但相互印证（1 个月 ≈ 30 天 ≈ 308 张，12 个月 ≈ 365 天 = 310 张，全部 318）。改成「天」单位后，天口径直接成为唯一实现口径，无需再换算。

### 4.3 单位契约面（v2 新增，v1 关键低估）

v1 §4.2 写「档位语义在 `source_registry.WINDOW_OPTIONS` 一处声明，UI/CLI/深链/报告共用，只换取值集合」——**该判断错误**，实测（2026-11-13 逐个文件核）现行窗口是「**整数月**」制式，改日级是**单位契约变更**，至少涉及以下 6 类消费点，缺一处就出现口径分裂：

| # | 位置 | 现状（月） | 需改为 |
|---|---|---|---|
| 1 | `source_registry.py:484-487` | `WINDOW_DEFAULT_MONTHS=3` / `WINDOW_OPTIONS=[1,3,6,12,"all"]` / `WINDOW_MIN_MONTHS=1` / `WINDOW_MAX_MONTHS=36` | 统一「天」：`DEFAULT_DAYS` / `OPTIONS=[1,3,7,30,365,"all"]` / `MIN_DAYS=1` / `MAX_DAYS` |
| 2 | `source_registry.py` `parse_window_spec` / `months_ago` / `in_window` / `window_meta` | `int` 月解析、日历月减法、`min_months/max_months/default_months` 字段 | 天解析 + `days_ago`（或统一 cutoff 计算）、`meta.window` 字段改名/兼容 |
| 3 | 3 个 CLI：`build_report.py --window-months`、`refresh_data.py --window-months`、`build_task_matrix.py` | 整数月参数、`int(ws)`、报告文案「最近 N 个月」 | `--window-days`（旧 `--window-months` 保留为兼容别名，按 N×30 换算或明确弃用告警）、文案改「最近 N 天」 |
| 4 | `ui/index.html` `computeWindow` / `winLimits` / `setWin` / `winFromHash` / `readSavedWin` | `d.setMonth(d.getMonth()-months)`、限 1–36、`parseInt` 深链、`localStorage["hfui.win"]` | `setDate` 天减法、新限幅、深链带单位 |
| 5 | `ui/index.html` i18n + 自定义输入 + 深链 | `win.months="{n} 个月"` / `win.monthOne` / `winCustom min=1 max=36` /「自定义月数（1–36）」/ `#win=3` | 天/月双单位文案、输入限幅、旧 `win=3`（月）向后兼容 |
| 6 | CSV 导出名 + `window_meta.note` | `-win3m`、note 里「默认 3 个月」「as_of 目录抓取日」 | 带单位后缀、note 同步口径（含 as_of 语义改为内容变化日） |

**深链/本地存储兼容（必须显式约定）**：新值带单位（`win=3d` / `win=12m` / `win=all`），过渡期旧无单位数值 `win=3` **按「月」解释**（映射 3→90 天或保留旧月语义），并与新值并存；`localStorage["hfui.win"]` 同理做旧值迁移，避免老用户一打开就落到错误窗口。这条是 S3 最容易漏的回归面。

### 4.4 配套硬约束

1. **必须同时做 §1.3 的 as_of 修正**（内容变化日），否则每次刷新把 85 张表重置成 0 天，档位差异随刷新漂移。
2. 窗口单位、取值集合、解析、标签在 `source_registry` 一处**定义**，但 §4.3 的 6 类消费点必须逐一改并同批复测，ADR-002 需增补「月→天单位变更 + as_of 语义」一节，由 Architect 负责。
3. 「无日期表」仍按 ADR-002 保守剔除并计数；窗口是派生视图，raw/csv 不动。
4. **S3 验收**：6 档实测存活表数 = 155/168/301/308/310/318；`win=1d` vs `win=3` (旧月) 结果不同且各自正确；报告/派工表/任务矩阵/UI/CSV 五处窗口口径一致；旧深链与旧 localStorage 值不产生错误窗口。

## 5. 工作量估算（供用户拍板，v2 上修）

| 切片 | 内容 | owner | v1 | **v2** |
|---|---|---|---|---|
| S1 公共层 | `source_kit.py`（KeyRing/条件HTTP/状态/emit/断言）+ `index/` 派生 SQLite 与一键重建 | Backend | 1.0 | 1.0 |
| S2 增量改造 | 5 个 fetcher 接入 L0/L1/L2/L3，保留 `--force`；raw 输出不变；幂等与断言回归 | Backend | 1.0 | 1.25（+L3 稳定失败缓存） |
| S2b 并发 D | `refresh_data` 取数单元 `--jobs`，REBUILD 串行、失败隔离、幂等对比 | Backend | — | **0.5**（Chief 新增） |
| S3 窗口档位 | §4.3 六类契约点月→天改造 + 深链/localStorage 兼容 + i18n + ADR-002 增补 | Frontend + Architect | 0.5 | **1.0**（单位契约面） |
| S4 新源 AA | `fetch_artificialanalysis.py`（免费端点 9–10 表）+ registry 1 行 + EN 标签 + 署名 + 独立配额回退端到端验证 | Backend | 0.5 | 0.5 |
| S5 验收 | 增量命中率、as_of 修正、档位差异、并发幂等、AA 去重与配额、机密扫描、双通道 UI | QA | 1.0 | 1.0 |
| **合计** | | | 约 4 人日 | **约 5.25 人日** |

> 与 Chief 决策稿 4.5 人日的差额 = S3 窗口单位契约（+0.5）+ L3 稳定失败缓存（+0.25）。这是 v2 核出 v1 低估后的如实上修，不是范围蔓延；若用户想压缩，可把 S2b 并发 D 与 S2 合并（同一人连续做，省 ~0.25）。

**建议批准顺序**：S1→S2(+S2b)→S3（三者联动解决用户 1/2/4 条）→ S4（验证第 3 条框架是否真「快」）→ S5。若用户只想先看到效果，可先单独批准 S3（窗口档位立即有差异），但需接受「抓取日」语义未修 + 单位契约未全改的半成品局限。

## 6. 待确认 / 风险

| # | 项 | 状态 |
|---|---|---|
| R1 | Backend 三项探测（各源真实更新周期、体积分布、17 个 failed_sources 原因） | **已完成**（`archive/probe-cadence-r19.txt`）；`min_interval` 已落 §1.3 表，失败分类已落 L3 |
| R2 | AA 三把 key 是否共享 100 次/24h 配额 | **v2 修正**：Chief 实测**相互独立**（各 limit=100、remaining 96/98/98），回退可扩容到 300 次/24h，按独立配额设计；官方文档「user/org 共享」说法在本项目不适用。**残留待验证**：未打满 100 次验证真实回退链路，S4 端到端补 |
| R3 | AA `403 Pro` 端点：若用户后续升 Pro，字段映射需扩展（coding/agentic 仍恒 null） | 免费档方案不受影响；**D3 待用户答有无 Pro** |
| R4 | ETag 304 行为需逐源实测（本轮只验证了头存在与 `If-None-Match` 返回 200） | 待 S2 实现时逐源验证 |
| R5 | SQLite 派生层引入后 `--no-fetch` 幂等需把 `index/` 排除出产物断言 | 设计已隔离，实现时验证 |
| R6 | AA 许可要求署名；Free 档数据再分发条款 | **D3 待用户答署名位置**（页脚 or 数据总览页） |
| R7 | 所有架构改动**先提交方案给用户批准后再实施**（组记忆） | 本文档即为此产出；未批准前零代码改动 |
| R8 | `min_interval` 证据强度：git 内 raw 仅 **2 天历史 / 3–5 次快照**，「日更/周更」是交叉初判非长周期统计 | **标未验证**（Backend/Chief 一致）；建议上线两周后用 `runs.last_changed` 真实跨度复核并调值 |
| R9 | 窗口「月→天」单位契约横跨 ≥6 处消费点，漏改一处即口径分裂 | v2 已列清单（§4.3）；S3 需按表逐项改 + 五处口径复测 |
| R10 | 并发 D 的共享临时文件 / 缓存锁 | **待验证**：实现前由 Backend 逐 fetcher 核，未核实前 `--jobs` 默认保守；REBUILD 强制串行 |

*本文档不含任何 key 值；AA 探测只报槽位存在性、长度与响应头计数。*
