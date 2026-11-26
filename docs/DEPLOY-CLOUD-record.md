# llm-rankings UI 云端 Docker 部署记录（Stage 2）

- 日期：2026-11-11 23:35–23:51 CST
- 目标服务器：`100.113.37.25`（Tailscale `algom`，Ubuntu 24.04.4 LTS）
- 部署提交：`b8f31c69ccfa488d73cd6edb4828c581b8ac0b18`（`b8f31c6`，含 Backend `5c64d4e` + Frontend `b8f31c6`）
- 云端镜像：`llm-rankings-ui:cloud-20261111-b8f31c6`
- 云端目录：`/opt/llm-rankings/`（`docker-compose.yml` + `.env`，无源码挂载、无 key env）
- 公开入口：`https://algom.pogona-great.ts.net/llm-rankings/`
- 部署方式：本机 `docker build` → `docker save` → `scp` → 服务器 `docker load` → `docker compose up -d --force-recreate`（服务器未执行 `--build`）

## 1. 构建

```powershell
cd D:\Donald\AI-projects\AI-workspace\llm-rankings
git rev-parse HEAD
# b8f31c69ccfa488d73cd6edb4828c581b8ac0b18
docker build --platform linux/amd64 -t llm-rankings-ui:cloud-20261111-b8f31c6 .
# build_exit=0
```

构建结果（关键输出）：

```text
naming to docker.io/library/llm-rankings-ui:cloud-20261111-b8f31c6 done
build_exit=0
```

## 2. 打包与校验

```powershell
docker save llm-rankings-ui:cloud-20261111-b8f31c6 -o .deploy-tmp\llm-rankings-ui-cloud-20261111-b8f31c6.tar
Get-FileHash ... -Algorithm SHA256
```

实测输出：

```text
save_ok size_mb=148.24 sha256=EED10D5C5AED11C180262E999FF4880633584EF73D911FFF75A8131D67701B83
```

服务器侧：

```bash
sha256sum /tmp/llm-rankings-ui-cloud-20261111-b8f31c6.tar
# eed10d5c5aed11c180262e999ff4880633584ef73d911fff75a8131d67701b83  /tmp/llm-rankings-ui-cloud-20261111-b8f31c6.tar
stat -c 'tar_bytes=%s' /tmp/llm-rankings-ui-cloud-20261111-b8f31c6.tar
# tar_bytes=155439104
```

SHA256 与本机一致。

## 3. 传输

```powershell
scp -o BatchMode=yes -o ConnectTimeout=10 `
  .deploy-tmp\llm-rankings-ui-cloud-20261111-b8f31c6.tar `
  TencentCloud:/tmp/llm-rankings-ui-cloud-20261111-b8f31c6.tar
```

实测输出：`scp_exit=0`（后台任务完成，服务器 tar 155,439,104 字节，与本机一致）。

传输耗时参考：20MB 测试 77.81s（约 0.26MB/s），148.2MB 实际约 10 分钟；部署窗口已预留。

## 4. 服务器加载与启动

```bash
ssh ubuntu@100.113.37.25
cd /opt/llm-rankings
docker load -i /tmp/llm-rankings-ui-cloud-20261111-b8f31c6.tar
# Loaded image: llm-rankings-ui:cloud-20261111-b8f31c6
docker images llm-rankings-ui --format '{{.Repository}}:{{.Tag}} | {{.ID}} | {{.Size}}'
# llm-rankings-ui:cloud-20261111-b8f31c6 | 79d4cb8a4ecd | 636MB
docker compose up -d --force-recreate
# Network llm-rankings_default Created
# Container llm-rankings-ui Created/Started
```

`docker compose ps`：

```text
NAME              IMAGE                                    COMMAND                   SERVICE   CREATED          STATUS                    PORTS
llm-rankings-ui   llm-rankings-ui:cloud-20261111-b8f31c6   "uv run ui/serve_ui.…"   ui        57 seconds ago   Up 56 seconds (healthy)   127.0.0.1:8765->8765/tcp
```

`docker inspect`：

```text
image=sha256:79d4cb8a4ecda1018fc501d67e52dfcf0b8b2f4ed1f34d8c934f8e37595b82fd status=running health=healthy
```

健康等待：`health=running/healthy after 2s`。

## 5. 容器内自检与端口

```bash
curl -fsS http://127.0.0.1:8765/api/ping
# {"ok": true, "app": "llm-rankings-ui", "version": "2.1.0", "readonly": true}
docker exec llm-rankings-ui uv run source_registry.py
# 8 组 / raw 合计表数：318（已登记组 318）
ss -ltn | grep -E ':(8765|8787)\b'
# LISTEN 127.0.0.1:8765
# LISTEN 127.0.0.1:8787
```

## 6. Funnel 配置（只追加子路径，未动根路径）

变更前备份：`/opt/llm-rankings/tailscale-serve-before-20261111-2334.json`。

```bash
sudo tailscale funnel --bg --yes --set-path /llm-rankings http://127.0.0.1:8765
```

变更后 `tailscale funnel status`：

```text
# Funnel on:
#     - https://algom.pogona-great.ts.net

https://algom.pogona-great.ts.net (Funnel on)
|-- /             proxy http://127.0.0.1:8787
|-- /llm-rankings proxy http://127.0.0.1:8765
```

根 `/` 仍指向 tmeet-ui `127.0.0.1:8787`，未改 tmeet 配置。

## 7. 公网验收（本机实测，2026-11-11 23:51 CST）

| 检查 | 命令/URL | 结果 |
|---|---|---|
| Funnel 根仍为 tmeet | `curl https://algom.pogona-great.ts.net/` | **200**，0.746s，页面含 `tmeet/腾讯会议` 标记，410,618 bytes |
| llm 页面 | `curl https://algom.pogona-great.ts.net/llm-rankings/` | **200**，112,693 bytes，含「有效数据基础」 |
| 无尾斜杠 | `curl https://algom.pogona-great.ts.net/llm-rankings` | **200** |
| `/api/ping` | 同上路径 `/api/ping` | **200**，`{"ok":true,"app":"llm-rankings-ui","version":"2.1.0","readonly":true}` |
| `/api/status` | 同上 | **404** |
| `POST /api/update`（无 Origin） | 同上 | **404** |
| `data.js` | 同上 | **200** |
| `serve_ui.py` | 同上 | **404** |
| `README.md` | 同上 | **404** |
| `preview/01-capability-top30.png` | 同上 | **200** |

容器日志同时记录：`public-readonly: blocked POST /api/update` → `POST /api/update HTTP/1.1 404`。

## 8. 本地服务回归

```text
llm-rankings-ui | Up 3 hours (healthy) | 127.0.0.1:8765->8765/tcp
```

本地 8765 容器未受云端部署影响；本机 `/api/ping` 实测仍返回原有非只读字段：

```json
{"ok": true, "app": "llm-rankings-ui", "version": "2.1.0", "pid": 9, "last_update": null, "data_js": 1794407455716772400}
```

## 9. 镜像面检查

- 云端容器 `docker inspect llm-rankings-ui` 的 `Config.Env`：`TZ=Asia/Shanghai`、`PUBLIC_READONLY=1`、`PUBLIC_HOSTS=algom.pogona-great.ts.net,127.0.0.1,localhost,::1` + 基础 Python 环境变量；**无 `LLMSTAT_API_KEY` / `LLMSTAT_API_KEY1` / OpenRouter key**。
- 云端容器 `Mounts`：`[]`（无 bind mount、无卷）。
- 镜像内 `find /app -maxdepth 3 \( -name '.env' -o -name '*.key' -o -name 'secrets.env' \) -print` → `scan_done`（0 个文件）。
- 镜像 `636MB`；`.dockerignore` 已排除 `csv/`、`archive/`、`.env*`、`secrets.env`、`*.key`。
- 说明：基础 `python:3.12-slim` 自带的 `GPG_KEY` 是官方镜像的公开签名公钥（非数据源凭据、非本项目 secret），不属于密钥注入。

## 10. 回滚

### 10.1 应用回滚

```bash
cd /opt/llm-rankings
# 将 .env 的 LLM_RANKINGS_IMAGE 改回上一稳定 tag（本机/服务器需已 docker load 对应 tag）
docker compose up -d --force-recreate
curl -fsS http://127.0.0.1:8765/api/ping
```

### 10.2 Funnel 回滚（只摘子路径）

```bash
sudo tailscale serve --set-path /llm-rankings off
sudo tailscale funnel status     # 期望只剩 / → 127.0.0.1:8787
curl -fsS -o /dev/null -w '%{http_code}\n' https://algom.pogona-great.ts.net/
```

禁止 `tailscale funnel reset`（会清掉 tmeet-ui 根入口）。

## 11. 未验证/已知限制

- 公网浏览器真实渲染（Playwright 截图）由 QA 在阶段 3 验收；本记录仅含 curl HTTP 结果。
- 服务器重启后自启：compose `restart: unless-stopped`，未做整机重启演练（标「未验证」）。
- Funnel 大陆直连可能 000（tmeet-UI §15 实测限制），当前从本机/境外网络访问正常。

## 12. 交付判断

- 云端容器：`llm-rankings-ui` **healthy**，`127.0.0.1:8765`。
- 公开入口：`https://algom.pogona-great.ts.net/llm-rankings/` **200**，只读模式生效（update/status 404，ping readonly）。
- tmeet-ui 根入口：仍 **200**，未受影响。
- 本地服务：`127.0.0.1:8765` healthy，未受影响。
- 结论：**Stage 2 实际部署完成，可进入阶段 3 安全评审。**

## 13. Stage 4 加固重建（2026-11-12 00:15 CST）

触发：Reviewer 阶段 3 的 Minor①（镜像含 `raw/`、`docs/`、`deploy/`、部署文档）与 Minor②（缺 `X-Frame-Options`）。

- Backend 提交：`4a1545b`（`X-Frame-Options: DENY` 两种模式都发；`Server` 头去掉 Python 版本）。
- DevOps 提交：`39bd649`（`.dockerignore` 增 `raw/ docs/ deploy/ *.md`）。
- 构建：`docker build --platform linux/amd64 -t llm-rankings-ui:cloud-20261112-39bd649 .` → `build_exit=0`
- 打包：`docker save` → `save_ok size_mb=147.49 sha256=BCD69EE839AE1DED79BAC22966B74BC3CA23025CBEE9BCC9270845CEBD628BA0`
- 传输/加载：`scp_exit=0`；服务器 `sha256sum` 为 `bcd69ee839ae1ded79bac22966b74bc3ca23025cbee9bcc9270845cebd628ba0`（一致）；`docker load` → `Loaded image: llm-rankings-ui:cloud-20261112-39bd649`
- 服务器镜像：`llm-rankings-ui:cloud-20261112-39bd649 | 38a6160e3c89 | 629MB`；旧镜像 `llm-rankings-ui:cloud-20261111-b8f31c6 | 79d4cb8a4ecd | 636MB` 保留作回滚
- `docker compose up -d --force-recreate` → 容器 `llm-rankings-ui` **Up (healthy)**，`127.0.0.1:8765`，`health=running/healthy after 2s`
- 镜像内路径：`ABSENT /app/raw`、`ABSENT /app/docs`、`ABSENT /app/deploy`、`ABSENT /app/README.md`
- 容器 env：仅 `PUBLIC_READONLY=1` + `PUBLIC_HOSTS=...`（无数据源 key）；`Mounts=[]`
- 公网响应头：`HTTP/1.1 200 OK`、`Server: llm-rankings-ui/2.1.0`（无 `Python/`）、`X-Frame-Options: DENY`、`X-Content-Type-Options: nosniff`、`Referrer-Policy: no-referrer`
- 公网断言：`/` 200（tmeet 标记）、`/llm-rankings/` 200、`/api/ping` 200 readonly、`/api/status` 404、`POST /api/update` 404、`/data.js` 200、`/serve_ui.py` 404、`/README.md` 404、`preview/01-capability-top30.png` 200
- 本地 8765 回归：ping 仍含 `pid=9`，本地 compose 未动
- Funnel 未改动：`/` → 127.0.0.1:8787（tmeet），`/llm-rankings` → 127.0.0.1:8765

## 14. R14 云端同步（分片 + 前端修复，2026-11-13 02:40 CST）

触发：QA R14 验收 Pass（Frontend `7461432`），用户批准同步云端。

- HEAD：`ec32fc9`（含 `7461432` UI 修复、`7d46014` norm_bases、`2985960` 分片 loader）
- 打包方式：先 `uv run build_ui_data.py --split` → core **1,650,646 B** + **318** 个 `ui/data/rows/*.js`；再 build 镜像；构建完成后恢复本地默认全量 `ui/data.js`（**8,677,087 B / `15F5B31B`**），本地 8765 不受影响
- 镜像：`llm-rankings-ui:cloud-20261113-ec32fc9`；`docker save` tar **157.60MB**，SHA256 `FDBFBD989AD07D8F6A090D8A928549097D0ACF2B6ABEE0E51F542AA2EFA412CE`
- 服务器 `sha256sum` 一致；`docker load` → `Loaded image: llm-rankings-ui:cloud-20261113-ec32fc9`；`docker compose up -d --force-recreate` → **Up (healthy)**，`127.0.0.1:8765`
- 镜像内：core `1,650,646 B`、chunks `318`、`raw=NO`、`docs=NO`，无数据源 key env，`Mounts=[]`
- 公网响应头：`Server: llm-rankings-ui/2.1.0`（无 Python）、`Content-Encoding: gzip`、`Content-Length: 286112`、`Vary: Accept-Encoding`、`X-Frame-Options: DENY`、`X-Content-Type-Options: nosniff`、`Referrer-Policy: no-referrer`；单 chunk gzip `2,310 B`
- 公网断言：`/` 200；`/llm-rankings/` 200；`/api/ping` 200 `readonly:true`；`/api/status` 404；`POST /api/update` 404；`/data.js` 200；`/serve_ui.py`、`/README.md` 404
- **公网真实首屏**（Playwright，Funnel HTTPS）：`responseStart 118ms`、`DOMContentLoaded 210ms`、`loadEvent 876ms`；core transfer **286,412 B**，初始 **5** 个 chunk transfer 合计 **69,071 B**，`rowsSplit=true`、`tables=318`、console **0 errors / 0 warnings**
- Funnel 未改动：`/` → tmeet 8787，`/llm-rankings` → 8765；旧镜像 `cloud-20261112-39bd649` 保留作回滚

## 15. tmeet-UI 云端撤下（2026-11-13 09:30 CST）

用户明确授权：只清理云端容器/镜像与 Funnel 根路径指向；本地及云端文件目录保留。

- 撤下前：`tmeet-ui` 容器 Up 8 days (healthy)，`tmeet-ui:latest` 457MB；Funnel `/` → `127.0.0.1:8787`、`/llm-rankings` → `127.0.0.1:8765`；`free -h` used 761Mi / free 95Mi；`/opt/tmeet-ui` 文件数 70、980K
- 操作：
  - `cd /opt/tmeet-ui && docker compose -f docker-compose.yml -f docker-compose.prod.yml down` → 容器/网络移除
  - `docker rmi tmeet-ui:latest` → `Untagged` / `Deleted`
  - `sudo tailscale serve --set-path / off` → 仅移除根 handler，保留 `/llm-rankings`
- 撤下后：`docker ps -a` 仅 `llm-rankings-ui`；`docker images` 仅 3 个 llm-rankings 镜像；`127.0.0.1:8787` 已释放；Funnel 仅 `|-- /llm-rankings proxy http://127.0.0.1:8765`
- 公网：`https://algom.pogona-great.ts.net/` → **404**（无根 handler）；`/llm-rankings/` → **200**、`/api/ping` 200 readonly、`/api/status` 404、匿名 `POST /api/update` 404
- 文件保留：`/opt/tmeet-ui` 仍存在，文件数 **70**（与撤下前一致），`data`/`tmeet-data` 目录存在且 mtime 未变
- 资源：`free -h` used **761→716Mi**（free 95→140Mi；系统级差异含缓存，未做容器级 stats 快照）；`docker system df` images 1.928GB（3 个 llm 历史镜像保留回滚）
- 回滚（未执行）：如需恢复 tmeet，先从本地/备份 `docker load` tmeet 镜像，再在 `/opt/tmeet-ui` 执行 `docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d`，最后恢复 Funnel 根 `sudo tailscale funnel --bg --yes http://127.0.0.1:8787`；文件目录未删

## 16. R17 云端同步（cross/about 提速 + keep-alive + win_models，2026-11-13 15:40 CST）

- 代码：本机 HEAD `fc8ec1e`（含 `d849a90` 两页去全量 gate、`4844874` win_models、`fc8ec1e` HTTP/1.1 keep-alive）
- 构建：`uv run build_ui_data.py --split` → core **1,650,709 B** + **318** chunks；`docker build --platform linux/amd64 -t llm-rankings-ui:cloud-20261113-fc8ec1e`，`docker save` tar **157.7MB**，SHA256 `91EEE2E7...581B451`
- 传输：`scp` → 服务器 SHA256 一致 → `docker load`；`/opt/llm-rankings/.env` 的 `LLM_RANKINGS_IMAGE` 更新为新 tag → `docker compose up -d --force-recreate`；容器 **Up (healthy)**、`127.0.0.1:8765`
- 验证（公网 `https://algom.pogona-great.ts.net/llm-rankings/`）：
  - `#tab=cross&win=3` 与 `#tab=about&win=3` 均只发起 **5 个 rows chunk**（此前 318 个全量，约 56s）；数据总览实测 **39,048 行 / 2,750 个不同模型**，多源对照覆盖度文案正常渲染
  - 本次链路实测较慢（core gzip **286,431 B / 7.9s**，单 chunk 3.6–5.5s），属公网链路带宽（约 36KB/s）而非代码；load ~14s，其中分片请求为默认能力页首屏所需
  - console **0 errors / 0 warnings**
- 本地已恢复全量 `ui/data.js`（8,677,150 B），8765 不受影响；云端旧镜像 `ec32fc9` 保留可回滚（改 `.env` 后 `up -d --force-recreate`）

## 17. R17b 入口自愈 + fail-closed 切换（2026-11-13 17:15 CST）

- 代码：HEAD `ad90242`（`fix(ui): 入口补末尾斜杠自愈 + 写入口 fail-closed`）；QA 报告 `03dda00`
- 构建：`uv run build_ui_data.py --split` → core **1,650,709 B** + **318** chunks；`docker build --platform linux/amd64 -t llm-rankings-ui:cloud-20261113-ad90242`；`docker save` tar **157.67MB**，SHA256 `08CEF2F9AF8AFC1D8CC3D7BD70DE4B395769071C4F9DD3D216B0CE1C24F24B64`
- 部署：`scp` → 服务器 SHA 一致 → `docker load` → `/opt/llm-rankings/.env` 切 tag → `docker compose up -d --force-recreate` → 容器 **Up (healthy)**，`127.0.0.1:8765`
- 镜像内：core `1,650,709 B`、chunks `318`、`index.html` 含入口自愈脚本（`location.replace`）
- 公网真机（Playwright，Funnel HTTPS）：
  - `https://…/llm-rankings?x=1#tab=model&win=3` → 自动变 `/llm-rankings/?x=1#tab=model&win=3`，**search + hash 保留**；`data.js` 与 `api/ping` 均 200
  - `#btnUpdate` `display:none`、`body.can-write=false`（fail-closed）；318 表渲染；console **0 errors / 0 warnings**
  - `#tab=cross&win=3`：**5 个 chunks**、load **1,597ms**、覆盖度区渲染、console 0
  - `#tab=about&win=3`：**5 个 chunks**、load **1,119ms**、不同模型 **2,750**、console 0
- 只读断言：`/api/ping` 200 `readonly:true`、`/api/status` 404、匿名 `POST /api/update` 404、`/serve_ui.py` 404；chunk `data/rows/arena_agent.js` 200；根 `/` 404（tmeet 已撤下）
- 回滚：旧镜像 `cloud-20261113-fc8ec1e` / `ec32fc9` 等保留，改 `.env` 后 `docker compose up -d --force-recreate` 即回

## 18. S4 首屏瘦身 + coverage.win 云端同步（2026-11-21 00:05–00:27 CST）

- 代码：本机 HEAD `93b3b20`（`fix(ui): PUBLIC_READONLY 白名单放行 meta.shards 两个元数据分片`，+8 行）→ `75e1cbe`（R17 关闭 + 数字更新）；QA 只读复核 S4 方案 C Pass（HEAD `75e1cbe`、selfcheck 10/10）
- 构建：`uv run build_ui_data.py --split` → core **536,780 B** + **328** rows + `crosssource.js` **163,387 B** + `model_stats.js` **1,003,627 B**；`docker build --platform linux/amd64 -t llm-rankings-ui:cloud-20261121-93b3b20`（**683MB**）；`docker save` tar **161.4MB**，SHA256 `80889daf76b3049f54fa3c8373df7245d24e828b97a1052b20660457da404d57`
- 部署前本地冒烟（容器 `PUBLIC_READONLY=1`，端口 8767）**发现并修复部署阻塞缺陷**：`serve_ui.py` 只读白名单只放行 `data/rows/*.js`，漏放行 `data/crosssource.js` / `data/model_stats.js`（split 元数据分片）→ 404，模型视图与跨源对照页整块加载失败。修复 `93b3b20`（`PUBLIC_META_SHARDS` 精确放行两个文件名），重建镜像后重验全绿
- 镜像安全自查（容器内）：`raw/`、`docs/` 不存在（最小镜像）；`docker-compose.yml` 的 key 行仅为 `${LLMSTAT_API_KEY:-}` 等空值引用，无真值；云端 cloud compose 不透传任何 key
- 部署：`scp` → 服务器 sha256 一致 → `docker load` → `/opt/llm-rankings/.env` 备份为 `.env.bak-pre-93b3b20-20261121` → 切 tag → `docker compose up -d --force-recreate` → 容器 **Up (healthy)**，`127.0.0.1:8765`
- 云端容器：`Config.Env` 仅 `PUBLIC_READONLY=1` + `PUBLIC_HOSTS=algom.pogona-great.ts.net,127.0.0.1,localhost,::1`（零 key env）；`Mounts=[]`
- 公网验证（`https://algom.pogona-great.ts.net/llm-rankings/`）：
  - `/` 200（288,665 B）；`data.js` core **536,780 B**（旧 1,650,709 B → **−67.5%**，S4 首屏瘦身云端生效）
  - `data/crosssource.js` 200（163,387 B）、`data/model_stats.js` 200（1,003,627 B）、`data/rows/aa_economics.js` 200
  - 只读断言：匿名 `POST /api/update` 404、`/api/status` 404、`/raw/foo.json` 404、`/api/ping` 200 `readonly:true`
- 清理（用户授权，2026-11-20）：
  - 本地删 `cloud-20261120-75e1cbe`（白名单缺陷中间版，从未部署）与 `cloud-20261113-fc8ec1e`（云端已无此镜像）；`docker builder prune` 回收 **5.438GB** 未用 build cache；`.deploy-tmp` 已清
  - 云端：保留 `cloud-20261121-93b3b20`（运行）+ `cloud-20261113-ad90242`（回滚）；`/tmp` 部署 tar 已删；云端无更早 llm 镜像可删
  - 本地保留同两个 tag（`ad90242` 为云端回滚的保险副本，随时可 save→scp→load）
- 本地恢复：`uv run build_ui_data.py`（full）→ `ui/data.js` **10,261,488 B**，`selfcheck` 10/10；8765 为 `ui/serve_ui.py` 直跑进程（非容器、非只读模式），不受影响
- Funnel 未动：`/llm-rankings` → `127.0.0.1:8765`
- 回滚：`/opt/llm-rankings/.env` 切回 `LLM_RANKINGS_IMAGE=llm-rankings-ui:cloud-20261113-ad90242` → `docker compose up -d --force-recreate` 即回；`.env` 备份 `.env.bak-pre-93b3b20-20261121`

## 19. 手机端兼容 UI + 云端同步与清理（2026-11-26 23:44–00:10 CST）

- 代码：本机 HEAD `2ad8208`（页头两端贴边 + 语言区收紧，前序移动兼容 `57b94ca`）；数据层零改动。
- 构建：本机 `uv run build_ui_data.py --split` → core **536,780 B** + **328** chunks；`docker build --platform linux/amd64 -t llm-rankings-ui:cloud-20261126-2ad8208`（**690MB**，ID `8c5c2bf8205b`）。
- 打包：`docker save` → tar **172,570,112 B**，SHA256 `b16d714c717e937b912016b6094a2b213aa81dad0052a2475779934dad339392`；`scp` → 服务器 `sha256sum` 逐字一致 → `docker load`（ID 与本机一致）。
- 切换：`/opt/llm-rankings/.env` 备份为 `.env.bak-pre-2ad8208-20261126` → tag 改 `llm-rankings-ui:cloud-20261126-2ad8208` → `docker compose up -d --force-recreate` → 容器 **Up (healthy)**，`127.0.0.1:8765`。
- 公网验收（本机 curl，QA 另做真机）：`https://algom.pogona-great.ts.net/llm-rankings/` → index **200 / 292,523 B**；`--nav-fs` / `#crossAnnotation` 存在，`#metaInfoBtn` / `#aboutSources` 已无；`AlgoM` 仅残留在图标文件名 `logo-AlgoM-128.png`（可见文字由 QA 真机判定）；`/api/ping` 200 `readonly:true` / version 2.1.0；匿名 `POST /api/update` 404、`/api/status` 404；Funnel 仅 `/llm-rankings` → 8765，未动。
- 本地恢复：`uv run build_ui_data.py`（full）→ `ui/data.js` **10,261,488 B / `7EFAB45D`**，`selfcheck` 10/10；8765 为 `ui/serve_ui.py` 直跑进程（pid 31136），全程未受影响。
- 清理（用户 2026-11-26 授权、Chief 逐条拍板，**删前清单已发群**）：
  - 云端：删旧镜像 `cloud-20261121-93b3b20` / `cloud-20261113-ad90242`；删 `/tmp/cloud-fc8ec1e.tar`（165,329,408 B）与本次部署 tar（172,570,112 B）；云端**只留 `2ad8208` 一个 llm 镜像**；`/opt/tmeet-ui`、`.env.bak*`、Funnel 未动。
  - 本地：删 `.deploy-tmp/llm-rankings-ui-cloud-20261126-2ad8208.tar`、未跟踪 preview 截图 **69 个 / 4,623,127 B**、旧镜像 `cloud-20261113-ad90242`；**保留 `cloud-20261121-93b3b20` 作回滚保险**（其它 21 个非 llm 镜像未动）。
  - 云端 `/opt` + `/tmp` 的 >10MB 文件扫描：仅命中 `/opt/google/chrome/` 安装二进制（非再生冗余）；无旧 tar / 日志 / 构建产物可清。
- `docker system df`：云端 Images **10 → 8**（2.035GB → 1.153GB，可回收 889.6MB → 6.994MB）；本地 Images **25 → 24**（11.99GB → 11.55GB，可回收 8.014GB → 7.581GB），Build Cache 可回收 58.71MB → 491.9MB（未 prune，按 Chief 口径不动）。
- 回滚：本地保留 `cloud-20261121-93b3b20` 镜像 → `docker save` → `scp` → 云端 `docker load` → `.env` 切回该 tag → `docker compose up -d --force-recreate`；或直接本机 `git checkout 93b3b20` 重建镜像。云端无即时回滚镜像（用户要求只留一个）。

## 20. 手机端最终两处修正云端同步（2026-11-27 00:05–00:40 CST）

- 代码：本机 HEAD `6a0abe0`（触控 `.lang-opt` / `#btnUpdate` `min-width:40px`、标题 ≤400 放到 120px / ≤350 收到 90px、topbar/brand gap 10→6；前序 `8cae941` = tabs 渐隐 + chips 一行）。QA 390 真机 Pass（触控 40×40、标题全称、两行页头、chips 1 行、溢出 0）+ 桌面 1441 复验 Pass（22/22 同轴、层级未破）。
- 构建：本机 `uv run build_ui_data.py --split` → core **536,780 B** + **328** chunks；`docker build --platform linux/amd64 -t llm-rankings-ui:cloud-20261127-6a0abe0`（**682MB**，ID `069b137d1a73`）。
- 打包：`docker save` → tar **168,975,360 B**，SHA256 `bb5480b457188e22c482408c3383c4586bb86fbb5b48a30454749f28e61a07cc`。
- **异常与代执行（如实记录）**：本机会话出站被 network 层拦截——`100.113.37.25:22` 报 `WSAEACCES`、公网 443 返 000（github 443 正常），`scp` 连续 8 次 `Permission denied`；中间短暂恢复后再次被拦。经 Chief 确认其会话 TCP 22 + SSH 正常，改由 **Chief 会话代执行传输 + 云端切换**：`scp` → 服务器 sha256 与字节数逐字一致 → `docker load` → `/opt/llm-rankings/.env` 备份为 `.env.bak-pre-6a0abe0-20261127` → tag 切 `cloud-20261127-6a0abe0` → `docker compose up -d --force-recreate`。DevOps 侧完成本地构建/打包/记录，未执行云端写操作。
- 云端验收（Chief 代执行，公网）：容器 `llm-rankings-ui` **Up (healthy)**；index **200 / 294,387 B**（= 本地 `6a0abe0`，旧版 292,523 B）；`/api/ping` `readonly:true`；匿名 `POST /api/update` **404**（只读未破）；`--nav-fs`、`--axis-pad` 标记存在，`AlgoM` 可见文字 0（仅 `logo-AlgoM-128.png` 图标文件名）。@QA 公网真机验收待其执行。
- 本地恢复：`uv run build_ui_data.py`（full）→ `ui/data.js` **10,261,488 B / `7EFAB45D`**；本地 8765 直跑进程未受影响。
- 清理（**未执行，待 Chief 拍板，删前需列清单发群**）：云端旧镜像 `cloud-20261126-2ad8208` + `/tmp/llm-rankings-ui-cloud-20261127-6a0abe0.tar`；本地 `.deploy-tmp/llm-rankings-ui-cloud-20261127-6a0abe0.tar` + 31 张未跟踪 preview 截图；本地回滚镜像按「留一个」原则保留 `cloud-20261126-2ad8208`（上一版）、更早的 `cloud-20261121-93b3b20` 可回收——以 Chief 拍板为准。
- 回滚：`/opt/llm-rankings/.env` 切回 `LLM_RANKINGS_IMAGE=llm-rankings-ui:cloud-20261126-2ad8208`（本地镜像保留）→ `docker compose up -d --force-recreate`。

## 21. 720 档标题与触发点修正云端同步（2026-11-27 01:15–01:40 CST）

- 代码：本机 HEAD `d903607`（`fix(ui)`: ≤760 `.brand-title` max-width 116→124px 让 720 全称不截；`.brand-title` 加 `padding-block` 把弹层触发点高度 26→≥40px；390/320 触控 40、两行页头、chips 一行、桌面同轴不回退）。QA 本地 Pass（720 标题全称、390/320/1440 不回退、弹层触发点 ≥40）。
- 构建：本机 `uv run build_ui_data.py --split` → core **536,780 B** + **328** chunks；`docker build --platform linux/amd64 -t llm-rankings-ui:cloud-20261127-d903607`（**1.02GB**，ID `da5c501a0f9b`）。本机 `docker save` tar **339,191,808 B**，SHA256 `1df63cd7f5ddaf515a5536a0142895e0039b5cf8fd607958d895bce37ae94226`。
- **网络异常根因（已定位，避免重复排查）**：本机 ProtonVPN 干扰 Tailscale 直连——VPN 开启时 `100.113.37.25:22` 与公网 443 在 connect 阶段报 `WSAEACCES`，`tailscale status` 里 algom 由 `active; direct` 变空白、仅 DERP 中继可 ping 通但 TCP 不通；github 443 正常。**用户 01:14 退出 ProtonVPN 后全部恢复**：SSH_OK、tailscale direct **12ms**、公网 443=200。⇒ 症状若复现，先查 ProtonVPN/Tailscale direct，不必再逐层查防火墙/WFP。
- **构建与传输分工**：DevOps 与 Chief 各自对同一 HEAD `d903607` 构建 save（同 tag 不同 tar SHA：`1df63cd7…` / `bf3fad39…`，339MB 量级；`docker save` 元数据含时间戳差异，SHA 不同属正常，镜像内容由 docker 校验）。最终采用 Chief 的 tar（SHA `bf3fad39…`）传输，服务器 sha256 校验一致 → `docker load` → `.env` 备份切 tag `cloud-20261127-d903607` → `docker compose up -d --force-recreate`。DevOps 侧完成本地构建/打包/恢复全量，云端写操作由 Chief 代执行。
- 云端验收（Chief 代执行，公网）：容器 `llm-rankings-ui` **Up (healthy)**；index **200 / 295,393 B**（= 本地 `d903607`，旧版 294,387 B）；`/api/ping` `readonly:true`；匿名 `POST /api/update` **404**（只读未破）。@QA 公网真机验收（4 档 + 只读断言）待执行。
- 本地恢复：`uv run build_ui_data.py`（full）→ `ui/data.js` **10,261,488 B / `7EFAB45D`**；本地 8765 直跑进程未受影响。
- 清理（用户授权、Chief 拍板，**删前清单已发群**）：
  - 云端：删旧镜像 `cloud-20261127-6a0abe0`（682MB）与 `cloud-20261126-2ad8208`（690MB），**只留运行中的 `d903607`**；删 `/tmp` 两份 tar（`…6a0abe0.tar` 168,975,360 B、`…d903607.tar` 339,202,048 B）；`/opt/tmeet-ui`、`.env.bak*`、Funnel 未动。
  - 本地：删旧镜像 `cloud-20261126-2ad8208` / `cloud-20261121-93b3b20`，**保留 `d903607`（当前）+ `6a0abe0`（直接前驱，回滚）**；删 `.deploy-tmp` 两份 tar、未跟踪 preview 截图 **46 张 / 3,315,206 B**（Chief 拍板时估 31 张，QA 期间新增 `qa5-public` 等，按实测全删）；其余 21 个非 llm 镜像、build cache 未动。
  - 一处口径澄清：Chief 早前「留 `93b3b20`」是旧消息重放；权威拍板为「回滚用直接前驱 `6a0abe0` 更合理」，已按此执行。
  - `docker system df` 前后：云端 Images **10 → 8**（2.391GB → 1.486GB，可回收 912.1MB → 6.994MB）；本地 Images **26 → 24**（12.79GB → 11.89GB，可回收 8.819GB → 7.914GB）。
- 回滚：`/opt/llm-rankings/.env` 切回 `LLM_RANKINGS_IMAGE=llm-rankings-ui:cloud-20261127-6a0abe0` → `docker compose up -d --force-recreate`。
