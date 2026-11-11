# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""独立抽样校验：用 datasets-server /rows 路径（与 teammate 使用的 parquet 路径不同）
重新拉取若干张 LMArena 表，与 llm-rankings/raw/*.json 中的数值逐项比对。

为什么不能只做「逐字节相等」（审计 M3）
---------------------------------------
LMArena 是**实时榜**：分数每天都在动（实测同一批表 0 分差外还有 0.05~2 Elo 的漂移，
webdev-react 甚至榜首易主）。旧版脚本要求 `model`/`rank`/`score` **完全一致**才 PASS，
于是对实时源永远 9/9 FAIL —— 门禁失去分辨力，真出现转录错误时也没人再看。

本版把两类问题分开报：

| 判定 | 含义 | 是否阻塞 |
|---|---|---|
| **STRUCT** | 我方模型名在源侧**整张板上都不存在**（转录错误/串榜），或快照新鲜时同一模型分数差 **> 容差** | ❌ FAIL |
| **DRIFT** | *rank 位次变化、模型进出前 N、分数变动* —— 实时榜正常刷新导致 | ✅ 不算失败，只报告 |
| **PASS** | 结构一致且零漂移 | ✅ |

两条关键设计（都是被实测逼出来的）
--------------------------------
1. **成员检查必须对整张板做，不能只看前 N**：LMArena 会因票数刷新把模型挤下去，
   只看前 N 会把「掉出前 30」误判成「转录错误」。因此源侧按 config 抓**整张板**（上限 MAX_ROWS）。
2. **分数容差只在快照新鲜时生效**：`raw/` 的 `generated_at` 超过 `--fresh-hours`（默认 6h）时，
   分数比对降级为 DRIFT 报告。实测 5.5 小时前的快照已出现最大 **35 Elo** 的分差 ——
   拿固定 ±2 去卡一份隔夜快照，只会制造假红。

用法：
  uv run llm-rankings/verify_sample.py                  # 漂移容差模式（默认）
  uv run llm-rankings/verify_sample.py --tol 5          # 更宽容差
  uv run llm-rankings/verify_sample.py --fresh-hours 0   # 强制不信任分数（只查结构）
  uv run llm-rankings/verify_sample.py --strict         # 旧语义：行数与内容完全一致才算 PASS

退出码：存在 STRUCT 失败 → 1；否则 0（有 DRIFT 也是 0，但会在汇总里报数）。
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
DS = "https://datasets-server.huggingface.co/rows"
DATASET = "lmarena-ai/leaderboard-dataset"
MAX_ROWS = 1200  # 单 config 抓取上限（分页 100/页）；够覆盖 webdev(659)/vision(1162) 等

if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
from source_registry import parse_stamp  # noqa: E402

# (group 文件, config, category, 期望行数) —— 选小 config 与大 config 的第一页
SAMPLES = [
    ("arena-text", "search", "overall", 30),
    ("arena-text", "agent_bash_reliability", "overall", 30),
    ("arena-text", "agent", "overall", 30),
    ("arena-text", "text", "overall", 30),
    ("arena-media", "vision", "overall", 30),
    ("arena-media", "vision_style_control", "overall", 30),
    ("arena-media", "webdev", "webdev-react", 30),
    ("arena-media", "text_to_image", "overall", 30),
    ("arena-media", "video_edit", "overall", 11),
]


def fetch_rows(config: str, split: str = "latest", offset: int = 0, length: int = 100,
               retries: int = 5) -> list[dict]:
    q = urllib.parse.urlencode(
        {"dataset": DATASET, "config": config, "split": split,
         "offset": offset, "length": length}
    )
    url = f"{DS}?{q}"
    last = None
    for i in range(retries):
        try:
            with urllib.request.urlopen(url, timeout=90) as r:
                doc = json.loads(r.read().decode("utf-8"))
            return [x["row"] for x in doc.get("rows", [])]
        except urllib.error.HTTPError as e:
            last = f"HTTP {e.code}"
            # datasets-server 免费额度限流很紧；429 必须真等，短退避只会一路 429
            wait = 30 * (i + 1) if e.code in (429, 503, 504) else 3 * (i + 1)
            ra = (e.headers or {}).get("Retry-After") if e.headers else None
            if ra and str(ra).isdigit():
                wait = max(wait, int(ra))
            time.sleep(wait)
        except Exception as e:  # noqa: BLE001
            last = str(e)
            time.sleep(3 * (i + 1))
    raise RuntimeError(f"{config}: 取数失败 ({last})")


def load_group(group: str) -> dict:
    p = HERE / "raw" / f"{group}.json"
    return json.loads(p.read_text(encoding="utf-8"))


def norm(v) -> str:
    if v is None:
        return ""
    if isinstance(v, float):
        return f"{v:.4f}"
    return str(v).strip()


def norm_model(v) -> str:
    """模型名归一化（与 build_ui_data 同规则）：去括号/大小写/符号，仅用于匹配。"""
    s = norm(v).lower()
    s = re.sub(r"\(.*?\)", "", s)
    return re.sub(r"[^a-z0-9]+", "", s)


def src_score(row: dict):
    v = row.get("rating")
    return v if v is not None else row.get("score")


def analyse(mine: list[dict], src_pool: list[dict], want: int, tol: float,
            strict: bool, hard_gate: bool = True) -> dict:
    """把「我方表」与「源侧比对池」的差异分成 STRUCT（失败）与 DRIFT（仅报告）。

    `hard_gate=False`（快照超过 --fresh-hours）时**一切差异都降级为 DRIFT**：
    对一份隔了几十小时的实时榜快照，"模型不在板上""分数差 35 Elo" 都可能是上游变化
    而不是转录错误，此时只能报「需人工复核」，不能判红。
    """
    # 同榜匹配必须用**精确模型名**（仅去首尾空白）。
    # 不能用 build_ui_data 的 norm_model（会去掉括号里的变体档位）：
    # "Claude Opus 5 (High)" 与 "(Max)" 归一化后都是 `claudeopus5`，
    # 会把 High 的分数拿去比 Max 的行 —— 实测造成 -4~-71 Elo 的假 FAIL。
    pool_by_name: dict[str, dict] = {}
    for r in src_pool:
        k = norm(r.get("model_name"))
        if k:
            pool_by_name.setdefault(k, r)
    src_top = sorted(src_pool, key=lambda r: r.get("rank") or 0)[:want]

    mine_top = sorted(mine, key=lambda r: r.get("rank") or 0)[:want]
    mine_names = {norm(r.get("model")) for r in mine_top if r.get("model")}

    # ── 候选 STRUCT ①：我方模型名在源侧板上不存在（转录错误 或 上游已下榜）
    unknown = [r for r in mine_top
               if norm(r.get("model")) not in pool_by_name]

    # ── 分数差：同模型两侧都有的，比对分数
    shared = []
    for r in mine_top:
        k = norm(r.get("model"))
        s = pool_by_name.get(k)
        if s is None:
            continue
        a, b = r.get("score"), src_score(s)
        delta = None
        if isinstance(a, (int, float)) and isinstance(b, (int, float)):
            delta = round(float(a) - float(b), 4)
        shared.append({"model": r.get("model"), "mine_rank": r.get("rank"),
                       "src_rank": s.get("rank"), "mine_score": a, "src_score": b,
                       "delta": delta})

    # ── 候选 STRUCT ②：分数差超容差
    over_all = [s for s in shared if s["delta"] is not None and abs(s["delta"]) > tol]

    # ── DRIFT：位次变化 / 模型进出前 N / 分数变动
    rank_moved = [s for s in shared if s["mine_rank"] != s["src_rank"]]
    src_top_names = {norm(r.get("model_name")) for r in src_top}
    entered = [s["model"] for s in shared if s["model"] and
               norm(s["model"]) not in src_top_names]
    dropped = [r.get("model_name") for r in src_top
               if norm(r.get("model_name")) not in mine_names]
    tiny = [s for s in shared if s["delta"] not in (None, 0)]

    # 行数不匹配：strict 下算 STRUCT；漂移模式下只当信息（实时榜可能多出并列行）
    count_mismatch = len(mine_top) != len(src_top)

    unknown_fail = unknown if hard_gate else []
    over_fail = over_all if hard_gate else []
    strict_fail = (strict and count_mismatch and hard_gate)

    deltas = [abs(s["delta"]) for s in shared if s["delta"] is not None]
    ok_struct = not unknown_fail and not over_fail and not strict_fail
    drifted = bool(rank_moved or entered or dropped or tiny or count_mismatch
                   or unknown or over_all)

    return {
        "ok": ok_struct,
        "hard_gate": hard_gate,
        "drifted": drifted,
        "unknown": unknown,
        "unknown_fail": unknown_fail,
        "over": over_all,
        "over_fail": over_fail,
        "rank_moved": rank_moved,
        "entered": entered,
        "dropped": dropped,
        "tiny": tiny,
        "count_mismatch": count_mismatch,
        "strict_fail": strict_fail,
        "n_mine": len(mine_top),
        "n_src": len(src_top),
        "n_pool": len(src_pool),
        "max_delta": round(max(deltas), 3) if deltas else None,
        "median_delta": round(sorted(deltas)[len(deltas) // 2], 3) if deltas else None,
        "shared": shared,
    }


def report_one(label: str, a: dict, tol: float) -> None:
    if not a["ok"]:
        print(f"[FAIL] {label} → 结构性不一致（转录/串榜问题，不是漂移能解释的）")
        for r in a["unknown_fail"][:3]:
            print(f"        ✗ 我方有、源侧板上没有：rank={r.get('rank')} "
                  f"model={r.get('model')!r}")
        for s in a["over_fail"][:3]:
            print(f"        ✗ 分数差超容差(±{tol})：{s['model']} 我方={s['mine_score']} "
                  f"源={s['src_score']} Δ={s['delta']}")
        if a["strict_fail"]:
            print(f"        ✗ 行数不匹配（strict）：我方 {a['n_mine']} vs 源 {a['n_src']}")
        return
    if not a["drifted"]:
        top = a["shared"][0] if a["shared"] else {}
        print(f"[PASS] {label} → 结构与分数全部一致；榜首={top.get('model')} "
              f"({top.get('mine_score')})")
        return
    print(f"[DRIFT] {label} → 结构一致、无转录错误；源侧已刷新（不计失败）")
    if a["n_pool"]:
        print(f"        源侧池 {a['n_pool']} 行；我方前 N 的分数差 中位="
              f"{a['median_delta']} 最大={a['max_delta']}（Elo）")
    if a["unknown"]:
        print(f"        ⚠️ {len(a['unknown'])} 个我方模型在源侧板上已找不到（上游下榜 or "
              "转录错误，快照不新鲜故未判红，需人工复核）："
              f"{[r.get('model') for r in a['unknown'][:3]]}")
    if a["over"] and not a["over_fail"]:
        print(f"        ⚠️ {len(a['over'])} 行超容差 ±{tol}（快照陈旧，未启用硬门禁）")
    if a["count_mismatch"]:
        print(f"        行数：我方 {a['n_mine']} vs 源 {a['n_src']}")
    if a["rank_moved"]:
        s = a["rank_moved"][0]
        print(f"        位次变化 {len(a['rank_moved'])} 个模型，示例：{s['model']} "
              f"我方#{s['mine_rank']} → 源#{s['src_rank']}")
    if a["entered"]:
        print(f"        源侧前 N 新增（我方表里没有）：{a['entered'][:3]}")
    if a["dropped"]:
        print(f"        源侧前 N 已无（我方表里还有）：{a['dropped'][:3]}")


def selftest() -> int:
    """离线自检：用合成数据证明「漂移」与「转录错误」的判别逻辑符合预期（不联网）。"""
    def rows(pairs):
        return [{"rank": i, "model": m, "score": s} for i, (m, s) in enumerate(pairs, 1)]

    src = [{"rank": i, "model_name": m, "rating": s}
           for i, (m, s) in enumerate([("A", 1000.0), ("B", 990.0), ("C", 980.0)], 1)]
    cases = [
        ("完全一致", rows([("A", 1000.0), ("B", 990.0), ("C", 980.0)]), src, 3, 2.0, True, True),
        ("容差内漂移", rows([("A", 1000.5), ("B", 990.3), ("C", 980.0)]), src, 3, 2.0, False, True),
        ("超容差(新鲜)=FAIL", rows([("A", 1010.0), ("B", 990.0), ("C", 980.0)]), src, 3, 2.0,
         False, True),
        ("超容差(陈旧)=DRIFT", rows([("A", 1010.0), ("B", 990.0), ("C", 980.0)]), src, 3, 2.0,
         False, False),
        ("模型不存在(新鲜)=FAIL", rows([("A", 1000.0), ("B", 990.0), ("Z", 970.0)]), src, 3,
         2.0, False, True),
        ("模型不存在(陈旧)=DRIFT", rows([("A", 1000.0), ("B", 990.0), ("Z", 970.0)]), src, 3,
         2.0, False, False),
        # 回归：同家族不同档位（High/Max）不得因「去括号归一化」而互相匹配（真实 bug）
        ("变体档位不串行(High/Max)",
         rows([("X (High)", 1000.0), ("X (Max)", 990.0)]),
         [{"rank": 1, "model_name": "X (High)", "rating": 1000.0},
          {"rank": 2, "model_name": "X (Max)", "rating": 990.0}], 2, 2.0, False, True),
    ]
    expect = [("PASS", True), ("DRIFT", True), ("FAIL", False), ("DRIFT", True),
              ("FAIL", False), ("DRIFT", True), ("PASS", True)]
    print("离线自检（合成数据，验证判别逻辑）：")
    bad = 0
    for (name, mine, s, want, tol, strict, hard), (exp_verdict, exp_ok) in zip(cases, expect):
        r = analyse(mine, s, want, tol, strict, hard)
        verdict = "PASS" if (r["ok"] and not r["drifted"]) else ("DRIFT" if r["ok"] else "FAIL")
        good = (verdict == exp_verdict and r["ok"] == exp_ok)
        bad += 0 if good else 1
        print(f"  {'✓' if good else '✗'} {name:22s} 期望={exp_verdict:5s} "
              f"实际={verdict:5s}（hard_gate={hard}）")
    print(f"离线自检：{'全部通过' if bad == 0 else f'{bad} 项不符'}")
    return 0 if bad == 0 else 1


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="LMArena 抽样校验（区分转录错误与上游漂移）")
    ap.add_argument("--tol", type=float, default=2.0,
                    help="分数容差（Elo）；差值在此之内视为上游漂移（默认 2.0）")
    ap.add_argument("--fresh-hours", type=float, default=6.0,
                    help="raw 快照新鲜度窗口（小时）；超过则不启用硬门禁，只报漂移（默认 6）")
    ap.add_argument("--strict", action="store_true",
                    help="旧语义：要求行数与内容完全一致（冻结快照回归用）")
    ap.add_argument("--selftest", action="store_true", help="离线自检判别逻辑（不联网）")
    ap.add_argument("--verbose", action="store_true", help="打印翻页进度")
    a = ap.parse_args(argv)

    if a.selftest:
        return selftest()

    tol = 0.0 if a.strict else a.tol
    cache: dict[str, list[dict]] = {}
    n_pass = n_drift = n_fail = n_unver = 0
    hard_gate = True
    max_pool = max(200, max(w[3] for w in SAMPLES) * 4)   # 每个 category 的比对池目标行数

    for group, config, category, want in SAMPLES:
        doc = load_group(group)
        # 快照年龄：决定「这是硬门禁还是仅供参考」（实时榜每天几十 Elo 的漂移是常态）
        gen = parse_stamp(doc.get("generated_at"))
        age_h = ((datetime.now(timezone.utc) - gen.astimezone(timezone.utc)).total_seconds()
                 / 3600) if gen else None
        hard_gate = age_h is not None and age_h <= a.fresh_hours

        # 注意：config=vision 是 config=vision_style_control 的前缀 → 必须要求词边界
        cfg_re = re.compile(rf"config={re.escape(config)}(?![\w-])")
        cat_re = re.compile(rf"category={re.escape(category)}(?![\w-])")
        tbl = next((t for t in doc["tables"]
                    if cfg_re.search(t.get("notes") or "")
                    and cat_re.search(t.get("notes") or "")), None)
        if tbl is None:
            # 退化匹配：按 category_id 含 config+category
            tbl = next((t for t in doc["tables"]
                        if config in str(t.get("category_id", ""))
                        and category in str(t.get("category_id", ""))), None)
        if tbl is None:
            print(f"[SKIP] 未在 {group}.json 找到 config={config} category={category} 的表")
            continue

        # 源侧比对池：翻页到该 category 行数达 max_pool（或整张板取完）为止。
        # 不能只看前 N —— 否则「因漂移掉出前 N」会被误判成转录错误。
        if config not in cache:
            rows: list[dict] = []
            try:
                for off in range(0, MAX_ROWS, 100):
                    page = fetch_rows(config, offset=off, length=100)
                    rows += page
                    got = sum(1 for r in rows if r.get("category") == category)
                    if a.verbose:
                        print(f"      {config}: 已取 {len(rows)} 行"
                              f"（本 category {got}/{max_pool}）", flush=True)
                    if got >= max_pool or len(page) < 100 or len(rows) >= MAX_ROWS:
                        break
                    time.sleep(2.0)  # 温和限速，避免 HF 429
            except RuntimeError as exc:
                # 上游不可用（503/429 打满）不该让整轮崩掉 —— 记 UNAVAILABLE 继续下一张
                print(f"[UNAVAILABLE] {group}:{config}/{category} → 源侧取数失败：{exc}")
                n_unver += 1
                cache[config] = []          # 本轮不再重试同一 config
                continue
            cache[config] = rows
        src_pool = [r for r in cache[config] if r.get("category") == category]

        if not src_pool:
            # 空比较绝不算通过（曾出现「源侧 0 行却报 PASS」的假通过）
            print(f"[UNVERIFIED] {group}:{config}/{category} → 源侧在已抓取的 "
                  f"{len(cache[config])} 行中找不到该 category，未做比较（不计入 PASS）")
            n_unver += 1
            continue

        ranked_pool = [r.get("rank") for r in src_pool if r.get("rank")]
        if ranked_pool and min(ranked_pool) > 1:
            print(f"[WARN] {config}/{category}: 源侧最小 rank={min(ranked_pool)}"
                  "（非 1，榜可能已变动）")

        age_txt = f"快照 {age_h:.1f}h 前" if age_h is not None else "快照时间未知"
        label = (f"{group}:{config}/{category}（我方 {len(tbl['rows'])} 行 / 池 "
                 f"{len(src_pool)} 行 / {age_txt}）")
        result = analyse(tbl["rows"], src_pool, want, tol, a.strict, hard_gate)
        report_one(label, result, tol)
        if not result["ok"]:
            n_fail += 1
        elif result["drifted"]:
            n_drift += 1
        else:
            n_pass += 1

    print(f"\n抽样校验结果：PASS={n_pass}  DRIFT={n_drift}  FAIL={n_fail}  "
          f"UNVERIFIED={n_unver}  （容差 ±{tol} Elo；硬门禁="
          f"{'开启（快照 ≤ ' + str(a.fresh_hours) + 'h）' if hard_gate else '关闭（快照超过 --fresh-hours，仅参考）'}"
          f"{'，strict 模式' if a.strict else ''}）")
    if n_fail:
        print("存在结构性不一致 —— 需人工核对 raw 与源榜（这不是漂移能解释的）")
    elif n_drift:
        print("无结构性错误；DRIFT 项为实时榜正常刷新，不阻塞交付"
              + ("。若刚刷新过数据仍出现 ⚠️ 行，请人工复核该行" if not hard_gate else ""))
    return 1 if n_fail else 0


if __name__ == "__main__":
    raise SystemExit(main())
