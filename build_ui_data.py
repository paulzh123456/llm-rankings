# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""把 raw/*.json 汇总成可视化界面用的 ui/data.js（+ ui/data.json）。

数据源（2026-11-14 起为四源，分组清单见 `source_registry.py`，此处不再手写）：
  * Hugging Face（6 组：official-bench / arena-text / arena-media / code-bench /
    audio-bench / misc-bench）
  * LLM Stats（llm-stats 组：跨榜 TrueSkill 综合榜 + 单基准实测榜）
  * OpenRouter（openrouter 组：价格目录 + Artificial Analysis 三指数 + Design Arena 各榜）
  * Artificial Analysis（artificialanalysis 组：免费档 7 个指数 + 价格目录 + 性能）
  * `crosssource` 块给出前两源在同一基准上的模型名次对照与秩相关（Spearman）；
    OpenRouter 首期不进对照（ADR-001 §4），其覆盖面单列在 coverage.or_models。

设计原则：
  * 界面上的每个数字都直接来自 raw/*.json，脚本不做人工转录。
  * 任务场景 Top30 与 40 场景派工表由本脚本**程序化重算**（方法与定义见 task_defs / task_routes），
    因此数据更新后这两份榜单自动跟着变，不需要手工维护 Markdown。
  * 输出为 window.__LLM_DATA__ = {...}，供 ui/index.html 以 <script> 方式加载，
    这样 file:// 直接双击打开也能用（不受 fetch 的 CORS 限制）。

时间戳（审计 M4）：不给 `--stamp` 时用 raw/ 里最新的 generated_at，因此不拉数据时
重复重建 data.js 是逐字节幂等的。

用法：
  uv run build_ui_data.py
  uv run build_ui_data.py --stamp 2026-11-11T18:00:00+08:00
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
RAW = HERE / "raw"
UI = HERE / "ui"
OUT_JS = UI / "data.js"
OUT_JSON = UI / "data.json"
ROWS_DIR = UI / "data" / "rows"   # §9.4 ② 单表 rows 分片目录

if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import en_labels as EN  # noqa: E402  （EN 模式字段的唯一真源；构建期断言非空且无 CJK）  （任务定义唯一真源）
from display_fmt import (
    display_model_name,  # noqa: E402  （显示名唯一真源：model_norm.display_name）
)
from model_norm import (  # noqa: E402  （归一化唯一真源：五段式身份 / 显示名）
    BARE_ALIAS_APPROVED,
    bare_param_aliases,
    date_hints,
    has_date_suffix,
    known_base_list,
    month_hints,
    register_bare_param_aliases,
    register_date_bases,
)
from model_norm import (
    norm_model as _norm_model,
)
from model_norm import (
    strip_date_suffix as _strip_date_suffix,
)
from source_registry import (  # noqa: E402
    WINDOW_DEFAULT_MONTHS,
    assert_extra_keys_safe,
    group_attributions,
    latest_raw_stamp,
    months_ago,
    normalize_as_of,
    parse_stamp,
    ui_group_order,
    window_meta,
)
from source_registry import (
    extra_keep as registry_extra_keep,
)
from task_defs import (  # noqa: E402
    TASKS as TASK_DEFS,
)
from task_defs import (
    TOP as TASK_TOP_N,
)
from task_defs import (
    assert_n_equals_boards,
    assert_ui_tasks_consistent,
    compute_task,
    report_dupe_board_rows,
)
from task_routes import (
    ROUTES as ROUTES_SINGLE_SOURCE,  # noqa: E402  （派工场景唯一真源）
)

TZ = timezone(timedelta(hours=8))

# 分组顺序/标题/短名与 extra 白名单来自注册表（唯一真源，ADR-001 §3.1）
GROUP_ORDER = ui_group_order()
GROUP_ATTR = group_attributions()   # 署名三键（空串=不显示；见 ARCH-R14 v3.1 §7.1）

# 各组 extra 白名单（其余字段不进 UI，减小 data.js 体积）
EXTRA_KEEP = registry_extra_keep()

# ── 跨源对照配对：HF 榜 ↔ LLM Stats 榜（同基准/同能力域）────────────────────
# (HF board id, LLM Stats table id, 对照说明)
CROSS_PAIRS = [
    ("official_swe-bench-swe-bench-verified", "llmstats_bench_swe_bench_verified",
     "SWE-Bench Verified（同基准 · HF × LLM Stats）"),
    ("official_scaleai-swe-bench-pro", "llmstats_bench_swe_bench_pro",
     "SWE-Bench Pro（同基准）"),
    ("official_swe-bench-swe-bench-multilingual", "llmstats_bench_swe_bench_multilingual",
     "SWE-Bench Multilingual（同基准）"),
    ("official_harborframework-terminal-bench-2-1", "llmstats_bench_terminal_bench_2_1",
     "Terminal-Bench 2.1（同基准）"),
    ("official_datacurve-deep-swe", "llmstats_bench_deepswe_1_1",
     "DeepSWE 同族（版本略有差异）"),
    ("official_idavidrein-gpqa", "llmstats_bench_gpqa",
     "GPQA（同基准）"),
    ("official_tiger-lab-mmlu-pro", "llmstats_bench_mmlu_pro",
     "MMLU-Pro（同基准）"),
    ("official_cais-hle", "llmstats_bench_humanity_s_last_exam",
     "Humanity's Last Exam（同基准）"),
    ("official_matharena-aime-2026", "llmstats_bench_aime_2026",
     "AIME 2026（同赛事）"),
    ("official_mmmu-mmmu-pro", "llmstats_bench_mmmu_pro",
     "MMMU-Pro（同基准）"),
    ("arena_text_coding", "llmstats_rank_code",
     "编程能力：HF 人类偏好 vs LLM Stats 跨榜综合（口径不同，看方向一致性）"),
    # 2026-11-11 扩充：同基准可交叉验证的 4 组
    ("official_hkust-nlp-toolathlon", "llmstats_bench_toolathlon",
     "Toolathlon（工具编排，同基准）"),
    ("official_harborframework-terminal-bench-2-0", "llmstats_bench_terminal_bench_2",
     "Terminal-Bench 2.0（同基准）"),
    ("official_likaixin-screenspot-pro", "llmstats_bench_screenspot_pro",
     "ScreenSpot Pro（GUI 定位，同基准）"),
    ("official_openai-gsm8k", "llmstats_bench_gsm8k",
     "GSM8K（同基准）"),
]


_DATE_YYYYMMDD = re.compile(r"[-_ ]((?:19|20)\d{6})$")
_DATE_MM_YYYY = re.compile(r"[-_ ](\d{2})[-_](\d{4})$")
_DATE_YYYY_MM = re.compile(r"[-_ ](\d{4})[-_](\d{2})$")
_DATE_MMDD = re.compile(r"[-_ ](\d{4})$")


def strip_date_suffix(s: str) -> str:
    """兼容旧调用点：真正的实现在 `model_norm.py`（唯一真源）。"""
    return _strip_date_suffix(s)


def _legacy_norm_model(name) -> str:
    """旧实现（仅用于断言对比，禁止在产出路径使用）。"""
    s = str(name or "").strip().lower()
    if "/" in s:
        s = s.rsplit("/", 1)[-1]
    s = re.sub(r":.*$", "", s)
    s = re.sub(r"\(.*?\)", "", s)
    return re.sub(r"[^a-z0-9]+", "", s)


def _spearman(xs: list[float], ys: list[float]) -> float | None:
    """秩相关系数（同序比较用；样本 <3 或方差为 0 时返回 None）。"""
    n = len(xs)
    if n < 3:
        return None

    def ranks(vals: list[float]) -> list[float]:
        order = sorted(range(n), key=lambda i: vals[i])
        rk = [0.0] * n
        i = 0
        while i < n:
            j = i
            while j + 1 < n and vals[order[j + 1]] == vals[order[i]]:
                j += 1
            avg = (i + j) / 2 + 1
            for k in range(i, j + 1):
                rk[order[k]] = avg
            i = j + 1
        return rk

    rx, ry = ranks(xs), ranks(ys)
    mx, my = sum(rx) / n, sum(ry) / n
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    dx = sum((a - mx) ** 2 for a in rx) ** 0.5
    dy = sum((b - my) ** 2 for b in ry) ** 0.5
    if dx == 0 or dy == 0:
        return None
    return round(num / (dx * dy), 3)



def collect_or_attrs(by_id: dict[str, dict]) -> dict[str, dict]:
    """OpenRouter 侧属性（价格 / 上下文 / AA 三指数），按归一化 key 索引。

    价格目录的 `rank` 是**输入价升序序号**、不代表能力，因此只取 `s`（价格）与
    `extra` 里的上下文字段，绝不当作名次使用（QA R6 审计②）。
    """
    or_attr: dict[str, dict] = {}
    price = by_id.get("openrouter_price_catalog")
    if price:
        for r in price["rows"]:
            k = _norm_model(r.get("raw") or r.get("m"))
            if not k:
                continue
            x = r.get("x") or {}
            d = or_attr.setdefault(k, {})
            if isinstance(r.get("s"), (int, float)):
                d["price_input"] = r["s"]
            if isinstance(x.get("completion_price"), (int, float)):
                d["price_output"] = x["completion_price"]
            if isinstance(x.get("context_length"), (int, float)):
                d["context_length"] = int(x["context_length"])
    for cid, key in (("openrouter_aa_intelligence", "aa_intelligence"),
                     ("openrouter_aa_coding", "aa_coding"),
                     ("openrouter_aa_agentic", "aa_agentic")):
        t = by_id.get(cid)
        if not t:
            continue
        for r in t["rows"]:
            k = _norm_model(r.get("raw") or r.get("m"))
            if not k:
                continue
            x = r.get("x") or {}
            val = x.get(key)
            if isinstance(val, (int, float)):
                or_attr.setdefault(k, {})[key] = val
    return or_attr


def build_multisource(by_id: dict[str, dict]) -> dict:
    """多源覆盖度 + 「同一模型跨源表现」属性表（Architect 设计 §4）。

    三源模型名族不互通（HF `org/model`、LLM Stats 裸名、OpenRouter 小写 slug），
    因此全部按 `_norm_model` 归一化后匹配；**未匹配 ≠ 该源没有该模型**，
    页面需展示 `raw_names` 供人工核对。这里只做并列属性，不算相关、不合成排名。
    """
    fam_of = lambda tid: ("openrouter" if str(tid).startswith("openrouter_") else  # noqa: E731
                          "llmstats" if str(tid).startswith("llmstats_") else
                          "aa" if str(tid).startswith("aa_") else "hf")

    per: dict[str, dict[str, dict]] = {"hf": {}, "llmstats": {}, "openrouter": {}, "aa": {}}
    slugs: set[str] = set()
    for tid, t in by_id.items():
        f = fam_of(tid)
        for r in t["rows"]:
            raw = r.get("raw") or r.get("m") or ""
            k = _norm_model(raw)
            if not k:
                continue
            e = per[f].setdefault(k, {"raw": set(), "org": set(), "tables": set()})
            e["raw"].add(raw)
            if r.get("o"):
                e["org"].add(r["o"])
            # table_index() 给 official_*/arena_* 额外注册了去前缀别名（同一张表多个 key），
            # 榜数必须按**真实 id** 去重，否则会近乎翻倍（gpt6luna 24 vs 11）。
            e["tables"].add(t.get("id") or tid)
            if f == "openrouter":
                slugs.add(raw)

    hf, ls, orr, aa = per["hf"], per["llmstats"], per["openrouter"], per["aa"]
    ks, kls, kor, kaa = set(hf), set(ls), set(orr), set(aa)

    # OpenRouter 侧属性（价格 / 上下文 / AA 三指数）
    or_attr = collect_or_attrs(by_id)

    def display(k: str) -> str:
        for src, e in (("hf", hf), ("llmstats", ls), ("openrouter", orr)):
            if k in e:
                return display_model_name(sorted(e[k]["raw"])[0])
        return k

    def vendor(k: str) -> str:
        """跨源 organization 多数票 → vendor id；无 org 时按模型名前缀兜底。

        不按字典序取第一个：实测 Claude Opus 5 有 217 行 `anthropic` + 1 行 `Crosby`，
        字典序会取到 `Crosby`。也**不裁决**跨源 org 冲突，只取多数（架构设计 §4）。
        """
        tally: dict[str, int] = {}
        for src in ("hf", "llmstats", "openrouter"):
            e = per[src].get(k)
            if e:
                for o in e["org"]:
                    v = norm_vendor(o)
                    if v:
                        tally[v] = tally.get(v, 0) + 1
        if tally:
            return sorted(tally.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
        m = display(k).lower()
        for pre, v in VENDOR_PREFIX_RULES:
            if m.startswith(pre):
                return v
        return "other"

    models = []
    for k in ks | kls | kor:
        srcs = [s for s, e in (("hf", hf), ("llmstats", ls), ("openrouter", orr)) if k in e]
        if len(srcs) < 2:
            continue
        a = or_attr.get(k) or {}
        models.append({
            "model": display(k),
            "vendor": vendor(k),
            "sources": srcs,
            "n_sources": len(srcs),
            "hf_boards": len(hf[k]["tables"]) if k in hf else 0,
            "ls_boards": len(ls[k]["tables"]) if k in ls else 0,
            "or_boards": len(orr[k]["tables"]) if k in orr else 0,
            "aa_intelligence": a.get("aa_intelligence"),
            "aa_coding": a.get("aa_coding"),
            "aa_agentic": a.get("aa_agentic"),
            "price_input": a.get("price_input"),
            "price_output": a.get("price_output"),
            "context_length": a.get("context_length"),
            "raw_names": {
                "hf": sorted(hf[k]["raw"]) if k in hf else [],
                "ls": sorted(ls[k]["raw"]) if k in ls else [],
                "or": sorted(orr[k]["raw"]) if k in orr else [],
            },
            # 同一基础模型可能因推理档/日期版本在同一源里有多个原始名（如 (Low)/(Max)/(Medium)）。
            # `*_boards` 是**并集**（按不同表 id 去重），变体数在这里显式给出，避免
            # 「3 个变体各上 1 张榜」被读成「3 张不同的榜」（QA 2026-11-12 提出）。
            "variants": {
                "hf": len(hf[k]["raw"]) if k in hf else 0,
                "ls": len(ls[k]["raw"]) if k in ls else 0,
                "or": len(orr[k]["raw"]) if k in orr else 0,
            },
        })
    # 并列属性表：按「源数↓、HF 榜数↓、名字」排（不表示谁更强）
    models.sort(key=lambda m: (-m["n_sources"], -m["hf_boards"], m["model"].lower()))

    coverage = {
        "hf_models": len(ks),
        "ls_models": len(kls),
        "or_models": len(kor),
        "or_slugs": len(slugs),
        "aa_models": len(kaa),
        "aa_slugs": len({raw for e in aa.values() for raw in e["raw"]}),
        "hf_ls": len(ks & kls),
        "hf_or": len(ks & kor),
        "ls_or": len(kls & kor),
        "hf_aa": len(ks & kaa),
        "ls_aa": len(kls & kaa),
        "or_aa": len(kor & kaa),
        "all_three": len(ks & kls & kor),
        "all_four": len(ks & kls & kor & kaa),
        "any_two": len([k for k in ks | kls | kor
                        if sum(1 for e in (hf, ls, orr) if k in e) >= 2]),
        "hf_only": len(ks - kls - kor),
        "ls_only": len(kls - ks - kor),
        "or_only": len(kor - ks - kls),
        "aa_only": len(kaa - ks - kls - kor),
        # 启发式匹配：别把「没配上」读成「该源没有这个模型」
        "normalization": ("五段式身份：base / 日期(YYYYMMDD) / 参数量(550B A55B) / "
                          "推理档(High·Thinking·Non-reasoning) / 打包形态；仅合并打包形态"
                          "（BF16、FP8、NVFP4、:free、:batch）并剥厂商前缀，其余段逐段相同才视为同一模型"),
        "normalization_en": ("five-part identity: base / date (YYYYMMDD) / params (550B A55B) / "
                             "variant (High, Thinking, Non-reasoning) / packaging; only packaging "
                             "(BF16, FP8, NVFP4, :free, :batch) is merged and vendor prefixes are "
                             "stripped — every other segment must match exactly"),
    }
    return {
        "coverage": coverage,
        "models": models,
        "notes": {
            "zh": ("三源模型名格式不互通（HF `org/model`、LLM Stats 裸名、OpenRouter 小写 slug），"
                   "跨源匹配为启发式归一化：**未匹配 ≠ 该源没有该模型**，可展开原始名人工核对。"
                   "本页只做并列属性，不合成排名；只有 HF×LLM Stats 的同基准配对才计算 Spearman，"
                   "Artificial Analysis 指数与 Design Arena 与 HF/LS 基准不同量纲，不参与相关计算。"
                   "AA 覆盖度单独列出：AA 与 OpenRouter 内嵌的 `openrouter_aa_*` 三指数同源，"
                   "不构成独立互证；且 AA 指数为上游稀疏覆盖（各指数只收非 null 模型）。"),
            "en": ("Model names differ per source (HF `org/model`, LLM Stats bare names, "
                   "OpenRouter lowercase slugs); cross-source matching is heuristic — "
                   "**an unmatched name does not mean the source lacks the model**; raw names are "
                   "shown for manual checks. This view lists attributes side by side, it does not "
                   "combine rankings. Spearman is computed only for same-benchmark HF × LLM Stats "
                   "pairs; Artificial Analysis and Design Arena use different scales and are not "
                   "correlated with HF/LS benchmarks. AA coverage is listed separately: AA is "
                   "co-sourced with the `openrouter_aa_*` indices embedded in OpenRouter and is not "
                   "independent cross-validation; AA indices are also sparse upstream coverage "
                   "(only non-null models appear)."),
        },
    }


def build_crosssource(by_id: dict[str, dict]) -> dict:
    """多源对照 B 区（同基准配对）：同一模型在 HF 与 LLM Stats 的名次差与秩相关。"""
    pairs = []
    all_models: dict[str, dict] = {}
    for hf_id, ls_id, label in CROSS_PAIRS:
        h, l = by_id.get(hf_id), by_id.get(ls_id)
        if not h or not l:
            pairs.append({"label": label, "label_en": EN.pair_label_en(label),
                          "hf": hf_id, "ls": ls_id, "ok": False,
                          "n_matched": 0, "matched": []})
            continue
        hmap = {_norm_model(r.get("raw") or r["m"]): r for r in h["rows"] if r.get("m")}
        lmap = {_norm_model(r.get("raw") or r["m"]): r for r in l["rows"] if r.get("m")}
        matched = []
        for k in hmap.keys() & lmap.keys():
            hr, lr = hmap[k], lmap[k]
            if hr.get("r") is None or lr.get("r") is None:
                continue
            matched.append({
                "model": hr["m"],
                "org": hr.get("o") or lr.get("o"),
                "hf_rank": hr["r"], "hf_score": hr.get("s"),
                "ls_rank": lr["r"], "ls_score": lr.get("s"),
                "delta": hr["r"] - lr["r"],
            })
            for key in (k,):
                m = all_models.setdefault(key, {"model": hr["m"], "org": hr.get("o"),
                                                "hf_boards": 0, "ls_tables": 0})
                m["hf_boards"] += 1
        matched.sort(key=lambda x: (abs(x["delta"]), x["model"]))
        rho = _spearman([m["hf_rank"] for m in matched], [m["ls_rank"] for m in matched])
        pairs.append({
            "label": label, "label_en": EN.pair_label_en(label),
            "hf": hf_id, "ls": ls_id, "ok": True,
            "hf_name": h["name"], "hf_name_en": EN.name_en(hf_id, h["name"]),
            "ls_name": l["name"], "ls_name_en": EN.name_en(ls_id, l["name"]),
            "hf_as_of": h["as_of"], "ls_as_of": l["as_of"],
            "n_hf": len(hmap), "n_ls": len(lmap), "n_matched": len(matched),
            "spearman": rho, "matched": matched,
        })
    # 覆盖度：两个数据源各自有多少模型（openrouter 首期不进对照，单列不混入 HF 桶）
    def _is_openrouter(tid) -> bool:
        return str(tid).startswith("openrouter_")

    ms = build_multisource(by_id)
    return {
        "pairs": pairs,
        "note": ms["notes"]["zh"],
        "note_en": ms["notes"]["en"],
        "coverage": ms["coverage"],
        "models": ms["models"],
    }

PRICE_BOARD_ID = "openrouter_price_catalog"

# ── 「综合能力榜」榜口径（W805-B · 2026-12-14 taxonomy）──────────────────────────
# 依据：用户 2026-12-14 拍板（W799），基建组配置留档于
#   D:\Donald\AI-projects\AI-workspace\ops\llm-infra\config\daily-free-models.json
#   `ranking._categories_comment` 原文：
#     「用户 2026-12-14 拍板（W799）：『文本子集』升级为『综合能力榜』——8 维（文本/推理/编码/数学/
#      Agent/视觉理解/文档理解/指令遵循），逐类裁决 335→221（221=taxonomy 纳入综合全集），剔除全部
#      重复副本（style_control×40 主榜镜像防权重翻倍、exclude_ties×3）、价格目录/性能榜/MTEB/音频/
#      视频/图像生成/design_arena/3D/spatial/vaani 专才类；幻影类 openrouter_aa_agentic/coding
#      （CSV 0 行）删除。as_of=2026-12-14，依据 evidence/w799-category-taxonomy.md。」
# 实现纪律：**自包含**——内嵌 221 条 taxonomy 名单为唯一真源，运行时**不读取**跨线配置。
# 校验痕迹：2026-12-15 在 337 张 UI 榜上：UI overall 榜集合 == config `ranking.categories`（221 条），
#   双向差集均为空；`len(OVERALL_SUBSET_CATEGORY_IDS) == 221` 下方有断言。
OVERALL_SUBSET_AS_OF = "2026-12-14"
OVERALL_SUBSET_RULE = (
    "用户 2026-12-14 拍板（W799）：综合能力榜——8 维（文本 / 推理 / 编码 / 数学 / "
    "Agent / 视觉理解 / 文档理解 / 指令遵循），逐类裁决 335→221（221 = taxonomy 纳入综合全集）；"
    "剔除全部重复副本（style_control×40 主榜镜像、exclude_ties×3）、价格目录 / 性能榜 / MTEB / "
    "音频 / 视频 / 图像生成 / design_arena / 3D / spatial / vaani 专才类；幻影类 "
    "openrouter_aa_agentic / coding（CSV 0 行）删除。as_of=2026-12-14。"
)
# 综合能力榜 taxonomy 名单（唯一真源：ops\llm-infra\config\daily-free-models.json 的
# `ranking.categories`，as_of 2026-12-14 · 221 条，原样抄录、顺序不变）。
OVERALL_SUBSET_CATEGORY_IDS = (
    "aa_economics", "aa_engineering", "aa_finance_and_accounting", "aa_healthcare_and_medical",
    "aa_intelligence", "aa_legal", "aa_strategy_and_ops", "arena_agent",
    "arena_agent_bash_reliability", "arena_agent_praise_complaint", "arena_agent_steerability", "arena_agent_task_outcome_explicit",
    "arena_agent_tool_hallucination", "arena_document_overall", "arena_search_factuality_overall", "arena_search_overall",
    "arena_text_chinese", "arena_text_coding", "arena_text_creative_writing", "arena_text_english",
    "arena_text_expert", "arena_text_factuality_chinese", "arena_text_factuality_coding", "arena_text_factuality_creative_writing",
    "arena_text_factuality_english", "arena_text_factuality_expert", "arena_text_factuality_french", "arena_text_factuality_german",
    "arena_text_factuality_hard_prompts", "arena_text_factuality_hard_prompts_english", "arena_text_factuality_industry_business_and_management_and_financial_operations", "arena_text_factuality_industry_entertainment_and_sports_and_media",
    "arena_text_factuality_industry_legal_and_government", "arena_text_factuality_industry_life_and_physical_and_social_science", "arena_text_factuality_industry_mathematical", "arena_text_factuality_industry_medicine_and_healthcare",
    "arena_text_factuality_industry_software_and_it_services", "arena_text_factuality_industry_writing_and_literature_and_language", "arena_text_factuality_instruction_following", "arena_text_factuality_japanese",
    "arena_text_factuality_korean", "arena_text_factuality_longer_query", "arena_text_factuality_math", "arena_text_factuality_multi_turn",
    "arena_text_factuality_non_english", "arena_text_factuality_overall", "arena_text_factuality_polish", "arena_text_factuality_russian",
    "arena_text_factuality_spanish", "arena_text_french", "arena_text_german", "arena_text_hard_prompts",
    "arena_text_hard_prompts_english", "arena_text_industry_business_and_management_and_financial_operations", "arena_text_industry_entertainment_and_sports_and_media", "arena_text_industry_legal_and_government",
    "arena_text_industry_life_and_physical_and_social_science", "arena_text_industry_mathematical", "arena_text_industry_medicine_and_healthcare", "arena_text_industry_software_and_it_services",
    "arena_text_industry_writing_and_literature_and_language", "arena_text_instruction_following", "arena_text_japanese", "arena_text_korean",
    "arena_text_longer_query", "arena_text_math", "arena_text_multi_turn", "arena_text_non_english",
    "arena_text_overall", "arena_text_polish", "arena_text_russian", "arena_text_spanish",
    "arena_vision_captioning", "arena_vision_chinese", "arena_vision_creative_writing", "arena_vision_creative_writing_vision",
    "arena_vision_diagram", "arena_vision_english", "arena_vision_entity_recognition", "arena_vision_homework",
    "arena_vision_humor", "arena_vision_ocr", "arena_vision_overall", "bigcode_models_multipl_e",
    "bigcodebench_complete", "bigcodebench_elo", "bigcodebench_instruct", "cwe_bench_v2",
    "llmstats_bench_aa_lcr", "llmstats_bench_aider_polyglot", "llmstats_bench_aime_2024", "llmstats_bench_aime_2025",
    "llmstats_bench_aime_2026", "llmstats_bench_arc_agi_v2", "llmstats_bench_arena_hard_v2", "llmstats_bench_bfcl_v4",
    "llmstats_bench_browsecomp", "llmstats_bench_charxiv_r", "llmstats_bench_deepswe_1_1", "llmstats_bench_finance_agent_v2",
    "llmstats_bench_gpqa", "llmstats_bench_gsm8k", "llmstats_bench_humaneval", "llmstats_bench_humanity_s_last_exam",
    "llmstats_bench_ifeval", "llmstats_bench_livebench", "llmstats_bench_livecodebench_v6", "llmstats_bench_math",
    "llmstats_bench_mcp_atlas", "llmstats_bench_mmlu", "llmstats_bench_mmlu_pro", "llmstats_bench_mmlu_redux",
    "llmstats_bench_mmmu", "llmstats_bench_mmmu_pro", "llmstats_bench_osworld_verified", "llmstats_bench_scicode",
    "llmstats_bench_screenspot_pro", "llmstats_bench_simpleqa", "llmstats_bench_supergpqa", "llmstats_bench_swe_bench_multilingual",
    "llmstats_bench_swe_bench_pro", "llmstats_bench_swe_bench_verified", "llmstats_bench_tau2_retail", "llmstats_bench_tau2_telecom",
    "llmstats_bench_tau3_banking", "llmstats_bench_terminal_bench_2", "llmstats_bench_terminal_bench_2_1", "llmstats_bench_toolathlon",
    "llmstats_rank_agents", "llmstats_rank_biology", "llmstats_rank_chat", "llmstats_rank_code",
    "llmstats_rank_creativity", "llmstats_rank_economics", "llmstats_rank_finance", "llmstats_rank_frontend_development",
    "llmstats_rank_general", "llmstats_rank_grounding", "llmstats_rank_healthcare", "llmstats_rank_image_to_text",
    "llmstats_rank_instruction_following", "llmstats_rank_knowledge", "llmstats_rank_legal", "llmstats_rank_long_context",
    "llmstats_rank_math", "llmstats_rank_multimodal", "llmstats_rank_physics", "llmstats_rank_reasoning",
    "llmstats_rank_safety", "llmstats_rank_science", "llmstats_rank_search", "llmstats_rank_spatial_reasoning",
    "llmstats_rank_structured_output", "llmstats_rank_tool_calling", "llmstats_rank_vision", "llmstats_rank_writing",
    "official_actava-chi-bench", "official_agents-last-exam-agents-last-exam", "official_allenai-ifbench-test", "official_allenai-olmocr-bench",
    "official_allspark-research-gameatlas", "official_benchflow-skillsbench", "official_cais-hle", "official_claw-eval-claw-eval",
    "official_collinear-ai-cwe-bench", "official_collinear-ai-yc-bench", "official_crosbylegal-redlinebench", "official_datacurve-deep-swe",
    "official_delores-lin-mdpbench", "official_facebook-mmi", "official_facebook-multiloko", "official_futurema-evasionbench",
    "official_google-physical-engineerings-last-exam", "official_harborframework-terminal-bench", "official_harborframework-terminal-bench-2-0", "official_harborframework-terminal-bench-2-1",
    "official_harborframework-terminal-bench-science", "official_harness-hub-safeagents-judge-bench", "official_hkust-nlp-toolathlon", "official_hongzhuyi-vdebench",
    "official_idavidrein-gpqa", "official_intelligencelab-long-horizon-terminal-bench", "official_internlm-wildclawbench", "official_internscience-researchclawbench",
    "official_joelniklaus-lexam-hard", "official_keepaceai-movebench", "official_lexam-benchmark-lexam", "official_likaixin-screenspot-pro",
    "official_liquidai-ifstruct-v1-0", "official_llamaindex-extractbench", "official_llamaindex-parsebench", "official_llamaindex-parsebench-2",
    "official_localllama-typed-decisions", "official_matharena-aime-2026", "official_matharena-hmmt-feb-2026", "official_mbzuai-longshot-bench",
    "official_meituan-longcat-wbench", "official_menlo-asimov-locomotion-bench", "official_mercor-apex-agents", "official_mercor-apex-v1-extended",
    "official_mmmu-mmmu-pro", "official_multimodalart-decision-index-leaderboard", "official_openai-gsm8k", "official_paddlepaddle-real5-omnidocbench",
    "official_scaleai-swe-bench-pro", "official_swe-bench-swe-bench-multilingual", "official_swe-bench-swe-bench-multimodal", "official_swe-bench-swe-bench-verified",
    "official_tiger-lab-mmlu-pro", "official_vals-ai-finance-agent", "official_vclab-polyu-omnicompass", "official_x-lance-synthdcb",
    "opennli_overall", "openrouter_aa_intelligence", "openvlm_leaderboard_main", "rh_swe_bench_pro_ansible",
    "rh_swe_bench_verified", "rh_terminal_bench_2", "swe_arena_agent", "swe_arena_model",
    "tabarena_elo",
)
assert len(OVERALL_SUBSET_CATEGORY_IDS) == 221, len(OVERALL_SUBSET_CATEGORY_IDS)
assert len(set(OVERALL_SUBSET_CATEGORY_IDS)) == 221, "OVERALL_SUBSET_CATEGORY_IDS 有重复"

_OVERALL_SUBSET_ID_SET = frozenset(OVERALL_SUBSET_CATEGORY_IDS)


def is_overall_subset_board(cid: str) -> bool:
    """该榜是否属于「综合能力榜」（2026-12-14 taxonomy，221 类名单）。"""
    return str(cid) in _OVERALL_SUBSET_ID_SET


def overall_subset_board_ids(tables: list[dict]) -> list[str]:
    """按 taxonomy 名单筛出综合能力榜的榜 id（保持 tables 顺序，去重）。"""
    seen: set[str] = set()
    out: list[str] = []
    for t in tables:
        cid = t.get("id")
        if cid and cid not in seen and is_overall_subset_board(cid):
            seen.add(cid)
            out.append(cid)
    return out


def _board_family(cid: str) -> str:
    if str(cid).startswith("openrouter_"):
        return "or"
    if str(cid).startswith("llmstats_"):
        return "ls"
    return "hf"


def build_model_stats(tables: list[dict], by_id: dict[str, dict],
                      tasks_data: list[dict] | None = None) -> dict:
    """模型查询 / 多模型对比的数据侧口径（QA R6 审计的三处失真一次性修正）。

    **口径三条**（页面文案必须与之一致）：
    1. **上榜 = 不同榜**：同一模型在同一张榜出现多个变体（`(High)`/`(Max)`、`:batch`）
       只算 1 张，名次取该榜最佳；**不是行数**（旧实现 241 次 vs 实际 154 张）。
    2. **价格目录不进能力统计**：`openrouter_price_catalog` 的 rank 是「输入价升序」
       序号，不进最佳名次 / 前 3 / 前 10 / 平均名次（旧实现 183/1130 个模型的
       「最佳」指向价格名次）；价格只作属性展示。
    3. **vendor 用多数票**：与 `meta.vendors`（同公司同色）同一把钥匙，避免
       `anthropic` 与 `Crosby` 同时出现。

    结构（短键，体积敏感；`data.js` 已 2.6MB）::

        boards: [[board_id, family], ...]     # 已排除价格目录；family ∈ hf/ls/or
        models: [{k,n,v,p,c,aa,e,h,ts,tsp}, ...]
            k 归一化 key       n 展示名（该模型最常见的原始名）
            v vendor id        p [输入价, 输出价]   c 上下文长度
            aa [智能, 编码, Agentic]
            e [[board_idx, 该榜最佳名次], ...]   h 命中行数（含变体，仅作参考）
            ts 综合能力榜内命中榜数（按榜去重，口径同 e）   tsp 综合能力榜内位次中位数百分位
               （median(rank/该榜行数)，0–1，3 位小数；无命中为 null）

    窗口（1/3/12/全部）由前端按 `boards[idx]` 的表过滤后自算，因此**不做窗口预计算**，
    避免四份重复数据。
    """
    boards: list[list] = []
    board_index: dict[str, int] = {}
    for t in tables:
        cid = t["id"]
        if cid == PRICE_BOARD_ID:      # 价格目录：不是能力榜（口径②）
            continue
        board_index[cid] = len(boards)
        boards.append([cid, _board_family(cid)])

    agg: dict[str, dict] = {}
    for t in tables:
        cid = t["id"]
        if cid == PRICE_BOARD_ID:
            continue
        bi = board_index[cid]
        for r in t["rows"]:
            name = str(r.get("raw") or r.get("m") or "").strip()
            k = _norm_model(name)
            if not k:
                continue
            e = agg.setdefault(k, {"raw": {}, "org": {}, "e": {}, "h": 0})
            e["raw"][name] = e["raw"].get(name, 0) + 1
            e["h"] += 1
            v = norm_vendor(r.get("o"))
            if v:
                e["org"][v] = e["org"].get(v, 0) + 1
            rank = r.get("r")
            if isinstance(rank, int):
                cur = e["e"].get(bi)
                e["e"][bi] = rank if cur is None else min(cur, rank)

    or_attr = collect_or_attrs(by_id)

    def pick_display(raw: dict) -> str:
        # 最常见的原始名；同票取更长的（信息更全），再按字典序保证确定性
        return sorted(raw.items(), key=lambda kv: (-kv[1], -len(kv[0]), kv[0]))[0][0]

    models = []
    for k, e in agg.items():
        name = pick_display(e["raw"])
        if e["org"]:
            v = sorted(e["org"].items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
        else:
            v = "other"
            low = name.lower()
            for pre, vid in VENDOR_PREFIX_RULES:
                if low.startswith(pre):
                    v = vid
                    break
        a = or_attr.get(k) or {}
        p = [a.get("price_input"), a.get("price_output")]
        models.append({
            "k": k,
            "n": display_model_name(name),
            "v": v,
            "p": p if p != [None, None] else None,
            "c": a.get("context_length"),
            "aa": [a.get("aa_intelligence"), a.get("aa_coding"), a.get("aa_agentic")],
            "e": sorted(([bi, r] for bi, r in e["e"].items())),
            "h": e["h"],
        })
    models.sort(key=lambda m: (-len(m["e"]), -(m["h"]), m["n"].lower()))

    # ── 仅价格目录存在的模型（QA R12 Minor① / Chief 决定）──
    # 这些 key 只在 `openrouter_price_catalog` 里出现（`Mistral-Large-2407`、`Codestral-2508` 等），
    # 不计入任何能力统计（否则价格序号会被当能力名次）。但**必须可检索**，否则用户会以为「查无此模型」。
    # 端点变体（`:batch` / `:free`）不是模型身份：展示名优先取**无端点**的那一行，
    # 且价格/上下文**取自同一行**，避免「标签写 :batch 却显示标准价」（QA R12b Major）。
    price_tbl = by_id.get(PRICE_BOARD_ID)
    price_rows: dict[str, list[dict]] = {}
    price_orgs: dict[str, dict[str, int]] = {}
    if price_tbl:
        for r in price_tbl["rows"]:
            k = _norm_model(r.get("raw") or r.get("m"))
            if not k:
                continue
            name = str(r.get("raw") or r.get("m") or "").strip()
            x = r.get("x") or {}
            price_rows.setdefault(k, []).append({
                "n": name,
                "endpoint": ":" in name.lower(),
                "p_in": r.get("s") if isinstance(r.get("s"), (int, float)) else None,
                "p_out": x.get("completion_price") if isinstance(x.get("completion_price"), (int, float)) else None,
                "ctx": int(x["context_length"]) if isinstance(x.get("context_length"), (int, float)) else None,
            })
            v = norm_vendor(r.get("o"))
            if v:
                price_orgs.setdefault(k, {})
                price_orgs[k][v] = price_orgs[k].get(v, 0) + 1
    price_only = []
    for k, rows in price_rows.items():
        if k in agg:                       # 有任一能力榜 → 已在 models 里，不重复
            continue
        # 选行：优先无端点；同档优先无日期后缀、名字短的（信息更「基础」）
        pick = sorted(rows, key=lambda row: (
            row["endpoint"],
            has_date_suffix(row["n"].split("/")[-1].lower()),
            len(row["n"]),
            row["n"],
        ))[0]
        orgs = price_orgs.get(k) or {}
        v = sorted(orgs.items(), key=lambda kv: (-kv[1], kv[0]))[0][0] if orgs else "other"
        price_only.append({
            "k": k, "n": display_model_name(pick["n"]), "v": v,
            "p": [pick["p_in"], pick["p_out"]],
            "c": pick["ctx"],
            "aa": [None, None, None],
            "e": [], "h": 0,
            "price_only": True,
        })
    price_only.sort(key=lambda m: m["n"].lower())
    models.extend(price_only)

    # ── 综合能力榜命中（用户 2026-12-08 拍板口径）──
    # ts  = 综合能力榜内命中榜数（按榜去重，与 e 的最佳名次口径一致）
    # tsp = 综合能力榜内位次中位数百分位 = median(rank / 该榜行数)，0–1，3 位小数；无命中 null
    overall_ids = overall_subset_board_ids(tables)
    board_n = {t["id"]: int(t.get("n") or len(t.get("rows") or [])) for t in tables}
    overall_idx = {board_index[cid] for cid in overall_ids if cid in board_index}
    for m in models:
        if m.get("price_only") or not m.get("e"):
            m["ts"] = 0
            m["tsp"] = None
            continue
        hit_bis = [bi for bi, _rank in m["e"] if bi in overall_idx]
        fracs = []
        for bi, rank in m["e"]:
            if bi not in overall_idx:
                continue
            n = board_n.get(boards[bi][0]) or 0
            if n > 0 and isinstance(rank, int) and rank >= 1:
                fracs.append(rank / n)
        m["ts"] = len(hit_bis)
        m["tsp"] = round(median(fracs), 3) if fracs else None

    # ── 任务执行维度（用户 2026-11-13 第 2 项）──
    # 每个模型在 50 个任务场景里的合成名次，**直接取 `tasks_data`（与《任务场景.md》
    # 同一 `compute_task` 口径）**，不重新实现排序，避免口径漂移。
    task_defs_out: list[dict] = []
    task_by_model: dict[str, dict] = {}
    if tasks_data:
        for task in tasks_data:
            task_defs_out.append({"id": task["id"], "title": task["title"],
                                  "title_en": task["title_en"]})
            for v in task.get("top") or []:
                k = _norm_model(v.get("model"))
                if not k:
                    continue
                task_by_model.setdefault(k, {})[task["id"]] = {
                    "r": v.get("rank"), "a": v.get("avg"), "n": v.get("n"),
                }
        for m in models:
            if m.get("price_only"):
                continue
            t = task_by_model.get(m["k"])
            if t:
                m["t"] = t
    return {
        "note": ("上榜次数按**不同榜**计数（同一张榜里多个变体只算 1 张，名次取该榜最佳）；"
                 "价格目录的「名次」是输入价升序序号、不代表能力，**不计入**最佳名次与前 N 统计；"
                 "厂商按跨源 org 多数票归一。标记 `price_only` 的条目只在价格目录出现，"
                 "仅供检索与价格/上下文查看，不参与任何能力统计。"),
        "note_en": ("Board counts are **distinct boards** — multiple variants of the same model "
                    "on one board count once, using that board's best rank. The price catalog's "
                    "`rank` is an input-price ordering, not a capability rank, so it is excluded "
                    "from best-rank and top-N statistics. Rows marked `price_only` exist only in "
                    "the price catalog (searchable, price/context only, never in capability stats)."),
        "price_board": PRICE_BOARD_ID,
        "counts": {"capability": len(agg), "price_only": len(price_only)},
        "tasks": {"defs": task_defs_out, "top_n": TASK_TOP_N},
        "boards": boards,
        "models": models,
    }


def assert_model_stats_consistent(tables: list[dict], stats: dict,
                                  tasks_data: list[dict] | None = None) -> None:
    """构建期断言：`model_stats` 必须能从原始 `tables` 独立重算出来（口径不得漂移）。

    重算三条口径并逐项比对：不同榜集合、该榜最佳名次、vendor 多数票；
    另断言价格目录**不在** `boards` 里（QA 审计②的回归保护），
    以及 `e` 的索引/名次合法。
    """
    price = stats.get("price_board")
    boards = stats.get("boards") or []
    ids = [b[0] for b in boards]
    bad = []
    if price in ids:
        bad.append(f"价格目录 {price} 出现在能力榜列表里（口径②被破坏）")
    if len(set(ids)) != len(ids):
        bad.append("boards 里有重复的表 id")

    idx = {bid: i for i, bid in enumerate(ids)}
    # 综合能力榜重算口径（与 build_model_stats 一致，防止 ts/tsp 漂移）
    overall_bis = {i for i, bid in enumerate(ids) if is_overall_subset_board(bid)}
    board_n = {t["id"]: int(t.get("n") or len(t.get("rows") or [])) for t in tables}
    want: dict[str, dict[int, int]] = {}
    want_hits: dict[str, int] = {}
    want_vendor: dict[str, dict[str, int]] = {}
    for t in tables:
        cid = t["id"]
        if cid == price or cid not in idx:
            continue
        bi = idx[cid]
        for r in t["rows"]:
            k = _norm_model(r.get("raw") or r.get("m"))
            if not k:
                continue
            d = want.setdefault(k, {})
            rank = r.get("r")
            if isinstance(rank, int):
                d[bi] = min(rank, d.get(bi, rank))
            want_hits[k] = want_hits.get(k, 0) + 1
            v = norm_vendor(r.get("o"))
            if v:
                want_vendor.setdefault(k, {})
                want_vendor[k][v] = want_vendor[k].get(v, 0) + 1

    got = {m["k"]: m for m in stats.get("models") or []}
    stat_models = {k: m for k, m in got.items() if not m.get("price_only")}
    price_models = {k: m for k, m in got.items() if m.get("price_only")}
    if set(stat_models) != set(want):
        only_out = sorted(set(want) - set(stat_models))[:5]
        only_in = sorted(set(stat_models) - set(want))[:5]
        bad.append(f"模型集合不一致：缺 {len(set(want) - set(stat_models))}（{only_out}）"
                   f" 多 {len(set(stat_models) - set(want))}（{only_in}）")
    # price_only 条目：不得出现在能力统计里，且 e 必须为空、h 必须为 0
    for k, m in price_models.items():
        if k in want:
            bad.append(f"{m['n']}: 标了 price_only 但存在能力榜数据")
        if m.get("e") or m.get("h"):
            bad.append(f"{m['n']}: price_only 条目不应有榜单/命中（e={len(m.get('e') or [])} h={m.get('h')}）")
    cnt = stats.get("counts") or {}
    if cnt.get("capability") != len(want) or cnt.get("price_only") != len(price_models):
        bad.append(f"counts 不符：{cnt} vs capability {len(want)} / price_only {len(price_models)}")
    for k, m in stat_models.items():
        e = {bi: rank for bi, rank in m["e"]}
        if e != want.get(k, {}):
            bad.append(f"{m['n']}: 不同榜/最佳名次与重算不一致（{len(e)} vs {len(want.get(k, {}))}）")
        if m["h"] != want_hits.get(k):
            bad.append(f"{m['n']}: 命中行数 {m['h']} ≠ 重算 {want_hits.get(k)}")
        wv = want_vendor.get(k) or {}
        if wv:
            best = sorted(wv.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
            if m["v"] != best:
                bad.append(f"{m['n']}: vendor {m['v']} ≠ 多数票 {best}")
        for bi, rank in m["e"]:
            if not (0 <= bi < len(ids)) or not isinstance(rank, int) or rank < 1:
                bad.append(f"{m['n']}: e 项非法 index={bi} rank={rank!r}")
                break
        # ts/tsp 必须与「按综合能力榜重算」一致
        want_sub = {bi: rank for bi, rank in want.get(k, {}).items() if bi in overall_bis}
        exp_ts = len(want_sub)
        exp_fracs = [rank / board_n[ids[bi]] for bi, rank in want_sub.items()
                     if board_n.get(ids[bi], 0) > 0 and isinstance(rank, int) and rank >= 1]
        exp_tsp = round(median(exp_fracs), 3) if exp_fracs else None
        if m.get("ts") != exp_ts:
            bad.append(f"{m['n']}: ts {m.get('ts')} ≠ 重算 {exp_ts}")
        if m.get("tsp") != exp_tsp:
            bad.append(f"{m['n']}: tsp {m.get('tsp')} ≠ 重算 {exp_tsp}")
    # price_only 条目：ts 必须 0、tsp 必须 None
    for k, m in price_models.items():
        if m.get("ts") != 0 or m.get("tsp") is not None:
            bad.append(f"{m['n']}: price_only 的 ts/tsp 应为 0/null（{m.get('ts')}/{m.get('tsp')}）")
    # ── 任务维度：models[].t 必须与 tasks_data 的 top 逐项一致（同口径，不重算排序）──
    if tasks_data is not None:
        want_t: dict[str, dict[str, tuple]] = {}
        for task in tasks_data:
            for v in task.get("top") or []:
                k = _norm_model(v.get("model"))
                if k:
                    want_t.setdefault(k, {})[task["id"]] = (
                        v.get("rank"), v.get("avg"), v.get("n"))
        defs = (stats.get("tasks") or {}).get("defs") or []
        if [d.get("id") for d in defs] != [t["id"] for t in tasks_data]:
            bad.append("tasks.defs 的 id 序列与 tasks_data 不一致")
        for k, m in got.items():
            got_t = m.get("t") or {}
            wt = want_t.get(k, {})
            if set(got_t) != set(wt):
                bad.append(f"{m['n']}: 任务集合不一致 {len(got_t)} vs {len(wt)}")
                continue
            for tid, val in got_t.items():
                if (val.get("r"), val.get("a"), val.get("n")) != wt[tid]:
                    bad.append(f"{m['n']}/{tid}: 任务名次/平均/榜数不等")
        for k, m in price_models.items():
            if m.get("t"):
                bad.append(f"{m['n']}: price_only 不应有任务行")

    if bad:
        raise SystemExit("[model_stats 断言失败] " + f"{len(bad)} 处：\n  " + "\n  ".join(bad[:10]))
    print(f"  ✓ model_stats 断言通过：{len(ids)} 张能力榜（已排除价格目录）/ "
          f"{len(stat_models)} 个能力模型与 {len(price_models)} 个仅价格目录条目，"
          f"按不同榜与最佳名次重算一致；综合能力榜 {len(overall_bis)} 张榜，ts/tsp 重算一致")


def assert_display_name_unique(models: list[dict]) -> None:
    """硬断言：一个身份一个显示名，且不同身份不得共用显示名（Chief 2026-11-14）。"""
    bad: list[str] = []
    by_key: dict[str, str] = {}
    by_name: dict[str, str] = {}
    for m in models:
        k = str(m.get("k") or "")
        n = str(m.get("n") or "").strip()
        if not k or not n:
            bad.append(f"空 key/显示名：{m!r}")
            continue
        if k in by_key and by_key[k] != n:
            bad.append(f"同一 key 多个显示名：{k} → {by_key[k]!r} / {n!r}")
        if n in by_name and by_name[n] != k:
            bad.append(f"不同 key 共用显示名：{n!r} → {by_name[n]} / {k}")
        by_key[k] = n
        by_name[n] = k
    if bad:
        raise SystemExit("[display_name 唯一性断言失败] " + f"{len(bad)} 处：\n"
                         + "\n".join(bad[:12]))
    print(f"  ✓ display_name 唯一性断言通过：{len(by_key)} 个身份 / {len(by_name)} 个显示名，无重复")


NORM_REGRESSION = {
    # 五段式固定样例：日期/参数量/推理档必须保留并规范化
    "deepseek/deepseek-v4.1-flash-1017": "deepseekv41flash|d=1017",
    "DeepSeek-V4.1-Flash-1017": "deepseekv41flash|d=1017",
    "Claude-3.5-Sonnet-20240620": "claude35sonnet|d=0620",
    "Claude-3.5-Sonnet": "claude35sonnet",
    "claude-opus-4-20250514": "claudeopus4|d=0514",
    "GPT-4.1-20250414": "gpt41|d=0414",
    "gpt-4-0613": "gpt4|d=0613",
    "command-r-08-2024": "commandr|d=2408",
    "CohereLabs/cohere-transcribe-03-2026": "coheretranscribe|d=2603",
    "GPT-4.1": "gpt41",
    "Qwen2.5-72B-Instruct": "qwen25instruct|p=72b",
    "llama-3.1-405b": "llama31|p=405b",
    "Codestral-2501": "codestral|d=2501|p=22b",
    "Mistral-Large-2407": "mistrallarge|d=2407",
    "Qwen3-235B-A22B-2507": "qwen3|d=2507|p=235b_a22b",
    "LongCat-Flash-Thinking-2601": "longcatflash|d=2601|v=thinking",
    "Gemini-Exp-1114": "geminiexp|d=1114",
    "gemini-2.5-flash-preview-09-2025": "gemini25flashpreview|d=2509",
    "ERNIE-5.0-Preview-1220": "ernie50preview|d=1220",
    "o1": "o1",
    "o3 (OpenAI)": "o3",
}

# 「绝不能合并」回归对；任何一对同 key 都是回归。
NORM_FORBIDDEN = [
    ("Claude 3.5 Sonnet (20240620)", "Claude 3.5 Sonnet (20241022)"),
    ("GPT-4o 0513", "GPT-4o 0806"),
    ("GPT-4o 0513", "GPT-4o 2024-11-20"),
    ("GPT-4o 0806", "GPT-4o 2024-11-20"),
    ("DeepSeek V4.1 Flash (1017)", "DeepSeek-V4.1-Flash-20260910"),
    ("DeepSeek V4.1 Flash 20260910", "DeepSeek-V4.1-Flash-20261017"),
    ("Claude 3.7 Sonnet (Reasoning)", "Claude 3.7 Sonnet (Non-reasoning)"),
    ("NVIDIA Nemotron 3 Nano 30B A3B (Reasoning)", "NVIDIA Nemotron 3 Nano 30B A3B (Non-reasoning)"),
    ("Nemotron 3 Ultra 550B A55B (Reasoning)", "Nemotron 3 Ultra (550B A55B)"),
]
# 「必须合并」反向清单（同身份不同写法）。
NORM_REQUIRED = [
    ("Nemotron 3 Ultra (550B A55B)", "NVIDIA-Nemotron-3-Ultra-550B-A55B (NVFP4)"),
    ("nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16", "Nemotron 3 Ultra (550B A55B)"),
    ("GPT-5.1 (High)", "GPT-5.1 High"),
    ("GPT-5.1 (High)", "gpt-5.1-high"),
    ("openai/gpt-4o", "GPT-4o"),
    ("openai/gpt-4o:batch", "GPT-4o"),
    ("Claude 3.5 Sonnet (June '24)", "Claude 3.5 Sonnet (20240620)"),
    ("GPT-4o (May '24)", "GPT-4o (2024-05-13)"),
]

# Chief 2026-11-14 签字：10 个裸名并入唯一参数变体（QA `_qa_r25b_decision.json`）。
BARE_ALIAS_REQUIRED = {
    "Beam 1.0": "beam10|p=501b_a23b",
    "Codestral-2501": "codestral|d=2501|p=22b",
    "mistralai/codestral-2508": "codestral|d=2508|p=22b",
    "google/gemini-3-pro-image": "gemini3proimage|p=2k",
    "Mistral Medium 3.5": "mistral35|p=128b|v=medium",
    "Mistral Small 4": "mistralsmall4|d=2603|p=119b",
    "Muse Glimmer": "museglimmer|p=30b",
    "Muse Spark Open": "musesparkopen|p=816b_a42b",
    "Nemotron 3.5 Lightning": "nemotron35lightning|p=30b_a3b",
    "Nemotron 3.5 Super VL": "nemotron35supervl|p=120b_a12b",
    "Nemotron 3 Ultra": "nemotron3ultra|p=550b_a55b",
}
# 13 个「不并」家族的代表裸名必须保持无参数段（含 4 个假阳性 + ltx2）。
BARE_ALIAS_FORBIDDEN = {
    "intfloat/e5-base": "e5|v=base",
    "Gemini 1.5 Flash": "gemini15flash",
    "GLM-4 (0520)": "glm4|d=0520",
    "GPT-3.5 Turbo": "gpt35turbo",
    "LTX-2 (Diffusers) (w/o prompt-optimized)": "ltx2",
    "Hunyuan Standard (2025-02-10)": "hunyuanstandard|d=0210",
    "Reka Flash (20240904)": "rekaflash|d=0904",
    "Seedream 4.0 (fal)": "seedream40",
}


def assert_attribution_contract(groups: list[dict]) -> None:
    """署名契约（ARCH-R14 v3.1 §7.1）：中英同空同非空；有署名必有合法 URL。"""
    bad = []
    for g in groups:
        zh = (g.get("attribution") or "").strip()
        en = (g.get("attribution_en") or "").strip()
        url = (g.get("attribution_url") or "").strip()
        if bool(zh) != bool(en):
            bad.append(f"{g.get('id')}: attribution/attribution_en 必须同空同非空")
        if (zh or en) and not url.startswith("http"):
            bad.append(f"{g.get('id')}: 有署名但 attribution_url 不是 http(s)")
    if bad:
        raise SystemExit("[attribution 断言失败] " + "；".join(bad[:8]))
    n = sum(1 for g in groups if (g.get("attribution") or "").strip())
    print(f"  ✓ attribution 断言通过：{len(groups)} 组 / {n} 组有署名")


def assert_norm_model_safe(tables: list[dict]) -> None:
    """构建期归一化断言（五段式）：固定样例 + 禁合/必合清单。

    旧的「日期必须剥掉」检查已删除：新身份模型明确把日期/参数量/推理档作为身份段。
    """
    bad = [f"{src!r} → {_norm_model(src)!r}（期望 {want!r}）"
           for src, want in NORM_REGRESSION.items() if _norm_model(src) != want]
    for a, b in NORM_FORBIDDEN:
        if _norm_model(a) == _norm_model(b):
            bad.append(f"禁合对同 key：{a!r} == {b!r} → {_norm_model(a)!r}")
    for a, b in NORM_REQUIRED:
        if _norm_model(a) != _norm_model(b):
            bad.append(f"必合对异 key：{a!r} → {_norm_model(a)!r}；{b!r} → {_norm_model(b)!r}")
    for raw, want in BARE_ALIAS_REQUIRED.items():
        if _norm_model(raw) != want:
            bad.append(f"裸名并入失败：{raw!r} → {_norm_model(raw)!r}（期望 {want!r}）")
    for raw, want in BARE_ALIAS_FORBIDDEN.items():
        if _norm_model(raw) != want:
            bad.append(f"不并裸名被误并：{raw!r} → {_norm_model(raw)!r}（期望 {want!r}）")
    # 显示名全量反查：原始名 → 展示名必须可逆到同一身份，且不同身份不能共用展示名。
    disp_by_key: dict[str, str] = {}
    keys_by_disp: dict[str, str] = {}
    for t in tables:
        for r in t["rows"]:
            raw = r.get("raw") or r.get("m")
            if not raw:
                continue
            k = _norm_model(raw)
            d = display_model_name(raw)
            if k in disp_by_key and disp_by_key[k] != d:
                bad.append(f"同一身份多显示名：{k} → {disp_by_key[k]!r} / {d!r}")
            if d in keys_by_disp and keys_by_disp[d] != k:
                bad.append(f"不同身份共用显示名：{d!r} → {keys_by_disp[d]} / {k}")
            disp_by_key[k] = d
            keys_by_disp[d] = k
    keys = {_norm_model(r.get("raw") or r.get("m")) for t in tables for r in t["rows"]
            if r.get("raw") or r.get("m")}
    if bad:
        raise SystemExit("[归一化断言失败] " + f"{len(bad)} 处：\n" + "\n".join(bad[:12]))
    print(f"  ✓ 归一化断言通过：{len(NORM_REGRESSION)} 个固定样例 / "
          f"{len(NORM_FORBIDDEN)} 组禁合 / {len(NORM_REQUIRED)} 组必合 / "
          f"{len(BARE_ALIAS_REQUIRED)} 个裸名并入 / {len(BARE_ALIAS_FORBIDDEN)} 个不并 / "
          f"{len(keys)} 个身份")


def assert_crosssource_consistent(tables: list[dict], cross: dict) -> None:
    """构建期断言：`crosssource` 必须与「绕过 table_index 别名、按真实表 id 重算」一致。

    `table_index()` 会给 `official_*` / `arena_*` 额外注册去前缀别名，同一张表在
    `by_id` 里有两个 key；新加别名会让 `*_boards` 静默翻倍（UI 只负责显示，不会报错）。
    这里 A1 从 `tables` 原始列表按 `t["id"]` 去重**独立重算**整套 coverage，
    与输出逐字段相等 —— 等价于「别名再注册立即报错」（Architect 2026-11-12 §4 规则 6）。

    A2 集合一致性：models[] 只含 ≥2 源，单源集合（hf_models / *_only）不在此推，由 A1 保证。
    A3 行级不变量：`variants == len(raw_names)`、`boards ≤ 该源全量表数`（全量口径，
    不用窗口上界 —— 数据变旧时会误判）。
    """
    def fam(tid: str) -> str:
        tid = str(tid or "")
        if tid.startswith("openrouter_"):
            return "or"
        if tid.startswith("llmstats_"):
            return "ls"
        if tid.startswith("aa_"):
            return "aa"
        return "hf"

    # ── A1：从原始表列表重算（不经过 by_id，因此别名键不参与）──
    keys: dict[str, set[str]] = {"hf": set(), "ls": set(), "or": set(), "aa": set()}
    board_ids: dict[str, set[str]] = {"hf": set(), "ls": set(), "or": set(), "aa": set()}
    key_boards: dict[str, dict[str, set[str]]] = {"hf": {}, "ls": {}, "or": {}, "aa": {}}
    slugs: set[str] = set()
    aa_slugs: set[str] = set()
    dup_ids: list[str] = []
    seen: set[str] = set()
    for t in tables:
        tid = t.get("id") or ""
        if not tid:
            raise SystemExit("[crosssource] 存在无 id 的榜单，无法按真实表 id 去重")
        if tid in seen:
            dup_ids.append(tid)
        seen.add(tid)
        f = fam(tid)
        board_ids[f].add(tid)
        for r in t.get("rows") or []:
            raw = r.get("raw") or r.get("m") or ""
            k = _norm_model(raw)
            if not k:
                continue
            keys[f].add(k)
            key_boards[f].setdefault(k, set()).add(tid)
            if f == "or":
                slugs.add(raw)
            elif f == "aa":
                aa_slugs.add(raw)

    hf, ls, orr, aa = keys["hf"], keys["ls"], keys["or"], keys["aa"]
    expected = {
        "hf_models": len(hf),
        "ls_models": len(ls),
        "or_models": len(orr),
        "or_slugs": len(slugs),
        "aa_models": len(aa),
        "aa_slugs": len(aa_slugs),
        "hf_ls": len(hf & ls),
        "hf_or": len(hf & orr),
        "ls_or": len(ls & orr),
        "hf_aa": len(hf & aa),
        "ls_aa": len(ls & aa),
        "or_aa": len(orr & aa),
        "all_three": len(hf & ls & orr),
        "all_four": len(hf & ls & orr & aa),
        "any_two": len({k for k in hf | ls | orr
                        if sum(1 for s in (hf, ls, orr) if k in s) >= 2}),
        "hf_only": len(hf - ls - orr),
        "ls_only": len(ls - hf - orr),
        "or_only": len(orr - hf - ls),
        "aa_only": len(aa - hf - ls - orr),
    }
    cov = cross.get("coverage") or {}
    bad = [f"{k}: 输出 {cov.get(k)!r} ≠ 重算 {v}" for k, v in expected.items()
           if cov.get(k) != v]

    # ── A2：models[] 与 coverage 的集合含义一致 ──
    models = cross.get("models") or []

    def srcs(m: dict) -> set[str]:
        return set(m.get("sources") or [])

    for field, n in (("any_two", len(models)),
                     ("all_three", sum(1 for m in models if len(srcs(m)) == 3)),
                     ("hf_ls", sum(1 for m in models if {"hf", "llmstats"} <= srcs(m))),
                     ("hf_or", sum(1 for m in models if {"hf", "openrouter"} <= srcs(m))),
                     ("ls_or", sum(1 for m in models if {"llmstats", "openrouter"} <= srcs(m)))):
        if cov.get(field) != n:
            bad.append(f"{field}: coverage {cov.get(field)} ≠ models[] 计 {n}")

    # ── A3：行级不变量（榜数逐 key 从原始表重算，全量口径）──
    caps = {s: len(ids) for s, ids in board_ids.items()}
    row_bad = []
    for m in models:
        name = m.get("model")
        # `model` 是某个源的原始名，归一化后必然等于其 key（build_multisource 的 display() 保证）
        k = _norm_model(name)
        if m.get("n_sources") != len(srcs(m)):
            row_bad.append(f"{name}: n_sources {m.get('n_sources')} ≠ len(sources)")
        for s, bkey, sid in (("hf", "hf_boards", "hf"), ("ls", "ls_boards", "llmstats"),
                             ("or", "or_boards", "openrouter")):
            v = (m.get("variants") or {}).get(s)
            raws = (m.get("raw_names") or {}).get(s) or []
            boards = m.get(bkey)
            want = len(key_boards[s].get(k, ()))
            if v != len(raws):
                row_bad.append(f"{name}: variants[{s}]={v} ≠ raw_names[{s}]={len(raws)}")
            if boards != want:
                row_bad.append(f"{name}: {bkey}={boards} ≠ 按真实表 id 重算 {want}")
            if not isinstance(boards, int) or boards < 0 or boards > caps[s]:
                row_bad.append(f"{name}: {bkey}={boards!r} 越界（0..{caps[s]}）")
            elif (sid in srcs(m)) != (boards > 0):
                row_bad.append(f"{name}: {bkey}={boards} 与 sources={sorted(srcs(m))} 不自洽")

    if bad or row_bad:
        raise SystemExit("[crosssource 断言失败] " + f"{len(bad)} 处口径 / {len(row_bad)} 处行级：\n  "
                         + "\n  ".join((bad + row_bad)[:12]))
    if dup_ids:
        print(f"  ! 警告：{len(dup_ids)} 张表 id 重复：{sorted(set(dup_ids))[:5]}", file=sys.stderr)
    print(f"  ✓ crosssource 断言通过：coverage {len(expected)} 项按真实表 id 重算一致 / "
          f"{len(models)} 行集合一致 / variants 与 raw_names 对齐")


# 任务场景定义（50 场景，板块 category_id 与《任务场景.md》完全一致）
# 任务场景定义 —— **单一真源在 `task_defs.py`**（QA Minor①：此处曾手抄一份、并列决胜与 md 不一致）

# 40 场景派工 —— **单一真源在 `task_routes.py`**（审计 b1：此处曾手抄 37 条、漏 3 条 LLM Stats 行）
ROUTES = ROUTES_SINGLE_SOURCE

ALIASES = {
    "arena_ind_biz": "arena_text_industry_business_and_management_and_financial_operations",
    "arena_ind_legal": "arena_text_industry_legal_and_government",
    "arena_ind_med": "arena_text_industry_medicine_and_healthcare",
    "arena_ind_it": "arena_text_industry_software_and_it_services",
    "arena_bash": "arena_agent_bash_reliability",
    "arena_tool_hall": "arena_agent_tool_hallucination",
}

# 首页/数据总览的「各维度冠军速览」（与 build_report.py 的 HEADLINES 一致）
HEADLINES = [
    ("arena_text_overall", "文本对话 · 综合"),
    ("arena_text_style_control_overall", "文本对话 · 综合（风格控制）"),
    ("arena_text_coding", "文本 · 编程"),
    ("arena_text_math", "文本 · 数学"),
    ("arena_text_chinese", "文本 · 中文"),
    ("arena_text_hard_prompts", "文本 · 难题"),
    ("arena_text_instruction_following", "文本 · 指令遵循"),
    ("arena_text_multi_turn", "文本 · 多轮对话"),
    ("arena_agent", "Agent 能力（IPS 分）"),
    ("arena_search_overall", "搜索/联网"),
    ("arena_document_overall", "文档处理"),
    ("arena_webdev_overall", "网页开发"),
    ("arena_vision_overall", "视觉理解 · 综合"),
    ("arena_vision_ocr", "视觉 · OCR"),
    ("arena_image_edit_overall", "图像编辑"),
    ("arena_text_to_image_overall", "文生图"),
    ("arena_text_to_video_overall", "文生视频"),
    ("arena_image_to_video_overall", "图生视频"),
    ("asr_en_main", "语音识别（英文，WER 越低越好）"),
    ("tts_en_main", "语音合成"),
    ("mteb_eng_mean", "文本嵌入（MTEB 英文均值）"),
    ("mteb_retrieval_mean", "文本检索（MTEB Retrieval）"),
    ("rh_swe_bench_verified", "代码 · SWE-Bench Verified（独立实测）"),
    ("swe_arena_agent", "代码 · SWE-Arena Agent"),
    ("vbench_t2v_total", "视频生成质量（VBench T2V）"),
    ("tabarena_elo", "表格 ML（TabArena）"),
    ("opennli_overall", "自然语言推理（NLI）"),
    # ── LLM Stats 第二数据源（跨榜综合榜 / 补 HF 缺口）──
    ("llmstats_rank_code", "LLM Stats 综合 · 代码与软件工程"),
    ("llmstats_rank_math", "LLM Stats 综合 · 数学"),
    ("llmstats_rank_reasoning", "LLM Stats 综合 · 推理"),
    ("llmstats_rank_agents", "LLM Stats 综合 · Agent"),
    ("llmstats_rank_tool_calling", "LLM Stats 综合 · 工具调用"),
    ("llmstats_bench_bfcl_v4", "LLM Stats · BFCL v4（函数调用，补 HF 缺口）"),
    ("llmstats_bench_tau3_banking", "LLM Stats · tau3-bench 金融工具调用"),
    ("llmstats_bench_finance_agent_v2", "LLM Stats · Finance Agent v2（金融 Agent）"),
    ("llmstats_bench_browsecomp", "LLM Stats · BrowseComp（联网检索客观分）"),
    ("llmstats_bench_ifeval", "LLM Stats · IFEval（指令遵循客观分）"),
    ("llmstats_bench_osworld_verified", "LLM Stats · OSWorld（GUI Agent）"),
    # ── OpenRouter 第三数据源（第三方口径聚合；价格表「越低越好」不适合放进速览前三）──
    ("openrouter_aa_intelligence", "OpenRouter 聚合 · Artificial Analysis 智能指数"),
]


def parse_date(v) -> date | None:
    if not v:
        return None
    s = str(v).strip().replace("/", "-")[:10]
    try:
        return datetime.strptime(s, "%Y-%m-%d").date()
    except ValueError:
        return None


def is_lower(metric: str | None) -> bool:
    return bool(metric) and "越低越好" in str(metric)


def round_num(v, nd=6):
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return v
    if v == int(v):
        return int(v)
    return round(v, nd)


def trim_extra(extra, keep: set[str], group: str) -> dict:
    if not isinstance(extra, dict):
        return {}
    out = {}
    for k, v in extra.items():
        if k in keep or (group == "misc-bench" and k in EXTRA_KEEP["mteb"]):
            if isinstance(v, float):
                v = round_num(v)
            elif isinstance(v, list):
                v = [round_num(x) if isinstance(x, float) else x for x in v]
            out[k] = v
    return out


def load_tables(today: date | None = None) -> tuple[list[dict], dict[str, str], list[dict]]:
    tables: list[dict] = []
    group_meta: dict[str, str] = {}
    failed: list[dict] = []
    # 先按原始名注册日期/月份提示：display_model_name 之后会改写 r["m"]，
    # 若等转换后再 register，会丢失 `June '24` 这类原始月份别名。
    raw_names: list[str] = []
    alias_records: list[tuple[str, str]] = []
    for path in sorted(RAW.glob("*.json")):
        try:
            doc_pre = json.loads(path.read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001, S112
            continue
        for t in doc_pre.get("tables") or []:
            cid = str(t.get("category_id") or "")
            for r in t.get("rows") or []:
                name = str(r.get("model") or "").strip()
                if name:
                    raw_names.append(name)
                    alias_records.append((name, cid))
    register_date_bases(raw_names)
    register_bare_param_aliases(alias_records, approved=BARE_ALIAS_APPROVED)
    for path in sorted(RAW.glob("*.json")):
        try:
            doc = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            print(f"  ! 跳过 {path.name}: {exc}", file=sys.stderr)
            continue
        gid = doc.get("group") or path.stem
        group_meta[gid] = doc.get("generated_at") or ""
        for fs in doc.get("failed_sources") or []:
            failed.append({
                "group": gid,
                "name": fs.get("name"),
                "name_en": EN.failed_source_en(fs.get("name")),
                "url": fs.get("url"),
                "reason": fs.get("reason"),
            })
        keep = EXTRA_KEEP.get(gid, set())
        for t in doc.get("tables") or []:
            rows = []
            for r in t.get("rows") or []:
                rows.append({
                    "r": r.get("rank"),
                    "m": display_model_name(r.get("model"), r.get("organization")),
                    "raw": r.get("model"),
                    "o": r.get("organization"),
                    "s": round_num(r.get("score")),
                    "x": trim_extra(r.get("extra"), keep, gid),
                })
            # b7：as_of 统一归一化 ISO（openvlm `2025/04/16` → `2025-04-16`）
            as_of = normalize_as_of(t.get("as_of"))
            d = parse_date(as_of)
            # stale_days 锚定构建锚定日（不是 wall clock），保证 --no-fetch 重建幂等
            stale_days = ((today or datetime.now(TZ).date()) - d).days if d else None
            tables.append({
                "id": t.get("category_id"),
                "group": gid,
                "name": t.get("category_name") or t.get("category_id"),
                "name_en": EN.name_en(t.get("category_id") or "",
                                      t.get("category_name") or t.get("category_id")),
                "metric": t.get("metric") or "",
                "metric_en": EN.metric_en(t.get("metric")),
                "source": t.get("source_name") or "",
                "source_en": EN.source_en(t.get("source_name")),
                "url": t.get("source_url") or "",
                "as_of": as_of,
                "notes": t.get("notes") or "",
                "lower": is_lower(t.get("metric")),
                "stale": bool(stale_days is not None and stale_days > 180),
                "stale_days": stale_days,
                "n": len(rows),
                "rows": rows,
            })
    # 归一化需要「无日期 base」集合：只有 base 真实存在时，带日期的那条才算快照
    # （`Mistral-Large-2407` 并入 `mistrallarge`，但 `Codestral-2501` 保留——库里没有无日期版）
    register_date_bases(r["m"] for t in tables for r in t["rows"])
    # 组内排序：官方基准按能力域名称、其余按 category_id，便于下拉浏览
    order = {gid: i for i, (gid, _, _) in enumerate(GROUP_ORDER)}
    tables.sort(key=lambda t: (order.get(t["group"], 99), t["id"] or ""))
    # 公开面卫生：extra 键名/值命中 secret/DLP 形态即失败（详见 source_registry 的断言）
    assert_extra_keys_safe(tables, "build_ui_data")
    return tables, group_meta, failed


def table_index(tables: list[dict]) -> dict[str, dict]:
    idx = {}
    for t in tables:
        idx[t["id"]] = t
        if t["id"].startswith("official_"):
            idx.setdefault(t["id"][len("official_"):], t)
        if t["id"].startswith("arena_"):
            idx.setdefault(t["id"][len("arena_"):], t)
    for alias, target in ALIASES.items():
        if target in idx:
            idx[alias] = idx[target]
    return idx


def board_label(cid: str) -> str:
    for pre in ("official_", "arena_"):
        if cid.startswith(pre):
            return cid[len(pre):]
    return cid


def fmt_score(v) -> str:
    if v is None:
        return "—"
    if isinstance(v, (int, float)):
        s = f"{v:.4f}".rstrip("0").rstrip(".")
        return s if s else "0"
    return str(v)


def ci_state(rows: list[dict]) -> str:
    """榜首与第 2 名的 95% CI 是否重叠：overlap / separate / ''（无 CI 数据）。"""
    if len(rows) < 2:
        return ""
    ca = (rows[0].get("x") or {}).get("score_ci")
    cb = (rows[1].get("x") or {}).get("score_ci")
    if not (isinstance(ca, list) and isinstance(cb, list) and len(ca) == 2 and len(cb) == 2):
        return ""
    if None in ca or None in cb:
        return ""
    return "overlap" if not (ca[1] < cb[0] or cb[1] < ca[0]) else "separate"


# ── 公司归一化（同公司同色的数据侧契约，见 docs/QA/R5）──────────────────────
# 用户要求「同一公司的不同模型同一展示格式」。原始 `organization` 不可直接用：
# 308 种写法里有 26 组仅大小写差异、还有 qwen/alibaba、moonshot/moonshotai 这类同公司别名，
# 另有 227 行 organization 为空。这里产出归一化映射，前端按
# `vendor = of_org[row.o] || 前缀匹配(row.m) || "other"` 取色即可全页一致。
VENDOR_ALIASES = {
    "qwen": "alibaba", "alibaba-cloud": "alibaba", "alibaba-qwen": "alibaba",
    "moonshot": "moonshotai", "z-ai": "zai", "x-ai": "xai",
    "google-deepmind": "google", "deepmind": "google",
    "meta-llama": "meta", "01-ai": "01ai",
    "mistral-ai": "mistral", "mistralai": "mistral",
    "bytedance-seed": "bytedance", "tencent-hunyuan": "tencent",
    "hugging-face": "huggingface", "nvidia-ai": "nvidia", "microsoft-ai": "microsoft",
    "zai-org": "zai", "z.ai": "zai", "intern-large-models": "internlm",
    "kling": "kuaishou", "minimax-ai": "minimax", "z-ai-org": "zai",
}

VENDOR_LABELS = {
    "anthropic": "Anthropic", "openai": "OpenAI", "google": "Google", "meta": "Meta",
    "deepseek": "DeepSeek", "alibaba": "Alibaba", "moonshotai": "Moonshot AI", "zai": "Z.ai",
    "xai": "xAI", "mistral": "Mistral", "bytedance": "ByteDance", "xiaomi": "Xiaomi",
    "tencent": "Tencent", "baidu": "Baidu", "nvidia": "NVIDIA", "cohere": "Cohere",
    "microsoft": "Microsoft", "amazon": "Amazon", "ibm": "IBM", "samsung": "Samsung",
    "naver": "Naver", "upstage": "Upstage", "minimax": "MiniMax", "stepfun": "StepFun",
    "sensetime": "SenseTime", "baichuan": "Baichuan", "01ai": "01.AI", "ai21": "AI21 Labs",
    "allenai": "Allen AI", "bigcode": "BigCode", "eleutherai": "EleutherAI",
    "huggingface": "Hugging Face", "liquid": "Liquid AI", "internlm": "InternLM",
    "openbmb": "OpenBMB", "opengvlab": "OpenGVLab", "zhipu": "Zhipu",
    "thudm": "Tsinghua THUDM", "sber": "Sber", "kuaishou": "Kuaishou",
    "shengshu": "Shengshu", "pixverse": "PixVerse", "other": "Other",
}

# 模型名前缀兜底（保序，先匹配先赢；小写）——覆盖 organization 为空的行
VENDOR_PREFIX_RULES: list[tuple[str, str]] = [
    ("claude", "anthropic"), ("gemini", "google"), ("gemma", "google"),
    ("gpt", "openai"), ("chatgpt", "openai"), ("davinci", "openai"),
    ("llama", "meta"), ("qwen", "alibaba"), ("wan", "alibaba"), ("ovis", "alibaba"),
    ("deepseek", "deepseek"), ("kimi", "moonshotai"), ("glm", "zai"),
    ("mistral", "mistral"), ("mixtral", "mistral"), ("grok", "xai"),
    ("command", "cohere"), ("phi-", "microsoft"), ("nemotron", "nvidia"),
    ("olmo", "allenai"), ("yi-", "01ai"), ("internlm", "internlm"),
    ("internvl", "opengvlab"), ("minicpm", "openbmb"), ("minimax", "minimax"),
    ("hunyuan", "tencent"), ("ernie", "baidu"), ("doubao", "bytedance"),
    ("seedance", "bytedance"), ("seed", "bytedance"), ("step-", "stepfun"),
    ("baichuan", "baichuan"), ("solar", "upstage"), ("exaone", "lg"),
    ("seallm", "sea"), ("amazon", "amazon"), ("nova-", "amazon"),
    ("granite", "ibm"), ("jamba", "ai21"), ("sonar", "perplexity"),
    ("pplx", "perplexity"), ("kling", "kuaishou"), ("vidu", "shengshu"),
    ("pixverse", "pixverse"),
]


def norm_vendor(org: str | None) -> str:
    """organization → vendor id（小写、空白/下划线归一为连字符、合并同公司别名）。"""
    v = re.sub(r"[\s_]+", "-", (org or "").strip().lower())
    v = re.sub(r"-{2,}", "-", v).strip("-")
    return VENDOR_ALIASES.get(v, v) if v else ""


def build_vendors(tables: list[dict]) -> dict:
    """meta.vendors：of_org（原始写法→vendor）/ by_model_prefix / labels。"""
    of_org: dict[str, str] = {}
    for t in tables:
        for r in t.get("rows") or []:
            # 兼容 raw 层（organization）与 data.js 层（o）
            o = (r.get("organization") or r.get("o") or "").strip()
            if o:
                of_org[o] = norm_vendor(o)
    return {
        "of_org": dict(sorted(of_org.items())),
        "by_model_prefix": [[p, v] for p, v in VENDOR_PREFIX_RULES],
        "labels": VENDOR_LABELS,
    }



def build_tasks(tables_by_id: dict[str, dict]) -> list[dict]:
    """任务场景全量合成榜 —— 算法与《任务场景.md》共用 `task_defs.compute_task`。

    data.js 里存的是**全量口径**（不按窗口裁、不截 30），窗口过滤与展示条数由前端在视图期处理；
    两边用同一排序键（avg↑, n↓, 模型名字典序），因此窗口相同时结果逐项一致。
    第 31 名起只保留 model/org/avg/n/rank（无 ev 明细），见 `compute_task(top=DETAIL_N)`。
    """
    out = []
    for task in TASK_DEFS:
        res = compute_task(tables_by_id, task)
        boards = []
        for cid in task["boards"]:
            t = tables_by_id.get(cid)
            slug = board_label(cid)      # 派生 ASCII slug（目录只给 cid，禁止手抄标签）
            # name 是中文描述名 → name_en 供 EN 模式使用
            boards.append({"id": cid, "label": slug, "label_en": slug, "ok": bool(t),
                           "name": t["name"] if t else cid,
                           "name_en": (t.get("name_en") if t else None) or slug,
                           "as_of": t["as_of"] if t else None,
                           "hits": res.get("board_hits", {}).get(cid, 0)})
        extras = []
        for cid in task["extras"]:
            t = tables_by_id.get(cid)
            if not t:
                continue
            extras.append({
                "label": t["name"],
                "label_en": t.get("name_en") or board_label(cid),
                "board": cid,
                "as_of": t["as_of"],
                "lower": t["lower"],
                "top": [{"model": r["m"], "org": r.get("o"), "score": r.get("s")}
                        for r in [x for x in t["rows"] if x.get("s") is not None][:3]],
            })
        out.append({
            "id": res["id"],
            "title": res["title"],
            "title_en": res.get("title_en") or res["title"],
            "domain": res["domain"],
            "domain_zh": res["domain_zh"],
            "domain_en": res["domain_en"],
            "caliber": res["caliber"],
            "caliber_zh": res["caliber_zh"],
            "caliber_en": res.get("caliber_en") or res["caliber"],
            "strength": res["strength"],
            "strength_zh": res["strength_zh"],
            "strength_en": res["strength_en"],
            "boards": boards,
            "top": res["top"],
            "top_total": res.get("top_total", len(res["top"])),
            "single": res["single"],
            "extras": extras,
            "n_boards": len([b for b in boards if b["ok"]]),
        })
    return out


def build_routes(tables_by_id: dict[str, dict]) -> list[dict]:
    out = []
    for task, cid, signal, note in ROUTES:
        t = tables_by_id.get(cid)
        if not t:
            out.append({"task": task, "task_en": EN.route_task_en(task),
                        "board_id": cid, "signal": signal, "signal_en": EN.signal_en(signal),
                        "note": note, "ok": False})
            continue
        ranked = [r for r in t["rows"] if r.get("s") is not None]
        out.append({
            "task": task,
            "task_en": EN.route_task_en(task),
            "board_id": t["id"],
            "board_label": board_label(t["id"]),
            "board_name": t["name"],
            "board_name_en": t.get("name_en") or board_label(t["id"]),
            "signal": signal,
            "signal_en": EN.signal_en(signal),
            "note": note,
            "ok": True,
            "as_of": t["as_of"],
            "stale": t["stale"],
            "lower": t["lower"],
            "metric": t["metric"],
            "metric_en": t.get("metric_en") or EN.metric_en(t["metric"]),
            "ci": ci_state(ranked),
            "top": [{"model": r["m"], "org": r.get("o"), "score": r.get("s")}
                    for r in ranked[:3]],
        })
    return out


def build_headlines(tables_by_id: dict[str, dict]) -> list[dict]:
    out = []
    for cid, label in HEADLINES:
        t = tables_by_id.get(cid)
        if not t:
            out.append({"label": label, "board": cid, "ok": False})
            continue
        ranked = [r for r in t["rows"] if r.get("s") is not None]
        out.append({
            "label": label,
            "board": t["id"],
            "board_name": t["name"],
            "as_of": t["as_of"],
            "stale": t["stale"],
            "lower": t["lower"],
            "ok": bool(ranked),
            "top": [{"model": r["m"], "org": r.get("o"), "score": r.get("s")}
                    for r in ranked[:3]],
        })
    return out


def build_win_models(tables: list[dict], anchor: date) -> dict:
    """各时间窗口内「不同原始模型名」的个数（分片模式 core 无 rows 时的权威值）。

    口径与 UI 的 `computeWindow` 一致：**按表级 `as_of`** 过滤（缺日期/不可解析的表
    即使在非 all 窗口也剔除；`all` = 全部表），再对窗口内所有行的**原始模型名去重**计数。
    """
    out: dict[str, int] = {}
    for label, months in (("1", 1), ("3", 3), ("6", 6), ("12", 12), ("all", None)):
        if months is None:
            sel = tables
        else:
            cutoff = months_ago(anchor, months)
            sel = [t for t in tables
                   if (d := parse_date(t.get("as_of"))) and cutoff <= d <= anchor]
        out[label] = len({(r.get("raw") or r.get("m")) for t in sel for r in t["rows"]
                          if (r.get("raw") or r.get("m"))})
    vals = [out["1"], out["3"], out["6"], out["12"], out["all"]]
    if vals != sorted(vals):
        raise SystemExit(f"[win_models] 窗口越大模型数应不减：{out}")
    return out


def assert_win_models_consistent(tables: list[dict], win_models: dict, anchor: date) -> None:
    """构建期断言：`meta.win_models` 必须能从原始 tables 独立重算（口径不得漂移）。"""
    want = build_win_models(tables, anchor)
    bad = [f"{k}: 输出 {win_models.get(k)} ≠ 重算 {v}" for k, v in want.items()
           if win_models.get(k) != v]
    if bad:
        raise SystemExit("[win_models 断言失败] " + "\n  ".join(bad))
    print(f"  ✓ win_models 断言通过：1/3/6/12/all = "
          + " / ".join(str(want[k]) for k in ("1", "3", "6", "12", "all")))


WIN_COV_LABELS: tuple[tuple[str, int | None], ...] = (
    ("1", 1), ("3", 3), ("6", 6), ("12", 12), ("all", None))
WIN_COV_FIELDS = ("hf", "ls", "both", "hfOnly", "lsOnly", "orTables", "orModels")


def _win_cov_bucket(t: dict) -> str:
    """与 UI `windowCoverage()` 同口径分桶：llm-stats→ls、openrouter→or、其余全部→hf。"""
    g = str(t.get("group") or "")
    if g == "llm-stats":
        return "ls"
    if g == "openrouter":
        return "or"
    return "hf"


def build_window_coverage(tables: list[dict], anchor: date) -> dict[str, dict]:
    """各时间窗口的跨源覆盖度（S4：分片模式下 UI 直接读它，不再逐行折叠）。

    口径**照抄** UI `windowCoverage()` 的 full 分支，不得另立：
      1. 表级 `as_of` 窗口过滤：缺日期/不可解析即剔除，`all` = 全部表（与 computeWindow 一致）；
      2. 行按 `t.group` 分桶：`llm-stats`→ls、`openrouter`→or、**其余全部→hf**
         （AA / arena / misc / code / audio 都归 hf，这是前端口径，改这里会两态分叉）；
      3. 模型键 = `norm_model(row.m)`，与 JS `normModel(r.m)` 是同一函数；
      4. `both/hfOnly/lsOnly` 是 hf 与 ls 的集合关系；`orTables` 数表、`orModels` 数去重模型。
    """
    out: dict[str, dict] = {}
    for label, months in WIN_COV_LABELS:
        if months is None:
            sel = tables
        else:
            cutoff = months_ago(anchor, months)
            sel = [t for t in tables
                   if (d := parse_date(t.get("as_of"))) and cutoff <= d <= anchor]
        buckets: dict[str, set[str]] = {"hf": set(), "ls": set(), "or": set()}
        or_tables = 0
        for t in sel:
            b = _win_cov_bucket(t)
            if b == "or":
                or_tables += 1
            target = buckets[b]
            for r in t.get("rows") or []:
                k = _norm_model(str(r.get("m") or ""))
                if k:
                    target.add(k)
        hf, ls = buckets["hf"], buckets["ls"]
        out[label] = {
            "hf": len(hf), "ls": len(ls), "both": len(hf & ls),
            "hfOnly": len(hf - ls), "lsOnly": len(ls - hf),
            "orTables": or_tables, "orModels": len(buckets["or"]),
        }
    return out


def assert_window_coverage_consistent(tables: list[dict], win: dict, anchor: date) -> None:
    """构建期断言：`coverage.win` 结构完整、集合自洽、单调、体积可控、可独立重算。

    防的是「为省体积把窗口口径换回全库值」那类静默退化：一旦 split 读回全库值，
    3 个月窗口会重新出现 1959 vs full 1942 的错位，而页面不会报错。
    """
    bad: list[str] = []
    labels = [k for k, _ in WIN_COV_LABELS]
    if set(win or {}) != set(labels):
        bad.append(f"窗口键不全：{sorted(win or {})} ≠ {labels}")
    for label in labels:
        got = (win or {}).get(label) or {}
        if set(got) != set(WIN_COV_FIELDS):
            bad.append(f"{label}: 字段 {sorted(got)} ≠ {sorted(WIN_COV_FIELDS)}")
            continue
        if got["both"] + got["hfOnly"] != got["hf"]:
            bad.append(f"{label}: both+hfOnly={got['both'] + got['hfOnly']} ≠ hf={got['hf']}")
        if got["both"] + got["lsOnly"] != got["ls"]:
            bad.append(f"{label}: both+lsOnly={got['both'] + got['lsOnly']} ≠ ls={got['ls']}")
    for field in ("hf", "ls", "both", "orTables", "orModels"):
        vals = [((win or {}).get(k) or {}).get(field) for k in labels]
        if vals != sorted(vals):
            bad.append(f"{field} 应随窗口单调不减：{vals}")
    size = len(json.dumps(win, ensure_ascii=False, separators=(",", ":")))
    if size > 5120:
        bad.append(f"coverage.win 体积 {size} B 超过 5 KB 上限")
    want = build_window_coverage(tables, anchor)
    if want != win:
        bad.append("与 build_window_coverage 独立重算不一致")
    if bad:
        raise SystemExit("[coverage.win 断言失败] " + "\n  ".join(bad[:8]))
    print("  ✓ coverage.win 断言通过：1/3/6/12/all = "
          + " / ".join(f"{win[k]['hf']}+{win[k]['ls']}" for k in labels)
          + f"（{size} B）")


def build_stats(tables: list[dict], failed: list[dict]) -> dict:
    by_group = []
    for gid, title, short in GROUP_ORDER:
        ts = [t for t in tables if t["group"] == gid]
        by_group.append({
            "id": gid, "title": title, "short": short,
            "n_tables": len(ts), "n_rows": sum(t["n"] for t in ts),
            "n_models": len({(r.get("raw") or r.get("m")) for t in ts for r in t["rows"]}),
        })
    models = {(r.get("raw") or r.get("m")) for t in tables for r in t["rows"]}
    sources = {(t["source"], t["url"]) for t in tables}
    dates = sorted({t["as_of"] for t in tables if t["as_of"]})
    orgs: dict[str, int] = {}
    for t in tables:
        for r in t["rows"]:
            o = r.get("o")
            if o:
                orgs[str(o)] = orgs.get(str(o), 0) + 1
    top_orgs = sorted(orgs.items(), key=lambda kv: -kv[1])[:12]
    return {
        "n_tables": len(tables),
        "n_rows": sum(t["n"] for t in tables),
        "n_models": len(models),
        "n_sources": len(sources),
        "n_failed": len(failed),
        "date_min": dates[0] if dates else None,
        "date_max": dates[-1] if dates else None,
        "stale_tables": sum(1 for t in tables if t["stale"]),
        "by_group": by_group,
        "top_orgs": [{"org": k, "n": v} for k, v in top_orgs],
    }



def assert_en_fields(data: dict) -> None:
    """构建期断言：EN 字段必须非空且不含 CJK（EN 模式零中文的底线）。

    Frontend 的消费规则是「`*_en` 为空则回退中文」，所以这里一旦漏译，
    EN 页立刻露中文 —— 用断言把问题挡在构建期，而不是靠验收时肉眼扫。
    """
    bad: list[str] = []

    def need(val, where: str) -> None:
        if not val:
            bad.append(f"{where}: 空")
        elif EN.has_cjk(val):
            bad.append(f"{where}: 含中文 → {val[:40]}")

    for g in data["meta"].get("groups") or []:
        need(g.get("title_en"), f"group[{g.get('id')}].title_en")
        need(g.get("short_en"), f"group[{g.get('id')}].short_en")
    for t in data["tables"]:
        need(t.get("name_en"), f"table[{t.get('id')}].name_en")
        need(t.get("metric_en"), f"table[{t.get('id')}].metric_en")
        need(t.get("source_en"), f"table[{t.get('id')}].source_en")
    for task in data["tasks"]:
        need(task.get("title_en"), f"task[{task.get('id')}].title_en")
        need(task.get("caliber_en"), f"task[{task.get('id')}].caliber_en")
        need(task.get("domain_en"), f"task[{task.get('id')}].domain_en")
        need(task.get("strength_en"), f"task[{task.get('id')}].strength_en")
        for b in task.get("boards") or []:
            need(b.get("name_en"), f"task[{task.get('id')}].board[{b.get('id')}].name_en")
        for e in task.get("extras") or []:
            need(e.get("label_en"), f"task[{task.get('id')}].extra[{e.get('board')}].label_en")
    for fs in data["meta"].get("failed_sources") or []:
        need(fs.get("name_en"), f"failed_source[{fs.get('name')}].name_en")
    for r in data["routes"]:
        need(r.get("signal_en"), f"route[{r.get('board_id')}].signal_en")
        need(r.get("task_en"), f"route[{r.get('board_id')}].task_en")
    cs = data.get("crosssource") or {}
    need(cs.get("note_en"), "crosssource.note_en")
    need((cs.get("coverage") or {}).get("normalization_en"),
         "crosssource.coverage.normalization_en")
    for pb in cs.get("pairs") or []:
        need(pb.get("label_en"), f"pair[{pb.get('hf')}].label_en")
        if pb.get("ok"):
            need(pb.get("hf_name_en"), f"pair[{pb.get('hf')}].hf_name_en")
            need(pb.get("ls_name_en"), f"pair[{pb.get('ls')}].ls_name_en")
    if bad:
        raise SystemExit("[EN 断言失败] " + f"{len(bad)} 处：\n  " + "\n  ".join(bad[:15]))
    print(f"  ✓ EN 字段断言通过：{len(data['tables'])} 表 / {len(data['tasks'])} 任务 / "
          f"{len(data['routes'])} 派工，非空且无 CJK")

def _without_task_top(data: dict) -> dict:
    """data.js 专用：任务页由 JS `windowTaskView()` 从表行重算，`tasks[].top` 纯冗余。

    `ui/data.json` 仍保留完整 `tasks[].top`（QA/工具对账基线）；
    只从浏览器加载的 data.js payload 删除，保留 `top_total` 计数。
    """
    out = dict(data)
    out["tasks"] = [
        {k: v for k, v in t.items() if k != "top"}
        for t in data.get("tasks") or []
    ]
    return out


def _write_split(data: dict) -> dict:
    """§9.4 ②：把 tables[].rows 拆成 ui/data/rows/<id>.js（单表懒加载）。

    - core 的每张表保留除 `rows` 外的全部字段，并加 `rowsFile` 指针；
    - 分片脚本 append 到 `window.__LLM_DATA__.tables`，保持前端消费形状不变；
    - 文件名 = 表 id 的安全化版本（仅 [A-Za-z0-9._-]），构建期断言唯一且安全；
    - 幂等：内容确定，且清理本目录内本次未产出的 *.js（只在 ui/data/rows 下）。
    """
    ROWS_DIR.mkdir(parents=True, exist_ok=True)
    used: set[str] = set()
    produced: set[str] = set()
    core_tables: list[dict] = []
    total_rows = 0
    for idx, t in enumerate(data["tables"]):
        cid = str(t.get("id") or f"table-{idx}")
        safe = re.sub(r"[^A-Za-z0-9._-]+", "_", cid).strip("_") or f"table-{idx}"
        name = f"{safe}.js"
        n = 2
        while name in used:
            name = f"{safe}-{n}.js"
            n += 1
        used.add(name)
        if not re.fullmatch(r"[A-Za-z0-9._-]+\.js", name):
            raise SystemExit(f"[split] 分片文件名不安全：{name!r}")
        chunk = dict(t)
        rows = chunk.get("rows") or []
        total_rows += len(rows)
        core = {k: v for k, v in t.items() if k != "rows"}
        core["rowsFile"] = f"data/rows/{name}"
        core_tables.append(core)
        body = ("/* 自动生成：单表 rows 分片（§9.4 ②），不要手工编辑 */\n"
                "(function(){var D=window.__LLM_DATA__=window.__LLM_DATA__||{};"
                "D.tables=D.tables||[];D.tables.push("
                + json.dumps(chunk, ensure_ascii=False, separators=(",", ":"))
                + ");})();\n")
        (ROWS_DIR / name).write_text(body, encoding="utf-8")
        produced.add(name)

    root = ROWS_DIR.resolve()
    for p in ROWS_DIR.glob("*.js"):
        if p.resolve().parent != root:      # 绝不碰目录外文件
            raise SystemExit(f"[split] 拒绝删除目录外文件：{p}")
        if p.name not in produced:
            p.unlink()

    expected = data["meta"]["stats"]["n_rows"]
    if total_rows != expected:
        raise SystemExit(f"[split] 分片行数 {total_rows} ≠ stats.n_rows {expected}")
    if [c["id"] for c in core_tables] != [t.get("id") for t in data["tables"]]:
        raise SystemExit("[split] core 表顺序/集合与源不一致")

    out = dict(data)
    out["tables"] = core_tables
    out["meta"] = dict(data["meta"])
    out["meta"]["rowsSplit"] = True
    out["meta"]["rowsBase"] = "data/rows/"
    print(f"  ✓ 分片断言通过：{len(produced)} 个分片 / 合计 {total_rows} 行 = stats.n_rows")
    return out


def _write_meta_shards(data: dict) -> dict:
    """S4：把「首屏不需要的大块元数据」拆成按需加载的分片。

    - `ui/data/model_stats.js`：`window.__LLM_DATA__.meta.model_stats.models = [...]`（core 保留其余键）
    - `ui/data/crosssource.js`：`window.__LLM_DATA__.crosssource = {...}`
    - core 增加 `meta.shards` 指针；断言两文件非空、core 不再内嵌这两块。
    """
    meta = dict(data.get("meta") or {})
    ms = dict(meta.get("model_stats") or {})
    models = ms.pop("models", None)
    cross = data.get("crosssource")
    if models is None:
        raise SystemExit("[shards] meta.model_stats.models 缺失，无法产出分片")
    if cross is None:
        raise SystemExit("[shards] crosssource 缺失，无法产出分片")

    ROWS_DIR.parent.mkdir(parents=True, exist_ok=True)
    ms_path = ROWS_DIR.parent / "model_stats.js"
    cs_path = ROWS_DIR.parent / "crosssource.js"
    ms_path.write_text(
        "/* 自动生成：S4 元数据分片（model_stats.models），不要手工编辑 */\n"
        "window.__LLM_DATA__.meta.model_stats.models = "
        + json.dumps(models, ensure_ascii=False, separators=(",", ":"))
        + ";\n",
        encoding="utf-8",
    )
    cs_path.write_text(
        "/* 自动生成：S4 元数据分片（crosssource），不要手工编辑 */\n"
        "window.__LLM_DATA__.crosssource = "
        + json.dumps(cross, ensure_ascii=False, separators=(",", ":"))
        + ";\n",
        encoding="utf-8",
    )
    if ms_path.stat().st_size == 0 or cs_path.stat().st_size == 0:
        raise SystemExit("[shards] 分片文件为空")

    out = dict(data)
    out["meta"] = dict(meta)
    out["meta"]["model_stats"] = ms
    out["meta"]["shards"] = {
        "model_stats": "data/model_stats.js",
        "crosssource": "data/crosssource.js",
    }
    out.pop("crosssource", None)
    if "models" in out["meta"]["model_stats"]:
        raise SystemExit("[shards] core 仍内嵌 model_stats.models")
    if "crosssource" in out:
        raise SystemExit("[shards] core 仍内嵌 crosssource")
    print(f"  ✓ S4 元数据分片：model_stats.js {ms_path.stat().st_size / 1024:.0f} KB / "
          f"crosssource.js {cs_path.stat().st_size / 1024:.0f} KB")
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="重建 ui/data.js")
    ap.add_argument("--stamp", default=None,
                    help="meta.generated_at（ISO）；默认取 raw/ 最新 generated_at（M4：不拉数据则不推进）")
    ap.add_argument("--split", action="store_true",
                    help="§9.4②：data.js 输出 core（tables 不含 rows）+ ui/data/rows/<id>.js 单表分片；data.json 仍全量")
    a = ap.parse_args(argv)
    stamp = parse_stamp(a.stamp) if a.stamp else latest_raw_stamp()
    if a.stamp and stamp is None:
        print(f"错误：--stamp 无法解析（{a.stamp}）", file=sys.stderr)
        return 2
    if stamp is None:
        stamp = datetime.now(TZ)

    UI.mkdir(parents=True, exist_ok=True)
    tables, group_meta, failed = load_tables(stamp.date())
    if not tables:
        print("错误：raw/ 下没有可用的榜单数据", file=sys.stderr)
        return 1
    by_id = table_index(tables)
    # 任务场景先算一遍：既进 data["tasks"]，也供 model_stats 挂「每模型 × 场景」名次，
    # 保证两处同口径（同一个 compute_task 结果，不重算排序）。
    tasks_data = build_tasks(by_id)
    model_stats_data = build_model_stats(tables, by_id, tasks_data)
    assert_display_name_unique(model_stats_data["models"])
    overall_subset_ids = overall_subset_board_ids(tables)
    data = {
        "meta": {
            "generated_at": stamp.astimezone(TZ).isoformat(timespec="seconds"),
            "groups": [{"id": gid, "title": title, "short": short,
                        "title_en": EN.group_title_en(gid),
                        "short_en": EN.group_short_en(gid),
                        "generated_at": group_meta.get(gid, ""),
                        # 三键恒输出；全空 = 前端整行不显示
                        "attribution": GROUP_ATTR.get(gid, {}).get("attribution", ""),
                        "attribution_en": GROUP_ATTR.get(gid, {}).get("attribution_en", ""),
                        "attribution_url": GROUP_ATTR.get(gid, {}).get("attribution_url", "")}
                       for gid, title, short in GROUP_ORDER],
            # 前端兜底用的 signal 译名表（14 组合 + 4 基类）
            "signal_labels": dict(EN.SIGNAL_EN),
            "vendors": build_vendors(tables),
            # 模型查询 / 多模型对比的权威口径（不同榜 + 排除价格目录 + 厂商多数票）
            "model_stats": model_stats_data,
            # 综合能力榜口径（用户 2026-12-08 拍板）：models[].ts/tsp 即按此榜集合统计
            "overall_subset": {
                "count": len(overall_subset_ids),
                "as_of": OVERALL_SUBSET_AS_OF,
                "rule": OVERALL_SUBSET_RULE,
            },
            # 归一化同源输入：分片模式（data.js 无 rows）下前端也要能判断「base 存在才剥日期」
            "norm_bases": known_base_list(),
            # 月份别名/日期完整度提示：JS normModel/displayModelName 与 Python 逐名对齐用
            "norm_month_hints": month_hints(),
            "norm_date_hints": date_hints(),
            # 裸名 → 唯一参数变体的后处理结果：分片模式裸名行可能已不在 tables 里
            "norm_bare_aliases": bare_param_aliases(),
            # 各窗口「不同原始模型名」数（分片模式 core 无 rows 时的权威值，见 build_win_models）
            "win_models": build_win_models(tables, stamp.date()),
            "window": window_meta(months_ago(stamp.date(), WINDOW_DEFAULT_MONTHS)),
            "stats": build_stats(tables, failed),
            "failed_sources": failed,
        },
        "tables": tables,
        "tasks": tasks_data,
        "routes": build_routes(by_id),
        "headlines": build_headlines(by_id),
        "crosssource": build_crosssource(by_id),
    }
    # S4 收口（方案 C）：split 形态直接读这里的窗口值，不再拿全库 coverage 顶替；
    # 否则 3 个月窗口 split=1959 / full=1942，同一页面换个构建形态数字就变。
    data["crosssource"]["coverage"]["win"] = build_window_coverage(tables, stamp.date())
    # 构建期断言：data.js 的 tasks 必须与「同一真源重算」逐项一致（QA Minor①）
    assert_ui_tasks_consistent(data["tasks"], by_id)
    # 构建期断言：crosssource 与「绕过别名、按真实表 id 重算」一致（别名再注册立即报错）
    assert_attribution_contract(data["meta"]["groups"])
    assert_norm_model_safe(tables)
    assert_win_models_consistent(tables, data["meta"]["win_models"], stamp.date())
    assert_crosssource_consistent(tables, data["crosssource"])
    assert_window_coverage_consistent(tables, data["crosssource"]["coverage"]["win"],
                                      stamp.date())
    assert_model_stats_consistent(tables, data["meta"]["model_stats"], data["tasks"])
    # 构建期断言：EN 字段必须非空且不含 CJK（QA 的 EN 页零中文验收依赖此断言）
    assert_n_equals_boards(data["tasks"])
    report_dupe_board_rows(by_id)
    assert_en_fields(data)

    full_payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    # data.json 始终是全量（QA/工具的对账基线）；data.js 删除纯冗余的 tasks[].top。
    OUT_JSON.write_text(full_payload, encoding="utf-8")
    js_source = _without_task_top(data)
    js_data = _write_split(js_source) if a.split else js_source
    if a.split:
        js_data = _write_meta_shards(js_data)
    payload = json.dumps(js_data, ensure_ascii=False, separators=(",", ":"))
    header = ("/* 自动生成：uv run build_ui_data.py%s —— 请勿手工编辑 */\n"
              % (" --split" if a.split else ""))
    OUT_JS.write_text(header + f"window.__LLM_DATA__ = {payload};\n", encoding="utf-8")
    st = data["meta"]["stats"]
    print(f"已写 {OUT_JS}（{OUT_JS.stat().st_size / 1024:.0f} KB{'，core' if a.split else ''}）")
    print(f"已写 {OUT_JSON}")
    if a.split:
        chunks = sorted(ROWS_DIR.glob("*.js"))
        print(f"已写 {len(chunks)} 个单表分片到 {ROWS_DIR}"
              f"（最大 {max((p.stat().st_size for p in chunks), default=0) / 1024:.0f} KB）")
    print(f"  榜单 {st['n_tables']} 张 / 条目 {st['n_rows']} 条 / 模型 {st['n_models']} 个 / "
          f"来源 {st['n_sources']} 个 / 陈旧榜 {st['stale_tables']} 张 / 失败来源 {st['n_failed']} 个")
    for g in st["by_group"]:
        print(f"    {g['id']:14s} 表 {g['n_tables']:>3}  条 {g['n_rows']:>5}  模型 {g['n_models']:>4}")
    for t in data["tasks"]:
        print(f"  任务「{t['title'][:18]}」Top{t['n_boards']} 榜 → {len(t['top'])} 个模型达标")
    return 0


if __name__ == "__main__":
    sys.exit(main())



