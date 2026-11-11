# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""从 raw/*.json 生成《任务派工速查表》：任务类型 → 该用哪个榜 → 前 3 名模型。

设计：
  * 每个数字都直接取自 raw JSON（与主报告同一数据源，零转录）。
  * 自动标注：信号性质（客观任务结果 / 人类偏好）、数据新鲜度、
    榜首与第 2 名的 CI 是否重叠（重叠 → 谁第一不具统计意义）。
  * 路由映射（哪类任务看哪张榜）是人工策展的，这是本脚本唯一"人味"的部分。
"""

from __future__ import annotations

import json
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "任务派工速查表.md"

# (任务场景, 主榜 category_id, 信号性质, 备注里的补充榜/说明)
ROUTES: list[tuple[str, str, str, str]] = [
    ("数学竞赛（AIME 2026）", "official_matharena-aime-2026", "客观·官方基准实测", "MathArena 评测；DeepSeek-V4.1-Flash 满分第一"),
    ("数学竞赛（HMMT Feb 2026）", "official_matharena-hmmt-feb-2026", "客观·官方基准实测", "MathArena 评测"),
    ("基础数学应用题（GSM8K）", "official_openai-gsm8k", "客观·官方基准实测", "已接近饱和（榜首 99.6），区分度低"),
    ("高难科学问答（GPQA Diamond）", "official_idavidrein-gpqa", "客观·官方基准实测", "105 模型参战；DeepSeek-V4.1-Flash 第 11（90.9）"),
    ("综合学科知识（MMLU-Pro）", "official_tiger-lab-mmlu-pro", "客观·官方基准实测", "163 模型参战，竞争最激烈的官方榜"),
    ("人类终极考试（HLE 前沿知识）", "official_cais-hle", "客观·官方基准实测", "70 模型参战；分数仍低（榜首 70），最难得分的榜"),
    ("修真实 GitHub issue / 改现有代码库", "official_swe-bench-swe-bench-verified", "客观·自报 eval_results", "68 模型；⚠️ 自报未审计，与红帽独立实测（30 模型，第一 Qwen3.8-27B 94%）名次不一致——独立实测更可信，自报榜覆盖更新"),
    ("多语言代码库修复", "official_swe-bench-swe-bench-multilingual", "客观·自报 eval_results", "SWE-bench Multilingual，34 模型"),
    ("长程软件工程（DeepSWE）", "official_datacurve-deep-swe", "客观·官方基准实测", "113 个长程任务，5 种语言"),
    ("SWE-bench Pro（复杂工程）", "official_scaleai-swe-bench-pro", "客观·官方基准实测", "ScaleAI 出品，55 模型"),
    ("终端 Agent（Terminal-Bench 2.1）", "official_harborframework-terminal-bench-2-1", "客观·官方基准实测", "38 模型；⚠️ 官方审计榜在 tbench.ai，此处为自报聚合"),
    ("安全漏洞修复", "official_collinear-ai-cwe-bench", "客观·官方基准实测", "官方榜仅 4 个模型；11 模型版见主报告第三组 cwe_bench_v2"),
    ("多步 Agent：工具调用与任务完成", "arena_agent", "半客观·IPS 分", "真实会话的任务结果（非投票偏好）；另看 agent_bash_reliability / agent_tool_hallucination"),
    ("日常对话 / 写作 / 头脑风暴（要『好用』）", "arena_text_overall", "偏好·Arena Score", "人类盲测投票；写作类可另看 creative_writing 子榜"),
    ("中文任务", "arena_text_chinese", "偏好·Arena Score", "中文切片；非英文语种还有日/韩/法/德/西/俄/波兰子榜"),
    ("行业文本：商业/金融", "arena_ind_biz", "偏好·Arena Score", "config=text, category=industry_business…"),
    ("行业文本：法律与政府", "arena_ind_legal", "偏好·Arena Score", "客观交叉：LEXam 法律榜（官方）第一 Darwin-180B-RSI 68.94"),
    ("行业文本：医疗健康", "arena_ind_med", "偏好·Arena Score", ""),
    ("行业文本：软件/IT", "arena_ind_it", "偏好·Arena Score", ""),
    ("长文档问答 / 处理", "arena_document_overall", "偏好·Arena Score", ""),
    ("联网搜索问答", "arena_search_overall", "偏好·Arena Score", "Search Arena"),
    ("图片/图表/文档的视觉理解", "arena_vision_overall", "偏好·Arena Score", "客观交叉：MMMU-Pro（官方，第一 Kimi-K3.1-Pro 90）"),
    ("OCR / 图表理解", "arena_vision_ocr", "偏好·Arena Score", "客观 OCR：olmOCR-bench（官方，第一 OXR-1.0 87.84）"),
    ("文档解析（PDF→Markdown）", "official_llamaindex-parsebench", "客观·官方基准实测", "另有 olmOCR-bench、MDPBench（多语言）、OmniDocBench"),
    ("多语言文档解析", "official_delores-lin-mdpbench", "客观·官方基准实测", "16 模型"),
    ("GUI 屏幕定位（电脑操作 Agent）", "official_likaixin-screenspot-pro", "客观·官方基准实测", "31 模型"),
    ("视频理解", "official_mme-benchmarks-video-mme-v2", "客观·官方基准实测", "仅 5 模型提交；偏好口径见 arena 榜"),
    ("网页开发（可运行网页）", "arena_webdev_overall", "半客观·渲染对比", "Code Arena：两个模型各生成网页、渲染后投票，含功能性成分"),
    ("文生图", "arena_text_to_image_overall", "偏好·Arena Score", "该领域无客观榜，人类偏好是唯一大规模信号"),
    ("图像编辑", "arena_image_edit_overall", "偏好·Arena Score", ""),
    ("文生视频（质量）", "vbench_t2v_total", "客观·VBench 总分", "16 维度自动评测；偏好口径对照 arena_text_to_video（榜首 Gemini Omni 1.2 Flash）"),
    ("文本嵌入（聚类/分类/语义相似）", "mteb_eng_mean", "客观·MTEB 均值", "选型建议：嵌入模型看榜即可，成本低可多试"),
    ("文本检索（RAG 召回）", "mteb_retrieval_mean", "客观·MTEB Retrieval 均值", "RAG 基建选型首选此榜；推理型检索另见 BRIGHT（官方，仅 2 条）"),
    ("语音转文字（英文）", "asr_en_main", "客观·WER 越低越好", "官方聚合榜（自报）榜首 Edge0/ARK-ASR-3B 4.76；Space 精评榜第一 zoom/scribe 4.28——两口径并存"),
    ("语音合成（英文）", "tts_en_main", "客观·WER/UTMOS", ""),
    ("表格数据建模", "tabarena_elo", "客观·Elo", "TabArena 对战评测"),
    ("自然语言推理/判断", "opennli_overall", "客观·Skill score", ""),
    # ── LLM Stats 第二数据源：补 HF 缺口 + 跨榜综合 ──
    ("函数调用 / 工具使用（BFCL v4）", "llmstats_bench_bfcl_v4", "客观·LLM Stats 基准（自报）",
     "★补 HF 缺口：HF 侧无含分数的函数调用官方榜；同族还有 tau2-retail / tau2-airline / tau2-telecom"),
    ("金融域工具调用 Agent（tau3-banking）", "llmstats_bench_tau3_banking", "客观·LLM Stats 基准（自报）",
     "★补 HF 缺口：真实银行场景工具调用；对照 tau3-bench 总榜"),
    ("编程能力（跨榜综合，看整体实力）", "llmstats_rank_code", "综合·TrueSkill 跨榜",
     "LLM Stats 跨基准聚合；与 HF 偏好口径对照 ρ≈0.24（口径差异大），见主报告「双源对照」"),
]


def fam_lookup() -> dict[str, dict]:
    out = {}
    for p in sorted((HERE / "raw").glob("*.json")):
        doc = json.loads(p.read_text(encoding="utf-8"))
        for t in doc.get("tables") or []:
            out[t.get("category_id")] = {**t, "_group": doc.get("group")}
    # arena-text 的 agent 族 category_id 前缀是 arena_agent*
    alias = {
        "arena_bash": "arena_agent_bash_reliability",
        "arena_tool_hall": "arena_agent_tool_hallucination",
        "arena_ind_biz": "arena_text_industry_business_and_management_and_financial_operations",
        "arena_ind_legal": "arena_text_industry_legal_and_government",
        "arena_ind_med": "arena_text_industry_medicine_and_healthcare",
        "arena_ind_it": "arena_text_industry_software_and_it_services",
    }
    for k, v in alias.items():
        if v in out:
            out[k] = out[v]
    return out


def fresh_flag(as_of) -> str:
    if not as_of:
        return "　⚠️ 无日期"
    try:
        d = datetime.strptime(str(as_of).replace("/", "-")[:10], "%Y-%m-%d")
        age = (datetime.now() - d).days
        return f"　⚠️ 陈旧({age}天)" if age > 180 else ""
    except ValueError:
        return ""


def ci_note(rows: list[dict]) -> str:
    if len(rows) < 2:
        return ""
    a, b = rows[0], rows[1]
    ca = (a.get("extra") or {}).get("score_ci")
    cb = (b.get("extra") or {}).get("score_ci")
    if not (isinstance(ca, list) and isinstance(cb, list) and len(ca) == 2 and len(cb) == 2):
        return ""
    overlap = not (ca[1] < cb[0] or cb[1] < ca[0])
    return "　⚠️ 与第2名CI重叠（谁第一不显著）" if overlap else "　✓ 与第2名CI分离（第一显著）"


def fmt(v) -> str:
    if v is None:
        return "—"
    s = f"{v:.4f}".rstrip("0").rstrip(".")
    return s or "0"


def esc(s, limit: int = 60) -> str:
    s = str(s).replace("|", "\\|")
    return s if len(s) <= limit else s[:limit] + "…"


def main(argv: list[str] | None = None) -> int:
    import argparse
    ap = argparse.ArgumentParser(description="重建任务派工速查表")
    ap.add_argument("--stamp", default=None,
                    help="生成时间戳（ISO）；默认取 raw/ 最新 generated_at（M4：不拉数据则不推进）")
    a = ap.parse_args(argv)
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from source_registry import latest_raw_stamp, parse_stamp
    stamp = parse_stamp(a.stamp) if a.stamp else latest_raw_stamp()
    if a.stamp and stamp is None:
        print(f"错误：--stamp 无法解析（{a.stamp}）", file=sys.stderr)
        return 2
    stamp = stamp or datetime.now().astimezone()

    tables = fam_lookup()
    lines = [
        "# 任务派工速查表：什么任务该派给哪个模型",
        "",
        f"> 生成时间：{stamp.strftime('%Y-%m-%d %H:%M')}（UTC+8）。"
        "数字直取各榜原始数据（与主报告同源）：第〇～五章来自 Hugging Face，"
        "带 `LLM Stats` 字样的行来自 LLM Stats 第二数据源，"
        "带 `OpenRouter` 字样的行来自 OpenRouter 第三数据源（第三方口径）。"
        "**每个『首选』只在该榜口径内成立**；信号性质一列告诉你这个口径有多硬。",
        "",
        "## 使用规则（先读这个）",
        "",
        "1. **任务有客观对错 → 只看『客观』口径的榜**（解决率/通过率/WER/均值）；",
        "   任务主观（要『答得好用』）→ 才用『偏好』口径（Arena Score）。",
        "2. **偏好榜冠军 ≠ 任务能力冠军**：修真实 issue 最强的是 Qwen3.8-27B，不是聊天榜第一。",
        "3. **与第 2 名 CI 重叠的『第一』不要当真**（表中已自动标注）。",
        "4. 两个模型都在候选里 → **拿你的真实任务各跑 5-10 例实测**，成本远低于选错模型。",
        "",
        "## 速查表",
        "",
        "| 任务场景 | 首选（分数） | 第 2 / 第 3 | 数据日期 | 信号性质 | 备注 |",
        "|---|---|---|---|---|---|",
    ]
    for task, cid, signal, note in ROUTES:
        t = tables.get(cid)
        if not t or not t.get("rows"):
            lines.append(f"| {esc(task)} | —（未收录） | — | — | {signal} | {esc(note)} |")
            continue
        rows = t["rows"]
        top = "；".join(f"{r['model']} ({fmt(r['score'])})" for r in rows[:1])
        rest = "；".join(f"{r['model']} ({fmt(r['score'])})" for r in rows[1:3]) or "—"
        lines.append(
            f"| {esc(task)} | {esc(top, 120)}{ci_note(rows)} | {esc(rest, 120)} "
            f"| {t.get('as_of') or '—'}{fresh_flag(t.get('as_of'))} | {signal} | {esc(note)} |"
        )

    lines += [
        "",
        "## 三个重要的实战提醒",
        "",
        "1. **写代码：模型 × 脚手架要一起选。** SWE-Arena 的 Agent 榜（Gemini CLI / Qwen Code / Cursor 领先）"
        "说明同一模型配不同 CLI/脚手架结果不同——『派给谁』的答案常常是『哪个组合』。",
        "2. **成本不在榜里。** 除 Agent 榜带 cost_per_task_p50 外，各榜都不含价格；"
        "榜首往往是最大号变体（High/Max 档），派工前先权衡单价。",
        "3. **变体选择**：同家族变体（如 Gemini 4 Carbon/Argon × High/Max）在榜首两两 CI 常重叠，"
        "此时选便宜/快的那个档位，几乎不损失质量。",
        "",
        "## 本表没覆盖、且 HF 上没有客观榜的能力",
        "",
        "- ~~函数调用/工具使用基准分数（BFCL 分数在站外）~~ → **已由 LLM Stats 补齐**：见上表 BFCL v4 / tau3-banking；",
        "- 目标检测（榜 2024-07 停更且无数据端点）；时序预测 TIME 榜无公开入口；",
        "- 多语言 ASR 完整排名（官方仅对 9/9 全覆盖模型排名，共 7 条）。",
    ]
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"已写 {OUT}（{len(ROUTES)} 个任务场景）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
