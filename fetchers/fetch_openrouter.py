# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""OpenRouter 数据源取数 → `raw/openrouter.json`（第 8 组 `openrouter`）。

契约见 `docs/ADR-001-multi-source.md` §3.2；本脚本是**第一层（文件级）契约**的产出方，
分组元数据不在这里维护（在 `source_registry.py`）。

取数面（1–2 个请求，全部 stdlib）
--------------------------------
1. `GET /api/v1/models` —— 公开目录，免 key，实测 469 个模型，pricing/context_length 100% 覆盖，
   其中 262 个带 `benchmarks`（Artificial Analysis 三指数 + Design Arena 各榜）；
2. `GET /api/v1/auth/key` —— 仅在解析到 key 时调用，做**刷新前健康检查**，
   把 usage/limit/is_free_tier 写进 `transport`（**绝不写 key 本体、绝不写 key 前缀**）。
   key 缺失只降级健康检查，不阻断目录取数（目录公开）。

产出 3 类表（实测 1 + 3 + 28 = 32 张）
-------------------------------------
| 类 | category_id | 行数 | rank 依据 | score |
|---|---|---|---|---|
| A 价格目录 | `openrouter_price_catalog` | 全量（随目录漂移） | 本脚本按输入价升序（**声明过的排序键**），同价按 id 字典序稳定排序 | 输入价 USD/1M tokens |
| B AA 指数 | `openrouter_aa_{intelligence,coding,agentic}` | Top N（默认 30） | 按该 AA 指数降序 | AA 指数值 |
| C Design Arena | `openrouter_design_arena_<arena>_<category>` | Top N（不足则全量） | **按源方 `rank` 字段升序** | Elo |

为什么 B/C 的 rank 不是"响应顺序"
--------------------------------
审计 B4 实测：OpenRouter `?category=` 的列表顺序既不按分数也不按价格，是策展结果 ——
把响应顺序当排名会虚构出一个不存在的排名。所以：
* B 类 rank = 按 AA 指数降序的位次（排序键写在 metric/notes 里，不假装是源方榜）；
* C 类 rank = **源方 `rank` 字段**决定顺序，响应顺序完全不参与。

⚠️ Design Arena 源方 `rank` **存在并列**（实测 models/website 前 35 个 rank 为
`1,2,3,3,4,4,5,6,6,...`），不是唯一名次。本项目既有约定（见 `fetch_official_bench.py`
与 `fetchers/collect_code_bench.py`）是：**表内 `rank` 编号为 1..N 位次，源方原始并列名次
原样保留在 `extra.source_rank`，不作任何篡改**。本脚本沿用该约定。

凭据解析顺序（绝不打印 key）
---------------------------
  1) 环境变量 `OPENROUTER_API_KEY`
  2) `<项目>/../../AI-settings/secrets/secrets.env`（AI-settings 唯一明文真源）

  本项目**不再读取 `~/.dsh/.env`**（b4：那是 LLM Stats 的历史兼容路径，
  与本任务的规则「只从 secrets.env 或环境变量读取」不符）。

用法
----
  uv run fetchers/fetch_openrouter.py                # 默认：目录 + AA 三榜 + DA 各榜 Top30
  uv run fetchers/fetch_openrouter.py --top 50       # 每张榜取前 50
  uv run fetchers/fetch_openrouter.py --dry-run      # 只打印端点计划，不联网
  uv run fetchers/fetch_openrouter.py --out /tmp/x.json

失败降级（与其余 7 组语义一致）
------------------------------
* 目录请求失败（网络/5xx/超时）→ **不写 raw、保留旧快照**，退出码 1（refresh_data 记 warn）；
* 某模型缺 `benchmarks` → 只影响 B/C 类，A 类目录仍全量收录；
* auth/key 失败 → 只降级健康检查；
* Design Arena 某组合模型数 < 5 → 跳过并记入 `failed_sources` 备查。
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path

HERE = Path(__file__).resolve().parent          # llm-rankings/fetchers
ROOT = HERE.parent                              # llm-rankings
RAW = ROOT / "raw"
OUT_JSON = RAW / "openrouter.json"

GROUP = "openrouter"
TZ = timezone(timedelta(hours=8))

BASE = "https://openrouter.ai"
MODELS_URL = f"{BASE}/api/v1/models"
KEY_URL = f"{BASE}/api/v1/auth/key"
SITE = "https://openrouter.ai/models"

USER_AGENT = "llm-rankings/2.1 (+https://openrouter.ai)"
TIMEOUT = 90
RETRIES = 4

TOP_DEFAULT = 0    # 0 = 不限（抓全量）；`--top N` 可限制。展示层仍只切 Top30
DA_MIN_MODELS = 5           # 组合门槛（ADR-001 §3.2 C）：覆盖过少的组合不成榜

# (AA 指数键, category_id 中段, 中文名)
AA_INDEXES = [
    ("intelligence_index", "intelligence", "智能指数"),
    ("coding_index", "coding", "编码指数"),
    ("agentic_index", "agentic", "Agent 指数"),
]
AA_EXTRA_KEY = {
    "intelligence_index": "aa_intelligence",
    "coding_index": "aa_coding",
    "agentic_index": "aa_agentic",
}

SOURCE_NAME = "OpenRouter 模型目录（含聚合的 Artificial Analysis / Design Arena）"


# ────────────────────────────────────────────────────────────── 凭据
def resolve_key() -> tuple[str | None, str]:
    """返回 (key, 来源说明)。**只返回来源说明，绝不返回/打印 key 本体。**"""
    env = os.environ.get("OPENROUTER_API_KEY", "").strip()
    if env:
        return env, "环境变量 OPENROUTER_API_KEY"

    secrets = ROOT.parent.parent / "AI-settings" / "secrets" / "secrets.env"
    if secrets.is_file():
        m = re.search(r"^\s*OPENROUTER_API_KEY\s*=\s*(\S+)\s*$",
                      secrets.read_text(encoding="utf-8", errors="replace"), re.M)
        if m:
            return m.group(1).strip().strip('"\''), "AI-settings/secrets/secrets.env"

    return None, "未找到（OPENROUTER_API_KEY 环境变量 / AI-settings/secrets/secrets.env）"


# ────────────────────────────────────────────────────────────── HTTP
class Budget:
    """请求计数（写进 transport 取证）。"""

    def __init__(self) -> None:
        self.requests = 0
        self.endpoints: list[str] = []

    def hit(self, url: str) -> None:
        self.requests += 1
        if url not in self.endpoints:
            self.endpoints.append(url)


def http_json(url: str, key: str | None = None, budget: Budget | None = None,
              timeout: int = TIMEOUT, retries: int = RETRIES) -> tuple[int, object | None, str]:
    """GET → (status, json|None, errmsg)。429/5xx/网络错误按 3*i 秒退避重试。"""
    headers = {"Accept": "application/json", "User-Agent": USER_AGENT}
    if key:
        headers["Authorization"] = f"Bearer {key}"
    last = ""
    for attempt in range(retries):
        req = urllib.request.Request(url, headers=headers)
        if budget is not None:
            budget.hit(url)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                body = resp.read().decode("utf-8", "replace")
            return resp.status, json.loads(body), ""
        except urllib.error.HTTPError as exc:
            last = f"HTTP {exc.code}"
            if exc.code not in (429, 500, 502, 503, 504):
                return exc.code, None, last
        except json.JSONDecodeError as exc:
            return 0, None, f"响应非 JSON：{exc}"
        except Exception as exc:  # noqa: BLE001
            last = str(exc)
        if attempt < retries - 1:
            time.sleep(3 * (attempt + 1))
    return 0, None, f"重试 {retries} 次仍失败：{last}"


# ────────────────────────────────────────────────────────────── 小工具
def dec(v) -> Decimal | None:
    """定价字符串 → Decimal（源方是字符串，如 "0.000002"）。R3：不经 float 中转。"""
    if v is None or v == "":
        return None
    try:
        return Decimal(str(v).strip())
    except (InvalidOperation, ValueError):
        return None


def per_million(v) -> float | None:
    """USD/token → USD/1M tokens，保留 6 位（ADR §3.2 / R3）。

    **负值不是价格**：实测 8 个路由模型（`openrouter/auto`、`openrouter/fusion`、
    `nvidia/switchyard` 等）的 `pricing.prompt` / `completion` 都是 `-1` 哨兵，
    表示「按路由动态计价、无固定单价」。直接乘 1e6 会得到 -1,000,000 USD/1M 并被
    排到「最便宜」第 1 名 —— 那是虚构出的价格。故负值一律返回 None（不参与价格排名）。
    """
    d = dec(v)
    if d is None or d < 0:
        return None
    return float(round(d * Decimal(1_000_000), 6))


def is_dynamic_priced(m: dict) -> bool:
    """该模型是否用负价哨兵（动态路由计价）。"""
    p = m.get("pricing") or {}
    d = dec(p.get("prompt"))
    return d is not None and d < 0


def org_of(model_id: str) -> str:
    return model_id.split("/", 1)[0] if "/" in model_id else ""


def slug(s: str) -> str:
    """category_id 消毒：非 [a-z0-9_] → _（ADR R2：agenticslides(html) 等近重名家族）。"""
    return re.sub(r"[^a-z0-9_]+", "_", str(s).strip().lower()).strip("_") or "unnamed"


_VARIANT_SUFFIX_RE = re.compile(r":(free|batch)$")


def base_slug(model_id) -> str:
    """去掉 `:free` / `:batch` 端点后缀 → 模型 base slug（b3 去重键）。"""
    return _VARIANT_SUFFIX_RE.sub("", str(model_id or ""))


def variant_pref(m: dict) -> int:
    """变体优选级：无后缀 0 > `:free` 1 > `:batch` 2（同 slug 只留一个）。"""
    mid = str(m.get("id") or "")
    if not _VARIANT_SUFFIX_RE.search(mid):
        return 0
    return 1 if mid.endswith(":free") else 2


def modalities(m: dict) -> str | None:
    """输入/输出模态 → `in→out` 可读格式（b2）。

    旧实现把两组直接逗号拼接，文本模型会显示 `text,text`（读者无法区分输入/输出）。
    新格式：`text→text` 在相同值时去重为 `text`；不同时如 `image+text→text`。
    """
    arch = m.get("architecture") or {}
    ins = [str(x) for x in (arch.get("input_modalities") or [])]
    outs = [str(x) for x in (arch.get("output_modalities") or [])]
    if not ins and not outs:
        return None
    i = "+".join(dict.fromkeys(ins))
    o = "+".join(dict.fromkeys(outs))
    if i == o:
        return i or o
    if not i:
        return f"→{o}"
    if not o:
        return i
    return f"{i}→{o}"


def base_extra(m: dict) -> dict:
    """A/B/C 三类共用的 extra 字段。"""
    p = m.get("pricing") or {}
    prompt, completion = dec(p.get("prompt")), dec(p.get("completion"))
    out = {
        "completion_price": per_million(p.get("completion")),
        "context_length": m.get("context_length"),
        "modalities": modalities(m),
        "free": bool(prompt is not None and completion is not None
                     and prompt == 0 and completion == 0),
        "knowledge_cutoff": m.get("knowledge_cutoff"),
    }
    if prompt is not None and prompt < 0:
        out["dynamic_pricing"] = True      # 负价哨兵：路由动态计价，无固定单价
    return out


def aa_of(m: dict) -> dict:
    bm = m.get("benchmarks")
    aa = (bm or {}).get("artificial_analysis") if isinstance(bm, dict) else None
    return aa if isinstance(aa, dict) else {}


def da_of(m: dict) -> list[dict]:
    bm = m.get("benchmarks")
    da = (bm or {}).get("design_arena") if isinstance(bm, dict) else None
    return [d for d in da if isinstance(d, dict)] if isinstance(da, list) else []


def table(**kw) -> dict:
    """统一表结构（第一层契约：REQUIRED_TABLE_KEYS）。"""
    return kw


# ────────────────────────────────────────────────────────────── A 类：价格目录
def build_price_catalog(models: list[dict], as_of: str) -> dict:
    """全量价格目录。rank = 本脚本声明的排序键（输入价升序，同价按 id），非源方榜。"""

    def price_key(m: dict):
        d = dec((m.get("pricing") or {}).get("prompt"))
        priced = d is not None and d >= 0
        # 有固定价的排前面按价升序；无固定价（含 -1 哨兵）/ 无定价的排末尾；同价按 id 字典序
        return (not priced, d if priced else Decimal(0), str(m.get("id") or ""))

    ordered = sorted(models, key=price_key)
    rows = []
    n_free = n_dynamic = 0
    for i, m in enumerate(ordered, 1):
        ex = base_extra(m)
        if ex["free"]:
            n_free += 1
        if ex.get("dynamic_pricing"):
            n_dynamic += 1
        rows.append({
            "rank": i,
            "model": m.get("id"),
            "organization": org_of(str(m.get("id") or "")),
            # 负价哨兵 → score 为 None（不虚构价格、不参与价格排名）
            "score": per_million((m.get("pricing") or {}).get("prompt")),
            "extra": ex,
        })
    return table(
        category_id="openrouter_price_catalog",
        category_name="OpenRouter 价格目录（输入价升序）",
        source_name=SOURCE_NAME,
        source_url=SITE,
        metric=("输入价 USD/1M tokens（**越低越好**；免费模型为 0）；"
                "排序键=本目录按输入价升序，同价按模型 id 字典序"),
        as_of=as_of,
        notes=(f"OpenRouter 目录 {len(models)} 个模型全部收录（含 `:free` 变体，id 原样保留）。"
               f"其中免费档（prompt 与 completion 均为 0）{n_free} 个。"
               "**rank 语义（重要）**：OpenRouter 没有官方价格榜，本表的 `rank` 是"
               "**本脚本按输入价升序**（同价按 model id 字典序）编出的位次，属「声明过的排序键」，"
               "不是源方名次；价格数值本身逐字来自 `pricing.prompt`，未做任何推算。"
               + (f"**{n_dynamic} 个模型无固定单价**（`pricing.prompt` 为负值哨兵 `-1`，表示"
                  "按路由动态计价，如 `openrouter/auto`、`openrouter/fusion`、"
                  "`nvidia/switchyard` 等路由模型）：这些行 `score` 为空、排在表末尾，"
                  "**不为其编造价格名次**，仅以 `extra.dynamic_pricing` 标注。"
                  if n_dynamic else "")
               + "无定价的模型同样排在末尾。extra 含输出价/上下文长度/模态/是否免费/知识截止。"
               "数据来自 REST `/api/v1/models`（公开免 key）。"),
        rows=rows,
    )


# ────────────────────────────────────────────────────────────── B 类：AA 指数
def build_aa_tables(models: list[dict], as_of: str, top: int) -> list[dict]:
    out = []
    for key, mid, zh in AA_INDEXES:
        scored = [(m, aa_of(m).get(key)) for m in models]
        scored = [(m, v) for m, v in scored if isinstance(v, (int, float))]
        n_raw = len(scored)
        # b3：按 base slug 去重（`:batch` / `:free` 是同一模型的另一个端点，分数相同，
        # 不去重会让同一模型占掉两个名次）。保留：无后缀 > :free > :batch；同优先级取高分。
        best: dict[str, tuple[dict, float]] = {}
        for m, v in scored:
            b = base_slug(m.get("id"))
            cur = best.get(b)
            if cur is None or (variant_pref(m), -float(v)) < (variant_pref(cur[0]), -float(cur[1])):
                best[b] = (m, v)
        scored = list(best.values())
        n_after = len(scored)
        scored.sort(key=lambda mv: (-float(mv[1]), str(mv[0].get("id") or "")))
        picked = scored[:top] if top else scored
        rows = []
        for i, (m, v) in enumerate(picked, 1):
            ex = base_extra(m)
            for k2, _mid2, _zh2 in AA_INDEXES:      # 三个指数都带上，便于横向看
                ex[AA_EXTRA_KEY[k2]] = aa_of(m).get(k2)
            rows.append({
                "rank": i,
                "model": m.get("id"),
                "organization": org_of(str(m.get("id") or "")),
                "score": v,
                "extra": ex,
            })
        out.append(table(
            category_id=f"openrouter_aa_{mid}",
            category_name=f"Artificial Analysis · {zh}（经 OpenRouter 目录聚合）",
            source_name=SOURCE_NAME,
            source_url=SITE,
            metric=f"Artificial Analysis {zh}（越高越好）",
            as_of=as_of,
            notes=(f"OpenRouter 目录中带 `benchmarks.artificial_analysis.{key}` 的条目 "
                   f"{n_raw} 条，**按 base slug 去重 `:batch`/`:free` 变体后 {n_after} 个模型**"
                   f"（移除 {n_raw - n_after} 个变体），按该指数降序取前 {len(picked)} 名。"
                   "**rank 语义**：源方该指数只给分值、不给名次，本表 `rank` 是按该指数"
                   "降序排列的位次（声明过的排序键），同分按 model id 字典序。"
                   "**口径**：Artificial Analysis 是第三方独立评测，经 OpenRouter 目录聚合转发，"
                   "不是 OpenRouter 自评测；与本报告其余榜单不可横向比较。"
                   "extra 含其余两个 AA 指数、输出价、上下文长度、是否免费。"),
            rows=rows,
        ))
    return out


# ────────────────────────────────────────────────────────────── C 类：Design Arena
def build_da_tables(models: list[dict], as_of: str, top: int
                    ) -> tuple[list[dict], list[dict]]:
    """返回 (表清单, 被跳过的组合清单)。rank 顺序 = 源方 rank 字段，绝不用响应顺序。"""
    combos: dict[tuple[str, str], list[tuple[dict, dict]]] = defaultdict(list)
    for m in models:
        for d in da_of(m):
            arena, cat = d.get("arena"), d.get("category")
            if arena is None or cat is None:
                continue
            combos[(str(arena), str(cat))].append((m, d))

    tables: list[dict] = []
    skipped: list[dict] = []
    for (arena, cat), raw_items in sorted(combos.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        # b3：同一模型可能以 base / `:batch` / `:free` 多个端点重复出现（同分），
        # 按 base slug 去重后再判门槛与名次，否则同一模型会占多个名次。
        best: dict[str, tuple[dict, dict]] = {}
        for m, d in raw_items:
            b = base_slug(m.get("id"))
            cur = best.get(b)
            if cur is None or (variant_pref(m), d.get("rank") or 9 ** 9) < \
                    (variant_pref(cur[0]), cur[1].get("rank") or 9 ** 9):
                best[b] = (m, d)
        items = list(best.values())
        n_raw, n_models = len(raw_items), len(items)
        if n_models < DA_MIN_MODELS:
            skipped.append({
                "name": f"Design Arena {arena}/{cat}",
                "url": SITE,
                "reason": (f"去重后仅 {n_models} 个模型（原始 {n_raw} 条含变体，"
                           f"<{DA_MIN_MODELS} 门槛，不成榜）"),
            })
            continue
        # 源方 rank 升序（并列时按 model id 稳定排序）→ 位次 1..N
        items.sort(key=lambda md: (
            md[1].get("rank") if isinstance(md[1].get("rank"), (int, float)) else 9 ** 9,
            str(md[0].get("id") or ""),
        ))
        picked = items[:top] if top else items
        tie_groups = len({d.get("rank") for _m, d in picked})
        rows = []
        for i, (m, d) in enumerate(picked, 1):
            ex = base_extra(m)
            ex["source_rank"] = d.get("rank")       # 源方原始并列名次，原样保留
            ex["win_rate"] = d.get("win_rate")
            for k2, _mid2, _zh2 in AA_INDEXES:
                ex[AA_EXTRA_KEY[k2]] = aa_of(m).get(k2)
            rows.append({
                "rank": i,
                "model": m.get("id"),
                "organization": org_of(str(m.get("id") or "")),
                "score": d.get("elo"),
                "extra": ex,
            })
        tie_note = ""
        if tie_groups < len(picked):
            tie_note = (f"源方 `rank` 存在并列（本表收录的 {len(picked)} 行对应 {tie_groups} 个"
                        f"不同源方名次），本表 `rank` 是按源方 `rank` 升序排列后的位次 1..{len(picked)}，"
                        "源方原始并列名次原样保留在 `extra.source_rank`，未作篡改。")
        tables.append(table(
            category_id=f"openrouter_design_arena_{slug(arena)}_{slug(cat)}",
            category_name=f"Design Arena · {arena}/{cat}（{n_models} 个模型）",
            source_name=SOURCE_NAME,
            source_url=SITE,
            metric="Design Arena Elo（第三方竞技场评分，越高越好）",
            as_of=as_of,
            notes=("OpenRouter 目录聚合的 Design Arena 榜；"
                   f"该组合在目录共 {n_raw} 条（含 `:batch`/`:free` 变体），"
                   f"**按 base slug 去重后 {n_models} 个模型**（移除 {n_raw - n_models} 个变体），"
                   f"本表按源方 `rank` 升序取前 {len(picked)} 名（不足则全量）。"
                   + tie_note +
                   "**口径**：Design Arena 属第三方竞技场评测，非 OpenRouter 自评测，"
                   "与本报告其余榜单不可横向比较。"
                   "extra 含源方名次、win_rate 与三个 AA 指数。"),
            rows=rows,
        ))
    return tables, skipped


# ────────────────────────────────────────────────────────────── 主流程
def build_doc(models: list[dict], generated_at: str, as_of: str, top: int,
              transport: dict) -> dict:
    price = build_price_catalog(models, as_of)
    aa = build_aa_tables(models, as_of, top)
    da, skipped = build_da_tables(models, as_of, top)
    tables = [price, *aa, *da]

    # 契约自检：category_id 全局唯一 + rank 1..N 连续（build_report 的门禁）
    ids = [t["category_id"] for t in tables]
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        raise SystemExit(f"错误：category_id 重复 {dup}")
    for t in tables:
        got = [r["rank"] for r in t["rows"]]
        if got != list(range(1, len(got) + 1)):
            raise SystemExit(f"错误：{t['category_id']} 的 rank 非 1..N 连续")

    return {
        "group": GROUP,
        "generated_at": generated_at,
        "source": SOURCE_NAME,
        "transport": transport,
        "tables": tables,
        "failed_sources": skipped,
    }


def write_atomic(path: Path, text: str) -> None:
    """先写临时文件再替换：中途失败不会毁掉旧快照（数据安全）。"""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="OpenRouter 数据源取数（第三数据源）")
    ap.add_argument("--top", type=int, default=TOP_DEFAULT, help="B/C 类每榜取前 N；0=不限（默认全量）")
    ap.add_argument("--dry-run", action="store_true", help="只打印端点计划，不联网")
    ap.add_argument("--out", default=None, help="输出路径（默认 raw/openrouter.json）")
    ap.add_argument("--models-json", default=None,
                    help="用本地已保存的 /api/v1/models 响应离线渲染（测试/复现用）")
    a = ap.parse_args(argv)

    key, key_src = resolve_key()
    out = Path(a.out) if a.out else OUT_JSON

    print(f"OpenRouter 数据源 → {out}")
    print(f"凭据：{key_src}（key 长度 {len(key) if key else 0}，不打印本体）")
    print(f"端点计划：{MODELS_URL}" + (f" + {KEY_URL}（健康检查）" if key else ""))

    if a.dry_run:
        print("dry-run：未联网，未写文件。")
        return 0

    budget = Budget()
    if a.models_json:
        # 离线渲染：用本地响应，链路上不做任何网络请求（也不做 auth 检查）
        doc = json.loads(Path(a.models_json).read_text(encoding="utf-8"))
        models = doc.get("data") or []
        print(f"离线读取 {a.models_json}：{len(models)} 个模型")
    else:
        status, doc, err = http_json(MODELS_URL, budget=budget)
        if status != 200 or not isinstance(doc, dict):
            print(f"错误：目录请求失败（{err or status}）—— 不写 raw，保留旧快照", file=sys.stderr)
            return 1
        models = doc.get("data") or []
        if not models:
            print("错误：目录响应里没有 data —— 不写 raw，保留旧快照", file=sys.stderr)
            return 1
        print(f"目录：{len(models)} 个模型")

    n_bm = sum(1 for m in models if isinstance(m.get("benchmarks"), dict) and m.get("benchmarks"))
    print(f"其中带 benchmarks：{n_bm}")

    # 健康检查（只有拿到 key 才做；失败只降级这一项）
    auth: dict = {"checked": False, "source": key_src}
    if key and not a.models_json:
        st, body, err = http_json(KEY_URL, key=key, budget=budget)
        if st == 200 and isinstance(body, dict):
            d = body.get("data") or {}
            auth.update({
                "checked": True,
                "usage": d.get("usage"),
                "limit": d.get("limit"),
                "is_free_tier": d.get("is_free_tier"),
            })
            print(f"auth/key：有效（usage={d.get('usage')} limit={d.get('limit')} "
                  f"is_free_tier={d.get('is_free_tier')}）")
        else:
            auth["reason"] = err or f"HTTP {st}"
            print(f"auth/key：检查失败（{auth['reason']}）—— 仅降级健康检查，目录照常")
    elif not key:
        auth["reason"] = "key 未解析到，跳过健康检查（目录公开，不受影响）"
        print(f"auth/key：跳过（{auth['reason']}）")

    now = datetime.now(TZ)
    generated_at = now.isoformat(timespec="seconds")
    as_of = now.strftime("%Y-%m-%d")
    transport = {
        "mode": "rest",
        "endpoints": budget.endpoints or [MODELS_URL],
        "requests": budget.requests,
        "models_total": len(models),
        "models_with_benchmarks": n_bm,
        "auth": auth,
        "top": a.top,
        "da_min_models": DA_MIN_MODELS,
    }

    result = build_doc(models, generated_at, as_of, a.top, transport)
    write_atomic(out, json.dumps(result, ensure_ascii=False, indent=1))

    n_price = len(result["tables"][0]["rows"])
    n_aa = len(AA_INDEXES)
    n_da = len(result["tables"]) - 1 - n_aa
    total_rows = sum(len(t["rows"]) for t in result["tables"])
    print(f"已写 {out}（{out.stat().st_size / 1024:.0f} KB）")
    print(f"  表 {len(result['tables'])} 张 = 价格目录 {n_price} 行 + AA {n_aa} 张 + "
          f"Design Arena {n_da} 张；条 {total_rows}")
    print(f"  Design Arena 跳过组合 {len(result['failed_sources'])} 个（<{DA_MIN_MODELS} 模型）")
    top_aa = result["tables"][1]["rows"][0]
    print(f"  AA 智能指数榜首：{top_aa['model']} ({top_aa['score']})")
    cheap = result["tables"][0]["rows"][0]
    print(f"  价格榜首（最便宜）：{cheap['model']} ({cheap['score']} USD/1M)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
