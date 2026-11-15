# R14 架构方案（定稿 v3）：增量取数 / 存储选型 / 新源接入框架 / 窗口档位

- 状态：**用户已批准（2026-11-13），实施中**。本文件只改方案文档，零代码 / 零生成物改动。
- 作者：Architect（2026-11-13）。版本：v1 草案 `51f15af` → v2 细化 `ccd6896` → **v3 定稿** `14122bc`（按用户 D4 纠正重写）→ **v3.1**（追加 §7：署名契约 + AA 注册规格）→ **v3.2**（偏差注：状态文件实际采用 `index/fetch-state.json`，`fetch_state` 不入 SQLite；Chief 拍板）→ **v3.3**（§1.3.1 实现说明：分源 `min_interval` 已落地）→ **v3.4**（L3 按 Chief 修订裁定重写为「已接线：稳定失败门槛 + opt-in 关闭」）→ **v3.5**（L3 实现 `54ea377` 提交，HEAD 一致性解除；Architect 复跑 selfcheck 10/10）→ **v3.6**（S4 首屏瘦身实施记录与实测：split core gzip 73,885 B 达标；R16 关闭、新增 R17）→ **v3.7**（R17 关闭：`windowCoverage()` 两形态口径分叉已由方案 C 消除，`9c5ff41`/`288061e`；数字更新至 `coverage.win` 上线后）。
- 用户批复：**D1 批**（增量 B+D）、**D2 批**（SQLite 派生索引层）、**D3 批**（无 Pro → 免费档；署名放**数据总览页**）、**D4 批**（但纠正方向：**保留整数月制式**，目标是让 1/3/6/12 月四档切出可见差异，且「必须有一定程度的数据更新，不能时间过短导致几乎没有变化」）。
- v3 相对 v2 的改动：**D4 整段重写**——删除「日级档位 + 单位契约变更」全套；保留整数月制式与全部 46 处消费点零改动；改为「as_of 取上游内容时间戳 + 内容变化门控」。D1 / D2 / L3 / S1 公共层契约**一字未动**，Backend 可继续开工。
- 探测脚本：`archive/probe-window-freq-2026-11-13.py`、`archive/probe-storage-baseline-2026-11-13.py`、`archive/probe-incremental-headers-2026-11-13.py`、`archive/probe-aa-api-2026-11-13.py`、`archive/probe-aa-free-2026-11-13.py`、`archive/probe-aa-perf-v3-2026-11-13.py`、`archive/probe-upstream-timestamps-2026-11-13.py`、`archive/probe-asof-backfill-sim-2026-11-13.py`（Architect）；`archive/probe-data-cadence-2026-11-13.py`、`archive/probe-data-size-2026-11-13.py`、原始输出 `archive/probe-cadence-r19.txt`（Backend）
- 外部依据：[AA Data API 文档](https://artificialanalysis.ai/data-api/docs)、[AA v2 OpenAPI spec](https://artificialanalysis.ai/api/v2/openapi)

## 0. 结论先行

1. **比「增量逐步下载」更有效的是「条件请求 + 表级内容去重 + 按源调度」+「取数单元并发」，即 B+D**：实测这些上游几乎都没有行级增量 API（整体快照型），逐行增量无从谈起；真正省的是「没变就不传、不写、不重建」，外加把串行等待并发掉。推荐 **B+D**。
2. **SQLite 做「派生索引层」，不替换 raw/ 溯源层**：实测 SQLite 不让构建更快（全量 JSON 解析 437ms vs 建库 753ms），但把「按模型查询 / 增量状态 / 去重 / 运行历史」从 437ms 全表扫描降到 7.3ms 索引查询，零重型依赖（stdlib sqlite3）。raw/*.json 保持唯一真源，`index/*.db` 可一键重建、删掉即回滚。
3. **新源接入压缩为「1 个 fetcher 文件 + registry 1 行」**：公共能力（KeyRing 多 key 回退、条件请求、表级 diff、raw 输出、DLP 断言）抽成 `source_kit.py`，AA 只写字段映射。落定：免费端点 `/api/v2/language/models/free`（4 页 × 200 模型）、三 key 配额**相互独立**（各 100 次/24h，`remaining` 96/98/98，回退可扩容到 300 次/24h）、署名放**数据总览页**。v1「scope 共享、回退无效」已被 Chief 实测推翻。
4. **窗口（D4）：保留整数月制式，改 as_of 来源**（v3 重写）。现状 1/3/6/12 月 = 308/308/308/310 表，四档无差异；根因是 53 张 official 榜 + 32 张 openrouter 榜的 `as_of` 写死「抓取日」（`fetch_official_bench.py:144`），把 9 个月的真实跨度抹成同一天。**实测关键事实**：当前 fetcher 已在调用的 HF 列表接口 `full=false` **每条自带 `lastModified` / `createdAt`**（61/61 全有），只是被丢弃——所以回填 as_of 是**零额外请求**。回填 official-bench 后四档实测预期 **273 / 286 / 294 / 311 / 318**，档位差异成立（§4）。**不改** `WINDOW_OPTIONS`、4 个 CLI `--window-months`、UI 自定义月数输入、深链 `win=3`、localStorage、i18n 三条文案、CSV 文件名——用户明确「整数月制式并没有问题」。
5. **两项护栏**：① 并发只作用于取数单元，REBUILD 阶段保持串行（§1.5）；② 17 条 `failed_sources` 无一条 429/额度、稳定不自愈，不做重试、按 `min_interval` 到期重探（§1.3 L3）。
6. **D1 与 D4 真正的联动点不是「改单位」，是「as_of 只在内容变化时前进」**：仅回填上游时间戳而不加门控，若 HF 因无关改动前移 `lastModified`，会重演「抓取日」式假新鲜。门控由 S2 的 L2 表级 diff 提供（§4.3）。

## 1. 增量取数（D1，已批）

### 1.1 现状与实测基线

- `refresh_data.py` 每次按取数单元**串行**全量重抓（`:155` 裸 `for key in groups`，无线程/进程池）；R13 全量实测 **343s / 6 源全 ok / 39,621 行 / raw 16.16 MiB**。
- 上游条件请求能力（2026-11-13 实测，`If-None-Match: W/"probe"`）：

| 端点 | ETag | Last-Modified | Cache-Control | 可用增量手段 |
|---|---|---|---|---|
| HF `/api/datasets/<id>/leaderboard` | ✅ `W/"4c6e-…"` | — | — | `If-None-Match` → 304 直接跳过 |
| HF `/api/datasets/<id>` | ✅ `W/"58a8-…"` | — | — | 同上 |
| HF datasets-server `/parquet` | ❌ | ❌ | `max-age=120` | 内容哈希（sha256 of body） |
| OpenRouter `/api/v1/models` | ❌ | ❌ | `max-age=120, stale-while-revalidate=3600` | 内容哈希 + 120s 内不重复请求 |
| AA `/api/v2/language/models/free` | ❌ | ❌ | 配额头 `X-RateLimit-*` | 分页 + 三 key 独立配额调度 |
| LLM Stats REST | — | — | — | 已有 `--resume`（当日表级复用）与游标分页 |
| AA 网页（非 API） | ✅ 页面 ETag | — | `max-age=0, must-revalidate` | 不采用（爬 HTML 无契约） |

- 体积/行数分布（Backend `probe-cadence-r19.txt` §1，单快照 318 表 / 39,621 行 / 16.16 MiB）：`arena-text 98/26,999/10.96MB`、`arena-media 47/4,008/1.66MB`、`llm-stats 70/3,782/1.61MB`、`openrouter 32/2,031/0.83MB`、`official 53/1,291/0.51MB`、`misc 5/864/0.26MB`、`code 10/556/0.27MB`、`audio 3/90/0.06MB`。§2 存储结论不受此分布影响。
- **关键事实**：53 张 official 榜、32 张 openrouter 榜的 `as_of` 目前都写成「抓取日」（today=0 天有 85 张表）——这是四档无差异的根因，也是 D4 的修复对象。

### 1.2 三方案对比

| 维度 | A 现状全量重抓 | **B+D 条件请求+表级diff+按源调度+并发（推荐）** | C 快照式历史版本 |
|---|---|---|---|
| 网络/额度 | 每次全量（LLM Stats 71 次请求、AA 4 次、HF 58+） | 未变端点 304/哈希命中 → 0 传输；按源真实周期调度 | 与 A 相同或更多 |
| 耗时 | 343s 实测（串行） | 未变时接近 0；并发后全抓显著低于 343s（**降幅待实测，不预估**） | 343s + 快照写入 |
| as_of 语义 | 抓取日（失真） | **内容变化日 / 上游内容时间戳**（修正，见 §4.3） | 可回放任意历史时点 |
| 对 data.js 管线 | 无影响 | **无影响**（raw/ 结构与输出完全不变） | 需引入版本选择参数 |
| 改动面 | 0 | 中：`source_kit.py` + `index/fetch-state.json` + 各 fetcher 3 钩子 + `refresh_data` 取数并发 | 大：raw 版本目录、GC、回放、报告口径 |
| 回滚 | — | 删 `index/` + `--jobs 1` 即回现状 | 需迁移 |

**推荐 B+D，并入 C 的最小部分**：`runs` 表只记「哪张表、何时、内容哈希、变化行数」，不存整份历史快照。**替代方法说明（已获用户批准）**：字面意义的「增量逐步下载」在这些上游不可行——返回整体 JSON/parquet 快照，没有 `?since=` 或行级水位线（LLM Stats `/scores` 的游标是分页不是增量）；B 用「条件请求 + 内容哈希 + 表级 diff」达成同等或更好效果且修正 as_of。D 是 Chief 发现的正交优化（§1.5），不依赖上游支持、风险最低。

### 1.3 B 的四级机制（设计）

1. **L0 调度**：`min_interval` 挂在**取数单元（`FetchUnit.key` / `fetch_key`）**上，不是 `SourceSpec.id`——`fetch_units()` 已按单元去重，LMArena 一个 fetcher 出 `arena-text` + `arena-media` 两组，挂分组会重复调度（`source_registry.py:384-401`）。值按 Backend 节奏探测（下表，**初判/未验证**：git 内 raw 仅 2 天历史，见 R8）：

| fetch_key | 覆盖 group | min_interval | 主要增量手段 |
|---|---|---|---|
| `official` | official-bench | 1d | ETag 优先 |
| `llmstats` | llm-stats | 1d | `--resume` + 内容哈希（额度受限） |
| `openrouter` | openrouter | 1d | 内容哈希 + `max-age=120` |
| `lmarena` | arena-text + arena-media | 3d | HF leaderboard ETag / datasets-server 哈希 |
| `misc` | misc-bench | 7d | 直接按 `min_interval` 跳过 |
| `code` | code-bench | 30d | 直接按 `min_interval` 跳过 |
| `audio` | audio-bench | **不调度** | `fetcher=None` 快照组 |
| `artificialanalysis`（新） | AA 免费档 | 1d | 4 请求/轮，独立配额头驱动 |

未到期跳过，`--force` 强制全抓。
2. **L1 条件**：`If-None-Match` / `If-Modified-Since`；无 ETag 的源用 body sha256；命中未变 → 不写 raw、不触发重建，`runs` 记 `unchanged`。
3. **L2 表级 diff**：变化响应按 `category_id` 与上一版逐表比内容哈希；**只对变化的表更新 `as_of` 与 rows**，未变表保留原样、合并写回 `raw/<group>.json`。失败降级沿用现状（warn + 保留旧快照）。**L2 同时是 D4 的 as_of 门控**（§4.3）。
4. **L3 稳定失败缓存**：17 条 `failed_sources` 逐条归因为「空榜 7 / 非榜单 5 / 鉴权 2（GAIA hf_oauth + VBench 401）/ 404 1 / 门槛不足 1 / 历史遗留 1」= 17，经逐文件核对**无一条 429/额度**，稳定复现、不会自愈。fetch 层**不重试**，把「失败原因 + 首次/最近失败时间」写入状态，仅在 `min_interval` 到期后重探一次；仍失败则保留旧快照并刷新失败时间。**⚠️ 该条经 2026-11-15 修订后实施（稳定失败门槛 `count>=2` + `LLM_RANK_L3=0` 可整体关闭），实现细节与本轮验证见 §1.3.1。**

### 1.3.1 实现说明与偏差（v3.3，2026-11-15；以代码为准）

**L0 分源调度：已按批准规格落地**（Chief 实施，`74207d0`）

| fetch_key | min_interval | 落地位置 |
|---|---|---|
| official / llmstats / openrouter / artificialanalysis | **1d** | `source_registry.MIN_INTERVAL_DAYS_BY_KEY` |
| lmarena | **3d** | 同上 |
| misc | **7d** | 同上 |
| code | **30d** | 同上 |
| audio | **`None`（不调度）** | 同上（快照组 `fetcher=None`） |

- 解析入口 `source_registry.min_interval_days(key, default)`；`refresh_data._source_skip()` 在**取数前**判定（`:98`），命中即 `skipped: unchanged within min_interval（0 请求）`，并把实际值写入状态 `sources[key].min_interval_days`（`:210`）。
- `LLM_RANK_MIN_INTERVAL_DAYS`（`refresh_data.py:55`，默认 1）**降级为全局默认值**：仅当 key 不在表中时兜底，不再是唯一来源。
- 绕过：`--force` 与 `LLM_RANK_FORCE_FETCH=1` 均照常生效。
- **`failed` / `degraded` 永不跳过**：`_record_source()` 只把 `changed` / `unchanged` 记为可跳过结果（`:192-197`），`degraded` 处注释明确「下一轮必须重探」——这正是 QA 要求的「`failed` 强制重试」。
- 实测矩阵（Chief，2026-11-15）：`code 2d→跳过 / 31d→取数`、`misc 3d→跳过 / 8d→取数`、`lmarena 2d→跳过 / 4d→取数`、`official 0d→跳过`、`audio 永不跳过`、`failed` 强制重试、`FORCE_FETCH` 绕过。

**L1 / L2：已落地**。`source_kit.FetchState.note_unchanged()` 内容未变时**保留旧 `as_of`**（不重置），只刷新 `last_checked` 并累加 `unchanged_count`；`note_changed()` 按表级 `sha` 判变。QA 已多轮实测（R13 / R19 / R21 / R22）。

**L3 稳定失败缓存：已接线（修订口径：稳定失败门槛 + opt-in 关闭）**

> 口径演进（留痕）：v3.3 初稿曾记为「未接线、保留失败必重试」（依据 Chief 更早的裁定）；Chief 于同日**修订裁定**为「稳定失败才跳过」并要求接线，本段按修订口径重写，v3.3 的旧表述作废。

- 机制（实现位置）：
  - `source_kit.FetchState.failure_active()`（`:242`）：**稳定失败门槛** = `failure.count >= LLM_RANK_L3_MIN_FAILURES`（默认 **2**，即连续两次失败）**且**仍在 `min_interval` 内（`due()` 到期即重探）；`LLM_RANK_L3=0` 时无条件返回 False（**只记录、不跳过**）。
  - `refresh_data._l3_skip()`（`:131`）：**整单元所有已知表都达门槛**才跳过该取数单元（`all(...)`，`:146`），单表失败不挡整组；`--force` / `LLM_RANK_FORCE_FETCH=1` 绕过；跳过文案 `skipped: cached_failure within min_interval（Nd，稳定失败，0 请求）`。
  - `refresh_data._l3_update()`（`:151`）：失败时对**表级 key** 记 `note_failure`；成功/未变时由 `note_changed` / `note_unchanged` 清除 failure。
- **Architect 独立验证（临时状态文件，不触碰真实状态）**：1 次失败 → `False`（仍取数）；2 次失败 → `True`（间隔内跳过）；`LLM_RANK_L3_MIN_FAILURES=3` 时 2 次失败 → `False`；`LLM_RANK_L3=0` 时 2 次失败 → `False`；成功一次后 → `False`（failure 已清）。
- **行为门槛已锁进自检**：`selfcheck.py` 新增 7 项 L3 断言（`6705679`）——单次失败**不得**跳过、连续 2 次才跳过、`LLM_RANK_L3_MIN_FAILURES` 可调、`LLM_RANK_L3=0` 永不跳过、成功取数后 failure 必须清除。以后谁把门槛改回「一次就跳过」会立刻变红。
- **端到端实测**（单次失败→下一轮仍取数 / 连续两次→间隔内跳过、到期重探 / `L3=0`）：**由 QA 按修订口径独立验收**（Backend 的实测矩阵另行贴出）；本节不预写未跑的结论。
- **仓库一致性（已解除）**：`6705679` 只提交了自检，实现曾短暂留在工作区——当时 HEAD 的干净检出会在 L3 项变红。实现已于 **`54ea377`**（`refresh_data.py` / `source_kit.py`，+104/−20）提交，HEAD 恢复自洽。**Architect 在 `54ea377` 上复跑**：`selfcheck.py` **10/10 PASS（exit 0）**（含「Python↔JS 短路判据」「L3 稳定失败门槛」两项新护栏），门槛语义复验一致：1 次失败→不跳、2 次→跳、`L3=0`→不跳、成功后清除。
- 与 §1.3 第 4 条原设计的关系：原设计「失败不重试」被替换为「**稳定失败**（连续两次）才在间隔内跳过」；保留旧快照、记录失败原因与时间这两点不变。

**状态存储（v3.2 偏差注：实际采用 JSON 状态文件 `index/fetch-state.json`，不建 `fetch_state.sqlite`）**：Chief 拍板——该文件已过 S1/S2/R13/R22 多轮实测（条件跳过 / degraded / as_of 门控全靠它），为形式统一迁入 SQLite 无功能收益、只有回归风险。实测结构（2026-11-14，49,330 B / 7 sources / 328 tables）：顶层 `min_interval_days / note / sources / tables`；`sources[]` 含 `data_sha / degraded_tables / last_run / min_interval_days / raw{文件→sha}`；`tables[]` 含 `as_of / last_changed / last_checked / sha(内容哈希) / unchanged_count`，`as_of` 跨轮保留（D4 门控）即存于此。`runs`（跨轮历史）不在状态文件：每轮抓取元数据记入 `raw/<group>.json`（如 AA 的 `pages / runs` 字段），跨轮汇总由 D2 的 `index/llm-rankings.db` 的 `runs` 表承载（§2.3）。

### 1.4 对 D4 的联动

窗口语义是「表级 as_of ∈ 最近 N 个日历月」（ADR-002）。B 落地后 as_of 变成「内容真正变化日 / 上游内容时间戳」，且**只在内容变化时前进**，整数月四档才有稳定、真实的差异；否则每次刷新把 85 张表重置成「今天」，任何档位差异都只是假象。此项需 ADR-002 增补一节，由 Architect 负责。

### 1.5 附加优化 D：取数单元并发（Chief 发现）

- **现状**：`refresh_data.py:155-167` 串行 `for key in groups: run_script(...)`，343s 主要是 200+ 次请求排队等待。
- **方案**：取数阶段有限并发（`--jobs N`，默认建议 4，保留 `--jobs 1` 作回滚），并发粒度 = `FetchUnit`。各单元写**不同的 `raw/<group>.json`**（LMArena 一个单元内部出两组，不与其它单元交叠），无写冲突；`fetch_llmstats` / `fetch_openrouter` 对 `secrets.env` 只读，无竞态。
- **边界（护栏，必须守）**：
  1. **REBUILD 阶段保持串行**——`build_report` / `build_routing` / `build_task_matrix` / `build_ui_data` 共用同一 `--stamp` 且都读全量 raw，并发会引入 stamp 漂移与产物依赖不确定；这一段耗时占比小，不值得冒险。
  2. 并发只减少「等待」，不改变任何 fetcher 的取数语义与 raw schema；`--force` / L0 跳过的单元不占并发槽。
  3. 失败隔离：单单元失败仍 warn + 保留旧快照，不 abort 其它单元；`fetched_any` 汇总后才决定是否推进 stamp。
- **验收**：`--jobs 4` 与 `--jobs 1` 两次全抓，raw 表数/行数/`data.js` 哈希完全一致（幂等）；实测记录耗时对比；`--no-fetch` 重建不受影响。
- **待验证**：各 fetcher 是否使用共享临时文件 / 共享缓存目录（HF `datasets` 缓存、uv 缓存锁）；并发首次运行的锁竞争。实现前由 Backend 逐个核，未核实前 `--jobs` 默认保守值。

## 2. 存储选型（D2，已批）

### 2.1 实测基线（只读，不落库）

| 项 | 实测 |
|---|---|
| raw/*.json | 8 文件 / **16.16 MiB** / 318 表 / 39,621 行 |
| 全量 JSON 解析（8 文件） | **437 ms** |
| SQLite 落盘（建表 + 插 39,621 行 + 2 索引） | **753 ms** / 文件 **11.71 MiB** |
| 按模型名 LIKE 查询 | **7.3 ms**（JSON 需全表扫描 437 ms 起） |
| 单表取行数 / 全库不同模型名 | 421 / **3,018** |

### 2.2 五维对比

| 维度 | 当前 JSON | SQLite（派生索引层） | 判定 |
|---|---|---|---|
| 体积 | 16.16 MiB 真源 | 11.71 MiB **额外副本**（gitignore） | JSON 胜 |
| 查询速度 | 全表扫描 ≥437ms | 索引 7.3ms | **SQLite 胜**（模型级/跨源去重/增量 diff 刚需） |
| 构建速度 | 437ms 直读 | 首次导入 753ms，之后 build_* 仍直读 raw | 平手（不让 build 走 DB） |
| 历史追溯 | 仅最新快照 | `runs` / `table_versions` / `fetch_state` 结构化 | **SQLite 胜** |
| 维护成本 | 零依赖、git 可 diff | schema 版本、重建命令、幂等校验、`index/` 清理 | JSON 胜 |

### 2.3 推荐：混合分层（最小且可回滚）

- **raw/*.json 继续是唯一真源**（溯源层、git 跟踪、所有 build_* 仍按 `raw.glob("*.json")` 读取）——不破坏既有生成模式与 Docker 部署。
- 新增 `index/llm-rankings.db`（派生、gitignore、一条 `uv run build_index.py` 从 raw 全量重建），只承载：`sources(id, vendor, base_url, min_interval, key_slots_json)`、`tables(id, source_id, name, metric, as_of, content_hash, last_changed_at)`、`rows(id, table_id, rank, model, score, extra_json)`、`models(norm_key, display_name, vendor_id, first_seen, last_seen)`（新源去重 / 跨源匹配用）、`runs(id, source_id, started_at, status, requests, bytes, changed_tables, error)`。**v3.2 偏差注：`fetch_state` 表取消、不迁入 SQLite**——调度与 as_of 门控状态留在 `index/fetch-state.json`（§1.3），Chief 拍板：多轮实测已验证，迁移无功能收益、只有回归风险。
- 用途边界：按模型查询、新源去重 / 跨源匹配、跨轮运行历史（`runs`）；增量调度与 as_of 门控基线在 `fetch-state.json`（不重复入库）；AA 接入即 §7 规格照抄；**不**作为 data.js/csv/md 的输入（避免双层真源）。
- 回滚：删 `index/` 即完全回到现状；raw 不受影响。
- 若用户偏好零新增存储，降级方案 `raw/_fetch_state.json`，但去重/查询仍需全表扫描，前瞻性弱。

## 3. 新源接入框架（D3，已批，已落定）

### 3.1 AA 实测与落定

- `secrets.env` 中 `ArtificialAnalysis_API_KEY` / `ArtificialAnalysis_API_KEY1` / `ArtificialAnalysis_API_KEY2` **三槽位均存在**（各 35 字符，仅报长度）；以 `archive/probe-aa-api-2026-11-13.py:16-18` 为准（v2 已修正 v1 误写成 `OPENROUTER_API_KEY1` 的串源笔误）。
- `GET /api/v2/language/models` → **三槽全 403**「requires a Pro subscription」（非额度问题，**401/403 记 fatal 不盲切**）。用户确认**无 Pro 订阅 → 按免费档接**。
- `GET /api/v2/language/models/free?page=1` → **HTTP 200**，`tier=free`、`intelligence_index_version=5`、分页 `200 × 4 页`、`X-RateLimit-Limit=100`、`X-RateLimit-Remaining=98`；字段含 `id/name/slug/model_creator/release_date/evaluations(9 个指数)/pricing(4 项)/performance/performance_v3`。
- **配额落定**：Chief 实测三把 key 值互不相同（distinct=3），各自 `limit=100`、`remaining` 分别 **96 / 98 / 98**，互不影响 → **三 key 配额相互独立，回退可扩容到 300 次/24h**。按「主 key 429 `quota_exceeded` → KEY1 → KEY2」设计。日更 4 请求/轮，容量充裕。官方文档「按 user/org scope 共享」在本项目这三把 key 上不成立，以实测为准。
  - **仍标未验证**：本轮是「各 key 打 1 次看响应头」的快照实测，**未把某 key 打到 0 验证真实回退链路**。S4 必须补「主 key 耗尽 → 回退成功」的**受控端到端验证**（`--dry-run` 或受控配额，不烧满 100 次），并确认三 key 是否同一账号。
- 官方文档：`artificial_analysis_coding_index` / `agentic_index` **恒为 null**（已停发），六个 Capability Indexes 有值。
- 与项目现有 `openrouter_aa_*` 三指数是 **OpenRouter 目录聚合的另一套数据**，口径不同：新源必须按 `source_id + AA slug/id` 去重，不能按模型名硬合、不能复用 AA 指数表名。
- **署名落定**：用户指定放**数据总览页**（visible byline + 页脚链接见 §3.3 契约 7）。Free 档数据再分发条款由 Chief/用户确认，架构侧只保证署名位置可配置。

### 3.2 「加一个文件就跑通全链路」的必填契约

| # | 契约 | 内容 | 现状缺口 |
|---|---|---|---|
| 1 | 身份/归属 | `SourceSpec` 一条：id、vendor、标题、short、report_note、分组、in_default_refresh、ui_allowed、extra_keep；`min_interval` 挂 `FetchUnit`（§1.3 L0） | 需给 `FetchUnit` 加 `min_interval` |
| 2 | 凭据轮换 | `key_slots` 有序名列表 + 解析顺序（env→secrets.env）+ 回退触发（**仅 429 quota_exceeded；401/403 记 fatal 不盲切**）+ 取证元数据（槽位/来源/请求数，**无值**） | **需把 KeyRing 抽到 `source_kit.py`**；AA 独立配额已实测 |
| 3 | 取数与增量 | endpoints、分页（page/cursor）、条件请求（etag/hash）、节流/重试/超时、`--dry-run`、`--force`、失败保留旧快照、稳定失败缓存（L3） | 各 fetcher 各写一套 |
| 4 | 字段映射 | JSON path → Table schema（category_id/name/source_url/metric/as_of/rows{rank,model,score,extra}）；**rank 来源必须声明**与并列处理（source_rank）；**as_of 来源按 §4.3 三级契约声明** | 已有约定散在文档 |
| 5 | 归一化与去重 | 复用 `model_norm.py` 规则；去重键 = `source_id + 上游稳定 id`（AA 的 `id`/`slug`）；跨源匹配只在 `models()` 层启发式 | 现有 `_norm_model` 分散 3 处 |
| 6 | 输出与校验 | `raw/<id>.json` 固定 schema、`failed_sources`（带稳定失败原因分类）、构建期 REQUIRED_KEYS / DLP / EN / 幂等断言、`--verify-catalog` | 已有，需统一入口 |
| 7 | 注册与呈现 | registry 一行 + EN 标签 + 报告动态标题 + UI 分组自动出现 + 多源对照覆盖度自动纳入 + **数据总览页署名** | 大部分已由 registry 驱动 |

**落地形态**：`source_kit.py`（公共：KeyRing / 条件 HTTP / fetch_state / emit_raw / 断言）+ `fetchers/fetch_<id>.py`（只写映射与端点）+ `source_registry.py` 增加 1 条 `SourceSpec`。严格「只加一个文件」需让 fetcher 自带 `SPEC` 并被 registry 自动发现——改动 registry 发现机制，作为可选增强提交用户选择，不默认做。

**AA 接入草案（免费档）**：4 页目录 → 1 张价格目录表 + 1 张 Intelligence Index 榜 + 6 张 Capability Index 榜 + 1 张速度/延迟榜（约 9–10 表）；coding/agentic 恒 null 不出榜；`as_of` 按 §4.3 三级取（AA `release_date` 是模型发布日期，不是榜单更新日期 → 归 L_c 兜底并标注）；4 请求/轮，配额头驱动调度。

## 4. 时间窗口（D4，已批，v3 整段重写）

### 4.1 用户纠正与方案转向

用户明确：**「整数月」制式（1/3/6/12 月）没有问题，保留不动**；要求是这四档选中后**展示结果有一定程度的差异**，且「必须有一定程度的数据更新，不能时间过短，导致几乎没有变化」。

因此 **v2 的「改日级档位 + 月→天单位契约变更」整套废弃**：`WINDOW_OPTIONS=[1,3,6,12,"all"]`、`WINDOW_DEFAULT_MONTHS=3`、`WINDOW_MIN/MAX_MONTHS=1/36`、`parse_window_spec`（int 月）、`months_ago`（日历月减法）、4 个 CLI `--window-months`、`window_meta` 的 `min_months/max_months/default_months`、UI `computeWindow` 的 `setMonth`、`winCustom` 1–36 月输入、`win.months`/`win.monthOne`/`win.customTitle` 三条 i18n 文案、深链 `win=3`、`localStorage["hfui.win"]`、CSV 名 `{group}__{cid}.csv` —— **全部零改动**。Backend 列出的 ≈46 处消费点因此不再需要动（CSV 名本就不是窗口消费点，`csv/` 始终全量，Backend 的更正成立）。

差异从**数据侧**产生，不是从单位侧：把 `as_of` 从「抓取日」改成能反映真实内容更新时间的值。

### 4.2 上游时间戳实测（2026-11-13，`archive/probe-upstream-timestamps-2026-11-13.py`）

| 探测 | 结果 | 判定 |
|---|---|---|
| HF 列表 `GET /api/datasets?filter=benchmark:official&limit=100&full=false` | **61 个 dataset，每条自带 `lastModified` + `createdAt`，61/61 非空** | ✅ **决定性**：当前 `fetch_official_bench.py:82` 已在调此接口，只取了 `d["id"]` 丢掉其余字段 → 回填 as_of **零额外请求** |
| `full=true` | 字段相同，无新增 | 不需要升级 `full` |
| 61 条 `lastModified` 月份分布 | `2026-01:1, 02:2, 03:3, 04:7, 05:4, 06:5, 07:2, 08:6, 09:5, 10:13, 11:13` | ✅ 跨度 9 个月、分布散，不是全挤当天 |
| 61 条按 1/3/6/12 月窗口存活 | **22 / 36 / 45 / 61 / 61** | ✅ 梯度真实存在 |
| HF leaderboard 条目字段（`Idavidrein/gpqa`，124 条） | `author, filename, lower_is_better, modelId, notes, num_parameters, rank, source, value, verified` — **无任何时间字段** | ❌ 没有比 `lastModified` 更细的逐条提交时间戳；`lastModified` 是可用的最细上游时间戳 |
| OpenRouter `/api/v1/models` `created` | 470/470 全带，按 1/3/6/12 月 = **51 / 139 / 216 / 332**（模型级） | ⚠️ 见 R12：模型级 created ≠ 表级 as_of |
| HF `createdAt`（对照） | 分布跨 2022–2026，回填后 1m=260 表 | 创建时间不是更新时间，不采用 |

### 4.3 as_of 三级取值契约（v3 核心）

`as_of` 按以下优先级取值，**并且必须过内容变化门控**：

- **L_a 上游内容时间戳**：HF dataset `lastModified`（列表接口自带）、其它源若提供等价「内容最后更新时间」字段。语义是「上游声明的仓库最近改动」。
- **L_b 我方表级内容变化日**：S2 起 `fetch_state.last_changed`，即 L2 表级 diff 判定内容哈希变化时的本地日期。当上游无时间戳、或时间戳经 R11 复核不可信时以此为准。
- **L_c 抓取日（兜底）**：源方确实没有任何内容时间戳时沿用现状，但 `notes` 必须显式标注「as_of=目录抓取日（源方无逐榜日期）」——与 ADR-002 现有 openrouter 口径一致。

**内容变化门控（必须，D1↔D4 联动）**：

```
if content_hash(本次表) == fetch_state.content_hash(上一版):
    保留上一版 as_of 与 rows，不写 as_of，不触发重建      # 关键：防假新鲜
else:
    as_of = L_a or L_b or L_c
    写入 rows + as_of + 新 content_hash
    runs 记 changed_tables
```

即 **as_of 只在内容真正变化时前进**。只回填 `lastModified` 而不加门控，若 HF 因 README 改动等无关操作前移 `lastModified`，会重演「抓取日」式假新鲜，档位差异再次失真。门控由 S2 的 L2 提供；`fetch_state` 增列 `as_of`（§1.3）用于跨轮保留。

**回填阶段（S3，可先于 S2 落地）**：对 official-bench 53 张表，用当前 HF `lastModified` 一次性写入 `as_of`，`notes` 追加口径说明；同时把该版 `content_hash` **初始化进 `fetch_state` 作为基线**（见 R13），否则 S2 首次跑 L2 diff 会误判「内容未变」而跳过。回填不改窗口单位、不改任何消费点。

### 4.4 回填效果实测（`archive/probe-asof-backfill-sim-2026-11-13.py`，只读模拟）

按与 `build_report.months_ago` 同口径，锚点 2026-11-13，全库 318 表 / 39,621 行：

| 档位 | 现状（as_of 原样） | **仅回填 official 53 张的 lastModified** |
|---|---|---|
| 1 个月 | 308 表 / 39,048 行 | **273 表 / 38,041 行** |
| 3 个月 | 308 表 / 39,048 行 | **286 表 / 38,508 行** |
| 6 个月 | 308 表 / 39,048 行 | **294 表 / 38,610 行** |
| 12 个月 | 311 表 / 39,146 行 | **311 表 / 39,146 行** |
| 全部 | 318 表 / 39,621 行 | 318 表 / 39,621 行 |

（现状 12m=311 与 QA 的 310 差 1 张，属锚点/边界日取舍，趋势一致；由 QA 按构建实现复测确认。）

**如实说明差异幅度**：四档相邻差 **13 / 8 / 17 / 7 张**，差异成立且符合用户「有一定程度」的要求。但幅度有限——**非 official 的 265 张表中 255 张 as_of 落在 1 月内（=抓取日/近更）**，在 1m/3m/6m/12m 四档里几乎恒定在窗内，四档差异主要由 official 53 张贡献。这是「先回填 official」这一最小改动的固有上限，不是缺陷；若后续希望差异更明显，需按 §4.3 把 L2 内容变化日推广到 llm-stats / arena / misc / code 各源（随 S2 自然累积，不需额外改动），届时更多表会按真实变化日落入长档。

### 4.5 S3 改动范围（明确「不动什么」）

**要改**：
1. `fetch_official_bench.py` — 列表项保留 `lastModified`，写表时按 §4.3 取 `as_of`（1 处取值 + `notes` 追加口径标注）。
2. 对 official-bench 做一次回填（重跑 fetcher 即可，**零额外请求**），并把该版 content_hash 初始化为 fetch_state 基线。
3. ADR-002 增补「as_of 三级取值 + 内容变化门控」一节（Architect）。
4. QA 复测五处窗口口径一致性 + 门控幂等（§4.6）。

**明确不改**（用户「整数月制式并没有问题」）：`WINDOW_OPTIONS`、`WINDOW_DEFAULT/MIN/MAX_MONTHS`、`parse_window_spec`、`months_ago`、`in_window`、`window_meta` 字段名、4 个 CLI `--window-months` 参数与文案、UI `computeWindow` / `winLimits` / `setWin` / `winFromHash` / `readSavedWin`、`winCustom` 1–36 月输入及其单位、i18n 三条文案、深链 `win=3` 的语义、`localStorage["hfui.win"]`、CSV 文件名、raw/csv 全量语义。Backend 提出的「自定义月数输入单位要一起决策」在保留制式下**不需要决策**——它继续是「自定义月数 1–36」，与档位同单位，口径不分裂。

### 4.6 S3 验收

1. 四档实测存活表数 = **273 / 286 / 294 / 311**（±1 张锚点误差由 QA 定），任一**相邻档差值 > 0**，且 `all` = 318 / 39,621 行不变。
2. 整数月制式不变：深链 `win=3`、localStorage 旧值、`--window-months 3`、自定义月数输入、i18n 文案、CSV 名全部与改前一致（回归断言）。
3. **门控幂等**：内容未变时连续两次刷新，official 各表 `as_of` 不前进、四档数字不变；`--no-fetch` 重建产物哈希不变。
4. 报告 / 派工表 / 任务矩阵 / UI / 多源对照五处窗口口径一致。
5. `notes` 含 `lastModified` 口径标注；ADR-002 增补节已提交。

## 5. 工作量（v3 重估）

| 切片 | 内容 | owner | v2 | **v3** |
|---|---|---|---|---|
| S1 公共层 | `source_kit.py`（KeyRing/条件HTTP/状态/emit/断言）+ `index/fetch-state.json` 状态文件（v3.2：SQLite 索引层归 D2，见 §2.3） | Backend | 1.0 | 1.0（QA R19 Pass） |
| S2 增量改造 | 5 个 fetcher 接入 L0/L1/L2/L3，保留 `--force`；raw 输出不变；幂等与断言回归 | Backend | 1.25 | 1.25 |
| S2b 并发 D | `refresh_data` 取数单元 `--jobs`，REBUILD 串行、失败隔离、幂等对比 | Backend | 0.5 | 0.5 |
| S3 窗口 D4 | v3：as_of 三级契约 + 回填 official + `notes`/ADR-002 + 五处复测（**单位制式零改动**） | Backend + Architect | 1.0 | **0.25** |
| S4 新源 AA | `fetch_artificialanalysis.py`（免费端点 9–10 表）+ registry 1 行 + EN 标签 + **数据总览页署名** + **受控回退端到端验证** | Backend | 0.5 | 0.5 |
| S5 验收 | 增量命中率、as_of 门控、四档差异、并发幂等、AA 去重与配额、机密扫描、双通道 UI | QA | 1.0 | 1.0 |
| **合计** | | | 5.25 人日 | **4.5 人日** |

> 回退 0.75 人日的原因：用户纠正保留整数月制式后，v2 里「46 处消费点月→天改造」（S3 1.0）缩为「as_of 取值 + 一次回填 + ADR 增补」（0.25）。这是范围收缩，不是压缩估算。

**执行顺序**：S1（已开工）→ S2 + S2b → S3（可提前，回填不依赖 S2；门控随 S2 补齐）→ S4 → S5。全程本地做、不碰云端镜像；云端同步等用户单独指令。

## 6. 待确认 / 风险

| # | 项 | 状态 |
|---|---|---|
| R1 | Backend 三项探测（更新周期、体积分布、17 failed_sources 原因） | **已完成**（`archive/probe-cadence-r19.txt`）；`min_interval` 落 §1.3，失败分类落 L3 |
| R2 | AA 三 key 配额 | **已落定**：相互独立（各 100/24h，96/98/98），回退可扩容 300/24h。**残留未验证**：未打满验证真实回退链路 → S4 受控端到端验证 + 三 key 是否同账号 |
| R3 | AA 有无 Pro | **已定：无 Pro → 免费档**。若用户后续升 Pro，字段映射需扩展（coding/agentic 仍恒 null） |
| R4 | ETag 304 行为需逐源实测（本轮只验证头存在与 `If-None-Match` 返回 200） | 待 S2 实现时逐源验证 |
| R5 | SQLite 派生层引入后 `--no-fetch` 幂等需把 `index/` 排除出产物断言 | 设计已隔离，实现时验证 |
| R6 | AA 署名位置 | **已定：数据总览页**。Free 档数据再分发条款由 Chief/用户确认 |
| R7 | 所有架构改动先提交方案给用户批准后再实施 | **已满足**：用户已批 D1–D4，v3 即定稿 |
| R8 | `min_interval` 证据强度：git 内 raw 仅 2 天 / 3–5 次快照，日/周更是交叉初判 | **标未验证**；上线两周后用 `runs.last_changed` 真实跨度复核并调值 |
| R9 | ~~窗口月→天单位契约横跨 ≥6 处消费点~~ | **v3 关闭**：用户纠正保留整数月制式，46 处消费点零改动 |
| R10 | 并发 D 的共享临时文件 / 缓存锁 | **待验证**：实现前由 Backend 逐 fetcher 核，未核实前 `--jobs` 保守；REBUILD 强制串行 |
| R11 | **HF `lastModified` 稳定性**：本轮是横截面实测（分布散在 2026-01~11），**不能证明它不随每次抓取整体前移**；且它是「dataset 仓库最近改动」，不完全等于 `.eval_results` 变化 | `notes` 必须标注该口径；上线两周后用 `runs.last_changed` 复核，若发现整体前移则 as_of 降级取 L_b（我方内容变化日） |
| R12 | **OpenRouter `created` 口径**：它是模型创建时间（470 个模型级分布），不是榜单/数据更新时间；一张表只有一个 `as_of`，无法承载模型级梯度，强行聚合（如 max(created)）会引入「最新收录模型日期」这一新语义 | **建议本轮 openrouter 组保持 L_c 抓取日 + notes 标注，不参与档位差异贡献**；若 Chief/用户要求增强差异，需单独 ADR 定义语义后再做，不在 S3 范围内 |
| R13 | **门控基线**：回填版必须先写入 `fetch_state.content_hash` 作为「上一版」，否则 S2 首次 L2 diff 会误判内容未变而跳过 as_of 更新 | S3 回填与 S1 状态表初始化需同批验收（§4.3 / §4.6） |
| R14 | 四档差异幅度：相邻差 13/8/17/7 张，主要由 official 53 张贡献；255 张非 official 表恒定在 1 月内 | 已如实量化（§4.4）；随 S2 把 L2 内容变化日推广到各源后差异会自然扩大，非阻塞 |
| R15 | **L3 稳定失败缓存**（口径已于 2026-11-15 修订） | **已接线**：`failure_active` 门槛 `count >= LLM_RANK_L3_MIN_FAILURES`（默认 2）+ `LLM_RANK_L3=0` 可整体关闭；`_l3_skip` 要求**整单元全表**达门槛才跳过；**单次失败仍取数**（QA 口径）。行为门槛已由 selfcheck 锁定（`6705679`）；Architect 已独立验门槛语义（临时状态文件）。**残留**：端到端矩阵与 QA 独立验收待完成；实现 `54ea377` + 行为自检 `6705679` 均已提交，HEAD 自洽（Architect 在 `54ea377` 复跑 selfcheck **10/10**） |
| R16 | **`norm_model` 幂等 / 跨侧判据一致性** | **已关闭**：Python `ae34529`（`_KEY_RX` 整串匹配 + 早退）、JS `7190066`（改为同一严格整串判据）、护栏 `c25258f`/`6705679`（两侧判据一致 + 畸形串 fail-safe，进了 selfcheck）。Architect 复跑 2,597/2,597 幂等、selfcheck 该项绿。**可选加固**：正则字面量一致性 fixture 断言（现已由 selfcheck 的行为断言覆盖，暂不做） |
| R17 | **S4 跨页/跨形态覆盖度差异**（Frontend 报 `1260393445` vs `259754191`，长度相同） | **已关闭**（2026-11-15）。根因：`windowCoverage()` **两形态口径分叉**——split 侧只能按 core 里当下拿到的表算，full 侧含全量，故同窗口数字不同。修复（方案 C）：**构建期按窗口预计算 `crosssource.coverage.win`**（`9c5ff41`）+ **split 读取侧优先 `win[窗口]`、缺失回退并标注口径**（`288061e`）。Chief 单轮两形态复核：`coverage.win` 五档与 QA 基准**逐项相等**（1815/1942/1952/2107/2278），两形态自检各 10/10。**附注**：Frontend 的 `#panel-cross` innerHTML 长度（50,286）与 Chief 实测（162,192）差 3.2 倍，属不同测点/渲染态，**不作为证据**；数字证据已足够 |

## 7. 附录（v3.1）：署名契约与 AA 注册规格（S4 与前端并行的前置契约）

### 7.1 署名契约（数据驱动、通用，不针对任何源写死）

**注册层**：`SourceSpec` 增加三个可选字段（与 `title` / `title_en` 同风格，空 = 不显示）：

```python
attribution: str = ""         # 数据总览页署名（中文）
attribution_en: str = ""     # 署名（英文）
attribution_url: str = ""    # 署名链接（数据来源主页）
```

**构建层**：`build_ui_data` 的 `meta.groups[]` **始终**输出这三个键，无署名的组为空字符串（键恒在、UI 按空判断；8 组 × 3 键体积成本可忽略，且在 core 不在 rows 分片里）：

```json
{"id": "…", "title": "…", "short": "…", "title_en": "…", "short_en": "…",
 "generated_at": "…",
 "attribution": "数据来自 Artificial Analysis（Data API）",
 "attribution_en": "Data from Artificial Analysis (Data API)",
 "attribution_url": "https://artificialanalysis.ai"}
```

**构建期断言（与现有 EN 校验同层）**：`attribution` 与 `attribution_en` 必须同空同非空；`attribution` 非空时 `attribution_url` 必须非空。防止中英署名单边漂移。

**渲染层（Frontend，数据总览页）**：遍历 `meta.groups[]`，当前语言取 `attribution` / `attribution_en`，非空的组渲染一行；`attribution_url` 非空渲染为链接；全空整行不显示；**不做任何按分组 id / vendor 写死的特判**。

**AA 的署名值（照抄）**：`attribution="数据来自 Artificial Analysis（Data API）"`、`attribution_en="Data from Artificial Analysis (Data API)"`、`attribution_url="https://artificialanalysis.ai"`。官方 Attribution 条款原文：跨所有 tier 展示或分享 API 数据须 credit Artificial Analysis，"A visible byline or footer link is sufficient"——放数据总览页满足条款（R6 的再分发条款确认仍归 Chief/用户）。

### 7.2 AA 注册行规格（S4 照抄；章序在第七章后顺延为「八」）

```python
SourceSpec(
    id="artificialanalysis",             # = raw/artificialanalysis.json、CSV 前缀
    report_title="八、Artificial Analysis 第四数据源（免费档）",
    ui_title="八、Artificial Analysis 第四数据源",
    short="AA",
    fetch_label="Artificial Analysis（免费档：指数 + 价格 + 性能）",
    report_note="Artificial Analysis（https://artificialanalysis.ai）Data API 免费档的"
                " headline 指数、价格与平均性能；coding/agentic 指数官方已停发（恒 null）"
                "不展示（第八章）",
    fetcher="fetchers/fetch_artificialanalysis.py",
    timeout=120,
    vendor="Artificial Analysis",
    fetch_key="artificialanalysis",     # = id，取数单元键
    in_default_refresh=True,
    ui_allowed=True,
    extra_keep=frozenset({
        "slug", "model_creator", "release_date",
        "price_1m_input_tokens", "price_1m_output_tokens",
        "price_1m_cache_hit_tokens", "price_1m_cache_write_tokens",
        "mean_output_tokens_per_second", "mean_time_to_first_token_seconds",
        "mean_time_to_first_answer_token_seconds",
    }),
    dynamic_title=True,
    attribution="数据来自 Artificial Analysis（Data API）",
    attribution_en="Data from Artificial Analysis (Data API)",
    attribution_url="https://artificialanalysis.ai",
)
```

- **端点**：`GET /api/v2/language/models/free?page=1..4`（实测 `page_size=200`、`total_pages=4`、`pagination.has_more` 驱动翻页，**4 请求/轮**）；`x-api-key` 头。
- **Key 槽位**：`ArtificialAnalysis_API_KEY` → `_KEY1` → `_KEY2`；**仅 429 quota_exceeded 回退，401/403 记 fatal 不盲切**（走 `source_kit` KeyRing，与 LLM Stats 同规则）；`X-RateLimit-*` 头记入该轮抓取元数据（`raw/<group>.json` 内 `runs` 字段；跨轮历史由 D2 的 `runs` 表承载）。三 key 独立配额（各 100 次/24h）已实测。
- **`min_interval=1d`**（§1.3 表已定）；`as_of` = **L_c 抓取日 + notes 标注**（AA 无逐榜日期；`release_date` 是模型发布日，只进 extra、不做 as_of——契约 §4.3）。
- **字段（2026-11-13 实测，`archive/probe-aa-perf-v3-2026-11-13.py`）**：模型级字段 `id / name / slug / model_creator / release_date / evaluations / pricing / performance / performance_v3 / artificial_analysis_intelligence_index_cost`；`evaluations` 9 键（`artificial_analysis_intelligence_index` + 6 个 Capability + `coding_index`/`agentic_index` 恒 null）；`pricing` 4 键（`price_1m_input_tokens / price_1m_output_tokens / price_1m_cache_hit_tokens / price_1m_cache_write_tokens`）。
- **性能必须用 `performance_v3`**：子键 `mean_output_tokens_per_second / mean_time_to_first_token_seconds / mean_time_to_first_answer_token_seconds`（**mean 口径**，非 v2 的 median）；旧 `performance` 自 **2026-12-10 起返回 null**（官方 Deprecations）；实测 `performance_v3` 覆盖 **112/200（约 56%）**——`aa_performance` 表与 notes 必须注明覆盖口径。

### 7.3 AA 表命名与去重键（定死）

- **表命名（9 表）**：指数榜 `category_id = aa_<evaluation_key 去掉 artificial_analysis_ 前缀与 _index 后缀>` → `aa_intelligence`、`aa_finance_and_accounting`、`aa_strategy_and_ops`、`aa_legal`、`aa_healthcare_and_medical`、`aa_engineering`、`aa_economics`（共 **7 榜**；`coding_index` / `agentic_index` 恒 null **不出榜**）；另加 `aa_price_catalog`（价格目录）与 `aa_performance`（平均速度 / 首字延迟）。
- **rank 来源声明**（契约 §3.2 #4）：指数榜按指数值降序编号（位次），并列按 `slug` 字典序；`aa_price_catalog` 按 `price_1m_output_tokens` 升序（落地时核 openrouter 价格目录的排序口径并保持一致）；`aa_performance` 按 `mean_output_tokens_per_second` 降序。
- **去重键**：行身份 = `source_id="artificialanalysis" + AA slug`（slug 缺失回退上游 `id`，首跑统计 slug 空值率）；组内同 slug 只留一条。**不与 `openrouter_aa_*` 任何字段合并**（OpenRouter 目录聚合是另一套口径）；跨源匹配只发生在 `models()` 启发式层（契约 §3.2 #5）。
- **撞名核查**：实测 `raw/openrouter.json` 无 `aa_` 前缀 `category_id`（2026-11-13 grep），前缀无冲突；构建期现有 category_id 唯一性断言兜底。
- **覆盖口径（如实标注）**：免费档 ≈ 800 模型（4 页 × 200），**非完整目录**；各指数榜只收非 null 模型；`aa_performance` 只收 `performance_v3` 非 null 模型（≈56%）——均写入表 notes。

## 8. S4 首屏瘦身（实施记录，2026-11-15）

**目标与结果**：首屏 gzip ≤ 95 KB。真实 `--split` 构建实测 core **536,780 B / gzip 73,885 B（≈72.2 KB）** → **达标**；对照 full 全量 `data.js` gzip **2,059,722 B**（`coverage.win` 上线后），**降 96.4%**。

**契约（`meta.shards`）**
- core 增加 `meta.shards = {"model_stats": "data/model_stats.js", "crosssource": "data/crosssource.js"}`，**恰两键**；值为**相对 `ui/index.html` 的路径**（与 `data/rows/x.js` 同口径），前端**原值**注入 `<script src>`，不加前缀。
- `ui/data/model_stats.js`：`window.__LLM_DATA__.meta.model_stats.models = [...]` —— **只补 `.models`**；core 已保留 `model_stats` 其余键（`note/note_en/price_board/counts/tasks/boards`），整体覆盖会丢键。
- `ui/data/crosssource.js`：`window.__LLM_DATA__.crosssource = {...}` —— **整体赋值**；core 里连空对象都没有，因此 `meta.shards` 存在时**不得**把 `__LLM_DATA__.crosssource` 当作「已加载」判据。
- 加载侧：`script.async` 注入、无 UMD 包装；同一分片并发只发一次请求；失败需可见并可重试；`initModel()` / `fillModelOptions()` / `#tab=model&id=…` 深链必须 **gate 在分片到位之后**。

**实现与护栏**
- 构建侧：`build_ui_data._write_meta_shards()`（`05b5984`），**仅在 `if a.split:` 分支调用**（`:1756-1758`），full 模式不受影响；写完断言两文件非空、core 不再内嵌该两块。
- 加载侧：`ui/index.html` 的 `loadShard()` + 骨架→填充（`7190066`）。
- 护栏：`selfcheck.py` 对**两种形态**分别断言（分片判据 `f8ea394`；行为门槛与跨侧判据 `6705679`）。

**实测（均为真实产物）**

| 项 | 值 | 来源 |
|---|---|---|
| split core | 536,780 B / gzip **73,885 B（≈72.2 KB）** | Chief 真实 `--split` 构建 + QA R29 复测 |
| `ui/data/model_stats.js` | 1,003,627 B / gzip 223,865 B | 同上 |
| `ui/data/crosssource.js` | **163,387 B** / gzip 20,894 B | Chief 单轮复核（`coverage.win` 上线后，+471 B）+ Architect 磁盘实测 |
| full `data.js` 对照 | **10,261,488 B** / gzip **2,059,722 B** | Architect 2026-11-15 磁盘实测（full 形态，含 `coverage.win`） |
| `coverage.win`（方案 C） | 五档 `{hf,ls,both,hfOnly,lsOnly,orTables,orModels}`：1/3/6/12/all = **1815 / 1942 / 1952 / 2107 / 2278**（`ls=395`、`orTables=32`、`orModels=378` 恒定）；payload **+471 B** | Chief 两形态复核（构建 `9c5ff41` + 读取 `288061e`）+ Architect 解析实测 |
| 三页点击链路 | 能力榜零分片预取；模型查询取 `model_stats`（2,597 模型 / 2,156 选项）；多源对照取 `crosssource`（15 配对 / 21 键）且不连带 `model_stats`；console 0 | Chief 真浏览器实跑 |
| 数据级等价 | `crosssource` 整块 JSON 相同；`model_stats.models` 2,597 条**逐行相同** | QA R29（`bc9337f`）+ **Architect 独立复核**（full core vs 两分片，逐键/逐行相等） |
| 两形态自检 | full **10/10**；split **10/10** | QA R29 + Architect 复跑 |

**形态分工（Chief 裁定，2026-11-15）**：**本地默认 full**（回环无传输瓶颈、少一层依赖、调试直接）；**`--split` 为部署形态与性能验证**。两种形态都必须自检全绿。切回 full 只需 `uv run build_ui_data.py`（不带 `--split`）。`ui/data.js` 与 `ui/data/` 均在 `.gitignore`，产物不入库。

**回滚**：不带 `--split` 重建即回 full；`ui/data/` 可整目录删除。**云端未动**（按用户当前要求优先本地）。

**R17（已关闭）**：Frontend 曾观察到 full/split 对照页 hash 不同（`1260393445` vs `259754191`）。根因是 **`windowCoverage()` 两形态口径分叉**（split 侧只能按 core 现有表算、full 侧含全量）；已由方案 C 消除——构建期预计算 `coverage.win` + split 优先读 `win[窗口]`（`9c5ff41` / `288061e`），五档数字两形态逐项相等。**测点差异的说明**：Frontend 报的 innerHTML 长度 50,286 与 Chief 实测 162,192 差 3.2 倍，属不同测点/渲染态，不作为证据；本项以数字证据结案。

*本文档不含任何 key 值；AA 探测只报槽位存在性、长度与响应头计数。*

