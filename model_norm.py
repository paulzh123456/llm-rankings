# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""模型名归一化 —— **唯一真源**（`build_ui_data.py` 与 `build_report.py` 共用）。

为什么单独成文件：同一把钥匙曾有两个副本，漂移过一次（配对标签那次同类问题）。
`ui/index.html` 的 `normModel()` 是它的 JS 镜像，改这里必须同步那边（构建期断言
`assert_norm_model_safe()` 会锁住关键样例，JS 侧靠 QA 的页面数字对账）。

归一化做四件事（顺序即语义，见 `norm_model`）：
1. 去 owner 前缀（`Qwen/`、`deepseek-ai/`）→ 取 `/` 后最后一段；
2. 剥端点变体 `:free` / `:batch`（OpenRouter 把端点当独立 slug）；
3. 剥推理档括号 `(High)` / `(Max)` / `(Low)` / `(14B Instruct)`；
4. 剥**日期快照后缀** `-1017` / `-0528` / `-20240620` / `-08-2024`（`strip_date_suffix`）；
   版本号本体（`v4.1`、`4.5`、`1.5`）与非法日期形态（`-2501`，MM=25）**不动**。
5. 去掉其余非字母数字。

即：`deepseek/deepseek-v4.1-flash-1017` → `deepseekv41flash`；
    `Claude-3.5-Sonnet-20240620` → `claude35sonnet`；
    但 `Codestral-2501` → `codestral2501`（2501 不是合法 MMDD，保留版本信息）。
"""

from __future__ import annotations

import re

_DATE_YYYYMMDD = re.compile(r"[-_ ]((?:19|20)\d{6})$")
_DATE_YYYY_MM_DD = re.compile(r"[-_ ]((?:19|20)\d{2})[-_](\d{2})[-_](\d{2})$")
_DATE_MM_DD_YYYY = re.compile(r"[-_ ](\d{2})[-_](\d{2})[-_]((?:19|20)\d{2})$")
_DATE_MM_DD = re.compile(r"[-_ ](\d{2})[-_](\d{2})$")
_DATE_MM_YYYY = re.compile(r"[-_ ](\d{2})[-_](\d{4})$")
_DATE_YYYY_MM = re.compile(r"[-_ ](\d{4})[-_](\d{2})$")
_DATE_MMDD = re.compile(r"[-_ ](\d{4})$")

# base 至少这么长才允许剥：`o3-2025-04-16` 的 base 只有 2 字符（`o3`），但要保留
MIN_BASE_LEN = 2

# 实验/预览线：日期就是模型身份，不能当「快照后缀」剥掉，否则会把
# `Gemini-Exp-1114` / `-1121` / `-1206` 三个不同实验模型合成一个假模型。
# 判据：剥完后的 base 以 `exp` / `preview` 结尾（`gemini-2.5-flash-preview-09-2025`、
# `ERNIE-5.0-Preview-1220`）。正式发布线的日期是快照（`claude-opus-4-20250514` → 基础款）。
NO_STRIP_BASE_RX = re.compile(r"(?:^|[-_ ])(?:exp|preview)$")


def strip_date_suffix(s: str) -> str:
    """剥掉尾部的日期/版本快照后缀；只认能解析成真实日期的形态。

    `exp` / `preview` 线不剥（见 `NO_STRIP_BASE_RX`）——那些日期是模型身份本身。
    """
    for _ in range(2):                      # 极少数可能连续两层
        for rx, guard in ((_DATE_YYYYMMDD, None),
                          (_DATE_YYYY_MM_DD,
                           lambda m: 1 <= int(m.group(2)) <= 12 and 1 <= int(m.group(3)) <= 31),
                          (_DATE_MM_DD_YYYY,
                           lambda m: 1 <= int(m.group(1)) <= 12 and 1 <= int(m.group(2)) <= 31),
                          (_DATE_MM_YYYY, lambda m: 1 <= int(m.group(1)) <= 12),
                          (_DATE_YYYY_MM, lambda m: 1 <= int(m.group(2)) <= 12),
                          (_DATE_MM_DD,
                           lambda m: 1 <= int(m.group(1)) <= 12 and 1 <= int(m.group(2)) <= 31),
                          (_DATE_MMDD, lambda m: 1 <= int(m.group(1)[:2]) <= 12
                           and 1 <= int(m.group(1)[2:]) <= 31)):
            m = rx.search(s)
            if not (m and m.start() >= MIN_BASE_LEN):
                continue
            if guard is not None and not guard(m):
                continue
            base = s[:m.start()]
            if NO_STRIP_BASE_RX.search(base):
                return s
            return strip_date_suffix(base)
    return s


def norm_model(name) -> str:
    """模型名 → 跨源匹配/聚合用的 key（见模块 docstring 的四步）。"""
    s = str(name or "").strip().lower()
    if "/" in s:
        s = s.rsplit("/", 1)[-1]
    s = re.sub(r":.*$", "", s)              # 端点变体 :free / :batch
    s = re.sub(r"\(.*?\)", "", s)           # 推理档 (High) / (Max)
    s = s.strip()                           # 括号剥掉后会留尾空格，先清掉再判日期
    s = strip_date_suffix(s)                # 日期快照 -1017 / -20240620
    return re.sub(r"[^a-z0-9]+", "", s)


__all__ = ["MIN_BASE_LEN", "norm_model", "strip_date_suffix"]
