# README 数字来源清单（QA 对账用）

- 用途：S3 文档刷新（README 四数据源版）中**每一个数字/命令**的来源与复现方式，供 QA 逐条核。
- 生成时间：2026-11-15；对应 README 版本：本清单同批提交。
- 原则：能从文件/命令复算的给命令；**转引**的明确标注「转引，未在本轮复测」。

## A. 规模与结构

| # | README 中的数字 | 值 | 来源 | 复现命令/位置 |
|---|---|---|---|---|
| A1 | 分组数 | **9** | `source_registry.SOURCES` | `uv run python -c "import source_registry as s;print(len(s.SOURCES))"` |
| A2 | 表数 / 行数 | **328 / 41,411** | `ui/data.json` `meta.stats.n_tables/n_rows`；独立复算：`raw/*.json` 逐表求和 | `uv run python -c "import json;d=json.load(open('ui/data.json',encoding='utf-8'));print(d['meta']['stats']['n_tables'],d['meta']['stats']['n_rows'])"`；raw 求和脚本见 `archive/probe-data-size-2026-11-13.py` 同类逻辑 |
| A3 | 归一模型身份 | **2,597** | `ui/data.json` `meta.model_stats.models` 长度；`counts.capability=2,470` + `counts.price_only=127` | `uv run python -c "import json;m=json.load(open('ui/data.json',encoding='utf-8'))['meta']['model_stats'];print(len(m['models']),m['counts'])"` |
| A4 | 原始模型名 | **3,392** | `ui/data.json` `meta.stats.n_models`（定义：全库不同 `raw` 原始名，`build_ui_data.py:1477,1490`） | 同 A2 命令取 `stats.n_models` |
| A5 | `data.js` 字节数 | **10,261,488 B** | 文件系统 `ui/data.js`（`coverage.win` 上线后；R28 基线为 10,261,017 B） | `Get-Item ui/data.js | Select-Object Length` |
| A6 | `data.js` SHA256 前缀 | **7EFAB45D…** | `sha256(ui/data.js)` 前 16 位（`coverage.win` 上线后；R28/QA 基线为 `6B2BF87E…`） | `Get-FileHash ui/data.js -Algorithm SHA256` |
| A7 | 任务场景数 / 对账行数 | **50 / 7,500** | `ui/data.json` `tasks` 长度=50；`sum(len(t['top']))`=7,500（`data.json` 保留完整 top 作对账源） | `uv run python -c "import json;d=json.load(open('ui/data.json',encoding='utf-8'));print(len(d['tasks']),sum(len(t.get('top') or []) for t in d['tasks']))"` |
| A8 | `data.js` 中 `tasks[].top` 是否移除 | **0 个含 top** | 解析 `ui/data.js`（去注释与 `window.__LLM_DATA__ =` 前缀后 JSON 解析） | `uv run python -c` 解析 data.js，断言 `sum(1 for t in d['tasks'] if 'top' in t)==0`；`top_total` 保留 |
| A9 | 派工场景数 | **40** | `task_routes.ROUTES` 长度=40；`任务派工速查表.md` 首段「33/40 在窗口内」 | `uv run python -c "import task_routes;print(len(task_routes.ROUTES))"` |
| A10 | 分片文件数 | **328 个** | `ui/data/rows/*.js` 文件计数 | `(Get-ChildItem ui/data/rows -Filter *.js).Count` |
| A11 | CSV 文件数 | **329**（all-rankings + 328 表） | `csv/` 文件计数 | `(Get-ChildItem csv -Filter *.csv).Count` |
| A12 | raw 文件数 | **9 个 JSON** | `raw/` 文件计数 | `(Get-ChildItem raw -Filter *.json).Count` |
| A13 | 失败来源数 | **18** | `ui/data.json` `meta.stats.n_failed` / `meta.failed_sources` 长度 | `uv run python -c "...print(len(d['meta']['failed_sources']))"` |
| A14 | 陈旧榜单数 | **24** | `ui/data.json` `meta.stats.stale_tables` | 同 A2 命令 |
| A15 | 数据日期范围 | **2024-11-11 ~ 2026-11-14** | `ui/data.json` `meta.stats.date_min/date_max` | 同 A2 命令 |

## B. 分组明细（README §4 表格）

来源统一为 `ui/data.json` `meta.stats.by_group`（逐组 `n_tables/n_rows`）：

| 分组 | 表数 | 条目数 | 复现值 |
|---|---:|---:|---|
| official-bench | 54 | 1,304 | `by_group[0]` |
| arena-text | 98 | 27,004 | `by_group[1]` |
| arena-media | 47 | 4,021 | `by_group[2]` |
| code-bench | 10 | 557 | `by_group[3]` |
| audio-bench | 3 | 90 | `by_group[4]` |
| misc-bench | 5 | 864 | `by_group[5]` |
| llm-stats | 70 | 3,782 | `by_group[6]` |
| openrouter | 32 | 2,038 | `by_group[7]` |
| artificialanalysis | 9 | 1,751 | `by_group[8]` |
| **合计** | **328** | **41,411** | 与 A2 一致 |

复现：`uv run python -c "import json;[print(g['id'],g['n_tables'],g['n_rows']) for g in json.load(open('ui/data.json',encoding='utf-8'))['meta']['stats']['by_group']]"`

## C. 窗口与多源对照

| # | README 数字 | 值 | 来源 | 复现 |
|---|---|---|---|---|
| C1 | 3 个月有效基础 | **296 表 / 40,295 条** | `模型能力排行榜-Top30.md` 首两行（「共 296 张榜单、40295 条」） | `Get-Content 模型能力排行榜-Top30.md -TotalCount 6` |
| C2 | 窗口外表数 | **32** | 同上（「窗口外 32 张」+ 附录 C） | 同上 |
| C3 | 四源覆盖度 | HF **1,959** / LS **395** / OR **378** / AA **461**；OR 目录 **470** | `ui/data.json` `crosssource.coverage.hf_models/ls_models/or_models/aa_models/or_slugs` | `uv run python -c "...print(d['crosssource']['coverage'])"` |
| C4 | 两两交集 | HF∩LS **206** / HF∩OR **165** / LS∩OR **166** / HF∩AA **142** / LS∩AA **86** / OR∩AA **73** | 同上 `hf_ls/hf_or/ls_or/hf_aa/ls_aa/or_aa` | 同上 |
| C5 | 三源/四源/≥2 源 | **116 / 41 / 305** | 同上 `all_three/all_four/any_two` | 同上。**口径**：`any_two`/`all_three` 的定义域是 HF/LS/OR **三源**（`build_ui_data.py:349-352` 只遍历 `ks|kls|kor`），**AA 不计入**；AA 只出现在两两配对（hf_aa/ls_aa/or_aa）与 `all_four` |

## D. Artificial Analysis（README §4/§7/§8）

| # | README 数字 | 值 | 来源 | 复现 |
|---|---|---|---|---|
| D1 | AA 免费档模型数 | **739** | `raw/artificialanalysis.json` `transport.models`；分页 4 页 | `uv run python -c "import json;print(json.load(open('raw/artificialanalysis.json',encoding='utf-8'))['transport']['models'])"` |
| D2 | AA 表数 / 行数 | **9 / 1,751** | `raw/artificialanalysis.json` `tables` 长度与 `len(rows)` 求和 | 同上文件逐表打印 |
| D3 | `aa_intelligence` 非空覆盖率 | **126 / 739 ≈ 17%** | `raw/artificialanalysis.json` `aa_intelligence` 行数=126 ÷ D1=739 | `uv run python -c "import json;d=json.load(open('raw/artificialanalysis.json',encoding='utf-8'));t={x['category_id']:len(x['rows']) for x in d['tables']};print(t['aa_intelligence'],d['transport']['models'])"` |
| D4 | `aa_performance` 覆盖率 | **398 / 739 ≈ 53.9%** | 同 D3，`aa_performance` 行数=398 | 同上 |
| D5 | AA 各表行数 | intelligence 126 / finance 135 / strategy 140 / legal 135 / healthcare 101 / engineering 126 / economics 135 / price 455 / performance 398 | `raw/artificialanalysis.json` | `uv run python -c "import json;[print(t['category_id'],len(t['rows'])) for t in json.load(open('raw/artificialanalysis.json',encoding='utf-8'))['tables']]"` |
| D6 | AA 4 请求/轮 | **4** | `raw/artificialanalysis.json` `transport.pages=4`、`requests_used=4` | 同 D1 文件 `transport` |

## E. 命令与行为（README §2/§5）

| # | README 内容 | 验证方式 |
|---|---|---|
| E1 | `uv run ui/serve_ui.py --port` | `uv run ui/serve_ui.py --help`（含 `--port/--host/--open`） |
| E2 | `build_ui_data.py --split` | `uv run build_ui_data.py --help`（`--split` 说明；`ui/data/rows` 328 个文件为实际产物） |
| E3 | `build_index.py --check/--stats/--model` | `uv run build_index.py --help`（四个参数逐一存在） |
| E4 | `scan_norm_unknown.py --days/--all/--strict` | `uv run scan_norm_unknown.py --help` |
| E5 | `report_update_cadence.py --json/--min-samples` | `uv run report_update_cadence.py --help` |
| E6 | `lmarena_selfheal.py --probe-only/--all` | `uv run fetchers/lmarena_selfheal.py --help` |
| E7 | `fetch_artificialanalysis.py --dry-run/--max-pages/...` | `uv run fetchers/fetch_artificialanalysis.py --help` |
| E8 | 巡检基线 **39 / 0 / 9** | QA R28 复跑（提交 `e9f5a84`）+ `archive/norm-unknown-scan.txt` |
| E9 | 默认一键更新 = **5 个取数单元**（official/lmarena/llmstats/openrouter/artificialanalysis） | `uv run python -c "import source_registry as s;print(s.default_groups())"` |

## F. 转引（未在本轮复测，如实标注）

| # | README 数字 | 值 | 来源 | 备注 |
|---|---|---|---|---|
| F1 | 全量刷新耗时 **107.6s**（改造前 343s）；未变时 **12.6s / 0 请求** | 转引 Chief 2026-11-14 汇报（D1 验收），QA 已验收 D1 | **未在本轮复测**；复测方式：`uv run refresh_data.py` 计时（全量），再跑第二遍（未变） |
| F2 | 云端 `PUBLIC_READONLY` 行为说明 | 沿用既有部署文档与 QA R13d/R18 验收 | 属部署能力说明，不随本轮数据变化 |

## G. 快速一键核对

```powershell
cd llm-rankings
uv run python -c "import json;d=json.load(open('ui/data.json',encoding='utf-8'));m=d['meta'];print('tables',m['stats']['n_tables'],'rows',m['stats']['n_rows'],'raw_names',m['stats']['n_models'],'identities',len(m['model_stats']['models']),m['model_stats']['counts'],'tasks',len(d['tasks']),'task_rows',sum(len(t.get('top') or []) for t in d['tasks']),'groups',len(m['groups']))"
(Get-Item ui/data.js).Length
(Get-ChildItem csv -Filter *.csv).Count
(Get-ChildItem ui/data/rows -Filter *.js).Count
```

## H. README 命令实跑记录（Architect 自测，2026-11-15，HEAD `74d638b`）

README 里**新写/改写的命令逐条实跑**（不是只看 `--help`），全部 exit 0，供 QA 复核时直接对照：

| 命令 | 实测输出（关键行） | exit |
|---|---|---|
| `uv run build_index.py --check` | `sources raw=9 db=9 OK`；`tables 328/328 OK`；`rows 41411/41411 OK`；`models raw=3392 db=3392 OK`；`runs db=5（仅运行历史）` | 0 |
| `uv run source_registry.py --strict` | `raw/ 合计表数：328（已登记组 328）`；latest_raw_stamp `2026-11-14T00:03:57+08:00` | 0 |
| `uv run task_defs.py --verify` | `任务场景合成榜一致性：50/50 通过` | 0 |
| `uv run scan_norm_unknown.py --days 14` | 清单写入 `archive/norm-unknown-scan.txt`（QA 基线 39 / 0 / 9） | 0 |
| `uv run report_update_cadence.py` | 8 个取数单元全部「样本不足（需 ≥2 次）」——印证「更新节奏结论等两周样本」 | 0 |
| `uv run build_report.py --check` | 通过；含既有提示「77 张真实小榜不足 30 行（全量收录、非截断）」等 | 0 |

> 注：`build_index --check` 的 `models=3,392` 是**原始名口径**（与 A4 一致），再次印证 A3（2,597 归一身份）与 A4（3,392 原始名）是两个口径。
>
> **本轮曾发现、现已修复（留档）**：源级 `min_interval` 曾为全局单值（`LLM_RANK_MIN_INTERVAL_DAYS`）而非分源值，`failure_active()`（L3）曾定义未接线、`note_failure` 仅 llmstats 调用。两者已于 2026-11-15 修复：分源表 `source_registry.MIN_INTERVAL_DAYS_BY_KEY`（`74207d0`，含 `audio=None`）+ L3 稳定失败门槛接线（`54ea377`：`count>=2` / `LLM_RANK_L3=0` / 整单元全表达门槛），详见 `docs/ARCH-R14-proposal-2026-11-13.md` §1.3.1。

## I. S4 首屏瘦身体积数据来源（README「构建形态」节）

| 项 | 值 | 来源 | 复现 |
|---|---|---|---|
| split core | 536,780 B / gzip **73,885 B**（≈72.2 KB） | Chief 真实 `--split` 构建实测；QA R29 复测 | `uv run build_ui_data.py --split` → `Get-Item ui/data.js` |
| `ui/data/model_stats.js` | 1,003,627 B / gzip 223,865 B | 同上 | 同上 |
| `ui/data/crosssource.js` | **163,387 B** / gzip 20,894 B | Chief 单轮复核（`coverage.win` 上线后 +471 B）+ Architect 磁盘实测 | 同上 |
| `ui/data/crosssource.js → coverage.win` | 五档 1/3/6/12/all = **1815 / 1942 / 1952 / 2107 / 2278**（`ls=395`、`orTables=32`、`orModels=378` 恒定）；payload +471 B | Chief 两形态复核（`9c5ff41` 构建 + `288061e` 读取）+ Architect 解析实测 | 解析 `coverage.win` 后逐档打印 |
| full `data.js` 对照 | **10,261,488 B** / gzip **2,059,722 B** | **Architect 磁盘实测（2026-11-15，full 形态，含 `coverage.win`）** | `uv run python -c "import gzip;print(len(gzip.compress(open('ui/data.js','rb').read(),9)))"` |
| 数据级等价 | `crosssource` 整块相同；`model_stats.models` 2,597 条**逐行相同** | QA R29（`bc9337f`）+ **Architect 独立复核**（full core vs 两分片，逐键/逐行 `==`） | 解析 `ui/data.js` 与两分片的赋值语句后直接比较 |
| 两形态自检 | full 10/10；split 10/10 | QA R29 + Architect 复跑 | `uv run selfcheck.py` |
| 三页点击链路 | 能力榜零分片预取；模型查询/多源对照按需取 | Chief 真浏览器实跑（QA 侧会话被其它实例抢占，未独立复验，R29 已如实标注） | — |

> 说明：**split 的 73,885 B（core gzip）** 由 Chief/QA 在真实 split 产物上实测（Architect 复核时磁盘为 full，未亲测，按来源引用）；**full 的 2,059,722 B 与 10,261,488 B** 为 Architect 磁盘实测。`coverage.win` 上线（`9c5ff41`/`288061e`）后 full 体积 +471 B、哈希变为 `7EFAB45D…`，R17 已关闭（见 `docs/ARCH-R14-proposal-2026-11-13.md` §8）。
