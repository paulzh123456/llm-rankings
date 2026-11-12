# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""任务场景定义的**单一真源** + Top30 合成算法（修 QA Minor① / 审计 b1 同族问题）。

背景
----
`build_task_matrix.py`（生成《任务场景Top30.md》）与 `build_ui_data.py`（生成 UI 的
`tasks`）原先各自手抄一份任务清单（`TASKS` vs `TASK_DEFS`），且**并列决胜键不同**：
  * md 侧 `sort(key=(avg, -n))` —— 并列时靠 Python 稳定排序保留「首次出现顺序」；
  * UI 侧 `sort(key=(avg, -n, model))` —— 并列时按模型名字典序。
结果：真并列位置（如任务 1 第 10 名 avg 8.5/2 榜、任务 2 第 6/7 名）两边选出不同模型。

现在两边都从这里 import：任务清单只有一份，Top30 算法只有一份，
**第三决胜键明确为模型名（字典序，str 比较）**，两边结果逐项一致。

算法（与历史口径一致，只补第三键）
--------------------------------
1. 每榜取 **Top30 切片**（`BOARD_SLICE`；实测：切片 10 时多数场景凑不满 30 行，
   切片 30 后 5 个场景分别可展示 30/30/3/23/29 行——切片深度必须与展示行数匹配）；
2. 模型综合分 = 在出现的各榜名次的算术平均（**精确值**，不先四舍五入）；
3. 至少出现在 **2 张榜** 才入选（不用单榜凑数：单榜第一 ≠ 任务最优）；
4. 排序键 = (平均名次升序, 入选榜数降序, 模型名字典序)；
5. 窗口过滤（ADR-002）由 `allowed_cids` 传入：不在窗口内的榜不参与合成。

自检
----
    uv run task_defs.py --verify            # 对比 任务场景Top30.md ↔ ui/data.json ↔ 重算结果
    uv run task_defs.py --verify --verbose
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAW = HERE / "raw"
MD = HERE / "任务场景Top30.md"
DATA_JSON = HERE / "ui" / "data.json"

TOP = 30            # 展示行数
BOARD_SLICE = 30    # 每榜参与合成的切片深度（= TOP：切片浅于展示行数会让 Top30 填不满）

# 任务定义的唯一真源：id / 标题（不带序号）/ 口径 / 参与合成的榜 / 补充证据榜
TASKS: list[dict] = [
    {
        "id": "resume-en",
        "title": "写英文简历（正式英文写作 + 严格遵循格式要求）",
        "title_en": "English writing (formal, format-constrained)",
        "caliber": "偏好口径（LMArena 英文切片；无简历类客观榜）",
        "caliber_en": "Preference-based (LMArena English slices; no objective writing benchmark)",
        "boards": [
            ("arena_text_english", "text_english"),
            ("arena_text_style_control_english", "text_style_control_english"),
            ("arena_text_factuality_english", "text_factuality_english"),
            ("arena_text_instruction_following", "text_instruction_following"),
        ],
        "extras": [("英文主切片 前三", "English main slice · top 3", "arena_text_english")],
    },
    {
        "id": "report-zh",
        "title": "写中文报告（中文长文写作 + 事实性）",
        "title_en": "Chinese long-form report writing (factuality-aware)",
        "caliber": "偏好口径（LMArena 中文切片 + 长查询；无中文写作客观榜）",
        "caliber_en": "Preference-based (LMArena Chinese slices + longer-query)",
        "boards": [
            ("arena_text_chinese", "text_chinese"),
            ("arena_text_style_control_chinese", "text_style_control_chinese"),
            ("arena_text_factuality_chinese", "text_factuality_chinese"),
            ("arena_text_longer_query", "text_longer_query"),
        ],
        "extras": [("中文主切片 前三", "Chinese main slice · top 3", "arena_text_chinese")],
    },
    {
        "id": "research-collect",
        "title": "全网搜集资料并整理为结构化数据",
        "title_en": "Web research → structured data",
        "caliber": "客观为主（抽取/工具编排官方榜）+ 搜索偏好补充",
        "caliber_en": "Mostly objective (extraction / tool-orchestration boards) + search preference",
        "boards": [
            ("official_llamaindex-extractbench", "llamaindex-extractbench"),
            ("official_hkust-nlp-toolathlon", "hkust-nlp-toolathlon"),
            ("official_paddlepaddle-real5-omnidocbench", "paddlepaddle-real5-omnidocbench"),
        ],
        "extras": [
            ("Search Arena 偏好 前三", "Search Arena preference · top 3", "arena_search_overall"),
            ("Search 事实性偏好 前三", "Search factuality preference · top 3",
             "arena_search_factuality_overall"),
            ("Agent 真实会话 IPS 前三", "Agent real-session IPS · top 3", "arena_agent"),
        ],
    },
    {
        "id": "quant-finance",
        "title": "金融数据建模与量化分析",
        "title_en": "Financial data modeling & quantitative analysis",
        "caliber": "客观为主（数学竞赛 + 决策校准 + 代码）+ 金融行业偏好切片补充",
        "caliber_en": "Mostly objective (math contests + decision calibration + code) + industry-finance preference slice",
        "boards": [
            ("official_matharena-aime-2026", "matharena-aime-2026"),
            ("official_matharena-hmmt-feb-2026", "matharena-hmmt-feb-2026"),
            ("official_localllama-typed-decisions", "localllama-typed-decisions"),
            ("official_swe-bench-swe-bench-verified", "swe-bench-swe-bench-verified"),
        ],
        "extras": [
            ("行业·商业/金融偏好切片 前三",
             "Industry · business/finance preference slice · top 3",
             "arena_text_industry_business_and_management_and_financial_operations"),
            ("综合知识 MMLU-Pro 前三", "General knowledge MMLU-Pro · top 3",
             "official_tiger-lab-mmlu-pro"),
        ],
    },
    {
        "id": "long-horizon",
        "title": "长程任务的协调编排",
        "title_en": "Long-horizon task orchestration",
        "caliber": "客观为主（长程/终端/Agent 官方榜族）+ 真实会话 IPS 补充",
        "caliber_en": "Mostly objective (long-horizon / terminal / agent board family) + real-session IPS supplement",
        "boards": [
            ("official_intelligencelab-long-horizon-terminal-bench",
             "intelligencelab-long-horizon-terminal-bench"),
            ("official_mercor-apex-agents", "mercor-apex-agents"),
            ("official_agents-last-exam-agents-last-exam", "agents-last-exam-agents-last-exam"),
            ("official_harborframework-terminal-bench-2-1", "harborframework-terminal-bench-2-1"),
            ("official_internlm-wildclawbench", "internlm-wildclawbench"),
            ("official_hkust-nlp-toolathlon", "hkust-nlp-toolathlon"),
        ],
        "extras": [
            ("Agent 真实会话 IPS 前三", "Agent real-session IPS · top 3", "arena_agent"),
            ("TB 2.0（上一代）前三", "TB 2.0 (previous generation) · top 3",
             "official_harborframework-terminal-bench-2-0"),
        ],
    },
]


def numbered_title(index: int, task: dict) -> str:
    """md 侧标题：`1）写英文简历…`（序号从 1 起，与历史输出一致）。"""
    return f"{index}）{task['title']}"


def compute_task(tables_by_id: dict[str, dict], task: dict,
                 allowed_cids: set[str] | None = None, top: int = TOP,
                 board_slice: int = BOARD_SLICE) -> dict:
    """单任务 Top30 合成。`allowed_cids=None` 表示不过滤（UI 全量预算）；否则只用在集合内的榜。"""
    agg: dict[str, dict] = {}
    used: list[str] = []
    for cid, label in task["boards"]:
        if allowed_cids is not None and cid not in allowed_cids:
            continue
        t = tables_by_id.get(cid)
        if not t:
            continue
        used.append(cid)
        for r in (t.get("rows") or [])[:board_slice]:
            # 兼容两种行结构：raw 层 (rank/model/organization) 与 data.js 层 (r/m/o)
            rank = r.get("rank", r.get("r"))
            model = r.get("model", r.get("m"))
            org = r.get("organization", r.get("o"))
            if rank is None or model in (None, ""):
                continue
            m = model
            item = agg.setdefault(m, {"model": m, "org": org,
                                      "ranks": [], "ev": []})
            item["ranks"].append(rank)
            # ev 只留 (榜 id, 该榜名次)：榜名与英文名由前端按 b 查 tasks[].boards[]，
            # 50 场景 × Top30 下重复的 label 串会白占 ~150KB
            item["ev"].append({"b": cid, "rank": rank})

    multi = [v for v in agg.values() if len(v["ev"]) >= 2]
    for v in multi:
        v["avg_exact"] = sum(v["ranks"]) / len(v["ranks"])
        v["avg"] = round(v["avg_exact"], 2)
        v["n"] = len(v["ev"])
    # 第三决胜键 = 模型名字典序：显式声明，md 与 UI 共用，杜绝「并列时各选各的」
    multi.sort(key=lambda v: (v["avg_exact"], -v["n"], str(v["model"])))
    for i, v in enumerate(multi[:top], 1):
        v["rank"] = i

    singles = [v for v in agg.values() if len(v["ev"]) == 1 and (v["ev"][0]["rank"] or 99) <= 3]
    singles.sort(key=lambda v: (v["ev"][0]["rank"], str(v["model"])))
    for v in singles:
        v["avg"] = None
        v["n"] = 1

    return {
        "id": task["id"],
        "title": task["title"],
        "title_en": task.get("title_en") or task["title"],
        "caliber": task["caliber"],
        "caliber_en": task.get("caliber_en") or task["caliber"],
        "boards": [{"id": cid, "label": label} for cid, label in task["boards"]],
        "used_cids": used,
        "n_boards": len(used),
        "top": multi[:top],
        "single": singles[:8],
        "extras": [{"label": label, "label_en": label_en, "board": cid}
                   for label, label_en, cid in task["extras"]],
    }


def compute_all(tables_by_id: dict[str, dict],
                allowed_cids: set[str] | None = None) -> list[dict]:
    return [compute_task(tables_by_id, t, allowed_cids) for t in TASKS]


# ────────────────────────────────────────────────────────────── 构建期断言
def assert_ui_tasks_consistent(tasks_json: list[dict],
                               tables_by_id: dict[str, dict]) -> None:
    """构建期断言：data.js 的 tasks 必须与「同一真源重算结果」逐项一致，否则失败。

    覆盖：任务清单（id/顺序）、每任务 Top30 的成员与顺序、入选榜数、平均名次、名次。
    """
    expected = compute_all(tables_by_id)
    if len(tasks_json) != len(expected):
        raise SystemExit(f"任务清单不一致：data.js {len(tasks_json)} 个 vs 真源 {len(expected)} 个")
    for got, exp in zip(tasks_json, expected):
        if got.get("id") != exp["id"]:
            raise SystemExit(f"任务顺序不一致：{got.get('id')} vs {exp['id']}")
        gt, et = got.get("top") or [], exp["top"]
        if len(gt) != len(et):
            raise SystemExit(f"[{exp['id']}] Top 长度不一致：{len(gt)} vs {len(et)}")
        for a, b in zip(gt, et):
            if (a.get("model") != b["model"] or a.get("rank") != b["rank"]
                    or a.get("n") != b["n"] or abs(float(a.get("avg") or 0) - b["avg"]) > 1e-9):
                raise SystemExit(
                    f"[{exp['id']}] 第 {b['rank']} 名不一致："
                    f"data.js={a.get('model')}/{a.get('avg')}/{a.get('n')} vs "
                    f"真源={b['model']}/{b['avg']}/{b['n']}")
        if [x.get("id") for x in (got.get("boards") or [])] != [x["id"] for x in exp["boards"]]:
            raise SystemExit(f"[{exp['id']}] 榜单清单与真源不一致")
    print(f"  ✓ 任务定义一致性断言通过：{len(expected)} 个任务 Top30 与真源逐项一致")


# ────────────────────────────────────────────────────────────── 产物级自检
def _load_tables() -> dict[str, dict]:
    out = {}
    for p in sorted(RAW.glob("*.json")):
        doc = json.loads(p.read_text(encoding="utf-8"))
        for t in doc.get("tables") or []:
            out[t.get("category_id")] = t
    return out


def _parse_md() -> dict[str, list[str]]:
    """从《任务场景Top30.md》解析每个任务的 Top30 模型顺序。"""
    if not MD.is_file():
        raise SystemExit(f"找不到 {MD}")
    text = MD.read_text(encoding="utf-8")
    blocks = re.split(r"^## ", text, flags=re.M)[1:]
    out: dict[str, list[str]] = {}
    for b in blocks:
        head = b.splitlines()[0].strip()
        m = re.match(r"^\d+）(.+)$", head)
        if not m:
            continue
        title = m.group(1).strip()
        models: list[str] = []
        for line in b.splitlines():
            mm = re.match(r"^\|\s*\d+\s*\|\s*([^|]+?)\s*\|\s*[\d.]+\s*\|\s*\d+\s*\|", line)
            if mm:
                models.append(mm.group(1).strip())
        out[title] = models
    return out


def verify(verbose: bool = False) -> int:
    tables = _load_tables()
    expected = compute_all(tables)
    md = _parse_md()

    data = json.loads(DATA_JSON.read_text(encoding="utf-8")) if DATA_JSON.is_file() else {}
    ui_tasks = {t["title"]: t for t in (data.get("tasks") or [])}

    bad = 0
    for exp in expected:
        title, exp_models = exp["title"], [v["model"] for v in exp["top"]]
        md_models = md.get(title)
        ui = ui_tasks.get(title)
        ui_models = [v["model"] for v in (ui or {}).get("top") or []]
        ok = (md_models == exp_models) and (ui_models == exp_models)
        bad += 0 if ok else 1
        print(f"{'✓' if ok else '✗'} {title}")
        if verbose or not ok:
            print(f"    真源({len(exp_models)}): {exp_models}")
            print(f"    md  ({len(md_models or [])}): {md_models}")
            print(f"    ui  ({len(ui_models)}): {ui_models}")
    print(f"\n任务 Top30 一致性：{len(expected) - bad}/{len(expected)} 通过"
          + ("" if bad == 0 else f"，{bad} 个不一致"))
    return 0 if bad == 0 else 1


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="任务场景定义自检（md ↔ data.json ↔ 重算）")
    ap.add_argument("--verify", action="store_true", help="对比三个来源的 Top30 是否逐项一致")
    ap.add_argument("--verbose", action="store_true", help="打印每个任务的完整列表")
    a = ap.parse_args(argv)
    if a.verify:
        return verify(a.verbose)
    print(f"任务定义真源：{len(TASKS)} 个任务")
    for i, t in enumerate(TASKS, 1):
        print(f"  {numbered_title(i, t)}　|　{len(t['boards'])} 榜　|　{len(t['extras'])} 补充")
    return 0


if __name__ == "__main__":
    sys.exit(main())
