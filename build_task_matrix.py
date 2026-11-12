# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""任务场景 × Top30 模型：从 raw/*.json 的对口榜单合成。

方法（与 `task_defs.py` 共用同一实现，md 与 UI 必然一致）：
  * 任务定义与合成算法**单一真源** = `task_defs.py`（QA Minor①：曾双份手抄 + 并列决胜不同）；
  * 每榜取 Top30 切片（切片深度 = 展示行数，否则 Top30 填不满）；模型综合分 = 出现各榜名次的平均值；至少出现在 2 张榜才入选；
  * 排序键 = (平均名次↑, 入选榜数↓, **模型名字典序**) —— 第三决胜键显式声明；
  * 只报告，不造数：没出现的榜会在「证据」列留空。

时间窗口（ADR-002）：`--window-months N`（默认 3；0=全部）按引用榜的 `as_of` 过滤；
窗口外的榜不参与合成，任务少榜时显式提示，并逐条列在附录。
时间戳（M4）：`--stamp` 未给时取 raw 最新 generated_at，保证不拉数据时逐字节幂等。
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "任务场景Top30.md"
TOP = 30

if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
from source_registry import (  # noqa: E402
    WINDOW_DEFAULT_MONTHS, in_window, latest_raw_stamp, months_ago,
    parse_stamp, parse_window_spec,
)
from task_defs import TASKS, compute_task, numbered_title  # noqa: E402
from display_fmt import score_formatter  # noqa: E402


def load() -> dict[str, dict]:
    import json
    out = {}
    for p in sorted((HERE / "raw").glob("*.json")):
        doc = json.loads(p.read_text(encoding="utf-8"))
        for t in doc.get("tables") or []:
            out[t["category_id"]] = t
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="重建任务场景 Top30")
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

    lines = ["# 任务场景 · Top30 模型", "",
             f"> **有效数据基础：{win_txt}**。合成方法：每榜取 Top{TOP} 切片，"
             "模型综合分 = 在各对口榜名次的平均值；**至少出现在 2 张榜**才入选；"
             "并列时依次按「入选榜数↓、模型名字典序」决胜。"
             "窗口外的榜不参与合成，任务因此少榜时显式提示（不静默降级）。", ""]
    missing: list[str] = []
    used_dates: list[str] = []
    out_of_window: list[tuple[str, str, str]] = []   # (task, cid, as_of)

    for i, task in enumerate(TASKS, 1):
        for cid, _label in task["boards"]:
            if cid not in tables:
                missing.append(cid)
        allowed = set()
        for cid, _label in task["boards"]:
            t = tables.get(cid)
            if not t:
                continue
            if in_window(t.get("as_of"), cutoff):
                allowed.add(cid)
                if t.get("as_of"):
                    used_dates.append(str(t["as_of"]))
            else:
                out_of_window.append((numbered_title(i, task), cid, t.get("as_of") or "无日期"))

        res = compute_task(tables, task, allowed_cids=allowed)
        n_boards, n_total = res["n_boards"], len(task["boards"])

        lines += [f"## {numbered_title(i, task)}", "",
                  f"**口径**：{task['caliber']}　|　**窗口内合成榜**：{n_boards}/{n_total} 张"
                  f"（全部 Top30 切片）", ""]
        if n_boards < 2:
            miss_txt = "、".join(f"`{c}`" for c in task["boards"] if c[0] not in allowed)
            lines += [f"**⚠️ 窗口内证据不足**：{n_boards} 张榜在窗口内，低于「≥2 榜」合成门槛；"
                      f"窗口外的榜：{miss_txt}。切到更长的窗口或「全部」可恢复合成。", ""]
            lines += ["---", ""]
            continue
        if not res["top"]:
            lines += ["（无模型满足 ≥2 榜入选条件）", "", "---", ""]
            continue
        lines += ["| # | 模型 | 平均名次 | 入选榜数 | 各榜证据（榜#名次） |", "|---:|---|---:|---:|---|"]
        for v in res["top"]:
            evid = " · ".join(f"{e['b'].removeprefix('official_').removeprefix('arena_')}#{e['rank']}"
                              for e in v["ev"])
            lines.append(f"| {v['rank']} | {v['model']} | {v['avg_exact']:.1f} | {v['n']} | {evid} |")
        lines.append("")
        if res["single"]:
            lines += ["**⚠️ 单榜突出、但未达「≥2 榜」门槛（可能为同模型不同仓库名被拆开，"
                      "或该模型只提交了这一个榜）：**"]
            for v in res["single"]:
                lines.append(f"- {v['model']}（{v['ev'][0]['b'].removeprefix('official_')}"
                             f"{'#' + str(v['ev'][0]['rank'])}）")
            lines.append("")
        parts = []
        for label, _label_en, cid in task["extras"]:
            t = tables.get(cid)
            if not t or not in_window(t.get("as_of"), cutoff):
                continue
            sfmt = score_formatter(t)   # 精度按表判定（价格自适应 / 0–1 表 3 位 / 其余 1 位）
            tops = "；".join(f"{r['model']}（{sfmt(r['score'])}）"
                             for r in (t.get("rows") or [])[:3])
            parts.append(f"- **{label}**：{tops}")
        if parts:
            lines += ["**补充证据（跨命名体系，不作合成）**："] + parts + [""]
        lines += ["---", ""]

    if used_dates:
        lines.insert(3, f"> 引用的榜数据日期范围：{min(used_dates)} ~ {max(used_dates)}。")
        lines.insert(4, "")
    if out_of_window:
        lines += ["## 附录：窗口外、未参与合成的榜", "",
                  f"> 当前窗口：{win_txt}。这些榜被移出合成但未删除。", "",
                  "| 任务 | category_id | 数据日期 |", "|---|---|---|"]
        for task_title, cid, as_of in out_of_window:
            lines.append(f"| {task_title} | `{cid}` | {as_of} |")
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
