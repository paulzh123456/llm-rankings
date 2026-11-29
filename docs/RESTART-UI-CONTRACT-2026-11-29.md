# RESTART-UI 契约（预演周期#1 · 阶段1 · 2026-11-29）

owner: Architect（契约）→ Backend（实现）→ Reviewer/QA（评审/验收）。
基线实测（2026-11-29 15:30，本机）：`127.0.0.1:8765` 连接被拒、无 python/uv 进程；HEAD `802fd52`；`uv` 在 PATH（WinGet 安装）；`ui/index.html` L21 `<title>大模型排行榜</title>`（健康检查文案，实测存在）；`.gitignore` 已含 `*.log`（日志落 repo 内无需改 ignore）；repo 无任何 `.ps1` 先例。

## 1. 脚本落位与命名

- **`restart_ui.ps1`，repo 根目录**。理由：llm-rankings 是扁平入口约定（`refresh_data.py`/`selfcheck.py`/`build_*.py` 全在根），单文件不新建 `tools/`；命名对齐 `ui/serve_ui.py`。
- 依赖：仅 PowerShell 核心 cmdlet（`Get-NetTCPConnection`/`Stop-Process`/`Start-Process`/`Invoke-WebRequest`/`Get-Content`），兼容 PS 5.1+（本机 pwsh 已实测 `Get-NetTCPConnection` 可用）；**无凭据、无重型依赖、无 127.0.0.1 以外的网络调用**。
- 仓库根从 `$PSScriptRoot` 推导，脚本与 cwd 无关（任意目录可运行）。

## 2. 执行流程（4 步，全程幂等；退出码 0=成功 / 1=启动或健康检查失败 / 2=端口被非本服务进程占用）

1. **停旧进程**：`Get-NetTCPConnection -LocalPort 8765 -State Listen` → `OwningProcess`。
   - 无监听 → 打印「无旧进程」跳过（幂等）。
   - **安全门**：停前校验进程名 ∈ {`python.exe`,`pythonw.exe`,`uv.exe`} 或命令行含 `serve_ui.py`；不满足**拒绝停**，退出码 2（防误杀占 8765 的未知进程）。这是对派单「按端口识别停旧进程」的安全加固，不是绕过。
   - `Stop-Process -Id` 后轮询端口释放 ≤10s；仍占用则 `Stop-Process -Force` 一次再等 5s；仍失败报错退出。
2. **启动（文件重定向，禁管道）**：
   `Start-Process cmd -ArgumentList '/c','"<uv 绝对路径>" run "<repo根>\ui\serve_ui.py" 1>> "logs\ui-8765.out.log" 2>> "logs\ui-8765.err.log"' -WorkingDirectory <repo根> -WindowStyle Hidden`
   （实装为 `cmd /c … 1>> 2>>` 追加重定向：实测 `Start-Process -RedirectStandardOutput/-RedirectStandardError` 会截断旧日志，无法满足同条「追加写 + 标记行」要求；改用 cmd 追加实现，**禁管道意图不变**。）
   - **禁管道启动**（QA 2026-11-26 定案：父进程消失后管道 stdout 写满永久阻塞 → 端口 LISTEN 但 HTTP 000）。
   - `logs/` 不存在则自动创建；追加写 + 启动前写标记行 `== restart_ui @ <ISO8601> ==`；单个日志 >2MB 时改名 `.old`（覆盖旧 .old）再开新——最小轮转，防无限增长。
   - 服务自身默认 127.0.0.1:8765（serve_ui.py L424-425），访问日志走 stderr → 落 `.err.log`，stdout 落启动横幅，两文件都有内容可读。
3. **健康检查**：每 2s 轮询 `GET http://127.0.0.1:8765/api/ping`（单次超时 10s，至多 15 次：快速拒连约 30s，最坏 15×(10s+2s)≈180s，覆盖 uv 冷启动）；通过后加验 `GET /` 200 且响应体含「大模型排行榜」。
   - 失败：输出 `logs\ui-8765.err.log` + `.out.log` 各尾 30 行，退出码 1。
4. **结果输出**：成功打印 URL + 监听进程 PID + 两日志路径；失败打印原因与日志尾。

## 3. 与验收标准映射（QA a–e）

| 验收 | 契约落点 |
|---|---|
| a. 200 + 「大模型排行榜」 | §2-3 |
| b. 文件重定向、日志存在可写、无 LISTEN-000 | §2-2 |
| c. 二次运行幂等 | §2-1 + §2-2（2nd 运行走同一流程） |
| d. 路径安全/无凭据/无重型依赖 | §1 |
| e. 运维记录与启动命令一致 | §4 |

## 4. 运维记录落点

- **README.md §2「### 启动」内新增「### 幂等重启」小节**（现 L32-45 之后）：脚本命令 1 行 + 禁用管道原因（引 QA 11-26 定案）+ 回滚方式（手动 `uv run ui/serve_ui.py` 即 README 原命令，脚本本身 `git revert` 即回滚）。
- **不动** `docs/DEPLOY-CLOUD-record.md`（云端记录，本轮不碰云端）。

## 5. 风险与边界

- 只动本地 8765 实例；不设 `PUBLIC_READONLY`/`PUBLIC_HOSTS`，不做任何云端动作。
- 风险①：8765 被他进程占用 → 安全门兜底（退出码 2，不动作）。风险②：`uv` 冷启动超预算 → 健康检查预算（快速拒连约 30s，最坏 ≈180s），超时报错并留日志尾，不静默。
- 回滚/降级：脚本是新增文件，删除即回滚到「手动 uv run」现状，零残留（`logs/` 为 gitignore 生成物）。
