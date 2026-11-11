# ADR-001：可插拔多数据源契约 + OpenRouter 数据源

- 状态：已接受（2026-11-11，阶段 1 产出；实现于阶段 2）
- 决策人：Architect（方案）；实现 owner 与排期由 Chief 定
- 输入：`docs/AUDIT-2026-11-11.md`（审计发现 M1–M4 为本 ADR 的直接动机）

---

## 1. Context

llm-rankings 目前有 7 个数据分组（HF 6 组 + LLM Stats 1 组），链路为：
`fetcher（PEP 723 单文件脚本）→ raw/<group>.json → build_report / build_ui_data → 报告 md + csv/ + ui/data.js`。

审计确认该链路功能健康（无 Blocker），但**新增一个数据源需要修改 4+ 个文件**（refresh_data.FETCHERS、serve_ui.ALLOWED_GROUPS、build_report.GROUP_ORDER、build_ui_data.GROUP_ORDER+EXTRA_KEEP，外加 README），分组清单四处硬编码、无单一真源（审计 M1）。用户需求：把数据源架构扩展为可插拔多源，并新增 OpenRouter 源（`OPENROUTER_API_KEY` 只从 `D:\Donald\AI-projects\AI-settings\secrets\secrets.env` 或环境变量读取，任何输出不得含 key 值）。

约束（不可破坏的既有事实）：
- `ui/data.js`、`raw/`、`csv/` 的生成模式与消费契约不变（追加式扩展，不改现有 7 组的 category_id、文件名与字段）；
- Docker 部署（bind mount + 一键更新回写宿主机）不变；
- Python 一律 PEP 723 单文件 + `uv run`，不引入共享包/解释器路径；
- 机密纪律：key 不进项目文件、日志、git、UI 数据、报告。

## 2. Options

**问题 A：多源注册机制**

| 方案 | 说明 | 评估 |
|---|---|---|
| A1 保持现状+文档化 | 把「加源要改哪 5 处」写成 checklist | 零风险但不解决漂移（M1/M2 必然复发）；与「可插拔」诉求不符 |
| A2 **单一注册表模块** | 新增 `source_registry.py` 作为唯一分组真源（id/标题/短名/fetcher 路径/超时/UI 白名单/extra 白名单），4 个消费方全部 import | 改动集中、行为不变、可测试；fetcher 仍为独立脚本（契约在文件级 schema） |
| A3 插件协议（entry-point/importlib 自动发现） | fetcher 自描述、注册表自动发现 | 过度设计：fetcher 是跨进程 `uv run` 的独立脚本，无共享 runtime；自动发现反而引入隐式行为 |

**选 A2**。A3 在本项目形态下没有收益（fetcher 之间无代码复用需求），且隐式发现与「raw/ 溯源层、显式白名单」的安全设计冲突。

**问题 B：OpenRouter 取数面**

实测（2026-11-11，见审计 §4）：

| 候选 | 实测结果 | 评估 |
|---|---|---|
| B1 `/api/v1/models`（公开，469 模型） | ✅ 200；pricing/context_length 100% 覆盖；262/469 带 `benchmarks`（Artificial Analysis 三指数 + Design Arena elo/win_rate/rank） | **主取数面**：一次请求拿到价格×能力目录 + 两套第三方基准聚合 |
| B2 `/api/v1/auth/key` | ✅ 200（key 有效） | 仅作刷新前健康检查 |
| B3 爬 `openrouter.ai/rankings` 网页 | 1.5 MB HTML、无结构化契约 | **否决**：脆弱、无 API 契约、体积大；OpenRouter 用量/评分类数据无官方 API（`/api/v1/rankings` 404） |
| B4 `?category=<x>` featured 列表 | 20 条/类，顺序**非**分数/价格排序（实测 #6 int=34.6 在 #10 int=59.1 之前） | **否决其作为「排名」**：顺序是策展结果，无公开排序依据；把顺序当 rank 违反本项目「rank 一律采用榜单自身 rank」的铁律 |

**选 B1（+B2 健康检查）**。OpenRouter 源定位为「第三数据源：价格 × 能力 × Arena Elo」，与 HF（官方基准/人类偏好）、LLM Stats（TrueSkill 跨榜综合）三者口径互异、互为补充。

## 3. Decision

### 3.1 数据源插件契约（两层）

**第一层 · 文件级契约（fetcher 的输出，即 `raw/<group>.json`）**——沿用现有 schema 并显式固化：

```jsonc
{
  "group": "<group-id>",                  // 与文件名一致
  "generated_at": "2026-11-11T17:00:00+08:00",
  "source": "人类可读来源说明",
  "transport": { ... },                    // 可选：传输方式、请求计数等取证信息
  "tables": [ /* Table */ ],
  "failed_sources": [ { "name", "url", "reason" } ]
}
```

Table（必填字段 = build_report.py:64-65 现行 REQUIRED_TABLE_KEYS）：
`category_id`（全局唯一，推荐 `<group>_<类别>` 前缀）、`category_name`、`source_name`、`source_url`、`metric`（含方向说明，如「越低越好」）、`as_of`（YYYY-MM-DD 或 null）、`rows[]`（`rank`（整数、榜内唯一）/`model`/`organization?`/`score?`/`extra?`）、`notes?`（口径/去重/行数说明，长表必备）。

**第二层 · 注册级契约（`source_registry.py`，新增单一真源）**：

```python
SOURCES = [
    SourceSpec(
        id="openrouter",                  # = raw 文件名 = CSV 前缀前段
        title="七、OpenRouter 第三数据源（价格 × 能力 × Arena）",
        short="OpenRouter",               # UI 分组下拉短名
        fetcher="fetchers/fetch_openrouter.py",   # None = 快照组（audio 模式）
        timeout=120,                      # refresh_data 超时
        in_default_refresh=True,          # 进 DEFAULT_GROUPS
        ui_allowed=True,                  # serve_ui 一键更新白名单
        extra_keep={"completion_price", "context_length", ...},  # data.js 的 extra 白名单
        dynamic_title=None,               # 可选回调：标题里带表数（M2 的根治法）
    ),
    ...
]
```

- 四个消费方改造为**只从 registry 取数**：`refresh_data.py`（FETCHERS/DEFAULT_GROUPS）、`ui/serve_ui.py`（ALLOWED_GROUPS）、`build_report.py`（GROUP_ORDER）、`build_ui_data.py`（GROUP_ORDER/EXTRA_KEEP）。
- 行为保持：构建层仍以 `raw/*.json` glob 自动发现分组（缺失组→「未交付分组」警告），registry 只管顺序/白名单/元数据——**数据存在性以 raw 为准，展示属性以 registry 为准**。
- registry 自带自检函数（`python source_registry.py` 打印注册表 + raw 落盘状态对照），供 QA 验收。

### 3.2 OpenRouter 源设计（`fetchers/fetch_openrouter.py`）

**分组**：`openrouter`（第 8 组）；CSV 前缀 `openrouter__`；raw 文件 `raw/openrouter.json`；追加式，不动现有 7 组。

**取数**（1–2 个请求，全部 stdlib）：
1. `GET /api/v1/models`（公开，无需 key）→ 469 模型全量目录；
2. 若 `OPENROUTER_API_KEY` 存在（解析顺序：环境变量 → `<项目>/../../AI-settings/secrets/secrets.env`，同 fetch_llmstats 惯例）：先 `GET /api/v1/auth/key` 做健康检查，把 `usage/limit/is_free_tier` 写入 `transport`（**绝不写 key 本体**）；key 缺失时目录仍可取，记 warn「key 未验证」。

**产出 32 张表（三类）**：

| 类别 | 表 | 行数 | 排序/rank 依据 | score | metric |
|---|---|---|---|---|---|
| A 价格目录 | `openrouter_price_catalog`（1 张） | 全量（469，随目录漂移） | 按 `pricing.prompt` 升序；并列（`:free` 全 0）按 id 字典序稳定排序，rank 1..N 唯一递增 | 输入价（USD/1M tokens，`prompt*1e6` 保留 6 位） | 「OpenRouter 目录 · 输入价 USD/1M tokens，**越低越好**；免费模型为 0」 |
| B AA 指数 | `openrouter_aa_intelligence` / `_coding` / `_agentic`（3 张） | Top 30 | 按 `benchmarks.artificial_analysis.<index>` 降序（去 null） | 指数值 | 「Artificial Analysis 指数（经 OpenRouter 目录聚合，越高越好）」 |
| C Design Arena | `openrouter_design_arena_<arena>_<category>`（28 张：29 组合中模型数 ≥5 者；<5 跳过并记入 failed_sources 备查） | Top 30（不足则全量） | **用源方显式 `rank` 字段**（实测存在且为榜内唯一名次）；按 rank 升序 | `elo` | 「Design Arena Elo（经 OpenRouter 目录聚合，越高越好）」 |

**字段映射**（OpenRouter → 本项目 row schema）：

| 本项目字段 | OpenRouter 来源（A/B/C 通用标注） |
|---|---|
| `model` | A/B/C：`id`（含 `:free` 后缀原样保留，OpenRouter 目录主键） |
| `organization` | `id` 的 owner 段（`org/model` → `org`） |
| `rank` | A：价格排序序号；B：指数降序序号；C：源方 `design_arena[].rank` |
| `score` | A：`pricing.prompt`×1e6；B：AA 指数；C：`elo` |
| `extra.completion_price` | `pricing.completion`×1e6（USD/1M） |
| `extra.context_length` | `context_length` |
| `extra.modalities` | `architecture.input_modalities + output_modalities`（逗号连接） |
| `extra.free` | pricing.prompt/completion 均 == 0 |
| `extra.aa_intelligence` | `benchmarks.artificial_analysis.intelligence_index`（可 null） |
| `extra.win_rate` | 仅 C：`design_arena[].win_rate` |
| `extra.knowledge_cutoff` | `knowledge_cutoff`（registry 的 extra_keep 决定是否进 data.js） |
| `as_of` | 源无逐表日期 → 取抓取日（`generated_at` 的日期），notes 注明「源方未提供逐榜日期，as_of=目录抓取日」 |
| `notes` | 每表注明：口径（Artificial Analysis / Design Arena 属第三方聚合，非 OpenRouter 自评测）；原始条数/去重规则；组合数门槛（≥5）；transport=rest |

**缓存与刷新**：
- 无页游标、单请求 → 不需要 `--resume`；支持 `--dry-run`（打印端点计划）与 `--top N`（默认 30）；
- 注册 `timeout=120`、`in_default_refresh=True`（每次一键更新 +1 请求、秒级完成，额度无压力）；
- `?category=` featured 列表**不落任何表**（B4 否决），模型所属 category 不采集（如后续要，作为 catalog 的 extra 增强另议）。

**失败降级**（与现有组语义一致）：
- 目录请求失败（网络/5xx/超时）→ 不写 raw，refresh 记 warn，**保留旧快照**，其余 7 组不受影响；
- `benchmarks` 缺失的模型 → 只影响 B/C 类表（该模型不出现在指数/Arena 榜），A 类目录仍全量；
- auth/key 失败 → 仅降级「健康检查」，不阻断目录取数（目录公开）；
- 429/超时重试：沿用 fetch_llmstats 的退避模式（≤4 次）。

## 4. Tradeoffs

- **不爬 rankings 网页**：放弃了「用户调用量/评分类」维度，换取稳定契约。OpenRouter 无官方 rankings API（404 已实测），爬 1.5MB HTML 无版本保障。若未来官方出 API，registry 加一行 + 新 fetcher 即可（本 ADR 的插件契约正是为此留的门）。
- **A2 而非 A3**：注册表仍是「改一处代码」而非「零改动插拔」，换取显式、可审、零隐式发现。以本项目 8 个源的规模，这是正确取舍。
- **价格表 rank 的诚实性**：价格「榜」的 rank 是我们排序的（源方无价格榜）。notes 与 metric 已明确声明排序键，符合「不发明数据」原则；UI 需以「目录排序」心智展示（Frontend 要点 §5.3）。
- **第三套口径进入项目**：AA 指数/Design Arena 是 OpenRouter 聚合的第三方数据（与 HF 官方榜、LLM Stats 自报分并存）。靠 notes/口径标注管理可比性风险，不与既有组混排、不进 CROSS_PAIRS（首期零对照配对）。

## 5. Risks 与缓解

| # | 风险 | 缓解 |
|---|---|---|
| R1 | OpenRouter `benchmarks` 结构变更（字段改名/加源） | fetcher 对缺失字段容错（None→跳行），B/C 类表可整类缺失而 A 类目录不受影响；notes 记录原始条数便于 QA 对账 |
| R2 | design_arena 出现近重名组合（实测 `agenticslides` 家族 4 个 slug：`agenticslides`、`agenticslides(html)`、`agenticslides(python-pptx)`、`agentichtmlslides` 各 15 模型） | 如实收录（不发明合并规则），category_id 做 slug 消毒（非 `[a-z0-9_]` → `_`），notes 标注重名家族；Reviewer 阶段复核是否需要人工归并 |
| R3 | 价格字符串→浮点转换精度 | 统一 `Decimal`→float、score 保留 6 位；测试对账 3 个已知样例（探测输出中的 baidu/ernie-light、google/gemini-4-carbon） |
| R4 | 469 模型全量目录使 data.js 变大（现 1.7 MB） | 估算增量 ≈ 469×(少量 extra) + 31×30 行 ≈ 0.2–0.3 MB，可接受；EXTRA_KEEP 白名单控制字段数；如超预期，QA 报数再议 |
| R5 | key 泄漏面扩大 | 唯一新入口 fetch_openrouter.py；resolve 顺序=env→secrets.env；任何打印仅出现「来源+长度」；Reviewer 审计 diff；QA grep 复查 |
| R6 | verify_sample 对实时源永远 FAIL（审计 M3） | S4 切片同批改造：结构一致（模型/rank）与分数漂移分报，QA 才有可用门禁 |

## 6. 实施切片与 owner 建议

| 切片 | 内容 | owner | 验收 |
|---|---|---|---|
| S1 注册表收敛 | `source_registry.py` + 4 个消费方改造 + M2 量级数字动态化 | Backend | `uv run refresh_data.py --no-fetch` 输出与改造前逐字节等价（除时间戳）；`uv run python source_registry.py` 自检 8 组全绿；UI 冒烟 8 组下拉 |
| S2 OpenRouter fetcher | `fetchers/fetch_openrouter.py` + `raw/openrouter.json` | Backend | 实际运行产出 32±N 张表（N=组合数漂移）；`build_report --check` 通过；表数/条数/榜首与探测记录一致；输出无 key 值 |
| S3 构建链与呈现 | rebuild 全链 + `openrouter__` CSV + 报告「七、」章节 + README 更新（285→317 动态计数）+ UI 分组展示 | Backend（脚本/md）+ Frontend（UI 核对） | 8 组 317 张表出现在报告/CSV/data.js；Docker 重建后 UI 正常；深链/筛选/模型查询对新组可用 |
| S4 校验工具改造 | verify_sample 漂移分报（审计 M3） | Backend 实现 / QA 验收 | 对 2026-11-06 快照重跑：结构一致项 PASS、分数漂移单独报告不判 FAIL |

**QA 总验收（阶段 4 输入）**：S1–S4 全部以真实命令+输出为证；`grep -r "sk-or-v1-|OPENROUTER_API_KEY=" raw/ csv/ ui/ docs/` 零命中（等号形式排除 registry 里的变量名引用）；Docker `compose up -d --build` 后一键更新含 openrouter 分组。

**回滚**：实现前打 tag `v2.1.0`（当前基线+审计文档）。任何切片失败：`git reset --hard v2.1.0`；`raw/openrouter.json` 为独立新文件，删除不影响其余 7 组（追加式设计的验证点）。

## 7. 给 Backend / Frontend 的契约要点（摘要）

**Backend**：
1. 一切分组元数据改 `source_registry.py`，禁止再往 FETCHERS/ALLOWED_GROUPS/GROUP_ORDER 里手写新组；
2. fetcher 输出必须过 `REQUIRED_TABLE_KEYS`（category_id/category_name/source_name/source_url/metric/rows + row 的 rank/model）；category_id 全局唯一、`openrouter_` 前缀；
3. rank 永远来自源方字段或声明过的排序键，禁止用响应顺序当排名（B4 教训）；
4. 机密：只 env/secrets.env 读取，打印仅「来源+长度」。

**Frontend**：
1. 分组下拉 7→8 由 data.js 驱动自动生效，核对短名/顺序/深链兼容；
2. 价格表 metric 为「越低越好」——确认 UI 的低分优标记/排序提示在该表生效，不误导为「分数越高越好」；
3. `EXTRA_KEEP["openrouter"]` 建议保留：completion_price、context_length、modalities、free、aa_intelligence、win_rate、knowledge_cutoff（最终以 registry 为准）；
4. 「数据总览/双源对照」页文案需容纳三源（对照页首期不加 OpenRouter 配对，但「数据源清单」要列它）。

---

## 8. 实现期勘误（2026-11-11，Architect 确认）

实现阶段（阶段 2，commit `f4eee62`）发现原设计两处与实测不符，Backend 按项目既有约定处理，架构侧核验数据后**确认采纳**，本节为正式修订：

1. **Design Arena 源方 `rank` 存在并列**（实测 `models/website`：rank 序列 1,2,3,3,4,4,5,6,6…，并列来自 `:batch` 等变体共享名次）。原 §3.2「实测存在且为榜内唯一名次」表述有误。修订：C 类表 `rank` = 按源方 rank 升序的位次 1..N（并列时按 model id 稳定排序），源方原始名次原样存 `extra.source_rank`，notes 记录「N 行对应 M 个不同源方名次」——与 `fetch_official_bench.py`/`collect_code_bench.py` 的既有 `source_rank` 约定一致。**排序仍完全由源方 rank 决定，响应顺序零参与**（B4 红线未破）。
   - 核验证据：`raw/openrouter.json` `openrouter_design_arena_models_website` 前 12 行 rank/source_rank 逐行对照（3,3 / 4,4 / 6,6 成对出现，source_rank 原样保留）。
2. **8 个路由模型的 `pricing.prompt = -1` 是「动态计价」哨兵**（`openrouter/auto`、`fusion`、`nvidia/switchyard` 等），非价格。原 §3.2 字段映射未预见。修订：这类模型 score 置空（null）、排表末尾、`extra.dynamic_pricing=true`，notes 说明不为其编造价格名次。
   - 核验证据：`openrouter_price_catalog` 末 8 行 rank 462–469、score=null、dyn=True；正价排序不受污染。
3. **`extra.modalities` 连接展示**：输入+输出模态逗号拼接（如文本模型 `text,text`）——本期接受（不引入推算），可选优化「`in→out`」记入 backlog，非阻塞。

*本 ADR 基于的 OpenRouter 实测记录见 `docs/AUDIT-2026-11-11.md` §4（探测日期 2026-11-11；端点行为可能演进，实现阶段以 fetcher 实跑为准）。*
