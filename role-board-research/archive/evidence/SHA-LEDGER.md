# SHA-LEDGER · 角色榜（role-board-research）各版本 sha 台账

> 落盘：Toolsmith · 2026-12-09（W503 第二步）
> **算法**：`SHA256`，取十六进制**前 16 位**（`Get-FileHash -Algorithm SHA256`）。全文件 sha 可用同法复算。
> **真源级别**分两档：
> - **[实测]** = 本机 `Get-FileHash` 现读落盘文件所得，任何人可当场复核。
> - **[回执]** = 当时回执原文记录的 sha；对应文件已被历次**原地覆盖**，盘上无实体，**只能按 `REBUILD.md` 重跑复现**。

## 1. v1.4（当前唯一生效）

| 文件 | sha256_16 | 真源 |
|---|---|---|
| `boards/role_board_builder.py` | `ca467ea787ca72c1` | [实测] |
| `boards/role-boards.json` | `32567286e245ea20` | [实测] |
| `boards/role-boards.csv` | `8a5f786573ad64bb` | [实测] |
| `boards/role-boards-summary.md` | `a362b34ae7c18bee` | [实测] |
| `boards/role-boards-detail.json` | `85cea402dc79f57c` | [实测] |
| `role-standards-spec.md`（v1.4 真源） | `2e55e02e3ffbbc72` | [实测] |
| `resource-map.md` | `ac2549d6d8223ac8` | [实测] |
| `bot-classification-draft.md`（冻结件） | `c1a2b86e6418c089` | [实测] |

## 2. v1.1（产物实体已被覆盖，sha 仅来自当时回执）

| 文件 | sha256_16 | 真源 |
|---|---|---|
| builder | `4e7669243606ade3` | [回执 W493] |
| role-boards.json | `38dd525d4a8dd761` | [回执 W493] |
| role-boards.csv | `4a341f2836c42574` | [回执 W493] |
| role-boards-summary.md | `895de1dc16b857ce` | [回执 W493] |
| role-boards-detail.json | `aa1f31ebedf1517c` | [回执 W493] |
| `role-standards-spec.md`（v1.1 末） | `af9a1f48db1bf8ab` | [实测] → `archive/v1.1/role-standards-spec.md` |
| `resource-map.md`（v1.1 末） | `db2e18befef9ae58` | [实测] → `archive/v1.1/resource-map.md` |

## 3. v1.2（产物实体已被覆盖）

| 文件 | sha256_16 | 真源 |
|---|---|---|
| builder | `c7e61fb6025ef0ae` | [回执 W496] |
| role-boards.json | `27c120fc361ab01a` | [回执 W496] |
| role-boards.csv | `389946944e5fd20a` | [回执 W496] |
| role-boards-summary.md | `c42a5abe404d1af5` | [回执 W496] |
| role-boards-detail.json | `f2c2d3a7b090a57a` | [回执 W496] |
| `role-standards-spec.md`（v1.2 末） | `1d88c99b8c10ffae` | [实测] → `archive/v1.2/role-standards-spec.md` |
| `resource-map.md`（v1.2 迁移后，=v1.4 现值） | `ac2549d6d8223ac8` | [回执 W496] / [实测] 同值 |
| `migrate_v12.py` | `10081a5385b2ca8e` | [实测] → `archive/v1.2/migrate_v12.py` |

## 4. v1.3（产物实体已被覆盖）

| 文件 | sha256_16 | 真源 |
|---|---|---|
| builder | `13adeced127f18e4` | [回执 W499] |
| role-boards.json | `9ab1679aeb30b75b` | [回执 W499] |
| role-boards.csv | `5314e6bf7e6f4781` | [回执 W499] |
| role-boards-summary.md | `23a9450b95d51de7` | [回执 W499] |
| role-boards-detail.json | `4ac58dd85f87bac4` | [回执 W499] |
| `role-standards-spec.md`（v1.3 末） | `099bc4fd97ea68af` | [实测] → `archive/v1.3/role-standards-spec.md` |

## 5. 验证脚本（`archive/evidence/`，均为 [实测]）

| 脚本 | sha256_16 | 用途 |
|---|---|---|
| `verify_w490_recompute.py` | `877741ba3949f2bf` | W490 独立复算（v1.1 口径）——W835 合并新版（179 行 / 8,673 B，取代旧版 `984400a80bedb359`；旧版备份 `.bak-w835-20261215-133144`，可逆（移回即回旧版）；依据 W835（用户 2026-12-15 拍板） |
| `verify_w490_rest.py` | `0cf87ee305db5b3a` | W490 其余校验 |
| `verify_w494.py` | `0cfc091221f772a2` | W494 复核（v1.2 参考榜口径） |
| `verify_w497.py` | `c2f2a5673f8dd3de` | W497 复核（v1.3 主榜全量口径） |
| `verify_w500.py` | `628cda145343fa46` | W500 复核（v1.4 缺项规则） |

> `ops/llm-infra/verify_w6.py` **未移动**（属另一条线，不在本项目范围）。

## 6. 重要声明（防误读）

1. **v1.1–v1.3 的四个产物（json/csv/summary/detail）盘上不存在**：本项目历次都是**原地覆盖同一文件名**，从未分版本另存。上表 v1.1–v1.3 的产物 sha 全部来自当时回执，**不构成可核对的实体**；如需复现，按对应 `archive/vNN/REBUILD.md` 的步骤重跑 builder（并接受"当时的 `resource-map.md`/spec 才能精确复现"这一前提）。
2. **spec / resource-map 有实体**（因为每轮改前都做了 `.bak`）：已按**内容版本**改名归档，改名后的 sha 与本台账一致（[实测]）。
3. **文件名 ↔ 内容版本的对应**（历史备份是"改 NN 之前"的快照，容易误读）：

| 历史备份名 | 内容版本 | 归档后路径 |
|---|---|---|
| `resource-map.md.bak-v12-20261209` | v1.1 末 | `archive/v1.1/resource-map.md` |
| `role-standards-spec.md.bak-v12-20261209` | v1.1 末 | `archive/v1.1/role-standards-spec.md` |
| `role-standards-spec.md.bak-v13-20261209` | v1.2 末 | `archive/v1.2/role-standards-spec.md` |
| `role-standards-spec.md.bak-v14-20261209` | v1.3 末 | `archive/v1.3/role-standards-spec.md` |
