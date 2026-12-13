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
# 归一化 key 形态（幂等短路用）：base 段 + 可选 |d=/|p=/|v= 段
_KEY_RX = re.compile(
    r"^[a-z0-9]+(?:\|(?:d=\d{3,8}|p=[a-z0-9_.]+|v=[a-z0-9.]+))*$", re.IGNORECASE)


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
# 裸名 → 唯一参数变体（仅 register_bare_param_aliases() 显式登记后生效）
_BARE_PARAM_ALIASES: dict[str, dict] = {}
BARE_ALIAS_BLOCKED = frozenset({
    # 人工判定「实质不同」（4 个假阳性）
    "gemini15flash",          # Gemini 1.5 Flash ≠ Gemini 1.5 Flash 8B
    "glm4",                   # GLM-4 ≠ GLM-4-9B
    "gpt35turbo",             # GPT-3.5 Turbo ≠ GPT-3.5 Turbo-16k
    "e5|v=base",              # e5-base ≠ e5-base-4k
    "ltx2",                   # (w/o prompt-optimized) 变体尚未解析，保守不并
    # S1 裁定：裸名与参数名同榜共存（两条独立条目）——证据见 docs/NORM-BARE-ALIAS-DECISIONS.md
    "hunyuanstandard",        # 40 张榜共存（Hunyuan Standard 2025-02-10 vs 256K）
    "rekaflash",              # 48 张榜共存（Reka Flash 0904 vs 21B 0226）
    "seedream40",    # 10 张榜共存（Seedream 4.0 裸名 / 2K / HighRes 三条）
    "mistralsmallinstruct",   # bigcodebench 2 张榜共存（2409 vs 24B 2501）
    "minimaxm1",              # 40K/80K 两种参数配置，裸名歧义（9 张榜共存）
    "vchitect20",             # vbench 1 张榜共存（VEnhancer vs 2B）
    "nori",                   # tabarena 1 张榜共存（default vs 30M）
    "interns2preview",        # 3 张榜共存（裸名 vs 397B）
    "infretrieverv1",         # mteb 2 张榜共存（裸名 vs 1.5B）
})
# Chief 2026-11-14 签字：仅这 10 个家族允许并入（QA `_qa_r25b_decision.json`）。
BARE_ALIAS_APPROVED = frozenset({
    "beam10",
    "codestral",
    "gemini3proimage",
    "mistral35|v=medium",
    "mistralsmall4",
    "museglimmer",
    "musesparkopen",
    "nemotron35lightning",
    "nemotron35supervl",
    "nemotron3ultra",
})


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


def _key_from_parts(p: dict, *, with_params: bool = True) -> str:
    """五段 parts → 归一化 key；可去掉参数段（用于裸名 alias 查找/家族判定）。"""
    parts = [p["base"]]
    if p["date"]:
        parts.append(f"d={p['date']}")
    if with_params and p["params"]:
        parts.append("p=" + "_".join(p["params"]))
    if p["variant"]:
        parts.append(f"v={p['variant']}")
    return "|".join(parts)


def _family_of_parts(p: dict) -> str:
    """家族 = 去掉参数段与日期段、保留 variant 的 key（与 Chief 2026-11-14 口径一致）。"""
    parts = [p["base"]]
    if p["variant"]:
        parts.append(f"v={p['variant']}")
    return "|".join(parts)


def bare_alias_decisions(records, blocked: frozenset[str] | None = None) -> list[dict]:
    """按「裸名并入唯一参数变体」规则产出决策行（不修改全局 alias）。

    records: 可迭代 `(原始名, 榜 id)`；同一名字可给多行。
    返回字段与 QA `_qa_r25b_decision.json` 对齐：base / variant / bare /
    with_params / config / coexist / recommendation / reason。
    """
    blocked = BARE_ALIAS_BLOCKED if blocked is None else frozenset(blocked)
    boards: dict[str, set[str]] = {}
    for raw, board in records:
        name = str(raw or "").strip()
        if not name:
            continue
        boards.setdefault(name, set()).add(str(board or ""))

    fams: dict[str, dict] = {}
    for name in boards:
        p = _norm_parts_core(name)
        if not p["base"]:
            continue
        fam = _family_of_parts(p)
        e = fams.setdefault(fam, {
            "bare": set(), "param": set(), "configs": set(), "param_keys": set(),
        })
        if p["params"]:
            e["configs"].add(tuple(p["params"]))
            e["param_keys"].add(_key_from_parts(p))
            e["param"].add(name)
        else:
            e["bare"].add(name)

    out = []
    for fam, e in sorted(fams.items()):
        if not e["bare"] or len(e["configs"]) != 1:
            continue
        bare_names = sorted(e["bare"])
        param_names = sorted(e["param"])
        shared: set[str] = set()
        for b in bare_names:
            for pname in param_names:
                shared |= boards[b] & boards[pname]
        if fam in blocked:
            rec, reason = "不并", "人工：实质不同或变体未解析"
        elif shared:
            rec, reason = "不并", "同榜共存，两个不同条目"
        else:
            rec, reason = "并", "单参数配置 + 无同榜共存"
        base, _, variant = fam.partition("|v=")
        out.append({
            "base": base,
            "variant": variant or None,
            "bare": bare_names,
            "with_params": param_names,
            "config": [x for cfg in e["configs"] for x in cfg],
            "coexist": sorted(shared),
            "recommendation": rec,
            "reason": reason,
        })
    return out


def register_bare_param_aliases(records, approved: set[str] | None = None,
                                 blocked: frozenset[str] | None = None) -> list[dict]:
    """登记裸名 → 唯一参数变体的后处理（显式调用才生效）。

    approved: 允许并入的家族 key 集合；None = 采用自动判定（blocked 内除外）。
    返回完整决策行，便于构建期落表/断言。
    """
    global _BARE_PARAM_ALIASES
    decisions = bare_alias_decisions(records, blocked=blocked)
    _BARE_PARAM_ALIASES = {}
    by_name = {str(raw or "").strip(): str(board or "") for raw, board in records}
    fams: dict[str, dict] = {}
    for name in by_name:
        p = _norm_parts_core(name)
        if not p["base"]:
            continue
        fam = _family_of_parts(p)
        e = fams.setdefault(fam, {"bare": [], "param": []})
        (e["param"] if p["params"] else e["bare"]).append(name)
    for d in decisions:
        fam = d["base"] + (f"|v={d['variant']}" if d["variant"] else "")
        if d["recommendation"] != "并":
            continue
        if approved is not None and fam not in approved:
            continue
        e = fams.get(fam) or {}
        params = sorted(set(d["config"]))
        param_keys = {_key_from_parts(_norm_parts_core(n)) for n in e.get("param", [])}
        if len(param_keys) != 1:
            continue
        target = _norm_parts_core(next(iter(e.get("param", []))))
        for bare_name in e.get("bare", []):
            p = _norm_parts_core(bare_name)
            key = _key_from_parts(p, with_params=False)
            _BARE_PARAM_ALIASES[key] = {
                "params": tuple(params),
                "date": target["date"],
                "date_full": target["date_full"],
            }
    return decisions


def clear_bare_param_aliases() -> None:
    global _BARE_PARAM_ALIASES
    _BARE_PARAM_ALIASES = {}


def bare_param_aliases() -> dict[str, dict]:
    """序列化裸名 alias（供 JS normParts 镜像）：key → {p, d, df}。"""
    return {
        key: {"p": list(val["params"]), "d": val.get("date"), "df": val.get("date_full")}
        for key, val in sorted(_BARE_PARAM_ALIASES.items())
    }


def norm_parts(name) -> dict:
    """返回五段解析结果；供审计/JS 镜像对齐使用。"""
    p = _norm_parts_core(name)
    if not p["base"] or p["params"]:
        return p
    # 裸名后处理：只有在 register_bare_param_aliases() 明确登记后才补参数/日期。
    alias = _BARE_PARAM_ALIASES.get(_key_from_parts(p))
    if alias:
        p = dict(p)
        p["params"] = list(alias["params"])
        if not p["date"] and alias.get("date"):
            p["date"] = alias["date"]
            p["date_full"] = alias.get("date_full")
    return p


def _norm_parts_core(name) -> dict:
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
    """模型名 → 身份 key（五段式，只有五段全同才相同）。

    幂等短路：输入已是归一化 key（含 `|d=` / `|p=` / `|v=` 段）时原样返回，
    与 `ui/index.html` 的 `normModel()` 行为一致（避免 key 被二次解析改坏）。
    """
    s = str(name or "").strip()
    if "|" in s and _KEY_RX.match(s):
        return s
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


# --------------------------------------------------------------------------- #
# W597(2026-12-11)名称归一层:五段式 key → 聚合身份 key(base_key)
# --------------------------------------------------------------------------- #
# 问题:上游榜把同一模型的「(Max)/(High)」「0905/1017」「32K」单独成行,norm_model 按五段判
# 身份 ⇒ 同一模型被拆成多条;网关 id 若不带档位字样(如 moonshotai/kimi-k3.1-pro 无 "max"),
# 只能解析到「缺项基础名」低分条,排序被压低(实测 C 榜 66.17 vs 89.47)。
#
# base_key 规则(Chief-LLM W597 拍板 = K2):
#   剥 v=(effort 档:max/high/xhigh/medium/low/thinking/reasoning/base/instant …) —— 同一模型的能力档
#   剥 d=(日期快照 0905/1017/0813/0910 …) —— 同一模型不同快照
#   剥 p= 里的**上下文长度**段(4k/8k/16k/32k/40k/80k/128k/256k)
#   保留 p= 里的**参数规模**段(7b/27b/2.4t/30b_a3b/a95b/8x22b …) —— 不同模型,合并会错
#   基础名尾 -Trial/-Preview **不**在此剥离(它们是 upstream 独立条目;显示名净化另办)
_CTX_PARAM_RX = re.compile(r"^\d+(?:\.\d+)?k$")


def base_key(norm_key) -> str:
    """五段式归一 key → 聚合身份 key(W597)。

    `kimik31pro|v=max` → `kimik31pro`;`claudeopus45|d=1101|p=32k|v=high` → `claudeopus45`;
    `qwen38|p=27b` → `qwen38|p=27b`(参数规模保留,27B 与 Max 是不同模型);
    `qwen38|d=0902|v=max` → `qwen38`。幂等:已是 base_key 的原样返回。

    同时处理无 `|` 分隔的变体后缀:
    `deepseekv4propreview` → `deepseekv4pro`;
    `mimov25pro` → `mimov25`;
    `llama4scoutpreview` → `llama4scout`。
    """
    s = str(norm_key or "").strip()
    if not s:
        return ""
    parts = s.split("|")
    # 先对第一段做变体后缀剥离(**只剥首段**,不能把后续 p=/d=/v= 段丢掉)
    base = parts[0]
    # 已知变体后缀列表(从长到短匹配,避免误剥)。
    # ⚠ 不含 "pro":V4-Pro/V4-Flash 是**不同模型**,剥掉会把 Pro 并进 V4(与「参数规模保留」同理)。
    _VARIANT_SUFFIXES = (
        "preview", "thinking", "reasoning", "nonreasoning", "nonthinking",
        "instant", "base", "search", "codexharness",
        "detailhigh", "detaillow", "highcodexharness", "mediumcodexharness",
        "xhighcodexharness", "xhigh", "high", "max", "low", "medium",
    )
    # 从长到短排序,优先匹配长后缀
    suffixes = sorted(set(_VARIANT_SUFFIXES), key=len, reverse=True)
    base_before = None
    while base_before != base:
        base_before = base
        for suf in suffixes:
            if base.endswith(suf) and len(base) > len(suf):
                base = base[:-len(suf)]
                break
    keep = [base]
    # W609 修复:后续段必须取自**原始** parts(此前误用 base.split("|"),导致 p= 段全部丢失,
    # `qwen38|p=27b` 被并到 `qwen38`=Qwen3.8-Max,27B 白拿 Max 的分)。
    for seg in parts[1:]:
        if seg.startswith("v=") or seg.startswith("d="):
            continue
        if seg.startswith("p="):
            vals = [v for v in seg[2:].split("_") if v]
            kept = [v for v in vals if not _CTX_PARAM_RX.match(v)]
            if kept:
                keep.append("p=" + "_".join(kept))
            continue
        keep.append(seg)
    return "|".join(keep)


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
    "BARE_ALIAS_APPROVED", "BARE_ALIAS_BLOCKED", "MIN_BASE_LEN", "bare_alias_decisions",
    "bare_param_aliases", "base_key", "clear_bare_param_aliases", "date_hints", "display_name",
    "has_date_suffix", "is_date_suffix_4", "known_base_count", "known_base_list",
    "month_hints", "norm_model", "norm_parts", "register_bare_param_aliases",
    "register_date_bases", "strip_date_suffix",
]
