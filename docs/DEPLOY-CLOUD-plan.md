# llm-rankings UI 云端 Docker 部署方案（Stage 1）

- 状态：**探测完成，Architect 安全节已合并，方案待会签**（Stage 1）
- 目标服务器：`100.113.37.25`（Tailscale 节点 `algom`，Ubuntu 24.04.4 LTS）
- 目标：把 `llm-rankings` UI 以 Docker 部署到该服务器，经 Tailscale Funnel 提供 HTTPS 公开浏览；公开面匿名只读，不暴露取数/更新能力与任何密钥。
- 参考：`D:\Donald\AI-projects\WorkBuddy\tmeet-UI\docs\DEPLOY.md` §12 / §15 / §16，`tmeet-UI/open-cloud.bat`。

## 0. 结论（先给答案）

**可行，且不需要新增云资源或付费服务。** 服务器已有 Docker 29.9.2 + Compose v5.7.0、Tailscale Funnel 已开启并已签发 `algom.pogona-great.ts.net` 的 HTTPS 证书；磁盘 30G 可用、内存约 1.2G 可用，llm-rankings 运行态仅约 39MiB 内存。

但公开部署有两个**必须先在代码层解决**的阻塞项（本阶段实测发现，不是推测）：

1. **Host 校验会 403**：`ui/serve_ui.py::_host_ok()` 当前只允许 `127.0.0.1 / localhost / ::1`。经 Funnel 访问时 Host 为 `algom.pogona-great.ts.net`，实测 `Host: 127.0.0.1:8766` → 200、`Host: algom.pogona-great.ts.net` → **403**。必须增加可配置 Host 白名单（云端启用，本地默认行为不变）。
2. **公开面更新 API 必须关闭**：当前 `POST /api/update` 无鉴权；Funnel 会把公网请求转发到容器回环端口，仅靠“只绑 127.0.0.1”不能阻止任何人触发取数。必须默认 `PUBLIC_READONLY=1`，公开模式下更新 API 一律拒绝，并且 UI 隐藏更新入口。

推荐拓扑：**Funnel 路径挂载**（`https://algom.pogona-great.ts.net/llm-rankings/` → `127.0.0.1:8765`），保留现有 tmeet-ui 根路径 `https://algom.pogona-great.ts.net/` → `127.0.0.1:8787` 不动。若路径挂载在实施验收时不可行，回退到 Funnel 独立 8443 端口（见 §2.3），不碰 tmeet-ui。

## 1. 探测方法与实测结果摘要

| 项目 | 实测命令/方式 | 结果 |
|---|---|---|
| SSH | `ssh -G TencentCloud`；`ssh -o BatchMode=yes TencentCloud 'echo SSH_OK; hostname; whoami; uptime'` | 配置解析 `user ubuntu`、`identityfile C:/ssh_keys/id_donald`、`identitiesonly yes`；实测 `SSH_OK`、`VM-0-16-ubuntu`、`ubuntu`、uptime 7 天 22 小时 |
| 系统 | `grep PRETTY_NAME /etc/os-release`；`uname -r`；`nproc` | Ubuntu 24.04.4 LTS；6.8.0-138-generic；2 vCPU |
| 内存 | `free -h` | total 1.9Gi；available 1.2Gi；Swap 1.9Gi（已用 467Mi） |
| 磁盘 | `df -h /` | 50G 总；18G 已用；**30G 可用；38%** |
| Docker | `docker --version`；`docker compose version` | Docker **29.9.2**；Compose **v5.7.0** |
| Docker 存储 | `docker info` | driver `overlayfs`；root `/var/lib/docker`；cgroup `systemd` |
| 现有容器 | `docker ps` | 仅 `tmeet-ui`，`tmeet-ui:latest`，Up 7 days (healthy)，`127.0.0.1:8787->8787/tcp` |
| 现有端口 | `ss -ltn` | `100.113.37.25:3080`（dsh-web）；`127.0.0.1:8787`（tmeet-ui）；`*:443`、`*:80`（tailscaled） |
| 8765 端口 | `ss -ltn \| grep ':8765'` | **空闲**（`PORT_8765_FREE`） |
| Tailscale | `systemctl is-active tailscaled`；`tailscale version` | `active`；`1.104.5`；本机 `tailscale ping algom` → 直连 `175.178.164.92:41641`，16ms |
| 节点/证书 | `tailscale status --json` | DNSName `algom.pogona-great.ts.net.`；HostName `VM-0-16-ubuntu`；**CertDomains `['algom.pogona-great.ts.net']`**；MagicDNSSuffix `pogona-great.ts.net` |
| Funnel | `tailscale funnel status` | **Funnel on**：`https://algom.pogona-great.ts.net`，`/` → `http://127.0.0.1:8787`（tmeet-ui） |
| 公网可达 | `curl -sS -o NUL -w '%{http_code} %{time_total}' https://algom.pogona-great.ts.net/` | **HTTP 200，0.836s**（从本机实测） |
| Docker Hub | `timeout 8 curl https://registry-1.docker.io/v2/` | **不可达**（`HUB_UNREACHABLE`），服务器绝不能 `--build` |
| 防火墙 | `sudo ufw status` | `Status: inactive`（Funnel 走 Tailscale 边缘，不依赖本机放行） |

> SSH 登录：`~/.ssh/config` 的 `Host TencentCloud` / `100.113.37.25` → `ubuntu` + `C:/ssh_keys/id_donald` + `IdentitiesOnly yes`；`known_hosts` 未发现明文 `100.113.37.25` 条目（可能为 hashed host key），实际 SSH 连接成功。tmeet-UI 目录未发现独立部署脚本，只有 `open-cloud.bat` 快捷方式与 `DEPLOY.md` 手工命令。

### 1.1 实测补充：镜像与运行态资源

| 项目 | 实测 |
|---|---|
| 本地镜像 | `llm-rankings-ui:latest` `os=linux arch=amd64 size=644,341,848` 字节（644MB 显示值） |
| `docker save` 产物 | **148.2 MB**（实测 `llm-rankings-ui.tar`；约 148MB，适合 scp） |
| 本地容器运行内存 | `docker stats --no-stream llm-rankings-ui`：**38.57 MiB**（CPU 0.03%） |
| scp 传输实测 | 20MB 测试文件 → `scp_seconds=77.81`（约 **0.26 MB/s**）；148.2MB 镜像预计约 **10 分钟**，发布窗口需预留传输时间 |
| 项目工作区 | 531 个文件，约 27.3MB（ui/data.js 1.94MB、data.json 1.94MB、index.html 0.11MB） |
| 两机架构 | 本机 `linux/amd64`；服务器 `x86_64`，一致 |

### 1.2 实测补充：Funnel Host 与 `--set-path` 语义

在服务器用 8443 tailnet-only 临时探针（已清理，未改 443 Funnel）：

- `--set-path /probe` 转发时**剥离前缀**：请求 `https://algom.pogona-great.ts.net:8443/probe/abc?x=1` → 后端收到 `{"path":"/abc?x=1"}`。
- 但 **Host 头保留为 `algom.pogona-great.ts.net:8443`**，`X-Forwarded-Host` 也是该值。→ 证明 `_host_ok()` 必须把 Funnel 域名加入白名单，否则 403。
- 测试后已执行 `sudo tailscale serve --https=8443 off`、删除 `/tmp/probe_server.py`，复核 `funnel status` 仍为 `/` → `127.0.0.1:8787`，8443 已释放。

### 1.3 实测补充：当前 serve_ui 的公开面阻塞

- `ui/serve_ui.py` 第 154–164 行：`_host_ok()` 只允许 `127.0.0.1 / localhost / ::1`。
- `ui/index.html`：`data.js` 是相对路径（`s.src = "data.js?v=..."`），但 API 为根绝对路径：`fetch("/api/ping")`、`fetch("/api/update")`、`fetch("/api/status")`。
- 子路径部署时若后端剥离 `/llm-rankings` 前缀，页面相对 `data.js` 可正常加载；但绝对 `/api/*` 会落到域名根（tmeet-ui），必须在实现阶段改为相对 `api/*`（或统一注入 base path）。
- 当前 `POST /api/update` 无鉴权、只做 Origin 与 JSON Content-Type 检查；公开部署必须默认禁用（`PUBLIC_READONLY=1`）。

## 2. 目标架构

```text
Windows 本机（构建机）                         云服务器 100.113.37.25 (Ubuntu 24.04)
┌────────────────────────┐                   ┌──────────────────────────────────────┐
│ docker build            │                   │  /opt/llm-rankings/                   │
│ docker save → .tar      │ ─── scp ────────▶ │  docker load → llm-rankings-ui:tag    │
│ sha256 校验             │                   │  docker compose up -d --force-recreate│
└────────────────────────┘                   │        │ 127.0.0.1:8765               │
                                             │        ▼                              │
                                             │  llm-rankings-ui 容器（只读公开模式）  │
                                             │        ▲                              │
                                             │  Tailscale Funnel 443                 │
                                             │  ├─ /               → 127.0.0.1:8787  │（tmeet-ui，保持不动）
                                             │  └─ /llm-rankings/  → 127.0.0.1:8765  │（本次新增）
                                             └──────────────────────────────────────┘
                                                          ▲
                                     https://algom.pogona-great.ts.net/llm-rankings/
```

### 2.1 服务器目录与 compose

- 目录：`/opt/llm-rankings/`（`ubuntu:ubuntu`，不放在 `/opt/tmeet-ui` 内）。
- compose：**单独一份 `docker-compose.cloud.yml`，只写 `image:`，不写 `build:`**。这是与 tmeet-UI §16.5 一致的硬约定：服务器不执行任何 `--build`。
- 容器名：`llm-rankings-ui`（与本地同名，但不同主机，不冲突）。
- 端口：`127.0.0.1:8765:8765`，不发布到 `0.0.0.0`。
- `restart: unless-stopped`；healthcheck 沿用 `/api/ping`。
- 无数据卷：公开只读模式所需 `ui/data.js` 已烘焙进镜像；不在服务器挂载工作区，避免宿主源码漂移（对照 tmeet-UI §16.6，镜像为唯一真源）。
- 不在服务器注入任何数据源 key。

建议的云端 compose（实施阶段提交到 `deploy/docker-compose.cloud.yml`）：

```yaml
services:
  ui:
    image: ${LLM_RANKINGS_IMAGE:-llm-rankings-ui:cloud-20261111}
    container_name: llm-rankings-ui
    ports:
      - "127.0.0.1:8765:8765"
    environment:
      - TZ=Asia/Shanghai
      - PUBLIC_READONLY=1
      - PUBLIC_HOSTS=algom.pogona-great.ts.net,127.0.0.1,localhost,::1
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "python", "-c", "import urllib.request as u; u.urlopen('http://127.0.0.1:8765/api/ping', timeout=3)"]
      interval: 30s
      timeout: 5s
      retries: 3
      start_period: 10s
    logging:
      driver: json-file
      options:
        max-size: "10m"
        max-file: "3"
```

### 2.2 端口分配

| 端口 | 用途 | 处理 |
|---|---|---|
| 8765 | llm-rankings UI（新） | 服务器 `127.0.0.1:8765` 空闲，已实测 |
| 8787 | tmeet-ui（既有） | 不修改、不重启 |
| 3080 | dsh-web（既有 systemd） | 不修改、不重启 |
| 443 | Tailscale Funnel 入口 | 只追加 `/llm-rankings/` handler，根 `/` 保持 tmeet-ui |

### 2.3 Funnel 拓扑选择

**方案 A（推荐，默认）**：同一 443 上按路径挂载：
```bash
sudo tailscale funnel --bg --yes --set-path /llm-rankings http://127.0.0.1:8765
```
公开 URL：`https://algom.pogona-great.ts.net/llm-rankings/`

理由：不新增外部端口、与现有 tmeet-ui 同域名共存；`--set-path` 的前缀剥离已实测。**前提**是阶段 2 完成 Host 白名单与相对 API 改造，且实施时先备份 `tailscale serve status --json`、添加后复核根路径仍为 tmeet-ui。

**方案 B（回退）**：Funnel 独立 8443：
```bash
sudo tailscale funnel --bg --yes --https=8443 http://127.0.0.1:8765
```
公开 URL：`https://algom.pogona-great.ts.net:8443/`

理由：不涉及路径前缀，UI 可保持根路径；代价是 URL 带 8443，部分网络环境可能拦截非 443 端口（tmeet-UI §15 的已知限制）。仅在方案 A 实测失败时启用，且同样不得影响 443 的 `/` → 8787。

> 绝不要使用 `sudo tailscale funnel reset`：它会一并移除 tmeet-ui 的根映射（当前唯一公开服务）。

## 3. 公开面安全设计（Architect 定稿，2026-11-11 合并）

> 本节合并自 `docs/DEPLOY-CLOUD-security.md`（Architect 定稿）。结论：**采用 PUBLIC_READONLY 只读模式，不用 ADMIN_TOKEN**；匿名浏览需求下公开面给零能力优于给鉴权能力，token 方案仅记录为演进选项。

### 3.1 serve_ui.py 安全面现状（实测审查）

| 机制 | 现状 | 公开部署判定 |
|---|---|---|
| 监听绑定 | 默认 `127.0.0.1`；Docker 内 `0.0.0.0` + compose 只发布 `127.0.0.1:8765` | ✅ 保留（云端同构：容器 0.0.0.0 + 宿主回环发布，Funnel 是唯一公开入口） |
| Host 白名单 | `_host_ok()` 仅 `127.0.0.1/localhost/::1`（b5 已修 IPv6 解析） | ❌ **P1 阻断**：DevOps 实测 Funnel 转发保留 `Host: algom.pogona-great.ts.net` → 全站 403 |
| Origin 检查（POST） | 仅当请求**带** Origin 时校验同源（:246-252） | ❌ **P2 缺口**：无 Origin 的直接 POST（curl）绕过该检查 → 匿名可触发 `/api/update` |
| `/api/update` | 无鉴权；白名单分组；固定执行 `uv run refresh_data.py`（无任意命令注入面） | ❌ 公开即「匿名烧 key 配额 + 写 bind mount」；命令本身无注入，但能力不该匿名可用 |
| `/api/status` | 返回管线运行状态与**最近 120 行管线日志** | ⚠️ P3：公开面无需，且日志可能含命令输出细节 |
| 静态文件 | `ui/` 内除 `.py/.pyc/.pyo` 外全放行（负向清单 + `relative_to` 防穿越） | ⚠️ P4：负向清单=未来误放文件即暴露；公开面应正向白名单 |
| `/api/ping` | 返回 pid、data.js mtime | ⚠️ P8：低敏感，公开模式精简 |
| UI 请求路径 | `fetch("/api/...")` 根绝对路径 | ⚠️ P5：子路径部署需相对化（DevOps 事实 2） |

### 3.2 公开数据敏感面扫描（实测）

| 目标 | 命令 | 结果 |
|---|---|---|
| `ui/data.js` | grep `sk-or/sk_ze/Bearer/secrets.env/API_KEY/Authorization/127.0.0.1/100.113/ts.net/ubuntu/D:\` 等模式 | **0 命中** |
| `ui/data.json` | 同上 + 逐模式定位 | 唯一命中为 `sk_` **假阳性**（`cost_per_task_p50`/`output_tokens_per_task_p50` 字段名内含 `sk_`）；无真实凭据 |
| `ui/index.html` | 同上 | 仅帮助文案含 `127.0.0.1:8765`（本地更新指引，非泄露） |
| `raw/` 取证字段 | （QA 2026-11-11 已扫 471 文件） | `transport.auth` 仅 `checked/usage/limit/is_free_tier/source`，无 key 本体 |

**结论：`ui/data.js`、`ui/data.json`、`ui/index.html` 均可匿名公开，不含 key、内网 IP、账号信息。** 一处低敏感披露记录在案：`transport.auth.source="AI-settings/secrets/secrets.env"` 透露 key 存放**路径约定**（不含值、不含主机名）——可接受；若要求极致可后续脱敏为 `secrets-file`（Minor，不阻塞）。

镜像面（`Dockerfile: COPY . /app`）：
- **P6**：`docker-compose.yml` 透传 3 个 key env（`LLMSTAT_API_KEY` / 备用 `LLMSTAT_API_KEY1` / OpenRouter key）+ `.:/app` 可写 bind mount——云端 compose 必须全部剥离。
- **P7**：`.dockerignore` 仅 5 行，未排除 `.env`、`*.key`、`secrets.env`、`archive/`、`csv/`——任何未来误放进项目目录的秘密文件会直接进镜像；`archive/` 探测脚本也入镜像（含 secrets 路径约定）。需增补（见 §3.6）。

### 3.3 公开只读模式设计（Decision）

两个独立环境变量（云端都设；本地不设=现状完全不变）：

```
PUBLIC_READONLY=1      # 能力面：下线一切可变状态
PUBLIC_HOSTS=algom.pogona-great.ts.net,127.0.0.1,localhost,::1   # 追加进 _host_ok() 白名单（逗号分隔，可多值）
```

| 请求 | 本地默认（两变量未设） | PUBLIC_READONLY=1 |
|---|---|---|
| GET `/`、`/index.html`、`/data.js`、`/data.json`、`/preview/*.png` | 200（现状） | 200（正向白名单内） |
| GET 其他 `ui/` 静态文件 | 200（负向清单） | **404**（白名单外一律 404，不区分 403/404 以免探测信息） |
| GET `/api/ping` | 现状（含 pid/mtime） | 精简 `{ok, app, version, readonly:true}`（去 pid/mtime） |
| GET `/api/status` | 现状（含日志） | **404** |
| POST `/api/update`（含无 Origin 的直连） | 现状可用 | **404**（不广播端点存在；容器日志留一行取证） |
| Host 不在白名单 | 403 | 403（白名单=回环 + PUBLIC_HOSTS） |
| `.py/.pyc/.pyo` | 404（b5 已修） | 404 |

响应头（公开模式追加）：`X-Content-Type-Options: nosniff`、`Referrer-Policy: no-referrer`。CSP 不做（index.html 单文件内联脚本需 `unsafe-inline`，收益低）。

### 3.4 UI 适配（Frontend，P5 一并修）

- `index.html` 的 `fetch("/api/...")` 改相对路径 `api/...`（子路径/Funnel 均适配）；
- 读 `ping.readonly=true` → 隐藏「🔄 一键更新数据」按钮与本地服务启动指引文案（:1994-1996 帮助文案同步隐藏）；
- file:// 静态模式现状保留。

### 3.5 云端 compose 差异（P6）

| 项 | 本地 compose | 云端 cloud compose |
|---|---|---|
| key env ×3 | 透传 | **不设置**（镜像内取数永远不跑） |
| bind mount | `.:/app`（可写，更新回写） | **不挂**（推荐；镜像为唯一真源）；若确需热替换 `data.js` 才用 `.:/app:ro`，容器永不可写 |
| PUBLIC_READONLY / PUBLIC_HOSTS | 不设 | `1` / `algom.pogona-great.ts.net` + 回环 `127.0.0.1/localhost/::1` |
| 镜像 tag | latest | 版本号（v2.2.x / cloud-<sha>），不用 latest |
| 端口 | 127.0.0.1:8765 | `127.0.0.1:8765`（DevOps 实测空闲，优先；Architect 原文 8766 为备选） |

云端数据更新=**镜像版本发布**：本地全量更新 → build → save → scp → load → `up -d`（与部署同路径，符合「服务器不 --build」约束）；不在公开容器内取数。

### 3.6 .dockerignore 增补（P7）

```gitignore
.env
.env.*
*.key
secrets.env
archive/
csv/
```

（`csv/` 为可再生数据，出镜像减体积；`archive/` 探测脚本不应入镜像。）

### 3.7 备选方案记录（不采用 ADMIN_TOKEN）

**ADMIN_TOKEN**（POST 需 `X-Admin-Token` 匹配 env，`hmac.compare_digest` 比较）：能满足「显式鉴权」路线，但会引入新的密钥管理面（token 泄露=单 key 控制），而需求本身是**匿名公开浏览**——按最小权限原则，公开面给零能力优于给鉴权能力。记录为演进选项：将来若需「远程触发更新」，用 SSH 通道或 token 方案再评估，不在本期。

### 3.8 安全风险与 curl 验收清单（Architect 定稿摘要）

| # | 风险 | 缓解 |
|---|---|---|
| R1 | Funnel 域名变更/新增域名 → 403 | PUBLIC_HOSTS 一行 env，重拉容器即生效 |
| R2 | data.js ~2 MB 匿名可拉，带宽滥用 | Funnel 自带限速；可选 `Cache-Control: public, max-age=300`（公开模式无「更新即时生效」诉求） |
| R3 | 目录穿越/路径注入 | 既有 `resolve()+relative_to` 防御保留 + 正向白名单双保险 |
| R4 | 服务器 `docker logs` 含访问日志（来源 IP） | 服务器管理面，非公开面；不进公开数据/公开日志 |
| R5 | 镜像内含 raw/、docs/（无秘密，QA 已扫） | 接受；`.dockerignore` 收紧后 archive/ 出镜 |
| R6 | serve_ui 未来演进引入新端点忘记进只读矩阵 | Reviewer 评审项：新增端点必须先声明公开行为（默认 404） |

验收 curl（公开模式）：
1. `curl -X POST .../api/update`（**不带 Origin**）→ **404**；`GET /api/status` → 404；`GET /api/ping` → `readonly:true` 且无 `pid`;
2. `curl -H 'Host: algom.pogona-great.ts.net' .../` → 200；`-H 'Host: evil.com'` → 403;
3. `GET /serve_ui.py` → 404；`GET /data.js` → 200；`GET /source_registry.py` → 404；`GET /README.md` → 404;
4. 白名单外静态文件（如放一个测试文件进 ui/）→ 404;
5. `docker save` 的 tar 内 `grep -r "sk-or-v1-\|sk_ze_"` 0 命中；compose inspect 无三个 key env;
6. 本地回归：不设两变量 → 行为与现状逐项一致（update API 可用、ping 含 pid、静态负向清单）。

### 3.9 更新接口的运营约束

- 更新只在**本机**执行：本机 `refresh_data.py` 更新数据 → 重建 `data.js` → 本机构建镜像 → save/scp/load → 服务器 `up -d --force-recreate`。
- 服务器容器不挂载宿主源码，不允许 `--build`，也不放任何 key；即使有人误触发，也没有可执行的取数凭据。
- 更新发布遵循 §5 的备份/回滚流程。

## 4. 资源评估

| 资源 | 需求估算 | 服务器现状 | 结论 |
|---|---|---|---|
| 磁盘 | 镜像 ~644MB（save tar 148.2MB 实测），容器层/镜像解压后约 0.6–1GB | 30G 可用（38% 已用） | 充足 |
| 内存 | 本地容器 38.6MiB；峰值 < 150MB | 1.2Gi 可用 + 1.9Gi Swap | 充足；不运行更新管线 |
| CPU | 静态 HTTP 服务，近 0 | 2 vCPU，load 0.08 | 充足 |
| 端口 | 8765 一个回环端口 | 8765 空闲 | 无冲突 |
| 传输 | 本地 save tar 148.2MB（实测） | scp 20MB 实测 77.81s（约 0.26MB/s）；148MB 预计约 10 分钟 | 可行；发布窗口预留传输时间，避免中途重试 |

## 5. 构建与发布步骤（本机 build → save → scp → load；服务器不 build）

### 5.1 本机构建与打包

```powershell
cd D:\Donald\AI-projects\AI-workspace\llm-rankings
git status --short                     # 期望 clean；发布前确认提交点
$tag = "cloud-20261111-" + (git rev-parse --short HEAD)

# 构建带不可变 tag 的镜像（也可 docker compose build 后 docker tag）
# 先按 §3.6 更新 .dockerignore（.env/*.key/secrets.env/archive/csv 出镜），再 build
docker build -t "llm-rankings-ui:$tag" .
docker save "llm-rankings-ui:$tag" -o ".deploy-tmp\llm-rankings-ui-$tag.tar"
Get-FileHash ".deploy-tmp\llm-rankings-ui-$tag.tar" -Algorithm SHA256
# 记录 SHA256，随包传给服务器端核对
```

> 实测：同镜像 `docker save` 产物 148.2MB；不要把 tar 提交到 git（`.deploy-tmp/` 只作临时目录）。

### 5.2 传输与服务器加载

```bash
# 本机
scp ".deploy-tmp/llm-rankings-ui-$tag.tar" ubuntu@100.113.37.25:/tmp/
ssh ubuntu@100.113.37.25
```

```bash
# 服务器（ubuntu）
sha256sum /tmp/llm-rankings-ui-$tag.tar     # 与本机 Get-FileHash 核对
sudo mkdir -p /opt/llm-rankings
sudo chown ubuntu:ubuntu /opt/llm-rankings
# 将 deploy/docker-compose.cloud.yml 写到 /opt/llm-rankings/docker-compose.yml
# .env:
#   LLM_RANKINGS_IMAGE=llm-rankings-ui:$tag
#   PUBLIC_READONLY=1
#   PUBLIC_HOSTS=algom.pogona-great.ts.net,127.0.0.1,localhost,::1
docker load -i /tmp/llm-rankings-ui-$tag.tar
docker images | grep llm-rankings-ui
cd /opt/llm-rankings
docker compose up -d --force-recreate
docker ps --filter name=llm-rankings-ui --format '{{.Names}} | {{.Status}} | {{.Ports}}'
curl -fsS http://127.0.0.1:8765/api/ping
```

### 5.3 Funnel 挂载与验证

```bash
# 变更前备份（只读快照，用于人工还原参照）
sudo tailscale serve status --json > /opt/llm-rankings/tailscale-serve-before-$(date +%Y%m%d-%H%M).json
sudo tailscale funnel status

# 添加路径（方案 A）
sudo tailscale funnel --bg --yes --set-path /llm-rankings http://127.0.0.1:8765

# 验证：根仍是 tmeet-ui，新路径指向 llm-rankings
sudo tailscale funnel status
curl -fsS -o /dev/null -w 'root=%{http_code} time=%{time_total}\n' https://algom.pogona-great.ts.net/
curl -fsS -o /dev/null -w 'llm=%{http_code} time=%{time_total}\n' https://algom.pogona-great.ts.net/llm-rankings/
```

若方案 A 不可行，按 §2.3 方案 B 切换到 8443；切换前同样保留 `tailscale serve status --json`。

## 6. 回滚方案

### 6.1 应用镜像回滚

```bash
# 发布前在服务器保留旧镜像标签（示例）
docker tag llm-rankings-ui:<old-tag> llm-rankings-ui:rollback-$(date +%Y%m%d-%H%M) || true

# 回滚：把 compose 的 LLM_RANKINGS_IMAGE 改回旧 tag，再重建
cd /opt/llm-rankings
# 编辑 .env：LLM_RANKINGS_IMAGE=llm-rankings-ui:<old-tag>
docker compose up -d --force-recreate
curl -fsS http://127.0.0.1:8765/api/ping
```

若新容器启动失败且旧镜像在本地存在，可 `docker compose down` 后用旧 tag 重新 `up -d`；不会影响 tmeet-ui 或 dsh-web。

### 6.2 Funnel 回滚

```bash
# 只移除本次新增路径，保留 tmeet-ui 的 / → 127.0.0.1:8787
sudo tailscale serve --set-path /llm-rankings off
sudo tailscale funnel status       # 期望只剩 / → 127.0.0.1:8787
curl -fsS -o /dev/null -w '%{http_code}\n' https://algom.pogona-great.ts.net/
```

> 实测说明：`tailscale serve --set-path /__probe_never__ off` 对不存在路径返回 `handler does not exist`，证明该删除语法有效；实际部署后按同一命令删除 `/llm-rankings`。
> **禁止** `tailscale funnel reset`（会把 tmeet-ui 根入口一并清掉）。

### 6.3 全链路回滚顺序

1. 先摘 Funnel 路径（公网立刻不可达）；
2. 回退/停止 llm-rankings 容器；
3. 复核 tmeet-ui `curl http://127.0.0.1:8787/ready` 与 Funnel 根 200；
4. 保留 `/opt/llm-rankings` 与旧镜像 tag，便于复查或重新发布。

## 7. 风险与未验证项

| 级别 | 风险 | 影响 | 处置 |
|---|---|---|---|
| **Blocker（代码）** | `_host_ok()` 不含 Funnel 域名 → 公开访问全站 403 | 无法公开浏览 | 阶段 2 增加 `PUBLIC_HOSTS`；部署验收必测 Host 200 |
| **Blocker（安全）** | `POST /api/update` 无鉴权，Funnel 可达回环 | 任何人可触发取数/耗资源 | 阶段 2 `PUBLIC_READONLY=1` 默认拒绝（404）；UI 隐藏入口；验收用匿名 POST 断言 404 |
| **Major（镜像面 P6/P7）** | 云端 compose 若沿用本地 compose 会透传 3 个 key env + `.:/app` 可写挂载；`.dockerignore` 未排除 `.env/*.key/secrets.env/archive/csv` | 密钥可能进镜像、容器可写宿主工作区 | 独立 cloud compose 零 key、无写挂载；`.dockerignore` 按 §3.6 增补后再 build |
| Major | 子路径下绝对 `/api/*` 落到 tmeet-ui | 页面数据正常但 API 探测失败/误报 | 阶段 2 改相对路径；浏览器 Network 验收 |
| Major | Funnel 多路径添加可能与现有根 handler 冲突 | tmeet-ui 公开入口可能受影响 | 实施前 `serve status --json` 留档；添加后立即 curl 根路径；失败按 §6.2 删除新路径；兜底 8443 |
| Minor | 服务器内存仅 1.2Gi 可用 | 若误跑更新管线可能 OOM | 云端只读、不注入 key、不挂载源码；不在服务器执行 refresh |
| Minor | Docker Hub 不可达（已实测） | 服务器 build 会失败 | 只用 save/scp/load；compose 不写 build |
| 信息 | Tailscale Funnel 大陆直连常 000（tmeet §15 实测） | 大陆访问不稳定 | 公开地址主要面向境外/港澳台；必要时另配 Cloudflare/域名 |
| 信息 | 公开面无登录，任何人可读全部榜单 | 数据公开（用户已确认） | 只读内容不含密钥与个人数据；后续可加访问控制 |

### 未验证项（如实标注）

- Funnel **实际添加 `/llm-rankings` 路径**尚未执行（Stage 1 只做了 tailnet-only 8443 路径语义探针，未改 443 生产 Funnel）。
- `PUBLIC_READONLY` / `PUBLIC_HOSTS` 代码尚未实现（Stage 2 待办）。
- 公网浏览器（非本机 curl）访问 `https://.../llm-rankings/` 尚未验证。
- 整包 148.2MB 镜像 scp 的实际耗时未实测（20MB 测试 77.81s，按线性外推约 10 分钟；部署时以真实传输为准）。
- tmeet-ui 的 SSH 部署脚本未发现独立脚本文件（只有 `open-cloud.bat` 快捷方式）；登录方式以 `~/.ssh/config` 的 `TencentCloud` 配置为准，已实测。

## 8. 验收清单（建议 Stage 3/4 使用）

- [ ] `ssh -o BatchMode=yes TencentCloud 'docker ps'` 显示 `llm-rankings-ui` healthy，`tmeet-ui` 仍 healthy。
- [ ] 服务器 `ss -ltn`：`127.0.0.1:8765` 监听，`127.0.0.1:8787` 与 `100.113.37.25:3080` 不受影响。
- [ ] `curl http://127.0.0.1:8765/api/ping` 返回 `{"ok":true,...}`。
- [ ] `curl https://algom.pogona-great.ts.net/llm-rankings/` 返回 200，页面含「有效数据基础」。
- [ ] `curl https://algom.pogona-great.ts.net/` 仍为 tmeet-ui（200）。
- [ ] 匿名 `POST https://.../llm-rankings/api/update` 返回 404；页面无更新按钮。
- [ ] 服务器容器内无数据源 key 环境变量（`docker exec ... env | grep -E 'LLMSTAT|OPENROUTER'` 为空）。
- [ ] 全仓/镜像 secret 扫描 0 命中。
- [ ] 回滚演练：`tailscale serve --set-path /llm-rankings off` 后根路径仍 200，重新加回后 llm 路径 200。

## 9. 待办与 owner

| # | 事项 | Owner | 状态 |
|---|---|---|---|
| 1 | 实现 `PUBLIC_READONLY` / `PUBLIC_HOSTS` / 正向静态白名单 / 相对 API / 隐藏更新入口 | Backend + Frontend（Architect 定契约） | 待阶段 2 |
| 2 | 生成 `deploy/docker-compose.cloud.yml`、更新 `.dockerignore`（P7）与发布脚本（build/save/scp/load） | DevOps | 待阶段 2 |
| 3 | 按 §5 构建镜像并首次部署 | DevOps | 待用户/Chief 放行 |
| 4 | Funnel `/llm-rankings` 挂载 + 根路径回归 | DevOps | 待部署阶段 |
| 5 | 独立验收（UI 六 tab、匿名 POST、截图、secret 扫描） | QA | 待阶段 4 |

---

### 变更记录

- 2026-11-11：Stage 1 初稿，完成 SSH/Docker/资源/端口/Tailscale/Funnel/Hub/镜像体积与 Host/路径语义实测。
- 2026-11-11：合并 Architect 定稿的公开面安全节（`docs/DEPLOY-CLOUD-security.md`），采用 PUBLIC_READONLY（不用 ADMIN_TOKEN），补充 P6/P7 镜像面与 `.dockerignore` 增补。
