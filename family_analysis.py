# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""分析各模型家族在 163 张表中的「第一名/前三名」占比，以及榜首间的 CI 重叠情况。
只做统计描述，不改任何数据。"""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent

FAMILIES = [
    ("Gemini", r"gemini|imagen"),
    ("Claude", r"claude|fable"),          # Fable 为 Claude 系列在本数据中的命名
    ("GPT / OpenAI", r"\bgpt|openai/|dall-e"),
    ("Qwen", r"qwen"),
    ("Llama / Meta", r"llama|meta/"),
    ("DeepSeek", r"deepseek"),
    ("Mistral", r"mistral|voxtral"),
    ("Kimi / Moonshot", r"kimi|moonshot"),
    ("GLM / Zhipu", r"glm|zhipu"),
    ("其他", r"."),
]


def family_of(name: str) -> str:
    low = name.lower()
    for label, pat in FAMILIES[:-1]:
        if re.search(pat, low):
            return label
    return "其他"


def main() -> None:
    tables = []
    for p in sorted((HERE / "raw").glob("*.json")):
        doc = json.loads(p.read_text(encoding="utf-8"))
        tables += doc.get("tables") or []

    top1 = Counter()
    top3 = Counter()
    n = 0
    for t in tables:
        rows = t.get("rows") or []
        if not rows:
            continue
        n += 1
        for i, r in enumerate(rows[:3]):
            fam = family_of(str(r.get("model")))
            (top1 if i == 0 else top3)[fam] += 1

    print(f"共 {n} 张表（每张 1 个第一名、3 个前三名席位）\n")
    print(f"{'家族':<14}{'第一名':>6}{'占比':>8}{'前三名席位':>8}{'占比':>8}")
    for fam, _ in FAMILIES:
        a, b = top1.get(fam, 0), top3.get(fam, 0)
        if a or b:
            print(f"{fam:<14}{a:>6}{a/n:>8.1%}{b:>8}{b/(3*n):>8.1%}")

    # 第一名按「分组 × 家族」拆解 —— 看 Gemini 的第一名集中在哪
    print("\n第一名分布（分组 × 家族）：")
    gf = Counter()
    groups = Counter()
    for p in sorted((HERE / "raw").glob("*.json")):
        doc = json.loads(p.read_text(encoding="utf-8"))
        for t in doc.get("tables") or []:
            rows = t.get("rows") or []
            if not rows:
                continue
            g = doc.get("group") or p.stem
            groups[g] += 1
            gf[(g, family_of(str(rows[0].get("model"))))] += 1
    for g, cnt in groups.most_common():
        line = ", ".join(f"{fam} {a}" for (gg, fam), a in sorted(gf.items())
                         if gg == g and a >= 1)
        print(f"  {g:<12}（{cnt:>3} 张表）: {line}")

    # text overall 前 5 的 CI 重叠检查（真实取自 arena-text.json）
    doc = json.loads((HERE / "raw" / "arena-text.json").read_text(encoding="utf-8"))
    t = next(x for x in doc["tables"] if x["category_id"] == "arena_text_overall")
    print("\nLMArena 文本·综合 前 5 名（分数与 95% CI，来自榜单原始字段）：")
    for r in t["rows"][:5]:
        ex = r.get("extra") or {}
        ci = ex.get("score_ci")
        votes = ex.get("votes")
        print(f"  #{r['rank']:<3}{r['model']:<28}{r['score']:.1f}"
              f"  CI=[{ci[0]:.1f}, {ci[1]:.1f}]  票数={votes}")

    # CI 两两重叠统计（前 5）
    tops = t["rows"][:5]
    print("\n前 5 名两两 CI 是否重叠（重叠 ⇒ 名次差异不具统计意义）：")
    for i in range(len(tops)):
        for j in range(i + 1, len(tops)):
            a, b = tops[i], tops[j]
            lo1, hi1 = a["extra"]["score_ci"]
            lo2, hi2 = b["extra"]["score_ci"]
            overlap = not (hi1 < lo2 or hi2 < lo1)
            print(f"  #{a['rank']} {a['model'][:22]:<24} vs #{b['rank']} {b['model'][:22]:<24} → "
                  f"{'重叠（差异不显著）' if overlap else '分离（差异显著）'}")


if __name__ == "__main__":
    main()
