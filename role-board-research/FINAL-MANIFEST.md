# 角色榜（role-board-research）最终版定稿清单

> 定稿：Toolsmith · 2026-12-09（W501 第一步盘点 + **W503 第二步执行完毕**）
> **生效口径：v1.4-20261209（唯一生效）**；v1.1/v1.2/v1.3 已归档、不参与任何计算。
> 算法：`SHA256`，取十六进制**前 16 位**（`Get-FileHash -Algorithm SHA256`）。

---

## 1. 主目录保留清单（生效集）

| 文件 | 大小 (B) | sha256_16 | 角色 |
|---|---|---|---|
| `boards/role_board_builder.py` | 37,250 | `ca467ea787ca72c1` | 可复算脚本（v1.4） |
| `boards/role-boards.json` | 9,331,042 | `32567286e245ea20` | 机读主文件（12 角色榜全量） |
| `boards/role-boards.csv` | 834,490 | `8a5f786573ad64bb` | 长表（rank/complete/norm_key/…/missing） |
| `boards/role-boards-summary.md` | 31,606 | `a362b34ae7c18bee` | 人读汇总（每类 top20 + 口径 + 齐全对照视图） |
| `boards/role-boards-detail.json` | 6,603,337 | `85cea402dc79f57c` | 逐模型逐大类 median 来源（Verifier 复算用） |
| `role-standards-spec.md` | 10,248 | `2e55e02e3ffbbc72` | **口径真源 v1.4** |
| `resource-map.md` | 31,264 | `ac2549d6d8223ac8` | 21 能力大类锚点（v1.2 迁移后，v1.3/v1.4 未改） |
| `bot-classification-draft.md` | 4,605 | `c1a2b86e6418c089` | 12 角色类 + 45 Bot 成员名单（**随 v1.4 冻结**） |
| `FINAL-MANIFEST.md` | 本文件 | — | 定稿清单 |
| `archive/` | — | — | 历史版本与证据（见 §3） |

**v1.4 定稿核对：7/7 MATCH**（脚本+4 产出+spec+map 逐件实测等于 W499 回执值）。

## 2. 接入日更的入口与口径要点

**取用入口（只读）**
- 机读：`boards/role-boards.json` → `roles.<A..L>.board[]`（`rank`/`display_name`/`board_score`/`standards`/`complete`/`missing`/`missing_policy`），另有 `ranked_n`/`complete_n`/`missing_n`/`zero_hit_n`、`rules.missing_policy`。
- 长表：`boards/role-boards.csv` → `role_class,rank,complete,norm_key,display_name,board_score,s1_score,s2_score,s3_score,boards_hit,missing`。
- 明细：`boards/role-boards-detail.json`（逐模型逐大类的 median 与来源类清单）。

**重建命令（可复算）**
```bash
cd D:\Donald\AI-projects\AI-workspace\llm-rankings
uv run role-board-research/boards/role_board_builder.py            # 写 4 个产出
uv run role-board-research/boards/role_board_builder.py --selftest # 只自检，不写盘
```
前置只需三件只读输入：`csv/all-rankings.csv`、`model_norm.py`、`resource-map.md`。

**口径要点（v1.4）**
1. **全量覆盖**：每榜收录该角色 3 条标准中**至少命中 1 条**的全部模型；三条全未命中不入榜（不填 0）。
2. **缺项规则（六组合）**：缺 1 条且缺的不是 s1 → 剩余权重归一（缺 s3 `/0.8`、缺 s2 `/0.7`）；**其余缺项（缺 s1，或同时缺 2 条）→ 每条缺失标准按 `0.6` 代入、权重不变**；三条全命中 = `0.5·s1+0.3·s2+0.2·s3`。⇒ 单标准上限 `0.5·s1+0.3` / `0.6` / `0.72`，**永不满分**。
3. **21 大类映射**：`resource-map.md` §4；保留 **290** 类 = 332 − 42(style_control)；价格 2 + 性能 1 不入任何标准。
4. **权重**：0.5 / 0.3 / 0.2（规格 §二 的 12 类 × 3 标准表）。
5. **tiebreak**：`board_score` 降序 → 第二高分 → 命中条目数 → 模型名。
6. **D1 不翻转**：5 个原「低=强」类与其余类统一 `value=100×(1−pct)`（rank1=最强）。
7. **归一**：`model_norm.norm_model`（五段式唯一真源）；`complete` 仅标签，不参与计分。

## 3. 归档结构（archive/）

```
archive/
├── v1.1/  resource-map.md  db2e18befef9ae58    ← 原 resource-map.md.bak-v12-20261209
│          role-standards-spec.md  af9a1f48db1bf8ab  ← 原 …bak-v12-20261209
│          REBUILD.md
├── v1.2/  role-standards-spec.md  1d88c99b8c10ffae  ← 原 …bak-v13-20261209
│          migrate_v12.py          10081a5385b2ca8e
│          REBUILD.md
├── v1.3/  role-standards-spec.md  099bc4fd97ea68af  ← 原 …bak-v14-20261209
│          REBUILD.md
└── evidence/
        verify_w490_recompute.py   877741ba3949f2bf   179 行 / 8,673 B
        verify_w490_rest.py        0cf87ee305db5b3a
        verify_w494.py             0cfc091221f772a2
        verify_w497.py             c2f2a5673f8dd3de
        verify_w500.py             628cda145343fa46
        SHA-LEDGER.md              各版本 sha 台账（含真源级别标注）
```

**命名口径（重要）**：历史 `*.bak-vNN` 是「**改 NN 之前**」的快照 ⇒ 内容属**上一版**；归档时已按**内容版本改名**。

## 4. 清理清单（已执行，逐项留痕）

| # | 动作 | 对象 | 日期 | 理由 | 可逆性 |
|---|---|---|---|---|---|
| 1 | **删除** | `boards/role-boards-v14.csv`（834,490 B，sha `8a5f786573ad64bb`） | 2026-12-09 | WPS 锁冲突期的替代副本，内容已归位正式名（删前复核同 sha） | 可由 `boards/role-boards.csv` 复制重建（同 sha） |
| 2 | **删除** | `boards.v14tmp/`（4 文件，逐件与正式名同 sha） | 2026-12-09 | 临时落点，内容全部归位 | 同上（4 件均可从正式名复制） |
| 3 | **移动** | `boards/migrate_v12.py` → `archive/v1.2/` | 2026-12-09 | 一次性迁移脚本，不留在生效目录 | 移回即可 |
| 4 | **移动+改名** | `resource-map.md.bak-v12-20261209` → `archive/v1.1/resource-map.md` | 2026-12-09 | v1.1 末地图快照 | 移回原名即可 |
| 5 | **移动+改名** | `role-standards-spec.md.bak-v12-20261209` → `archive/v1.1/role-standards-spec.md` | 2026-12-09 | v1.1 末规格 | 同上 |
| 6 | **移动+改名** | `role-standards-spec.md.bak-v13-20261209` → `archive/v1.2/role-standards-spec.md` | 2026-12-09 | v1.2 末规格 | 同上 |
| 7 | **移动+改名** | `role-standards-spec.md.bak-v14-20261209` → `archive/v1.3/role-standards-spec.md` | 2026-12-09 | v1.3 末规格 | 同上 |
| 8 | **移动** | `ops/llm-infra/verify_w490_recompute.py`、`verify_w490_rest.py`、`verify_w494.py`、`verify_w497.py`、`verify_w500.py` → `archive/evidence/` | 2026-12-09 | 本项目验证脚本归位（`verify_w6.py` 属另一条线，**未动**） | 移回 `ops/llm-infra/` 即可 |
| 9 | 检查 | `__pycache__/` | 2026-12-09 | 无（已不存在） | — |
| 10 | 改名 | `FINAL-MANIFEST.draft.md` → `FINAL-MANIFEST.md` | 2026-12-09 | 草案定名 | 改回即可 |
| 11 | **合并** | `archive/evidence/verify_w490_recompute.py`：旧版（109 行/4,555 B/`984400a80bedb359`）被更完整新版 `verify_w490_recompute_full.py`（179 行/8,673 B/`877741ba3949f2bf`）取代——文件名保持 `verify_w490_recompute.py` 为正本（与 §3 台账一致），`_full.py` 删除避免两版并存；旧版备份 `verify_w490_recompute.py.bak-w835-20261215-133144` | 2026-12-15 | 用户拍板（W835）：归档区以新版为准合并 | 备份在原目录，移回 `verify_w490_recompute.py` 即回旧版 |

**全程未动**：`csv/all-rankings.csv`（`b9f11f17b1054d17`）、`model_norm.py`（`d315d09476b6330d`）、live 组、`pool.*`、任何定时任务。

## 5. 操作日志（第二步执行序列）

1. 删除前复核：`role-boards-v14.csv` = `8a5f786573ad64bb` ✅；`boards.v14tmp` 四件逐件等于正式名 sha ✅。
2. 建 `archive/{v1.1,v1.2,v1.3,evidence}`。
3. 归档移动 5 项（map/spec×3 + migrate），**逐项移动前后 sha 相同**。
4. verify 脚本 5 个从 `ops/llm-infra/` 移入 `archive/evidence/`，逐件 sha 相同；`verify_w6.py` 仍在原处。
5. 删除 2 项（v14 副本、v14tmp 目录）；无 `__pycache__` 需删。
6. 写 `archive/evidence/SHA-LEDGER.md` + 三个 `REBUILD.md`。
7. 草案定名 `FINAL-MANIFEST.md` 并补写本清单。
8. 终检：v1.4 七件 sha 全 MATCH、无 v1.2/v1.3 残留、`--selftest` = `SELFTEST ok` 且产出文件 sha 不变（见 §6）。

## 6. 终检结果

- 定稿七件 sha：**7/7 MATCH**（§1 表）。
- 主目录残留：**无** v1.2/v1.3 产物；外目录搜索 `role-boards*` 副本 = 0。
- `--selftest`：`SELFTEST ok`；跑前跑后 `role-boards.json/csv/summary/detail` 四件 sha **完全不变**（selftest 只读）。
- 归档件可读、sha 与 `SHA-LEDGER.md` 一致。

## 7. 冻结与维护约定（Chief 裁定 2026-12-09）

1. **`bot-classification-draft.md` 纳入定稿冻结件**（`c1a2b86e6418c089`），是 v1.4 角色归类的依据。
2. **`resource-map.md` 不在正文加「冻结」标注**（避免改动真源、影响 v1.4 数值引用链）；冻结意图由本文件与各 `REBUILD.md` 记录。
3. **map 或 spec 任何改动都必须重跑 builder 并更新本文件 sha**；否则 v1.4 数值不可复现。
4. 历史版本仅供追溯，**不得**用其产物参与任何在线排序/路由。
