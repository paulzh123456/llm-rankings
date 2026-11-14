# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""数据源单一注册表 —— llm-rankings 的分组清单**唯一真源**（ADR-001 §3.1 第二层契约）。

为什么有这个文件
----------------
审计 M1：新增一个数据源原本要改 4 处硬编码清单（refresh_data.FETCHERS、
ui/serve_ui.ALLOWED_GROUPS、build_report.GROUP_ORDER、build_ui_data.GROUP_ORDER+EXTRA_KEEP），
外加 README。四处清单各自漂移就是 M2（量级数字过时）的温床。

本模块把「分组 id / 标题 / 短名 / fetcher 路径 / 超时 / 是否进默认刷新 / UI 白名单 /
extra 白名单 / 动态标题」收敛到一处，四个消费方只准从本模块取数，禁止再手写分组清单。

两层契约（ADR-001 §3.1）
------------------------
* **第一层 · 文件级**：`raw/<group>.json` 的 schema（group / generated_at / source /
  transport / tables / failed_sources；可选 `degraded` / `degraded_tables` —— 部分表
  本次未返回、沿用旧快照时由 fetcher 写 true + 表 id 列表），由各 fetcher 产出，由
  build_report 的 REQUIRED_TABLE_KEYS 校验。本模块不参与。
* **第二层 · 注册级**：本模块。只管**顺序 / 白名单 / 元数据**；
  数据存在性以 `raw/` 为准（缺失组 → 未交付警告，不报错）。

消费方（4 个）
--------------
    refresh_data.py     → fetch_units(), default_groups(), resolve_fetch_keys()
    ui/serve_ui.py      → ui_allowed_groups(), fetch_step_names()
    build_report.py     → report_group_order(), report_title(), in_window()/months_ago()
    build_ui_data.py    → ui_group_order(), extra_keep()

自检
----
    uv run source_registry.py            # 打印注册表 + raw/ 落盘对照
    uv run source_registry.py --strict   # 缺任一登记组的 raw 文件即退出码 1（QA 用）
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent          # llm-rankings/
RAW_DIR = HERE / "raw"
TZ = timezone(timedelta(hours=8))


# ────────────────────────────────────────────────────────────── 动态标题
# M2 根治法：报告标题里的「N 张表 / N 个基准」不再手写，改为按 raw/ 实况计算，
# 数据增减后标题自动跟上，不会像 "16 张跨榜综合榜 + 20 张单基准实测榜"（实际 30+40）
# 那样长期漂移。
def _n_prefix(tables: list[dict], *prefixes: str) -> int:
    return sum(1 for t in tables
               if any(str(t.get("category_id") or "").startswith(p) for p in prefixes))


def _title_official(tables: list[dict]) -> str:
    return (f"〇、HF 官方基准实测榜（{len(tables)} 个官方基准 · eval_results 实测 · "
            "含数学/知识/Agent/文档）")


def _title_llmstats(tables: list[dict]) -> str:
    n_rank = _n_prefix(tables, "llmstats_rank_")
    n_bench = _n_prefix(tables, "llmstats_bench_")
    return f"六、LLM Stats 第二数据源（{n_rank} 张跨榜综合榜 + {n_bench} 张单基准实测榜）"


def _title_openrouter(tables: list[dict]) -> str:
    n_price = _n_prefix(tables, "openrouter_price")
    n_aa = _n_prefix(tables, "openrouter_aa_")
    n_da = _n_prefix(tables, "openrouter_design_arena_")
    return (f"七、OpenRouter 第三数据源（{n_price} 张价格目录 + "
            f"{n_aa} 张 AA 指数榜 + {n_da} 张 Design Arena 榜）")


_TITLE_FNS = {
    "official-bench": _title_official,
    "llm-stats": _title_llmstats,
    "openrouter": _title_openrouter,
}


# ────────────────────────────────────────────────────────────── 注册级契约
@dataclass(frozen=True)
class SourceSpec:
    """一个数据分组的全部注册信息（改这里 = 改全链路）。"""

    id: str
    """分组 id：= `raw/<id>.json` 的 group 字段 = CSV 前缀前段。"""

    report_title: str
    """报告章节标题（`模型能力排行榜-Top30.md` 的 `## ` 标题）。"""

    ui_title: str
    """UI 分组下拉标题。刻意不含数量，避免 M2 类漂移。"""

    short: str
    """UI 分组下拉短名。"""

    fetch_label: str
    """取数步骤的人可读说明（刷新进度里显示）。刻意不含数量。"""

    report_note: str
    """报告「说明（必读）」里对该源的描述。"""

    fetcher: str | None
    """相对项目根的 fetcher 脚本路径；None = 快照组（无自动重拉脚本）。"""

    timeout: int
    """refresh_data 单次取数超时（秒）。"""

    vendor: str = ""
    """上游数据源厂商（"HF" / "LLM Stats" / "OpenRouter"），用于报告标题里数「几个数据源」。"""

    fetch_key: str = ""
    """**取数单元**的键（一个 fetcher 可能产出多个分组，如 LMArena 出 arena-text + arena-media）。

    空 = 与 `id` 相同。`refresh_data --groups` / `serve_ui` 的 API 都用这个键，
    因此它保持历史命名（lmarena / official / code / misc / audio / llmstats / openrouter）
    以兼容 README、Docker 与既有调用方。
    """

    in_default_refresh: bool = False
    """是否进 refresh_data 的 DEFAULT_GROUPS（一键更新不带 --groups 时跑哪些）。"""

    ui_allowed: bool = False
    """是否进 ui/serve_ui.py 的 POST /api/update 白名单。"""

    extra_keep: frozenset[str] = field(default_factory=frozenset)
    """进 ui/data.js 的 rows[].extra 字段白名单（其余字段只在 raw/ 里）。"""

    dynamic_title: bool = False
    """True = 报告标题按 raw/ 实况动态计算（见 _TITLE_FNS）。"""

    attribution: str = ""
    """数据来源署名（中文）；空 = 该分组不显示署名（见 ARCH-R14 v3.1 §7.1）。"""

    attribution_en: str = ""
    """数据来源署名（英文）；与 `attribution` 必须同空同非空（构建期断言）。"""

    attribution_url: str = ""
    """署名链接；有署名时必填（构建期断言）。"""


SOURCES: list[SourceSpec] = [
    SourceSpec(
        id="official-bench",
        report_title="〇、HF 官方基准实测榜",
        ui_title="〇、HF 官方基准实测榜",
        short="官方基准",
        fetch_label="HF 官方基准（全部官方榜）",
        report_note="Hugging Face 站内的官方基准与权威榜单（Space / 配套 dataset，第〇～五章）",
        fetcher="fetch_official_bench.py",
        timeout=900,
        vendor="HF",
        fetch_key="official",
        in_default_refresh=True,
        ui_allowed=True,
        extra_keep=frozenset({"source_rank", "verified", "external_source", "params"}),
        dynamic_title=True,
    ),
    SourceSpec(
        id="arena-text",
        report_title="一、文本对话与知识推理（LMArena 人类偏好）",
        ui_title="一、文本对话与知识推理",
        short="文本偏好",
        fetch_label="LMArena 榜单（文本 + 多模态，全部 config）",
        report_note="Hugging Face 站内的官方基准与权威榜单（Space / 配套 dataset，第〇～五章）",
        fetcher="fetchers/fetch_lmarena.py",
        timeout=1800,
        vendor="HF",
        fetch_key="lmarena",
        in_default_refresh=True,
        ui_allowed=True,
        extra_keep=frozenset({"votes", "license", "score_ci", "variance", "sessions",
                              "observations", "cost_per_task_p50_usd",
                              "output_tokens_per_task_p50"}),
    ),
    SourceSpec(
        id="arena-media",
        report_title="二、多模态理解与图像/视频生成（LMArena + 视觉榜）",
        ui_title="二、多模态理解与生成",
        short="多模态",
        fetch_label="LMArena 榜单（文本 + 多模态，全部 config）",
        report_note="Hugging Face 站内的官方基准与权威榜单（Space / 配套 dataset，第〇～五章）",
        fetcher="fetchers/fetch_lmarena.py",
        timeout=1800,
        vendor="HF",
        fetch_key="lmarena",
        in_default_refresh=True,
        ui_allowed=True,
        extra_keep=frozenset({"votes", "license", "score_ci", "variance", "Eval Date",
                              "Param (B)", "Language Model", "Vision Model"}),
    ),
    SourceSpec(
        id="code-bench",
        report_title="三、代码与软件工程能力",
        ui_title="三、代码与软件工程",
        short="代码工程",
        fetch_label="代码与软件工程榜",
        report_note="Hugging Face 站内的官方基准与权威榜单（Space / 配套 dataset，第〇～五章）",
        fetcher="fetchers/collect_code_bench.py",
        timeout=900,
        vendor="HF",
        fetch_key="code",
        ui_allowed=True,
        extra_keep=frozenset({"benchmark", "harness", "model_is_oss", "mean_cost_usd_per_task",
                              "n_tasks", "n_errors", "pass4", "dist", "ci_lower", "ci_upper",
                              "win_rate", "bradley_terry", "size_b", "setting", "prefill",
                              "source_rank"}),
    ),
    SourceSpec(
        id="audio-bench",
        report_title="四、语音识别与语音合成",
        ui_title="四、语音识别与合成",
        short="语音",
        fetch_label="语音榜（暂无自动重拉脚本）",
        report_note="Hugging Face 站内的官方基准与权威榜单（Space / 配套 dataset，第〇～五章）",
        fetcher=None,
        timeout=0,
        vendor="HF",
        fetch_key="audio",
        ui_allowed=True,
        extra_keep=frozenset({"rtfx", "size_b", "n_languages", "utmos_en", "license",
                              "coverage", "combined_board_rank", "voice_cloning",
                              "batch_inference", "average_rtfx", "rank_delta"}),
    ),
    SourceSpec(
        id="misc-bench",
        report_title="五、嵌入检索、工具调用与其他专项能力",
        ui_title="五、嵌入检索与其他专项",
        short="其他专项",
        fetch_label="嵌入/检索与其他专项（MTEB 全量）",
        report_note="Hugging Face 站内的官方基准与权威榜单（Space / 配套 dataset，第〇～五章）",
        fetcher="fetchers/build_misc.py",
        timeout=1800,
        vendor="HF",
        fetch_key="misc",
        ui_allowed=True,
        extra_keep=frozenset({"n_tasks", "scope", "elo_ci_95_band", "type", "verified", "arch",
                              "source", "quality_score", "semantic_score", "certification",
                              "date"}),
    ),
    SourceSpec(
        id="llm-stats",
        report_title="六、LLM Stats 第二数据源",
        ui_title="六、LLM Stats 第二数据源",
        short="LLM Stats",
        fetch_label="LLM Stats（跨榜综合 + 单基准实测）",
        report_note="LLM Stats（https://llm-stats.com，经 Stats API 获取）的跨榜 TrueSkill 综合榜与单基准实测榜（第六章）",
        fetcher="fetchers/fetch_llmstats.py",
        timeout=900,
        vendor="LLM Stats",
        fetch_key="llmstats",
        in_default_refresh=True,
        ui_allowed=True,
        extra_keep=frozenset({"model_id", "open_weight", "min_input_price",
                              "benchmarks_evaluated", "bt_score", "url", "transport",
                              "raw_score", "max_score", "normalized_score", "verified",
                              "is_self_reported", "scored_at"}),
        dynamic_title=True,
    ),
    SourceSpec(
        id="openrouter",
        report_title="七、OpenRouter 第三数据源（价格 × 能力 × Arena）",
        ui_title="七、OpenRouter 第三数据源",
        short="OpenRouter",
        fetch_label="OpenRouter 目录 + AA 指数 + Design Arena",
        report_note=("OpenRouter（https://openrouter.ai）模型目录，及其聚合的第三方评测 —— "
                     "Artificial Analysis 三指数与 Design Arena Elo（属第三方口径，非 OpenRouter 自评测，第七章）"),
        fetcher="fetchers/fetch_openrouter.py",
        timeout=120,
        vendor="OpenRouter",
        fetch_key="openrouter",
        in_default_refresh=True,
        ui_allowed=True,
        extra_keep=frozenset({
            "source_rank",        # Design Arena 源方并列名次（本表 rank 为 1..N 位次）
            "completion_price",   # 输出价 USD/1M tokens
            "context_length",
            "modalities",
            "free",
            "dynamic_pricing",    # 负价哨兵：路由模型无固定单价
            "aa_intelligence",
            "aa_coding",
            "aa_agentic",
            "win_rate",
            "knowledge_cutoff",
        }),
        dynamic_title=True,
    ),
    SourceSpec(
        id="artificialanalysis",
        report_title="八、Artificial Analysis 第四数据源（免费档）",
        ui_title="八、Artificial Analysis 第四数据源",
        short="AA",
        fetch_label="Artificial Analysis（免费档：指数 + 价格 + 性能）",
        report_note=("Artificial Analysis（https://artificialanalysis.ai）Data API 免费档的"
                     " headline 指数、价格与平均性能；coding/agentic 指数官方已停发（恒 null）"
                     "不展示（第八章）"),
        fetcher="fetchers/fetch_artificialanalysis.py",
        timeout=120,
        vendor="Artificial Analysis",
        fetch_key="artificialanalysis",
        in_default_refresh=True,
        ui_allowed=True,
        extra_keep=frozenset({
            "slug", "model_creator", "release_date",
            "price_1m_input_tokens", "price_1m_output_tokens",
            "price_1m_cache_hit_tokens", "price_1m_cache_write_tokens",
            "mean_output_tokens_per_second", "mean_time_to_first_token_seconds",
            "mean_time_to_first_answer_token_seconds",
        }),
        dynamic_title=True,
        attribution="数据来自 Artificial Analysis（Data API）",
        attribution_en="Data from Artificial Analysis (Data API)",
        attribution_url="https://artificialanalysis.ai",
    ),
]

BY_ID: dict[str, SourceSpec] = {s.id: s for s in SOURCES}

# 兼容旧 EXTRA_KEEP 的 "mteb" 特例：misc-bench 组内 MTEB 子表的额外白名单
EXTRA_KEEP_ALIASES: dict[str, str] = {"mteb": "misc-bench"}


# ────────────────────────────────────────────────────────────── 消费方视图
def report_group_order() -> list[tuple[str, str]]:
    """build_report.py 的 GROUP_ORDER：[("group-id", 静态标题)]（顺序 = 报告章节顺序）。"""
    return [(s.id, s.report_title) for s in SOURCES]


def ui_group_order() -> list[tuple[str, str, str]]:
    """build_ui_data.py 的 GROUP_ORDER：[("group-id", UI 标题, 短名)]。"""
    return [(s.id, s.ui_title, s.short) for s in SOURCES]


def group_attributions() -> dict[str, dict[str, str]]:
    """build_ui_data 的 meta.groups[].attribution/_en/_url（三键恒输出，空串=不显示）。"""
    return {s.id: {"attribution": s.attribution, "attribution_en": s.attribution_en,
                   "attribution_url": s.attribution_url} for s in SOURCES}


def extra_keep() -> dict[str, set[str]]:
    """build_ui_data.py 的 EXTRA_KEEP：group-id → extra 字段白名单。"""
    out: dict[str, set[str]] = {s.id: set(s.extra_keep) for s in SOURCES}
    for alias, target in EXTRA_KEEP_ALIASES.items():
        if target in out:
            out[alias] = set(out[target])
    return out


# ── 公开面卫生：extra 键名 / 值的 DLP 形态断言 ────────────────────────────
# 背景（2026-11-12）：TabArena 排行榜 CSV 的「Elo 95% CI」列名归一化后得到一个 8 字符
# token，外部 DLP 扫描器把它当 secret 标记（实为列名，与项目 26 个密钥值逐一比对均不等，
# 非凭据），但它随 data.js / data.json / md / csv 进了公开面。已改名为 `elo_ci_95_band`，
# 并在此加构建期拦截：形状可疑的 extra 键名，或值里出现凭据前缀 / 长随机串，直接失败。
EXTRA_KEY_SHAPE_RX = re.compile(r"[a-z0-9_]{6,10}")   # 全小写 snake、长度 6–10
# 已登记的合法例外：键名本身像 token，但确为榜名 / 指标名
EXTRA_KEY_EXCEPTIONS = frozenset({"urgent24"})        # URGENT Challenge 2024（ASR 榜）
EXTRA_VALUE_SECRET_RX = re.compile(
    r"^(?:sk-|ghp_|gho_|xox[bap]-|AKIA|AIza|eyJ)"      # 常见厂商凭据前缀
    r"|^[0-9a-fA-F]{32,}$"                             # 长十六进制（hash / token）
    # 长随机串：纯字母数字 + 32 位以上 + 同时含大小写与数字。
    # 不用宽松的 [A-Za-z0-9+/=_-]{40,}：那会把 `owner/repo-name` 这类模型仓库名误判
    # （实测 rh_swe_bench_verified / _pro_ansible 两张表 24 行被误报）。
    r"|^(?=[A-Za-z0-9+=]*[A-Z])(?=[A-Za-z0-9+=]*[a-z])(?=[A-Za-z0-9+=]*\d)"
    r"[A-Za-z0-9+=]{32,}$"
)


def _sha8(s) -> str:
    return hashlib.sha256(str(s).encode()).hexdigest()[:8]


def _looks_dlp_shaped(key) -> bool:
    """键名是否像「随机 token」：全小写 snake + 长度 6–10 + 至少 2 位数字。"""
    k = str(key)
    if k in EXTRA_KEY_EXCEPTIONS:
        return False
    return bool(EXTRA_KEY_SHAPE_RX.fullmatch(k)) and sum(c.isdigit() for c in k) >= 2


def assert_extra_keys_safe(tables, where: str = "") -> None:
    """构建期断言：extra 的键名 / 值不得命中 DLP 形态（否则公开面会被误判为泄密）。

    报错只给 sha256 前 8 位与长度，**不打印键名本体** —— 万一真是凭据，也不写进日志。
    """
    bad: list[str] = []
    for t in tables:
        for r in (t.get("_rows") or t.get("rows") or []):
            extra = r.get("extra")
            if not isinstance(extra, dict):
                continue
            for k, v in extra.items():
                if _looks_dlp_shaped(k):
                    bad.append(f"键名 sha8={_sha8(k)} len={len(str(k))}（疑似随机 token 形态）")
                if isinstance(v, str) and EXTRA_VALUE_SECRET_RX.match(v.strip()):
                    bad.append(f"表 {t.get('category_id')} 键 sha8={_sha8(k)} 的值形似凭据")
    if bad:
        uniq = sorted(set(bad))
        raise SystemExit(
            f"[DLP 断言失败]{(' at ' + where) if where else ''}：extra 命中 {len(uniq)} 处 "
            "secret/DLP 形态：\n  " + "\n  ".join(uniq[:10])
            + "\n处理：键名改成可读名字（如 elo_ci_95_band）并同步 source_registry 的 extra_keep；"
            "确属合法榜名的登记到 EXTRA_KEY_EXCEPTIONS。"
        )


@dataclass(frozen=True)
class FetchUnit:
    """一个**取数单元** = 一次脚本执行，可能产出多个分组（LMArena 出 2 组）。"""

    key: str
    fetcher: str | None
    label: str
    timeout: int
    groups: tuple[str, ...]


def fetch_units() -> list[FetchUnit]:
    """按注册顺序返回去重后的取数单元（key = 历史分组名，兼容 --groups 旧写法）。

    关键点：**按取数单元去重，而不是按分组循环** —— 否则 LMArena 的 fetcher 会被
    跑两遍（arena-text + arena-media 共用一个脚本），既浪费流量又拉长一键更新时间。
    """
    order: list[str] = []
    acc: dict[str, dict] = {}
    for s in SOURCES:
        key = s.fetch_key or s.id
        if key not in acc:
            order.append(key)
            acc[key] = {"fetcher": s.fetcher, "label": s.fetch_label,
                        "timeout": s.timeout, "groups": []}
        acc[key]["groups"].append(s.id)
    return [FetchUnit(key=k, fetcher=acc[k]["fetcher"], label=acc[k]["label"],
                      timeout=acc[k]["timeout"], groups=tuple(acc[k]["groups"]))
            for k in order]


def group_to_fetch_key() -> dict[str, str]:
    """group-id → 取数单元键（`--groups` 也接受分组 id 作为别名）。"""
    return {g: u.key for u in fetch_units() for g in u.groups}


# 每取数单元的调度间隔（天）——R14 §1.3 已批准的实测节奏。
# None = 不按时间跳过（每次都取，或由人工触发）。
MIN_INTERVAL_DAYS_BY_KEY: dict[str, float | None] = {
    "official": 1.0,
    "llmstats": 1.0,
    "openrouter": 1.0,
    "artificialanalysis": 1.0,
    "lmarena": 3.0,
    "misc": 7.0,
    "code": 30.0,
    "audio": None,
}


def min_interval_days(key: str, default: float | None = 1.0) -> float | None:
    """取数单元 `key` 的实际调度间隔（天）；None 表示不做时间跳过。

    注册表里没有的键回落到 `default`（refresh_data 用 env 全局值传入）。
    """
    return MIN_INTERVAL_DAYS_BY_KEY.get(key, default)


def resolve_fetch_keys(inputs) -> tuple[list[str], list[str]]:
    """把用户输入（取数单元键或分组 id，可逗号分隔）解析成取数单元键列表。

    返回 (合法键列表[去重保序], 无法识别的输入)。
    """
    key_set = {u.key for u in fetch_units()}
    g2k = group_to_fetch_key()
    ok: list[str] = []
    bad: list[str] = []
    for raw in inputs:
        for item in str(raw).split(","):
            name = item.strip()
            if not name:
                continue
            key = name if name in key_set else g2k.get(name)
            if key is None:
                bad.append(name)
            elif key not in ok:
                ok.append(key)
    return ok, bad


def default_groups() -> list[str]:
    """一键更新默认跑的取数单元（历史命名，ensure 向后兼容）。"""
    wanted = {s.fetch_key or s.id for s in SOURCES if s.in_default_refresh}
    return [u.key for u in fetch_units() if u.key in wanted]


def ui_allowed_groups() -> set[str]:
    """ui/serve_ui.py 的 ALLOWED_GROUPS —— 取数单元键（API 直接透传给 --groups）。"""
    return {u.key for u in fetch_units() if any(
        s.ui_allowed for s in SOURCES if (s.fetch_key or s.id) == u.key)}


def fetch_step_names() -> dict[str, str]:
    """serve_ui 进度里的取数步骤名：{"fetch:<取数单元键>": 说明}。"""
    return {f"fetch:{u.key}": f"拉取 {u.label}" for u in fetch_units()}


def vendors(group_ids) -> list[str]:
    """给定**实际存在**的分组 id，按注册顺序返回去重后的上游厂商名。

    用于报告标题/说明里的「双数据源 / 三数据源」—— 数据驱动，加源后自动变成"三个"。
    """
    present = set(group_ids)
    out: list[str] = []
    for s in SOURCES:
        if s.id in present and s.vendor and s.vendor not in out:
            out.append(s.vendor)
    return out


def source_notes(group_ids) -> list[tuple[str, str]]:
    """给定存在的分组 → [(厂商, 报告「说明」里的来源描述)]（同厂商合并、去重、保序）。"""
    present = set(group_ids)
    agg: dict[str, list[str]] = {}
    for s in SOURCES:
        if s.id in present and s.vendor:
            agg.setdefault(s.vendor, []).append(s.report_note)
    return [(v, "；".join(dict.fromkeys(n for n in notes if n))) for v, notes in agg.items()]


def report_title(group_id: str, tables: list[dict] | None = None) -> str:
    """报告章节标题；dynamic_title=True 的组按传入的该组表清单实时计算表数（M2 根治法）。"""
    spec = BY_ID.get(group_id)
    if spec is None:
        return group_id
    fn = _TITLE_FNS.get(group_id)
    if spec.dynamic_title and fn is not None:
        return fn(tables or [])
    return spec.report_title


# ────────────────────────────────────────────────────────────── 时间窗口（ADR-002）
# 窗口是**派生视图**：raw/ 与 csv/ 永远全量；只有 build_* 的输出和 UI 视图按窗口过滤。
WINDOW_DEFAULT_MONTHS = 3
WINDOW_OPTIONS = [1, 3, 6, 12, "all"]
WINDOW_MIN_MONTHS = 1
WINDOW_MAX_MONTHS = 36


def normalize_as_of(v) -> str | None:
    """as_of 归一化为 ISO 日期 `YYYY-MM-DD`（审计 b7，构建层公共入口）。

    实测问题：`openvlm_leaderboard_main` 的 as_of 是 `2025/04/16`（斜杠），
    旧 `parse_date` 按 `-` 切分 → 永远判「无日期」→ 永远进不了任何窗口。
    这里只做**格式归一**（不改语义）：斜杠→连字符、带时间的截到日期；
    月粒度/年级度等无法归一的值原样返回，交由下游按「不可精确到日」处理。
    """
    if v is None or str(v).strip() == "":
        return None
    s = str(v).strip()
    m = re.match(r"^(\d{4})[-/](\d{1,2})[-/](\d{1,2})", s)
    if m:
        return f"{int(m.group(1)):04d}-{int(m.group(2)):02d}-{int(m.group(3)):02d}"
    return s


def parse_iso_date(v) -> "date | None":
    """as_of → date；容忍斜杠格式。解析不了（含月/年粒度）返回 None。"""
    if not v:
        return None
    s = str(v).strip().replace("/", "-")[:10]
    try:
        return datetime.strptime(s, "%Y-%m-%d").date()
    except ValueError:
        return None


def months_ago(anchor: "date", months: int) -> "date":
    """日历月减法（ADR-002 §2.1）：往前推 N 个日历月，月末溢出时夹到目标月末。"""
    if months <= 0:
        return date.min
    y, m = anchor.year, anchor.month - months
    while m <= 0:
        m += 12
        y -= 1
    nm_y, nm_m = (y + 1, 1) if m == 12 else (y, m + 1)
    last_day = (date(nm_y, nm_m, 1) - timedelta(days=1)).day
    return date(y, m, min(anchor.day, last_day))


def in_window(as_of, cutoff: "date | None") -> bool:
    """表是否在窗口内。cutoff=None → 全部（不过滤）；无日期/不可解析 → 一律视为窗外（保守）。"""
    if cutoff is None:
        return True
    d = parse_iso_date(as_of)
    return d is not None and d >= cutoff


def parse_window_spec(v) -> int:
    """解析 --window-months 取值：整数月；`all` / `0` → 0（不过滤）。非法抛 ValueError。"""
    s = str(v).strip().lower()
    if s in ("all", "0", ""):
        return 0
    n = int(s)
    if n < 0:
        raise ValueError("窗口月数不能为负")
    return n


def window_meta(cutoff: "date | None" = None) -> dict:
    """给 UI 的窗口声明（ADR-002 §2.3：meta.window）。"""
    return {
        "default_months": WINDOW_DEFAULT_MONTHS,
        "options": list(WINDOW_OPTIONS),
        "min_months": WINDOW_MIN_MONTHS,
        "max_months": WINDOW_MAX_MONTHS,
        "basis": "table-level as_of",
        "note": ("窗口是派生视图：raw/、csv/ 与 data.js 的 tables[] 始终是全量，"
                 "过滤在构建期（报告）与视图期（UI）完成，可随时切『全部』回退。"
                 "openrouter 组的 as_of=目录抓取日（源方无逐榜日期），该组"
                 "『刷新即新鲜』属已知口径限制；无日期/不可解析日期的表在窗口内"
                 "一律剔除并计数。"),
        "default_cutoff": cutoff.isoformat() if cutoff else None,
    }


# ────────────────────────────────────────────────────────────── 时间戳（M4）
def parse_stamp(v) -> datetime | None:
    """把各源风格不一的 generated_at 解析成带时区的 datetime；失败返回 None。"""
    if not v:
        return None
    s = str(v).strip()
    if s.endswith("Z"):
        s = s[:-1] + "+00:00"
    try:
        d = datetime.fromisoformat(s)
    except ValueError:
        return None
    return d.replace(tzinfo=TZ) if d.tzinfo is None else d.astimezone(TZ)


def latest_raw_stamp(raw_dir: Path | None = None) -> datetime | None:
    """raw/*.json 里最新的 generated_at —— 「数据最后真的变过」的时间。

    M4 根因修复用：`--no-fetch` 重建时用这个时间戳，报告/UI 的时间随之保持不变；
    只有真正拉取过（fetcher 更新了 generated_at）才会前进。
    """
    raw = Path(raw_dir) if raw_dir else RAW_DIR
    if not raw.is_dir():
        return None
    stamps: list[datetime] = []
    for path in raw.glob("*.json"):
        try:
            doc = json.loads(path.read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001 —— 坏文件交给 build_report 报，这里只求最大时间
            continue
        d = parse_stamp(doc.get("generated_at"))
        if d is not None:
            stamps.append(d)
    return max(stamps) if stamps else None


# ────────────────────────────────────────────────────────────── 自检
def selfcheck(raw_dir: Path | None = None, strict: bool = False) -> int:
    raw = Path(raw_dir) if raw_dir else RAW_DIR
    seen: dict[str, dict] = {}
    if raw.is_dir():
        for path in sorted(raw.glob("*.json")):
            try:
                doc = json.loads(path.read_text(encoding="utf-8"))
            except Exception as exc:  # noqa: BLE001
                print(f"  ! {path.name}: JSON 解析失败 → {exc}")
                continue
            seen[doc.get("group") or path.stem] = doc

    print(f"数据源注册表（{len(SOURCES)} 组）　raw 目录：{raw}")
    print(f"{'id':16s} {'raw':>5s} {'表数':>5s} {'默认':>4s} {'UI':>3s}  fetcher")
    print("-" * 78)
    missing: list[str] = []
    for s in SOURCES:
        doc = seen.get(s.id)
        n = len(doc.get("tables") or []) if doc else 0
        mark = "✓" if doc else "✗"
        if not doc:
            missing.append(s.id)
        print(f"{s.id:16s} {mark:>5s} {n:>5d} {'Y' if s.in_default_refresh else '-':>4s} "
              f"{'Y' if s.ui_allowed else '-':>3s}  {s.fetcher or '(快照组)'}")
    unknown = sorted(set(seen) - set(BY_ID))
    print("-" * 78)
    if missing:
        print(f"未落盘的分组（{len(missing)}）：{', '.join(missing)}")
    if unknown:
        print(f"⚠️ raw/ 下存在未登记的分组（注册表漏登记）：{', '.join(unknown)}")
    total = sum(len(d.get("tables") or []) for d in seen.values())
    print(f"raw/ 合计表数：{total}（已登记组 "
          f"{sum(len(d.get('tables') or []) for g, d in seen.items() if g in BY_ID)}）")
    stamp = latest_raw_stamp(raw)
    print(f"最新数据时间戳（latest_raw_stamp）：{stamp.isoformat() if stamp else '—'}")
    return 1 if (strict and (missing or unknown)) else 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="llm-rankings 数据源注册表自检")
    ap.add_argument("--strict", action="store_true",
                    help="缺任一登记组的 raw 文件（或存在未登记组）即退出码 1")
    ap.add_argument("--raw", default=None, help="覆盖 raw 目录（默认 <项目>/raw）")
    a = ap.parse_args(argv)
    return selfcheck(Path(a.raw) if a.raw else None, strict=a.strict)


if __name__ == "__main__":
    sys.exit(main())
