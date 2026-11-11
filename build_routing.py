# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""从 raw/*.json 生成《任务派工速查表》：任务类型 → 该用哪个榜 → 前 3 名模型。

设计：
  * 每个数字都直接取自 raw JSON（与主报告同一数据源，零转录）。
  * 自动标注：信号性质（客观任务结果 / 人类偏好）、数据新鲜度、
    榜首与第 2 名的 CI 是否重叠（重叠 → 谁第一不具统计意义）。
  * **路由映射（ROUTES）来自 `task_routes.py` 单一真源**（审计 b1）：
    本脚本与 `build_ui_data.py` 共用同一份 40 条清单，禁止在此手抄。
  * 时间窗口（ADR-002）：`--window-months N`（默认 3；0=全部）按引用榜的 `as_of`
    过滤；窗口外的派工行**不删除**，收进「附录：窗口外派工行」并标注数据日期。

时间戳（审计 M4）：`--stamp` 未给时取 raw/ 最新 generated_at —— 不拉数据时重复重建逐字节幂等。
窗口截止日也锚定同一个 stamp（而非 wall clock），否则"距今 N 天"类文案每天都会变。
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date, datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "任务派工速查表.md"

if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
from source_registry import latest_raw_stamp, parse_stamp  # noqa: E402
from task_routes import ROUTES, months_ago, split_routes  # noqa: E402

WINDOW_DEFAULT = 3


def fam_lookup() -> dict[str, dict]:
    out = {}
    for p in sorted((HERE / "raw").glob("*.json")):
        doc = json.loads(p.read_text(encoding="utf-8"))
        for t in doc.get("tables") or []:
            out[t.get("category_id")] = {**t, "_group": doc.get("group")}
    # arena-text 的 agent 族 category_id 前缀是 arena_agent*
    alias = {
        "arena_bash": "arena_agent_bash_reliability",
        "arena_tool_hall": "arena_agent_tool_hallucination",
        "arena_ind_biz": "arena_text_industry_business_and_management_and_financial_operations",
        "arena_ind_legal": "arena_text_industry_legal_and_government",
        "arena_ind_med": "arena_text_industry_medicine_and_healthcare",
        "arena_ind_it": "arena_text_industry_software_and_it_services",
    }
    for k, v in alias.items():
        if v in out:
            out[k] = out[v]
    return out


def fresh_flag(as_of, today: date | None = None) -> str:
    """陈旧标记：>180 天。`today` 传入构建锚定日（默认今天）以免文案每天漂移。"""
    if not as_of:
        return "　⚠️ 无日期"
    try:
        d = datetime.strptime(str(as_of).replace("/", "-")[:10], "%Y-%m-%d").date()
    except ValueError:
        return "　⚠️ 无日期"
    age = ((today or date.today()) - d).days
    return f"　⚠️ 陈旧({age}天)" if age > 180 else ""


def ci_note(rows: list[dict]) -> str:
    if len(rows) < 2:
        return ""
    a, b = rows[0], rows[1]
    ca = (a.get("extra") or {}).get("score_ci")
    cb = (b.get("extra") or {}).get("score_ci")
    if not (isinstance(ca, list) and isinstance(cb, list) and len(ca) == 2 and len(cb) == 2):
        return ""
    overlap = not (ca[1] < cb[0] or cb[1] < ca[0])
    return "　⚠️ 与第2名CI重叠（谁第一不显著）" if overlap else "　✓ 与第2名CI分离（第一显著）"


def fmt(v) -> str:
    if v is None:
        return "—"
    if isinstance(v, (int, float)):
        s = f"{v:.4f}".rstrip("0").rstrip(".")
        return s or "0"
    return str(v)


def esc(s, limit: int = 60) -> str:
    s = str(s).replace("|", "\\|")
    return s if len(s) <= limit else s[:limit] + "…"


def parse_window(v: str) -> int:
    """--window-months：整数月；0 / all → 0（不过滤）。"""
    s = str(v).strip().lower()
    if s in ("all", "0", ""):
        return 0
    try:
        n = int(s)
    except ValueError:
        raise argparse.ArgumentTypeError(f"--window-months 需要整数或 all，收到 {v!r}")
    if n < 0:
        raise argparse.ArgumentTypeError("--window-months 不能为负")
    return n


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="重建任务派工速查表")
    ap.add_argument("--stamp", default=None,
                    help="生成时间戳（ISO）；默认取 raw/ 最新 generated_at（M4：不拉数据则不推进）")
    ap.add_argument("--window-months", type=parse_window, default=WINDOW_DEFAULT,
                    help=f"有效数据基础窗口（月，默认 {WINDOW_DEFAULT}；0 或 all = 全部）")
    a = ap.parse_args(argv)

    stamp = parse_stamp(a.stamp) if a.stamp else latest_raw_stamp()
    if a.stamp and stamp is None:
        print(f"错误：--stamp 无法解析（{a.stamp}）", file=sys.stderr)
        return 2
    stamp = stamp or datetime.now().astimezone()
    today = stamp.date()
    cutoff = months_ago(today, a.window_months) if a.window_months else None

    tables = fam_lookup()
    inside, outside = split_routes(tables, cutoff)
    # 只在确实存在引用 openrouter 榜的派工行时才提 OpenRouter（b6：条件化文案）
    has_or = any(cid.startswith("openrouter_") for _t, cid, _s, _n in ROUTES)

    win_txt = "全部数据（不过滤）" if cutoff is None else f"最近 {a.window_months} 个月（截止 {cutoff}）"
    lines = [
        "# 任务派工速查表：什么任务该派给哪个模型",
        "",
        f"> 生成时间：{stamp.strftime('%Y-%m-%d %H:%M')}（UTC+8）。"
        f"**有效数据基础：{win_txt}** —— 派工行 {len(inside)}/{len(ROUTES)} 在窗口内"
        + (f"，{len(outside)} 条在窗口外（见文末附录）" if outside else "") + "。",
        "",
        "数字直取各榜原始数据（与主报告同源）：第〇～五章来自 Hugging Face，"
        "带 `LLM Stats` 字样的行来自 LLM Stats 第二数据源。"
        + ("带 `OpenRouter` 字样的行来自 OpenRouter 第三数据源（第三方口径）。"
           if has_or else
           "OpenRouter 第三数据源为价格目录 / 第三方 Arena 口径，**没有对应的派工场景证据，故不进本表**。")
        + "**每个『首选』只在该榜口径内成立**；信号性质一列告诉你这个口径有多硬。",
        "",
        "## 使用规则（先读这个）",
        "",
        "1. **任务有客观对错 → 只看『客观』口径的榜**（解决率/通过率/WER/均值）；",
        "   任务主观（要『答得好用』）→ 才用『偏好』口径（Arena Score）。",
        "2. **偏好榜冠军 ≠ 任务能力冠军**：修真实 issue 最强的是 Qwen3.8-27B，不是聊天榜第一。",
        "3. **与第 2 名 CI 重叠的『第一』不要当真**（表中已自动标注）。",
        "4. 两个模型都在候选里 → **拿你的真实任务各跑 5-10 例实测**，成本远低于选错模型。",
        "",
        "## 速查表",
        "",
        "| 任务场景 | 首选（分数） | 第 2 / 第 3 | 数据日期 | 信号性质 | 备注 |",
        "|---|---|---|---|---|---|",
    ]
    for r in inside:
        t = r["board"]
        rows = t.get("rows") or []
        if not rows:
            lines.append(f"| {esc(r['task'])} | —（未收录） | — | — | {r['signal']} | {esc(r['note'])} |")
            continue
        top = "；".join(f"{x['model']} ({fmt(x['score'])})" for x in rows[:1])
        rest = "；".join(f"{x['model']} ({fmt(x['score'])})" for x in rows[1:3]) or "—"
        lines.append(
            f"| {esc(r['task'])} | {esc(top, 120)}{ci_note(rows)} | {esc(rest, 120)} "
            f"| {t.get('as_of') or '—'}{fresh_flag(t.get('as_of'), today)} | {r['signal']} | {esc(r['note'])} |"
        )

    lines += [
        "",
        "## 三个重要的实战提醒",
        "",
        "1. **写代码：模型 × 脚手架要一起选。** SWE-Arena 的 Agent 榜（Gemini CLI / Qwen Code / Cursor 领先）"
        "说明同一模型配不同 CLI/脚手架结果不同——『派给谁』的答案常常是『哪个组合』。",
        "2. **成本不在榜里。** 除 Agent 榜带 cost_per_task_p50 外，各榜都不含价格；"
        "榜首往往是最大号变体（High/Max 档），派工前先权衡单价。",
        "3. **变体选择**：同家族变体（如 Gemini 4 Carbon/Argon × High/Max）在榜首两两 CI 常重叠，"
        "此时选便宜/快的那个档位，几乎不损失质量。",
        "",
        "## 本表没覆盖、且 HF 上没有客观榜的能力",
        "",
        "- ~~函数调用/工具使用基准分数（BFCL 分数在站外）~~ → **已由 LLM Stats 补齐**：见上表 BFCL v4 / tau3-banking；",
        "- 目标检测（榜 2024-07 停更且无数据端点）；时序预测 TIME 榜无公开入口；",
        "- 多语言 ASR 完整排名（官方仅对 9/9 全覆盖模型排名，共 7 条）。",
    ]

    if outside:
        lines += [
            "",
            f"## 附录：窗口外派工行（{len(outside)} 条，未删除，仅移出有效基础）",
            "",
            f"> 当前窗口：{win_txt}。这些派工场景引用的榜已超出窗口（或没有日期），"
            "切到更长的窗口 / 「全部」即可恢复。",
            "",
            "| 任务场景 | 引用榜 | 数据日期 | 窗口外原因 |",
            "|---|---|---|---|",
        ]
        for r in outside:
            lines.append(f"| {esc(r['task'])} | `{r['cid']}` | {r['as_of'] or '—'} | {r['reason']} |")

    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"已写 {OUT}（{len(inside)}/{len(ROUTES)} 个任务场景在窗口内"
          + (f"，{len(outside)} 条移入附录" if outside else "") + "）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
