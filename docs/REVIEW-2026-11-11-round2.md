# 独立评审报告（第二轮）：时间窗口有效数据基础 + 二次审计 + backlog 处置（2026-11-11）

- 评审人：Reviewer（独立评审，全部结论基于**实际运行命令 + 实测数据**）
- 评审对象：后端 `e121c56`（基线 tag `v2.2.0`=5484ed2）、前端 `b385aef`（`ui/index.html`）
- 对照契约：`docs/ADR-002-effective-window.md`、`docs/PROBE-2026-11-11-window.md`、`docs/QA-2026-11-11.md`
- 范围：窗口过滤正确性（各档位/边界/深链/CLI 一致性）、b1 单一真源、b14 撞键修复、安全（key 链 / serve_ui）、数据面（b3 去重无过删）、backlog 11 修 + 3 豁免、M4 幂等、可维护性

---

## 0. 结论

**Approve（通过）**。无 Blocker、无 Major；阶段 3 门禁可过。

- **窗口正确性**：1/3/6/12/全部 五档计数与后端逐项吻合（独立 Python 重算：308/8530/10、310/8590/8、318/8764/0）；附录 C 恰为那 10 张停更榜；日历月减法边界正确（2026-11-11 −3m = 2026-08-11，月末夹到目标月末）。
- **b1 根治**：`task_routes.py` 为 40 条派工唯一真源，两个构建脚本真 import，无第二份手抄；派工 md 40 行 == `data.json` routes 40，且 40/40 在窗口内。
- **b14 修复**：`analyse` 改为同榜**精确名**匹配（不再用去括号归一化），selftest 7/7（含 High/Max 不串行回归）；上游 503/429 → `[UNAVAILABLE]` 降级不崩整轮。
- **安全/数据面**：b4 key 链已收敛（仅 env → secrets.env，无 `~/.dsh/.env` 代码）；b5 `/serve_ui.py`→404、`Host:[::1]`→200；b3 变体去重无过删（仅存 `:free` 的模型合法保留）；全仓 key 扫描 0 命中；M4 幂等两跑逐字节相同。
- 遗留 2 项 Minor（月末 JS/Python 月减法口径差异、TASK_DEFS 双份手抄）+ 3 项 Nit，均非阻塞。

---

## 1. 复核方法与实测命令（真实运行）

| # | 命令 | 关键输出 |
|---|---|---|
| 1 | `uv run source_registry.py` | 8 组全 ✓；`raw/ 合计表数：318`；`最新时间戳 2026-11-11T20:46:41+08:00` |
| 2 | 独立 Python 重算各窗口（见 §7） | `1/3/6m`：308 表/8530 条/窗外 10；`12m`：310/8590/8；`all`：318/8764/0 |
| 3 | 报告头 + 附录 C 抽查 | `有效数据基础：最近 3 个月（截止 2026-08-11）`；`全量库 318/8764；窗口外 10`；附录 C 逐张 10 表 |
| 4 | `uv run build_report.py --check` | 318 表/8764 条；**告警 3 条**（b8：78→3，小榜聚合一行）；`EXIT=0` |
| 5 | `uv run refresh_data.py --no-fetch` ×2 | 5 个产物 SHA256 **两跑逐字节相同**；`git status` 干净（M4 幂等） |
| 6 | `uv run verify_sample.py --selftest` | 7/7 全通过（含「变体档位不串行 High/Max」） |
| 7 | `data.json` 抽查 | `meta.window={default_months:3, options:[1,3,6,12,all], basis:"table-level as_of", default_cutoff:"2026-08-11"}`；`routes=40 tasks=5 tables=318 pairs=15` |
| 8 | ROUTES 单源核对 | 仅 `task_routes.py:37` 定义 `ROUTES`；`build_routing:34` 与 `build_ui_data:50` 均 import；无第二份 |
| 9 | 派工 md 行数 | 速查表数据行 = 40；header `40/40 在窗口内` |
| 10 | `raw/openrouter.json` 去重核对（见 §7） | 32 表（1 价+3 AA+28 DA）/1189 条；AA/DA 中 `:batch` 残留 0；仅 `:free` 保留 1（合法）；价格目录 469 未去重 |
| 11 | serve_ui 边界（8798） | `/serve_ui.py`→404；`Host:[::1]:8798`→200；`/../README.md`→403；`/%2e%2e/…`→404；非法分组→400；`Host:evil`→403 |
| 12 | 全仓机密扫描（仅计数） | 4 组字面 key 模式 **0 命中** |

未由本人复跑项（如实标注「未验证」）：`verify_sample.py` **联网全量实跑**（Backend 报 PASS=9/DRIFT=0/FAIL=0，快照 0.4h；判别逻辑我已用 selftest 7/7 复核，联网结果未独立再现）；LLM Stats 配额已满未重拉（Chief 已豁免，保留今日 12:44 快照，仍在窗口内）；Docker 交付验证归交付阶段；UI 六 tab 全量走查按 Chief 分工归 QA（我聚焦代码与契约）。

---

## 2. 窗口正确性（Chief 重点 1）

**各档位计数（独立于后端重算，读 raw + source_registry，不写文件）**：

| 窗口 | cutoff | in_tables | in_rows | out |
|---|---:|---:|---:|---:|
| 1 月 | 2026-10-11 | 308 | 8530 | 10 |
| **3 月（默认）** | **2026-08-11** | **308** | **8530** | **10** |
| 6 月 | 2026-05-11 | 308 | 8530 | 10 |
| 12 月 | 2025-11-11 | 310 | 8590 | 8 |
| 全部 | — | 318 | 8764 | 0 |

与 Backend 汇报**逐项一致**；与 Frontend 的 UI 计数（1/3/6→308/318、12→310/318、all→318/318）一致（表数维度）。

**窗口外 10 张（@3m）恰为附录 C 所列**（逐张核对相等）：
`arena_text_to_image_{english,chinese,russian}`、`openvlm_leaderboard_main`（as_of 已归一为 2025-04-16）、`arena_vision_creative_writing`、`arena_vision_style_control_creative_writing`、`bigcode_models_multipl_e`、`bigcodebench_{elo,complete,instruct}`。**b7 openvlm 斜杠→ISO 已在 raw 层核对生效**（否则会误判「无日期」）。

**日历月减法边界**：`months_ago(2026-11-11,3)=2026-08-11`；`months_ago(2026-11-11,12)=2025-11-11`；月末夹取（如 2026-03-31 −1m → 2026-02-28）逻辑正确（`source_registry.py:460-470`）。

**深链优先级**：`index.html:726` `S.win=(hashWin!=null)?hashWin:(saved!=null?saved:defaultWinMonths())` → **hash > localStorage > 默认**，符合 ADR §2.3。自定义月份夹 [1,36]（`winLimits` 读 `meta.window.min/max`）。

**CSV/raw/data.js 全量不受窗口影响**（ADR 硬约束「窗口是派生视图」）：`refresh_data --no-fetch` 生成 **319 个 CSV**（318 表 + all-rankings），`data.json tables=318`，raw 未删任何表。报告正文/统计/对照按 `in_win`，附录 C 列 `out_win`，二者互补且并集=全量。✅

---

## 3. b1 单一真源（Chief 重点 2）

- `task_routes.py:37` 是 `ROUTES` 唯一定义（40 条）；`build_routing.py:34` 与 `build_ui_data.py:50` 均 `from task_routes import ...`，全仓再无第二份手抄清单（核对无误）。
- 派工 md「速查表」数据行 = **40**，header `40/40 在窗口内`；`data.json routes = 40`；两者同源，之前缺的 BFCL v4 / tau3-banking / 编程跨榜综合三行已回归。✅
- b6 派工表头改为条件化（`build_routing.py:130-145`：仅当存在 openrouter 引用时才提 OpenRouter，实际无则说明「不进本表」）。✅

---

## 4. b14 verify_sample 修复（Chief 重点 3）

- **根因**：旧 `analyse` 用 `norm_model`（去括号）匹配，`X (High)`/`X (Max)` 归一成同一键，拿 High 的分数比 Max 行 → 假 FAIL（实测 −4~−71 Elo）。
- **修复**：`analyse` 改用 `norm()`（仅去首尾空白）做同榜精确名匹配（`verify_sample.py:135-177`，`pool_by_name`/`mine_names`/`unknown`/`shared`/`entered`/`dropped` 全部用 `norm`）。注释明确记录为何不能用 `norm_model`。
- **回归**：`--selftest` **7/7**，新增「变体档位不串行(High/Max)」用例（`verify_sample.py:273-276`）期望 PASS、实测 PASS。✅
- **降级不崩整轮**：翻页取数包 `try/except RuntimeError` → `[UNAVAILABLE]` + `continue`（`verify_sample.py:343-357`）；429/503/504 退避真等（`:91`）。✅
- 说明：联网实跑 PASS=9 由 Backend 执行，本人未独立再现（未验证），但判别逻辑与降级路径已代码+selftest 双证。

---

## 5. 安全 / 数据面（Chief 重点 4）

**b4 key 链收敛**：`fetchers/fetch_openrouter.py:112-125` `resolve_key` 仅 `环境变量 → AI-settings/secrets/secrets.env`，**无 `~/.dsh/.env` 代码**（仅注释提及历史路径）；README §… 明写两级读取顺序。打印仍只「来源+长度」。✅

**b5 serve_ui**：`_host_ok` 用 `urlsplit("//"+raw).hostname` 正确解析（`serve_ui.py:154-164`），实测 `Host: [::1]:8798`→200、`Host: evil.com`→403；`do_GET` 对 `*.py/*.pyc/*.pyo` 一律 404（`:227-238`），实测 `/serve_ui.py`→404 不暴露源码；越界到 ui/ 之外的非 py 文件 `/../README.md`、`/../raw/openrouter.json`→403，`%2e%2e` 未解码→404，POST 非法分组→400。✅

**b2 modalities**：`text`（相同去重）与 `image+text→text`（`fetch_openrouter.py:227-246`）。✅

**b3 变体去重（无过删）**（`build_aa_tables:335-382`、`build_da_tables:386-462`）：
- `base_slug` 仅剥离 `:free`/`:batch` 端点后缀；AA 按 `variant_pref`（无后缀0>`:free`1>`:batch`2）+ 高分优选，DA 同键取源方 rank 更优者。
- 实测 `raw/openrouter.json`：32 表（1 价+3 AA+28 DA）、**总 1189 条**；AA/DA 行内 `:batch` 残留 **0**；`:free` 残留 **1** = `thinkingmachines/inkling-2-small:free`，经核对是目录中**只存在 `:free`（无 base sibling）**的模型 → **合法保留，正确**。
- AA intelligence notes「去重后 56 个模型」（91→56）、DA website notes「去重后 123 个模型」（174→123），与 Backend 一致；所有 AA/DA 模型 base slug 均在价格目录 base 集合中（0 幽灵行）；价格目录**不去重仍 469 行**（free=16、dynamic=8）。✅

**key 零命中**：全仓 `sk-or-v1-* / sk-ant-* / sk-proj-* / sk_ze_*` 字面扫描 **0 命中**；`raw/openrouter.json transport.auth` 仅 `checked/usage/limit/is_free_tier/source`。✅

---

## 6. backlog 逐项复核（11 修 + 3 豁免，Chief 重点 5）

| 项 | 结论 | 复核证据 |
|---|---|---|
| b1 ROUTES 单源（Major） | **已修** | §3（40/40、两脚本 import、无副本） |
| b2 modalities | **已修** | `text` / `image+text→text` |
| b3 变体去重 | **已修且无过删** | §5（1189 条、`:batch` 0、only-free 合法保留） |
| b4 key 链收敛 | **已修** | §5（无 `~/.dsh/.env` 代码） |
| b5 `.py` 404 + `[::1]` | **已修** | §5 实测 |
| b6 派工表头条件化 | **已修** | §3 |
| b7 as_of 归一化 | **已修** | openvlm `2025-04-16`，进窗口外计数而非「无日期」 |
| b8 告警聚合 | **已修** | `--check` 告警 78→**3** 条 |
| b9 价格表默认 30 / 全部 469 | 采纳（Frontend） | 前端行，未复跑 UI（交 QA）；价格表数据面 `price rows=469` 正常 |
| b10 查询归一化 | 采纳（Frontend） | 前端行，交 QA 抽验 |
| b11 删 `fetchers()` 死导出 | **已修** | `source_registry` 已无 `fetchers()` |
| b12 旧组重拉非必需 | 豁免合理 | 本次已全量重拉 official/lmarena/code/misc/openrouter |
| b13 Docker 归交付 | 豁免合理 | 交付阶段验证 |
| b14 verify_sample 复跑 | 归 QA / 已由后端实跑 | §4（selftest 7/7；联网 PASS=9 由后端执行） |

**M4 幂等回归**：`refresh_data --no-fetch` 连跑两次，三份 md + `data.js`/`data.json` SHA256 逐字节相同，`git status` 干净。✅

---

## 7. 问题清单

### Blocker：无
### Major：无

### Minor（非阻塞）
1. **UI 与 CLI 的「日历月减法」在月末可能差几天**：`ui/index.html:659-661` 用 JS `d.setMonth(d.getMonth()-months)`，月末溢出会进位（如查看日 5-31 −3m，JS 得 2026-03-03，而 `source_registry.months_ago` 夹到 2026-02-28）。当前 11-11 两者一致（308 vs 308），但**查看/构建日落在 29/30/31 且目标月更短时**会出现 UI 窗口比 CLI 窄数天、计数可能不一致。建议 UI 也夹到目标月末，与 `months_ago` 对齐。**影响：低（边界日期才触发）。**
2. **`TASK_DEFS` 与 `TASKS` 是同一「5 任务→榜」映射的两份手抄副本**（`build_ui_data.py:201` 的 `TASK_DEFS` vs `build_task_matrix.py:35` 的 `TASKS`）。实测当前 **5/5 逐项一致**（boards 完全相同），非现存 bug；但属 b1 同类漂移风险，ADR R2 仅靠 QA 抽验兜底。建议像 ROUTES 一样收敛为单一真源，或加构建期断言比对两者。

### Nit
- `ui/index.html:668` `computeWindow` 有上界 `day <= today`，而 `source_registry.in_window`（`:473-478`）无上界——未来日期表会被 Python 计入、UI 排除。当前无未来日期数据，计数一致；建议 Python 补上界或在注释说明。
- `build_ui_data.py:17` 注释仍写「37 场景派工表」（实为 40），陈旧注释。
- `verify_sample.py:115 norm_model` 现已无调用（analyse 改用 `norm` 精确匹配），死函数可删。

---

## 8. 残余风险 / 未覆盖
1. **LLM Stats 配额**：今日 429 `quota_exceeded` 未重拉，保留今日 12:44 快照（在窗口内）；明日后 `--groups llmstats` 补齐才算完整全量。属外部限制，Chief 已豁免。
2. **UI 六 tab 全量走查 / 深链 / 390px 溢出**：由 Frontend Playwright 与 QA 阶段 4 负责，本评审未独立复跑（仅核对代码契约与 data.json 一致性）。
3. **双锚点（构建日 vs 查看日）**：ADR §3 已接受；`meta.window.default_cutoff` 为构建期值，仅供展示，UI 视图期用查看日重算——两者口径一致，仅在跨构建日查看时有理论差值。

---

## 9. 证据附录（独立重算脚本输出，脚本已清理、未入库）

```
window= 1 cutoff=2026-10-11 in_tables=308 in_rows=8530 out=10
window= 3 cutoff=2026-08-11 in_tables=308 in_rows=8530 out=10
window= 6 cutoff=2026-05-11 in_tables=308 in_rows=8530 out=10
window=12 cutoff=2025-11-11 in_tables=310 in_rows=8590 out=8
window= 0 cutoff=None       in_tables=318 in_rows=8764 out=0

raw/openrouter.json: tables=32 total_rows=1189 category={price:1, aa:3, da:28}
  price rows=469 free=16 dynamic=8
  AA/DA rows with :batch = 0 ; with :free = 1 (thinkingmachines/inkling-2-small:free, only-free)
  AA intelligence notes: 去重后 56 个模型 ; DA website notes: 去重后 123 个模型
  AA/DA models not in price base set: 0

TASK_DEFS vs TASKS: 5/5 titles+boards 逐项相同

build_report --check: 告警 3 条 (EXIT=0)
M4: 两跑 5 产物 SHA256 相同, git status 干净
secret scan: 0 hits
serve_ui: /serve_ui.py=404, Host[::1]=200, /../README.md=403, %2e%2e=404, illegal group=400
```

*本报告结论均可由上述命令复现；未复跑项已逐条标「未验证」。不含任何 API key 值。*
