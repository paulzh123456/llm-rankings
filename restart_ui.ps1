#Requires -Version 5.1
<#
.SYNOPSIS
  幂等重启 llm-rankings 本地 UI 服务（127.0.0.1:8765），文件重定向日志启动。

.DESCRIPTION
  契约：docs/RESTART-UI-CONTRACT-2026-11-29.md（Architect，2026-11-29）。

  流程（全程幂等）：
    1. 停旧进程：按端口 8765 的监听 PID 定位；安全门校验进程身份
       （python/pythonw/uv 或命令行含 serve_ui.py），不满足则拒绝并退出码 2。
    2. 启动：cmd.exe /c 启动 uv run ui\serve_ui.py，stdout/stderr **追加重定向**到
       logs\ui-8765.out.log / logs\ui-8765.err.log，启动前写标记行；单文件 >2MB 轮转 .old。
       **禁用管道启动**（QA 2026-11-26 定案：父进程消失后管道写满永久阻塞 → LISTEN 但 HTTP 000）。
    3. 健康检查：GET /api/ping，至多 15 次、间隔 2s、单次超时 10s（快速拒连约 30s，最坏约 180s）；
       通过后加验 GET / 200 且含站名。
    4. 输出 URL、监听 PID、两日志路径。

  退出码：0 成功 / 1 启动或健康检查失败 / 2 端口被非本服务进程占用（已打印 PID+命令行，未动作）。

  说明：日志追加用 cmd.exe 的 1>>/2>> 完成，因为 Start-Process -RedirectStandardOutput
  会截断已有日志（本机实测），无法满足「追加 + 标记行」；两者同属文件重定向、均无管道。

.PARAMETER Port
  监听端口，默认 8765（与 ui/serve_ui.py 默认一致）。

.EXAMPLE
  pwsh -File .\restart_ui.ps1
#>
[CmdletBinding()]
param(
    [int]$Port = 8765
)

$ErrorActionPreference = 'Stop'

$RepoRoot   = $PSScriptRoot
$LogDir     = Join-Path $RepoRoot 'logs'
$OutLog     = Join-Path $LogDir ("ui-{0}.out.log" -f $Port)
$ErrLog     = Join-Path $LogDir ("ui-{0}.err.log" -f $Port)
$ServeScript = Join-Path $RepoRoot 'ui\serve_ui.py'
$BaseUrl    = "http://127.0.0.1:$Port"
$MaxLogBytes = 2MB
# 健康检查预算：至多 15 次尝试，每次单请求超时 10s + 尝试间隔 2s。
# 最坏 15×(10+2)≈180s（服务端接受连接但不响应时）；端口快速拒连（连接被拒立即失败）时约 15×2≈30s，
# 即「≈30s」只对应快速拒连的常见路径，不是上界。两种都是 fail-loud：超时打日志尾并 exit 1。
$HealthTries = 15
$HealthSleepSec = 2
$HealthTimeoutSec = 10

function Write-Step {
    param([string]$Message)
    Write-Host ("[restart_ui] {0}" -f $Message)
}

function Get-PortOwner {
    <# 返回监听该端口的 PID 列表（去重）；无监听返回空数组。 #>
    param([int]$LocalPort)
    try {
        $conns = Get-NetTCPConnection -LocalPort $LocalPort -State Listen -ErrorAction Stop
    } catch {
        return @()
    }
    if ($null -eq $conns) { return @() }
    return @($conns | Select-Object -ExpandProperty OwningProcess -Unique)
}

function Wait-PortReleased {
    param([int]$LocalPort, [int]$Seconds)
    $deadline = (Get-Date).AddSeconds($Seconds)
    while ((Get-Date) -lt $deadline) {
        if ((Get-PortOwner -LocalPort $LocalPort).Count -eq 0) { return $true }
        Start-Sleep -Milliseconds 250
    }
    return ((Get-PortOwner -LocalPort $LocalPort).Count -eq 0)
}

function Get-ProcessInfoSafe {
    param([int]$ProcessId)
    try {
        return Get-CimInstance Win32_Process -Filter ("ProcessId={0}" -f $ProcessId) -ErrorAction Stop
    } catch {
        return $null
    }
}

function Test-OwnedByThisService {
    <# 安全门：进程名属 python/uv 家族，或命令行含 serve_ui.py。 #>
    param($ProcessInfo)
    if ($null -eq $ProcessInfo) { return $false }
    $name = [string]$ProcessInfo.Name
    if ($name -in @('python.exe', 'pythonw.exe', 'uv.exe')) { return $true }
    $cmd = [string]$ProcessInfo.CommandLine
    if ($cmd -and ($cmd -match 'serve_ui\.py')) { return $true }
    return $false
}

function Rotate-LogIfLarge {
    param([string]$Path)
    if (-not (Test-Path -LiteralPath $Path)) { return }
    $len = (Get-Item -LiteralPath $Path).Length
    if ($len -gt $MaxLogBytes) {
        $old = "$Path.old"
        # 轮转是「尽力而为」但失败必须 fail-loud：若该日志正被脚本外实例写入（句柄未释放），
        # Move-Item 会失败；不接手则 $ErrorActionPreference='Stop' 会在服务启动前裸中断。
        try {
            Move-Item -LiteralPath $Path -Destination $old -Force -ErrorAction Stop
        } catch {
            $msg = $_.Exception.Message
            Write-Host ("[restart_ui] 失败：日志轮转失败，未启动服务：{0}" -f $Path) -ForegroundColor Red
            Write-Host ("  原因   : {0}" -f $msg)
            Write-Host ("  处置   : 该日志可能被其它进程占用写入（如另一实例/编辑器/日志采集）；")
            Write-Host ("           先确认并关闭占用方，或手动改名 {0} 后重跑。" -f (Split-Path $Path -Leaf))
            exit 1
        }
        Write-Step ("日志轮转：{0}（{1:N1} MB）→ {2}" -f (Split-Path $Path -Leaf), ($len / 1MB), (Split-Path $old -Leaf))
    }
}

function Add-LogMarker {
    param([string]$Path, [string]$Text)
    # 标记行纯 ASCII，避免 PS 5.1 Add-Content 默认编码差异
    Add-Content -LiteralPath $Path -Value $Text
}

function Show-LogTail {
    param([string]$Path, [int]$Lines = 30, [string]$Label)
    Write-Host ("--- {0} 尾部 {1} 行：{2}" -f $Label, $Lines, $Path)
    if (-not (Test-Path -LiteralPath $Path)) {
        Write-Host '  (文件不存在)'
        return
    }
    $tail = @(Get-Content -LiteralPath $Path -Tail $Lines -ErrorAction SilentlyContinue)
    if ($tail.Count -eq 0) {
        Write-Host '  (文件为空)'
        return
    }
    foreach ($line in $tail) { Write-Host ("  {0}" -f $line) }
}

# ── 0. 预检 ────────────────────────────────────────────────────────────────
if (-not (Test-Path -LiteralPath $ServeScript)) {
    Write-Step ("失败：找不到服务脚本 {0}" -f $ServeScript)
    exit 1
}

$uvExe = $null
$uvCmd = Get-Command uv -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
if ($null -ne $uvCmd) { $uvExe = $uvCmd.Source }
if (-not $uvExe) {
    Write-Step '失败：PATH 中找不到 uv（请先安装 uv 并确认在 PATH）'
    exit 1
}

if (-not (Test-Path -LiteralPath $LogDir)) {
    New-Item -ItemType Directory -Force -Path $LogDir | Out-Null
}

Write-Step ("仓库根：{0}" -f $RepoRoot)
Write-Step ("uv：{0}" -f $uvExe)

# ── 1. 停旧进程（含安全门）─────────────────────────────────────────────────
$owners = Get-PortOwner -LocalPort $Port
if ($owners.Count -eq 0) {
    Write-Step ("端口 {0} 无监听：无旧进程，跳过停止（幂等）" -f $Port)
} else {
    # 两阶段安全门：先把**全部** owner 过一遍身份校验（任一不合格 → 整体拒绝、不做任何停止），
    # 全部合格才统一停。避免「先停掉合格者、后遇陌生者才 exit 2」时打印「未做任何停止动作」不实。
    $targets = @()
    $refused = @()
    foreach ($ownerPid in $owners) {
        $info = Get-ProcessInfoSafe -ProcessId $ownerPid
        if ($null -eq $info) {
            Write-Step ("PID {0} 已不可查（可能刚退出），按已释放处理" -f $ownerPid)
            continue
        }
        $entry = [pscustomobject]@{
            Pid         = $ownerPid
            Name        = [string]$info.Name
            CommandLine = [string]$info.CommandLine
        }
        if (Test-OwnedByThisService -ProcessInfo $info) { $targets += $entry } else { $refused += $entry }
    }

    if ($refused.Count -gt 0) {
        Write-Host ("[restart_ui] 拒绝停止：端口 {0} 上有 {1} 个非本服务进程（安全门，未做任何停止动作）" -f $Port, $refused.Count) -ForegroundColor Red
        foreach ($r in $refused) {
            Write-Host ("  PID    : {0}" -f $r.Pid)
            Write-Host ("  进程名 : {0}" -f $r.Name)
            Write-Host ("  命令行 : {0}" -f $r.CommandLine)
        }
        if ($targets.Count -gt 0) {
            Write-Host ("  同端口另有 {0} 个合资格进程（PID {1}）也未被停止。" -f $targets.Count, (($targets | ForEach-Object { $_.Pid }) -join ','))
        }
        Write-Host ("  处置   : 请人工确认上述进程，或用 -Port 指定其它端口；本脚本不会强杀未知进程。")
        exit 2
    }

    $stopped = @()
    foreach ($t in $targets) {
        Write-Step ("停止旧进程 PID {0}（{1}）" -f $t.Pid, $t.Name)
        Stop-Process -Id $t.Pid -ErrorAction Stop
        $stopped += $t.Pid
    }
    if ($stopped.Count -gt 0) {
        if (-not (Wait-PortReleased -LocalPort $Port -Seconds 10)) {
            Write-Step "端口未在 10s 内释放，尝试 -Force 终止一次"
            foreach ($p in $stopped) {
                try { Stop-Process -Id $p -Force -ErrorAction Stop } catch { }
            }
            if (-not (Wait-PortReleased -LocalPort $Port -Seconds 5)) {
                Write-Host ("[restart_ui] 失败：端口 {0} 仍被占用，停止旧进程失败" -f $Port) -ForegroundColor Red
                Show-LogTail -Path $ErrLog -Lines 30 -Label 'err.log'
                exit 1
            }
        }
        Write-Step ("端口 {0} 已释放" -f $Port)
    }
}

# ── 2. 启动（文件追加重定向，禁管道）───────────────────────────────────────
Rotate-LogIfLarge -Path $OutLog
Rotate-LogIfLarge -Path $ErrLog

$marker = ("== restart_ui @ {0} == port={1}" -f (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'), $Port)
Add-LogMarker -Path $OutLog -Text $marker
Add-LogMarker -Path $ErrLog -Text $marker
Write-Step ("日志标记：{0}" -f $marker)

# Python 重定向到文件时 stdout 是块缓冲（8KB），不设此变量则启动横幅要等缓冲区满或进程退出
# 才落盘，日志长时间只有标记行。子进程（cmd → uv → python）继承本进程环境变量。
$env:PYTHONUNBUFFERED = '1'

# cmd 内：绝对路径 + 全引号；-WorkingDirectory 固定仓库根，脚本用相对路径。
$inner = '"{0}" run "{1}" 1>> "{2}" 2>> "{3}"' -f $uvExe, 'ui\serve_ui.py', $OutLog, $ErrLog
$cmdLine = '/c "' + $inner + '"'
Write-Step ("启动：{0}" -f $inner)

try {
    $launcher = Start-Process -FilePath $env:ComSpec -ArgumentList $cmdLine `
        -WorkingDirectory $RepoRoot -WindowStyle Hidden -PassThru -ErrorAction Stop
} catch {
    Write-Host ("[restart_ui] 失败：无法启动服务进程：{0}" -f $_.Exception.Message) -ForegroundColor Red
    exit 1
}
Write-Step ("启动器 PID {0}（cmd.exe，子进程为 uv → python）" -f $launcher.Id)

# ── 3. 健康检查（/api/ping，2s × 15）───────────────────────────────────────
Write-Step ("健康检查：{0}/api/ping（最多 {1} 次，间隔 {2}s，单次超时 {3}s；快速拒连约 {4}s，最坏约 {5}s）" -f `
    $BaseUrl, $HealthTries, $HealthSleepSec, $HealthTimeoutSec, ($HealthTries * $HealthSleepSec), ($HealthTries * ($HealthTimeoutSec + $HealthSleepSec)))
$pingOk = $false
$lastError = ''
for ($i = 1; $i -le $HealthTries; $i++) {
    try {
        $resp = Invoke-WebRequest -Uri ("{0}/api/ping" -f $BaseUrl) -UseBasicParsing -TimeoutSec $HealthTimeoutSec -ErrorAction Stop
        if ($resp.StatusCode -eq 200) { $pingOk = $true; break }
        $lastError = ("HTTP {0}" -f $resp.StatusCode)
    } catch {
        $lastError = $_.Exception.Message
    }
    Start-Sleep -Seconds $HealthSleepSec
}

if (-not $pingOk) {
    Write-Host ("[restart_ui] 失败：{0} 未就绪（{1}）" -f $BaseUrl, $lastError) -ForegroundColor Red
    Show-LogTail -Path $ErrLog -Lines 30 -Label 'err.log'
    Show-LogTail -Path $OutLog -Lines 30 -Label 'out.log'
    exit 1
}
Write-Step '/api/ping 200 OK'

# 加验首页
$pageOk = $false
try {
    $page = Invoke-WebRequest -Uri ("{0}/" -f $BaseUrl) -UseBasicParsing -TimeoutSec 10 -ErrorAction Stop
    if ($page.StatusCode -eq 200 -and $page.Content -match '大模型排行榜') { $pageOk = $true }
    else {
        $titleFound = ($page.Content -match '大模型排行榜')
        $lastError = ("GET / HTTP {0}，站名匹配={1}" -f $page.StatusCode, $titleFound)
    }
} catch {
    $lastError = $_.Exception.Message
}
if (-not $pageOk) {
    Write-Host ("[restart_ui] 失败：首页校验未通过（{0}）" -f $lastError) -ForegroundColor Red
    Show-LogTail -Path $ErrLog -Lines 30 -Label 'err.log'
    Show-LogTail -Path $OutLog -Lines 30 -Label 'out.log'
    exit 1
}
Write-Step 'GET / 200，含「大模型排行榜」'

# ── 4. 结果输出 ────────────────────────────────────────────────────────────
$listenPids = Get-PortOwner -LocalPort $Port
$listenPidText = ($listenPids -join ',')
if (-not $listenPidText) { $listenPidText = 'unknown' }

Write-Host ''
Write-Host '================ restart_ui OK ================'
Write-Host ("  URL      : {0}/" -f $BaseUrl)
Write-Host ("  监听 PID : {0}" -f $listenPidText)
Write-Host ("  out 日志 : {0}" -f $OutLog)
Write-Host ("  err 日志 : {0}" -f $ErrLog)
Write-Host ("  停止服务 : Stop-Process -Id {0}" -f $listenPidText)
Write-Host '==============================================='
exit 0