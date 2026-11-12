# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""榜单数值展示精度：三档规则，**按表判定**（唯一真源）。

三档（与 `ui/index.html` 的 `scoreFormatter` 一一对应，改一处必须同步另一处）：

1. **价格类表**  → 自适应精度（USD/1M 可低到 `0.006`，固定小数会把低价截成 `0.0`）；
2. **整表分数都落在 [-1,1]** → 3 位小数（Agent IPS 分 `0.191`、0–1 归一化分 `0.009`；
   用 1 位小数会把 30 个不同值压成 1–3 个，榜内名次再也看不出差别）；
3. **其余** → 1 位小数。

名次 / 条数 / 票数 / CI / 参数 / 相对 Δ **不走这里**，仍按整数或原语义输出；
CSV 导出保留 raw 原始精度（展示与导出分开）。

表标识：本模块同时接受 md 生成器用的 `category_id` 与 UI 数据用的 `id`，
以及 `_rows`（已在内存中加载的表）与 `rows`（raw JSON 里的表）两种行键。

用法：
    from display_fmt import score_formatter
    fmt = score_formatter(tbl)
    fmt(1538.2714)   # -> '1538.3'
"""

from __future__ import annotations

import re

PRICE_TABLE_ID = "openrouter_price_catalog"
# 与 ui/index.html 的 /价格|price|USD\/1M|单价/ 保持一致
PRICE_RX = re.compile(r"价格|price|USD/1M|单价", re.IGNORECASE)


def _is_num(v) -> bool:
    """True 仅对 int/float（排除 bool 与 str）。"""
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _table_id(tbl: dict) -> str:
    return str(tbl.get("category_id") or tbl.get("id") or "")


def _rows_of(tbl: dict) -> list[dict]:
    return tbl.get("_rows") or tbl.get("rows") or []


def is_price_table(tbl: dict) -> bool:
    """价格按「表」判定，不按数值大小判定（0.006 USD/1M 也是价格，不能被截成 0.1）。"""
    if _table_id(tbl) == PRICE_TABLE_ID:
        return True
    hay = f"{tbl.get('metric') or ''} {tbl.get('category_name') or tbl.get('name') or ''}"
    return bool(PRICE_RX.search(hay))


def table_all_below_one(tbl: dict) -> bool:
    """整表分数都落在 [-1,1]：1 位小数会把 0.1913 / 0.0092 压成 0.2 / 0.0。

    按 6 位小数比较：UI 侧分数先经 `build_ui_data.round_num(nd=6)` 落到 data.js，
    这里同样按 6 位判定，避免 `1.0000004` 这类毛刺让 md 与 UI 判定不同。
    """
    vals = [abs(r["score"]) for r in _rows_of(tbl) if _is_num(r.get("score"))]
    return bool(vals) and all(round(v, 6) <= 1 for v in vals)


def fmt_adaptive(v) -> str:
    """自适应精度（价格表用）：与 UI `fmtPrice` 同构。"""
    if v is None or v == "":
        return "—"
    if not _is_num(v):
        return str(v)
    nd = 8 if (v and abs(v) < 1e-3) else 4
    s = f"{v:.{nd}f}".rstrip("0").rstrip(".")
    return s if s else "0"


def fmt_score(v) -> str:
    """默认档：统一 1 位小数。"""
    if v is None or v == "":
        return "—"
    if _is_num(v):
        return f"{v:.1f}"
    return str(v)


def fmt_score3(v) -> str:
    """0–1 量级表：3 位小数（0 → "0"，与 UI `fmtScore3` 一致）。"""
    if v is None or v == "":
        return "—"
    if not _is_num(v):
        return str(v)
    return "0" if v == 0 else f"{v:.3f}"


def score_formatter(tbl: dict):
    """按表返回格式化函数（三档，与 UI 的 `scoreFormatter` 一一对应）。"""
    if is_price_table(tbl):
        return fmt_adaptive
    return fmt_score3 if table_all_below_one(tbl) else fmt_score


# ── 模型展示名：纯代码名补厂商（用户 2026-11-12 反馈「o1 是啥？」）─────────────
# 有些模型名本身就是一串小写代码（`o1` / `o3`），与同榜 `Qwen3.5-397B-A17B`、
# `Ling 3.0 Flash Fin` 并列时读者无法判断厂商。这里只对「全小写字母+数字」的短码
# 补 `(厂商)` 后缀，其余名字一律不动。
#
# **安全性**：后缀用 ASCII 括号，`_norm_model()` 会把 `(...)` 整段剥掉，
# 因此跨源归一化 key 不变（`o1 (OpenAI)` → `o1`），coverage / 配对结果不受影响。
CODE_NAME_RX = re.compile(r"^[a-z]{1,3}\d{1,2}(?:\.\d+)?$")

# 只登记会命中 CODE_NAME_RX 的常见厂商；未登记则不改名（宁可不改，也不瞎写）
VENDOR_LABELS = {
    "openai": "OpenAI", "anthropic": "Anthropic", "google": "Google", "meta": "Meta",
    "alibaba": "Alibaba", "deepseek": "DeepSeek", "moonshotai": "Moonshot AI",
    "zai": "Z.ai", "xai": "xAI", "mistral": "Mistral", "microsoft": "Microsoft",
    "amazon": "Amazon", "nvidia": "NVIDIA", "tencent": "Tencent", "xiaomi": "Xiaomi",
    "bytedance": "ByteDance", "baidu": "Baidu", "inclusionai": "InclusionAI",
    "minimax": "MiniMax", "cohere": "Cohere", "ai21": "AI21", "reka": "Reka",
}


def display_model_name(name, org=None) -> str:
    """展示用模型名：纯代码名（`o1`/`o3`）补 `(厂商)`，其余原样返回。

    实测全库只有 `o1`、`o3` 命中（各 7 行、org 均为 `openai`）；规则是新数据加进来
    才可能命中新品名，因此这里用规则而不是硬编码名单。
    """
    n = str(name or "").strip()
    if not n or not CODE_NAME_RX.match(n):
        return n
    v = VENDOR_LABELS.get(str(org or "").strip().lower())
    return f"{n} ({v})" if v else n


__all__ = [
    "PRICE_TABLE_ID", "is_price_table", "table_all_below_one",
    "fmt_adaptive", "fmt_score", "fmt_score3", "score_formatter",
    "display_model_name", "CODE_NAME_RX", "VENDOR_LABELS",
]
