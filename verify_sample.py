# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Lead 侧独立抽样校验：用 datasets-server /rows 路径（与 teammate 使用的 parquet 路径不同）
重新拉取若干张表，与 llm-rankings/raw/*.json 中的数值逐行比对。

只校验「模型名 / rank / 分数」三项 —— 这三项错一个就说明转录有问题。

用法：uv run llm-rankings/verify_sample.py
"""

from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
DS = "https://datasets-server.huggingface.co/rows"
DATASET = "lmarena-ai/leaderboard-dataset"
MAX_ROWS = 1200  # 单 config 抓取上限（分页 100/页）；够覆盖 webdev(659)/vision(1162) 等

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
               retries: int = 4) -> list[dict]:
    q = urllib.parse.urlencode(
        {"dataset": DATASET, "config": config, "split": split,
         "offset": offset, "length": length}
    )
    url = f"{DS}?{q}"
    last = None
    for i in range(retries):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                doc = json.loads(r.read().decode("utf-8"))
            return [x["row"] for x in doc.get("rows", [])]
        except urllib.error.HTTPError as e:
            last = f"HTTP {e.code}"
            time.sleep(3 * (i + 1))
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


def main() -> int:
    cache: dict[str, list[dict]] = {}
    ok = bad = unver = 0
    for group, config, category, want in SAMPLES:
        doc = load_group(group)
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

        if config not in cache:
            # 分页（单页上限 100）：目标是凑够该 category 的前 `want` 行即停，
            # 既覆盖排在 100 行之后的 category（如 webdev-react），又避免无谓翻页触发 429。
            rows: list[dict] = []
            for off in range(0, MAX_ROWS, 100):
                page = fetch_rows(config, offset=off, length=100)
                rows += page
                got = sum(1 for r in rows if r.get("category") == category)
                if got >= want or len(page) < 100:
                    break
                time.sleep(1.5)  # 温和限速，避免 HF 429
            cache[config] = rows
        src = [r for r in cache[config] if r.get("category") == category]
        src.sort(key=lambda r: r.get("rank") or 0)
        src_top = src[:want]

        mine = sorted(tbl["rows"], key=lambda r: r["rank"])[:want]
        if not src_top:
            # 空比较绝不算通过（曾出现「源侧 0 行却报 PASS」的假通过）
            print(f"[UNVERIFIED] {group}:{config}/{category} → 源侧在已抓取的 "
                  f"{len(cache[config])} 行中找不到该 category，未做比较（不计入 PASS）")
            unver += 1
            continue
        if len(src_top) < want:
            print(f"[WARN] {config}/{category}: 源数据仅 {len(src_top)} 行（期望 {want}）")

        if not mine or len(mine) != len(src_top):
            bad += 1
            print(f"[FAIL] {group}:{config}/{category} → 行数不匹配：我方 {len(mine)} vs 源 {len(src_top)}")
            continue
        mism = []
        for a, b in zip(mine, src_top):
            if norm(a.get("model")) != norm(b.get("model_name")) or \
               int(a.get("rank")) != int(b.get("rank")) or \
               abs(float(a.get("score")) - float(b.get("rating") if b.get("rating") is not None else b.get("score"))) > 1e-6:
                mism.append((a, b))
        label = f"{group}:{config}/{category} ({len(mine)} rows)"
        if mism:
            bad += 1
            print(f"[FAIL] {label} → {len(mism)} 处不一致，示例：")
            a, b = mism[0]
            print(f"        我方={a.get('rank')}/{a.get('model')}/{a.get('score')}  "
                  f"源={b.get('rank')}/{b.get('model_name')}/{b.get('rating') or b.get('score')}")
        else:
            ok += 1
            top = mine[0]
            print(f"[PASS] {label} → 全部一致；榜首={top.get('model')} ({top.get('score')})")

    print(f"\n抽样校验结果：PASS={ok}  FAIL={bad}  UNVERIFIED={unver}  "
          f"SKIP={len(SAMPLES) - ok - bad - unver}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
