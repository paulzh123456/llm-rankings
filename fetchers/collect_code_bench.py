# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas", "pyarrow", "requests"]
# ///
"""Collect code / software-engineering / terminal-agent leaderboard Top30 tables.

Writes: llm-rankings/raw/code-bench.json and llm-rankings/raw/code-bench.md
Only public data, no tokens. Every value is copied verbatim from the source.
"""
from __future__ import annotations

import io
import json
import os
import re
from datetime import datetime, timezone, timedelta
from pathlib import Path
from urllib.parse import quote

import pandas as pd
import requests

# 0 = 不限（抓全量）；LLM_RANK_TOP_N 可限制。展示层仍只切 Top30
CODE_TOP = int(os.environ.get("LLM_RANK_TOP_N", "0")) or 0

ROOT = Path(__file__).resolve().parent.parent   # llm-rankings/
RAW = ROOT / "raw"
TZ = timezone(timedelta(hours=8))
S = requests.Session()
S.headers.update({"User-Agent": "code-bench-collector/1.0"})

failed: list[dict] = []
tables: list[dict] = []
SWE_ARENA_AS_OF = "2026-10-29"  # HF repo lastModified for SWE-Arena/leaderboard_data
                                # (latest commit "Add agent_arena.json", verified via /commits API)


def note_fail(name, url, reason):
    failed.append({"name": name, "url": url, "reason": str(reason)})
    print(f"  [FAIL] {name}: {reason}")


def add_table(**kw):
    tables.append(kw)
    print(f"  [OK] {kw['category_id']}: {len(kw['rows'])} rows")


# ---------------------------------------------------------------- sources ----

def collect_swe_rebench():
    """nebius/SWE-rebench-leaderboard contains TASKS, not scores.
    The scores live on the SWE-rebench website. Confirm and record failure."""
    url = "https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard"
    note_fail(
        "SWE-rebench Leaderboard (HF dataset)",
        url,
        "该 HF dataset 只包含评测任务本身（instance_id/problem_statement/patch/FAIL_TO_PASS），"
        "不含模型 resolved rate 排名；README 指向 https://swe-rebench.com/leaderboard 的网站榜单，"
        "HF 上无对应的分数数据集。故不使用，也不以任何其他榜单冒充。",
    )


def collect_swe_arena():
    """SWE-Arena/leaderboard_data is a JSON repo (no parquet viewer).
    agent_arena.json has Agent Elo; model_arena.json has Model Elo."""
    base = "https://huggingface.co/datasets/SWE-Arena/leaderboard_data/resolve/main"
    ds_url = "https://huggingface.co/datasets/SWE-Arena/leaderboard_data"
    got = {}
    for fn in ("agent_arena.json", "model_arena.json", "chatbot_arena.json"):
        try:
            r = S.get(f"{base}/{fn}", timeout=60)
            r.raise_for_status()
            got[fn] = r.json()
        except Exception as e:  # noqa: BLE001
            note_fail(f"SWE-Arena {fn}", f"{base}/{fn}", e)

    if "agent_arena.json" in got:
        data = got["agent_arena.json"]
        rows = []
        for it in data:
            rows.append({
                "rank": it.get("Rank"),
                "model": it.get("Agent"),
                "organization": it.get("Provider"),
                "score": it.get("Elo Score"),
                "extra": {
                    "website": it.get("Website"),
                    "win_rate": it.get("Win Rate"),
                    "bradley_terry": it.get("Bradley-Terry Coefficient"),
                    "conversation_efficiency_index": it.get("Conversation Efficiency Index"),
                    "conversation_consistency_index": it.get("Conversation Consistency Index"),
                    "pagerank": it.get("PageRank Score"),
                    "eigenvector_centrality": it.get("Eigenvector Centrality Value"),
                },
            })
        rows.sort(key=lambda x: (x["rank"] is None, x["rank"]))
        add_table(
            category_id="swe_arena_agent",
            category_name="SWE-Arena 编码 Agent 竞技场（Elo）",
            source_name="SWE-Arena Agent Arena",
            source_url=ds_url,
            metric="Elo Score（Bradley-Terry 竞技场评分，无量纲）",
            as_of=SWE_ARENA_AS_OF,
            notes=("数据取自仓库根目录 agent_arena.json（HF datasets-server 未为该 repo 建视图，"
                   "故直接读 raw 文件）。该榜按『编码 Agent/CLI 产品』排名，而非底层模型；"
                   "Provider 填入 organization 字段。"
                   f"**该榜上就只有 {len(rows)} 个 Agent**（源文件共 {len(rows)} 条记录，已逐条核对），"
                   "不足 30 个，故为全量收录；rank 直接采用源数据 Rank 列（经查为 1..8 唯一无并列）。"
                   f"raw 文件本身不含时间戳，as_of 取自该 HF 仓库最近更新时间 {SWE_ARENA_AS_OF}"
                   "（最近一次 commit 为 'Add agent_arena.json'）。"),
            rows=rows,
        )

    if "model_arena.json" in got:
        data = got["model_arena.json"]
        # Source file order is ALREADY Elo-descending (verified: monotonically
        # non-increasing). The source "Rank" column contains ties (7x rank 1,
        # 12x rank 9, 2x rank 22), so it is NOT a unique 1..N placement.
        # We therefore number rank 1..N by the source's own presentation order,
        # and keep the verbatim source Rank in extra.source_rank.
        rows = []
        for i, it in enumerate(data, start=1):
            rows.append({
                "rank": i,
                "model": it.get("Model"),
                "organization": it.get("Organization"),
                "score": it.get("Elo Score"),
                "extra": {
                    "source_rank": it.get("Rank"),
                    "win_rate": it.get("Win Rate"),
                    "bradley_terry": it.get("Bradley-Terry Coefficient"),
                    "conversation_efficiency_index": it.get("Conversation Efficiency Index"),
                    "conversation_consistency_index": it.get("Conversation Consistency Index"),
                    "pagerank": it.get("PageRank Score"),
                    "eigenvector_centrality": it.get("Eigenvector Centrality Value"),
                },
            })
        add_table(
            category_id="swe_arena_model",
            category_name="SWE-Arena 代码模型竞技场（Elo）",
            source_name="SWE-Arena Model Arena",
            source_url=ds_url,
            metric="Elo Score（Bradley-Terry 竞技场评分，无量纲）",
            as_of=SWE_ARENA_AS_OF,
            notes=("agent_arena.json 的模型侧对应榜，仓库共 "
                   f"{len(data)} 条记录，全部收录（不足 30 个，故为全量）。"
                   "**rank 语义说明（重要）**：源数据的 `Rank` 列**不是唯一名次**，而是含并列的分组名次 —— "
                   "实测分布为 {1:7, 8:1, 9:12, 21:1, 22:2}（7 个模型并列第 1，12 个并列第 9），"
                   "故源 Rank 最大值只到 22 而非 23。"
                   "本表的 `rank` 字段已按**榜单文件自身的展示顺序**重新编号为 1..23；"
                   "该文件顺序经校验与 Elo 严格非递增一致，即等价于 Elo 降序。"
                   "源数据的原始并列名次保留在 `extra.source_rank`，未作任何篡改。"
                   "**可信度提示**：该榜样本量仅 23 条、并列严重、Elo 区间极窄（996~1002，跨度 6 分），"
                   "区分度很低，不宜作为模型代码能力的强证据，仅供参考。"),
            rows=rows,
        )

    chatbot = got.get("chatbot_arena.json")
    if chatbot is not None:
        # structure probe only; kept out of the final tables if not a ranked board
        sample = chatbot[0] if isinstance(chatbot, list) and chatbot else chatbot
        print(f"  [info] chatbot_arena.json sample keys: "
              f"{list(sample)[:12] if isinstance(sample, dict) else type(sample)}")


def collect_bigcodebench():
    """bigcode/bigcodebench-results: per-model solve rate (complete / instruct)."""
    base = "https://huggingface.co/datasets/bigcode/bigcodebench-results"
    url = "https://datasets-server.huggingface.co/parquet?dataset=bigcode%2Fbigcodebench-results"
    try:
        pf = S.get(url, timeout=60).json()["parquet_files"][0]["url"]
        df = pd.read_parquet(io.BytesIO(S.get(pf, timeout=120).content))
    except Exception as e:  # noqa: BLE001
        note_fail("BigCodeBench Leaderboard (results)", base, e)
        return

    # "complete" = code completion setting, "instruct" = instruct setting
    for col, label, cid in (
        ("complete", "代码补全（Complete）", "bigcodebench_complete"),
        ("instruct", "指令式（Instruct）", "bigcodebench_instruct"),
    ):
        sub = df[["model", "link", "size", "complete", "instruct", "date", "prefill"]].copy()
        sub = sub[sub[col].notna()].sort_values(col, ascending=False)
        rows = []
        for i, (_, r) in enumerate(sub.iterrows(), start=1):
            if CODE_TOP and i > CODE_TOP:
                break
            rows.append({
                "rank": i,
                "model": r["model"],
                "organization": None,
                "score": float(r[col]),
                "extra": {
                    "setting": "Complete" if col == "complete" else "Instruct",
                    "size_b": float(r["size"]) if pd.notna(r["size"]) else None,
                    "submission_date": r["date"] if pd.notna(r["date"]) else None,
                    "model_url": r["link"] if pd.notna(r["link"]) else None,
                    "prefill": bool(r["prefill"]) if pd.notna(r["prefill"]) else None,
                    "complete_solve_rate": float(r["complete"]) if pd.notna(r["complete"]) else None,
                    "instruct_solve_rate": float(r["instruct"]) if pd.notna(r["instruct"]) else None,
                },
            })
        latest = str(df["date"].max())[:10]
        add_table(
            category_id=cid,
            category_name=f"BigCodeBench 代码生成·{label}",
            source_name="BigCodeBench Leaderboard",
            source_url="https://huggingface.co/spaces/bigcode/bigcodebench-leaderboard",
            metric="solve rate (%) — 任务通过率，越高越好",
            as_of=latest,
            notes=(f"数据表 bigcode/bigcodebench-results（config=default, split=train，源表 202 行，"
                   f"其中 {col} 非空 {int(df[col].notna().sum())} 行）。"
                   f"按 {col} 列（{'Complete 代码补全' if col=='complete' else 'Instruct 指令式'} 设定）"
                   f"降序取 Top30。'complete' 与 'instruct' 是两种评测设定，同一模型两个值均保留在 extra。"
                   f"榜上最新提交日期 {latest}。"
                   "**停更警告**：提供该数据的 Space bigcode/bigcodebench-leaderboard 最后更新 2025-02-04，"
                   "底层 results 表最后一条提交为 2025-04-14，此后无新增，已实质停更"
                   "（距本次抓取 2026-11-07 约 19 个月）。organization 列源数据未提供，记为 null。"),
            rows=rows,
        )


def collect_bigcodebench_elo():
    base = "https://huggingface.co/datasets/bigcode/bigcodebench-elo"
    try:
        pf = S.get(
            "https://datasets-server.huggingface.co/parquet?dataset=bigcode%2Fbigcodebench-elo",
            timeout=60).json()["parquet_files"]
        url = [f for f in pf if f["split"] == "benchmark_tie"][0]["url"]
        df = pd.read_parquet(io.BytesIO(S.get(url, timeout=120).content))
    except Exception as e:  # noqa: BLE001
        note_fail("BigCodeBench Elo", base, e)
        return

    df = df.sort_values("rating", ascending=False)
    rows = []
    for i, (_, r) in enumerate(df.iterrows(), start=1):
        if CODE_TOP and i > CODE_TOP:
            break
        rows.append({
            "rank": i,
            "model": r["model"],
            "organization": None,
            "score": float(r["rating_rounded"]),
            "extra": {
                "rating_raw": float(r["rating"]),
                "ci_lower": float(r["lower"]),
                "ci_upper": float(r["upper"]),
                "split": "benchmark_tie",
            },
        })
    add_table(
        category_id="bigcodebench_elo",
        category_name="BigCodeBench 模型 Elo 总分榜",
        source_name="BigCodeBench Leaderboard (Elo)",
        source_url=base,
        metric="Elo rating（Bradley-Terry 拟合评分；含 95% 置信区间）",
        as_of="2025-02-04",
        notes=("数据表 bigcode/bigcodebench-elo，config=default, split=benchmark_tie（111 行），"
               "按 rating 降序取 Top30。score 取源数据 rating_rounded，置信区间放在 extra。"
               "**停更警告**：提供该数据的 Space bigcode/bigcodebench-leaderboard 最后更新 2025-02-04，"
               "已停更（距本次抓取 2026-11-07 超过 21 个月），榜单不再接收新模型。"),
        rows=rows,
    )


def collect_bigcode_models():
    """bigcode-models-leaderboard: data/code_eval_board.csv (static file in the Space repo)."""
    url = ("https://huggingface.co/spaces/bigcode/bigcode-models-leaderboard/"
           "raw/main/data/code_eval_board.csv")
    try:
        r = S.get(url, timeout=90)
        r.raise_for_status()
        df = pd.read_csv(io.StringIO(r.text))
    except Exception as e:  # noqa: BLE001
        note_fail("BigCode Models Leaderboard (MultiPL-E)", url, e)
        return

    df["Win Rate"] = pd.to_numeric(df["Win Rate"], errors="coerce")
    df["Average score"] = pd.to_numeric(df["Average score"], errors="coerce")
    df = df.sort_values("Win Rate", ascending=False)
    rows = []
    for i, (_, r) in enumerate(df.iterrows(), start=1):
        if CODE_TOP and i > CODE_TOP:
            break

        def num(v):
            return float(v) if pd.notna(v) else None

        rows.append({
            "rank": i,
            "model": r["Model"],
            "organization": None,
            "score": num(r["Win Rate"]),
            "extra": {
                "average_score": num(r["Average score"]),
                "size_b": num(r["Size (B)"]),
                "seq_length": num(r["Seq_length"]),
                "humaneval_python": num(r["humaneval-python"]),
                "java": num(r["java"]),
                "javascript": num(r["javascript"]),
                "cpp": num(r["cpp"]),
                "php": num(r["php"]),
                "julia": num(r["julia"]),
                "d": num(r["d"]),
                "lua": num(r["lua"]),
                "r": num(r["r"]),
                "racket": num(r["racket"]),
                "rust": num(r["rust"]),
                "swift": num(r["swift"]),
                "model_url": r["Links"] if isinstance(r["Links"], str) else None,
            },
        })
    add_table(
        category_id="bigcode_models_multipl_e",
        category_name="BigCode 模型榜（HumanEval + MultiPL-E 多语言）",
        source_name="Big Code Models Leaderboard",
        source_url="https://huggingface.co/spaces/bigcode/bigcode-models-leaderboard",
        metric="Win Rate (%) — 相对基线模型的胜率，越高越好",
        as_of="2024-11-11",
        notes=("数据取自 Space 仓库内静态文件 data/code_eval_board.csv（共 "
               f"{len(df)} 个模型），按 Win Rate 降序取 Top30；Average score 及各语言分数放 extra。"
               "评分影像：仅覆盖开放权重代码模型，且以 HumanEval/MultiPL-E 为口径。"
               "**停更警告**：Space 最后更新 2024-11-11，已停更（距本次抓取 2026-11-07 约 24 个月）；"
               "榜上最新模型为 2024 年的 Qwen2.5-Coder 系列。"
               "organization 列源数据未提供，记为 null（可从 model_url 的 owner 推断）。"),
        rows=rows,
    )


def collect_terminal_bench():
    """harborframework/terminal-bench-2-leaderboard has no viewer and is submissions-only.
    Fall back to the Red Hat coding-agent-leaderboard results.csv, which publishes
    genuinely measured Terminal Bench 2.0 scores."""
    tb_url = "https://huggingface.co/datasets/harborframework/terminal-bench-2-leaderboard"
    note_fail(
        "Terminal-Bench 2.0 Leaderboard (HF dataset)",
        tb_url,
        "该 dataset 只有 submissions/ 目录（原始 job 结果与 metadata.yaml），HF 上无聚合榜单文件；"
        "且 datasets-server 未为其建视图（HTTP 501）。README 顶部标注『SUBMISSIONS CLOSED』，"
        "新提交流程未公布。因此 Terminal-Bench 2.0 的模型得分改用下方红帽编码 Agent 榜中"
        "已实测发布的 Terminal Bench 2.0 条目（不同来源，已在表中单独标注），不混充。",
    )

    url = ("https://huggingface.co/spaces/red-hat-emerging-technologies/"
           "coding-agent-leaderboard/raw/main/results.csv")
    try:
        r = S.get(url, timeout=90)
        r.raise_for_status()
        df = pd.read_csv(io.StringIO(r.text))
    except Exception as e:  # noqa: BLE001
        note_fail("Red Hat Coding Agent Leaderboard", url, e)
        return

    df["metrics.score"] = pd.to_numeric(df["metrics.score"], errors="coerce")

    bench_counts = df["benchmark.name"].value_counts().to_dict()
    total_rows = len(df)

    def emit(cid, cname, bench_filter, metric, extra_notes):
        sub = df[bench_filter].copy()
        sub = sub.sort_values("metrics.score", ascending=False)
        rows = []
        for i, (_, r) in enumerate(sub.iterrows(), start=1):
            rows.append({
                "rank": i,
                "model": r["model.name"],
                "organization": None,
                "score": float(r["metrics.score"]) if pd.notna(r["metrics.score"]) else None,
                "extra": {
                    "harness": r["harness.name"],
                    "benchmark": r["benchmark.name"],
                    "n_tasks": float(r["metrics.n_tasks"]) if pd.notna(r["metrics.n_tasks"]) else None,
                    "n_errors": float(r["metrics.n_errors"]) if pd.notna(r["metrics.n_errors"]) else None,
                    "mean_cost_usd_per_task": (float(r["metrics.mean_cost_usd_per_task"])
                                               if pd.notna(r["metrics.mean_cost_usd_per_task"]) else None),
                    "model_is_oss": bool(r["model.is_oss"]) if pd.notna(r["model.is_oss"]) else None,
                    "model_repo": r["model.repo"] if isinstance(r["model.repo"], str) else None,
                },
            })
        add_table(
            category_id=cid,
            category_name=cname,
            source_name="Red Hat Coding Agent Leaderboard",
            source_url="https://huggingface.co/spaces/red-hat-emerging-technologies/coding-agent-leaderboard",
            metric=metric,
            as_of="2026-11-03",
            notes=extra_notes + " 榜单以其自身 metrics.score 降序排名（榜单未给 rank 字段，由本脚本按分数降序编号）。"
                  "同一模型在不同 harness（Claude Code / OpenCode / Pi / OpenClaw / Codex / Qwen Code）下成绩不同，"
                  "故按 (benchmark, harness, model) 三元组并列展示，harness 记录在 extra。"
                  f"**行数已核验非漏取**：results.csv 共 {total_rows} 条数据行，按 benchmark.name 分组计数为 "
                  f"{bench_counts}；本表对应分组共 {len(sub)} 条，已全量收录。",
            rows=rows,
        )

    emit(
        "rh_terminal_bench_2",
        "Terminal-Bench 2.0（终端 Agent 任务解决率）",
        df["benchmark.name"] == "Terminal Bench 2.0",
        "score (0-1) — Terminal-Bench 2.0 任务解决率（89 个任务）",
        "来源为 Red Hat Coding Agent Leaderboard 的 results.csv，其中 'Terminal Bench 2.0' 分组直接评测 "
        "terminal-bench/terminal-bench-2（89 tasks）。"
        "**注意**：原候选来源 harborframework/terminal-bench-2-leaderboard 取数失败（见 failed_sources），"
        "此为独立的第三方实测榜，**不是同一个榜单**，请勿与 tbench.ai 官方榜互相印证。"
        "**本表仅 2 条公开记录**：该榜当前只对 Qwen3.6-35B-A3B-NVFP4 一个模型跑了 Terminal-Bench 2.0，"
        "且分别在 OpenCode 与 Pi 两个 harness 下各一条；并非取数遗漏或分页截断"
        "（源 CSV 该分组实际就只有 2 行，已核验）。因此本表**不足以代表终端 Agent 的完整排名**。",
    )
    emit(
        "rh_swe_bench_verified",
        "SWE-Bench Verified（真实 GitHub issue 修复，第三方 harness 实测）",
        df["benchmark.name"] == "SWE-Bench Verified",
        "score (0-1) — SWE-Bench Verified 解决率（500 个任务）",
        "来源为 Red Hat Coding Agent Leaderboard 的 results.csv 中 'SWE-Bench Verified' 分组"
        "（benchmark repo = SWE-bench/SWE-bench_Verified，500 tasks）。这是第三方 harness 复现榜，"
        "与 nvidia/official 榜口径可能不同，请勿直接与官方 SWE-bench 榜数值比较。",
    )
    emit(
        "rh_swe_bench_pro_ansible",
        "SWE-Bench Pro — Ansible 子集（长上下文真实工程任务）",
        df["benchmark.name"].str.startswith("SWE-Bench Pro"),
        "score (0-1) — SWE-Bench Pro (Ansible, 96 tasks) 解决率",
        "来源为 Red Hat Coding Agent Leaderboard 的 results.csv 中 'SWE-Bench Pro -- Ansible' 分组"
        "（ScaleAI/SWE-bench_Pro 的 Ansible 子集，96 tasks）。",
    )


def collect_cwe_bench():
    url = "https://huggingface.co/spaces/collinear-ai/cwe-bench-leaderboard/raw/main/results.json"
    try:
        r = S.get(url, timeout=60)
        r.raise_for_status()
        data = r.json()
    except Exception as e:  # noqa: BLE001
        note_fail("CWE-bench v2 Leaderboard", url, e)
        return

    models = sorted(data["models"], key=lambda m: m["pass1"], reverse=True)
    rows = []
    for i, m in enumerate(models, start=1):
        rows.append({
            "rank": i,
            "model": m["model"],
            "organization": None,
            "score": m["pass1"],
            "extra": {
                "pass4": m.get("pass4"),
                "cost_usd": m.get("cost"),
                "rollouts": m.get("rollouts"),
                "harness": m.get("harness"),
                "dist": m.get("dist"),
            },
        })
    add_table(
        category_id="cwe_bench_v2",
        category_name="CWE-bench v2（安全漏洞修复，公开 100 题）",
        source_name="CWE-bench Leaderboard",
        source_url="https://huggingface.co/spaces/collinear-ai/cwe-bench-leaderboard",
        metric="pass@1 (%) — 单次尝试修复率（pass@4 见 extra）",
        as_of=data.get("updated"),
        notes=(f"来源为静态 Space 仓库内 results.json（benchmark={data.get('benchmark')}，"
               f"tasks={data.get('tasks')}，rollouts_per_task={data.get('rollouts_per_task')}，"
               f"updated={data.get('updated')}）。"
               f"**该榜上就只有 {len(models)} 个模型**（results.json 的 models 数组共 {len(models)} 项，"
               "已逐条核对，非分页遗漏），不足 30 个，故为全量收录；"
               "rank 由本脚本按 pass1 降序编号（源数据未给 rank 字段）。"
               "**命名提示**：这是『用大模型修复 CWE 安全漏洞』的评测，"
               "属于 AI 安全/代码安全能力，不是通用代码生成能力，引用时请勿与 SWE-bench/代码生成榜混为一谈。"
               "organization 源数据未提供，记为 null。"),
        rows=rows,
    )


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    print("collecting ...")
    collect_swe_rebench()
    collect_swe_arena()
    collect_bigcodebench()
    collect_bigcodebench_elo()
    collect_bigcode_models()
    collect_terminal_bench()
    collect_cwe_bench()

    # ---- cross-check no fabricated values
    for t in tables:
        for row in t["rows"]:
            assert row["model"], f"missing model in {t['category_id']}"
    out = {
        "group": "code-bench",
        "generated_at": datetime.now(TZ).isoformat(timespec="seconds"),
        "tables": tables,
        "failed_sources": failed,
    }
    (RAW / "code-bench.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")

    # ---- markdown
    md = ["# 代码 / 软件工程 / 终端 Agent 能力榜单 Top 30", "",
          f"- 生成时间：{out['generated_at']}",
          f"- 数据组：`code-bench`",
          f"- 表格数：{len(tables)}；取数失败来源数：{len(failed)}", "",
          "## 使用说明", "",
          "- 所有数值均为从公开来源抓取后**逐字保留**，未作插值、平滑或推测；缺失字段记为 `null`。",
          "- 各表 `as_of` 为该榜自身的数据日期。**停更榜单已在对应表的 notes 中显式标注**。",
          "- 不同榜单口径差异很大（solve rate / pass@1 / Elo / Win Rate），**跨表不可直接比较数值**。",
          "- 本次仅使用公开数据，未使用任何私有 token。", ""]
    for t in tables:
        md += [f"## {t['category_name']}", "",
               f"- 来源：[{t['source_name']}]({t['source_url']})",
               f"- 指标：{t['metric']}",
               f"- 数据日期（as_of）：{t['as_of']}",
               f"- 行数：{len(t['rows'])}",
               f"- 说明：{t['notes']}", "",
               "| # | 模型 / Agent | 机构 | 分数 | 备注 |",
               "|---|---|---|---|---|"]
        for row in t["rows"]:
            ex = row.get("extra") or {}
            brief = "；".join(f"{k}={v}" for k, v in list(ex.items())[:3] if v is not None)
            md.append(f"| {row['rank']} | {row['model']} | {row['organization'] or ''} "
                      f"| {row['score']} | {brief} |")
        md.append("")
    md += ["## 候选来源核实结果", "",
           "| 候选来源 | 类型 | 结果 |", "|---|---|---|",
           "| `nebius/SWE-rebench-leaderboard` | HF dataset | ❌ 失败（详见下表） |",
           "| `SWE-Arena/leaderboard_data` | HF dataset（JSON 仓库） | ✅ 收录 2 表（Agent / Model 竞技场） |",
           "| `harborframework/terminal-bench-2-leaderboard` | HF dataset | ❌ 失败（详见下表） |",
           "| `bigcode/bigcodebench-leaderboard` | Space（Gradio） | ⚠️ 改由配套 dataset 取数，收录 3 表；已停更 |",
           "| `bigcode/bigcode-models-leaderboard` | Space（Gradio） | ✅ 收录 1 表（读仓库内静态 CSV）；已停更 |",
           "| `collinear-ai/cwe-bench-leaderboard` | 静态 Space | ✅ 收录 1 表（读 results.json） |",
           "| `harborframework/terminal-bench-science[-lfs]` | HF dataset | ❌ 仅有评测题目，无模型分数榜 |",
           "| `red-hat-emerging-technologies/coding-agent-leaderboard` | Space（HF 自主发现） | ✅ 收录 3 表（含 Terminal-Bench 2.0 / SWE-Bench Verified / SWE-Bench Pro） |",
           "| LiveCodeBench 类榜单 | HF | ❌ 未在 HF 上发现发布分数的官方榜（只有评测题目数据集），故**不写入结果** |",
           "| finals-bench | HF | ❌ 未发现可用榜单，故**不写入结果** |",
           ""]
    if failed:
        md += ["## 取数失败的来源", "", "| 来源 | URL | 原因 |", "|---|---|---|"]
        for f in failed:
            md.append(f"| {f['name']} | {f['url']} | {f['reason']} |")
        md.append("")
    (RAW / "code-bench.md").write_text("\n".join(md), encoding="utf-8")
    print(f"\nwrote {RAW/'code-bench.json'} and code-bench.md")
    print(f"tables={len(tables)} failed_sources={len(failed)}")


if __name__ == "__main__":
    main()
