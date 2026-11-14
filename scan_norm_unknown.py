# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""归一新写法巡检：扫描 raw 里解析器可能不认识/未覆盖的新写法。

输出三类待人工确认项：
1. unknown_paren：括号/方括号内容含解析器词表外的 token（如 `(w/o prompt-optimized)`）；
2. unapproved_bare_alias：自动判定为「裸名可并入唯一参数变体」但未在 BARE_ALIAS_APPROVED 里的家族（新家族）；
3. suspicious_multi_key：同一家族（base+variant）出现多个 key，且其中同时有裸名与参数名（可能的 split/merge 风险）。

用法：
  uv run scan_norm_unknown.py                 # 最近 14 天 generated_at 的 raw
  uv run scan_norm_unknown.py --days 0        # 全部 raw
  uv run scan_norm_unknown.py --all           # 同 --days 0
  uv run scan_norm_unknown.py --strict        # 有发现则 exit 1（CI 用）
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

import model_norm as MN

RAW = ROOT / "raw"
TZ = timezone(timedelta(hours=8))

# 括号内常见的、已知无身份含义的注记（供应商 / 工具 / 路由标记）。
_PAREN_IGNORE = frozenset({
    "openai", "anthropic", "google", "meta", "mistral", "nvidia", "deepseek",
    "alibaba", "qwen", "diffusers", "fal", "venhancer", "default", "fallback",
    "preview", "latest", "api", "via", "based", "on", "model", "models", "pro",
    # 常见但非身份段的训练/规格注记（仍可能影响展示，仅不当作「解析器未知」）
    "tuned", "ensembled", "5s", "720p", "480p", "quality", "minimal",
    "grounding", "experimental", "dev", "flex", "klein", "open", "source",
    "version", "modelscope", "rl", "banana", "nano", "web", "lite", "fidelity", "sat",
})


def _cutoff(days: int) -> datetime | None:
    if days <= 0:
        return None
    return datetime.now(TZ) - timedelta(days=days)


def _recent(name: str, cutoff: datetime | None, doc_dates: list[datetime]) -> bool:
    if cutoff is None:
        return True
    return any(d >= cutoff for d in doc_dates)


def _paren_findings(name: str) -> list[tuple[str, list[str]]]:
    out = []
    for inner in re.findall(r"\(([^()]*)\)", name) + re.findall(r"\[([^\]]*)\]", name):
        inner = inner.strip()
        if not inner:
            continue
        if MN._MONTH_RX.search(inner):      # June '24 / May' 25：解析器已按月份别名处理
            continue
        # 与解析器同口径：括号内若有 variant 关键词，剩余未知词会被并入 variant（不是丢弃）。
        parsed = MN._scan_tokens(MN._prep_date_separators(inner), from_paren=True)
        if parsed["variant"]:
            continue
        toks = MN._tokens(MN._prep_date_separators(inner))
        unknown = []
        for tok in toks:
            if MN._PARAM_RX.match(tok):
                continue
            if tok in MN._PACKAGING_TOKENS or tok in MN._VARIANT_WORDS:
                continue
            if MN._DATE_TOKEN_RX.match(tok):
                dk = MN._date_key(tok)
                if dk is not None:
                    continue
            if tok in MN._PAREN_BASE_WORDS or tok in _PAREN_IGNORE:
                continue
            unknown.append(tok)
        if unknown:
            out.append((inner, sorted(set(unknown))))
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="归一新写法巡检")
    ap.add_argument("--days", type=int, default=14, help="只扫最近 N 天 generated_at 的 raw；0=全部")
    ap.add_argument("--all", action="store_true", help="等价 --days 0")
    ap.add_argument("--strict", action="store_true", help="有发现时 exit 1")
    args = ap.parse_args(argv)
    cutoff = None if args.all else _cutoff(args.days)

    names: set[str] = set()
    records: list[tuple[str, str]] = []
    recent_names: set[str] = set()
    files_scanned = 0
    for path in sorted(RAW.glob("*.json")):
        try:
            doc = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            print(f"跳过无法解析的 raw：{path.name}: {exc}", file=sys.stderr)
            continue
        files_scanned += 1
        generated = str(doc.get("generated_at") or "")
        try:
            doc_date = datetime.fromisoformat(generated.replace("Z", "+00:00"))
        except ValueError:
            doc_date = datetime.fromtimestamp(path.stat().st_mtime, TZ)

        for t in doc.get("tables") or []:
            cid = str(t.get("category_id") or "")
            for r in t.get("rows") or []:
                name = str(r.get("model") or "").strip()
                if not name:
                    continue
                names.add(name)
                records.append((name, cid))
                if _recent(name, cutoff, [doc_date]):
                    recent_names.add(name)

    MN.register_date_bases(names)
    decisions = MN.bare_alias_decisions(records)

    unknown: list[dict] = []
    for name in sorted(recent_names):
        for inner, toks in _paren_findings(name):
            unknown.append({"name": name, "paren": inner, "unknown": ",".join(toks)})

    unapproved = []
    for d in decisions:
        fam = d["base"] + (f"|v={d['variant']}" if d["variant"] else "")
        if d["recommendation"] == "并" and fam not in MN.BARE_ALIAS_APPROVED:
            unapproved.append({"family": fam, "bare": " / ".join(d["bare"]),
                               "config": " ".join(x.upper() for x in d["config"])})

    # 同家族（base+variant）出现多个 key，且同时有裸名/参数名 → 可能 split/merge
    fam_keys: dict[str, set[str]] = defaultdict(set)
    fam_bare: dict[str, bool] = defaultdict(bool)
    fam_param: dict[str, bool] = defaultdict(bool)
    for name in names:
        p = MN.norm_parts(name)
        if not p["base"]:
            continue
        fam = p["base"] + (f"|v={p['variant']}" if p["variant"] else "")
        fam_keys[fam].add(MN.norm_model(name))
        if p["params"]:
            fam_param[fam] = True
        else:
            fam_bare[fam] = True
    suspicious = [
        {"family": fam, "keys": len(keys), "bare": fam_bare.get(fam), "param": fam_param.get(fam)}
        for fam, keys in fam_keys.items()
        if len(keys) > 1 and fam_bare.get(fam) and fam_param.get(fam)
        and fam not in MN.BARE_ALIAS_APPROVED and fam not in MN.BARE_ALIAS_BLOCKED
    ]

    print(f"归一新写法巡检：raw_files={files_scanned} names={len(names)} "
          f"recent_names={len(recent_names)} window={'all' if cutoff is None else f'{args.days}d'}")
    print(f"unknown_paren={len(unknown)} unapproved_bare_alias={len(unapproved)} "
          f"suspicious_multi_key={len(suspicious)}")
    for x in unknown[:80]:
        print(f"[unknown_paren] {x['name']!r} | ({x['paren']}) | 未识别: {x['unknown']}")
    for x in unapproved:
        print(f"[unapproved_bare_alias] {x['family']} | bare={x['bare']} | config={x['config']}")
    for x in suspicious[:40]:
        print(f"[suspicious_multi_key] {x['family']} | keys={x['keys']} bare={x['bare']} param={x['param']}")

    out = ROOT / "archive" / "norm-unknown-scan.txt"
    out.write_text("\n".join(
        [f"files={files_scanned} names={len(names)} recent={len(recent_names)}"]
        + [f"unknown_paren\t{x['name']}\t{x['paren']}\t{x['unknown']}" for x in unknown]
        + [f"unapproved_bare_alias\t{x['family']}\t{x['bare']}\t{x['config']}" for x in unapproved]
        + [f"suspicious_multi_key\t{x['family']}\t{x['keys']}\t{x['bare']}\t{x['param']}"
           for x in suspicious]
    ) + "\n", encoding="utf-8")
    print(f"清单已写：{out}")

    if args.strict and (unknown or unapproved or suspicious):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
