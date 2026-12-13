# REBUILD · 角色榜 v1.1（历史版本，**已废止**）

> 归档：2026-12-09（W503）。**v1.1 不是现行口径**，现行是 v1.4。本文件只用于追溯与（尽力）复现。

## 1. 版本口径要点（v1.1-20261209）

- **主榜**：全部候选（该角色 3 条标准至少命中 1 条）单榜排序；缺项=剔除未命中标准、**剩余权重归一**（⇒ 单标准命中可满分 100、可主导 top 段）。
- **D1**：取消 5 个「低=强」类的方向翻转，全部类 `value=100×(1−pct)`。
- **D2**：排除 42 类 style_control + 价格 2 + 性能 1，保留 290 类。
- **D3**：tiebreak「命中总行数」= 模型命中的条目数。
- **聚类**：vaani 尚在 cluster **21**；vlabench 尚在 **02**；swe-multimodal 尚在 **09**（v1.2 才迁移）。
- **12 类条数**：A 816 / B 983 / C 919 / D 983 / E 952 / F 728 / G 962 / H 983 / I 945 / J 521 / K 1056 / L 816。

## 2. 归档内容

| 文件 | sha256_16 | 说明 |
|---|---|---|
| `resource-map.md` | `db2e18befef9ae58` | v1.1 末地图（v1.2 迁移前），原 `resource-map.md.bak-v12-20261209` |
| `role-standards-spec.md` | `af9a1f48db1bf8ab` | v1.1 末规格，原 `role-standards-spec.md.bak-v12-20261209` |

**产物（json/csv/summary/detail）无实体**：历次原地覆盖同名文件，从未按版本另存。回执记录的 sha 见 `../evidence/SHA-LEDGER.md`。

## 3. 复现方法（尽力）

```bash
cd D:\Donald\AI-projects\AI-workspace\llm-rankings
# 前置：把 archive/v1.1/resource-map.md 放回 role-board-research/resource-map.md，
#       把 archive/v1.1/role-standards-spec.md 作为口径依据；
#       并把 builder 回退到 v1.1 逻辑（FLIPPED=set()、缺项归一、无 list/complete 分榜）
uv run role-board-research/boards/role_board_builder.py
```
⚠ **无法精确复现**：现盘 builder 已是 v1.4；要达到回执里的 v1.1 sha，必须同时回退 builder 代码（回执 sha `4e7669243606ade3`）与地图（本目录 map）。**未经批准不要改动 producer 文件**——本归档仅供核对口径演进。

## 4. 为什么废止

用户 2026-12-09 钦定缺项规则（v1.4）：单标准满分会让「只考了 1 张榜的模型」压过综合模型；v1.2 曾改为主榜只收齐全，v1.3 又回退为全量+归一，最终 v1.4 用「缺 s1 / 缺 2 条 → 缺失项按 0.6 代入」终结。