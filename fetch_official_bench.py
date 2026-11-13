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
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
API = "https://huggingface.co/api"
TOP_N = 0          # 0 = 不限（抓全量）；`--top N` 可限制。展示层仍只切 Top30
TZ = timezone(timedelta(hours=8))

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


def main() -> int:
    global TOP_N
    import argparse
    ap = argparse.ArgumentParser(description="HF 官方基准抓取")
    ap.add_argument("--top", type=int, default=0, help="每榜最多保留行数；0=不限（默认全量）")
    args = ap.parse_args()
    TOP_N = max(0, args.top)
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
        tables.append({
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
        })
        top = rows[0]
        print(f"  [{n:>2}/{len(ids)}] {ds_id}: {len(rows)} 行（全榜 {n_total} 模型），"
              f"榜首={top['model']} ({top['score']})")
        time.sleep(0.6)

    doc = {
        "group": "official-bench",
        "generated_at": datetime.now(TZ).isoformat(timespec="seconds"),
        "tables": tables,
        "failed_sources": failed,
    }
    out = HERE / "raw" / "official-bench.json"
    out.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\n完成：{len(tables)} 张表 / {sum(len(t['rows']) for t in tables)} 行，"
          f"失败 {len(failed)} 个 → {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
