# 独立安全评审报告：llm-rankings UI 云端公开部署（2026-11-11）

- 评审人：Reviewer（独立安全评审；结论基于**公网侧 + 服务器侧实际命令**，非看汇报）
- 评审对象：云端镜像 `llm-rankings-ui:cloud-20261111-b8f31c6`（构建源 `b8f31c6`）、`deploy/docker-compose.cloud.yml`、`ui/serve_ui.py` 只读模式（`5c64d4e`/`b8f31c6`）、部署提交 `4e97121`
- 目标主机：腾讯云 `100.113.37.25`（SSH 别名 `TencentCloud`）；公网入口 `https://algom.pogona-great.ts.net/llm-rankings/`
- 契约：`docs/DEPLOY-CLOUD-plan.md` §3、`docs/DEPLOY-CLOUD-security.md`

---

## 0. 结论

**Approve（通过）**。无 Blocker、无 Major；阶段 3 安全门禁可过。

- **匿名零能力（公网实测）**：`POST /api/update`（合法/非法/错类型 body）、`GET /api/status`、路径穿越（`/../`、`%2e%2e`）、非白名单静态（`.py`/`README.md`/`csv/`/`raw/`/`archive/`/`.env`/`.dockerignore`）**全部 404**；`/api/ping` 仅 `{ok,app,version,readonly:true}`（无 pid/mtime）。
- **泄漏面**：公网可下载的 `data.js`/`data.json`（各 ~2MB）与 `index.html` 全文扫描——真实 key 模式 0、内网 IP（100.113.37.25/私网段）0、Windows/服务器路径 0、邮箱 0；`transport` 字段值仅 `rest`。
- **Funnel 隔离**：根 `/`→tmeet-ui（8787）、`/llm-rankings`→8765；根 `/api/ping` 404（无跨服务串扰）；子路径 200。
- **云端容器**：`PUBLIC_READONLY=1`、无任何数据源 key env、`Mounts=[]`、仅 `127.0.0.1:8765`；`ss -ltnp` 显示 8765/8787 仅回环，dsh-web 3080 未受影响。
- **镜像完整性**：`/app/ui/index.html`、`data.js` 与 git `b8f31c6` blob **字节一致**；`serve_ui.py`/`task_defs.py` 镜像字节 == 本地工作树 == 提交内容（git 存 LF、镜像为 Windows CRLF 检出，纯换行差异）；镜像内真实 key 正则 0/0/0，无 `.env`/`*.key`/`*secret*` 文件。
- 遗留 **2 Minor + 3 Nit**（均为纵深加固，不阻塞）：镜像内含未剥除的 raw 数据与含内网拓扑的部署文档（不可 HTTP 触达）、缺 `X-Frame-Options`/HSTS 等加固头、`Server` 头暴露 Python 版本、`HEAD`→501（预存在）。

---

## 1. 方法与实测命令（真实运行）

公网侧（本机 `curl -s -o /dev/null -w %{http_code}`，`--path-as-is` 保原始路径）；服务器侧（`ssh TencentCloud "docker ...; tailscale funnel status; ss -ltnp"`，**全部只读，未重启任何服务**）。

---

## 2. 匿名零能力（公网矩阵，实测）

基址 `https://algom.pogona-great.ts.net/llm-rankings`

| 请求 | 结果 | 判定 |
|---|---|---|
| `GET /` | 200（`X-Content-Type-Options: nosniff`、`Referrer-Policy: no-referrer`） | ✅ |
| `GET /api/ping` | 200 `{"ok":true,"app":"llm-rankings-ui","version":"2.1.0","readonly":true}` | ✅ 无 pid/mtime/路径 |
| `GET /api/status` | **404** | ✅ 不广播 |
| `POST /api/update`（`{"groups":["openrouter"]}`，JSON） | **404** | ✅ 匿名不可触发取数 |
| `POST /api/update`（非法分组） | 404 | ✅ |
| `POST /api/update`（`text/plain` 无 body） | 404 | ✅ |
| `GET /serve_ui.py` | 404 | ✅ 不暴露源码 |
| `GET /README.md` | 404 | ✅ |
| `GET /csv/all-rankings.csv` | 404 | ✅ 镜像未带 csv |
| `GET /raw/llm-stats.json` | 404 | ✅（白名单拦截，非「镜像未带」，见 Minor①） |
| `GET /archive/probe.py` | 404 | ✅ |
| `GET /.env` / `/.dockerignore` | 404 / 404 | ✅ |
| `GET /../README.md`（`--path-as-is`） | 404 | ✅ |
| `GET /%2e%2e/README.md` | 404 | ✅ 未解码 |
| `GET /preview/../../serve_ui.py` | 404 | ✅ |
| `GET /preview/01-capability-top30.png` | 200（522KB） | ✅ 正向白名单 PNG |
| `GET /preview/nope.png` | 404 | ✅ |
| `GET /data.js` / `/data.json` | 200 / 200（2036128 / 2036031 B） | ✅ |
| `GET /nonexistent-xyz` | 404 | ✅ |
| `HEAD /` | 501（`do_HEAD` 未实现，预存在） | Nit |

代码层核对 `serve_ui.py`：`PUBLIC_READONLY=1` 时 `do_POST` 直接 404（`:297-302`，留取证日志）、`/api/status` 404（`:252-256`）、静态转**正向白名单** `index.html/data.js/data.json/preview/**.png`（`:60-67,282-286`），非白名单与越界一律 404 不区分 403（避免探测）。

---

## 3. 泄漏面（公网可下载文件全文扫描）

下载 `GET /data.js`、`/data.json`、`/` 三份到本地扫描（仅统计敏感模式，不打印内容）：

| 类别 | 结果 |
|---|---|
| key 前缀 `sk-or-v1-` / `sk-ant-` / `sk-proj-` / `sk_ze_` / `sk-[A-Za-z0-9]{24,}` | **0 / 0 / 0 / 0 / 0** |
| `api_key` / `Authorization` / `Bearer` / `SECRET_` / `password` | 0 / 0 / 0 / 0 / 0 |
| 内网 IP `100.113.37.25` / `10.x` / `192.168.x` / `172.16-31.x` | 0 / 0 / 0 / 0 |
| Windows/服务器路径 `X:\` / `/opt/llm-rankings` / `/home/` / `/root/` / `.dsh` | 0 |
| 邮箱 `@domain.(com/net/cn/io/org)` | 0 |
| `transport` 字段 distinct 值 | 仅 `rest`（无内部 URL） |
| `127.0.0.1` | 2 处，均在 index.html 的**通用本地开发说明**文本（非基础设施地址） |

> 结论：公开数据面无 key、无内部拓扑、无凭证路径泄漏。`transport.auth.source` 未出现在 data.js（build_ui_data 不带 transport 块）；`AI-settings`/`secrets` 关键字 0。

---

## 4. Funnel 隔离（公网 + 服务器侧）

公网：
- `GET https://algom.pogona-great.ts.net/` → 200，title `tmeet`（tmeet-ui，413KB）——根服务正常。
- `GET .../api/ping` → **404**、`.../api/status` → **404**（根指向 tmeet，llm API **未串扰到根**）。
- `GET .../llm-rankings` 与 `.../llm-rankings/` → 200（子路径）；`.../llm-rankings/api/ping` → readonly JSON。

服务器侧 `tailscale funnel status`：
```
https://algom.pogona-great.ts.net (Funnel on)
|-- /             proxy http://127.0.0.1:8787   (tmeet-ui)
|-- /llm-rankings proxy http://127.0.0.1:8765   (llm-rankings-ui)
```
`ss -ltnp`：`127.0.0.1:8765`(llm)、`127.0.0.1:8787`(tmeet) 均**仅回环**；`100.113.37.25:3080`(dsh-web) 为既有服务，未被改动。✅ 两服务按路径隔离，无跨服务可写面。

---

## 5. 云端容器配置（服务器侧 `docker inspect`）

- `docker ps`：`llm-rankings-ui  Up 5 minutes (healthy)  127.0.0.1:8765->8765/tcp`、`tmeet-ui  Up 7 days (healthy)  127.0.0.1:8787->8787/tcp`（既有服务健康）。
- `Config.Env`：仅 `TZ`、`PUBLIC_READONLY=1`、`PUBLIC_HOSTS=algom.pogona-great.ts.net,127.0.0.1,localhost,::1` + 基础镜像 env（PATH/LANG/PYTHONUTF8 等）。**无 `LLMSTAT_API_KEY`、无 OpenRouter key**。（`GPG_KEY`/`PYTHON_SHA256` 为 `python:3.12-slim` 基础镜像自带，公开值，非本项目机密。）
- `Mounts=[]`（无 bind mount，容器不接触宿主 raw/csv/secrets）。
- `PortBindings={"8765/tcp":[{"HostIp":"127.0.0.1","HostPort":"8765"}]}`（只绑回环）。
- `Config.Image=llm-rankings-ui:cloud-20261111-b8f31c6`。
- 镜像内 `find /app -iname '*secret*' -o -name '.env' -o -name '*.key'` → 无；真实 key 正则（`sk-or-v1-[A-Za-z0-9]{20,}`/`sk-[A-Za-z0-9]{32,}`/`sk_ze_...`）→ **0/0/0**。密钥未进镜像。✅

---

## 6. 镜像完整性（防供应链/篡改）

| 文件 | 镜像 `/app` sha256 | git `b8f31c6` blob sha256 | 结论 |
|---|---|---|---|
| `ui/index.html` | `6450b7df…c6da4811` | `6450b7df…c6da4811` | **字节一致** ✅ |
| `ui/data.js` | `13237efd…a94947abd` | （gitignore，与公网 `data.js` 一致） | ✅ |
| `ui/serve_ui.py` | `091ad0e2…8990d579` | 本地工作树 `091ad0e2…`（== 镜像）；LF 归一后 `d89704f6…`（== git blob） | ✅ 内容一致，仅 CRLF/LF |
| `task_defs.py` | `042117da…2e515b2b` | 同上（LF 归一 `61c8b31f…` == git blob） | ✅ |

说明：`.gitattributes` 规定仓库内文本 LF；Windows 检出工作树为 CRLF，故镜像内 `.py` 字节数与 git blob 相差「行数」字节（如 serve_ui 391 行 → +391 B，即 CRLF），**内容一致、非篡改**。镜像基于 `b8f31c6` 构建，来源与提交可对账。✅

---

## 7. 本地回归（默认模式未变）

本机容器 `llm-rankings-ui  Up 3 hours (healthy)  127.0.0.1:8765`：
- `GET /api/ping` → `{"ok":true,"app":"llm-rankings-ui","version":"2.1.0","pid":9,"last_update":null,"data_js":1794407455716772400}` —— **含 pid/mtime（默认模式特征）**。
- `POST /api/update {"groups":["nope"]}` → **400**（更新端点存在且白名单校验生效，未触发真实更新）。
- `GET /serve_ui.py` → 404；`GET /README.md` → 404（b5 负向清单，与改造前一致）。
- 本地容器 env 仍从宿主透传空 key 槽位（`OPENROUTER_API_KEY=`、`LLMSTAT_API_KEY=` 为空），行为未变。✅ 两 env 都不设 = 本地默认，符合「回归红线」。

---

## 8. 问题清单

### Blocker：无
### Major：无

### Minor（纵深加固，非阻塞）
1. **云端镜像内含未剥除的 `raw/` 数据与 `docs/`/`deploy/` 文档**（`.dockerignore` 排除了 `csv/`、`archive/`、`.env*`、`*.key`，但**未排除** `raw/`、`docs/`、`*.md`、`deploy/`）。镜像内 `/app/docs` 含 `DEPLOY-CLOUD-{plan,security,record}.md`，其中写有服务器 IP `100.113.37.25`、Tailscale 域名、SSH key 路径 `C:/ssh_keys/id_donald`、`/opt/llm-rankings` 等内部拓扑；`/app/raw/*.json` 含全量源数据（`transport.auth.source` 路径）。
   - **实际暴露：无**——已实测 `/docs/*`、`/raw/*`、`/archive/*`、`/README.md` 公网均 404（serve_ui 正向白名单），镜像也未推送到任何 registry。
   - **建议**：为公开部署做最小镜像（`.dockerignore` 增加 `raw/`、`docs/`、`deploy/`、`*.md` 或改用仅含 `ui/` 的运行时多阶段镜像），降低镜像被导出/推送时的信息面。**若将来把镜像推送 registry，此项应升为 Major 前置处理。**
2. **缺加固响应头**：已下发 `X-Content-Type-Options: nosniff`、`Referrer-Policy: no-referrer`，但无 `X-Frame-Options`/`Content-Security-Policy`（可被 iframe 嵌套，clickjacking）与 `Strict-Transport-Security`（应用层未加，依赖 Funnel/边缘）。属只读无鉴权页，影响低；建议补 `X-Frame-Options: DENY`，HSTS 交给 Funnel/边缘统一加。

### Nit
- `Server: llm-rankings-ui/2.1.0 Python/3.12.16` 响应头暴露应用版本与 Python 版本（低敏信息泄露），可覆写 `sys_version`/`server_version` 精简。
- `HEAD /` → 501：`BaseHTTPRequestHandler` 未实现 `do_HEAD`（**预存在**，非本次引入）；健康检查用 GET `/api/ping` 不受影响。若接外部探针再接。
- 公网 `index.html` 内仍含本地更新说明文本（`打开 http://127.0.0.1:8765`、`uv run refresh_data.py`）——只读模式下更新弹窗不可打开（`applyReadonly` 隐藏按钮、`openUpdate` 短路），文本为通用本地指引、非泄露，但对纯公开访客略有噪音。

---

## 9. 残余风险 / 未验证
1. **公网可达性视角**：本机可能在 Tailscale 网内，我从 `algom.pogona-great.ts.net` 主机名实测 200；服务端只读/白名单逻辑与入口路径无关（对任意匿名 client 一致），但**「非 Tailnet 的外部公网 vantage」未独立复测**（DevOps 已验）。
2. **无应用层限流/抗 DoS**：`ThreadingHTTPServer` 直暴露于 Funnel，无速率限制；只读低流量可接受，但洪泛可能拖慢同主机 Funnel/tmeet。属可用性残余风险，建议边缘限流（Funnel/反代层）。
3. **TLS 证书链未逐项分析**（Funnel 托管证书，HTTPS 正常握手 200 已验）。
4. 未做渗透式攻击（如 header 注入、慢连接）；本次为配置与边界核查。

---

## 10. 证据附录（关键原始输出）
```
POST /api/update valid/illegal/noctype -> 404 / 404 / 404
GET  /api/status -> 404 ; /api/ping -> {"ok":true,"app":"llm-rankings-ui","version":"2.1.0","readonly":true}
GET  /serve_ui.py /README.md /csv/... /raw/... /archive/... /.env /../README.md /%2e%2e/... -> 全部 404
GET  /preview/01-capability-top30.png -> 200 (522081B) ; /preview/nope.png -> 404 ; /preview/../../serve_ui.py -> 404
GET  /data.js 200 (2036128B) ; /data.json 200 (2036031B)
public data scan: key=0 private-ip=0 winpath=0 email=0 ; transport distinct=['rest']
root / -> 200 tmeet ; root /api/ping -> 404 ; /llm-rankings/api/ping -> readonly
funnel status: / -> 8787 ; /llm-rankings -> 8765
server docker ps: llm-rankings-ui Up(healthy) 127.0.0.1:8765 ; tmeet-ui Up 127.0.0.1:8787
env: PUBLIC_READONLY=1 PUBLIC_HOSTS=... (no LLMSTAT/no OpenRouter key) ; Mounts=[] ; Ports 127.0.0.1:8765
ss -ltnp: 127.0.0.1:8765, 127.0.0.1:8787 loopback ; 100.113.37.25:3080 dsh-web
image integrity: index.html/data.js sha == git b8f31c6/served ; secret files none ; real-key regex 0/0/0
local 8765: ping pid=9 ; POST invalid group 400 ; /serve_ui.py 404
```
*本报告结论可由上述命令复现；未独立复测项已标「未验证」。报告不含任何 API key 值。*
