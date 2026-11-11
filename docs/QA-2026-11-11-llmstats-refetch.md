# QA 定点复验 — LLM Stats 备用 key 回退补跑（2026-11-11）

- 验收人：QA　时间：2026-11-11 22:2x　被测提交：`1d5017b`（备用 key 生效，llm-stats 全量重拉）
- 结论：**Pass**（备用 key 回退真实生效、补跑成功；对「数据变化量」口径做实测更正，不阻塞）

> 全部为 QA 独立运行，未引用实现方输出。

## 1. 槽位状态（`uv run fetchers/fetch_llmstats.py --probe-keys`）
```
primary ← ~/.dsh/.env                      → HTTP 429 quota_exceeded
backup  ← AI-settings/secrets/secrets.env  → HTTP 200 可用
```
backup 已由 403 变为 200（onboarding 完成），primary 仍配额耗尽。

## 2. raw 前进与结构
- `raw/llm-stats.json` `generated_at`：**12:44:24 → 22:27:42**（真实前进）
- **70 表 / 2003 行 / failed_sources=0**（结构稳定）
- 全库 **318 表 / 8764 条**不变；窗口 3 月 **308 表 / 8530 条**不变

## 3. 回退取证（首次真实落盘）
```
key_slot_used    = backup
fallback         = {triggered: true, from: primary, to: backup, reason: quota_exceeded}
requests_by_slot = {primary: 1, backup: 70}   requests_used = 71
key_slots        = [{primary←~/.dsh/.env, used:1},{backup←AI-settings/secrets/secrets.env, used:70}]
key_error        = null
```
主 key 仅 1 次即切槽，无浪费。**为空值/无 key 本体**。

## 4. 是否真·重抓（非缓存复用）
- 新跑 `transport.resumed = []`；上一版（12:44）`transport.resumed` 含 **54 张表**（复用当日缓存）、`requests_used=12`
- 本次 `requests_used=71`（primary 1 + backup 70）→ **真·全量重抓，无缓存复用**
- `extra.transport`：旧 870 行 `mcp` + 1133 行 `rest` → 新 **全部 2003 行 rest**（传输层切换，属方法/元数据变化）

## 5. 数据变化的实测口径（对 Backend「14 张表」的更正）
独立对比 `ef4d50b:raw/llm-stats.json`（12:44）vs 当前（22:27），逐表逐列：
- **rank 列变化：0 张；score 列变化：0 张**（名次与分数与 12:44 完全一致）
- **model/org 列变化：8 张**；全局模型集合 **328 → 327**（移除 `Ministral 8B Instruct`；`llmstats_rank_creativity` rank30：`Ministral 8B Instruct 14.15` → `Qwen3 VL 30B A3B Thinking 14.15`）
- **仅 extra 变化：27–30 张**（`transport mcp→rest`、`min_input_price 8→8.0` 表示差异）
- `as_of` 变化：0 张（仍 2026-11-11，同日刷新）

→ 结论：本次是**真实的全量重抓**（新时间戳、无缓存复用），但**数值排名/分数与当日 12:44 快照基本一致**（同日稳定性，合理），实质变化=1 个模型下榜 + 传输层/元数据。Backend 汇报的「14 张表 rank/model/score/org 变化」高估了数值面（rank/score 实为 0 变化），建议后续口径以「rank/score 是否变」区分「数值更新」与「元数据/重抓」。

## 6. 报告 / UI 同步
- 报告头：`汇总生成时间 2026-11-11 22:27`，窗口 3 月 **308 / 8530**，全量 **318 / 8764**
- `ui/data.json`：`tables:318`，llm-stats **70 表 / 2003 行 / 327 模型**，`meta.generated_at=2026-11-11T22:27:42+08:00`

## 7. 幂等与机密
- `--no-fetch` 双跑逐字节一致：`模型能力排行榜 23AB8AE83469BD4B / 任务派工 267D64BA0F313EEC / 五大任务 8559E8188706BD54 / data.js 13237EFDDF103DA9 / data.json A5CCCA026EFF5D14`
- `git status` 干净
- 机密终扫（含 `LLMSTAT_API_KEY`/`LLMSTAT_API_KEY1`/OpenRouter key 三值真值比对）：**471 文件 0 命中**；`raw/llm-stats.json` transport 取证字段齐全但**无 key 值**、无凭据形态长串。PASS

## 结论
**Pass**。备用 key 回退路径真实生效、补跑成功（真全量重抓、无缓存复用），raw 时间戳前进、结构稳定、报告/UI 同步、幂等不回归、机密零泄漏。数值面变化极小（rank/score 0 变化，仅 1 模型下榜）已在 §5 如实更正，属同日数据稳定性，非缺陷。
