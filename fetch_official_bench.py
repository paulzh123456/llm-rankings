# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""拉取 HF 官方基准（benchmark:official）的全部排行榜，每榜取 Top30。

来源：GET https://huggingface.co/api/datasets/<id>/leaderboard
（HF 从各模型仓库的 .eval_results/*.yaml 自动聚合；自报数据，未审计 —— notes 里必须注明）

输出：llm-rankings/raw/official-bench.json（与主报告同 schema，group=official-bench）
"""

from __future__ import annotations

import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:                  # 允许 `uv run fetch_official_bench.py` 时 import source_kit
    sys.path.insert(0, str(HERE))
from source_kit import (
    FetchState,
    preserve_missing_tables,
    seed_state_from_raw,
)

API = "https://huggingface.co/api"
TOP_N = 0          # 0 = 不限（抓全量）；`--top N` 可限制。展示层仍只切 Top30
TZ = timezone(timedelta(hours=8))
STATE_FILE = HERE / "index" / "fetch-state.json"
OUT_JSON = HERE / "raw" / "official-bench.json"

# 能力域映射（id 小写包含 → 中文能力名）
FIELDS = [
    (("aime", "hmmt", "gsm8k"), "数学"),
    (("gpqa", "mmlu-pro", "hle", "physical-engineerings"), "科学与知识"),
    (("swe-bench", "swe_bench", "deep-swe", "cwe-bench", "apex"), "代码与软件工程"),
    (("terminal-bench", "toolathlon", "skillsbench"), "终端与技能 Agent"),
    (("olmocr", "mdpbench", "parsebench", "extractbench", "ifstruct", "omnidocbench"), "文档与 OCR"),
    (("mmmu", "screenspot", "video-mme", "omnicompass", "mmi", "wbench"), "视觉与视频"),
    (("asr",), "语音识别"),
    (("lexam", "redlinebench"), "法律"),
    (("bright", "arguana"), "检索（推理型）"),
    (("typed-decisions", "decision-index", "safeagents", "evasionbench"), "决策与安全"),
    (("nanofold",), "蛋白质折叠"),
    (("locomotion",), "机器人"),
    (("agents-last-exam", "wildclaw", "claw-eval", "researchclaw", "chi-bench",
      "yc-bench", "long-horizon", "vlabench"), "长程 Agent"),
]


def field_of(ds_id: str) -> str:
    low = ds_id.lower()
    for keys, name in FIELDS:
        if any(k in low for k in keys):
            return name
    return "综合/其他"


def get(url: str, retries: int = 4) -> dict | list:
    last = None
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "llm-rankings/1.0"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            last = f"HTTP {e.code}"
            if e.code == 404:
                raise
            time.sleep(2 * (i + 1))
        except Exception as e:  # noqa: BLE001
            last = str(e)
            time.sleep(2 * (i + 1))
    raise RuntimeError(f"{url} → {last}")


def load_prev_tables(path: Path) -> dict[str, dict]:
    try:
        doc = json.loads(path.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return {}
    return {str(t.get("category_id")): t for t in doc.get("tables") or []
            if t.get("category_id")}


def apply_state_gate(table: dict, state: FetchState, prev: dict[str, dict]) -> bool:
    """表级 content_hash 门控：内容未变 → 沿用上次 as_of；真变 → 保留本次 as_of。

    这是 R13 的硬性要求：`lastModified` 只表示数据集仓库动过，不能直接当表内容变化。
    返回 True 表示该表内容确实变了（或首次见到）。
    """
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


def main(argv: list[str] | None = None) -> int:
    global TOP_N
    import argparse
    ap = argparse.ArgumentParser(description="HF 官方基准抓取")
    ap.add_argument("--top", type=int, default=0, help="每榜最多保留行数；0=不限（默认全量）")
    ap.add_argument("--state-file", default="", help="fetch-state 路径（默认 index/fetch-state.json）")
    ap.add_argument("--out", default="", help="输出 raw 路径（默认 raw/official-bench.json）")
    ap.add_argument("--min-interval", type=float, default=1.0,
                    help="稳定失败重探间隔（天，默认 1）")
    args = ap.parse_args(argv)
    TOP_N = max(0, args.top)
    state_path = Path(args.state_file) if args.state_file else STATE_FILE
    out = Path(args.out) if args.out else OUT_JSON

    # 硬性前置（R13）：先用现有 raw 建 content_hash 基线，首跑才不会把全部表判「新数据」。
    seeded = seed_state_from_raw([out], state_path, only_missing=False) if out.exists() else 0
    if seeded:
        print(f"fetch_state 基线：从 {out.name} seed {seeded} 张表 → {state_path}")
    state = FetchState(state_path, min_interval_days=args.min_interval)
    prev_tables = load_prev_tables(out)

    # 1) 官方基准清单
    ds_list = get(f"{API}/datasets?filter=benchmark:official&limit=100&full=false")
    ids = sorted(d["id"] for d in ds_list)
    # as_of 三级取值（ARCH-R14 D4）：上游内容时间戳优先（HF 列表接口自带 lastModified，零额外请求），
    # 无则回退抓取日。lastModified 是数据集仓库最近改动，不严格等于 eval_results 变化（notes 标注）。
    lastmod = {}
    for d in ds_list:
        lm = str(d.get("lastModified") or d.get("last_modified") or "")[:10]
        if len(lm) == 10:
            lastmod[d["id"]] = lm
    print(f"官方基准 {len(ids)} 个，开始拉取排行榜（每榜 {TOP_N or '全部'}）...")

    tables, failed = [], []
    for n, ds_id in enumerate(ids, 1):
        slug = ds_id.replace("/", "-").lower()
        slug = re.sub(r"[^a-z0-9-]", "-", slug)
        try:
            lb = get(f"{API}/datasets/{urllib.parse.quote(ds_id, safe='/')}/leaderboard")
        except Exception as e:  # noqa: BLE001
            failed.append({"name": ds_id, "url": f"{API}/datasets/{ds_id}/leaderboard",
                           "reason": str(e)})
            print(f"  [{n:>2}/{len(ids)}] {ds_id}: 失败 → {e}")
            continue
        if not isinstance(lb, list) or not lb:
            failed.append({"name": ds_id,
                           "url": f"{API}/datasets/{ds_id}/leaderboard",
                           "reason": "排行榜为空（尚无 .eval_results 条目）"})
            print(f"  [{n:>2}/{len(ids)}] {ds_id}: 空")
            continue

        # 去重：同一 modelId 可能有多条 eval 文件 —— 每模型取最好名次
        best: dict[str, dict] = {}
        for e in lb:
            mid = e.get("modelId")
            if not mid:
                continue
            if mid not in best or (e.get("rank") or 9e9) < (best[mid].get("rank") or 9e9):
                best[mid] = e
        entries = sorted(best.values(), key=lambda e: e.get("rank") or 9e9)
        entries = entries[:TOP_N] if TOP_N else entries

        # 方向：lower_is_better 任一条目为 True 即整榜按低优（如同一个基准一致）
        lower = any(e.get("lower_is_better") for e in entries)
        entries.sort(key=lambda e: e.get("value") if e.get("value") is not None else 9e9,
                     reverse=not lower)

        rows = []
        for i, e in enumerate(entries, 1):
            rows.append({
                "rank": i,
                "model": e.get("modelId"),
                "organization": (e.get("author") or {}).get("fullname")
                                or (e.get("author") or {}).get("name"),
                "score": e.get("value"),
                "extra": {
                    "source_rank": e.get("rank"),
                    "verified": e.get("verified"),
                    "external_source": bool((e.get("source") or {}).get("isExternal")),
                    "params": e.get("num_parameters"),
                    "eval_file": e.get("filename"),
                    "eval_notes": (e.get("notes") or "")[:160] or None,
                },
            })
        n_total = len(best)
        tbl = {
            "category_id": f"official_{slug[:60]}",
            "category_name": f"{field_of(ds_id)}·{ds_id}",
            "source_name": "HF 官方基准排行榜（eval_results 自动聚合）",
            "source_url": f"https://huggingface.co/datasets/{ds_id}",
            "metric": ("分数（越低越好）" if lower else "分数（越高越好）"),
            "as_of": lastmod.get(ds_id) or datetime.now(TZ).strftime("%Y-%m-%d"),
            "as_of_source": ("upstream_lastModified" if ds_id in lastmod else "fetch_date"),
            "notes": (f"榜上共 {len(lb)} 条提交 / {n_total} 个模型（同模型多份评估取最好名次后重编 1..N，"
                      f"原始名次见 extra.source_rank）；数据来自模型仓库自报 .eval_results，"
                      f"由 HF 自动聚合、未经审计；条目含 extra.verified 与评估协议摘录。"),
            "rows": rows,
        }
        apply_state_gate(tbl, state, prev_tables)
        tables.append(tbl)
        top = rows[0]
        print(f"  [{n:>2}/{len(ids)}] {ds_id}: {len(rows)} 行（全榜 {n_total} 模型），"
              f"榜首={top['model']} ({top['score']})")
        time.sleep(0.6)

    tables, kept_ids = preserve_missing_tables(out, tables)
    state.save()
    if kept_ids:
        print(f"[DEGRADED] official-bench: {len(kept_ids)} 张表沿用上次快照（degraded；"
              f"本次未返回：{', '.join(kept_ids[:5])}{' …' if len(kept_ids) > 5 else ''}）")
    doc = {
        "group": "official-bench",
        "generated_at": datetime.now(TZ).isoformat(timespec="seconds"),
        "degraded": bool(kept_ids),
        "degraded_tables": kept_ids,
        "tables": tables,
        "failed_sources": failed,
    }
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\n完成：{len(tables)} 张表 / {sum(len(t['rows']) for t in tables)} 行，"
          f"失败 {len(failed)} 个 → {out}")
    return 0 if tables else 1


if __name__ == "__main__":
    raise SystemExit(main())
