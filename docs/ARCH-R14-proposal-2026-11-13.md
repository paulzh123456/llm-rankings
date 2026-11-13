# R14 架构方案草案：增量取数 / 存储选型 / 新源接入框架 / 窗口档位

- 状态：**草案，待用户批准后才实施**（本轮只出方案与探测，不改任何现有代码或生成物）
- 作者：Architect（2026-11-13）；Backend 并行探测「更新频率 / 体积 / 失败清单」，其数据到位后本草案再细化定稿
- 探测脚本：`archive/probe-window-freq-2026-11-13.py`、`archive/probe-storage-baseline-2026-11-13.py`、`archive/probe-incremental-headers-2026-11-13.py`、`archive/probe-aa-api-2026-11-13.py`、`archive/probe-aa-free-2026-11-13.py`
- 外部依据：[AA Data API 文档](https://artificialanalysis.ai/data-api/docs)、[AA v2 OpenAPI spec](https://artificialanalysis.ai/api/v2/openapi)

## 0. 结论先行

1. **比「增量逐步下载」更有效的是「条件请求 + 表级内容去重 + 按源调度」**：实测这些上游几乎都没有行级增量 API（整体快照型），逐行增量无从谈起；真正省的是「没变就不传、不写、不重建」。推荐 **方案 B**，并把它与第 4 条窗口语义联动（as_of 从「抓取日」改为「内容真正变化日」）。
2. **SQLite 推荐做「派生索引层」，不替换 raw/ 溯源层**：实测 SQLite 并不让构建更快（全量 JSON 解析 437ms vs 建库 753ms），但把「按模型查询 / 增量状态 / 去重 / 运行历史」从 437ms 全表扫描降到 7.3ms 索引查询，且零重型依赖（stdlib sqlite3）。raw/*.json 保持唯一真源，`index/*.db` 可一键重建、删掉即回滚。
3. **新源接入目标压缩为「1 个 fetcher 文件 + registry 1 行」**：把已验证的公共能力（KeyRing 多 key 回退、条件请求、表级 diff、raw 输出、DLP 断言）抽成 `source_kit.py`，AA 这类源只写字段映射。AA 免费端点实测可用（4 页 × 200 模型，100 次/24h），但**三把 key 是否共享配额待验证**、且官方 coding/agentic 指数恒 null，不能照抄 OpenRouter 那套。
4. **窗口档位确实需要改**：实测 1/3/6/12 月四档存活表数 308/308/308/310，几乎无差异；日级档位 `1天/3天/7天/30天/12月/全部` = 155/168/301/308/310/318，差异明显。但必须同时修 as_of 语义，否则每次刷新把 85 张表重置成「今天」，档位差异只是假象。

## 1. 增量取数（用户第 1 条）

### 1.1 现状与实测基线

- `refresh_data.py` 每次按取数单元全量重抓；R13 全量实测 **343s / 6 源全 ok / 39,621 行 / raw 16.16 MiB**。
- 上游条件请求能力（2026-11-13 实测，`If-None-Match: W/"probe"`）：

| 端点 | ETag | Last-Modified | Cache-Control | 可用增量手段 |
|---|---|---|---|---|
| HF `/api/datasets/<id>/leaderboard` | ✅ `W/"4c6e-…"` | — | — | `If-None-Match` → 304 直接跳过 |
| HF `/api/datasets/<id>` | ✅ `W/"58a8-…"` | — | — | 同上 |
| HF datasets-server `/parquet` | ❌ | ❌ | `max-age=120` | 内容哈希（sha256 of body） |
| OpenRouter `/api/v1/models` | ❌ | ❌ | `max-age=120, stale-while-revalidate=3600` | 内容哈希 + 120s 内不重复请求 |
| AA `/api/v2/language/models/free` | 待验证 | 待验证 | 待验证 | 分页 + `X-RateLimit-*` 头调度 |
| LLM Stats REST | 待 Backend 探测 | — | — | 已有 `--resume`（当日表级复用）与游标分页 |
| AA 网页（非 API） | ✅ 页面 ETag | — | `max-age=0, must-revalidate` | 不采用（爬 HTML 无契约） |

- **关键事实**：53 张 official 榜、32 张 openrouter 榜的 `as_of` 目前都写成「抓取日」（实测 today=0 天有 85 张表），这是窗口失效的根因，也说明「全量重抓」会把旧内容伪装成新数据。

### 1.2 三方案对比

| 维度 | A 现状全量重抓 | **B 条件请求+表级diff+按源调度（推荐）** | C 快照式历史版本 |
|---|---|---|---|
| 网络/额度 | 每次全量（LLM Stats 71 次请求、AA 4 次、HF 58+） | 未变端点 304/哈希命中 → 0 传输；按源真实周期调度 | 与 A 相同或更多 |
| 耗时 | 343s 实测 | 未变时接近 0；变化时同 A | 343s + 快照写入 |
| as_of 语义 | 抓取日（失真） | **表级内容变化日**（修正） | 可回放任意历史时点 |
| 对 data.js 管线 | 无影响 | **无影响**（raw/ 结构与输出完全不变） | 需引入版本选择参数 |
| 改动面 | 0 | 中：新增 `source_kit.py` 状态机 + `index/fetch_state` + 各 fetcher 接入 3 个钩子 | 大：raw 版本目录、GC、回放、报告口径 |
| 历史追溯 | 仅最新 | runs 表记 diff（轻量） | 完整快照（16MiB × N，膨胀快） |
| 风险 | 额度/时间随源数量线性增长 | ETag 实现差异、哈希必须覆盖完整 body、失败必须保留旧快照 | 存储膨胀、清理策略、误用旧版本 |
| 回滚 | — | 删 `index/` 即回现状 | 需迁移 |

**推荐 B，并把 C 的最小部分并入**：runs 表只记「哪张表、何时、内容哈希、变化行数」，不存整份历史快照；将来确需回放再评估压缩快照。**替代方法说明（供用户批准）**：字面意义的「增量逐步下载」在这些上游不可行——它们返回整体 JSON/parquet 快照，没有 `?since=` 或行级水位线（只有 LLM Stats `/scores` 有游标，那是分页不是增量）；B 用「条件请求 + 内容哈希 + 表级 diff」达成同等或更好的效果，且能修正 as_of。

### 1.3 B 的三级机制（设计）

1. **L0 调度**：每个 SourceSpec 增加 `min_interval`（由 Backend 的更新频率探测赋值：HF/LMArena 日更、LLM Stats 受额度限、AA 100 次/24h、code/misc 月更、audio 无脚本快照）；未到期跳过，`--force` 强制。
2. **L1 条件**：`If-None-Match` / `If-Modified-Since`；无 ETag 的源用 body sha256；命中未变 → 不写 raw、不触发重建，`runs` 记 `unchanged`。
3. **L2 表级 diff**：变化响应按 `category_id` 与上一版逐表比内容哈希；**只对变化的表更新 `as_of`**，未变表保留原 as_of 与 rows 原样，合并写回 `raw/<group>.json`。失败降级沿用现状（warn + 保留旧快照）。
4. **状态存储**：`index/fetch_state.sqlite`（派生、gitignore、可由 raw 重建）：`fetch_state(source_id, endpoint, etag, content_hash, last_checked, last_changed)`、`runs(id, source_id, started_at, status, requests, bytes, changed_tables, error)`。

### 1.4 对第 4 条的联动（重要）

窗口语义目前是「表级 as_of ∈ 最近 N 月」（ADR-002）。B 落地后 as_of 变成「内容真正变化日」，日级档位才有真实含义；**否则换档位只是把「抓取日」重新切一遍**。此项需 ADR-002 增补一节，由 Architect 负责。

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
  - `fetch_state(source_id, endpoint, etag, content_hash, last_checked, last_changed)`
- 用途边界：增量状态、按模型查询、新源去重、运行历史、AA 接入；**不**作为 data.js/csv/md 的输入（避免双层真源）。
- 回滚：删 `index/` 即完全回到现状；raw 不受影响。
- 若用户偏好零新增存储，降级方案：`raw/_fetch_state.json`（单文件状态），但去重/查询仍需全表扫描，前瞻性弱。

## 3. 新源接入框架（用户第 3 条）

### 3.1 AA 实测（凭据只入内存，未打印值）

- `secrets.env` 中 `OPENROUTER_API_KEY1/_KEY2` 三槽位**均存在**（各 35 字符，仅报长度）；路径与规则符合要求。
- `GET /api/v2/language/models` → **三槽全 403**「requires a Pro subscription」（非额度问题，回退无用）。
- `GET /api/v2/language/models/free?page=1` → **HTTP 200**，`tier=free`、`intelligence_index_version=5`、分页 `200 × 4 页`、`X-RateLimit-Limit=100`、`X-RateLimit-Remaining=98`、`X-AA-Tier=free`；字段含 `id/name/slug/model_creator/release_date/evaluations(9 个指数)/pricing(4 项)/performance/performance_v3`。
- 官方[文档](https://artificialanalysis.ai/data-api/docs)明确：`artificial_analysis_coding_index` / `agentic_index` **恒为 null**（AA 已停发），六个 Capability Indexes 有值；**配额按 user/org scope 共享，同 scope 所有 key 共享 100 次/24h** —— 因此「主 key 额度用完→回退 KEY1/KEY2」未必能扩容，**待实测验证**（本轮只用主 key 打过 1 次）。
- 与项目现有 `openrouter_aa_*` 三指数是 **OpenRouter 目录聚合的另一套数据**，口径不同：新源必须按 `source_id + AA slug/id` 去重，不能按模型名硬合、不能复用 AA 指数表名。
- 许可：AA 要求展示时署名（visible byline/footer link），需进 UI 与报告；Free 档 100 次/24h，4 页全量 = 4 次/轮，日更完全够。

### 3.2 「加一个文件就跑通全链路」的必填契约

现状加源需要「fetcher + registry 一行 + extra_keep + EN 标签 + 断言」，且 KeyRing 内嵌在 `fetch_llmstats.py` 无法复用。目标形态：

| # | 契约 | 内容 | 现状缺口 |
|---|---|---|---|
| 1 | 身份/归属 | `SourceSpec` 一条：id、vendor、标题、short、report_note、分组、in_default_refresh、ui_allowed、extra_keep、min_interval | registry 已具备，需加 `min_interval` |
| 2 | 凭据轮换 | `key_slots` 有序名列表 + 解析顺序（env→secrets.env）+ 回退触发（仅 429 quota_exceeded；401/403 记 fatal 不盲切）+ 取证元数据（槽位/来源/请求数，**无值**） | **需把 KeyRing 抽到 `source_kit.py`**；AA 共享配额语义待验证 |
| 3 | 取数与增量 | endpoints、分页（page/cursor）、条件请求（etag/hash）、节流/重试/超时、`--dry-run`、`--force`、失败保留旧快照 | 各 fetcher 各写一套 |
| 4 | 字段映射 | JSON path → Table schema（category_id/name/source_url/metric/as_of/rows{rank,model,score,extra}）；**rank 来源必须声明**（源方 rank / 声明过的排序键 / 位次）与并列处理（source_rank） | 已有约定散在文档 |
| 5 | 归一化与去重 | 复用 `model_norm.py` 规则；去重键 = `source_id + 上游稳定 id`（AA 的 `id`/`slug`）；跨源匹配只在 `models()` 层启发式 | 现有 `_norm_model` 分散 3 处 |
| 6 | 输出与校验 | `raw/<id>.json` 固定 schema、`failed_sources`、构建期 REQUIRED_KEYS / DLP / EN / 幂等断言、`--verify-catalog` | 已有，需统一入口 |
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
- **现有档位失效实证**：1/3/6/12 月 → **308/308/308/310**（全部），「全部」318；四档几乎不产生差异，用户观察属实。
- 按源：official(53)/openrouter(32)/llm-stats(70)/arena-text(98) 全部 ≤7 天；arena-media 有 6 张 181–732 天、code-bench 4 张 >365 天、misc 1 张 25 天、audio 3 张 7–10 天。

### 4.2 推荐档位（待 Backend 频率探测确认后定稿）

`1天 / 3天 / 7天 / 30天 / 12个月 / 全部` → 存活 **155 / 168 / 301 / 308 / 310 / 318**，前三档差异明显，长档保留停更榜可查。

配套三条硬约束：
1. **必须同时做 §1.3 的 as_of 修正**（内容变化日），否则每次刷新把 85 张表重置成 0 天，档位差异随刷新漂移。
2. 档位语义在 `source_registry.WINDOW_OPTIONS` 一处声明，UI/CLI/深链/报告共用（ADR-002 契约不变，只换取值集合）；`#win=7d` 这类深链需向后兼容旧 `#win=3`（月）→ 建议新值用 `d` 后缀，旧值按「月」解释，过渡期两者并存。
3. 「无日期表」仍按 ADR-002 保守剔除并计数；窗口是派生视图，raw/csv 不动。

## 5. 工作量估算（供用户拍板）

| 切片 | 内容 | owner | 估算 |
|---|---|---|---|
| S1 公共层 | `source_kit.py`（KeyRing/条件HTTP/状态/emit/断言）+ `index/` 派生 SQLite 与一键重建 | Backend | 1.0 人日 |
| S2 增量改造 | 5 个 fetcher 接入 L0/L1/L2，保留 `--force`；raw 输出不变；幂等与断言回归 | Backend | 1.0 人日 |
| S3 窗口档位 | registry 档位 + UI/CLI/深链兼容 + ADR-002 增补 | Frontend + Architect | 0.5 人日 |
| S4 新源 AA | `fetch_artificialanalysis.py`（免费端点 9–10 表）+ registry 1 行 + EN 标签 + 署名 + 多 key 回退实测 | Backend | 0.5 人日 |
| S5 验收 | 增量命中率、as_of 修正、档位差异、AA 去重与配额、机密扫描、双通道 UI | QA | 1.0 人日 |
| **合计** | | | **约 4 人日** |

**建议批准顺序**：S1→S2→S3（三者联动解决用户 1/2/4 条）→ S4（验证第 3 条框架是否真「快」）。若用户只想先看到效果，可先单独批准 S3（0.5 人日，档位立即有差异），但需接受「抓取日」语义未修的局限。

## 6. 待确认 / 风险

| # | 项 | 状态 |
|---|---|---|
| R1 | Backend 的三项探测（各源真实更新周期、体积分布、17 个 failed_sources 原因） | 等待中，S1/S2 的 `min_interval` 与失败分类依赖它 |
| R2 | AA 三把 key 是否共享 100 次/24h 配额（文档说同 scope 共享） | **待验证**：本轮只用主 key 1 次；若共享，多 key 回退只能防「单 key 失效」不能扩容，需在 UI/文档如实说明 |
| R3 | AA `403 Pro` 端点：若用户后续升 Pro，字段映射需扩展（coding/agentic 仍恒 null） | 免费档方案不受影响 |
| R4 | ETag 304 行为需逐源实测（本轮只验证了头存在与 `If-None-Match` 返回 200） | 待 S2 实现时逐源验证 |
| R5 | SQLite 派生层引入后 `--no-fetch` 幂等需把 `index/` 排除出产物断言 | 设计已隔离，实现时验证 |
| R6 | AA 许可要求署名；Free 档数据再分发条款 | 需 Chief/用户确认展示署名位置 |
| R7 | 所有架构改动**先提交方案给用户批准后再实施**（组记忆） | 本草案即为此产出；未批准前零代码改动 |

*本文档不含任何 key 值；AA 探测只报槽位存在性与长度。*
