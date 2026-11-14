# 裸名并入唯一参数变体：裁定表（S1）

规则（Chief 2026-11-14）：家族只有一种参数配置，且裸名与参数名从未同榜共存，才允许并入；
逐家族人工确认。构建实现：`model_norm.register_bare_param_aliases()`（`BARE_ALIAS_APPROVED` 为已签字名单）。

## 9 个「同榜共存」家族（不并）

| 家族 | 裸名 | 参数配置 | key 数 | 同榜共存 | 裁定 | 依据 |
|---|---|---|---:|---:|---|---|
| `hunyuanstandard` | Hunyuan Standard (2025-02-10) | 256K | 2 | 40 张 | **不并** | 40 张榜同榜共存（裸名与参数名是两条独立条目） |
| `rekaflash` | Reka Flash (20240904) / Reka Flash (Sep '24) | 21B | 2 | 48 张 | **不并** | 48 张榜同榜共存（裸名与参数名是两条独立条目） |
| `seedream40` | Seedream 4.0 (High Res, fal) / Seedream 4.0 (fal) | 2K | 3 | 10 张 | **不并** | 10 张榜同榜共存（裸名与参数名是两条独立条目） |
| `mistralsmallinstruct` | Mistral-Small-Instruct-2409 / mistralai/Mistral-Small-Instruct-2409 | 24B | 2 | 2 张 | **不并** | 2 张榜同榜共存（裸名与参数名是两条独立条目） |
| `minimaxm1` | MiniMax-M1 | 40K 80K | 3 | 9 张 | **不并** | 参数配置 2 种（40k/80k），裸名歧义 |
| `vchitect20` | Vchitect-2.0 (VEnhancer) | 2B | 2 | 1 张 | **不并** | 1 张榜同榜共存（裸名与参数名是两条独立条目） |
| `nori` | Nori (default) | 30M | 2 | 1 张 | **不并** | 1 张榜同榜共存（裸名与参数名是两条独立条目） |
| `interns2preview` | internlm/Intern-S2-Preview | 397B | 2 | 3 张 | **不并** | 3 张榜同榜共存（裸名与参数名是两条独立条目） |
| `infretrieverv1` | infly/inf-retriever-v1 | 1.5B | 2 | 2 张 | **不并** | 2 张榜同榜共存（裸名与参数名是两条独立条目） |

### 逐家族 key 明细（构建口径，`register_date_bases` + 已签字 alias 后）

- **hunyuanstandard**：hunyuanstandard|d=0210 (rows=46, boards=46); hunyuanstandard|p=256k (rows=40, boards=40)
- **rekaflash**：rekaflash|d=0226|p=21b (rows=112, boards=56); rekaflash|d=0904 (rows=49, boards=49)
- **seedream40**：seedream40 (rows=10, boards=10); seedream40|p=2k (rows=10, boards=10); seedream40|v=highresfal (rows=10, boards=10)
- **mistralsmallinstruct**：mistralsmallinstruct|d=2409 (rows=4, boards=4); mistralsmallinstruct|d=2501|p=24b (rows=57, boards=57)
- **minimaxm1**：minimaxm1 (rows=64, boards=64); minimaxm1|p=40k (rows=10, boards=10); minimaxm1|p=80k (rows=11, boards=11)
- **vchitect20**：vchitect20 (rows=1, boards=1); vchitect20|p=2b (rows=1, boards=1)
- **nori**：nori (rows=1, boards=1); nori|p=30m (rows=1, boards=1)
- **interns2preview**：interns2preview (rows=6, boards=6); interns2preview|p=397b (rows=6, boards=6)
- **infretrieverv1**：infretrieverv1 (rows=2, boards=2); infretrieverv1|p=1.5b (rows=2, boards=2)

口径说明：
- 计数来自 `ui/data.json`（构建产物，行/榜按真实表 id 去重）；`register_date_bases` 已生效，
  因此 `Reka Flash (Sep '24)` 与 `Reka Flash (20240904)` 归同一 `d=0904`；
  未注册月份提示的离线复算会多出一个 `d=2409` key，那不是构建身份。
- `seedream40` 按 `(base, variant)` 有 3 个 key（裸名 / 2K / HighRes），三者同榜共存 10 张。
- `minimaxm1` 是唯一无同榜共存但多参数配置（40K/80K）的家族，裸名歧义，保持独立。

## 已签字并入（10 家族，见 `BARE_ALIAS_APPROVED`）

`beam10`、`codestral`、`gemini3proimage`、`mistral35|v=medium`、`mistralsmall4`、
`museglimmer`、`musesparkopen`、`Nemotron 3.5 Lightning`、`Nemotron 3.5 Super VL`、`nemotron3ultra`。
其中 `codestral` 的裸名带日期（2501/2508），并入后保留日期，仍是 3 个 key。

## 人工判定为实质不同（不并）

`gemini15flash`（Gemini 1.5 Flash ≠ 8B）、`glm4`（GLM-4 ≠ 4-9B）、
`gpt35turbo`（GPT-3.5 Turbo ≠ 16k）、`e5|v=base`（e5-base ≠ e5-base-4k）、
`ltx2`（`w/o prompt-optimized` 变体未解析，保守不并）。
