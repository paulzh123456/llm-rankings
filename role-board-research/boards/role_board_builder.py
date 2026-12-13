# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""role_board_builder.py — 12 角色榜构建（可复算脚本）

规格真源: `role-board-research/role-standards-spec.md` **v1.1-20261209** (W486-③ 定稿 + W489 三项裁定)
实现: W486-④ (Toolsmith, 2026-12-09) / v1.1 重跑 W489 (2026-12-09)

v1.4 用户钦定缺项规则(2026-12-09,Chief-LLM W499;2026-12-12 W617 改默认值来源) —— **唯一口径**:
  设 s1(0.5,最重要)/s2(0.3)/s3(0.2):
  ① **只缺 1 条且缺的不是 s1**(命中 s1+s2 缺 s3,或命中 s1+s3 缺 s2)
     → 剔除缺失项、剩余权重归一:缺 s3 →(0.5·s1+0.3·s2)/0.8;缺 s2 →(0.5·s1+0.2·s3)/0.7
  ② **其它所有缺项情况**(缺 s1,或同时缺 2 条)→ 每条缺失标准按 **avg[R][s]** 代入,权重不变:
     **W617(2026-12-12 用户指令)**:avg[R][s] = 同一角色内「该标准有实测分」条目的算术均值
     (只用非缺失条目算,不混入其它缺项默认值);某角色某标准无任何样本 → 回退常数 60.0。
     旧口径为常数 0.6(后修正为 60),现已由均值取代。
  ③ 三条全命中:固定 0.5·s1+0.3·s2+0.2·s3(不变)
  ⇒ 单标准模型的得分由该角色均值决定,不再天然满分。

v1.3 用户定稿:主榜=至少一条命中全量;complete 仅标签;聚类修正保留(v1.2 的 primary/reference 撤销)。
v1.2 裁定(Chief-LLM W491):A1 vaani 21→12 / B1 vlabench 02→20 / B2 swe-multimodal 09→01 /
  B3 no-op / B4 liquidai 备注 / A2 不采纳;map §4 计数按 CSV 重算。
v1.1 裁定(Chief-LLM W489):D1 取消方向翻转 / D2 排除计数 40→42 / D3 tiebreak 命中总行数=条目数。

口径(对应规格 §一):
  1 数据源 csv/all-rankings.csv, 只读;不改 raw/csv/任何原数据
  2 排除: 价格目录 2 类 + 性能 1 类 + style_control 副本 42 类;rank 或 score 为空的行跳过
  3 方向: 一律 rank1=最强,无翻转(v1.1)
  4 单类折算: pct=(rank-1)/(n_valid-1);value=100*(1-pct);n_valid<2 的榜跳过
  5 大类聚合: 该模型命中类 value 取 median;命中<2 类标 thin=true;0 命中=该标准无分(不填 0)
  6 角色分: 主榜(三标准齐全)=固定 0.5/0.3/0.2 加权;参考榜(缺 1–2 项)=剔除缺项后权重归一的 partial;
     tiebreak = 第二高分 -> 命中总行数(条目数) -> 模型名
  7 归一: model_norm._norm_model(五段式唯一真源)
  8 小榜: 类行数<10 计入但标 small_board=true
  9 产出只落 role-board-research/boards/;不写 live、不动 pool.*、不动例行任务

用法:
  uv run role-board-research/boards/role_board_builder.py            # 生成 4 个产出文件
  uv run role-board-research/boards/role_board_builder.py --selftest # 只跑自检,不写文件
  uv run role-board-research/boards/role_board_builder.py --out <dir> # 换输出目录
"""
from __future__ import annotations

import argparse
import csv
import importlib.util
import json
import re
import statistics
import sys
from datetime import datetime, timezone
from pathlib import Path

SPEC_VERSION = "v1.4-20261209"
DEFAULT_MISSING_SCORE = 60.0       # v1.4(单位修正 W565):满分 100 分制,缺项默认 60 分
SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parents[1]                      # boards -> role-board-research -> llm-rankings
CSV_PATH = ROOT / "csv" / "all-rankings.csv"
MAP_PATH = ROOT / "role-board-research" / "resource-map.md"
NORM_PATH = ROOT / "model_norm.py"

# D1(v1.1):**不再翻转任何类**。这 5 个曾按 v1.0 要求翻转,实测其 rank 列本身已是质量序
# (rank1 = WER 最低 = 最强),翻转会反号;现保留名单仅供自检「rank1 必须得 100」使用。
FLIPPED: frozenset[str] = frozenset()
FORMER_LOW_IS_STRONG = frozenset({
    "asr_en_main", "asr_multilingual", "tts_en_main",
    "official_hf-audio-open-asr-leaderboard",
    "official_artpark-iisc-vaani-benchmark-v1-0",
})
# 非能力池(规格 §一.2)
EXCLUDE_EXACT = frozenset({"aa_price_catalog", "openrouter_price_catalog", "aa_performance"})
SMALL_BOARD_ROWS = 10          # 类行数 <10 => small_board=true(只标注,不排除)

# 12 角色类 × 3 标准 × 权重(规格 §二,逐字照抄)
ROLES: list[dict] = [
    {"id": "A", "name": "组长/编排决策", "members": ["Chief", "Chief-Dev", "Chief-Jobs", "Chief-LLM",
                                               "Chief-Invest", "Chief-Fin", "Chief-Shop"],
     "standards": [("02", 0.5), ("03", 0.3), ("05", 0.2)]},
    {"id": "B", "name": "架构设计", "members": ["Architect", "Fin-Architect"],
     "standards": [("03", 0.5), ("06", 0.3), ("01", 0.2)]},
    {"id": "C", "name": "软件工程/编码实现", "members": ["Frontend", "Backend", "Toolsmith", "ShopApp"],
     "standards": [("01", 0.5), ("05", 0.3), ("06", 0.2)]},
    {"id": "D", "name": "独立评审/终审", "members": ["Reviewer", "ApplicationReviewer", "Critic", "Auditor"],
     "standards": [("03", 0.5), ("06", 0.3), ("01", 0.2)]},
    {"id": "E", "name": "测试/验证/质检", "members": ["QA", "Verifier", "ShopQA", "JobQA", "Curator"],
     "standards": [("05", 0.5), ("03", 0.3), ("01", 0.2)]},
    {"id": "F", "name": "数据采集/数据工程", "members": ["Harvester", "ShopCrawler", "ShopData", "DocOps"],
     "standards": [("02", 0.5), ("05", 0.3), ("06", 0.2)]},
    {"id": "G", "name": "研究/情报侦察", "members": ["Scout", "ShopScout", "Fin-Data", "Fin-Research"],
     "standards": [("19", 0.5), ("21", 0.3), ("06", 0.2)]},
    {"id": "H", "name": "分析/决策支持", "members": ["Strategist", "Analyst", "Fin-Trading"],
     "standards": [("03", 0.5), ("17", 0.3), ("21", 0.2)]},
    {"id": "I", "name": "知识编译/沉淀", "members": ["Compiler", "Compiler-Fin", "Compiler-HK",
                                              "Compiler-Root", "Archivist"],
     "standards": [("06", 0.5), ("05", 0.3), ("21", 0.2)]},
    {"id": "J", "name": "文书/文档生产", "members": ["CVWriter"],
     "standards": [("07", 0.5), ("08", 0.3), ("05", 0.2)]},
    {"id": "K", "name": "多模态/图文媒体", "members": ["Imaging", "Media"],
     "standards": [("09", 0.5), ("18", 0.3), ("21", 0.2)]},
    {"id": "L", "name": "交付/运维/配置跟踪", "members": ["DevOps", "Tracker", "Gateway", "Integrator"],
     "standards": [("02", 0.5), ("05", 0.3), ("03", 0.2)]},
]

_CAT_RX = re.compile(r"`([a-z0-9][a-z0-9_.\-]*)`\((\d+)\)")
_CLUSTER_RX = re.compile(r"^###\s+(\d{2})\s+(.+?)\s+—\s+([\d,]+)\s*类\s*/\s*([\d,]+)\s*行\s*$")
# W597:显示名净化用的「变体令牌」——括号里全是这些才算变体信息,可整块删
_VARIANT_TOKEN_RX = re.compile(
    r"(?i)^(?:(?:max|high|xhigh|low|medium|thinking|reasoning|non-?thinking|non-?reasoning|"
    r"instant|base|search|trial|preview|detail-?(?:high|low)|codex ?harness|"
    r"high,? ?codex ?harness|medium,? ?codex ?harness|xhigh,? ?codex ?harness)|"
    r"(?:\d{4,8})|(?:\d{2,4}(?:-\d{2}){1,2})|(?:\d+(?:\.\d+)?[kK]))$")


def load_norm_module():
    """只读 import `model_norm.py`(唯一真源);失败即硬失败 —— 归一错则整份产出不可信。"""
    spec = importlib.util.spec_from_file_location("model_norm", NORM_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"无法 load model_norm: {NORM_PATH}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    if not hasattr(mod, "norm_model"):
        raise RuntimeError("model_norm 缺少 norm_model")
    return mod


def parse_clusters(map_path: Path = MAP_PATH) -> dict[str, dict]:
    """解析 resource-map.md §4 的 21 个能力大类 → {编号: {name, declared_classes, declared_rows, categories}}。

    只认 `### NN 名称 — N 类 / M 行` 且紧跟一行反引号清单;遇到 Z0 收尾。
    """
    clusters: dict[str, dict] = {}
    lines = map_path.read_text(encoding="utf-8").splitlines()
    i = 0
    while i < len(lines):
        m = _CLUSTER_RX.match(lines[i].strip())
        if not m:
            if lines[i].startswith("### Z0"):
                break
            i += 1
            continue
        cid, name, n_cls, n_rows = m.group(1), m.group(2), m.group(3), m.group(4)
        cats: list[str] = []
        j = i + 1
        while j < len(lines) and not lines[j].strip():
            j += 1
        if j < len(lines):
            cats = [c for c, _n in _CAT_RX.findall(lines[j])]
        clusters[cid] = {"name": name, "declared_classes": int(n_cls.replace(",", "")),
                         "declared_rows": int(n_rows.replace(",", "")), "categories": cats}
        i = j + 1
    return clusters


def is_excluded(cat: str) -> str | None:
    """返回排除原因(规格 §一.2);None=保留。"""
    if cat in EXCLUDE_EXACT:
        return "price_or_performance_catalog"
    if "style_control" in cat:
        return "style_control_duplicate"
    return None


def csv_categories() -> set[str]:
    """CSV 里的全部 category_id(只读,用于 v1.2① 全类覆盖自检)。"""
    out: set[str] = set()
    with CSV_PATH.open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            out.add((row.get("category_id") or "").strip())
    out.discard("")
    return out


def load_rows(categories: set[str]) -> dict[str, list[dict]]:
    """读 csv,只保留目标 category 且 rank/score 均非空的行(空分≠0 分)。"""
    per_cat: dict[str, list[dict]] = {c: [] for c in categories}
    with CSV_PATH.open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            cid = (row.get("category_id") or "").strip()
            if cid not in per_cat:
                continue
            rank_raw = (row.get("rank") or "").strip()
            score_raw = (row.get("score") or "").strip()
            if not rank_raw or not score_raw:
                continue
            try:
                rank = int(float(rank_raw))
            except ValueError:
                continue
            if rank < 1:
                continue
            model = (row.get("model") or "").strip()
            if not model:
                continue
            per_cat[cid].append({"model": model, "rank": rank})
    return per_cat


def class_values(rows: list[dict], cat: str, norm) -> tuple[dict[str, dict], int]:
    """单类折算:返回 ({norm_key: {value, rank, display}}, n_valid);n_valid<2 返回空。"""
    n = len(rows)
    if n < 2:
        return {}, n
    out: dict[str, dict] = {}
    for r in rows:
        pct = (r["rank"] - 1) / (n - 1)
        # v1.1(D1):一律 rank1=最强,无翻转
        value = 100.0 * (1.0 - pct)
        key = norm.norm_model(r["model"])
        prev = out.get(key)
        # 同一归一键在同一榜出现多次(不同写法/档位被归并):取**最好**名次那条,并留痕
        if prev is None or r["rank"] < prev["rank"]:
            out[key] = {"value": round(value, 4), "rank": r["rank"], "display": r["model"],
                        "duplicate_rows": (prev["duplicate_rows"] + 1) if prev else 0}
        else:
            prev["duplicate_rows"] += 1
    return out, n


def build_cluster_scores(cat_values: dict[str, dict[str, dict]], cluster_of: dict[str, str],
                         cat_rows: dict[str, int]) -> dict[str, dict[str, dict]]:
    """把单类值聚成「归一模型 × 能力大类」的 median,并记来源类清单。"""
    per: dict[str, dict[str, dict]] = {}
    for cat, vals in cat_values.items():
        cid = cluster_of.get(cat)
        if cid is None:
            continue
        small = cat_rows.get(cat, 0) < SMALL_BOARD_ROWS
        for key, v in vals.items():
            slot = per.setdefault(key, {}).setdefault(
                cid, {"values": [], "classes": [], "small_boards": []})
            slot["values"].append(v["value"])
            slot["classes"].append({"category": cat, "value": v["value"], "pct_rank": v["rank"],
                                    "n_rows": cat_rows.get(cat, 0), "small_board": small,
                                    "duplicate_rows": v["duplicate_rows"]})
            if small:
                slot["small_boards"].append(cat)
    out: dict[str, dict[str, dict]] = {}
    for key, by_cluster in per.items():
        out[key] = {}
        for cid, slot in by_cluster.items():
            vals = slot["values"]
            out[key][cid] = {
                "score": round(statistics.median(vals), 4),
                "classes_hit": len(vals),
                "thin": len(vals) < 2,
                "small_board": bool(slot["small_boards"]),
                "classes": sorted(slot["classes"], key=lambda x: -x["value"]),
            }
    return out


def role_score(parts: list[tuple[str, float, float | None]],
               avg: dict[str, float] | None = None) -> tuple[float | None, str]:
    """v1.4 缺项规则 → (board_score, policy)。

    `parts` 按 s1/s2/s3 顺序给 (cluster, weight, score|None)。policy ∈
    {all_hit, renorm_miss_s2, renorm_miss_s3, default_miss_s1, default_miss_s2_s3,
     default_only_s1, default_only_s2, default_only_s3}。

    W617(2026-12-12 用户指令):缺项默认值从常数 `DEFAULT_MISSING_SCORE` 改为
    **`avg[cluster]`** —— 同一角色内「该标准有实测分」的条目的算术均值。
    `avg` 缺失/某标准无任何样本时回退 `DEFAULT_MISSING_SCORE`(60.0)。
    """
    hits = [(w, s) for (_c, w, s) in parts if s is not None]
    miss = [(c, w) for (c, w, s) in parts if s is None]
    if not hits:
        return None, "zero_hit"
    if not miss:
        return sum(w * s for w, s in hits), "all_hit"
    # ① 只缺 1 条且缺的不是 s1(s1 必命中)→ 剔除缺失项、剩余权重归一(不变)
    if len(miss) == 1 and parts[0][2] is not None:
        wsum = sum(w for w, _s in hits)
        mi = next(i for i, (_c, _w, s) in enumerate(parts) if s is None) + 1
        return sum(w * s for w, s in hits) / wsum, f"renorm_miss_s{mi}"

    # ② 其余(缺 s1 或同时缺 2 条)→ 缺失项按该角色该标准的均值代入,权重不变
    def _fill(cid: str) -> float:
        if avg:
            v = avg.get(cid)
            if v is not None:
                return float(v)
        return DEFAULT_MISSING_SCORE

    total = sum(w * (_fill(c) if s is None else s) for (c, w, s) in parts)
    if len(hits) == 2:
        return total, "default_miss_s1"
    only = next(i for i, (_c, _w, s) in enumerate(parts) if s is not None) + 1
    return total, f"default_only_s{only}"


def role_standard_averages(cluster_scores: dict[str, dict[str, dict]],
                           role: dict) -> tuple[dict[str, float], dict[str, int]]:
    """W617:某角色下每个标准 s 的均值 = 该角色内「s 有实测分」条目的 s 分算术均值。

    只用 s 非缺失的条目算,绝不把别的缺项默认值混进分母;
    某标准全角色无样本 → 不写入返回(调用方回退 DEFAULT_MISSING_SCORE)。
    返回 ({cluster_id: avg}, {cluster_id: n_samples})。
    """
    acc: dict[str, list[float]] = {}
    for _key, by_cluster in cluster_scores.items():
        for cid, _weight in role["standards"]:
            slot = by_cluster.get(cid)
            if slot is None or slot.get("score") is None:
                continue
            acc.setdefault(cid, []).append(float(slot["score"]))
    avgs = {cid: round(sum(xs) / len(xs), 4) for cid, xs in acc.items() if xs}
    return avgs, {cid: len(xs) for cid, xs in acc.items()}


_W608_CTX_RX = re.compile(r"^\d+(?:\.\d+)?k$", re.IGNORECASE)
# 基础名尾的变体后缀(刻意不含 "pro": Kimi K3.1 Pro / MiMo-V2.5-Pro /
# DeepSeek-V4-Pro 的 pro 是模型名一部分,剥了会把不同模型并成一条)
_W608_BASE_SUFFIXES = (
    "nonreasoning", "nonthinking", "codexharness", "highcodexharness",
    "mediumcodexharness", "xhighcodexharness", "detailhigh", "detaillow",
    "thinking", "reasoning", "preview", "instant", "search", "base",
    "fallback", "default", "xhigh", "medium", "high", "max", "low",
)


def w608_base_key(norm_key) -> str:
    """W608 聚合身份 key(只在 builder 内生效,不改 model_norm 唯一真源)。

    剥 `|v=` 整段(effort 档 + thinking/base/reasoning 等非 effort 值)、
    剥 `|d=` 整段(4 位短日期按前缀剥,不按 8 位日期正则)、
    剥 `|p=` 中的上下文长度段(32k/128k),**保留参数规模段**(27b/a95b/2.4t);
    基础名尾变体后缀按上表剥离,但不含 pro。幂等。
    """
    s = str(norm_key or "").strip()
    if not s:
        return ""
    parts = s.split("|")
    base = parts[0]
    changed = True
    while changed:
        changed = False
        for suf in sorted(set(_W608_BASE_SUFFIXES), key=len, reverse=True):
            if base.endswith(suf) and len(base) > len(suf) + 1:
                base = base[: -len(suf)]
                changed = True
                break
    keep = [base]
    for seg in parts[1:]:
        if seg.startswith("v=") or seg.startswith("d="):
            continue
        if seg.startswith("p="):
            vals = [v for v in seg[2:].split("_") if v and not _W608_CTX_RX.match(v)]
            if vals:
                keep.append("p=" + "_".join(vals))
            continue
        keep.append(seg)
    return "|".join(keep)


def select_role_entries(entries: list[dict], norm) -> tuple[list[dict], dict]:
    """W597 covmax:同一 base_key 的变体条目里**选一个代表**,其余吸收(不进榜)。

    规则(Chief-LLM W597 拍板):
      1. 按 builder 内置的 `w608_base_key(norm_key)` 分组:剥 v=/d= 整段、剥 p= 里的
         上下文长度段(保参数规模),基础名尾变体后缀按 W608 表剥离(不剥 pro)
      2. 基础名条目(key == base_key)存在时,兄弟条目须 `boards_hit >= 基础名 boards_hit`
         才有资格当代表 —— 防止「命中 1 簇却虚高」的稀疏变体顶替完整条目
         (实测 `gptoss|p=120b|v=high` 64.56/hit=1 会顶掉完整条目 21.85/hit=10);
      3. 在合格集合里取**命中簇数最多**者;同覆盖取 **board_score 最高**;再同则按 key 升序(稳定)。

    返回 (代表条目列表, 统计)。被吸收的条目合入代表的 `variant_keys`,**分数不参与任何加权**
    (纯选取,不做 max 之外的合成)。
    """
    # W608: 统一用 builder 内置的 w608_base_key 分组。
    # 不再调用 norm.base_key —— 旧实现 `parts = base.split("|")` 会把 d=/p= 段整段丢掉
    # (例: qwen38|p=27b -> qwen38),把不同模型误并成一条。
    groups: dict[str, list[dict]] = {}
    for e in entries:
        groups.setdefault(w608_base_key(e["norm_key"]), []).append(e)
    kept: list[dict] = []
    stat = {"groups": len(groups), "multi_variant_groups": 0, "absorbed": 0,
            "picked_sibling": 0}
    for bk, members in groups.items():
        base = next((m for m in members if m["norm_key"] == bk), None)
        if base is not None:
            eligible = [m for m in members if m["boards_hit"] >= base["boards_hit"]]
            if not eligible:
                eligible = [base]
        else:
            eligible = members
        top_hits = max(m["boards_hit"] for m in eligible)
        cands = [m for m in eligible if m["boards_hit"] == top_hits]
        winner = max(cands, key=lambda m: (m["board_score"], -len(m["norm_key"]), m["norm_key"]))
        if len(members) > 1:
            stat["multi_variant_groups"] += 1
            stat["absorbed"] += len(members) - 1
            if winner["norm_key"] != bk:
                stat["picked_sibling"] += 1
        # ⚠ 榜条目的 norm_key 必须是 **base_key**:消费端(role_key_candidates)用网关 id 产出的
        # 正是 base_key 形式,若这里留变体 key(`glm53|v=max`),池里的 `codearts/glm-5.3` 就匹配不上、
        # 整条变无分。代表条目的原 key 记在 representative_key 留痕。
        kept_entry = dict(winner)
        kept_entry["representative_key"] = winner["norm_key"]
        kept_entry["norm_key"] = bk
        kept_entry["variant_keys"] = sorted(m["norm_key"] for m in members)
        kept_entry["variants_n"] = len(members)
        kept.append(kept_entry)
    return kept, stat


def _clean_display(name: str) -> str:
    """W597 显示名净化:「Kimi K3.1 Pro (Max)」→「Kimi K3.1 Pro」。

    只去**变体信息**:括号里全部是档位词/日期/上下文长度时整块删除(如 `(Max)`、
    `(High, 32K, 20251101)`、`(0905)`);含参数规模等实质信息时保留(如 `(27B)`、`(A3B)`)。
    末尾 `-Preview`/` Preview`/`-Trial` 一并去掉。**只动显示,不动 norm_key。**
    """
    s = str(name or "").strip()
    if not s:
        return s

    def _repl(m):
        toks = [t for t in re.split(r"[,\s]+", m.group(1).strip()) if t]
        if toks and all(_VARIANT_TOKEN_RX.match(t) for t in toks):
            return ""
        return m.group(0)

    for _ in range(3):
        new = re.sub(r"\s*\(([^()]*)\)", _repl, s).strip()
        if new == s:
            break
        s = new
    # 名字里内嵌的日期快照(`DeepSeek-V4.1-Flash-20260910` / `-0905`)也是变体信息
    s = re.sub(r"(?i)[\s\-_]+(?:19|20)\d{6}$", "", s).strip()
    s = re.sub(r"(?i)[\s\-_]+(?:\d{2,4}-\d{2}(?:-\d{2})?)$", "", s).strip()
    s = re.sub(r"(?i)[\s\-_]+(?:trial|preview)$", "", s).strip()
    return re.sub(r"\s{2,}", " ", s).strip() or str(name).strip()


def build_display_map(display_of: dict[str, list[str]], norm) -> dict[str, str]:
    """全量显示名净化 + 同名冲突回退。

    冲突只在**不同 base_key 组之间**判:同一模型的 `(Max)`/`(High)` 变体净化后同名是**预期**
    (它们本来就合并成一条),不算冲突。真正要防的是 `Hy4 Preview` 与 `Hy4` 这种不同模型
    净化成同一个名字 —— 那两者一律回退原始显示名,避免榜里出现两条同名不同 key 的行。
    """
    raw = {k: (v[0] if v else k) for k, v in display_of.items()}
    cleaned = {k: _clean_display(n) for k, n in raw.items()}
    by_base: dict[str, str] = {}
    for k, name in cleaned.items():
        by_base.setdefault(w608_base_key(k), name)
    counts: dict[str, list[str]] = {}
    for bk, name in by_base.items():
        counts.setdefault(name.lower(), []).append(bk)
    collided = {bk for keys in counts.values() if len(keys) > 1 for bk in keys}
    for k in cleaned:
        if w608_base_key(k) in collided:
            cleaned[k] = raw[k]
    return cleaned


def build_roles(cluster_scores: dict[str, dict[str, dict]], display_of: dict[str, list[str]],
                hit_rows_of: dict[str, int], norm=None,
                display_map: dict[str, str] | None = None) -> dict[str, dict]:
    """12 角色榜:主榜全量(≥1 命中) + v1.4 缺项规则 + tiebreak(第二高分 → 命中条目数 → 模型名)。

    W597:传 `norm` 时先按 base_key 做 covmax 选代表(`select_role_entries`),同模型只出一条;
    不传则退化为旧行为(一 key 一条),便于对照。
    """
    boards: dict[str, dict] = {}
    for role in ROLES:
        entries: list[dict] = []
        # W617:先按该角色内「有实测分」的条目算每个标准的均值,作为缺项默认值的来源
        avgs, avg_n = role_standard_averages(cluster_scores, role)
        for key, by_cluster in cluster_scores.items():
            parts: list[dict] = []
            for cid, weight in role["standards"]:
                slot = by_cluster.get(cid)
                if slot is None:
                    parts.append({"cluster": cid, "weight": weight, "score": None,
                                  "classes_hit": 0, "thin": False, "small_board": False})
                else:
                    parts.append({"cluster": cid, "weight": weight, "score": slot["score"],
                                  "classes_hit": slot["classes_hit"], "thin": slot["thin"],
                                  "small_board": slot["small_board"]})
            available = [p for p in parts if p["score"] is not None]
            if not available:
                continue                      # 三条全未命中 => 不入该榜(设计行为,不填 0)
            complete = len(available) == len(parts)
            ordered = [(p["cluster"], p["weight"], p["score"]) for p in parts]   # s1/s2/s3 顺序
            score, policy = role_score(ordered, avgs)
            assert score is not None
            score = round(score, 4)
            scores_sorted = sorted((p["score"] for p in available), reverse=True)
            second = scores_sorted[1] if len(scores_sorted) > 1 else scores_sorted[0]
            missing = [p["cluster"] for p in parts if p["score"] is None]
            entries.append({
                "norm_key": key,
                "display_name": (display_map or {}).get(key) or display_of[key][0],
                "display_names": display_of[key],
                "complete": complete,
                "board_score": score,
                "missing_policy": policy,
                "standards": {p["cluster"]: {"weight": p["weight"], "score": p["score"],
                                             "classes_hit": p["classes_hit"],
                                             "thin": p["thin"],
                                             "small_board": p["small_board"]} for p in parts},
                "boards_hit": sum(p["classes_hit"] for p in available),
                "hit_rows": hit_rows_of.get(key, 0),
                "missing": missing,
                "thin": any(p["thin"] for p in available),
                "_second": round(second, 4),
            })
        raw_n = len(entries)
        agg_stat: dict = {}
        if norm is not None:
            entries, agg_stat = select_role_entries(entries, norm)
        def _sortkey(e):     # tiebreak:board_score -> 第二高分 -> 命中总行数 -> 模型名
            return (-e["board_score"], -e["_second"], -e["hit_rows"], e["display_name"].lower())
        entries.sort(key=_sortkey)
        for i, e in enumerate(entries, 1):
            e["rank"] = i
        for e in entries:
            e.pop("_second", None)
        boards[role["id"]] = {"role": role, "board": entries, "ranked_n": len(entries),
                              "complete_n": sum(1 for e in entries if e["complete"]),
                              "missing_n": sum(1 for e in entries if not e["complete"]),
                              "variant_entries_before": raw_n,
                              "aggregate": agg_stat,
                              "std_avgs": avgs, "std_avg_n": avg_n}
    return boards


def selftest(clusters: dict[str, dict], kept_cats: list[str], cat_rows: dict[str, int],
             cat_values: dict[str, dict[str, dict]], boards: dict[str, dict],
             all_csv_cats: set[str] | None = None, norm=None) -> list[str]:
    """自检(规格 §四 的机器可判部分):返回问题列表,空=全过。

    期望值由**数据**推:CSV 335 类 = §4 的 332 类(21 大类) + Z0/Z1 非能力 3 类;
    332 里 style_control 实测 **42** 类(规格正文写 40,少算了
    `arena_document_style_control_overall` 与 `arena_search_style_control_overall`)
    ⇒ 保留 290 类。按规格「排除 style_control 副本」的**规则**执行(42 全排),不按正文数字 40。
    """
    problems: list[str] = []
    if len(clusters) != 21:
        problems.append(f"能力大类数 {len(clusters)} != 21")
    if len(kept_cats) != 290:
        problems.append(f"排除后类数 {len(kept_cats)} != 290(=332-42)")
    leaked = [c for c in kept_cats if is_excluded(c)]
    if leaked:
        problems.append(f"排除类残留: {leaked[:5]}")
    outside = [c for c in EXCLUDE_EXACT if c in kept_cats]
    if outside:
        problems.append(f"Z0/Z1 非能力类被载入: {outside}")
    # 方向(v1.1/D1):原 5 个「低=强」类**不再翻转** —— 其 rank1 必须得满分 100
    checked_flip = 0
    for cat in sorted(FORMER_LOW_IS_STRONG):
        if cat not in cat_values or not cat_values[cat]:
            continue
        vals = sorted(cat_values[cat].values(), key=lambda v: v["rank"])
        if len(vals) < 2:
            continue
        checked_flip += 1
        if abs(vals[0]["value"] - 100.0) > 1e-6:
            problems.append(f"D1 未生效: {cat} rank1={vals[0]['value']} != 100")
        if vals[0]["value"] <= vals[-1]["value"]:
            problems.append(f"D1 方向异常: {cat} rank1={vals[0]['value']} 末位={vals[-1]['value']}")
    if checked_flip != 5:
        problems.append(f"D1 抽查覆盖不足: 只校验到 {checked_flip}/5 个原低=强类")
    # 普通类抽 3 个:rank1 必须最高
    plain = [c for c in kept_cats if c not in FORMER_LOW_IS_STRONG][:3]
    for cat in plain:
        vals = sorted(cat_values[cat].values(), key=lambda v: v["rank"])
        if len(vals) >= 2 and vals[0]["value"] < vals[-1]["value"]:
            problems.append(f"方向异常: {cat} rank1={vals[0]['value']} 末位={vals[-1]['value']}")
    # 降序无乱序 + 分数区间(计分复算见下方 v1.4②,按缺项规则)
    for rid, b in boards.items():
        scores = [e["board_score"] for e in b["board"]]
        if scores != sorted(scores, reverse=True):
            problems.append(f"{rid} 榜未降序")
        for e in b["board"]:
            if not (0.0 <= e["board_score"] <= 100.0):
                problems.append(f"{rid} {e['norm_key']} 分数越界 {e['board_score']}")
                break
            if not any(v["score"] is not None for v in e["standards"].values()):
                problems.append(f"{rid} {e['norm_key']} 无任何可用标准却入榜")
                break
    # v1.2 新校验 ①「CSV 全类覆盖」:每个 CSV category 必须落在 21 cluster ∪ Z0/Z1
    #  注意:比的是**未排除**的 cluster 全集(style_control 也在 map 里,只是下游排除)
    if all_csv_cats is not None:
        in_clusters = {c for info in clusters.values() for c in info["categories"]}
        uncovered = sorted(set(all_csv_cats) - in_clusters - set(EXCLUDE_EXACT))
        if uncovered:
            problems.append(f"v1.2① CSV 漏类 {len(uncovered)}: {uncovered[:5]}")
        if len(in_clusters) != 332:
            problems.append(f"v1.2① map §4 列出类数 {len(in_clusters)} != 332")
    # v1.3 新校验 ②「主榜每条至少命中一条标准」(12 类全量)
    for rid, b in boards.items():
        bad = [e["norm_key"] for e in b["board"]
               if not any(v["score"] is not None for v in e["standards"].values())]
        if bad:
            problems.append(f"v1.3② {rid} 有 {len(bad)} 条零命中却入榜: {bad[:3]}")
    # v1.3/v1.4 校验 ②「缺项规则加权复算一致」(六种组合逐条,±0.01)
    combo_stat: dict[str, int] = {}
    for rid, b in boards.items():
        avgs = b.get("std_avgs") or {}
        for e in b["board"]:
            parts = [(c, v["weight"], v["score"])
                     for c, v in e["standards"].items()]
            got, policy = role_score(parts, avgs)
            if got is None or abs(round(got, 4) - e["board_score"]) > 0.01:
                problems.append(f"v1.4② {rid} {e['norm_key']} 缺项复算不符 {got} != {e['board_score']}")
                break
            if policy != e["missing_policy"]:
                problems.append(f"v1.4② {rid} {e['norm_key']} policy 不符 {policy} != {e['missing_policy']}")
                break
            combo_stat[policy] = combo_stat.get(policy, 0) + 1
    # v1.4 校验 ②b「单标准条 board_score 必然 < 100」——W617 起上界由该角色均值决定
    for rid, b in boards.items():
        avgs = b.get("std_avgs") or {}
        for e in b["board"]:
            avail = [v["score"] for v in e["standards"].values() if v["score"] is not None]
            if len(avail) == 1 and e["board_score"] >= 100.0:
                problems.append(f"v1.4②b {rid} {e['norm_key']} 单标准却 >=100: {e['board_score']}")
                break
            if len(avail) == 1:
                # 单标准条得分必须等于「该标准实测分×权重 + 其余两条均值×权重」
                only_c = next(c for c, v in e["standards"].items() if v["score"] is not None)
                exp = 0.0
                for c, v in e["standards"].items():
                    fill = v["score"] if v["score"] is not None else avgs.get(c, DEFAULT_MISSING_SCORE)
                    exp += v["weight"] * fill
                if abs(round(exp, 4) - e["board_score"]) > 0.01:
                    problems.append(f"W617 {rid} {e['norm_key']} 单标准({only_c}) 均值代入不符 "
                                    f"{round(exp, 4)} != {e['board_score']}")
                    break
    # v1.4 校验 ④「条数与 v1.3 完全一致」
    V13_COUNTS = {"A": 816, "B": 983, "C": 919, "D": 983, "E": 952, "F": 728,
                  "G": 949, "H": 969, "I": 932, "J": 521, "K": 1041, "L": 816}
    if norm is not None:
        # W597:名称归一层生效 ⇒ 条数必然少于 v1.3 的逐变体计数;改为校验
        # ① 不多于 v1.3 条数;② 每条 base_key 唯一(同模型只出一条);③ 代表条目满足 covmax 资格。
        for rid, exp in V13_COUNTS.items():
            got = boards[rid]["ranked_n"]
            if got > exp:
                problems.append(f"W597 条数 {rid} {got} > v1.3 的 {exp}(聚合只能减少)")
            if got == exp and boards[rid]["variant_entries_before"] != exp:
                problems.append(f"W597 {rid} 聚合前后条数相同但 variant_entries_before="
                                f"{boards[rid]['variant_entries_before']} != {exp}")
        for rid, b in boards.items():
            seen: dict[str, str] = {}
            for e in b["board"]:
                bk = w608_base_key(e["norm_key"])
                if bk in seen:
                    problems.append(f"W597 {rid} 同 base_key 出多条: {bk} -> "
                                    f"{seen[bk]} & {e['norm_key']}")
                    break
                seen[bk] = e["norm_key"]
                if bk != e["norm_key"] and bk in {x["norm_key"] for x in b["board"]}:
                    problems.append(f"W597 {rid} 基础名 {bk} 与其变体 {e['norm_key']} 同时入榜")
                    break
                if e.get("variants_n", 1) > 1 and not e.get("variant_keys"):
                    problems.append(f"W597 {rid} {e['norm_key']} 变体数>1 却无 variant_keys 留痕")
                    break
    for rid, exp in V13_COUNTS.items():
        if norm is None and boards[rid]["ranked_n"] != exp:
            problems.append(f"v1.4④ {rid} 条数 {boards[rid]['ranked_n']} != v1.3 的 {exp}")
    # 小榜标注存在性
    if not any(row < SMALL_BOARD_ROWS for row in cat_rows.values()):
        problems.append("未发现行数<10 的小榜(疑似 small_board 判定失效)")
    return problems


def selftest_w608_units() -> list[str]:
    """W608 合成单测(不读 CSV):base_key / covmax 选代表 / display_name 净化各覆盖。"""
    bad: list[str] = []
    # ① base_key:剥 v= / d= / p=ctx,保 p=params,不剥 pro,幂等
    cases = {
        "kimik31pro|v=max": "kimik31pro",
        "qwen38|p=27b": "qwen38|p=27b",
        "qwen38|d=0902|v=max": "qwen38",
        "claudeopus45|d=1101|p=32k|v=high": "claudeopus45",
        "mimov25pro": "mimov25pro",
        "deepseekv4propreview": "deepseekv4pro",
        "qwen38|p=27b|v=high": "qwen38|p=27b",
    }
    for src, exp in cases.items():
        got = w608_base_key(src)
        if got != exp:
            bad.append(f"W608-unit base_key({src!r})={got!r} != {exp!r}")
        if w608_base_key(got) != got:
            bad.append(f"W608-unit base_key 非幂等: {got!r}")
    # ② 同 base 去重 + covmax:同覆盖取最高分
    def _e(key, score, hits):
        return {"norm_key": key, "board_score": score, "boards_hit": hits,
                "display_name": key, "_second": score}
    kept, stat = select_role_entries([
        _e("glm53", 70.0, 5), _e("glm53|v=max", 89.5, 5), _e("glm53|d=0514", 60.0, 3),
    ], None)
    if len(kept) != 1:
        bad.append(f"W608-unit 同 base 未去重: kept_n={len(kept)}")
    elif kept[0]["norm_key"] != "glm53" or kept[0]["board_score"] != 89.5:
        bad.append(f"W608-unit covmax 选错: {kept[0]['norm_key']}/{kept[0]['board_score']}")
    elif sorted(kept[0]["variant_keys"]) != sorted(["glm53", "glm53|v=max", "glm53|d=0514"]):
        bad.append(f"W608-unit variant_keys 丢失: {kept[0]['variant_keys']}")
    # ②b 基础名存在时兄弟须 boards_hit >= 基础名(防稀疏虚高顶替)
    kept2, _ = select_role_entries([
        _e("glm53", 87.0, 10), _e("glm53|v=max", 95.0, 1),
    ], None)
    if len(kept2) != 1 or kept2[0]["board_score"] != 87.0:
        bad.append(f"W608-unit 稀疏变体顶替基础名: got={kept2[0]['board_score'] if kept2 else '-'}")
    # ③ display_name 净化
    for raw, exp in {
        "Kimi K3.1 Pro (Max)": "Kimi K3.1 Pro",
        "Claude Opus 4.5 (High, 32K, 20251101)": "Claude Opus 4.5",
        "DeepSeek-V4.1-Flash-Preview": "DeepSeek-V4.1-Flash",
    }.items():
        got = _clean_display(raw)
        if got != exp:
            bad.append(f"W608-unit _clean_display({raw!r})={got!r} != {exp!r}")
    return bad


def coverage_stats(boards: dict[str, dict], cat_rows: dict[str, int]) -> list[str]:
    """规格外的**质量观测**(不改口径,只报告):各榜 top20 里 thin / 单类 / 小榜 占比。"""
    out = []
    for rid, b in boards.items():
        top = b["board"][:20]
        thin_only = sum(1 for e in top if sum(1 for v in e["standards"].values() if v["score"] is not None) == 1)
        small_only = sum(1 for e in top
                         if all(v["small_board"] for v in e["standards"].values() if v["score"] is not None))
        perfect = sum(1 for e in top if e["board_score"] >= 99.999)
        out.append(f"  {rid} top20: 仅1项标准={thin_only} 仅命中<10行小榜={small_only} 满分100={perfect}")
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=f"12 角色榜构建(规格 {SPEC_VERSION})")
    ap.add_argument("--out", default=None, help="输出目录(默认本脚本所在 boards/)")
    ap.add_argument("--selftest", action="store_true", help="只跑自检,不写文件")
    args = ap.parse_args(argv)

    out_dir = Path(args.out).resolve() if args.out else SCRIPT_DIR
    norm = load_norm_module()
    clusters = parse_clusters()
    all_csv_cats = csv_categories()

    # 展平 21 大类 → 类清单(去排除项)
    cluster_of: dict[str, str] = {}
    declared_excluded: dict[str, str] = {}
    for cid, info in clusters.items():
        for cat in info["categories"]:
            why = is_excluded(cat)
            if why:
                declared_excluded[cat] = why
            else:
                cluster_of[cat] = cid
    kept_cats = sorted(cluster_of)

    per_cat = load_rows(set(kept_cats))
    cat_rows = {c: len(rows) for c, rows in per_cat.items()}
    cat_values: dict[str, dict[str, dict]] = {}
    skipped_thin_boards: dict[str, int] = {}
    for cat, rows in per_cat.items():
        vals, n = class_values(rows, cat, norm)
        if not vals:
            skipped_thin_boards[cat] = n
            continue
        cat_values[cat] = vals

    cluster_scores = build_cluster_scores(cat_values, cluster_of, cat_rows)

    display_of: dict[str, list[str]] = {}
    hit_rows_of: dict[str, int] = {}
    for cat, vals in cat_values.items():
        for key, v in vals.items():
            display_of.setdefault(key, [])
            if v["display"] not in display_of[key]:
                display_of[key].append(v["display"])
            hit_rows_of[key] = hit_rows_of.get(key, 0) + 1
    for key in display_of:
        display_of[key].sort(key=lambda s: (len(s), s))

    boards = build_roles(cluster_scores, display_of, hit_rows_of, norm=norm,
                         display_map=build_display_map(display_of, norm))
    problems = selftest(clusters, kept_cats, cat_rows, cat_values, boards, all_csv_cats,
                        norm=norm)
    problems += selftest_w608_units()

    # ---- 自检输出(始终打印,便于贴回执) ----
    print(f"SPEC {SPEC_VERSION}")
    print(f"能力大类={len(clusters)} 保留类={len(kept_cats)} 实际有榜类={len(cat_values)} "
          f"总行数={sum(cat_rows.values())}")
    print(f"排除: style_control={sum(1 for v in declared_excluded.values() if v == 'style_control_duplicate')} "
          f"价格/性能={sum(1 for v in declared_excluded.values() if v == 'price_or_performance_catalog')} "
          f"n_valid<2 跳过榜={len(skipped_thin_boards)}")
    print(f"归一模型数={len(cluster_scores)}  原低=强类(现不翻转)命中="
          f"{sorted(c for c in FORMER_LOW_IS_STRONG if c in cat_values)}")
    for rid, b in boards.items():
        top = b["board"][0] if b["board"] else None
        zero = b["variant_entries_before"] - b["ranked_n"]
        print(f"  {rid} {b['role']['name']:18s} 主榜={b['ranked_n']:5d} 齐全={b['complete_n']:5d} "
              f"缺项={b['missing_n']:5d} 聚合吸收={b['variant_entries_before']-b['ranked_n']:4d} "
              f"三标准全未命中={zero:5d} "
              f"#1={top['display_name'] if top else '-'} ({top['board_score'] if top else '-'})")
    for line in coverage_stats(boards, cat_rows):
        print(line)
    if problems:
        for p in problems:
            print(f"SELFTEST_FAIL: {p}", file=sys.stderr)
    else:
        print("SELFTEST ok")
    if args.selftest:
        return 1 if problems else 0

    # ---- 产出 ----
    out_dir.mkdir(parents=True, exist_ok=True)
    generated = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")

    detail = {
        "spec_version": SPEC_VERSION,
        "generated_at": generated,
        "clusters": {cid: {"name": info["name"], "n_categories": len(selected),
                           "categories": selected}
                     for cid, info in clusters.items()
                     for selected in [[c for c in info["categories"] if c in cluster_of]]},
        "models": {key: {cid: slot for cid, slot in by.items()}
                   for key, by in sorted(cluster_scores.items())},
    }

    boards_json = {
        "spec_version": SPEC_VERSION,
        "generated_at": generated,
        "source": {"csv": str(CSV_PATH), "csv_rows_total": 42564,
                   "map": str(MAP_PATH), "norm": str(NORM_PATH)},
        "rules": {
            "class_value": "pct=(rank-1)/(n_valid-1); value=100*(1-pct)(v1.1:一律 rank1=最强,无翻转); n_valid<2 跳过",
            "cluster": "大类内命中类 value 取 median;命中<2 类标 thin",
            "role_score": "v1.4:见 missing_policy(六种组合);三条全命中=0.5·s1+0.3·s2+0.2·s3",
            "missing_policy": {
                "renorm_when": "只缺 1 条且缺的不是 s1(命中 s1+s2 缺 s3 → /0.8;命中 s1+s3 缺 s2 → /0.7):剔除缺失项、剩余权重归一",
                "default_avg_when": "其它所有缺项情况(缺 s1,或同时缺 2 条):每条缺失标准按「该角色该标准"
                                    "的实测均值 avg[R][s]」代入、权重不变(W617 2026-12-12 用户指令)",
                "avg_definition": "avg[R][s] = 该角色内所有「s 有实测分」条目的 s 分算术均值;"
                                  "只用 s 非缺失条目计算,不混入其它缺项默认值",
                "fallback_when_no_sample": "某角色某标准无任何实测条目 → 该标准回退常数 60.0",
                "fallback_value": DEFAULT_MISSING_SCORE,
                "default_value": DEFAULT_MISSING_SCORE,
                "single_hit_upper_bounds": "单标准条 = 0.5·实测 + 其余两条按 avg[R][s] 代入;"
                                           "仅当均值均为 100 时可达 100,常态 <100",
            },
            "coverage": "每张角色榜收录该角色 3 条标准中至少一条命中的全部模型(三条全未命中则不入该榜=设计行为)",
            "complete": "complete=true 表示三条标准全命中;仅作标签/对照视图,不改主榜数值",
            "tiebreak": "board_score 降序 → 第二高分 → 命中总行数 → 模型名",
            "weights": [0.5, 0.3, 0.2],
            "name_aggregation": {
                "since": "W597-20261211(用户拍板 covmax + K2)",
                "base_key": "剥 v=(effort 档) + 剥 d=(日期快照) + 剥 p= 里的上下文长度段"
                            "(4k/8k/16k/32k/40k/80k/128k/256k);保留 p= 的参数规模段"
                            "(7b/27b/2.4t/30b_a3b/a95b…);基础名尾 -Trial/-Preview 不参与合并",
                "representative": "同 base_key 内取命中簇数最多者为代表,同覆盖取 board_score 最高;"
                                  "基础名存在时兄弟须 boards_hit>=基础名 才有资格(防稀疏虚高顶替)",
                "absorbed": "被吸收变体只在 variant_keys 留痕,分数不参与任何合成(纯选取)",
                "display_name": "去 (Max)/(High, 32K, 20251101)/尾部 -Preview;净化后与其他 key "
                                "同名则回退原始显示名(避免榜内两条同名不同 key)",
            },
            "small_board": f"类行数<{SMALL_BOARD_ROWS} 计入并标 small_board=true",
            "excluded": "价格目录2类 + 性能1类 + style_control 40类",
        },
        "flipped_low_is_strong": sorted(FLIPPED),
        "former_low_is_strong_no_flip": sorted(FORMER_LOW_IS_STRONG),
        "excluded_categories": declared_excluded,
        "skipped_thin_boards": skipped_thin_boards,
        "roles": {rid: {
            "id": rid,
            "name": b["role"]["name"],
            "members": b["role"]["members"],
            "standards": [{"cluster": c, "weight": w, "cluster_name": clusters[c]["name"],
                           "n_categories": len([x for x in clusters[c]["categories"] if x in cluster_of])}
                          for c, w in b["role"]["standards"]],
            "ranked_n": b["ranked_n"],
            "complete_n": b["complete_n"],
            "missing_n": b["missing_n"],
            "zero_hit_n": len(cluster_scores) - b["variant_entries_before"],
            "variant_entries_before": b["variant_entries_before"],
            "aggregate": b.get("aggregate") or {},
            "std_avgs": b.get("std_avgs") or {},
            "std_avg_n": b.get("std_avg_n") or {},
            "rule": "v1.4:收录至少一条命中的全部模型;缺项规则见 rules.missing_policy"
                    "(W617 起缺失标准按该角色该标准均值代入,无样本回退 60.0);"
                    "W597 起同一 base_key 只出一条(选代表,见 rules.name_aggregation);"
                    "complete 仅作标签",
            "board": b["board"],
        } for rid, b in boards.items()},
    }

    csv_path = out_dir / "role-boards.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["role_class", "rank", "complete", "norm_key", "display_name", "board_score",
                    "s1_score", "s2_score", "s3_score", "boards_hit", "missing"])
        for rid, b in boards.items():
            cl = [s[0] for s in b["role"]["standards"]]
            for e in b["board"]:
                s = [e["standards"][c]["score"] for c in cl]
                w.writerow([rid, e["rank"], "true" if e["complete"] else "false",
                            e["norm_key"], e["display_name"], e["board_score"],
                            *["" if x is None else x for x in s], e["boards_hit"],
                            "|".join(e["missing"])])

    json_path = out_dir / "role-boards.json"
    json_path.write_text(json.dumps(boards_json, ensure_ascii=False, indent=1), encoding="utf-8")
    detail_path = out_dir / "role-boards-detail.json"
    detail_path.write_text(json.dumps(detail, ensure_ascii=False, indent=1), encoding="utf-8")

    md = [f"# 12 角色榜（规格 {SPEC_VERSION}）", "",
          f"- 生成时间：{generated}",
          f"- 数据源：`csv/all-rankings.csv`（2026-12-08 批次，42,564 行 / 335 类 / 9 组，只读）",
          f"- 归一：`model_norm.py` 的 `norm_model`（五段式，唯一真源）",
          f"- **名称聚合（W597, 2026-12-11 用户拍板）**：同一模型的多个变体（`v=` effort 档、`d=` 日期快照、"
          f"`p=` 上下文长度）按 builder 内置 `w608_base_key` 合并，每榜**只出一条**；选代表=命中簇最多者、"
          f"同覆盖取最高分，基础名存在时兄弟须覆盖不低于基础名（防稀疏虚高顶替）。"
          f"参数规模（`p=27b`/`p=30b_a3b` 等）**不合并**；被吸收变体记在 `variant_keys`。",
          f"- 能力大类：resource-map.md §4 的 21 类；保留 {len(kept_cats)} 个 category"
          f"（排除 style_control 42 + 价格 2 + 性能 1；D2 更正：42 而非规格原写的 40）",
          f"- 折算：`pct=(rank-1)/(n_valid-1)`，**一律 `100×(1-pct)`**（v1.1/D1 取消 5 个低=强类的翻转："
          f"这些榜的 rank 列本身就是质量序，rank1=最优）；n_valid<2 跳过",
          f"- 大类聚合：命中类 value 取 **median**；命中 <2 类标 `thin`；0 命中=无分（不填 0）",
          f"- 角色分：`Σ w×cluster`（0.5/0.3/0.2）；**缺项规则（W617 2026-12-12 用户指令）**："
          f"只缺 1 条且缺的不是 s1 → 剔除缺失项、剩余权重归一；"
          f"其余缺项（缺 s1，或同时缺 2 条）→ 缺失标准按**该角色该标准实测均值** "
          f"`avg[R][s]` 代入、权重不变（无任何样本时回退 {DEFAULT_MISSING_SCORE}）",
          f"- tiebreak：第二高分 → 命中总行数 → 模型名；类行数 <{SMALL_BOARD_ROWS} 标 `small_board`",
          "",
          "> **本产出尚不接入日更定时任务，是否接入等用户拍板。**",
          ""]
    for rid, b in boards.items():
        cl = b["role"]["standards"]
        md.append(f"## {rid}. {b['role']['name']}（{len(b['role']['members'])} 个 Bot）")
        md.append("")
        md.append(f"成员：{'、'.join(b['role']['members'])}")
        md.append("")
        md.append("标准：" + "；".join(
            f"**{c} {clusters[c]['name']}**（{w:.1f}）" for c, w in cl))
        md.append("")
        md.append("| # | 模型 | 角色分 | s1 | s2 | s3 | 命中大类数 | 缺项 |")
        md.append("|---|---|---:|---:|---:|---:|---:|---|")
        for e in b["board"][:20]:
            s = [e["standards"][c]["score"] for c, _ in cl]
            fmt = lambda x: "—" if x is None else f"{x:.1f}"
            md.append(f"| {e['rank']} | {e['display_name']} | {e['board_score']:.2f} | "
                      f"{fmt(s[0])} | {fmt(s[1])} | {fmt(s[2])} | {e['boards_hit']} | "
                      f"{'、'.join(e['missing']) or '—'} |")
        md.append("")
        md.append(f"**主榜全量 {b['ranked_n']} 条**（至少一条命中）；其中**三标准齐全 "
                  f"{b['complete_n']} 条**（{100.0*b['complete_n']/max(1,b['ranked_n']):.1f}%）、"
                  f"缺 1–2 项 {b['missing_n']} 条；**满分 100 的 "
                  f"{sum(1 for e in b['board'] if e['board_score'] >= 99.999)} 条**。"
                  f"该角色三条标准**全未命中**的模型 {len(cluster_scores)-b['ranked_n']} 个（属设计行为，不入该榜）。"
                  f"全量见 `role-boards.csv` / `role-boards.json`。")
        md.append("")
    md.append("## 口径与限制")
    md.append("")
    md.append("- **主榜（v1.3 用户定稿）收录「至少一条命中」的全部模型**：三条标准齐全与只命中 1–2 条的"
              "模型**同榜排序**；缺项处理=剔除未命中标准、**剩余权重归一**（齐全时即 0.5/0.3/0.2）。"
              "因此**单标准命中的模型可以得满分 100 并主导 top 段**，这是既定口径。")
    md.append("- **该角色三条标准全未命中的模型不入该榜**（不填 0），属设计行为；每类条数见上。")
    md.append("- `complete=true/false` 表示三条标准是否全命中，**仅作标签**，不参与分数计算；"
              "文末附「三标准齐全」对照视图。")
    md.append("- `thin=true` 表示该标准只命中 1 个类，单榜波动大，仅供参考。")
    md.append("- `small_board=true` 表示该标准命中了行数 <10 的小榜（已计入，未排除）。")
    md.append("- **v1.2 聚类修正保留**：`official_artpark-iisc-vaani-benchmark-v1-0` 在 cluster 12；"
              "`official_vlabench-...-lerobot-video` 在 20；`official_swe-bench-swe-bench-multimodal` 在 01；"
              "`official_liquidai-audio-fc` 备注「音频基础能力」；map §4 头计数与 CSV 一致（漏类 0）。")
    md.append("- **v1.1 已取消方向翻转（D1 裁定）**：原 5 个「低=强」类"
              "（`asr_en_main`/`asr_multilingual`/`tts_en_main`/"
              "`official_hf-audio-open-asr-leaderboard`/`official_artpark-iisc-vaani-benchmark-v1-0`）"
              "实测其 rank 列本身就是质量序（rank1 = WER 最低 = 最强），现与其余类统一按 "
              "`value=100×(1−pct)` 计算，这 5 个类的 rank1 得满分 100。")
    md.append("- **v1.1 已更正排除计数（D2）**：style_control 实测 42 类（规格正文原写 40，漏了 "
              "`arena_document_style_control_overall` 与 `arena_search_style_control_overall`），"
              "保留 290 类。")
    md.append("- **本产出尚不接入日更定时任务、不写任何 live 配置，是否接入等用户拍板。**")
    md.append("")
    md.append("## 附：三标准齐全对照视图（标签视图，不改主榜任何数值）")
    md.append("")
    md.append("> 仅列 `complete=true`（三条标准全命中）的模型，便于对照「证据最全」的那批；"
              "主榜排序与分数不受本节影响。")
    md.append("")
    for rid, b in boards.items():
        full = [e for e in b["board"] if e["complete"]]
        md.append(f"**{rid}. {b['role']['name']}**（齐全 {len(full)} 条）")
        md.append("")
        md.append("| # | 模型 | 角色分 | s1 | s2 | s3 |")
        md.append("|---|---|---:|---:|---:|---:|")
        cl2 = b["role"]["standards"]
        for i, e in enumerate(full[:5], 1):
            s = [e["standards"][c]["score"] for c, _ in cl2]
            md.append(f"| {i} | {e['display_name']} | {e['board_score']:.2f} | "
                      + " | ".join(f"{x:.1f}" for x in s) + " |")
        md.append("")
    md_path = out_dir / "role-boards-summary.md"
    md_path.write_text("\n".join(md) + "\n", encoding="utf-8")

    print("WROTE:")
    for p in (json_path, csv_path, md_path, detail_path):
        print(f"  {p}")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())