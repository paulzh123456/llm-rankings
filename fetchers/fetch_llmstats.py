# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""LLM Stats 数据源取数：分类综合榜（TrueSkill）+ 基准实测榜 → raw/llm-stats.json

与 HF 数据源的关系
------------------
本项目原有 6 组数据全部来自 Hugging Face（datasets-server / parquet / 官方 Space）。
本脚本新增第 7 组 `llm-stats`，来自 LLM Stats（https://llm-stats.com）：
  * 分类综合榜：TrueSkill 保守评分，跨基准聚合 —— HF 侧没有这类「跨榜综合」榜；
  * 基准实测榜：单基准全量分数 —— 用于与 HF 官方榜交叉验证、并补 HF 缺口
    （例如函数调用/工具使用：HF 侧无含分数的官方榜，LLM Stats 有 BFCL-v4 / tau2 / tau3）。

传输方式（两种，同一后端、同一额度池）
--------------------------------------
LLM Stats 官方说明：MCP 工具调用**就是** Stats API 请求，与 REST 共用组织级日额度。
  * `--transport rest`（默认）：直连 https://api.llm-stats.com/stats/v1/*
      - /rankings?category=<id>&limit=50   （limit 上限 50）
      - /scores?benchmark=<id>&limit=500   （游标分页，本脚本翻页取全量）
  * `--transport mcp`：走 MCP 端点 https://mcp.llm-stats.com/mcp（streamable-http JSON-RPC）
      - tools/call get-rankings → 读 structuredContent（结构化，已验证可用）
      - tools/call list-scores → 该工具的 structuredContent.rows 实测为空、
        Markdown 仅给 top 2，**无法取全量基准榜** → 基准榜自动回退 REST 并在 notes 标注。
  每张表的实际传输方式写入 rows[].extra.transport 与表级 notes，UI/报告可据此区分。

凭据解析顺序（不写进任何配置文件）
----------------------------------
  1) --key-file <path>
  2) 环境变量 LLMSTAT_API_KEY（Docker 场景由 compose 透传）
  3) ~/.dsh/.env 的 LLMSTAT_API_KEY（DSH 用户级 .env）
  4) <项目>/../../AI-settings/secrets/secrets.env（AI-settings 唯一明文真源）

用法
----
  uv run fetchers/fetch_llmstats.py                     # 默认：REST + 精选 16 分类 + 20 基准
  uv run fetchers/fetch_llmstats.py --transport mcp     # 分类榜走 MCP，基准榜回退 REST
  uv run fetchers/fetch_llmstats.py --top 30            # 每张表取前 N（默认 30）
  uv run fetchers/fetch_llmstats.py --resume            # 断点续跑：只补当日缺失的表（省额度）
  uv run fetchers/fetch_llmstats.py --dry-run           # 只打印将请求的端点，不联网
  uv run fetchers/fetch_llmstats.py --verify-mcp        # MCP 与 REST 前 3 名逐行比对

额度：Community 档 250 响应/天、50 请求/分钟（组织级共享）。默认请求数 = 分类数 + 基准数
（30 + 40 = 70 次，约 2 分钟）；脚本内置节流与 429 重试；--max-requests 可设上限，
--resume 可断点续跑（当日已抓取的表直接复用，只补缺失，适合额度紧张时分批）。
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent          # llm-rankings/fetchers
ROOT = HERE.parent                              # llm-rankings
RAW = ROOT / "raw"
OUT_JSON = RAW / "llm-stats.json"
OUT_MD = RAW / "llm-stats.md"

GROUP = "llm-stats"
TZ = timezone(timedelta(hours=8))

API_BASE = "https://api.llm-stats.com/stats/v1"
MCP_URL = "https://mcp.llm-stats.com/mcp"
SITE = "https://llm-stats.com"

# ── 精选分类（跨基准 TrueSkill 综合榜）──────────────────────────────────────
# (category_id, 中文名, 对应项目分组)  分组用于 UI 归类与「双源对照」配对
CATEGORIES = [
    ("code",                "代码与软件工程",   "code-bench"),
    ("math",                "数学",             "official-bench"),
    ("reasoning",           "推理",             "official-bench"),
    ("general",             "通用能力",         "arena-text"),
    ("chat",                "对话",             "arena-text"),
    ("long_context",        "长上下文",         "arena-text"),
    ("instruction_following", "指令遵循",       "arena-text"),
    ("writing",             "写作",             "arena-text"),
    ("agents",              "Agent",            "official-bench"),
    ("tool_calling",        "工具调用",         "official-bench"),
    ("vision",              "视觉理解",         "arena-media"),
    ("multimodal",          "多模态",           "arena-media"),
    ("audio",               "语音",             "audio-bench"),
    ("finance",             "金融",             "official-bench"),
    ("legal",               "法律",             "official-bench"),
    ("healthcare",          "医疗健康",         "official-bench"),
    # ── 2026-11-11 扩充：补齐学科域 / 安全 / 检索 / 视频 / 结构化输出等维度 ──
    ("science",             "科学",             "official-bench"),
    ("knowledge",           "知识",             "official-bench"),
    ("safety",              "安全与对齐",       "official-bench"),
    ("search",              "检索与联网",       "arena-text"),
    ("spatial_reasoning",   "空间推理",         "arena-media"),
    ("video",               "视频理解",         "arena-media"),
    ("biology",             "生物学",           "official-bench"),
    ("physics",             "物理学",           "official-bench"),
    ("structured_output",   "结构化输出",       "official-bench"),
    ("creativity",          "创造力",           "arena-text"),
    ("economics",           "经济学",           "official-bench"),
    ("image_to_text",       "图像转文字（OCR/VQA）", "arena-media"),
    ("grounding",           "视觉定位",         "arena-media"),
    ("frontend_development", "前端开发",        "code-bench"),
]

# ── 精选基准（单基准实测榜）────────────────────────────────────────────────
# (benchmark_id, 中文名, 项目分组, 与 HF 侧的关系说明)
BENCHMARKS = [
    # 与 HF 官方榜同基准 → 可做双源交叉验证
    ("swe-bench-verified",      "SWE-Bench Verified",        "code-bench",     "与 HF 官方榜 official_swe-bench-swe-bench-verified 同基准"),
    ("swe-bench-pro",           "SWE-Bench Pro",             "code-bench",     "与 HF 官方榜 scaleai-swe-bench-pro 同基准"),
    ("swe-bench-multilingual",  "SWE-Bench Multilingual",    "code-bench",     "与 HF 官方榜 swe-bench-multilingual 同基准"),
    ("terminal-bench-2.1",      "Terminal-Bench 2.1",        "official-bench", "与 HF 官方榜 harborframework-terminal-bench-2-1 同基准"),
    ("deepswe-1.1",             "DeepSWE 1.1",               "official-bench", "与 HF 官方榜 datacurve-deep-swe 同族"),
    ("livecodebench-v6",        "LiveCodeBench v6",          "code-bench",     "HF 侧无同基准榜（补充）"),
    ("humaneval",               "HumanEval",                 "code-bench",     "HF 侧无同基准榜（补充）"),
    ("gpqa",                    "GPQA",                      "official-bench", "与 HF 官方榜 idavidrein-gpqa 同基准"),
    ("mmlu-pro",                "MMLU-Pro",                  "official-bench", "与 HF 官方榜 tiger-lab-mmlu-pro 同基准"),
    ("mmlu",                    "MMLU",                      "official-bench", "HF 侧无同基准榜（补充）"),
    ("aime-2025",               "AIME 2025",                 "official-bench", "HF 侧为 MathArena 口径，可交叉"),
    ("aime-2026",               "AIME 2026",                 "official-bench", "与 HF 官方榜 matharena-aime-2026 同赛事"),
    ("humanity's-last-exam",    "Humanity's Last Exam",      "official-bench", "与 HF 官方榜 cais-hle 同基准"),
    ("mmmu-pro",                "MMMU-Pro",                  "arena-media",    "与 HF 官方榜 mmmu-mmmu-pro 同基准"),
    ("math",                    "MATH",                      "official-bench", "HF 侧无同基准榜（补充）"),
    # 补 HF 明确缺口：函数调用 / 工具使用 Agent
    ("bfcl-v4",                 "BFCL v4（函数调用）",        "official-bench", "★补缺口：HF 侧无含分数的函数调用官方榜"),
    ("tau2-retail",             "tau2-bench Retail",         "official-bench", "★补缺口：工具调用 Agent 真实场景"),
    ("tau3-banking",            "tau3-bench Banking",        "official-bench", "★补缺口：金融域工具调用 Agent"),
    # 对话质量对照（HF 侧为人类偏好 Elo，此处为自动评测）
    ("arena-hard-v2",           "Arena-Hard v2",             "arena-text",     "与 HF LMArena 偏好榜口径互补"),
    ("arc-agi-v2",              "ARC-AGI v2",                "misc-bench",     "HF 侧无同基准榜（补充）"),
    # ── 2026-11-11 扩充（20 个）：交叉验证 + 缺口补充 + 学科/多模态/长上下文 ──
    ("toolathlon",              "Toolathlon（工具编排）",     "official-bench", "与 HF 官方榜 hkust-nlp-toolathlon 同基准"),
    ("terminal-bench-2",        "Terminal-Bench 2.0",        "official-bench", "与 HF 官方榜 harborframework-terminal-bench-2-0 同基准"),
    ("screenspot-pro",          "ScreenSpot Pro（GUI 定位）", "official-bench", "与 HF 官方榜 likaixin-screenspot-pro 同基准"),
    ("gsm8k",                   "GSM8K",                     "official-bench", "与 HF 官方榜 openai-gsm8k 同基准"),
    ("mmmu",                    "MMMU",                      "arena-media",    "与 HF MMMU-Pro 同族（不同拆分）"),
    ("browsecomp",              "BrowseComp（联网检索）",     "arena-text",     "★补缺口：HF 侧只有 Search 偏好榜，无客观检索分"),
    ("mcp-atlas",               "MCP Atlas（MCP 工具生态）",  "official-bench", "★补缺口：MCP 工具调用专榜，HF 侧无"),
    ("osworld-verified",        "OSWorld-Verified（GUI Agent）", "official-bench", "★补缺口：整机 GUI 操作 Agent"),
    ("tau2-telecom",            "tau2-bench Telecom",        "official-bench", "tau2 家族补充（retail/airline/telecom 三域）"),
    ("scicode",                 "SciCode（科学计算代码）",    "code-bench",     "★补缺口：科研代码生成"),
    ("aider-polyglot",          "Aider-Polyglot（多语言代码编辑）", "code-bench", "HF 侧无同基准榜（补充）"),
    ("supergpqa",               "SuperGPQA（跨学科专家题）",  "official-bench", "比 GPQA 更广的学科覆盖"),
    ("mmlu-redux",              "MMLU-Redux",                "official-bench", "MMLU 数据修正版（对照 mmlu）"),
    ("aime-2024",               "AIME 2024",                 "official-bench", "与 AIME 2025/2026 构成时间序列"),
    ("livebench",               "LiveBench（动态更新）",      "official-bench", "抗污染动态基准"),
    ("simpleqa",                "SimpleQA（事实性）",         "official-bench", "★补缺口：短事实问答准确率"),
    ("ifeval",                  "IFEval（指令遵循）",         "official-bench", "★补缺口：可验证指令遵循（HF 侧仅偏好切片）"),
    ("charxiv-r",               "CharXiv-R（图表推理）",      "arena-media",    "★补缺口：论文图表理解"),
    ("aa-lcr",                  "AA-LCR（长上下文推理）",     "arena-text",     "★补缺口：长上下文客观评测"),
    ("finance-agent-v2",        "Finance Agent v2（金融 Agent）", "official-bench", "★金融域 Agent 专榜"),
]

USER_AGENT = "llm-rankings/2.0 (+https://llm-stats.com)"
SLEEP_DEFAULT = 1.3          # 秒/请求：50 req/min 上限的保守节流
RETRY_429_MAX = 4


# ────────────────────────────────────────────────────────────── 凭据解析
# 两个槽位：主 key 优先；**仅当主 key 返回 429 quota_exceeded** 时才回退到备用 key。
# 其它错误码（401/403/5xx/普通 429 限流）一律不回退，避免掩盖真实故障。
KEY_SLOTS: list[tuple[str, str]] = [
    ("primary", "LLMSTAT_API_KEY"),
    ("backup", "LLMSTAT_API_KEY1"),
]


@dataclass
class KeySlot:
    slot: str        # primary / backup
    name: str        # 环境变量名（可公开）
    value: str       # 密钥本体（绝不打印）
    source: str      # 来源说明（可公开）


def _read_named_key(name: str, key_file: str | None = None) -> tuple[str | None, str]:
    """按名字读取一个 key。顺序：--key-file（仅主 key）→ 环境变量 → ~/.dsh/.env → AI-settings。"""
    if key_file and name == "LLMSTAT_API_KEY":
        p = Path(key_file).expanduser()
        if p.is_file():
            txt = p.read_text(encoding="utf-8", errors="replace")
            m = re.search(rf"^\s*{re.escape(name)}\s*=\s*(\S+)\s*$", txt, re.M)
            if m:
                return m.group(1).strip().strip('"\''), f"--key-file {p}"
    env = os.environ.get(name, "").strip()
    if env:
        return env, f"环境变量 {name}"
    home_env = Path.home() / ".dsh" / ".env"
    if home_env.is_file():
        m = re.search(rf"^\s*{re.escape(name)}\s*=\s*(\S+)\s*$",
                      home_env.read_text(encoding="utf-8", errors="replace"), re.M)
        if m:
            return m.group(1).strip().strip('"\''), "~/.dsh/.env"
    secrets = ROOT.parent.parent / "AI-settings" / "secrets" / "secrets.env"
    if secrets.is_file():
        m = re.search(rf"^\s*{re.escape(name)}\s*=\s*(\S+)\s*$",
                      secrets.read_text(encoding="utf-8", errors="replace"), re.M)
        if m:
            return m.group(1).strip().strip('"\''), "AI-settings/secrets/secrets.env"
    return None, "未找到"


def resolve_keys(key_file: str | None = None) -> list[KeySlot]:
    """解析全部可用 key 槽位（只含解析到的）。绝不打印 key 本体。"""
    out: list[KeySlot] = []
    for slot, name in KEY_SLOTS:
        val, src = _read_named_key(name, key_file)
        if val:
            out.append(KeySlot(slot=slot, name=name, value=val, source=src))
    return out


def resolve_key(key_file: str | None = None) -> tuple[str | None, str]:
    """兼容旧调用：返回主 key 与来源。"""
    for s in resolve_keys(key_file):
        if s.slot == "primary":
            return s.value, s.source
    return None, "未找到（LLMSTAT_API_KEY / ~/.dsh/.env / AI-settings）"


class KeyRing:
    """key 槽位环：记录每个槽位的请求数，并在配额耗尽时切到下一个槽位。"""

    def __init__(self, slots: list[KeySlot]) -> None:
        if not slots:
            raise ValueError("没有可用的 key 槽位")
        self.slots = slots
        self.idx = 0
        self.used: dict[str, int] = {s.slot: 0 for s in slots}
        self.fallback: dict | None = None
        self.exhausted = False
        self.broken: str | None = None      # 非配额类硬失败（401/403），后续请求直接快速失败

    @property
    def current(self) -> KeySlot:
        return self.slots[self.idx]

    def note_request(self) -> None:
        self.used[self.current.slot] += 1

    def quota_advance(self, detail: str = "") -> bool:
        """配额耗尽 → 切下一个槽位。无槽位可切时返回 False 并标记 exhausted。"""
        if self.idx + 1 >= len(self.slots):
            self.exhausted = True
            print(f"    ✗ 全部 key 槽位均配额耗尽（当前 {self.current.slot}）", file=sys.stderr)
            return False
        old = self.current.slot
        self.idx += 1
        self.fallback = {"triggered": True, "from": old, "to": self.current.slot,
                         "reason": "quota_exceeded", "detail": detail[:200]}
        print(f"    ⚠️ {old} 配额耗尽（quota_exceeded）→ 切换到 {self.current.slot}"
              f"（{self.current.source}）", flush=True)
        return True

    def note_fatal(self, status: int, data: dict | None) -> None:
        """401/403 属 key 级不可用（如未开通 Stats API）——记录原因，避免逐表重复打 70 次。"""
        if status in (401, 403) and not self.broken:
            try:
                code = ((data or {}).get("error") or {}).get("code") or ""
            except AttributeError:
                code = ""
            self.broken = f"HTTP {status}" + (f" {code}" if code else "")

    def meta(self) -> dict:
        return {
            "key_slots": [{"slot": s.slot, "source": s.source, "used": self.used.get(s.slot, 0)}
                          for s in self.slots],
            "key_slot_used": self.current.slot,
            "fallback": self.fallback or {"triggered": False},
            "requests_by_slot": dict(self.used),
            "key_error": self.broken,
        }


def is_quota_exceeded(status: int, data: dict | None) -> bool:
    """是否「配额耗尽」型 429（区别于普通限流）——只有它触发换 key。"""
    if status != 429:
        return False
    txt = json.dumps(data or {}, ensure_ascii=False).lower()
    return "quota_exceeded" in txt or "quota" in txt and "exceeded" in txt


# ────────────────────────────────────────────────────────────── HTTP 基础
class Budget:
    """请求计数 + 节流 + 429 退避。"""

    def __init__(self, max_requests: int, sleep: float) -> None:
        self.max = max_requests
        self.sleep = sleep
        self.used = 0

    def spend(self) -> None:
        if self.max and self.used >= self.max:
            raise RuntimeError(f"已达本次请求上限 --max-requests={self.max}")
        self.used += 1
        if self.sleep:
            time.sleep(self.sleep)


def _request(url: str, headers: dict, body: dict | None = None,
             timeout: int = 45) -> tuple[int, dict, dict]:
    """返回 (status, headers, json|{})。429 自动退避重试。"""
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(url, data=data, headers=headers,
                                 method="POST" if body is not None else "GET")
    for attempt in range(RETRY_429_MAX + 1):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw = resp.read().decode("utf-8", "replace")
                hdrs = {k.lower(): v for k, v in resp.headers.items()}
                try:
                    return resp.status, hdrs, json.loads(raw) if raw else {}
                except json.JSONDecodeError:
                    return resp.status, hdrs, {"_raw": raw}
        except urllib.error.HTTPError as exc:
            body_txt = exc.read().decode("utf-8", "replace")
            hdrs = {k.lower(): v for k, v in (exc.headers or {}).items()}
            try:
                payload = json.loads(body_txt)
            except json.JSONDecodeError:
                payload = {"_raw": body_txt}
            # 配额耗尽 ≠ 普通限流：立即返回，由 KeyRing 换槽重试（不在这里空转 4 次）
            if is_quota_exceeded(exc.code, payload):
                return exc.code, hdrs, payload
            if exc.code == 429 and attempt < RETRY_429_MAX:
                m = re.search(r"[Rr]etry after (\d+)", body_txt)
                wait = int(m.group(1)) + 1 if m else 5 * (attempt + 1)
                print(f"    · 429 限流，等待 {wait}s 后重试（{attempt + 1}/{RETRY_429_MAX}）",
                      flush=True)
                time.sleep(wait)
                continue
            try:
                return exc.code, hdrs, json.loads(body_txt)
            except json.JSONDecodeError:
                return exc.code, hdrs, {"_raw": body_txt}
        except Exception as exc:  # noqa: BLE001
            if attempt < RETRY_429_MAX:
                time.sleep(2 * (attempt + 1))
                continue
            return 0, {}, {"error": str(exc)}
    return 0, {}, {"error": "retries exhausted"}


# ────────────────────────────────────────────────────────────── REST 传输
class RestTransport:
    name = "rest"

    def __init__(self, ring: KeyRing, budget: Budget) -> None:
        self.ring = ring
        self.budget = budget

    def _get(self, path: str) -> tuple[int, dict, dict]:
        while True:
            if self.ring.broken:
                raise RuntimeError(f"key 槽位不可用（{self.ring.broken}），已停止请求")
            if self.ring.exhausted:
                raise RuntimeError("所有 key 槽位均已配额耗尽（quota_exceeded）")
            self.budget.spend()
            self.ring.note_request()
            status, hdrs, data = _request(
                f"{API_BASE}{path}",
                {"Authorization": f"Bearer {self.ring.current.value}",
                 "Accept": "application/json", "User-Agent": USER_AGENT})
            if is_quota_exceeded(status, data) and self.ring.quota_advance(detail=str(data)[:160]):
                continue          # 换 key 后重试同一请求
            self.ring.note_fatal(status, data)
            return status, hdrs, data

    def rankings(self, category: str, limit: int = 50) -> dict:
        status, _h, data = self._get(f"/rankings?category={urllib.request.quote(category)}&limit={limit}")
        if status != 200:
            raise RuntimeError(f"HTTP {status}: {str(data)[:160]}")
        return data

    def scores(self, benchmark: str, page_size: int = 500, cap: int = 500) -> dict:
        """游标翻页，最多取 cap 条。"""
        out: list[dict] = []
        cursor = None
        total = 0
        while len(out) < cap:
            path = f"/scores?benchmark={urllib.request.quote(benchmark)}&limit={page_size}&sort=-score"
            if cursor:
                path += f"&cursor={urllib.request.quote(cursor)}"
            status, _h, data = self._get(path)
            if status != 200:
                raise RuntimeError(f"HTTP {status}: {str(data)[:160]}")
            rows = data.get("scores") or []
            total = data.get("total") or total
            out.extend(rows)
            cursor = data.get("next_cursor")
            if not rows or not cursor:
                break
        return {"total": total or len(out), "scores": out[:cap]}


# ────────────────────────────────────────────────────────────── MCP 传输
class McpTransport:
    """streamable-http JSON-RPC：initialize → notifications/initialized → tools/call。"""

    name = "mcp"

    def __init__(self, ring: KeyRing, budget: Budget) -> None:
        self.ring = ring
        self.budget = budget
        self.session_id: str | None = None
        self._next_id = 1

    def _post(self, payload: dict) -> tuple[int, dict, dict]:
        """带配额换槽的 POST（与 RestTransport 同语义）。"""
        while True:
            if self.ring.broken:
                raise RuntimeError(f"key 槽位不可用（{self.ring.broken}），已停止请求")
            if self.ring.exhausted:
                raise RuntimeError("所有 key 槽位均已配额耗尽（quota_exceeded）")
            self.budget.spend()
            self.ring.note_request()
            status, hdrs, data = _request(MCP_URL, self._headers(), payload)
            if is_quota_exceeded(status, data) and self.ring.quota_advance(detail=str(data)[:160]):
                continue
            self.ring.note_fatal(status, data)
            return status, hdrs, data

    def _headers(self) -> dict:
        h = {"Authorization": f"Bearer {self.ring.current.value}",
             "Content-Type": "application/json",
             "Accept": "application/json, text/event-stream",
             "User-Agent": USER_AGENT}
        if self.session_id:
            h["Mcp-Session-Id"] = self.session_id
        return h

    @staticmethod
    def _sse_json(text: str) -> dict:
        for chunk in text.split("\n\n"):
            data = "".join(line[5:].strip() for line in chunk.split("\n")
                           if line.startswith("data:"))
            if data:
                try:
                    return json.loads(data)
                except json.JSONDecodeError:
                    continue
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            return {}

    def initialize(self) -> None:
        status, hdrs, data = self._post({
            "jsonrpc": "2.0", "id": self._next_id, "method": "initialize",
            "params": {"protocolVersion": "2025-06-18", "capabilities": {},
                       "clientInfo": {"name": "llm-rankings-fetcher", "version": "2.0"}},
        })
        self._next_id += 1
        if status != 200:
            raise RuntimeError(f"MCP initialize HTTP {status}")
        self.session_id = hdrs.get("mcp-session-id")
        self._post({"jsonrpc": "2.0", "method": "notifications/initialized"})

    def call_tool(self, name: str, arguments: dict) -> dict:
        if not self.session_id:
            self.initialize()
        status, _h, data = self._post({
            "jsonrpc": "2.0", "id": self._next_id, "method": "tools/call",
            "params": {"name": name, "arguments": arguments},
        })
        self._next_id += 1
        if status != 200:
            raise RuntimeError(f"MCP tools/call HTTP {status}")
        # streamable-http 返回 text/event-stream：_request 无法解析 SSE 时会塞进 _raw
        if "_raw" in data:
            data = self._sse_json(data["_raw"])
        if data.get("error"):
            raise RuntimeError(f"MCP error: {str(data['error'])[:160]}")
        result = (data.get("result") or {})
        if result.get("isError"):
            raise RuntimeError(f"MCP tool returned isError: {str(result)[:160]}")
        return result

    def rankings(self, category: str, limit: int = 50) -> dict:
        res = self.call_tool("get-rankings", {"category": category, "limit": limit})
        sc = res.get("structuredContent") or {}
        if not sc.get("rows"):
            raise RuntimeError("MCP get-rankings 未返回 structuredContent.rows")
        return {"category": sc.get("category", category),
                "method": sc.get("method", "trueskill"),
                "ranked_at": sc.get("ranked_at"),
                "models": sc["rows"]}


# ────────────────────────────────────────────────────────────── 组装表
def _iso_date(v: str | None) -> str | None:
    if not v:
        return None
    s = str(v).strip()
    m = re.match(r"(\d{4}-\d{2}-\d{2})", s)
    return m.group(1) if m else None


def _norm_model(name: str | None) -> str:
    """模型名归一化：去 owner 前缀 / 括号 / 非字母数字，用于跨源匹配与去重。"""
    s = (name or "").strip().lower()
    if "/" in s:
        s = s.rsplit("/", 1)[-1]
    s = re.sub(r"\(.*?\)", "", s)
    return re.sub(r"[^a-z0-9]+", "", s)


def _dedupe_ranked(rows: list[dict], score_key: str, higher_better: bool = True) -> list[dict]:
    """同一模型多条记录去重：保留最优分数，再按分数重排名次。

    LLM Stats 对同一模型可能有多个条目（不同提供方/版本/量化），
    直接按原始 rank 输出会出现同分重复项、名次区间空洞。
    """
    best: dict[str, dict] = {}
    for r in rows:
        k = _norm_model(r.get("model_name") or r.get("model_id"))
        if not k:
            continue
        cur = best.get(k)
        if cur is None:
            best[k] = r
            continue
        a, b = r.get(score_key), cur.get(score_key)
        if isinstance(a, (int, float)) and (not isinstance(b, (int, float)) or
                                            (a > b if higher_better else a < b)):
            best[k] = r
    out = list(best.values())
    out.sort(key=lambda r: (-(r.get(score_key) or 0)) if higher_better
             else (r.get(score_key) or 0))
    return out


def table_from_rankings(cat: str, label: str, mapping: str, data: dict,
                        top: int, transport: str) -> dict:
    raw_rows = data.get("models") or []
    n_raw = len(raw_rows)
    deduped = _dedupe_ranked(raw_rows, "conservative_rating", higher_better=True)
    rows = []
    for i, m in enumerate(deduped[:top] if top else deduped, 1):
        rows.append({
            "rank": i,
            "model": m.get("model_name") or m.get("model_id"),
            "organization": m.get("organization"),
            "score": m.get("conservative_rating"),
            "extra": {
                "model_id": m.get("model_id"),
                "open_weight": m.get("open_weight"),
                "min_input_price": m.get("min_input_price"),
                "benchmarks_evaluated": m.get("benchmarks_evaluated"),
                "bt_score": m.get("score"),
                "url": m.get("url"),
                "transport": transport,
            },
        })
    return {
        "category_id": f"llmstats_rank_{cat}",
        "category_name": f"LLM Stats 综合榜 · {label}",
        "source_name": "LLM Stats（TrueSkill 跨基准综合）",
        "source_url": f"{SITE}/leaderboards",
        "metric": "TrueSkill 保守评分（conservative_rating，越高越好；跨榜综合口径）",
        "as_of": _iso_date(data.get("ranked_at")),
        "notes": (f"LLM Stats TrueSkill 综合榜（category={cat}，方法={data.get('method')}，"
                  f"经 {transport.upper()} 获取）。原始返回 {n_raw} 条，按模型名去重后 "
                  f"{len(deduped)} 个模型（LLM Stats 对同一模型可能有多个版本/提供方条目）。"
                  f"口径与 HF 各基准榜不同：它是跨基准的综合评分，不可与单一基准分数直接比较；"
                  f"映射到项目分组 {mapping}。"),
        "rows": rows,
    }


def table_from_scores(bench: str, label: str, mapping: str, relation: str,
                      data: dict, top: int, transport: str) -> dict:
    raw_rows = data.get("scores") or []
    n_raw = len(raw_rows)
    deduped = _dedupe_ranked(raw_rows, "score", higher_better=True)
    # 归一化到「百分比」展示（max_score<=1 时），否则保留原值
    use_pct = all((r.get("max_score") or 1) <= 1.0 for r in deduped[:5]) if deduped else True
    rows = []
    for i, s in enumerate(deduped[:top] if top else deduped, 1):
        raw = s.get("score")
        shown = round(raw * 100, 2) if (use_pct and isinstance(raw, (int, float))) else raw
        rows.append({
            "rank": i,
            "model": s.get("model_name") or s.get("model_id"),
            "organization": s.get("organization"),
            "score": shown,
            "extra": {
                "model_id": s.get("model_id"),
                "raw_score": raw,
                "max_score": s.get("max_score"),
                "normalized_score": s.get("normalized_score"),
                "verified": s.get("verified"),
                "is_self_reported": s.get("is_self_reported"),
                "scored_at": _iso_date(s.get("scored_at")),
                "url": s.get("url"),
                "transport": transport,
            },
        })
    n_total = data.get("total") or len(raw_rows)
    unit = "得分（%，满分 100，越高越好）" if use_pct else "得分（原始分，越高越好）"
    return {
        "category_id": f"llmstats_bench_{re.sub(r'[^a-z0-9]+', '_', bench.lower()).strip('_')}",
        "category_name": f"LLM Stats 基准榜 · {label}",
        "source_name": "LLM Stats（单基准实测）",
        "source_url": f"{SITE}/benchmarks",
        "metric": unit,
        "as_of": _iso_date(deduped[0].get("scored_at")) if deduped else None,
        "notes": (f"LLM Stats 单基准榜（benchmark={bench}，全站 {n_total} 条，本次取回 {n_raw} 条，"
                  f"按模型名去重后 {len(deduped)} 个模型，本表取前 {len(rows)}）。"
                  f"{relation}。⚠️ LLM Stats 标注这些分数为自报（is_self_reported=true / "
                  f"verified=false），与 HF 官方榜的自报口径同源，均未经独立审计；"
                  f"经 {transport.upper()} 获取。"),
        "rows": rows,
    }


# ────────────────────────────────────────────────────────────── 主流程
def pick_transport(args, ring: KeyRing, budget: Budget):
    if args.transport == "mcp":
        t = McpTransport(ring, budget)
        try:
            t.initialize()
            print(f"  · MCP 会话已建立（session {str(t.session_id)[:8]}…）", flush=True)
            return t
        except Exception as exc:  # noqa: BLE001
            print(f"  ! MCP 初始化失败（{exc}）→ 全部回退 REST", file=sys.stderr)
            return RestTransport(ring, budget)
    return RestTransport(ring, budget)


def load_existing_today(today: str) -> dict[str, dict]:
    """读回同一天已抓取的表（供 --resume 断点续跑；跨天不复用）。"""
    if not OUT_JSON.exists():
        return {}
    try:
        doc = json.loads(OUT_JSON.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return {}
    out = {}
    for t in doc.get("tables") or []:
        cid = t.get("category_id")
        if cid and str(t.get("as_of") or "")[:10] == today:
            out[cid] = t
    return out


def fetch_all(args, ring: KeyRing) -> tuple[list[dict], list[dict], dict]:
    budget = Budget(args.max_requests, args.sleep)
    transport = pick_transport(args, ring, budget)
    rest = RestTransport(ring, budget)     # 基准榜一律用 REST（MCP 该工具不给全量）
    tables: list[dict] = []
    failed: list[dict] = []
    meta = {"transport_primary": transport.name, "categories": [], "benchmarks": [],
            "resumed": []}
    today = datetime.now(TZ).strftime("%Y-%m-%d")
    existing = load_existing_today(today) if args.resume else {}

    cats = CATEGORIES
    if args.only:
        keep = {x.strip() for x in args.only.split(",") if x.strip()}
        cats = [c for c in CATEGORIES if c[0] in keep]
        benches = [b for b in BENCHMARKS if b[0] in keep]
    else:
        benches = BENCHMARKS

    for cid, label, mapping in cats:
        tid = f"llmstats_rank_{cid}"
        if tid in existing:
            tables.append(existing[tid])
            meta["resumed"].append(tid)
            print(f"  ↺ 复用 {cid}（当日已抓取）", flush=True)
            continue
        print(f"  → 分类榜 {cid}（{transport.name.upper()}）", flush=True)
        try:
            data = transport.rankings(cid, limit=50 if not args.top else min(args.top, 50))
            tables.append(table_from_rankings(cid, label, mapping, data, args.top, transport.name))
            meta["categories"].append(cid)
            print(f"    ✓ {len(tables[-1]['rows'])} 条", flush=True)
        except Exception as exc:  # noqa: BLE001
            print(f"    ✗ {exc}", file=sys.stderr)
            failed.append({"name": f"rankings:{cid}", "url": f"{API_BASE}/rankings?category={cid}",
                           "reason": str(exc)[:200]})

    for bid, label, mapping, relation in benches:
        slug = f"llmstats_bench_{re.sub(r'[^a-z0-9]+', '_', bid.lower()).strip('_')}"
        if slug in existing:
            tables.append(existing[slug])
            meta["resumed"].append(slug)
            print(f"  ↺ 复用 {bid}（当日已抓取）", flush=True)
            continue
        print(f"  → 基准榜 {bid}（REST）", flush=True)
        try:
            data = rest.scores(bid, cap=(args.top * 4) if args.top else 5000)
            if not data.get("scores"):
                raise RuntimeError("该基准无分数记录")
            tables.append(table_from_scores(bid, label, mapping, relation, data, args.top, "rest"))
            meta["benchmarks"].append(bid)
            print(f"    ✓ {len(tables[-1]['rows'])} 条（全站 {data.get('total')}）", flush=True)
        except Exception as exc:  # noqa: BLE001
            print(f"    ✗ {exc}", file=sys.stderr)
            failed.append({"name": f"scores:{bid}", "url": f"{API_BASE}/scores?benchmark={bid}",
                           "reason": str(exc)[:200]})

    meta["requests_used"] = budget.used
    meta.update(ring.meta())          # key_slots / key_slot_used / fallback / requests_by_slot
    return tables, failed, meta


def write_md(tables: list[dict], failed: list[dict], meta: dict) -> None:
    lines = ["# LLM Stats 数据源快照（自动生成，勿手改）", "",
             f"- 生成时间：{datetime.now(TZ).strftime('%Y-%m-%d %H:%M:%S %z')}",
             f"- 主传输：{meta.get('transport_primary')}；请求数：{meta.get('requests_used')}",
             f"- 表数：{len(tables)}；失败来源：{len(failed)}", ""]
    for t in tables:
        lines.append(f"## {t['category_name']}")
        lines.append(f"- id: `{t['category_id']}`；日期：{t['as_of']}；指标：{t['metric']}")
        lines.append(f"- 说明：{t['notes']}")
        lines.append("")
        lines.append("| 名次 | 模型 | 组织 | 分数 |")
        lines.append("|---:|---|---|---:|")
        for r in t["rows"]:
            lines.append(f"| {r['rank']} | {r['model']} | {r.get('organization') or '—'} | "
                         f"{r['score']} |")
        lines.append("")
    if failed:
        lines.append("## 未取数来源")
        lines.append("")
        for f in failed:
            lines.append(f"- `{f['name']}` — {f['reason']}（{f['url']}）")
        lines.append("")
    OUT_MD.write_text("\n".join(lines), encoding="utf-8")


def probe_keys(ring: KeyRing) -> int:
    """只读探测每个 key 槽位的可用性：打印 HTTP 状态与错误码，绝不打印 key。

    用途：配额/权限排障与 QA 取证（不写 raw、不改任何文件）。
    """
    print("")
    print("key 槽位探测（GET /rankings?category=code&limit=1，只读）：")
    for s in ring.slots:
        status, _h, data = _request(
            f"{API_BASE}/rankings?category=code&limit=1",
            {"Authorization": f"Bearer {s.value}", "Accept": "application/json",
             "User-Agent": USER_AGENT})
        try:
            code = ((data or {}).get("error") or {}).get("code") or ""
        except AttributeError:
            code = ""
        verdict = "可用" if status == 200 else (code or "失败")
        print(f"  {s.slot:8s} ← {s.source:36s} → HTTP {status}　{verdict}")
    return 0


def verify_mcp(key: str, top: int) -> int:
    """MCP 与 REST 前 N 名逐行比对（证明两条通道同源同值）。"""
    budget = Budget(0, 0.0)
    mcp = McpTransport(key, budget)
    rest = RestTransport(key, budget)
    mcp.initialize()
    bad = 0
    for cid, label, _m in CATEGORIES[:3]:
        a = mcp.rankings(cid, limit=top)
        b = rest.rankings(cid, limit=top)
        ra = [(x["rank"], x["model_name"]) for x in (a.get("models") or [])[:top]]
        rb = [(x["rank"], x["model_name"]) for x in (b.get("models") or [])[:top]]
        same = ra == rb
        print(f"  {cid:20s} MCP={len(ra)} REST={len(rb)} 一致={same}")
        if not same:
            bad += 1
            print(f"    MCP : {ra}")
            print(f"    REST: {rb}")
    print(f"\n比对结论：{'一致' if bad == 0 else f'{bad} 个分类不一致'}")
    return 0 if bad == 0 else 1


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="LLM Stats 数据源取数（分类综合榜 + 基准实测榜）")
    ap.add_argument("--transport", choices=["rest", "mcp"], default="rest",
                    help="分类榜传输方式（默认 rest；mcp 走 MCP 端点，基准榜仍用 rest）")
    ap.add_argument("--top", type=int, default=0, help="每张表取前 N 名；0=不限（默认全量）")
    ap.add_argument("--only", default="", help="只取指定 id（逗号分隔，分类或基准均可）")
    ap.add_argument("--resume", action="store_true",
                    help="断点续跑：复用 raw/llm-stats.json 中当日已抓取的表，只补缺失（省额度）")
    ap.add_argument("--max-requests", type=int, default=80, help="本次请求上限（默认 80）")
    ap.add_argument("--sleep", type=float, default=SLEEP_DEFAULT, help="请求间隔秒（默认 1.3）")
    ap.add_argument("--key-file", default=None, help="从指定文件读取 LLMSTAT_API_KEY")
    ap.add_argument("--dry-run", action="store_true", help="只打印计划，不联网")
    ap.add_argument("--verify-mcp", action="store_true", help="MCP vs REST 前 N 名比对")
    ap.add_argument("--probe-keys", action="store_true",
                    help="只读探测各 key 槽位状态（打印 HTTP/错误码，不写文件）")
    args = ap.parse_args(argv)

    if args.dry_run:
        print(f"传输：{args.transport}；每表前 {args.top} 名")
        print(f"分类 {len(CATEGORIES)} 个：")
        for cid, label, mapping in CATEGORIES:
            print(f"  - {cid:22s} {label:8s} → {mapping}")
        print(f"基准 {len(BENCHMARKS)} 个：")
        for bid, label, mapping, rel in BENCHMARKS:
            print(f"  - {bid:26s} {label:22s} → {mapping}")
        print(f"预计请求数：{len(CATEGORIES) + len(BENCHMARKS)}（+ 分页/重试）")
        return 0

    slots = resolve_keys(args.key_file)
    if not slots:
        print("错误：未找到任何 LLM Stats key 槽位\n"
              "  · 需要 LLMSTAT_API_KEY（主）/ LLMSTAT_API_KEY1（备用）\n"
              "  · 本机：~/.dsh/.env 或 AI-settings/secrets/secrets.env\n"
              "  · Docker：docker compose 透传", file=sys.stderr)
        return 2
    ring = KeyRing(slots)
    print("凭据槽位：" + "；".join(f"{s.slot} ← {s.source}" for s in slots)
          + "（key 不打印）")

    if args.probe_keys:
        return probe_keys(ring)

    if args.verify_mcp:
        return verify_mcp(ring.current.value, args.top)

    t0 = time.time()
    print(f"=== LLM Stats 取数 {datetime.now(TZ).strftime('%Y-%m-%d %H:%M:%S')} ===")
    tables, failed, meta = fetch_all(args, ring)
    if not tables:
        print("错误：一张表都没取到", file=sys.stderr)
        return 1

    RAW.mkdir(parents=True, exist_ok=True)
    doc = {
        "group": GROUP,
        "generated_at": datetime.now(TZ).isoformat(timespec="seconds"),
        "source": "LLM Stats (https://llm-stats.com) — MCP / Stats API",
        "transport": meta,
        "tables": tables,
        "failed_sources": failed,
    }
    OUT_JSON.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    write_md(tables, failed, meta)
    n_rows = sum(len(t["rows"]) for t in tables)
    print(f"\n已写 {OUT_JSON}（{OUT_JSON.stat().st_size / 1024:.0f} KB）")
    print(f"已写 {OUT_MD}")
    print(f"  表 {len(tables)} 张 / 条目 {n_rows} 条 / 失败来源 {len(failed)} 个 / "
          f"请求 {meta['requests_used']} 次 / 耗时 {time.time() - t0:.0f}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
