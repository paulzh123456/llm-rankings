# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""模型名身份归一化 —— **唯一真源**（`build_ui_data.py` / `build_report.py` / `build_index.py` 共用）。

身份模型（五段式，只有五段全同才合并，2026-11-14 R25 重构）：

| 段 | 规则 |
|---|---|
| base | 去 org 前缀与已知厂商前缀；大小写/连字符/空格视为同义 |
| date | 6/8 位发布日保留并归一（`20261017` 与 `1017` 同为 `d=1017`）；不同日期不合并 |
| params | `550B A55B` / `550B-A55B` / `A55B` 统一提取；不同参数量/上下文不合并 |
| variant | `(High)`=` High`；`Thinking`、`Non-reasoning`、`Base`、`Codex Harness` 等统一；不同档位不合并 |
| packaging | `:free`/`:batch`、`BF16`/`FP8`/`NVFP4` 视为打包差异，合并 |

`norm_model("NVIDIA-Nemotron-3-Ultra-550B-A55B(NVFP4)")`
→ `nemotron3ultra|p=550b_a55b`；
`norm_model("Nemotron 3 Ultra (550B A55B)")` 同 key；
`norm_model("Nemotron 3 Ultra 550B A55B (Reasoning)")` 多 `|v=reasoning`，不合并。

兼容函数 `has_date_suffix` / `strip_date_suffix` / `register_date_bases` 保留给旧调用与 UI
基线；新身份计算不再依赖「base 是否存在」的剥日期逻辑。
"""

from __future__ import annotations

import re

# 旧版日期工具（兼容 build_ui_data / UI norm_bases；新 norm_model 不依赖 strip）
_DATE_YYYYMMDD = re.compile(r"[-_ ]((?:19|20)\d{6})$")
_DATE_YYYY_MM_DD = re.compile(r"[-_ ]((?:19|20)\d{2})[-_](\d{2})[-_](\d{2})$")
_DATE_MM_DD_YYYY = re.compile(r"[-_ ](\d{2})[-_](\d{2})[-_]((?:19|20)\d{2})$")
_DATE_MM_DD = re.compile(r"[-_ ](\d{2})[-_](\d{2})$")
_DATE_MM_YYYY = re.compile(r"[-_ ](\d{2})[-_](\d{4})$")
_DATE_YYYY_MM = re.compile(r"[-_ ](\d{4})[-_](\d{2})$")
_DATE_MMDD = re.compile(r"[-_ ](\d{4})$")
MIN_BASE_LEN = 2
NO_STRIP_BASE_RX = re.compile(r"(?:^|[-_ ])(?:exp|preview)$")

# ── 五段式身份词典 ──────────────────────────────────────────────────────────
_VENDOR_PREFIX_RX = re.compile(r"^(?:nvidia|redhatai)[-_ ]+", re.IGNORECASE)
_PACKAGING_TOKENS = frozenset({
    "bf16", "fp8", "fp16", "fp32", "fp4", "nvfp4", "int8", "int4",
    "awq", "gptq", "gguf", "w4a16", "free", "batch",
})
_VARIANT_WORDS = {
    "high": "high",
    "xhigh": "xhigh",
    "max": "max",
    "low": "low",
    "medium": "medium",
    "thinking": "thinking",
    "reasoning": "reasoning",
    "nonreasoning": "nonreasoning",
    "nonthinking": "nonthinking",
    "base": "base",
    "codexharness": "codexharness",
    "search": "search",
    "instant": "instant",
    "detail": "detail",
    "default": "default",
    "fallback": "fallback",
}
# 括号内、不含 variant 关键词时可补充到 base 的词；其余（如 OpenAI）忽略。
_PAREN_BASE_WORDS = frozenset({"instruct", "chat", "vision", "vl", "coder", "it"})
_TOKEN_SPLIT_RX = re.compile(r"[^a-z0-9.]+")
_PARAM_RX = re.compile(
    r"^(?:\d+(?:\.\d+)?[bmk]|a\d+(?:\.\d+)?b|\d+x\d+b)$", re.IGNORECASE)
_DATE_TOKEN_RX = re.compile(r"^\d{4,8}$")
_MONTH_NAME = {
    "jan": 1, "january": 1, "feb": 2, "february": 2, "mar": 3, "march": 3,
    "apr": 4, "april": 4, "may": 5, "jun": 6, "june": 6, "jul": 7, "july": 7,
    "aug": 8, "august": 8, "sep": 9, "sept": 9, "september": 9, "oct": 10,
    "october": 10, "nov": 11, "november": 11, "dec": 12, "december": 12,
}
_MONTH_RX = re.compile(
    r"(?i)\b(jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|"
    r"jul(?:y)?|aug(?:ust)?|sep(?:t|tember)?|oct(?:ober)?|nov(?:ember)?|"
    r"dec(?:ember)?)\s*['’]?\s*(\d{2})\b")
_MONTH_HINTS: dict[tuple[str, str], str] = {}
_DATE_HINTS: dict[tuple[str, str], str] = {}
_IGNORE_TOKENS = frozenset({"default", "fallback"})


def is_date_suffix_4(tok: str) -> bool:
    """裸 4 位是否可作日期：MMDD 或 YYMM（兼容旧调用）。"""
    if len(tok) != 4 or not tok.isdigit():
        return False
    mm, dd = int(tok[:2]), int(tok[2:])
    if 1 <= mm <= 12 and 1 <= dd <= 31:
        return True
    yy, mm2 = int(tok[:2]), int(tok[2:])
    return 20 <= yy <= 30 and 1 <= mm2 <= 12


def has_date_suffix(s: str) -> bool:
    """名字尾部是否有可识别日期后缀（旧兼容函数）。"""
    for rx in (_DATE_YYYYMMDD, _DATE_YYYY_MM_DD, _DATE_MM_DD_YYYY,
               _DATE_MM_YYYY, _DATE_YYYY_MM, _DATE_MM_DD):
        if rx.search(s):
            return True
    m = _DATE_MMDD.search(s)
    return bool(m and is_date_suffix_4(m.group(1)))


_KNOWN_BASES: frozenset[str] = frozenset()
_DISPLAY_HINTS: dict[str, str] = {}


def register_date_bases(names) -> None:
    """兼容旧调用：登记无日期 base（UI `norm_bases` 仍使用）。

    同时建立「月份别名 → 完整日期」提示：同一 base 下若只有一个完整日期落在
    该年月，`June '24` 就能和 `20240620` 归到同一身份。
    """
    global _KNOWN_BASES, _MONTH_HINTS, _DATE_HINTS
    names = list(names)
    bases = set()
    for raw in names:
        s = str(raw or "").strip().lower()
        if not s:
            continue
        s = re.sub(r"^[^()]+/", "", s)
        s = re.sub(r":.*$", "", s)
        s = re.sub(r"\(.*?\)", "", s).strip()
        if not s or has_date_suffix(s):
            continue
        bases.add(re.sub(r"[^a-z0-9]+", "", s))
    _KNOWN_BASES = frozenset(b for b in bases if b)

    # 先清空月份提示，再以当前全量名字建立精确映射。
    old_hints = _MONTH_HINTS
    old_date_hints = _DATE_HINTS
    _MONTH_HINTS = {}
    try:
        exact: dict[str, set[str]] = {}
        month_alias: dict[tuple[str, str], str] = {}
        for raw in names:
            p = norm_parts(raw)
            if not p["base"] or not p["date"]:
                continue
            if _MONTH_RX.search(str(raw)):
                month_alias[(p["base"], p["date"])] = p["date"][2:4] if len(p["date"]) == 4 else ""
            if len(p["date"]) == 4 and p.get("date_full") and len(p["date_full"]) == 8 \
                    and p["date_full"][4:8] == p["date"]:
                exact.setdefault(p["base"], set()).add(p["date_full"])
        hints = {}
        for (base, yymm), month in month_alias.items():
            if not month:
                continue
            cand = sorted(d for d in exact.get(base, ()) if d[4:6] == month)
            if len(cand) == 1:
                hints[(base, yymm)] = cand[0]
        # 合并旧提示：display_name 预处理可能先跑过一次、传入的是显示名而非原始名。
        _MONTH_HINTS = {**old_hints, **hints}
        # 日期完整度提示：同一 base+短日期优先用 8 位，其次 6 位，最后 4 位。
        date_hints: dict[tuple[str, str], str] = dict(old_date_hints)
        for raw in names:
            p = norm_parts(raw)
            if p["base"] and p["date"] and p["date_full"]:
                key = (p["base"], p["date"])
                cur = date_hints.get(key)
                rank = lambda x: (len(x), x)
                if cur is None or rank(p["date_full"]) > rank(cur):
                    date_hints[key] = p["date_full"]
        _DATE_HINTS = date_hints
        # 为每个身份选一个稳定的展示基名（优先大小写更完整、长度更长的写法），
        # 避免 `Aya Expanse` / `aya expanse` 同一身份出现两个显示名。
        def _rank(d: str):
            return (sum(1 for c in d if c.isupper()), len(d), d.lower(), d)
        for raw in names:
            p = norm_parts(raw)
            if not p["base"]:
                continue
            d = _display_base(raw)
            if not d:
                continue
            old = _DISPLAY_HINTS.get(p["base"])
            if old is None or _rank(d) > _rank(old):
                _DISPLAY_HINTS[p["base"]] = d
    finally:
        pass


def known_base_count() -> int:
    return len(_KNOWN_BASES)


def known_base_list() -> list[str]:
    return sorted(_KNOWN_BASES)


def month_hints() -> dict[str, str]:
    """月份别名提示（`base|YYMM` → `YYYYMMDD|YYYYMM`），供 JS 镜像与展示名对齐。"""
    return {f"{b}|{d}": full for (b, d), full in sorted(_MONTH_HINTS.items())}


def date_hints() -> dict[str, str]:
    """日期完整度提示（`base|短日期` → 最长原始日期），供 JS 镜像与展示名对齐。"""
    return {f"{b}|{d}": full for (b, d), full in sorted(_DATE_HINTS.items())}


def strip_date_suffix(s: str) -> str:
    """旧兼容：剥尾部日期/快照后缀（UI 的 norm_bases 用；新身份不再调用）。"""
    for _ in range(2):
        for rx, guard in ((_DATE_YYYYMMDD, None),
                          (_DATE_YYYY_MM_DD,
                           lambda m: 1 <= int(m.group(2)) <= 12 and 1 <= int(m.group(3)) <= 31),
                          (_DATE_MM_DD_YYYY,
                           lambda m: 1 <= int(m.group(1)) <= 12 and 1 <= int(m.group(2)) <= 31),
                          (_DATE_MM_YYYY, lambda m: 1 <= int(m.group(1)) <= 12),
                          (_DATE_YYYY_MM, lambda m: 1 <= int(m.group(2)) <= 12),
                          (_DATE_MM_DD,
                           lambda m: 1 <= int(m.group(1)) <= 12 and 1 <= int(m.group(2)) <= 31),
                          (_DATE_MMDD, lambda m: is_date_suffix_4(m.group(1)))):
            m = rx.search(s)
            if not (m and m.start() >= MIN_BASE_LEN):
                continue
            if guard is not None and not guard(m):
                continue
            base = s[:m.start()]
            if NO_STRIP_BASE_RX.search(base):
                return s
            base_key = re.sub(r"[^a-z0-9]+", "", base.lower())
            if rx is _DATE_MMDD and base_key not in _KNOWN_BASES:
                return s
            return strip_date_suffix(base)
    return s


# ── 五段式解析 ──────────────────────────────────────────────────────────────

def _prep_date_separators(s: str) -> str:
    """把日期写法统一成连续数字 token（在分词前）。"""
    s = re.sub(r"(?<!\d)((?:19|20)\d{2})[-_/](\d{2})[-_/](\d{2})(?!\d)",
               lambda m: m.group(1) + m.group(2) + m.group(3), s)
    s = re.sub(r"(?<!\d)(\d{2})[-_/](\d{2})[-_/]((?:19|20)\d{2})(?!\d)",
               lambda m: m.group(3) + m.group(1) + m.group(2), s)
    s = re.sub(r"(?<!\d)((?:19|20)\d{2})[-_/](\d{2})(?!\d)",
               lambda m: m.group(1) + m.group(2), s)
    s = re.sub(r"(?<!\d)(\d{2})[-_/]((?:19|20)\d{2})(?!\d)",
               lambda m: m.group(2) + m.group(1), s)
    # MM-DD（如 `06-17`）也统一成 MMDD，避免被当成普通文本
    s = re.sub(r"(?<!\d)(\d{2})[-_/](\d{2})(?!\d)",
               lambda m: m.group(1) + m.group(2)
               if 1 <= int(m.group(1)) <= 12 and 1 <= int(m.group(2)) <= 31 else m.group(0), s)
    return s


def _tokens(s: str) -> list[str]:
    s = s.lower()
    # 先合成多词档位，避免 hyphen 分词拆开
    s = re.sub(r"non[-_ ]reasoning", "nonreasoning", s)
    s = re.sub(r"non[-_ ]thinking", "nonthinking", s)
    s = re.sub(r"codex[-_ ]harness", "codexharness", s)
    return [t for t in _TOKEN_SPLIT_RX.split(s) if t]


def _date_key(tok: str) -> str | None:
    """4/6/8 位日期 token → 统一短表示（末 4 位；20261017 与 1017 都是 1017）。"""
    if not _DATE_TOKEN_RX.match(tok):
        return None
    if len(tok) == 8:
        if not (tok[:2] in ("19", "20") and 1 <= int(tok[4:6]) <= 12
                and 1 <= int(tok[6:8]) <= 31):
            return None
        return tok[4:8]
    if len(tok) == 6:
        # YYMMDD 或 YYYYMM
        if tok[:2].isdigit() and 20 <= int(tok[:2]) <= 30 \
                and 1 <= int(tok[2:4]) <= 12 and 1 <= int(tok[4:6]) <= 31:
            return tok[2:6]
        if (tok[:4] in ("19", "20") or (1900 <= int(tok[:4]) <= 2099)) \
                and 1 <= int(tok[4:6]) <= 12:
            return tok[2:6]          # YYMM
        return None
    if len(tok) == 4:
        return tok if is_date_suffix_4(tok) else None
    return None


def _date_full(tok: str) -> str | None:
    """日期 token → 展示用完整数字（8 位优先；6 位分 YYYYMM / YYMMDD）。"""
    if len(tok) == 8:
        return tok
    if len(tok) == 6:
        if 1900 <= int(tok[:4]) <= 2099 and 1 <= int(tok[4:6]) <= 12:
            return tok                      # YYYYMM
        if 20 <= int(tok[:2]) <= 30:
            return "20" + tok              # YYMMDD
        return tok
    return tok


def _scan_tokens(text: str, *, from_paren: bool = False) -> dict:
    out = {"date": [], "date_full": [], "params": [], "variant": [], "base": []}
    # 月份别名（June '24 / May' 25）→ YYMM 日期键；不再被当成普通文本吞掉。
    mm = _MONTH_RX.search(text)
    if mm:
        mon = _MONTH_NAME.get(mm.group(1).lower())
        if mon:
            out["date"].append(mm.group(2) + f"{mon:02d}")
            out["date_full"].append("20" + mm.group(2) + f"{mon:02d}")
            text = text[:mm.start()] + " " + text[mm.end():]
    unknown = []
    for tok in _tokens(text):
        dk = _date_key(tok)
        if dk:
            out["date"].append(dk)
            out["date_full"].append(_date_full(tok) or dk)
            continue
        if _PARAM_RX.match(tok):
            out["params"].append(tok)
            continue
        if tok in _PACKAGING_TOKENS or tok in _IGNORE_TOKENS:
            continue
        if tok in _VARIANT_WORDS:
            out["variant"].append(_VARIANT_WORDS[tok])
            continue
        unknown.append(tok)
    if from_paren:
        # 括号内有 variant 关键词时，剩余词也归入 variant（如 High Fidelity）；
        # 否则只保留少量可补充 base 的词（如 Instruct），忽略 OpenAI 等供应商注记。
        if out["variant"]:
            out["variant"] = ["".join(out["variant"] + unknown)]
        else:
            out["base"].extend(t for t in unknown if t in _PAREN_BASE_WORDS)
    else:
        out["base"].extend(unknown)
    return out


def _merge(dst: dict, src: dict) -> None:
    for k in ("date", "date_full", "params", "variant", "base"):
        dst[k].extend(src[k])


def norm_parts(name) -> dict:
    """返回五段解析结果；供审计/JS 镜像对齐使用。"""
    s = str(name or "").strip().lower()
    if not s:
        return {"base": "", "date": None, "params": [], "variant": None}
    s = re.sub(r":.*$", "", s)                 # API endpoint :free/:batch
    # 只剥「owner/」前缀；括号内的 w/o、w/ 不是路径分隔符。
    s = re.sub(r"^[^()]+/", "", s)
    s = _VENDOR_PREFIX_RX.sub("", s)
    s = _prep_date_separators(s)

    fields = {"date": [], "date_full": [], "params": [], "variant": [], "base": []}
    # 主文本先解析（保留 base 词序），再补括号/方括号中的 base 词。
    s_clean = re.sub(r"\([^()]*\)", " ", s)
    s_clean = re.sub(r"\[[^\]]*\]", " ", s_clean)
    _merge(fields, _scan_tokens(s_clean, from_paren=False))
    # 括号内容：可含 variant/params/date；方括号（[dev]/[pro]）是模型子型号，按 base 处理。
    for inner in re.findall(r"\(([^()]*)\)", s):
        _merge(fields, _scan_tokens(inner, from_paren=True))
    for inner in re.findall(r"\[([^\]]*)\]", s):
        _merge(fields, _scan_tokens(inner, from_paren=False))

    base = "".join(t for t in fields["base"] if t)
    base = re.sub(r"^nvidia$", "", base)      # 已去前缀后的残余厂商词
    base = re.sub(r"[^a-z0-9]+", "", base)
    if not base:
        # 极端情况：名字只剩打包词（如 `openrouter/free`）不能变成空身份。
        base = re.sub(r"[^a-z0-9]+", "", s)
    dates = sorted(set(fields["date"]))
    date = dates[0] if dates else None
    date_full = None
    if date:
        for d, full in zip(fields["date"], fields["date_full"]):
            if d == date:
                date_full = full
                break
        hint = _MONTH_HINTS.get((base, date)) if base else None
        if hint:
            date_full = hint
            if len(hint) == 8:
                date = hint[4:8]
        date_hint = _DATE_HINTS.get((base, date)) if base else None
        if date_hint:
            date_full = date_hint
            if len(date_hint) == 8:
                date = date_hint[4:8]
    params = sorted({p.lower() for p in fields["params"]})
    # 多个档位词（如 `Reasoning (High)`）必须组合成一个 variant 身份，不能只取第一个。
    variant = "".join(sorted(set(fields["variant"]))) or None
    return {
        "base": base,
        "date": date,
        "date_full": date_full,
        "params": params,
        "variant": variant,
    }


def norm_model(name) -> str:
    """模型名 → 身份 key（五段式，只有五段全同才相同）。"""
    p = norm_parts(name)
    if not p["base"]:
        return ""
    parts = [p["base"]]
    if p["date"]:
        parts.append(f"d={p['date']}")
    if p["params"]:
        parts.append("p=" + "_".join(p["params"]))
    if p["variant"]:
        parts.append(f"v={p['variant']}")
    return "|".join(parts)


def _display_base(name: str) -> str:
    s = str(name or "").strip()
    s = re.sub(r":.*$", "", s)
    s = re.sub(r"^[^()]+/", "", s)
    s = _VENDOR_PREFIX_RX.sub("", s)
    s = _prep_date_separators(s)
    s = re.sub(r"\([^()]*\)", " ", s)
    s = re.sub(r"\[([^\]]*)\]", r" \1 ", s)
    s = re.sub(r"(?i)(?<![a-z0-9])(?:bf16|fp8|fp16|fp32|fp4|nvfp4|int8|int4|awq|gptq|gguf)"
               r"(?![a-z0-9])", " ", s)
    s = re.sub(r"(?i)(?<![a-z0-9])(?:\d+(?:\.\d+)?[bmk]|a\d+(?:\.\d+)?b|\d+x\d+b)"
               r"(?![a-z0-9])", " ", s)
    s = re.sub(r"(?i)(?<![a-z0-9])(?:high|xhigh|max|low|medium|thinking|reasoning|"
               r"non[-_ ]?reasoning|base|search|instant)(?![a-z0-9.])", " ", s)
    s = re.sub(r"(?i)(?<![a-z0-9])(?:\d{8}|\d{6})(?![a-z0-9])", " ", s)
    s = re.sub(r"(?i)(?<![a-z0-9])(\d{4})(?![a-z0-9])",
               lambda m: " " if is_date_suffix_4(m.group(1)) else m.group(0), s)
    s = re.sub(r"[\s\-_]+", " ", s).strip(" -_")
    return s


_VARIANT_DISPLAY = {
    "high": "High", "xhigh": "Xhigh", "max": "Max", "low": "Low",
    "medium": "Medium", "thinking": "Thinking", "reasoning": "Reasoning",
    "nonreasoning": "Non-reasoning", "nonthinking": "Non-thinking", "base": "Base",
    "codexharness": "Codex Harness",
    "search": "Search", "instant": "Instant", "detailhigh": "Detail High",
    "detaillow": "Detail Low", "highcodexharness": "High, Codex Harness",
    "mediumcodexharness": "Medium, Codex Harness",
    "xhighcodexharness": "Xhigh, Codex Harness",
}


def _variant_display(v: str) -> str:
    if v in _VARIANT_DISPLAY:
        return _VARIANT_DISPLAY[v]
    pieces: list[str] = []
    rem = v
    keys = sorted(_VARIANT_DISPLAY, key=len, reverse=True)
    while rem:
        key = next((k for k in keys if rem.startswith(k)), None)
        if key is None:
            pieces.append(rem.title())
            break
        pieces.append(_VARIANT_DISPLAY[key])
        rem = rem[len(key):]
    return ", ".join(pieces) if pieces else v.title()


def display_name(name) -> str:
    """显示名（身份标记保留，打包形态省略）：日期 (YYYYMMDD)、参数量、推理档。"""
    p = norm_parts(name)
    base = _DISPLAY_HINTS.get(p["base"]) or _display_base(name) or p["base"]
    # 括号中的 Instruct/Chat/Vision 等属于 base 词，_display_base 去括号时会丢，补回。
    low = base.lower().replace(" ", "")
    for word in ("instruct", "chat", "vision", "coder"):
        if word in p["base"] and word not in low:
            base = f"{base} {word.title()}"
    parts = [base]
    if p["date_full"]:
        parts.append(f"({p['date_full']})")
    if p["params"]:
        parts.append("(" + " ".join(x.upper() for x in p["params"]) + ")")
    if p["variant"]:
        parts.append("(" + _variant_display(p["variant"]) + ")")
    return " ".join(parts).strip()


__all__ = [
    "MIN_BASE_LEN", "display_name", "has_date_suffix", "is_date_suffix_4",
    "known_base_count", "known_base_list", "month_hints", "date_hints",
    "norm_model", "norm_parts",
    "register_date_bases", "strip_date_suffix",
]
