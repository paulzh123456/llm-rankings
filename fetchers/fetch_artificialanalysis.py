# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Artificial Analysis 免费档（Data API v2）→ raw/artificialanalysis.json。

契约：ARCH-R14 v3.1 §7.2 / §7.3。
- 端点 GET /api/v2/language/models/free?page=1..N（免费档 200/页，约 4 页）；
- key 槽位 ArtificialAnalysis_API_KEY → _KEY1 → _KEY2；仅 429 quota_exceeded 切槽，
  401/403 记 fatal 不盲切（source_kit.KeyRing 同一规则）；
- 9 张表：aa_intelligence + 6 个 Capability + aa_price_catalog + aa_performance；
  coding/agentic 恒 null，不出榜；
- 性能只用 performance_v3（mean 口径），覆盖率按实际响应写入 notes；
- as_of = 抓取日兜底，且经表级 content_hash 门控：内容未变不前进（§4.3）。
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent          # llm-rankings/fetchers
ROOT = HERE.parent                              # llm-rankings
if str(ROOT) not in sys.path:                   # 允许 `uv run fetchers/xxx.py` 时 import 仓库根 source_kit
    sys.path.insert(0, str(ROOT))
from source_kit import (
    Budget,
    FetchState,
    KeyRing,
    KeySlot,
    is_quota_exceeded,
    preserve_missing_tables,
    resolve_key_slots,
    seed_state_from_raw,
)

TZ = timezone(timedelta(hours=8))
BASE_URL = "https://artificialanalysis.ai"
API_PATH = "/api/v2/language/models/free"
SOURCE_NAME = "Artificial Analysis（Data API 免费档）"
SOURCE_URL = "https://artificialanalysis.ai"
SECRETS_ENV = ROOT.parent.parent / "AI-settings" / "secrets" / "secrets.env"
STATE_FILE = ROOT / "index" / "fetch-state.json"
OUT_JSON = ROOT / "raw" / "artificialanalysis.json"
KEY_SLOTS: list[tuple[str, str]] = [
    ("primary", "ArtificialAnalysis_API_KEY"),
    ("backup1", "ArtificialAnalysis_API_KEY1"),
    ("backup2", "ArtificialAnalysis_API_KEY2"),
]
RETRY_429_MAX = 3
REQUEST_TIMEOUT = 60

# (evaluation key, table id, 中文名)
INDEXES: list[tuple[str, str, str]] = [
    ("artificial_analysis_intelligence_index", "aa_intelligence", "综合智能指数"),
    ("artificial_analysis_finance_and_accounting_index", "aa_finance_and_accounting", "金融与会计"),
    ("artificial_analysis_strategy_and_ops_index", "aa_strategy_and_ops", "战略与运营"),
    ("artificial_analysis_legal_index", "aa_legal", "法律"),
    ("artificial_analysis_healthcare_and_medical_index", "aa_healthcare_and_medical", "医疗健康"),
    ("artificial_analysis_engineering_index", "aa_engineering", "工程"),
    ("artificial_analysis_economics_index", "aa_economics", "经济"),
]
PERF_KEYS = [
    "mean_output_tokens_per_second",
    "mean_time_to_first_token_seconds",
    "mean_time_to_first_answer_token_seconds",
]
PRICE_KEYS = [
    "price_1m_input_tokens",
    "price_1m_output_tokens",
    "price_1m_cache_hit_tokens",
    "price_1m_cache_write_tokens",
]


def resolve_keys(key_file: str | None = None) -> list[KeySlot]:
    """解析全部可用 key 槽位（只含解析到的）。绝不打印 key 本体。"""
    return resolve_key_slots(KEY_SLOTS, key_file, SECRETS_ENV)


def as_num(v) -> float | None:
    """数值归一：bool / NaN / 字符串一律视为无值，不把 null 当 0。"""
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return None
    f = float(v)
    return f if math.isfinite(f) else None


def creator_name(m: dict) -> str | None:
    c = m.get("model_creator")
    if isinstance(c, dict):
        return c.get("name") or c.get("id")
    return str(c) if c else None


def model_name(m: dict) -> str | None:
    return m.get("name") or m.get("slug") or m.get("id")


def slug_of(m: dict) -> str:
    """去重键：source_id 固定为 artificialanalysis；行身份 = AA slug，缺失回退上游 id。"""
    return str(m.get("slug") or m.get("id") or "")


def base_extra(m: dict) -> dict:
    return {
        "slug": m.get("slug"),
        "model_creator": creator_name(m),
        "release_date": m.get("release_date"),
    }


def request_json(url: str, ring: KeyRing, budget: Budget,
                 timeout: int = REQUEST_TIMEOUT) -> tuple[dict, dict, int]:
    """GET JSON：429 quota_exceeded 切槽；401/403 fatal；普通 429 有限退避。"""
    attempt = 0
    while True:
        budget.spend()
        ring.note_request()
        req = urllib.request.Request(url, headers={
            "x-api-key": ring.current.value,
            "Accept": "application/json",
            "User-Agent": "llm-rankings-aa/1.0",
        })
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw = resp.read()
                hdrs = {k.lower(): v for k, v in resp.headers.items()}
                return json.loads(raw.decode("utf-8", "replace")), hdrs, len(raw)
        except urllib.error.HTTPError as exc:
            body_txt = exc.read().decode("utf-8", "replace")
            hdrs = {k.lower(): v for k, v in (exc.headers or {}).items()}
            try:
                payload = json.loads(body_txt) if body_txt else {}
            except json.JSONDecodeError:
                payload = {"_raw": body_txt}
            if is_quota_exceeded(exc.code, payload):
                if ring.quota_advance(detail=str(payload)[:160]):
                    continue
                raise RuntimeError("所有 key 槽位均已配额耗尽（quota_exceeded）")
            if exc.code in (401, 403):
                ring.note_fatal(exc.code, payload)
                raise RuntimeError(f"HTTP {exc.code}（fatal，不切换 key 槽位）: {str(payload)[:160]}")
            if exc.code == 429 and attempt < RETRY_429_MAX:
                m = re.search(r"[Rr]etry after (\d+)", body_txt)
                wait = int(m.group(1)) + 1 if m else 5 * (attempt + 1)
                print(f"    · 429 限流，等待 {wait}s 后重试（{attempt + 1}/{RETRY_429_MAX}）", flush=True)
                time.sleep(wait)
                attempt += 1
                continue
            raise RuntimeError(f"HTTP {exc.code}: {str(payload)[:160]}")
        except Exception as exc:
            raise RuntimeError(f"请求失败 {url} → {exc}") from exc


def fetch_pages(base_url: str, ring: KeyRing, budget: Budget,
                max_pages: int = 20) -> tuple[list[dict], list[dict], str | None, str | None]:
    """按 pagination 翻页；返回 (models, runs, tier, index_version)。"""
    models: list[dict] = []
    runs: list[dict] = []
    page = 1
    total_pages = 1
    tier = index_version = None
    while page <= min(total_pages, max_pages):
        url = f"{base_url.rstrip('/')}{API_PATH}?page={page}"
        doc, hdrs, nbytes = request_json(url, ring, budget)
        if page == 1:
            tier = doc.get("tier")
            index_version = doc.get("intelligence_index_version")
        data = doc.get("data") or []
        pag = doc.get("pagination") or {}
        if pag.get("total_pages"):
            total_pages = int(pag["total_pages"])
        models.extend(data)
        runs.append({
            "page": page,
            "status": 200,
            "bytes": nbytes,
            "rows": len(data),
            "rate_limit": {k: hdrs.get(k) for k in
                           ("x-aa-tier", "x-ratelimit-limit", "x-ratelimit-remaining",
                            "x-ratelimit-reset")},
        })
        print(f"  page {page}/{total_pages}: {len(data)} 条（累计 {len(models)}）")
        if not pag.get("has_more") or page >= total_pages:
            break
        page += 1
    return models, runs, tier, index_version


def apply_state_gate(table: dict, state: FetchState, prev: dict[str, dict]) -> bool:
    """表级 content_hash 门控：内容未变 → 沿用上次 as_of；真变 → 保留本次抓取日。"""
    cid = table["category_id"]
    old = prev.get(cid) or {}
    changed = state.note_changed(cid, table)
    if not changed:
        old_as_of = old.get("as_of") or (state.get(cid) or {}).get("as_of")
        if old_as_of:
            table["as_of"] = str(old_as_of)[:10]
        if old.get("as_of_source"):
            table["as_of_source"] = old["as_of_source"]
        table["notes"] = (table.get("notes") or "").rstrip("。") + "｜内容未变（沿用上次 as_of）"
        state.note_unchanged(cid, table)
    return changed


def index_table(key: str, cid: str, zh: str, models: list[dict], as_of: str,
                index_version: str | None, n_total: int) -> dict | None:
    scored: list[tuple[dict, float]] = []
    for m in models:
        v = as_num((m.get("evaluations") or {}).get(key))
        if v is not None:
            scored.append((m, v))
    if not scored:
        return None
    # 同 slug 只留一条：保留最高指数值（同分按 slug 字典序）
    best: dict[str, tuple[dict, float]] = {}
    for m, v in scored:
        k = slug_of(m)
        if not k:
            continue
        cur = best.get(k)
        if cur is None or (v, str(m.get("id") or "")) > (cur[1], str(cur[0].get("id") or "")):
            best[k] = (m, v)
    ordered = sorted(best.values(), key=lambda mv: (-mv[1], slug_of(mv[0])))
    rows = []
    for i, (m, v) in enumerate(ordered, 1):
        rows.append({
            "rank": i,
            "model": model_name(m),
            "organization": creator_name(m),
            "score": v,
            "extra": base_extra(m),
        })
    return {
        "category_id": cid,
        "category_name": f"Artificial Analysis·{zh}（免费档）",
        "source_name": SOURCE_NAME,
        "source_url": SOURCE_URL,
        "metric": f"{zh}（Artificial Analysis Index v{index_version or '?'}，越高越好）",
        "as_of": as_of,
        "as_of_source": "fetch_date",
        "notes": (f"Artificial Analysis Data API 免费档（tier=free，index_version={index_version or '?'}）。"
                  f"全量 {n_total} 个模型中该指数非 null {len(scored)} 个；同 slug 去重后本表 {len(rows)} 行，"
                  "按指数值降序、同分按 slug 字典序编位次（非源方名次）。"
                  f"免费档本次 {n_total} 个模型（4 页分页获取，非完整目录）；"
                  "as_of=内容变化抓取日（源方无逐榜日期，release_date 只是模型发布日，不作 as_of）。"),
        "rows": rows,
    }


def price_table(models: list[dict], as_of: str, n_total: int) -> dict:
    def price_key(m: dict):
        p = as_num((m.get("pricing") or {}).get("price_1m_output_tokens"))
        return (p is None, p if p is not None else math.inf, slug_of(m))

    priced = [m for m in models
              if any(as_num((m.get("pricing") or {}).get(k)) is not None for k in PRICE_KEYS)]
    ordered = sorted(priced, key=price_key)
    rows = []
    n_output_priced = 0
    for i, m in enumerate(ordered, 1):
        p = m.get("pricing") or {}
        out_price = as_num(p.get("price_1m_output_tokens"))
        if out_price is not None:
            n_output_priced += 1
        ex = base_extra(m)
        for k in PRICE_KEYS:
            ex[k] = as_num(p.get(k))
        rows.append({
            "rank": i,
            "model": model_name(m),
            "organization": creator_name(m),
            "score": out_price,
            "extra": ex,
        })
    return {
        "category_id": "aa_price_catalog",
        "category_name": "Artificial Analysis 价格目录（输出价升序）",
        "source_name": SOURCE_NAME,
        "source_url": SOURCE_URL,
        "metric": "输出价 USD/1M tokens（越低越好；rank 为本脚本按输出价升序声明的排序键，非 AA 官方名次；无价为 null 排末尾）",
        "as_of": as_of,
        "as_of_source": "fetch_date",
        "notes": (f"Artificial Analysis 免费档 {n_total} 个模型中，有公开价格信息的 {len(ordered)} 个入目录"
                  f"（输出价非 null {n_output_priced} 个；其余 {n_total - len(ordered)} 个四个价格字段全 null，"
                  "无价可报、不虚构价格，故不列入）。"
                  "价格数值逐字来自 pricing 字段（USD/1M tokens），未换算、未推算；"
                  "rank=本脚本按 price_1m_output_tokens 升序（同价按 slug 字典序）声明的排序键，不是源方价格榜。"
                  "as_of=内容变化抓取日（源方无逐榜日期）。"),
        "rows": rows,
    }


def performance_table(models: list[dict], as_of: str, n_total: int) -> dict | None:
    perf: list[tuple[dict, float]] = []
    for m in models:
        pv = m.get("performance_v3") or {}
        v = as_num(pv.get("mean_output_tokens_per_second"))
        if v is not None:
            perf.append((m, v))
    if not perf:
        return None
    perf.sort(key=lambda mv: (-mv[1], slug_of(mv[0])))
    rows = []
    for i, (m, v) in enumerate(perf, 1):
        pv = m.get("performance_v3") or {}
        ex = base_extra(m)
        for k in PERF_KEYS:
            ex[k] = as_num(pv.get(k))
        rows.append({
            "rank": i,
            "model": model_name(m),
            "organization": creator_name(m),
            "score": v,
            "extra": ex,
        })
    pct = round(100 * len(perf) / n_total, 1) if n_total else 0.0
    return {
        "category_id": "aa_performance",
        "category_name": "Artificial Analysis 性能（平均输出速度 / 首字延迟）",
        "source_name": SOURCE_NAME,
        "source_url": SOURCE_URL,
        "metric": "平均输出速度 mean_output_tokens_per_second（tokens/s，越高越好；performance_v3 mean 口径）",
        "as_of": as_of,
        "as_of_source": "fetch_date",
        "notes": (f"使用 performance_v3（mean 口径：mean_output_tokens_per_second / "
                  f"mean_time_to_first_token_seconds / mean_time_to_first_answer_token_seconds）；"
                  f"单页实测 112/200 ≈ 56%，本次全量 {len(perf)}/{n_total} ≈ {pct}% 非空，"
                  "属部分覆盖、不是全量。旧 performance 为 median 口径且官方自 2026-12-10 起返回 null，"
                  "本表不使用。未覆盖模型不参与本表。as_of=内容变化抓取日（源方无逐榜日期）。"),
        "rows": rows,
    }


def load_prev(path: Path) -> dict[str, dict]:
    try:
        doc = json.loads(path.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return {}
    return {str(t.get("category_id")): t for t in doc.get("tables") or []
            if t.get("category_id")}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Artificial Analysis 免费档抓取")
    ap.add_argument("--base-url", default=BASE_URL, help="API 根地址（测试用）")
    ap.add_argument("--key-file", default="", help="主槽 key 文件（仅测试/兼容）")
    ap.add_argument("--state-file", default="", help="fetch-state 路径（默认 index/fetch-state.json）")
    ap.add_argument("--out", default="", help="输出 raw 路径（默认 raw/artificialanalysis.json）")
    ap.add_argument("--min-interval", type=float, default=1.0, help="稳定失败重探间隔（天）")
    ap.add_argument("--max-pages", type=int, default=20, help="最多翻页数（防御性上限）")
    ap.add_argument("--max-requests", type=int, default=0, help="本次请求上限（0=不限）")
    ap.add_argument("--dry-run", action="store_true", help="只抓取并打印统计，不写 raw/state")
    args = ap.parse_args(argv)

    slots = resolve_keys(args.key_file or None)
    if not slots:
        print("错误：未找到任何 Artificial Analysis key 槽位\n"
              "  · 需要 ArtificialAnalysis_API_KEY / _KEY1 / _KEY2\n"
              "  · 本机：~/.dsh/.env 或 AI-settings/secrets/secrets.env", file=sys.stderr)
        return 2
    ring = KeyRing(slots)
    budget = Budget(args.max_requests, 0)
    print("凭据槽位：" + "；".join(f"{s.slot} ← {s.source}" for s in slots) + "（key 不打印）")

    try:
        models, runs, tier, index_version = fetch_pages(args.base_url, ring, budget,
                                                        args.max_pages)
    except Exception as exc:  # noqa: BLE001
        print(f"错误：{exc}", file=sys.stderr)
        return 1
    n_total = len(models)
    n_slug_missing = sum(1 for m in models if not m.get("slug"))
    n_id_missing = sum(1 for m in models if not m.get("id"))
    print(f"免费档：{n_total} 个模型 / {len(runs)} 页 / tier={tier} / index_version={index_version}")
    print(f"去重键空值率：slug {n_slug_missing}/{n_total}，id {n_id_missing}/{n_total}")

    as_of = datetime.now(TZ).strftime("%Y-%m-%d")
    tables = []
    for key, cid, zh in INDEXES:
        t = index_table(key, cid, zh, models, as_of, index_version, n_total)
        if t:
            tables.append(t)
    tables.append(price_table(models, as_of, n_total))
    perf = performance_table(models, as_of, n_total)
    if perf:
        tables.append(perf)

    # 契约要求 9 张表：7 张指数 + 价格 + 性能；缺一张就报警（不静默）。
    if len(tables) != 9:
        print(f"警告：期望 9 张表，实际构建 {len(tables)} 张（可能某指数全 null）", file=sys.stderr)

    if args.dry_run:
        print("dry-run：未写 raw/state。")
        for t in tables:
            print(f"  {t['category_id']}: {len(t['rows'])} 行")
        return 0

    out = Path(args.out) if args.out else OUT_JSON
    state_path = Path(args.state_file) if args.state_file else STATE_FILE
    seeded = seed_state_from_raw([out], state_path, only_missing=False) if out.exists() else 0
    if seeded:
        print(f"fetch_state 基线：从 {out.name} seed {seeded} 张表 → {state_path}")
    state = FetchState(state_path, min_interval_days=args.min_interval)
    prev = load_prev(out)
    for t in tables:
        apply_state_gate(t, state, prev)

    tables, kept_ids = preserve_missing_tables(out, tables)
    state.save()
    if kept_ids:
        print(f"[DEGRADED] artificialanalysis: {len(kept_ids)} 张表沿用上次快照（degraded）")

    meta = {
        "tier": tier,
        "index_version": index_version,
        "pages": len(runs),
        "models": n_total,
        "slug_missing": n_slug_missing,
        "id_missing": n_id_missing,
        "requests_used": budget.used,
        "runs": runs,
        **ring.meta(),
    }
    doc = {
        "group": "artificialanalysis",
        "generated_at": datetime.now(TZ).isoformat(timespec="seconds"),
        "source": SOURCE_NAME,
        "transport": meta,
        "degraded": bool(kept_ids),
        "degraded_tables": kept_ids,
        "tables": tables,
        "failed_sources": [],
    }
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    n_rows = sum(len(t["rows"]) for t in tables)
    print(f"完成：{len(tables)} 张表 / {n_rows} 行 → {out}")
    print(f"key 使用：{json.dumps(meta.get('requests_by_slot'), ensure_ascii=False)}；"
          f"fallback={json.dumps(meta.get('fallback'), ensure_ascii=False)}")
    return 0 if tables else 1


if __name__ == "__main__":
    raise SystemExit(main())
