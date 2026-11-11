# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""五大实际任务 × Top10 模型：从 raw/*.json 的对口榜单合成。

方法：
  * 每个任务映射到若干「最对口」的榜（同一命名体系内合成：arena 系用 display name，
    official 系用 repo id —— 跨体系名称不可对齐，故分体系合成、互相作补充证据）。
  * 每榜取 Top10 切片；模型综合分 = 出现各榜名次的平均值；至少出现在 2 张榜才入选
    （单榜暴露的偶发噪声被抑制）。
  * 只报告，不造数：没出现的榜会在「证据」列留空。
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "五大任务Top10.md"
TOP = 10

if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
from source_registry import (  # noqa: E402
    WINDOW_DEFAULT_MONTHS, in_window, latest_raw_stamp, months_ago,
    parse_stamp, parse_window_spec,
)

TASKS: list[tuple[str, str, list[str]]] = [
    ("1）写英文简历（正式英文写作 + 严格遵循格式要求）",
     "偏好口径（LMArena 英文切片；无简历类客观榜）",
     ["arena_text_english", "arena_text_style_control_english",
      "arena_text_factuality_english", "arena_text_instruction_following"]),
    ("2）写中文报告（中文长文写作 + 事实性）",
     "偏好口径（LMArena 中文切片 + 长查询；无中文写作客观榜）",
     ["arena_text_chinese", "arena_text_style_control_chinese",
      "arena_text_factuality_chinese", "arena_text_longer_query"]),
    ("3）全网搜集资料并整理为结构化数据",
     "客观为主（抽取/工具编排官方榜）+ 搜索偏好补充",
     ["official_llamaindex-extractbench", "official_hkust-nlp-toolathlon",
      "official_paddlepaddle-real5-omnidocbench"]),
    ("4）金融数据建模与量化分析",
     "客观为主（数学竞赛 + 决策校准 + 代码）+ 金融行业偏好切片补充",
     ["official_matharena-aime-2026", "official_matharena-hmmt-feb-2026",
      "official_localllama-typed-decisions", "official_swe-bench-swe-bench-verified"]),
    ("5）长程任务的协调编排",
     "客观为主（长程/终端/Agent 官方榜族）+ 真实会话 IPS 补充",
     ["official_intelligencelab-long-horizon-terminal-bench",
      "official_mercor-apex-agents", "official_agents-last-exam-agents-last-exam",
      "official_harborframework-terminal-bench-2-1", "official_internlm-wildclawbench",
      "official_hkust-nlp-toolathlon"]),
]

# 补充证据（不参与合成，仅展示前 3）
SUPPLEMENT = {
    "3）全网搜集资料并整理为结构化数据": [
        ("arena_search_overall", "Search Arena 偏好"),
        ("arena_search_factuality_overall", "Search 事实性偏好"),
        ("arena_agent", "Agent 真实会话 IPS"),
    ],
    "4）金融数据建模与量化分析": [
        ("arena_text_industry_business_and_management_and_financial_operations",
         "行业·商业/金融偏好切片"),
        ("official_tiger-lab-mmlu-pro", "综合知识 MMLU-Pro"),
    ],
    "5）长程任务的协调编排": [
        ("arena_agent", "Agent 真实会话 IPS"),
        ("official_harborframework-terminal-bench-2-0", "TB 2.0（上一代）"),
    ],
    "1）写英文简历（正式英文写作 + 严格遵循格式要求）": [
        ("arena_text_english", "英文主切片"),
    ],
    "2）写中文报告（中文长文写作 + 事实性）": [
        ("arena_text_chinese", "中文主切片"),
    ],
}


def load() -> dict[str, dict]:
    out = {}
    for p in sorted((HERE / "raw").glob("*.json")):
        doc = json.loads(p.read_text(encoding="utf-8"))
        for t in doc.get("tables") or []:
            out[t["category_id"]] = t
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="重建五大任务 Top10")
    ap.add_argument("--stamp", default=None,
                    help="构建锚定时间（ISO）；默认取 raw/ 最新 generated_at（M4 幂等）")
    ap.add_argument("--window-months", default=str(WINDOW_DEFAULT_MONTHS),
                    help=f"有效数据基础窗口（月，默认 {WINDOW_DEFAULT_MONTHS}；0 或 all = 全部）")
    a = ap.parse_args(argv)
    try:
        window_months = parse_window_spec(a.window_months)
    except ValueError:
        print(f"错误：--window-months 非法（{a.window_months!r}）", file=sys.stderr)
        return 2
    stamp = parse_stamp(a.stamp) if a.stamp else latest_raw_stamp()
    stamp = stamp or datetime.now().astimezone()
    today = stamp.date()
    cutoff = months_ago(today, window_months) if window_months else None

    tables = load()
    win_txt = ("全部数据（不过滤）" if cutoff is None
               else f"最近 {window_months} 个月（截止 {cutoff.isoformat()}）")

    lines = ["# 五大实际任务 · Top10 模型", "",
             f"> **有效数据基础：{win_txt}**。合成方法：每榜取 Top10 切片，"
             "模型综合分 = 在各对口榜名次的平均值；**至少出现在 2 张榜**才入选。"
             "窗口外的榜不参与合成，任务因此少榜时显式提示（不静默降级）。", ""]
    missing = []
    used_dates: list[str] = []
    out_of_window: list[tuple[str, str, str]] = []   # (task, cid, as_of)

    for task, nature, cids in TASKS:
        for cid in cids:
            if cid not in tables:
                missing.append(cid)
        win_cids = []
        for cid in cids:
            t = tables.get(cid)
            if not t:
                continue
            if in_window(t.get("as_of"), cutoff):
                win_cids.append(cid)
                if t.get("as_of"):
                    used_dates.append(str(t["as_of"]))
            else:
                out_of_window.append((task, cid, t.get("as_of") or "无日期"))

        agg: dict[str, dict] = defaultdict(lambda: {"ranks": [], "evid": []})
        for cid in win_cids:
            t = tables.get(cid)
            for r in (t.get("rows") or [])[:TOP]:
                m = r["model"]
                agg[m]["ranks"].append(r["rank"])
                agg[m]["evid"].append(f"{cid.removeprefix('official_').removeprefix('arena_')}#{r['rank']}")
        qualified = [(m, sum(d["ranks"]) / len(d["ranks"]), len(d["ranks"]), d["evid"])
                     for m, d in agg.items() if len(d["ranks"]) >= 2]
        qualified.sort(key=lambda x: (x[1], -x[2]))

        lines += [f"## {task}", "",
                  f"**口径**：{nature}　|　**窗口内合成榜**：{len(win_cids)}/{len(cids)} 张"
                  f"（全部 Top10 切片）", ""]
        if len(win_cids) < 2:
            miss_txt = "、".join(f"`{c}`" for c in cids if c not in win_cids) or "—"
            lines += [f"**⚠️ 窗口内证据不足**：{len(win_cids)} 张榜在窗口内，低于「≥2 榜」合成门槛；"
                      f"窗口外的榜：{miss_txt}。切到更长的窗口或「全部」可恢复合成。", ""]
            lines.append("---")
            lines.append("")
            continue
        if not qualified:
            lines += ["（无模型满足 ≥2 榜入选条件）", ""]
            lines.append("---")
            lines.append("")
            continue
        lines += ["| # | 模型 | 平均名次 | 入选榜数 | 各榜证据（榜#名次） |", "|---:|---|---:|---:|---|"]
        for i, (m, avg, k, evid) in enumerate(qualified[:TOP], 1):
            lines.append(f"| {i} | {m} | {avg:.1f} | {k} | {' · '.join(evid)} |")
        lines.append("")
        singles = [(m, min(d["ranks"]), d["evid"]) for m, d in agg.items()
                   if len(d["ranks"]) == 1 and min(d["ranks"]) <= 3]
        if singles:
            singles.sort(key=lambda x: x[1])
            lines += ["**⚠️ 单榜突出、但未达「≥2 榜」门槛（可能为同模型不同仓库名被拆开，"
                      "或该模型只提交了这一个榜）：**"]
            for m, rk, evid in singles[:6]:
                lines.append(f"- {m}（{evid[0]}）")
            lines.append("")
        sup = SUPPLEMENT.get(task) or []
        if sup:
            parts = []
            for cid, label in sup:
                t = tables.get(cid)
                if not t or not in_window(t.get("as_of"), cutoff):
                    continue
                tops = "；".join(f"{r['model']}（{r['score'] if r['score'] is not None else '—'}）"
                                 for r in (t.get("rows") or [])[:3])
                parts.append(f"- **{label}** 前三：{tops}")
            if parts:
                lines += ["**补充证据（跨命名体系，不作合成）**："] + parts + [""]
        lines.append("---")
        lines.append("")

    if used_dates:
        lines.insert(3, f"> 引用的榜数据日期范围：{min(used_dates)} ~ {max(used_dates)}。")
        lines.insert(4, "")
    if out_of_window:
        lines += ["## 附录：窗口外、未参与合成的榜", "",
                  f"> 当前窗口：{win_txt}。这些榜被移出合成但未删除。", "",
                  "| 任务 | category_id | 数据日期 |", "|---|---|---|"]
        for task, cid, as_of in out_of_window:
            lines.append(f"| {task} | `{cid}` | {as_of} |")
        lines.append("")
    if missing:
        lines += ["## ⚠️ 未找到的 category_id（脚本配置错误，需修正）"] + [f"- {m}" for m in missing]
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"已写 {OUT}（窗口 {win_txt}）")
    if missing:
        print("缺失：", missing)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
