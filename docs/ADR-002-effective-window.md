# ADR-002：时间窗口「有效数据基础」契约

- 状态：已接受（2026-11-11，阶段 1 产出；实现于阶段 2）
- 决策人：Architect；实现 owner 由 Chief 派
- 依据：`docs/PROBE-2026-11-11-window.md`（全部结论有实测支撑）

## 1. Context

用户需求：引入用户可选的时间段变量（默认 3 个月，可设「全部」），在全量数据基础上筛选出窗口期内更新过的数据作为**项目有效数据基础**，所有筛选/排序/UI/报告/派工均基于该基础；同步二次审计并处置 backlog。

探测事实（PROBE §1–§3）：as_of 为**表级**字段、覆盖 316/317；行级日期不成规模且会破坏 Top30 名次语义；默认 3 个月剔除的 10 张表与 README 已知停更榜完全重合；派生视图当前全在窗口内。另发现 Major：派工 ROUTES 在 build_routing（40）与 build_ui_data（37）双份漂移，UI 缺 3 行 LLM Stats 派工。

硬约束：**窗口是派生视图**——raw/、csv/ 全量保留，禁止删除或改写原始数据（用户规则）；不破坏 data.js/raw/csv 生成模式与 Docker 部署。

## 2. Decision

### 2.1 窗口语义（表级）

- **有效数据基础** = `as_of ∈ [cutoff, 视图当日]` 的表集合；`cutoff = 当日 − N 个月`（日历月减法，如 2026-11-11 − 3m = 2026-08-11）。
- **无日期/不可解析日期的表**（当前 1 张：openvlm，且因斜杠格式被判 null——b7 修复后归为 2025-04-16）：窗口视图内**剔除并计数**，明确提示「无日期 N 张，切换『全部』查看」。保守剔除而非保留：用户意图是排除未更新数据，无日期无法证明新鲜。
- **表级而非行级**：一表要么整表在基础内、要么整表在外。理由：rank 是位置语义，部分行过滤摧毁榜单定义；行级日期仅 llm-stats 一组成规模（1133/2003 行）。
- 口径备注（写入 UI/报告脚注）：openrouter 组的 as_of=抓取日（源方无逐榜日期，ADR-001 既有口径），该组「刷新即新鲜」为已知限制。
- 「全部」= 不过滤（N=∞），任何时候可切换回退。

### 2.2 默认值与档位

- **默认 3 个月**。档位：`1 / 3 / 6 / 12 / 全部` + 自定义输入（1–36 任意整数月）。
- 窗口选择是**视图期状态**：UI 存 `localStorage["hfui.win"]`（随既有 hfui.cap 机制）；md 报告是**构建期参数**（锚定构建日）。

### 2.3 UI 契约（Frontend）

**数据侧（Backend，build_ui_data.py）**：
- `meta.window = { "default_months": 3, "options": [1, 3, 6, 12, "all"], "basis": "table-level as_of", "note": "openrouter 组 as_of=抓取日…" }`；`tables[]` 结构不变（as_of 已在）；`routes/tasks/crosssource` 保留全量预计算（窗口过滤在客户端做）。
- `stale/stale_days` 保留构建期值（md 报告用），UI 在视图期用 as_of 重算显示（陈旧判定>180 天，口径不变）。

**交互契约**：
- 全局窗口选择器（顶栏，六个 tab 共用）：档位 chips + 自定义数字输入；切换即时重渲染，写入 hash 与 localStorage。
- **深链**：`#win=3`（月数）/ `#win=all`，与既有 `#tab=…&id=…` 组合（`#tab=cap&id=…&win=3`）。hash 有 win 时覆盖 localStorage。分享链接即分享窗口视角。
- 各 tab 行为（共同原则：**窗口外数据不静默消失，一律计数提示**）：
  | Tab | 行为 |
  |---|---|
  | 能力榜 | 榜单下拉只列窗口内表；页头显示「有效基础 N 表 / M 条 · 窗口外 X 张（切『全部』查看）」；深链指向窗口外表 → 显示横幅「该榜在当前窗口外（数据日期 …）」并提供一键切全部，不 404 |
  | 任务 Top10 | 用窗口内 boards **客户端重算**（算法=build_task_matrix：模型在窗口内榜的平均名次，≥2 榜门槛）；某任务窗口内 boards<2 → 该任务显示「窗口内证据不足」状态并列出缺失榜 |
  | 派工速查 | 每行按其引用榜 as_of 过滤；窗口外行收入折叠区「窗口外的 N 条（含数据日期）」，默认收起；不静默删除 |
  | 双源对照 | pair 需**双板**都在窗口内才显示；页头注明「窗口内 X/15 组可对照」；X=0 → 显式「窗口内无对照」面板 |
  | 模型查询 | 上榜次数/名次统计基于窗口内表；另示「另有 X 次上榜在窗口外」；查询匹配用归一化模型名（b10） |
  | 总览 | 各统计（分组表数/条目/陈旧数）按窗口内重算；新增「有效基础摘要」行（N 表/M 条/窗口外 X 张/无日期 Y 张）与窗口说明 |
- 一键更新弹窗不变（取数永远全量）；更新完成刷新后保持当前窗口选择。

### 2.4 CLI / 报告契约（Backend）

- `build_report.py`、`build_routing.py`、`build_task_matrix.py` 增加 `--window-months N`（默认 **3**；`0` 或 `all` = 不过滤）。
- 报告头部注明：「有效数据基础：最近 N 个月（截止 YYYY-MM-DD）· 表 M 张/条目 K 条 · 窗口外 X 张」。
- **附录「窗口外榜单」**：逐张列 category_id / 数据日期 / 行数 /（派工行同样标注并归入附录小节）。
- `refresh_data.py`、fetcher、csv/ 生成**不变**（csv 保持全量，机器层不含窗口概念——避免破坏既有模式）。
- `serve_ui.py` 无 API 变更（data.js 静态 + 客户端过滤）。

### 2.5 顺手根治项（与窗口同批落地，PROBE §5）

| 项 | 处置 | owner |
|---|---|---|
| b1 ROUTES 双份漂移（**Major，必须修**） | ROUTES 移入单一真源（`source_registry.py` 或同级新模块），build_routing / build_ui_data import；UI 派工回归 40 行（含 BFCL v4、tau3-banking、编程跨榜综合） | Backend |
| b2 modalities | `text→text` 格式（相同去重） | Backend（fetcher） |
| b3 `:batch`/`:free` 变体 | AA/DA 榜按 base slug 去重（保留首选条目，原始条数入 notes；价格目录不去重） | Backend（fetcher） |
| b4 key 链 | fetch_openrouter 删除 `~/.dsh/.env` 步，收敛 env → secrets.env | Backend（fetcher） |
| b5 serve_ui | `*.py` → 404；`_host_ok` 修 IPv6 解析 | Backend |
| b6 派工表头文案 | 删除/条件化「OpenRouter 行」表述 | Backend（随 b1） |
| b7 as_of 归一化 | 构建层统一 ISO（openvlm `2025/04/16` → `2025-04-16`） | Backend |
| b8 告警聚合 | `<30 行` 告警聚合为一行汇总 | Backend（低优先，可弃） |
| b9 价格表 469 行 | 尊重既有「显示条数」选择器，价格表默认 30 | Frontend |
| b10 查询归一化 | 模型查询按归一化名匹配（复用 crosssource 口径），展示保留原 id | Frontend |
| b11 死导出 | `source_registry.fetchers()` 删除或消费 | Backend（随 b1 定） |
| b12/b13/b14 | 合理豁免/后置（见 PROBE §5：重拉非必需、Docker 归交付、verify_sample 联网复跑归 QA） | — |

**注**：b2/b3/b4 属 fetcher 层，修后需重跑 `uv run fetchers/fetch_openrouter.py` 重生成 `raw/openrouter.json`（属已授权范围）；去重会使 AA/DA 行数/名次变化，QA 抽样对账时按新口径验证。

## 3. Tradeoffs

- **客户端过滤而非构建期裁剪 data.js**：窗口是用户变量而非数据版本，构建期裁剪会迫使每次切换都重建/请求；代价是 tasks 需要 JS 重算（算法简单、数据已在内存）。全量 data.js（~2.0 MB）保持单次加载。
- **md 报告默认窗口 3 个月**：报告是「结论」载体，默认基于有效基础符合用户意图；`--window-months 0` 保留全量口径。CSV 维持全量：它是溯源/机器层，窗口属展示语义。
- **视图期 vs 构建期双锚点**：UI 以查看日、报告以构建日为「今天」。已接受：两者语义一致（数据未更新就出窗），差值仅在构建后到查看前的时间差，脚注写明即可。
- **无日期表剔除**：保守方向（宁可少显示，不冒充新鲜），且「全部」可找回、计数透明。

## 4. Risks

| # | 风险 | 缓解 |
|---|---|---|
| R1 | 数据长期不刷新 → 有效基础持续缩水，用户误以为「模型变少了」 | 各 tab 均显示「窗口外 X 张」与最后更新时间；总览页给「一键更新」入口提示 |
| R2 | JS 重算任务榜与 build_task_matrix 口径漂移 | 重算逻辑以 build_task_matrix 为准写测试用例（同一 raw 输入下 JS 结果 = md 报告结果，QA 抽验 1 个任务） |
| R3 | b3 去重改变 AA/DA 名次，用户对照旧报告产生困惑 | 报告 notes 记「去变体后名次」与原始条数；交付汇报里说明口径变化 |
| R4 | 深链旧格式（无 win）兼容 | win 缺省 = localStorage → 默认 3m；旧链接行为确定不报错 |

## 5. 实施切片与验收

| 切片 | 内容 | owner | 验收 |
|---|---|---|---|
| S1 注册表根治 | ROUTES 单一真源 + UI 派工 40 行 + b6/b7/b8 | Backend | `data.json` routes=40 且与派工 md 逐行同源；openvlm as_of=2025-04-16 |
| S2 报告窗口 | 三个 build 脚本 `--window-months`（默认 3）+ 窗口外附录 | Backend | `--window-months 3` 报告头含窗口信息、附录列 10 张表；`--window-months 0` 表数=317 与现行为一致 |
| S3 fetcher 修复 | b2/b3/b4 + 重跑 openrouter 取数 | Backend | 变体去重后 AA/DA 无 `:batch` 重复行（notes 记原始数）；modalities `text→text`；key 链无 ~/.dsh/.env |
| S4 UI 窗口 | meta.window + 窗口选择器 + 六 tab 过滤 + 深链/localStorage + stale 重算 + b9/b10 + b5(serve_ui) | Frontend（b5 归 Backend） | 默认 3m 下能力榜 307 表、切「全部」317；`#win=all` 深链生效；价格表默认 30 行；无 console 错误 |
| S5 QA | 全链验收（含 R2 口径一致性抽验、verify_sample 联网复跑 b14） | QA | 实际命令+截图；机密扫描 0 命中 |

**回滚**：实现前打 tag `v2.2.0`；窗口为纯叠加特性，`git reset --hard v2.2.0` 即整体回退，raw/ 全程未被窗口逻辑触碰（b3 的 raw 重生成独立可回滚：还原 `raw/openrouter.json` + 重建派生文件）。

## 6. Backend / Frontend 实现要点（摘要）

**Backend**：窗口过滤只发生在两个新出口（build_* 的 `--window-months` 与 UI 客户端），fetcher/csv/raw 零感知；ROUTES 入单一真源后**禁止**再在任何构建脚本里手抄场景清单；`parse_date` 归一化放构建层公共入口；所有窗口计数（窗口外 X 张/无日期 Y 张）来自实际遍历，不做估算。

**Frontend**：窗口状态是全局单例（顶栏选择器 ↔ hash ↔ localStorage 三处同步）；六个 tab 的过滤统一走「表集合 → 视图」纯函数，禁止各 tab 自行实现；窗口外表不静默消失（横幅/折叠区/计数三选一）；任务榜重算严格对齐 build_task_matrix 口径；stale 徽标改用视图期重算值。
