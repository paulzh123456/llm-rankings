<div align="center">

# LLM Capability Leaderboard

### Four data sources, one bilingual leaderboard

**Hugging Face · LLM Stats · OpenRouter · Artificial Analysis**, aggregated in one place — **334 boards / 42,256 rows** of full data, a bilingual UI, dropdown filters + multi-source comparison + one-click update.<br>
Each source has its own convention and units — **comparing across sources** is what tells you which model is genuinely strong on the same benchmark.

[📊 UI](ui/index.html) · [Report (模型能力排行榜-Top30.md)](模型能力排行榜-Top30.md) · [Task scenarios (任务场景.md)](任务场景.md) · [Routing (任务派工速查表.md)](任务派工速查表.md) · [Repository](https://github.com/paulzh123456/llm-rankings)

> The `Top30` in the report filename is a **legacy name**; the report covers the **full boards**, not only a Top30 slice.

**English** (this page) · [简体中文](README.md)

</div>

<br>

## Is it for you?

Model capability rankings live in four different places: HF official benchmarks and LMArena (human preference), LLM Stats (cross-board aggregate + single-benchmark measurements), OpenRouter (price catalog + aggregated third-party evaluations), Artificial Analysis (indices and performance). Their conventions, units and coverage all differ, so any single source is a partial view.

- **Four sources plus same-benchmark cross-validation**: 15 same-benchmark HF × LLM Stats pairs get a Spearman ρ — matching ranks on the same benchmark mean the result is trustworthy; differing ranks across conventions (preference / cross-board aggregate / price and design Elo) mean a convention difference, not a data error.
- **The time window is a view, not a deletion**: 3 months by default (table-level `as_of` filter); `raw/`, `csv/` and `tables[]` always stay full. Boards outside the window are counted, folded and listed in the report appendix — never silently dropped.
- **One-click refresh**: one button in the top right, or `uv run refresh_data.py`. Groups not yet due are skipped by their real source cadence; a group that failed once is always re-probed, and only two consecutive failures let it be skipped within its interval.
- **Bilingual, same conventions**: both language versions share one dataset and one set of terms (the English wording of buttons and labels matches the UI i18n exactly); switch with the segmented control in the top right.

It is for you if you compare model capability across several sources, want to check who is really strong on the same benchmark, or track how boards move over time. If you only want a snapshot from one source, their own site is enough.

> **Data scope**: `raw/` and `csv/` keep the **full** leaderboards from the sources (fetchers do not cap rows by default); the report and UI show the top 30 per board by default, with a "Top10 / Top30 / All" selector for everything.
> **Pluggable architecture (ADR-001)**: `source_registry.py` is the single source of truth for the group list — adding a data source = one registry entry + one fetcher, nothing else changes.
> **Same source is not cross-validation**: AA and the `openrouter_aa_*` three indices embedded in OpenRouter come from the same source and do not constitute independent cross-validation.

## Quick start

**1 · Run the UI.** Clone and start the local server:

```powershell
git clone https://github.com/paulzh123456/llm-rankings
cd llm-rankings
uv run ui/serve_ui.py          # open http://127.0.0.1:8765
```

You can also open `ui/index.html` directly (`file://` static mode: data and charts all work; one-click updates need the local server).

**2 · Use it.** Pick a time window in the top bar (1 / 3 / 6 / 12 months / All + custom), switch language top right (中文 | EN), then work through the six tabs: Capability / Task / Routing / Source / Model / Overview. Shortcuts: `1`–`6` switch tabs, `/` focus filter, `U` open update.

**3 · Refresh the data.**

```powershell
uv run refresh_data.py         # re-fetch 5 fetch units + rebuild every derived file
```

Idempotent restart (stop old → start with file redirection → health check, safe to re-run): `pwsh -File .\restart_ui.ps1`.

## How it fits together

```
raw/*.json (9 groups of full source data, provenance layer, do not hand-edit)
  └→ build_ui_data.py     → ui/data.js (UI data: full combined boards for 50 scenarios + multi-source recompute)
  └→ build_report.py      → 模型能力排行榜-Top30.md + csv/ (one full CSV per each of 334 boards + all-rankings.csv)
  └→ build_routing.py     → 任务派工速查表.md
  └→ build_task_matrix.py → 任务场景.md
  └→ build_index.py       → index/llm-rankings.db (SQLite derived index, read-only, delete to roll back)
```

`uv run ui/serve_ui.py` serves on loopback (default 8765): static hosting + the one-click update API (binds `127.0.0.1` only, validates Host/Origin, runs only the fixed pipeline commands). The cloud publishes the same app through Docker in **public read-only** mode (see "Public read-only mode").

```
llm-rankings/
├── ui/index.html          # single-file UI (zero external deps, works offline)
├── source_registry.py     # ★data source registry (single source of truth for the group list)
├── fetchers/              # per-group fetch scripts (PEP 723, each runs via uv run)
├── refresh_data.py        # one-click update pipeline (concurrent fetch units)
├── build_*.py             # report / routing / task scenarios / UI data / SQLite index
├── task_defs.py / task_routes.py   # ★single source of truth for task scenarios (50) and routing (40)
├── en_labels.py           # ★single source of truth for EN fields (incl. "non-empty and CJK-free" asserts)
├── raw/                   # provenance layer (9 JSON files, do not hand-edit)
├── csv/                   # 334 full CSVs (gitignored, rebuildable)
└── ui/data/               # --split cloud chunks (gitignored, rebuildable)
```

## What it does

### 📊 Capability

Three dropdowns: **Group** (9 groups) → **Board** (334 boards, keyword filter) → **Rows shown** (Top10 / 30 / All). Rank bar chart + full table, with metric, date, source and definition notes on each board; ⚠️ stale (over 180 days), #1 and #2 CI overlap, lower-is-better, self-reported-unaudited flags; Export CSV, Copy link.

### 🎯 Task

**50 task scenarios** (searchable) → a combined ranking: **full rows** from every relevant board count, only models on **≥2 boards** qualify, ranked by average rank; the top 30 are shown by default (Top10 / All also available), and each board's evidence is clickable. Models that stand out on a single board but miss the gate are listed separately and do not enter the ranking.

### 🧭 Routing

**40 routing scenarios** → recommended / 2nd / 3rd model + data date + Signal (objective / preference / mixed) + notes; filter by Signal, keyword search, Export CSV.

### 🔀 Source

**Multi-source Comparison**: Hugging Face × LLM Stats × OpenRouter × Artificial Analysis — four-source **coverage** (HF 2,017 / LLM Stats 403 / OpenRouter 375 / AA 485 models; 306 on ≥2 sources, 117 on three, 39 on all four) + **15 same-benchmark HF × LLM Stats pairs** with Spearman ρ + per-model rank comparison (Δ rank) + a cross-source side-by-side attribute table (prices, AA indices, context, each source's original name). OR and AA are shown side by side and never enter ρ.

### 🔍 Model

Type a model name (**3,478 raw names → 2,670 normalized identities**, fuzzy and cross-source normalized matching) → board counts, top-3/top-10 hits, average rank, per-board performance; compare **4–6 models side by side** (metrics as rows, models as columns, frozen header row, vertical scroll).

### ℹ️ Overview

Scale, the 9-group distribution, leaders by capability, source list (with attribution), definitions and comparability, update log. Click any model name for its profile.

## The four data sources

| Group | Source | Boards | Rows |
|---|---|---:|---:|
| 0. HF Official Benchmarks | Hugging Face | 60 | 1,487 |
| 1. Text Chat & Knowledge Reasoning | LMArena (HF) | 98 | 27,466 |
| 2. Multimodal Understanding & Generation | LMArena (HF) | 47 | 4,102 |
| 3. Code & Software Engineering | HF | 10 | 557 |
| 4. Speech Recognition & Synthesis | HF (snapshot) | 3 | 90 |
| 5. Embedding, Retrieval & Other Specialized | HF | 5 | 879 |
| 6. LLM Stats | LLM Stats | 70 | 3,810 |
| 7. OpenRouter | OpenRouter | 32 | 1,868 |
| 8. Artificial Analysis (free tier) | AA | 9 | 1,997 |
| **Total** | **four sources, 9 groups** | **334** | **42,256** |

Credentials resolve from environment variables / `AI-settings/secrets/secrets.env` (**no plaintext in this project**; output shows only "origin + length"). Multiple key slots fall back **only on a 429 quota error**; 401/403/5xx never fall back and are never masked. AA data is attributed on the Overview page per the official terms.

## Command reference

| Command | Purpose |
|---|---|
| `uv run ui/serve_ui.py [--open] [--port N]` | Local server (default 8765) |
| `uv run refresh_data.py [--all] [--groups X] [--no-fetch] [--window-months N]` | One-click update (5 units / all / one group / rebuild only / given window) |
| `uv run build_ui_data.py [--split]` | UI data (full / cloud chunks) |
| `uv run build_report.py [--check] [--window-months N]` | Report + CSV (`--check` validates only) |
| `uv run build_routing.py` / `build_task_matrix.py` | Routing quick-reference / combined task boards |
| `uv run task_defs.py --verify` | Three-way consistency check for task scenarios (md ↔ data.json ↔ recompute) |
| `uv run build_index.py [--check] [--stats]` | SQLite derived index and reconciliation |
| `uv run selfcheck.py` | Self-check, 10 items (schema/row counts/identities/task scenarios/artifact structure), must be 10/10 |
| `uv run fetchers/fetch_llmstats.py` | Re-fetch LLM Stats (`--transport mcp` / `--resume` / `--dry-run`) |
| `uv run fetchers/fetch_openrouter.py` / `fetch_artificialanalysis.py` | Re-fetch OpenRouter / the AA free tier |

## Environment variables

| Variable | Effect |
|---|---|
| `LLM_RANK_FORCE_FETCH=1` | Bypass the minimum re-fetch interval and force a fetch |
| `LLM_RANK_L3=0` | Disable the stable-failure gate (skip only after two consecutive failures) |
| `LLM_RANK_L3_MIN_FAILURES=N` | Adjust that threshold (default 2) |
| `PUBLIC_READONLY=1` | Public read-only mode (write endpoints 404, static allowlist, slim ping) |
| `PUBLIC_HOSTS=h1,h2` | Append to the Host allowlist (needed for the Funnel's own domain) |

## Time window (effective basis)

**3 months** by default, filtered at **table level by `as_of`**; undated boards are excluded and counted inside the window and come back with "All". The window is a **derived view** — `raw/`, `csv/` and `tables[]` always stay full, and out-of-window boards are listed one by one in report appendix C. Current 3-month window: **299 boards in the effective basis / 35 outside** (refreshed 2026-11-30).

## FAQ

- **Can I compare two boards?** No. Arena Score, WER, pass@1, Elo, MTEB mean, TrueSkill and AA indices are different units. What is comparable is **two sources on the same benchmark** (the HF × LLM Stats pairs with ρ).
- **What does "Top30" mean?** The report and UI show the top 30 per board by default; the UI can switch to Top10 / All, and `raw/`/`csv/` always hold the full data.
- **A group shows "skipped: unchanged within min_interval"?** Expected: its minimum re-fetch interval has not passed. Force it with `--force` or `LLM_RANK_FORCE_FETCH=1`.
- **Why can't the cloud instance update data?** Public read-only mode is fail-closed on writes: `POST /api/update` returns 404 and the Refresh data button is hidden; updates = generate locally → publish a new image.
- **Can LLM Stats / AA refresh automatically?** Yes, through API keys (free tiers). The speech group is a snapshot (the upstream exposes no static data file).

## Known limitations

- **Cross-source matching is heuristic**: five-part normalized identity (base / date / params / reasoning tier / packaging); same-name different-version models may mismatch, and the Source tab shows each source's original name for manual checking.
- **LLM Stats**: 403 models, narrow coverage; all single-benchmark scores are self-reported and not independently audited; combined boards are TrueSkill aggregates and not numerically comparable to single-benchmark scores.
- **AA free tier**: 485 models, not the full catalog; sparse upstream coverage (`aa_intelligence` only 158/485 non-null); the coding/agentic indices are officially discontinued and constant null; same source as `openrouter_aa_*`, so no independent cross-validation.
- **Some HF boards have stopped updating** (BigCodeBench 2025-04, Big Code Models 2024-11, OpenVLM 2025-04, …).

## Public read-only mode

`PUBLIC_READONLY=1` + `PUBLIC_HOSTS`: write endpoints always 404, static files switch to a forward allowlist (`index.html`/`data.js`/`data.json`/`preview/*.png`/`data/rows/*.js`), ping shrinks, and responses add `nosniff` + `no-referrer`. With neither variable set, behavior matches the local setup item for item (the regression red line). The compose file mounts no bind mount and passes no key env; `.dockerignore` excludes `.env`/`secrets.env`/`*.key`/`archive/`/`csv/`.

## Repository

https://github.com/paulzh123456/llm-rankings (`main`). In git: source, README, the `raw/` provenance layer, the three Markdown deliverables, `ui/index.html`/`serve_ui.py`/`preview/`. Not in git (regenerable): `csv/`, `ui/data.js`/`data.json`/`data/`, `index/`, `archive/`.

```powershell
git log --oneline --decorate    # history
git reset --hard <tag>          # back to a frozen baseline
```
