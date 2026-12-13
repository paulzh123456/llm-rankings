# REBUILD · 角色榜 v1.2（历史版本，**已废止**）

> 归档：2026-12-09（W503）。现行口径是 v1.4；本文件只用于追溯。

## 1. 版本口径要点（v1.2-20261209）

- **主榜只收「三标准齐全」模型**（3 个标准簇各 ≥1 个有分 category），分数=固定 0.5/0.3/0.2。
- 缺 1–2 个标准的模型进**参考榜（reference）**，带归一的 partial 分 + `missing`，不作能力排名依据；CSV 加 `list=primary|reference`。
- **聚类迁移（本版新增，v1.4 仍保留）**：
  - A1 `official_artpark-iisc-vaani-benchmark-v1-0`：cluster **21 → 12**
  - B1 `official_vlabench-vlabench-primitive-ft-lerobot-video`：**02 → 20**
  - B2 `official_swe-bench-swe-bench-multimodal`：**09 → 01**
  - B3 cluster 21 补列 3 个 style_control id —— 实测**原本已在清单内**，为 no-op
  - B4 `official_liquidai-audio-fc` 备注「音频基础能力」（写在括号外，不破坏 `` `id`(N) `` 解析）
- map §4 各 cluster 头计数按 CSV 实算刷新（332 类；保留 290 类）。
- **12 类主榜条数**：A 93 / B 145 / C 420 / D 145 / E 162 / F 115 / G 210 / H 194 / I 424 / J 415 / K 55 / L 93（参考榜另计）。

## 2. 归档内容

| 文件 | sha256_16 | 说明 |
|---|---|---|
| `role-standards-spec.md` | `1d88c99b8c10ffae` | v1.2 末规格，原 `role-standards-spec.md.bak-v13-20261209` |
| `migrate_v12.py` | `10081a5385b2ca8e` | 一次性地图迁移脚本（A1/B1/B2/B3/B4 + 计数重算） |

**产物无实体**（原地覆盖）；回执 sha 见 `../evidence/SHA-LEDGER.md`。地图 v1.2 迁移后 sha=`ac2549d6d8223ac8`，与 v1.4 现值相同（v1.3/v1.4 未再改 map）。

## 3. 复现方法

```bash
cd D:\Donald\AI-projects\AI-workspace\llm-rankings
# 地图已是迁移后状态（=v1.2 起），无需重跑迁移；如需从原始地图重来：
#   uv run role-board-research/archive/v1.2/migrate_v12.py   （脚本会就地改写 resource-map.md §4）
uv run role-board-research/boards/role_board_builder.py
```
⚠ 精确复现需把 builder 回退到 v1.2 逻辑（回执 sha `c7e61fb6025ef0ae`）——**未经批准不要改 producer**。

## 4. 为什么废止

v1.2 的「只收齐全」会让 top 段只剩少数综合模型、把大量只缺 1 条标准的强模型排除在外；v1.3 改回全量，v1.4 用缺项默认值 0.6 解决「单标准满分」问题。