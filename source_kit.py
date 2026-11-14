# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""取数公共层（ARCH-R14 S1）：凭据环 / 条件请求 / 表级内容 diff / min_interval / 稳定失败缓存。

**唯一真源**：`fetchers/fetch_llmstats.py` 原来内嵌的 KeyRing/KeySlot/Budget 全部搬到这里，
新数据源（如 ArtificialAnalysis）只需 import 本模块，不必再抄一份。

设计边界（与 ARCH-R14 proposal v2 §1.3 一致）：
- 凭据只进内存，**绝不打印 key 本体**（只打印槽位名与来源）；
- 回退规则：**仅 429 quota_exceeded 切槽**；401/403 记 fatal 并快速失败，不盲切；
- `index/fetch-state.json` 是**派生状态**（gitignore，删掉即回滚，不参与任何产物正确性）；
- 失败缓存（L3）：稳定失败不重试，按 `min_interval` 到期重探一次。

用法::

    from source_kit import KeyRing, resolve_key_slots, FetchState, content_sha
    ring = KeyRing(resolve_key_slots([("primary", "LLMSTAT_API_KEY")]))
    state = FetchState(ROOT / "index" / "fetch-state.json", min_interval_days=1)
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path

TZ = timezone(timedelta(hours=8))

# ────────────────────────────────────────────────────────────── 凭据


@dataclass
class KeySlot:
    slot: str        # primary / backup / fallback2 …
    name: str        # 环境变量名（可公开）
    value: str       # 密钥本体（绝不打印）
    source: str      # 来源说明（可公开）


def read_named_key(name: str, key_file: str | None = None,
                   secrets_env: Path | None = None) -> tuple[str | None, str]:
    """按名字读取 key：--key-file（仅主槽）→ 环境变量 → ~/.dsh/.env → secrets.env。

    只返回值与**来源说明**，调用方不得打印值。
    """
    if key_file:
        p = Path(key_file).expanduser()
        if p.is_file():
            m = re.search(rf"^\s*{re.escape(name)}\s*=\s*(\S+)\s*$",
                          p.read_text(encoding="utf-8", errors="replace"), re.MULTILINE)
            if m:
                return m.group(1).strip().strip('"\''), f"--key-file {p}"
    env = os.environ.get(name, "").strip()
    if env:
        return env, f"环境变量 {name}"
    home_env = Path.home() / ".dsh" / ".env"
    if home_env.is_file():
        m = re.search(rf"^\s*{re.escape(name)}\s*=\s*(\S+)\s*$",
                      home_env.read_text(encoding="utf-8", errors="replace"), re.MULTILINE)
        if m:
            return m.group(1).strip().strip('"\''), "~/.dsh/.env"
    if secrets_env and secrets_env.is_file():
        m = re.search(rf"^\s*{re.escape(name)}\s*=\s*(\S+)\s*$",
                      secrets_env.read_text(encoding="utf-8", errors="replace"), re.MULTILINE)
        if m:
            return m.group(1).strip().strip('"\''), str(secrets_env)
    return None, "未找到"


def resolve_key_slots(specs: list[tuple[str, str]], key_file: str | None = None,
                      secrets_env: Path | None = None) -> list[KeySlot]:
    """解析多个槽位（只含解析到的）。`specs` = [(槽位名, 环境变量名), ...]，顺序即回退顺序。"""
    out: list[KeySlot] = []
    for slot, name in specs:
        val, src = read_named_key(name, key_file if slot == specs[0][0] else None, secrets_env)
        if val:
            out.append(KeySlot(slot=slot, name=name, value=val, source=src))
    return out


class KeyRing:
    """key 槽位环：记录每槽请求数，配额耗尽时切下一槽；401/403 记 fatal 快速失败。"""

    def __init__(self, slots: list[KeySlot]) -> None:
        if not slots:
            raise ValueError("没有可用的 key 槽位")
        self.slots = slots
        self.idx = 0
        self.used: dict[str, int] = {s.slot: 0 for s in slots}
        self.fallback: dict | None = None
        self.exhausted = False
        self.broken: str | None = None

    @property
    def current(self) -> KeySlot:
        return self.slots[self.idx]

    def note_request(self) -> None:
        self.used[self.current.slot] += 1

    def quota_advance(self, detail: str = "") -> bool:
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


class Budget:
    """请求计数 + 节流上限。"""

    def __init__(self, max_requests: int, sleep: float) -> None:
        self.max = max_requests
        self.sleep = sleep
        self.used = 0

    def spend(self) -> None:
        if self.max and self.used >= self.max:
            raise RuntimeError(f"已达本次请求上限 --max-requests={self.max}")
        self.used += 1
        if self.sleep:
            import time
            time.sleep(self.sleep)


# ────────────────────────────────────────────────────────────── 表级 diff / 状态

def content_sha(obj) -> str:
    """表内容的稳定指纹（用于「内容是否真的变了」判断，不受键序影响）。"""
    payload = json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]


def table_sha(table: dict) -> str:
    """一张表的指纹：只取参与排名的内容（rows + 关键 meta），不含 as_of/生成时间。"""
    return content_sha({
        "id": table.get("category_id"),
        "rows": table.get("rows") or [],
        "metric": table.get("metric"),
        "n": len(table.get("rows") or []),
    })


class FetchState:
    """`index/fetch-state.json`：每张表的指纹 / as_of / 检查时间 / 失败记录。

    **派生状态**：删掉文件即回到「全部当新数据」，不影响任何产物正确性。
    """

    def __init__(self, path: Path, min_interval_days: float = 1.0) -> None:
        self.path = Path(path)
        self.min_interval = timedelta(days=min_interval_days)
        self.records: dict[str, dict] = {}
        self.dirty = False
        self.stats = {"unchanged": 0, "changed": 0, "skipped_interval": 0,
                      "cached_failure": 0, "new": 0}
        self.load()

    # ── 持久化 ──
    def load(self) -> None:
        try:
            doc = json.loads(self.path.read_text(encoding="utf-8"))
            self.records = doc.get("tables") or {}
            # **不要丢掉别的模块写的顶层键**（refresh_data 的 `sources` 也在这个文件里）
            self._extra = {k: v for k, v in doc.items()
                           if k not in ("tables", "note", "min_interval_days")}
        except Exception:  # noqa: BLE001
            self.records = {}
            self._extra = {}

    def save(self) -> None:
        if not self.dirty:
            return
        self.path.parent.mkdir(parents=True, exist_ok=True)
        doc = dict(getattr(self, "_extra", {}))
        doc.update({
            "note": "派生状态：可安全删除；删掉后所有表按『新数据』重新抓取",
            "min_interval_days": self.min_interval.total_seconds() / 86400,
            "tables": self.records,
        })
        self.path.write_text(json.dumps(doc, ensure_ascii=False, indent=1, sort_keys=True),
                             encoding="utf-8")
        self.dirty = False

    # ── 查询 ──
    def get(self, key: str) -> dict:
        return self.records.get(key) or {}

    def due(self, key: str, now: datetime | None = None) -> bool:
        """是否到了该重探的时间（`min_interval` 内不重探）。无记录 = due。"""
        rec = self.get(key)
        if not rec:
            return True
        last = rec.get("last_checked")
        if not last:
            return True
        try:
            t = datetime.fromisoformat(last)
        except ValueError:
            return True
        return (now or datetime.now(TZ)) - t >= self.min_interval

    def failure_active(self, key: str, now: datetime | None = None) -> bool:
        """L3：稳定失败在 `min_interval` 内不重试（到期后重探一次）。

        稳定性门槛：`LLM_RANK_L3_MIN_FAILURES`（默认 2，连续失败次数）。
        整体开关：`LLM_RANK_L3=0` 时无条件返回 False（保留 failure 记录但不跳过）。
        """
        if os.environ.get("LLM_RANK_L3", "1") == "0":
            return False
        rec = self.get(key)
        failure = rec.get("failure") or {}
        if not failure:
            return False
        try:
            min_failures = max(1, int(os.environ.get("LLM_RANK_L3_MIN_FAILURES", "2")))
        except ValueError:
            min_failures = 2
        if int(failure.get("count") or 0) < min_failures:
            return False
        if self.due(key, now):
            return False
        self.stats["cached_failure"] += 1
        return True

    # ── 记录 ──
    def note_unchanged(self, key: str, table: dict, now: datetime | None = None) -> None:
        """内容未变：**保留旧 as_of**（不把表重置成今天），只刷新检查时间。"""
        now = now or datetime.now(TZ)
        rec = self.records.setdefault(key, {})
        rec["last_checked"] = now.isoformat(timespec="seconds")
        rec["unchanged_count"] = int(rec.get("unchanged_count") or 0) + 1
        rec.pop("failure", None)
        rec.setdefault("as_of", (table.get("as_of") or "")[:10])
        self.stats["unchanged"] += 1
        self.dirty = True

    def note_changed(self, key: str, table: dict, now: datetime | None = None) -> bool:
        """内容变了（或首次见到）：记录新指纹与 as_of，返回 True 表示内容确实变了。"""
        now = now or datetime.now(TZ)
        sha = table_sha(table)
        rec = self.records.setdefault(key, {})
        existed = "sha" in rec
        changed = rec.get("sha") != sha
        rec["last_checked"] = now.isoformat(timespec="seconds")
        rec.pop("failure", None)
        if changed:
            rec["sha"] = sha
            rec["last_changed"] = now.isoformat(timespec="seconds")
            rec["as_of"] = (table.get("as_of") or "")[:10]
            rec["unchanged_count"] = 0
            self.stats["changed" if existed else "new"] += 1
        self.dirty = True
        return changed

    def note_skip(self, key: str) -> None:
        self.stats["skipped_interval"] += 1

    def note_failure(self, key: str, reason: str, now: datetime | None = None) -> None:
        now = now or datetime.now(TZ)
        rec = self.records.setdefault(key, {})
        prev = rec.get("failure") or {}
        rec["failure"] = {
            "reason": str(reason)[:200],
            "first_seen": prev.get("first_seen") or now.isoformat(timespec="seconds"),
            "last_seen": now.isoformat(timespec="seconds"),
            "count": int(prev.get("count") or 0) + 1,
        }
        rec["last_checked"] = now.isoformat(timespec="seconds")
        self.dirty = True

    def summary(self) -> str:
        s = self.stats
        return (f"新增 {s['new']} / 变化 {s['changed']} / 未变 {s['unchanged']} / "
                f"区间内跳过 {s['skipped_interval']} / 稳定失败跳过 {s['cached_failure']}")


def seed_state_from_raw(raw_files, state_path: Path, now: datetime | None = None,
                        only_missing: bool = True) -> int:
    """把现有 raw 的每张表指纹写进 `fetch_state`，作为**首跑基线**。

    为什么必须先做：首跑若无指纹，所有表都会被判「新数据」，`as_of` 会整体前移一次
    （例如 official 回填 lastModified 后又被抓取日覆盖）。先 seed → 首跑即判 unchanged。

    `only_missing=True`（默认）只补 state 里还没有指纹的表，不会覆盖已有进度。
    """
    state = FetchState(Path(state_path))
    n = 0
    for p in raw_files:
        try:
            doc = json.loads(Path(p).read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001, S112
            continue
        for tb in doc.get("tables") or []:
            key = tb.get("category_id")
            if not key:
                continue
            rec = state.records.setdefault(key, {})
            if only_missing and rec.get("sha"):
                continue
            rec["sha"] = table_sha(tb)
            rec["as_of"] = (tb.get("as_of") or "")[:10]
            n += 1
    state.dirty = True
    state.save()
    return n


def preserve_missing_tables(path: Path, tables: list[dict]) -> tuple[list[dict], list[str]]:
    """本次没返回的表（config / 数据集消失或抓取失败）→ 沿用上次快照（per-table）。

    与 `fetchers/fetch_lmarena.py` 的同类逻辑一致：粒度按 `category_id`，返回
    (合并后的表, 被沿用的 id 列表)，由调用方写 `degraded` 标记。
    """
    if not path.exists():
        return tables, []
    try:
        old = json.loads(path.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return tables, []
    have = {t.get("category_id") for t in tables}
    kept: list[dict] = []
    kept_ids: list[str] = []
    for t in old.get("tables") or []:
        cid = t.get("category_id")
        if cid in have:
            continue
        t = dict(t)
        t["notes"] = (t.get("notes") or "").rstrip("。") + \
            "｜本次抓取未返回该表，沿用上次快照（degraded）"
        kept.append(t)
        kept_ids.append(str(cid))
    return tables + kept, kept_ids


__all__ = [
    "TZ",
    "Budget",
    "FetchState",
    "KeyRing",
    "KeySlot",
    "content_sha",
    "is_quota_exceeded",
    "preserve_missing_tables",
    "read_named_key",
    "resolve_key_slots",
    "seed_state_from_raw",
    "table_sha",
]
