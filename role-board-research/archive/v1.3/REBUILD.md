# REBUILD · 角色榜 v1.3（历史版本，**已废止**）

> 归档：2026-12-09（W503）。现行口径是 **v1.4**；本文件只用于追溯。

## 1. 版本口径要点（v1.3-20261209，用户定稿）

- **主榜全量**：每榜收录该角色 3 条标准中「至少一条命中」的全部模型，齐全与缺项模型**同榜排序**。
- **缺项处理=剔除未命中标准、剩余权重归一**（v1.1 公式回归）⇒ **单标准命中可满分 100**，可主导 top 段。
- v1.2 的 primary/reference 分列与 CSV `list` 字段**撤销**；`complete` 降为标签。
- 聚类修正保留（vaani∈12、vlabench∈20、swe-multimodal∈01）；D1 不翻转；style_control 42；覆盖零漏。
- **12 类条数**：A 816 / B 983 / C 919 / D 983 / E 952 / F 728 / G 949 / H 969 / I 932 / J 521 / K 1041 / L 816。
- 各榜满分 100 条数：A5 / B6 / C5 / D6 / E5 / F4 / G5 / H1 / I6 / J4 / K9 / L5（合计 61）。

## 2. 归档内容

| 文件 | sha256_16 | 说明 |
|---|---|---|
| `role-standards-spec.md` | `099bc4fd97ea68af` | v1.3 末规格，原 `role-standards-spec.md.bak-v14-20261209` |

**产物无实体**（原地覆盖）；回执 sha 见 `../evidence/SHA-LEDGER.md`（builder `13adeced127f18e4` 等）。

## 3. 复现方法

```bash
cd D:\Donald\AI-projects\AI-workspace\llm-rankings
uv run role-board-research/boards/role_board_builder.py
```
⚠ 精确复现需把 builder 回退到 v1.3 逻辑（缺项=纯归一、无 `missing_policy` 枚举）——**未经批准不要改 producer**。

## 4. 为什么废止

v1.3 允许「只考 1 张榜」的模型拿 100 分并占据 top 段（如 A/L 榜首 `FINAL-Bench/Darwin-180B-RSI` 仅命中 1 条标准）。用户 2026-12-09 钦定 v1.4 缺项规则：除「缺 s3/s2 且 s1 命中」走归一外，其余缺项一律按 **0.6** 代入固定权重，单标准上限被压到 `0.5·s1+0.3` / `0.6` / `0.72`，从而杜绝单标准满分。