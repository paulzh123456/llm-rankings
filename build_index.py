# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""D2：从 raw/*.json 全量重建 SQLite 派生索引层（stdlib sqlite3，无重型依赖）。

定位：**派生索引**，不是第二真源。构建链（build_report / build_ui_data / task_defs）
仍直读 raw；本库只用于按模型查询、跨源匹配、运行历史等检索场景。`index/` 已 gitignore，
删库/删目录即完全回滚，可由 raw 一键重建。

用法：
  uv run build_index.py                       # 重建 index/llm-rankings.db（raw 未变则跳过）
  uv run build_index.py --force               # 强制重建
  uv run build_index.py --stats               # 打印统计
  uv run build_index.py --check               # 与 raw 对账（sources/tables/rows/models）
  uv run build_index.py --model "glm-4.5v"    # DB 查询 vs JSON 全表扫耗时对比
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sqlite3
import sys
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAW = HERE / "raw"
DB_PATH = HERE / "index" / "llm-rankings.db"
BUILDER_VERSION = "d2-1"
TZ = timezone(timedelta(hours=8))

if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
from model_norm import (
    BARE_ALIAS_APPROVED,
    norm_model,
    register_bare_param_aliases,
    register_date_bases,
)
from source_registry import BY_ID

DDL = """
PRAGMA foreign_keys = ON;
CREATE TABLE runs (
  run_id INTEGER PRIMARY KEY AUTOINCREMENT,
  run_at TEXT NOT NULL,
  raw_fingerprint TEXT NOT NULL,
  raw_files INTEGER NOT NULL,
  table_count INTEGER NOT NULL,
  row_count INTEGER NOT NULL,
  model_count INTEGER NOT NULL,
  duration_ms INTEGER NOT NULL,
  builder_version TEXT NOT NULL
);
CREATE TABLE sources (
  source_id TEXT PRIMARY KEY,
  title TEXT,
  short TEXT,
  vendor TEXT,
  raw_file TEXT NOT NULL,
  generated_at TEXT,
  table_count INTEGER NOT NULL,
  row_count INTEGER NOT NULL,
  failed_count INTEGER NOT NULL,
  degraded INTEGER NOT NULL
);
CREATE TABLE tables (
  category_id TEXT PRIMARY KEY,
  source_id TEXT NOT NULL REFERENCES sources(source_id),
  category_name TEXT,
  source_name TEXT,
  source_url TEXT,
  metric TEXT,
  as_of TEXT,
  row_count INTEGER NOT NULL,
  notes TEXT,
  raw_file TEXT NOT NULL
);
CREATE TABLE rows (
  row_id INTEGER PRIMARY KEY AUTOINCREMENT,
  table_id TEXT NOT NULL REFERENCES tables(category_id),
  source_id TEXT NOT NULL,
  rank INTEGER,
  model TEXT,
  organization TEXT,
  score REAL,
  model_id INTEGER REFERENCES models(id),
  norm_key TEXT,
  extra_json TEXT
);
CREATE TABLE models (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  display_name TEXT NOT NULL UNIQUE,
  norm_key TEXT NOT NULL,
  first_seen TEXT,
  last_seen TEXT,
  source_count INTEGER NOT NULL,
  table_count INTEGER NOT NULL,
  row_count INTEGER NOT NULL
);
CREATE INDEX idx_rows_norm ON rows(norm_key);
CREATE INDEX idx_rows_model ON rows(model_id);
CREATE INDEX idx_rows_table ON rows(table_id);
CREATE INDEX idx_tables_source ON tables(source_id);
CREATE INDEX idx_models_norm ON models(norm_key);
CREATE INDEX idx_models_name ON models(display_name);
"""


def _date10(v) -> str | None:
    s = str(v or "").strip().replace("/", "-")
    if len(s) >= 10:
        try:
            return date.fromisoformat(s[:10]).isoformat()
        except ValueError:
            return None
    return None


def raw_fingerprint(raw_dir: Path) -> str:
    """raw 全文件内容指纹：按文件名排序，逐文件 sha256；用于幂等跳过。"""
    h = hashlib.sha256()
    for p in sorted(raw_dir.glob("*.json")):
        h.update(p.name.encode("utf-8"))
        h.update(b"\0")
        h.update(p.read_bytes())
        h.update(b"\0")
    return h.hexdigest()


def load_raw(raw_dir: Path) -> list[dict]:
    docs = []
    for p in sorted(raw_dir.glob("*.json")):
        try:
            doc = json.loads(p.read_text(encoding="utf-8"))
        except Exception as exc:
            raise SystemExit(f"raw 解析失败 {p.name}: {exc}") from exc
        if not isinstance(doc, dict):
            raise SystemExit(f"raw 顶层不是对象: {p.name}")
        doc["_file"] = p.name
        docs.append(doc)
    return docs


def build_database(db_path: Path, raw_dir: Path = RAW, force: bool = False) -> dict:
    raw_dir = Path(raw_dir)
    db_path = Path(db_path)
    fingerprint = raw_fingerprint(raw_dir)
    if db_path.exists() and not force:
        try:
            con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
            last = con.execute(
                "SELECT raw_fingerprint FROM runs ORDER BY run_id DESC LIMIT 1").fetchone()
            con.close()
            if last and last[0] == fingerprint:
                stats = db_stats(db_path)
                stats["unchanged"] = True
                return stats
        except sqlite3.DatabaseError:
            pass  # 旧/坏库 → 重建

    docs = load_raw(raw_dir)
    # 旧库的 runs 是跨轮运行历史：重建时带进新库（数据面每次重建，日志只追加）。
    old_runs: list[tuple] = []
    if db_path.exists():
        try:
            old_con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
            old_runs = old_con.execute(
                "SELECT run_id, run_at, raw_fingerprint, raw_files, table_count, row_count, "
                "model_count, duration_ms, builder_version FROM runs ORDER BY run_id").fetchall()
            old_con.close()
        except sqlite3.DatabaseError:
            old_runs = []
    # 与 build_ui_data 一致：先登记「无日期 base」，否则小模型的日期后缀不会被剥。
    all_names = []
    alias_records = []
    for doc in docs:
        for t in doc.get("tables") or []:
            cid = str(t.get("category_id") or "")
            for r in t.get("rows") or []:
                name = str(r.get("model") or "").strip()
                if name:
                    all_names.append(name)
                    alias_records.append((name, cid))
    register_date_bases(all_names)
    register_bare_param_aliases(alias_records, approved=BARE_ALIAS_APPROVED)

    t0 = time.perf_counter()
    started = datetime.now(TZ).isoformat(timespec="seconds")
    tmp = db_path.with_suffix(db_path.suffix + ".tmp")
    db_path.parent.mkdir(parents=True, exist_ok=True)
    if tmp.exists():
        tmp.unlink()
    con = sqlite3.connect(tmp)
    try:
        con.executescript(DDL)
        total_tables = total_rows = 0

        # 第一遍：按 exact raw model 名汇总（models 表一行 = 一个原始模型名，
        # norm_key 作为跨源匹配列；这样与 QA 的「distinct raw 名」口径一致）。
        model_stats: dict[str, dict] = {}
        for doc in docs:
            gid = str(doc.get("group") or Path(doc["_file"]).stem)
            for t in doc.get("tables") or []:
                as_of = str(t.get("as_of") or "")[:10] or None
                for r in t.get("rows") or []:
                    name = str(r.get("model") or "").strip()
                    if not name:
                        continue
                    nk = norm_model(name)
                    if not nk:
                        continue
                    e = model_stats.setdefault(name, {
                        "norm": nk, "first": None, "last": None,
                        "sources": set(), "tables": set(), "rows": 0})
                    e["rows"] += 1
                    e["sources"].add(gid)
                    e["tables"].add(str(t.get("category_id") or ""))
                    d = _date10(as_of) or _date10(doc.get("generated_at"))
                    if d:
                        e["first"] = d if not e["first"] or d < e["first"] else e["first"]
                        e["last"] = d if not e["last"] or d > e["last"] else e["last"]

        # 第二遍：sources → models → tables → rows。
        for doc in docs:
            gid = str(doc.get("group") or Path(doc["_file"]).stem)
            spec = BY_ID.get(gid)
            tables = doc.get("tables") or []
            source_rows = sum(len(t.get("rows") or []) for t in tables)
            con.execute(
                "INSERT INTO sources(source_id, title, short, vendor, raw_file, generated_at, "
                "table_count, row_count, failed_count, degraded) VALUES (?,?,?,?,?,?,?,?,?,?)",
                (gid, spec.ui_title if spec else gid, spec.short if spec else None,
                 spec.vendor if spec else None, doc["_file"], doc.get("generated_at"),
                 len(tables), source_rows, len(doc.get("failed_sources") or []),
                 1 if doc.get("degraded") else 0))

        model_ids: dict[str, int] = {}
        for name in sorted(model_stats):
            e = model_stats[name]
            cur = con.execute(
                "INSERT INTO models(display_name, norm_key, first_seen, last_seen, "
                "source_count, table_count, row_count) VALUES (?,?,?,?,?,?,?)",
                (name, e["norm"], e["first"], e["last"],
                 len(e["sources"]), len(e["tables"]), e["rows"]))
            model_ids[name] = int(cur.lastrowid)

        for doc in docs:
            gid = str(doc.get("group") or Path(doc["_file"]).stem)
            for t in doc.get("tables") or []:
                cid = str(t.get("category_id") or "").strip()
                if not cid:
                    continue
                rows = t.get("rows") or []
                total_rows += len(rows)
                total_tables += 1
                as_of = str(t.get("as_of") or "")[:10] or None
                con.execute(
                    "INSERT INTO tables(category_id, source_id, category_name, source_name, "
                    "source_url, metric, as_of, row_count, notes, raw_file) "
                    "VALUES (?,?,?,?,?,?,?,?,?,?)",
                    (cid, gid, t.get("category_name"), t.get("source_name"), t.get("source_url"),
                     t.get("metric"), as_of, len(rows), t.get("notes"), doc["_file"]))
                for r in rows:
                    name = str(r.get("model") or "").strip()
                    nk = norm_model(name) if name else ""
                    con.execute(
                        "INSERT INTO rows(table_id, source_id, rank, model, organization, score, "
                        "model_id, norm_key, extra_json) VALUES (?,?,?,?,?,?,?,?,?)",
                        (cid, gid, r.get("rank"), name, r.get("organization"),
                         r.get("score") if isinstance(r.get("score"), (int, float)) else None,
                         model_ids.get(name), nk or None,
                         json.dumps(r.get("extra") or {}, ensure_ascii=False, sort_keys=True)))

        duration_ms = int((time.perf_counter() - t0) * 1000)
        for r in old_runs:
            con.execute(
                "INSERT INTO runs(run_id, run_at, raw_fingerprint, raw_files, table_count, "
                "row_count, model_count, duration_ms, builder_version) "
                "VALUES (?,?,?,?,?,?,?,?,?)", r)
        con.execute(
            "INSERT INTO runs(run_at, raw_fingerprint, raw_files, table_count, row_count, "
            "model_count, duration_ms, builder_version) VALUES (?,?,?,?,?,?,?,?)",
            (started, fingerprint, len(docs), total_tables, total_rows, len(model_stats),
             duration_ms, BUILDER_VERSION))
        con.commit()
    finally:
        con.close()
    os.replace(tmp, db_path)
    stats = db_stats(db_path)
    stats["unchanged"] = False
    return stats


def db_stats(db_path: Path) -> dict:
    if not Path(db_path).is_file():
        raise SystemExit(f"数据库不存在：{db_path}（先运行 uv run build_index.py）")
    con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    try:
        out = {}
        for name in ("sources", "tables", "rows", "models", "runs"):
            out[name] = con.execute(f"SELECT COUNT(*) FROM {name}").fetchone()[0]
        return out
    finally:
        con.close()


def raw_stats(raw_dir: Path = RAW) -> dict:
    docs = load_raw(raw_dir)
    table_count = row_count = 0
    names = set()
    for doc in docs:
        for t in doc.get("tables") or []:
            table_count += 1
            rows = t.get("rows") or []
            row_count += len(rows)
            names.update(str(r.get("model") or "").strip() for r in rows if r.get("model"))
    return {"sources": len(docs), "tables": table_count, "rows": row_count,
            "models": len(names)}


def check(db_path: Path, raw_dir: Path = RAW) -> int:
    want = raw_stats(raw_dir)
    have = db_stats(db_path)
    print("对账：")
    ok = True
    for k in ("sources", "tables", "rows", "models"):
        flag = "OK" if have[k] == want[k] else "FAIL"
        if flag == "FAIL":
            ok = False
        print(f"  {k:8s} raw={want[k]:>7}  db={have[k]:>7}  {flag}")
    print(f"  runs     db={have['runs']}（仅运行历史，不对账 raw）")
    return 0 if ok else 1


def query_model(db_path: Path, query: str, raw_dir: Path = RAW) -> int:
    if not Path(db_path).is_file():
        raise SystemExit(f"数据库不存在：{db_path}（先运行 uv run build_index.py）")
    docs = []
    names = []
    alias_records = []
    for p in sorted(Path(raw_dir).glob("*.json")):
        doc = json.loads(p.read_text(encoding="utf-8"))
        docs.append(doc)
        for t in doc.get("tables") or []:
            cid = str(t.get("category_id") or "")
            for r in t.get("rows") or []:
                name = str(r.get("model") or "").strip()
                if name:
                    names.append(name)
                    alias_records.append((name, cid))
    register_date_bases(names)
    register_bare_param_aliases(alias_records, approved=BARE_ALIAS_APPROVED)
    nk = norm_model(query)
    con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    try:
        t0 = time.perf_counter()
        row = con.execute(
            "SELECT id, display_name, norm_key, first_seen, last_seen, source_count, "
            "table_count, row_count FROM models WHERE display_name = ?", (query,)).fetchone()
        if row is None:
            row = con.execute(
                "SELECT id, display_name, norm_key, first_seen, last_seen, source_count, "
                "table_count, row_count FROM models WHERE norm_key = ? "
                "ORDER BY row_count DESC, display_name LIMIT 1", (nk,)).fetchone()
        if row is None:
            row = con.execute(
                "SELECT id, display_name, norm_key, first_seen, last_seen, source_count, "
                "table_count, row_count FROM models WHERE norm_key LIKE ? "
                "ORDER BY row_count DESC, display_name LIMIT 1", (f"%{nk}%",)).fetchone()
        db_ms = (time.perf_counter() - t0) * 1000

        t1 = time.perf_counter()
        hits = 0
        seen: set[str] = set()
        for doc in docs:
            for t in doc.get("tables") or []:
                for r in t.get("rows") or []:
                    name = str(r.get("model") or "").strip()
                    if name and (name == query or norm_model(name) == nk):
                        hits += 1
                        seen.add(name)
        json_ms = (time.perf_counter() - t1) * 1000

        print(f"模型查询：{query!r} → norm_key={nk}")
        if row:
            print(f"  DB: {row[1]} | norm_key={row[2]} first_seen={row[3]} last_seen={row[4]} "
                  f"source_count={row[5]} table_count={row[6]} row_count={row[7]}")
        else:
            print("  DB: 未找到")
        print(f"  耗时：DB {db_ms:.2f} ms vs JSON 全表扫 {json_ms:.2f} ms "
              f"（{json_ms / max(db_ms, 0.01):.1f}×）")
        print(f"  JSON 命中行 {hits} 条 / 原始名 {len(seen)} 个")
        return 0 if row else 1
    finally:
        con.close()


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="llm-rankings SQLite 派生索引（D2）")
    ap.add_argument("--db", default="", help=f"数据库路径（默认 {DB_PATH}）")
    ap.add_argument("--raw", default="", help=f"raw 目录（默认 {RAW}）")
    ap.add_argument("--force", action="store_true", help="raw 指纹未变也强制重建")
    ap.add_argument("--stats", action="store_true", help="只打印库统计")
    ap.add_argument("--check", action="store_true", help="raw 对账（sources/tables/rows/models）")
    ap.add_argument("--model", default="", help="按模型名查询并对比 JSON 全表扫耗时")
    args = ap.parse_args(argv)
    db_path = Path(args.db) if args.db else DB_PATH
    raw_dir = Path(args.raw) if args.raw else RAW

    if args.stats:
        stats = db_stats(db_path)
        print("SQLite 派生索引：", json.dumps(stats, ensure_ascii=False))
        return 0
    if args.check:
        return check(db_path, raw_dir)
    if args.model:
        return query_model(db_path, args.model, raw_dir)

    stats = build_database(db_path, raw_dir, force=args.force)
    label = "（raw 未变，跳过重建）" if stats.get("unchanged") else ""
    print(f"SQLite 派生索引{label}：sources={stats['sources']} tables={stats['tables']} "
          f"rows={stats['rows']} models={stats['models']} runs={stats['runs']} → {db_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
