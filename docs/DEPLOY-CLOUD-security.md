# DEPLOY-CLOUD · 公开面安全设计（Architect 定稿，供合并进 DEPLOY-CLOUD-plan.md §3）

- 作者：Architect（2026-11-11）；基于本机实测 + DevOps 提供的 Funnel 实测事实
- 结论先行：**采用 PUBLIC_READONLY 只读模式**（非 ADMIN_TOKEN）：匿名可读、更新/取数 API 整体下线、静态文件正向白名单、云端容器零 key 零可写挂载。本地默认行为完全不变。

## 1. serve_ui.py 安全面现状（实测审查）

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

## 2. 公开数据敏感信息扫描（实测）

| 目标 | 命令 | 结果 |
|---|---|---|
| `ui/data.js` | grep `sk-or/sk_ze/Bearer/secrets.env/API_KEY/Authorization/127.0.0.1/100.113/ts.net/ubuntu/D:\` 等模式 | **0 命中** |
| `ui/data.json` | 同上 + 逐模式定位 | 唯一命中为 `sk_` **假阳性**（`cost_per_task_p50`/`output_tokens_per_task_p50` 字段名内含 `sk_`）；无真实凭据 |
| `ui/index.html` | 同上 | 仅帮助文案含 `127.0.0.1:8765`（本地更新指引，非泄露） |
| `raw/` 取证字段 | （QA 2026-11-11 已扫 471 文件） | `transport.auth` 仅 `checked/usage/limit/is_free_tier/source`，无 key 本体 |

**结论：`ui/data.js`、`ui/data.json`、`ui/index.html` 均可匿名公开，不含 key、内网 IP、账号信息。** 一处低敏感披露记录在案：`transport.auth.source="AI-settings/secrets/secrets.env"` 透露 key 存放**路径约定**（不含值、不含主机名）——可接受；若要求极致可后续脱敏为 `secrets-file`（Minor，不阻塞）。

镜像面（`Dockerfile: COPY . /app`）：
- **P6**：`docker-compose.yml` 透传 3 个 key env（LLMSTAT_API_KEY / 备用 / OPENROUTER_API_KEY）+ `.:/app` 可写 bind mount——云端 compose 必须全部剥离。
- **P7**：`.dockerignore` 仅 5 行，未排除 `.env`、`*.key`、`secrets.env`、`archive/`、`csv/`——任何未来误放进项目目录的秘密文件会直接进镜像；`archive/` 探测脚本也入镜像（含 secrets 路径约定）。需增补。

## 3. 公开只读模式设计（Decision）

### 3.1 开关与行为矩阵

两个独立环境变量（云端都设；本地不设=现状完全不变）：

```
PUBLIC_READONLY=1      # 能力面：下线一切可变状态
PUBLIC_HOSTS=algom.pogona-great.ts.net   # 追加进 _host_ok() 白名单（逗号分隔，可多值）
```

| 请求 | 本地默认（两变量未设） | PUBLIC_READONLY=1 |
|---|---|---|
| GET `/`、`/index.html`、`/data.js`、`/data.json`、`/preview/*.png` | 200（现状） | 200（正向白名单内） |
| GET `data/rows/<table-id>.js`（R14 分片产物，见 MULTISOURCE-design §9.3） | （现不存在，404） | 分片落地后 **200**：白名单**按前缀放行 `data/rows/*.js`**，并保留 `resolve()+relative_to` 防穿越（只匹配 `ui/data/rows/` 下、后缀 `.js` 的文件；`..`/绝对路径仍 403/404）；分片未落地前该规则不生效 |
| GET 其他 `ui/` 静态文件 | 200（负向清单） | **404**（白名单外一律 404，不区分 403/404 以免探测信息） |
| GET `/api/ping` | 现状（含 pid/mtime） | 精简 `{ok, app, version, readonly:true}`（去 pid/mtime） |
| GET `/api/status` | 现状（含日志） | **404** |
| POST `/api/update`（含无 Origin 的直连） | 现状可用 | **404**（不广播端点存在；容器日志留一行取证） |
| Host 不在白名单 | 403 | 403（白名单=回环 + PUBLIC_HOSTS） |
| `.py/.pyc/.pyo` | 404（b5 已修） | 404 |

响应头（公开模式追加）：`X-Content-Type-Options: nosniff`、`Referrer-Policy: no-referrer`。CSP 不做（index.html 单文件内联脚本需 `unsafe-inline`，收益低）。

### 3.2 UI 适配（Frontend，P5 一并修）

- `index.html` 的 `fetch("/api/...")` 改相对路径 `api/...`（子路径/Funnel 均适配）；
- 读 `ping.readonly=true` → 隐藏「🔄 一键更新数据」按钮与本地服务启动指引文案（:1994-1996 帮助文案同步隐藏）；
- file:// 静态模式现状保留。

### 3.3 云端 compose（docker-compose.cloud.yml，独立文件不动本地 compose）

| 项 | 本地 compose | 云端 cloud compose |
|---|---|---|
| key env ×3 | 透传 | **不设置**（镜像内取数永远不跑） |
| bind mount | `.:/app`（可写，更新回写） | **不挂** 或 `.:/app:ro`（推荐 ro：可热替换 data.js，但容器永不可写） |
| PUBLIC_READONLY / PUBLIC_HOSTS | 不设 | `1` / funnel 域名 |
| 镜像 tag | latest | 版本号（v2.2.x），不用 latest |
| 端口 | 127.0.0.1:8765 | 127.0.0.1:8766（避免与本地 8765 语义混淆；以 DevOps 端口探测为准，不与 tmeet-ui 8787 / dsh-web 3080 冲突） |

云端数据更新=**镜像版本发布**：本地全量更新 → build → save → scp → load → `up -d`（与部署同路径，符合「服务器不 --build」约束）；不在公开容器内取数。

### 3.4 .dockerignore 增补（防未来误放）

```
.env
.env.*
*.key
secrets.env
archive/
csv/
```

（`csv/` 为可再生数据，出镜像减体积；`archive/` 探测脚本不应入镜像。）

### 3.5 备选方案记录（不采用）

**ADMIN_TOKEN**（POST 需 `X-Admin-Token` 匹配 env，`hmac.compare_digest` 比较）：能满足「显式鉴权」路线，但会引入新的密钥管理面（token 泄露=单 key 控制），而需求本身是**匿名公开浏览**——按最小权限原则，公开面给零能力优于给鉴权能力。记录为演进选项：将来若需「远程触发更新」，用 SSH 通道或 token 方案再评估，不在本期。

## 4. 风险清单（部署后残余）

| # | 风险 | 缓解 |
|---|---|---|
| R1 | Funnel 域名变更/新增域名 → 403 | PUBLIC_HOSTS 一行 env，重拉容器即生效 |
| R2 | data.js ~2 MB 匿名可拉，带宽滥用 | Funnel 自带限速；可选对 `data.js` 设 `Cache-Control: public, max-age=300`（公开模式无「更新即时生效」诉求，无冲突） |
| R3 | 目录穿越/路径注入 | 既有 `resolve()+relative_to` 防御保留 + 正向白名单双保险 |
| R4 | 服务器 `docker logs` 含访问日志（来源 IP） | 服务器管理面，非公开面；不入公开日志（合规随服务器现有策略） |
| R5 | 镜像内含 raw/、docs/（无秘密，QA 已扫） | 接受；`.dockerignore` 收紧后 archive/ 出镜 |
| R6 | serve_ui 未来演进引入新端点忘记进只读矩阵 | Reviewer 评审项：新增端点必须先声明公开行为（默认 404） |

## 5. 验收清单（QA/Reviewer 用，全部可 curl 复现）

1. `PUBLIC_READONLY=1` 起服务：`curl -X POST .../api/update`（**不带 Origin**）→ **404**；`GET /api/status` → 404；`GET /api/ping` → `readonly:true` 且无 `pid` 字段
2. `curl -H 'Host: algom.pogona-great.ts.net' .../` → 200；`-H 'Host: evil.com'` → 403
3. `GET /serve_ui.py` → 404；`GET /data.js` → 200；`GET /source_registry.py` → 404；`GET /README.md`（ui/ 外）→ 404
4. 白名单外静态文件（如放一个测试文件进 ui/）→ 404
4b. 分片落地后：`GET data/rows/<合法表id>.js` → 200（gzip 生效）；`GET data/rows/../../serve_ui.py`、`GET data/rows/x.html`、`GET data/rows/<表id>.json` → 403/404（前缀+后缀+`relative_to` 三重拦截）
5. 镜像验证：`docker save` 的 tar 内 `grep -r "sk-or-v1-\|sk_ze_"` 0 命中；compose inspect 无三个 key env
6. 本地回归：不设两变量 → 行为与现状逐项一致（update API 可用、ping 含 pid、静态负向清单）
