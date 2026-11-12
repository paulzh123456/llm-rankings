# 多源对照 · 页面与数据契约设计（2026-11-12，Architect 定稿 + 交付期修订）

- 范围：用户第 4 项「双源对照 → 多源对照」。Backend 按 §4 扩 `build_ui_data.py`，Frontend 按 §3 改页面；QA 按 §6 验收。
- 全部设计期数字来自今日实测：`archive/probe-multisource-2026-11-12.py`、`archive/probe-multisource-view-2026-11-12.py`、`archive/probe-multisource-boards-2026-11-12.py`（输出见 §2）。
- **⚠️ 数字口径分三层**：§2–§6 正文中的数字是**设计期基线**（归一化仅折叠 `:free`/`:batch` 时）；§8 是归一化加强后（日期快照/YYMM）的交付期值；**§9 是 R13 全量重抓后（2026-11-13）的当前权威值**——引用数字一律以 §9 为准，§2/§8 保留作演进证据。
- **不违反 ADR-001 §4**：ADR 说「OpenRouter 首期不进同基准配对」——本设计仍不做 OR 与 HF/LS 的同基准相关；OR 以**新视图**纳入，属于 ADR-001 留的「新 API/新视图」扩展点。

## 1. 结论先行

1. **页签改名**：zh「双源对照」→「多源对照」，en "Two-source Comparison" → "Multi-source Comparison"；**hash 保持 `#tab=cross`**（深链兼容）。
2. **三块内容**：A 三源覆盖度总览（诚实标注归一化启发式）；B 保留现有 HF×LS 15 组**同基准**配对与 Spearman（唯一允许算相关的区域）；C 新增「同一模型跨源表现」视图（240 个 ≥2 源模型，**只做覆盖/属性并列，不算相关、不合成排名**）。
3. **OR 不硬配对**：实测 OR 32 表 = 3 张 Artificial Analysis 指数 + 28 张 Design Arena Elo + 1 张价格目录；HF/LS 榜名中**无** AA/Design Arena/Website/Spreadsheet 同类基准（`SWE-Bench` 只出现在 HF/LS 侧，OR 无同基准表）。AA 指数与 HF 基准分、Design Arena Elo 与 LMArena WebDev 偏好分**评测方/口径都不同**，任何 Spearman 或「统一名次」都是伪结论——明确不做。
4. **单一归一化键**：扩展 `_norm_model()` 增加剥离 `:free`/`:batch` 端点变体（三源共用一把钥匙）。实测 HF/LS 表中含冒号变体的行 **0 条**，因此现有 15 组配对的匹配结果不变；OR 目录 469 个 slug 折叠为 380 个模型 key。

## 2. 实测数据（设计期基线，全部来自 ui/data.json，318 表；交付期值见 §8）

> 本节及 §3–§6 内出现的 883/326/380、157/160/149/113/240 等均为**归一化加强前**的设计期基线，仅用于说明设计推导；交付后归一化新增「日期快照后缀剥离（含 YYMM）」等规则，数值已变，**权威值以 §8 为准**。

| 口径 | HF | LS | OR |
|---|---:|---:|---:|
| 现有 `_norm_model`（未折叠变体） | 883 | 326 | 469 |
| 折叠 `:free`/`:batch` 后（本设计采用） | 883 | 326 | **380** |

- 交集（折叠后）：HF∩LS **157**、HF∩OR **160**、LS∩OR **149**、三源共同 **113**；≥2 源 **240**。
- 仅单源：HF 679 / LS 133 / OR 184。
- OR 目录 469 = 380 模型 + 89 个端点变体 slug；覆盖度面板须同时给出「模型数」与「目录条目数」，否则 469 会被误解为 469 个不同模型。
- 跨源视图字段可用性（≥2 源 240 个模型中）：有 OR 价格 **196**、有 AA 智能指数 **29**、有厂商信息 **240**（厂商归一化由 `meta.vendors` 提供，Backend 正在做）。
- 三源交集样例（按不同**榜数**，不是行数）：`claudeopus5` HF 120 榜 / LS 11 表 / OR 23 表；`claudefable5` 117/16/21。
- 名称格式实况：HF `zai-org/GLM-5.1`、LS `GLM-5.1`、OR `z-ai/glm-5.1` → 归一化后同为 `glm51`；但属**启发式匹配**，同名不同版本/量化可能误配、也可能漏配。页面必须写「归一化匹配到的模型」，**不得把「未匹配」表述成「没有该模型」**（QA 的硬性约束，已纳入 §6 验收）。

## 3. 页面设计（Frontend）

### A. 三源覆盖度总览（页首）
- 三个源卡片：HF 883 / LLM Stats 326 / OpenRouter 380 模型（OR 另注「目录 469 条目，含 89 个 :free/:batch 变体」）。
- 交集条：HF∩LS 157 / HF∩OR 160 / LS∩OR 149 / 三源共同 113；仅 HF 679 / 仅 LS 133 / 仅 OR 184。
- 口径说明（放「这个榜单在说什么？」式说明框，不在各卡片重复）：「模型名归一化 = 去 owner 前缀 / 去括号 / 折叠端点变体 / 忽略大小写与符号；属启发式匹配，未匹配不代表该源没有此模型；同名不同版本可能误配，详情表给出各源原始名可人工核对。」

### B. 同基准配对（HF × LLM Stats）
- 现有 15 组配对、Spearman ρ、逐模型 Δ名次 **保持原样**（唯一允许出现相关系数的区域），标题加「（同基准 · 仅 HF×LS）」避免用户误以为三源互相可比。
- 页内一句：「OpenRouter 无与 HF/LS 相同的基准表，故本节不纳入。」不与 A 的口径说明重复。

### C. 同一模型跨源表现（新视图）
- 数据：§4 的 `crosssource.models[]`（240 行，≥2 源）。
- **是并列属性表，不是排行榜**：列为 模型 / 厂商 / HF 上榜榜数 / LS 上榜表数 / OR 上榜表数 / OR 输入价(USD/1M) / 上下文长度 / AA 智能指数名次（或三指数各一列，有则填）。三个「榜数」列的列头写「含变体的不同榜数（去重）」，与 §4 的并集口径一致。
- 表头显式声明：「各列来自不同评测口径，量纲不同，**不可横向比较、不计算相关系数、不合成总分**」。
- **变体展开区**（QA 实测 105/240 个 key 含同源变体）：行内展开按源分组列出 `raw_names` 与 `variants` 计数，文案「同一基础模型的不同推理档/日期版本/端点变体合并为一行；榜数为含变体的不同榜去重计数」。此说明只放 C 区，不与 A 区的「启发式归一化/未匹配≠没有」重复。
- 交互：搜索框 + 过滤 chips（全部 / 仅三源 113 / 含 OpenRouter / 仅 HF×LS）；默认按「源数降序 → HF 榜数降序 → 模型名字典序」（Frontend 已按此实现，确认无误）；不提供跨列排序宣称「谁更强」。
- `raw_names` 契约形态 = 各源**字符串数组**（`{"hf":["..."],"ls":["..."],"or":["..."]}`）；Frontend 兼容对象/单串形态作为兜底，但 Backend 应输出数组。
- 三源交集 113 个模型足够撑起默认视图；表格分页或虚拟滚动由 Frontend 定（240 行不大）。

### D. OpenRouter 源说明卡（页尾）
- 列出 OR 提供的三类数据（AA 三指数 / Design Arena 28 榜 / 价格目录），各给一个跳转能力榜的入口；明确「这是目录与第三方聚合口径，不是 HF/LS 同基准」。
- 不做：OR 价格 × AA 指数的相关分析（属 OR 内部分析，用户没要求，避免扩面）；若将来要做再单独设计。

## 4. 数据契约（Backend，`build_ui_data.py` 的 `crosssource` 块）

```jsonc
{
  "pairs": [ /* 15 组不变；每组加 "sources": ["hf","ls"] */ ],
  "coverage": {
    "hf_models": 883, "ls_models": 326, "or_models": 380, "or_slugs": 469,
    "both": 157,            // 兼容旧键：HF∩LS
    "hf_or": 160, "ls_or": 149, "all_three": 113, "any_two": 240,
    "hf_only": 679, "ls_only": 133, "or_only": 184,
    "normalization": "strip owner / parentheses / :free:batch variants / non-alnum",
    "note": "启发式归一化匹配；未匹配 ≠ 该源无此模型", "note_en": "..."
  },
  "models": [               // 新：≥2 源，按不同「榜数」计数
    {
      "key": "claudeopus5",
      "name": "Claude Opus 5",             // 规范显示名：LS 裸名 > HF > OR（模型名属专有名词，EN 不翻译）
      "vendor": "anthropic",               // 由 meta.vendors 归一（供 Frontend 同公司同色）
      "sources": ["hf","ls","or"],
      "raw_names": {"hf":["..."], "ls":["..."], "or":["..."]},   // 各源原始名数组，行内展开核对
      "variants": {"hf": 1, "ls": 1, "or": 2},   // 各源被折叠的原始名个数
      "hf_boards": 120, "ls_boards": 11, "or_boards": 23,   // 含变体的不同表 id 并集（去重），不是行数
      "or_price": 2.5, "or_context": 1000000,
      "or_aa": {"intelligence": {"rank": 11, "score": 44.2},
                "coding": null, "agentic": null}
    }
  ],
  "note": "OR 以跨源模型视图纳入；仅 HF×LS 15 组同基准计算 Spearman。",
  "note_en": "...",
  "labels": { /* 新表头/说明的 zh/en 短串，进 EN 断言 */ }
}
```

规则：
1. `_norm_model()` 增加 `:free`/`:batch` 折叠（单点修改，现有配对结果不变——HF/LS 无冒号变体行，实测 0 条）。
2. `models[]` 只收录 ≥2 源；**榜数 = 该源内该 key 的所有变体出现过的不同表 id 并集（去重）**，不是行数、不是变体数、也不取「某一个变体」。理由：C 区问的是「这个基础模型在本源被多少张榜覆盖」，并集才是该问题的正确答案；同一张榜里 3 个变体仍只算 1 张。
   - **必须按 `t["id"]` 去重，不要用 `by_id` 的键计数**（Backend 首版踩坑实录）：`table_index()` 为 `official_*` / `arena_*` 额外注册了「去前缀别名」，同一张表对象在 `by_id` 里有两个 key，首版把 `gpt6luna` HF 算成 24 榜、`claudefable51` 232 榜（真值 11 / 113）。修复方式：遍历表对象按 `t["id"]` 收集唯一 id 再计数。将来新增任何别名注册时，榜数口径必须重验这 4 个抽查基准。
   - **抽查基准（Backend `b751d0e` 实跑对齐）**：`claudeopus5` 3/1/2 变体、HF 120 / LS 11 / OR 23 榜；`gpt6luna` 3/1/2、HF 11；`claudefable51` 2/1/2、HF 113；`gpt41` 2/1/2、HF 3。
   - **诚实展示规则（QA 2026-11-12 实测：240 个 ≥2 源 key 中 105 个含同源变体，占 43.8%）**：`variants:{hf,ls,or}` 给出各源折叠的原始名个数；表头/列头必须写「含变体的不同榜数（去重）」；行内展开按源分组列出 `raw_names` 并注明「同一基础模型的不同推理档/日期版本/端点变体合并为一行」。示例（`archive/probe-variants-2026-11-12.py`）：`gpt6luna` HF 3 个变体 / LS 1 / OR 2（含 `:batch`），HF 不同榜 11 张；`claudefable51` HF 2 / LS 1 / OR 2，HF 不同榜 113 张；`gpt41` HF 2（含日期版本）/ LS 1 / OR 2。
   - **不改归一化**：不把语义括号（`Max`/`High`/日期）加回 key——那会同时改变 157/160/149 与现有 15 组配对，返工面大；用上面的展示规则解决误解即可。
3. 厂商取 `meta.vendors` 归一化 id（Backend 本轮在做）；跨源 org 冲突时不裁决、把原始值放 `raw_names`/hover，不假装一致。
4. 所有新增短串进 `en_labels` 与构建期 EN 断言（非空 + 无 CJK）。**体积演进**：设计初估 +40–60KB → `b751d0e` 实测 2550KB → §8 交付期 2,814,274 B → **R13 全量重抓后 8,453,048 B（§9，当前）**。+104KB 阶段决策「保留 `raw_names` 全量」仍成立（可人工核对误配 > 体积）；但 **8.45MB 已越过本条设定的 >3.5MB 评估线**，评估结论与条件式方案见 §9.3（先实测首屏，再决定是否拆 `tables` 分块；`file://` 兼容与 PUBLIC_READONLY 白名单是硬约束）。
5. 旧 `note`「OpenRouter 首期不纳入（ADR-001 §4）」必须替换，避免与页面新内容自相矛盾。
6. **构建期断言（采纳 QA 建议，口径修正后）**——目标是把「别名重复计数」变成自动回归，而不是靠人记得复验：
   - **A1 重算对账**：从 `tables` 原始列表按 `t["id"]` 去重（**不经过 `by_id` 的别名键**）重算整套 `coverage`，与输出逐字段相等；这一步能自动抓住 `table_index()` 再注册别名导致的翻倍。
   - **A2 集合一致性**：`any_two == len(models)`、`all_three == |{len(sources)==3}|`、`hf_ls == |{"hf","ls"} ⊆ sources|`（`hf_or` / `ls_or` 同理）。注意 **`hf_models/ls_models/or_models/hf_only/ls_only/or_only` 不能从 `models[]` 推导**——`models[]` 只有 ≥2 源的行，单源模型不在其中；它们由 A1 的重算保证。
   - **A3 行级不变量**：每行 `variants{src} == len(raw_names[src])`；`0 ≤ {hf,ls,or}_boards ≤ 该源全量表数`（**全量口径**，不要写「窗口内表数」——`models[]`/`coverage` 与 md 同基线是全量，用窗口上界会在数据变旧时误判失败）。
   - **A4 抽查基准不写死进构建断言**：`claudeopus5 120/11/23`、`gpt6luna 11`、`claudefable51 113`、`gpt41 3` 是**当日数据的 QA 外部验收基线**，上游刷新后数值会合法变化；硬编码会让构建在数据更新后误报。A1 的逐行重算已等价提供「别名再注册立刻报错」的保护。

## 5. 明确不做（防止实现时跑偏）

- ❌ AA 智能/编码/Agentic 指数 vs HF 基准分 的 Spearman；❌ Design Arena Elo vs LMArena WebDev 偏好分配对；❌ 三源统一名次/综合分。
- ❌ 把「未匹配到的模型」写成「该源没有」；❌ 把 469 目录 slug 当成 469 个模型。
- ❌ 在 B 区混入 OR 数据；❌ 在 C 区出现相关系数、排名合成或「谁更强」结论。

## 6. 验收标准（QA）

> **执行时以 §9（R13 全量重抓后）的当前权威数字为准**；§8 为归一化加强后的上一版基线，本节数值为设计期基线。抽查基准的演进对应值见 §8 表与 §9.2。

1. 页签 zh/en 名称、README/报告中「双源对照」字样、「说明」文案全部改为多源口径；`#tab=cross` 深链仍可用。
2. 覆盖度 7 个数字与 §2 实测一致（含 `or_models=380` 与 `or_slugs=469` 的分列说明）；页面出现「启发式归一化 / 未匹配≠没有」说明。
3. B 区 15 组配对与改动前逐项一致（ρ 与逐模型 Δ 不变）；页面任何位置不出现 OR 与 HF/LS 的 Spearman。
4. C 区 240 行、三源过滤 113、无相关系数/合成排名；抽查 3 个模型的 `hf_boards` 与 data.js 逐表计数一致；`raw_names` 可展开核对。
   - **变体规则**（QA 实测 105/240 key 含同源变体）：`variants:{hf,ls,or}` 计数存在且与原始名个数一致；榜数列为「含变体的不同表 id 并集」——抽查 `claudeopus5`（3/1/2、HF 120 / LS 11 / OR 23）、`gpt6luna`（3/1/2、HF 11 榜）、`claudefable51`（2/1/2、HF 113 榜）、`gpt41`（2/1/2、HF 3 榜）；同一张榜内多変体只算 1 张，不按行/变体数计数，且**不得因 `table_index()` 别名重复计数**（§4 规则 2）。
   - 展开区按源分组列原始名并出现「变体合并为一行」说明；C 区不重复 A 区的归一化说明；15 组 HF×LS 配对结果不因本规则改变。
5. EN：新表头/说明/标签无 CJK（模型名等专有名词豁免），`assert_en_fields` 通过；console 0 error。
6. 回归：`--no-fetch` 幂等、`task_defs --verify` 50/50、窗口四档数字不变、csv 哈希不变。
7. **构建期断言**（§4 规则 6）：A1 按 `t["id"]` 重算 coverage 与输出相等（防别名翻倍）、A2 集合数与 `models[]` 一致、A3 `variants == len(raw_names)` 且榜数上界按**全量**表数；抽查 4 key 作为外部基线，不作为硬编码断言。

## 7. 风险

| # | 风险 | 缓解 |
|---|---|---|
| R1 | 归一化误配（同名不同版本/量化） | 详情给各源原始名；说明框标注启发式；不据此下「强弱」结论 |
| R2 | 覆盖度随数据刷新变化 | 全部数字在构建期从 `ui/data.json` 实算，禁止写死；QA 按当日实测对照 |
| R3 | `meta.vendors` 未就绪时 C 区厂商列缺失 | vendor 可空、降级显示原始 org；不与配色功能强耦合 |
| R4 | 旧文档/注释仍写「双源」 | 頁签、README、报告口径统一改；ADR-001 作为历史决策保留原文（其 §4 仍成立） |
| R5 | 归一化规则继续演进（日期快照、YYMM、新别名）导致覆盖数变化 | 构建期 `assert_norm_model_safe` + `assert_crosssource_consistent`（A1–A3）自动回归；文档数字以 §9.1 当前列为准，禁止把任何快照数字写进代码 |

## 8. 交付期修订（2026-11-12 22:50，阶段口径；现已被 §9 取代）

后续 QA/Backend 对归一化做了增强，`ui/data.json` 的 `crosssource` 实测值更新如下（本次通过 `uv run python` 直接读 `ui/data.json` 复核，非引用汇报）：

| 项 | 设计期基线（§2） | **交付期实测（权威）** |
|---|---:|---:|
| HF / LS / OR 模型数 | 883 / 326 / 380 | **862 / 322 / 369** |
| OR 目录 slug | 469 | **469**（369 模型 + 100 端点/日期变体） |
| HF∩LS / HF∩OR / LS∩OR | 157 / 160 / 149 | **165 / 159 / 151** |
| 三源共同 / ≥2 源 | 113 / 240 | **116 / 243** |
| 仅 HF / 仅 LS / 仅 OR | 679 / 133 / 184 | **654 / 122 / 175** |
| `models[]` 行数 | 240 | **243**（含变体者 111） |
| `data.js` 体积 | 2550KB | **2,814,274 B ≈ 2.75MB**（含后续归一化与断言改造） |

**归一化演进（QA R11 `42c6081` / Backend `b954dad`）**：
- 现规则 = 剥离 owner 前缀 / 推理档括号 / 端点变体（`:free`,`:batch`）/ **日期快照后缀**（`-1017`、`-20240620`、`-08-2024`、裸 4 位 MMDD **与 YYMM**）/ 非字母数字；`exp`/`preview` 线不剥，1–2 位尾号不剥。
- 合并实证：**33 组 / 75 旧 key**（27 组 MMDD+长日期 + 6 组 YYMM 吸收 8 个后缀 key），64 组「1–2 位尾号若剥就误合」→ 0 误合；JS `normModel()` 与 Python `norm_model()` 对 **1755 个原始名 0 处不一致**。
- 构建期 `assert_norm_model_safe` 已补 YYMM 覆盖（`len(tok)==8 or is_date_suffix_4(tok)`，`NORM_REGRESSION` 19→21 样例），修复了「只认 MMDD 导致漏报」的虚假安心；`assert_crosssource_consistent` 实现 §4 规则 6 的 A1（按 `t["id"]` 重算 coverage）/ A2（集合一致性）/ A3（`variants == len(raw_names)`、榜数 ≤ 全量表数）。

**交付实现的字段差异（已由 QA 验收，Frontend 按此消费）**：
- `models[]` 行**没有 `key` 字段**，以 `model`（显示名）为主标识；`sources` 值为 `["hf","llmstats","openrouter"]`（非 §4 示例的 `ls/or` 缩写）；另有 `n_sources`。
- 价格/上下文字段为 `price_input` / `price_output` / `context_length`；AA 为平铺 `aa_intelligence` / `aa_coding` / `aa_agentic`（分值）；`raw_names` 与 `variants` 按契约输出。
- `coverage` 交集键以 `hf_ls / hf_or / ls_or` 命名（不是示例中的 `both`）；带 `normalization` / `normalization_en` 双语说明。

**四个抽查基准的交付期对应值**（按 `model` 定位，抽查值仍**不写进构建断言**——见 §4 规则 6 A4）：

| 设计期 key | 交付期显示行 | 变体 | 榜数 HF/LS/OR |
|---|---|---|---|
| `claudeopus5` | `Claude Opus 5 (High)` | 3/1/2 | **120 / 11 / 23** |
| `gpt6luna` | `GPT-6 Luna (Low)` | 3/1/2 | **11 / 1 / 2** |
| `claudefable51` | `Claude Fable 5.1 (High)` | 2/1/2 | **113 / 7 / 19** |
| `gpt41` | `GPT-4.1`（日期快照合并后；另有 mini/nano 行） | 4/1/2 | **6 / 3 / 1**（设计期基线 3 已随归一化演进变化，勿再用作硬断言） |

**验收结论**：QA R11 `42c6081` 记录「YYMM 残余扫描未覆盖」为 Fail(Major)，Backend `b954dad` 修复后断言通过、输出哈希零变化；`--verify` 50/50、`build_report --check` exit 0、`--no-fetch` 双跑 4 产物 SHA256 全 SAME。本设计文档据此更新并提交，工作区不留 `M`。

## 9. R13 全量重抓后（2026-11-13，**当前权威**）

Backend `02bfce2`（首次全量）→ `4d39fc0`（补修 7 张被自身切片的表后二次重抓）；QA `docs/QA-R13c-2026-11-13.md` 独立复核通过。数字由 Architect 直接读 `ui/data.json` / `ui/data.js` 复核（`archive/probe-data-size-2026-11-13.py`、`archive/probe-core-rows-split-2026-11-13.py`），非引用汇报。

### 9.1 规模与覆盖度（三阶段）

| 项 | §8 Top30 时代 | R13 首次全量 | **R13c 当前权威（`4d39fc0`）** |
|---|---:|---:|---:|
| raw 表数 / 行数 | 318 / 8,764 | 318 / 38,643 | **318 / 39,621** |
| 恰好 30 行的表 | 234 | 13 | **6**（QA 逐张取证：audio 快照 3、rh_* 源结构 2、openvlm 停更 1） |
| 能力模型 / `model_stats.models` / price_only | 1,027 / 1,194 / 167 | 1,577 / 1,698 / 121 | **2,010 / 2,130 / 120** |
| `meta.stats.n_models` | 1,755 | 2,494 | **3,018** |
| HF / LS / OR 模型数 | 862 / 322 / 369 | 1,400 / 387 / 367 | **1,844 / 387 / 367** |
| OR 目录 slug | 469 | 468 | **468** |
| HF∩LS / HF∩OR / LS∩OR | 165 / 159 / 151 | 242 / 193 / 167 | **253 / 195 / 167** |
| 三源共同 / ≥2 源（C 区行数） | 116 / 243 | 146 / 310 | **147 / 321** |
| 仅 HF / 仅 LS / 仅 OR | 654 / 122 / 175 | 1,111 / 124 / 153 | **1,543 / 114 / 152** |
| 窗口 3 个月 | 308 / 8,530 | 308 / 38,401 | **308 表 / 39,048 行**（表数不变） |
| `data.js` / `data.json` | 2.81MB / — | 8,453,048 / 8,452,953 B | **8,641,569 B / 8,641,472 B（≈8.24 MiB，hash `27B0068BE63E`）** |

- `crosssource.models[]` **321 行**；`model_stats.tasks.defs` **50 条**，`models[]` 中带 `t` 任务行的 **267** 个（QA R13c 与 `compute_task` 0 差异）。
- `failed_sources` 仍 17；official 7 个 dataset 拉取失败入库说明；LLM Stats `rankings` 上限 50、`scores` 已翻页取全（cap 5000）；OR AA/DA 受目录可得范围限制。
- 构建期全断言（归一化 / crosssource A1–A3 / model_stats / `n==不同榜数` / EN）通过；`--verify` 50/50、`build_report --check` exit 0、全链两跑幂等（`27B0068BE63E` 不变；QA R13c 证据）。

### 9.2 抽查基准（口径不变，数值随数据刷新变化）

§4 规则 6 A4 的结论继续有效：**抽查值只是外部验收基线，不写进构建断言**；R13 后应按 `model` 显示名重新定位并由 QA 独立复算，不得沿用 §8 的 120/11/23、11、113、6 等旧值。别名防翻倍仍由 `assert_crosssource_consistent` A1 的按 `t["id"]` 重算兜住。

### 9.3 体积决策（gzip 必要但不充分 → 分片为云端硬前置）

**实测事实（QA/DevOps 更正后）**：本地 `data.js` 8,641,569 B 无 `Content-Encoding`；QA 早报的「252KB」是 `index.html` 的 navigation transferSize，误当 data.js，已更正。`gzip -9` → **1,770,583 B（20.5%）**，`index.html` 251,797→76,151 B。按云端实测 0.26MB/s：裸传 ≈33s、gzip 后仍 ≈6.9s，**均不满足 <2s**。本地 localhost 快（load 456ms、data.js 225ms）与 `file://` Node 代理解析 402ms 只说明本地可接受，**不能作云端证据**。

**Chief 定案**：gzip 现在落地（`serve_ui.py::_file`，默认/只读模式一致，预压缩缓存 + `Vary`/ETag/正确 `Content-Length`）；分片/懒加载列为**用户批准同步云端前必须完成**的前置项，不做「不拆只记录」假设。

**分片方案（按单表，不按分组——实测后修正 §9 初版）**：
- 体积构成：`tables[].rows` 是 8.64MB 的主体；`meta/tasks/routes/headlines/crosssource` 加 **tables 元数据（去 rows）** = **1,596,548 B / gzip 285,667 B**；单表 rows 最大 **88,270 B**（`openrouter_price_catalog`）、中位 **12,293 B**，318 表合计 7,042,380 B。
- 关键依据：**能力榜一次只渲染一张表**；任务榜/模型查询/多源对照所需数据已在构建期预计算进 `meta.model_stats` / `tasks` / `crosssource`，不需要 `tables[].rows`。因此按**单表**懒加载即可，首屏 = core（gzip 285,667 B）+ 1 张表 rows（最大 88,270 B，gzip 后更小）≈ **<0.4MB → 按 0.26MB/s ≈1.4s，达 <2s**；按组切分仍会让首屏背 1.16MB（arena-text 组 gzip），故不采用。
- 形态：`ui/data/rows/<table-id>.js` 内容为 `window.__LLM_ROWS__["<id>"]=[...]`；**动态 `<script>` 注入**，不用 `fetch`（`file://` 禁 fetch，script 两模式都可用）；URL 用**相对路径**（Funnel 子路径 `/llm-rankings/` 下可解析，别写 `/data/...`）；加载后仍回填 `window.__LLM_DATA__.tables[].rows`，Frontend 消费形状不变；加载中的表显示占位，已加载表内存缓存。
- 不做：不回退 `--top 0`、不删 `raw_names`、不把全量行搬服务端接口（破坏离线与既有生成契约）、不引入前端框架/打包器。

### 9.4 上云前置任务清单（Architect 与 DevOps 对齐，Chief 批准后执行）

| # | 任务 | owner | 验收标准 |
|---|---|---|---|
| 1 | `serve_ui.py` gzip（现在做，本地先行） | DevOps | `data.js`/`data.json`/`index.html` 在 `Accept-Encoding: gzip` 下返回 `Content-Encoding: gzip`、解码哈希与原文一致、无 gzip 客户端仍得原文、默认与 `PUBLIC_READONLY` 两模式一致、console 0 error；变更提交但**不重建云端镜像** |
| 2 | chunk 构建产物 | Backend | `build_ui_data.py` 输出 core `data.js`（无 rows）+ 318 个 `ui/data/rows/<id>.js`；`--no-fetch` 双跑**全部产物**逐字节相同；`--verify` 50/50、全断言不过不改数据语义 |
| 3 | 前端懒加载器 | Frontend | 选表→注入对应 script→渲染；深链直达、窗口切换、模型查询/多源对照/任务页不回归；`file://` 与 HTTP 双通道实测；console 0 error |
| 4 | 服务与公开面白名单 | Backend（serve_ui）+ Architect（安全文档复核） | 正向白名单追加 `data/rows/*.js`（前缀 + `relative_to` 防穿越）；`docs/DEPLOY-CLOUD-security.md` §3.3 与 `docs/DEPLOY-CLOUD-plan.md` §3 同步；gzip 分支覆盖新 `.js` chunk；PUBLIC_READONLY 行为矩阵不变 |
| 5 | 镜像与发布 | DevOps | `COPY . /app` 与 bind mount 覆盖 `ui/data/`；镜像传输仍走本机构 build→save→scp→load（服务器不 --build）；容器内 `source_registry.py` 自检 8 组；不碰 tmeet-ui 8787 / dsh-web 3080 |
| 6 | 验收与门槛 | QA + Chief | 云端 Funnel **实测首屏 <2s**（资源级 timing，含 core + 首表 chunk，gzip 生效）；HTTP/`file://` 双通道功能回归；「用户批准同步」为执行闸门，未批准前云端维持旧镜像、不宣称达标 |

**回滚**：分片是新增构建产物，`git reset --hard` 到分片前提交即回单文件；`raw/` 全量数据不受任何分片影响（窗口仍是派生视图，ADR-002 不变）。gzip 是服务端可选优化，关闭 `Accept-Encoding` 即回原字节流。
