# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""llm-rankings 可视化界面的本地服务：静态托管 ui/ + 一键更新 API。

用法：
  uv run ui/serve_ui.py                 # 启动服务并打印地址（默认 127.0.0.1:8765）
  uv run ui/serve_ui.py --port 9000     # 指定端口
  uv run ui/serve_ui.py --open          # 启动后自动打开浏览器

安全边界（刻意做窄）：
  * 只绑定 127.0.0.1（不对外网暴露）；
  * 只允许 Host 为 127.0.0.1/localhost 的请求（防 DNS rebinding）；
  * POST /api/update 只接受白名单分组，且只执行本项目固定的数据管线命令，
    不执行任意用户输入。

API：
  GET  /api/ping     → {"ok":true,"app":...,"version":...,"last_update":...}
  GET  /api/status   → {"running":bool,"ok":bool|null,"steps":[...],"log":[...]}
  POST /api/update   ← {"groups":["lmarena","official"]} → 启动后台更新
"""

from __future__ import annotations

import argparse
import gzip
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
import urllib.parse
import webbrowser
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent          # llm-rankings/ui
ROOT = HERE.parent                              # llm-rankings
APP_VERSION = "2.1.0"


# ── 公开只读模式（云端部署；docs/DEPLOY-CLOUD-plan.md §3.3）──────────────────
# 两个环境变量都**不设置**时 = 本地默认行为，与改造前逐项一致（Architect 回归红线）。
#   PUBLIC_READONLY=1  → 下线 /api/update、/api/status，ping 精简，静态转正向白名单
#   PUBLIC_HOSTS=host1,host2 → 追加进 Host 白名单（Funnel 会转发自己的域名作 Host）
def _env_flag(name: str) -> bool:
    return os.environ.get(name, "").strip().lower() in ("1", "true", "yes", "on")


PUBLIC_READONLY = _env_flag("PUBLIC_READONLY")
PUBLIC_HOSTS = [h.strip().lower()
                for h in os.environ.get("PUBLIC_HOSTS", "").split(",") if h.strip()]
LOOPBACK_HOSTS = ("127.0.0.1", "localhost", "::1")
ALLOWED_HOSTS = set(LOOPBACK_HOSTS) | set(PUBLIC_HOSTS)

# 公开面静态文件**正向白名单**：只放行只读浏览必需的三个文件 + preview 截图
PUBLIC_STATIC_FILES = {"index.html", "data.js", "data.json"}
PUBLIC_STATIC_PREFIX = "preview/"
# 单表 rows 分片（§9.4 ④）：只放行 ui/data/rows/<安全文件名>.js，见 _public_static_allowed
PUBLIC_ROWS_PREFIX = "data/rows/"
PUBLIC_ROWS_NAME_RX = re.compile(r"[A-Za-z0-9._-]+\.js")
# 元数据分片（S4 split 形态）：models / crosssource 两块整块搬出 core，
# 名字来自 ui/data.js 的 meta.shards（build_ui_data.py::_write_meta_shards）。
# 只放行**这两个确切文件名**，不放行整个 data/ 目录，保持只读白名单收紧。
PUBLIC_META_SHARDS = {"data/crosssource.js", "data/model_stats.js"}
# 品牌资源（页头 logo / favicon）：两种模式都放行图片，非图片仍 404
PUBLIC_ASSET_PREFIX = "assets/"
PUBLIC_ASSET_EXTS = (".png", ".ico", ".svg")


def _public_static_allowed(rel: str) -> bool:
    if rel in PUBLIC_STATIC_FILES:
        return True
    # split 元数据分片：index.html 的 shardPath 直接拼 "data/<name>.js"，必须放行，
    # 否则云端只读模式下模型视图与跨源对照页整块加载失败（404）。
    if rel in PUBLIC_META_SHARDS:
        return True
    if rel.startswith(PUBLIC_STATIC_PREFIX) and rel.lower().endswith(".png"):
        return True
    # ui/data/rows/*.js：仅一级、仅合法文件名（无子目录、无 ..、必须 .js）。
    # 越界路径已由调用方 relative_to(HERE) 拦掉，这里再收窄一层。
    if rel.startswith(PUBLIC_ROWS_PREFIX):
        rest = rel[len(PUBLIC_ROWS_PREFIX):]
        return (bool(rest) and "/" not in rest and ".." not in rest
                and PUBLIC_ROWS_NAME_RX.fullmatch(rest) is not None)
    # ui/assets/：仅放行图片（png/ico/svg）；.js/.json/.md 等一律 404
    return (rel.startswith(PUBLIC_ASSET_PREFIX)
            and rel.lower().endswith(PUBLIC_ASSET_EXTS))


# 分组白名单与取数步骤名来自注册表（唯一真源，ADR-001 §3.1）；本文件不再手写分组清单
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from source_registry import (  # noqa: E402
    default_groups as registry_default_groups,
    fetch_step_names,
    ui_allowed_groups,
)

ALLOWED_GROUPS = ui_allowed_groups()
DEFAULT_UPDATE_GROUPS = registry_default_groups()

STEP_NAMES = {
    **fetch_step_names(),
    "rebuild:report": "重建主报告与 CSV",
    "rebuild:routing": "重建派工速查表",
    "rebuild:task-matrix": "重建任务场景 Top30",
    "rebuild:ui": "重建界面数据 data.js",
}

_lock = threading.Lock()
_job: dict = {
    "running": False,
    "ok": None,
    "error": None,
    "started_at": None,
    "finished_at": None,
    "steps": [],
    "log": [],
}


def _now() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def _reset_steps(groups: list[str]) -> list[dict]:
    steps = []
    for g in groups:
        sid = f"fetch:{g}"
        steps.append({"id": sid, "name": STEP_NAMES.get(sid, sid), "status": "pending", "detail": ""})
    for sid in ("rebuild:report", "rebuild:routing", "rebuild:task-matrix", "rebuild:ui"):
        steps.append({"id": sid, "name": STEP_NAMES[sid], "status": "pending", "detail": ""})
    return steps


def _set_step(steps: list[dict], sid: str, status: str, detail: str) -> None:
    for s in steps:
        if s["id"] == sid:
            s["status"] = status
            if detail:
                s["detail"] = detail
            return
    steps.append({"id": sid, "name": STEP_NAMES.get(sid, sid), "status": status, "detail": detail})


def _run_update(groups: list[str]) -> None:
    """后台线程：跑 refresh_data.py，解析 [step] 行更新进度。"""
    global _job
    cmd = [uv_exe(), "run", str(ROOT / "refresh_data.py"), "--groups", ",".join(groups)]
    env = {"PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"}
    try:
        proc = subprocess.Popen(
            cmd,
            cwd=str(ROOT),
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="replace",
            bufsize=1,
            env={**__import__("os").environ, **env},
        )
    except Exception as exc:  # noqa: BLE001
        with _lock:
            _job["running"] = False
            _job["ok"] = False
            _job["error"] = f"无法启动更新进程：{exc}"
            _job["finished_at"] = _now()
            _job["log"].append(f"❌ {exc}")
        return

    assert proc.stdout is not None
    for raw in proc.stdout:
        line = raw.rstrip("\n")
        with _lock:
            _job["log"].append(line)
            if len(_job["log"]) > 500:
                del _job["log"][: len(_job["log"]) - 500]
            if line.startswith("[step]"):
                parts = [p.strip() for p in line[len("[step]"):].split("|")]
                if len(parts) >= 2:
                    _set_step(_job["steps"], parts[0], parts[1],
                              " | ".join(parts[2:]) if len(parts) > 2 else "")
    code = proc.wait()
    with _lock:
        _job["running"] = False
        _job["ok"] = code == 0
        _job["error"] = None if code == 0 else f"刷新脚本退出码 {code}"
        _job["finished_at"] = _now()
        _job["log"].append(f"== 结束（退出码 {code}）==")


def uv_exe() -> str:
    return shutil.which("uv") or "uv"


# ── 静态文本响应 gzip（大 data.js/data.json 必压；首次压缩后按 (path,mtime,size) 缓存）──
_GZIP_CACHE: dict[str, tuple[int, int, bytes]] = {}
_GZIP_LOCK = threading.Lock()
_GZIP_TYPES = {".html", ".js", ".json", ".css", ".svg"}
_GZIP_MIN_BYTES = 1024


def _gzip_body(path: Path, st: os.stat_result, data: bytes) -> bytes:
    """返回 gzip 压缩体；同一文件版本只压一次，refresh 更新后按新 mtime 重压。"""
    key = str(path)
    with _GZIP_LOCK:
        cached = _GZIP_CACHE.get(key)
        if cached is not None and cached[0] == st.st_mtime_ns and cached[1] == st.st_size:
            return cached[2]
        body = gzip.compress(data, compresslevel=9, mtime=0)
        _GZIP_CACHE[key] = (st.st_mtime_ns, st.st_size, body)
        return body


class Handler(BaseHTTPRequestHandler):
    server_version = f"llm-rankings-ui/{APP_VERSION}"
    # HTTP/1.1 = 持久连接（keep-alive）。分片模式下能力榜/任务页要按需取几张 chunk，
    # 默认 HTTP/1.0 会让每个 chunk 都新建一次连接（Funnel 上实测中位 3.3s/个，318 个 ≈56s）。
    # 所有响应都已带 Content-Length，满足 1.1 的帧定界要求。
    protocol_version = "HTTP/1.1"
    sys_version = ""            # Nit：Server 头不再附带 Python 版本号

    # ---------- helpers ----------
    def _host_ok(self) -> bool:
        """只接受本机 Host。b5：用 urlsplit 解析，正确处理 IPv6 `[::1]:8765`。

        旧实现 `split(":")[0]` 对 `[::1]:8765` 得到 `[`，白名单里的 `[::1]` 永不命中。
        """
        raw = (self.headers.get("Host") or "").strip()
        try:
            host = urllib.parse.urlsplit("//" + raw).hostname or ""
        except ValueError:
            return False
        return host.lower() in ALLOWED_HOSTS

    def _security_headers(self) -> None:
        """安全响应头：X-Frame-Options 两种模式都发（Chief 2026-11-11 决策，Minor②）。

        公开模式额外追加 nosniff / no-referrer（§3.3）；CSP 不做，因 index.html 内联脚本。
        """
        self.send_header("X-Frame-Options", "DENY")        # Minor②：防 iframe 嵌套
        if PUBLIC_READONLY:
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Referrer-Policy", "no-referrer")

    def _accepts_gzip(self) -> bool:
        return "gzip" in (self.headers.get("Accept-Encoding") or "").lower()

    def _json(self, obj, code: int = 200) -> None:
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self._security_headers()
        self.end_headers()
        self.wfile.write(body)

    def _file(self, path: Path) -> None:
        if not path.is_file():
            self.send_error(404, "Not Found")
            return
        ctype = {
            ".html": "text/html; charset=utf-8",
            ".js": "application/javascript; charset=utf-8",
            ".json": "application/json; charset=utf-8",
            ".css": "text/css; charset=utf-8",
            ".svg": "image/svg+xml",
            ".png": "image/png",
            ".ico": "image/x-icon",
        }.get(path.suffix.lower(), "application/octet-stream")
        try:
            st = path.stat()
            data = path.read_bytes()
        except OSError:
            self.send_error(404, "Not Found")
            return
        compressible = path.suffix.lower() in _GZIP_TYPES and len(data) >= _GZIP_MIN_BYTES
        use_gzip = compressible and self._accepts_gzip()
        body = _gzip_body(path, st, data) if use_gzip else data
        etag = f'"{st.st_mtime_ns:x}-{st.st_size:x}'
        etag += '-gzip"' if use_gzip else '"'
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        if use_gzip:
            self.send_header("Content-Encoding", "gzip")
        if compressible:
            self.send_header("Vary", "Accept-Encoding")
        self.send_header("ETag", etag)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store, max-age=0")
        self._security_headers()
        self.end_headers()
        self.wfile.write(body)

    # ---------- routes ----------
    def do_GET(self) -> None:  # noqa: N802
        if not self._host_ok():
            self.send_error(403, "Forbidden host")
            return
        path = self.path.split("?")[0]
        if path == "/api/ping":
            if PUBLIC_READONLY:
                # 公开面精简：不暴露 pid / 文件 mtime / 更新时间，只声明只读能力
                self._json({"ok": True, "app": "llm-rankings-ui",
                            "version": APP_VERSION, "readonly": True})
            else:
                self._json({
                    "ok": True,
                    "app": "llm-rankings-ui",
                    "version": APP_VERSION,
                    "pid": os.getpid(),
                    "last_update": _job.get("finished_at"),
                    "data_js": (HERE / "data.js").stat().st_mtime_ns
                                if (HERE / "data.js").exists() else None,
                })
            return
        if path == "/api/status":
            if PUBLIC_READONLY:
                # 公开模式不广播该端点（返回 404 而非 403，避免暴露其存在）
                self.send_error(404, "Not Found")
                return
            with _lock:
                self._json({
                    "running": _job["running"],
                    "ok": _job["ok"],
                    "error": _job["error"],
                    "started_at": _job["started_at"],
                    "finished_at": _job["finished_at"],
                    "steps": list(_job["steps"]),
                    "log": list(_job["log"][-120:]),
                })
            return
        if path in ("/", "/index.html"):
            self._file(HERE / "index.html")
            return
        # 只允许 ui/ 目录内的静态文件；b5：源码/字节码一律 404（不暴露 .py）
        rel = path.lstrip("/").replace("\\", "/")
        target = (HERE / rel).resolve()
        if target.suffix.lower() in (".py", ".pyc", ".pyo"):
            self.send_error(404, "Not Found")
            return
        inside = True
        try:
            target.relative_to(HERE.resolve())
        except ValueError:
            inside = False
        if PUBLIC_READONLY:
            # 正向白名单：白名单外/越界一律 404（不区分 403，避免探测信息）
            if not inside or not _public_static_allowed(rel):
                self.send_error(404, "Not Found")
                return
        elif not inside:
            self.send_error(403, "Forbidden path")
            return
        self._file(target)

    def do_POST(self) -> None:  # noqa: N802
        global _job
        if not self._host_ok():
            self.send_error(403, "Forbidden host")
            return
        if PUBLIC_READONLY:
            # 公开模式：一键更新端点不存在（匿名不可触发取数/写盘）。留一行取证日志。
            sys.stderr.write(f"[{time.strftime('%H:%M:%S')}] public-readonly: "
                             f"blocked POST {self.path}\n")
            self.send_error(404, "Not Found")
            return
        # 简单的 CSRF 防护：要求 JSON Content-Type；若带 Origin，必须同源
        origin = self.headers.get("Origin")
        if origin:
            ok_origin = origin.startswith("http://127.0.0.1:") or origin.startswith("http://localhost:")
            if not ok_origin:
                self._json({"error": "拒绝跨源请求"}, 403)
                return
        if not (self.headers.get("Content-Type") or "").startswith("application/json"):
            self._json({"error": "需要 application/json"}, 415)
            return
        if self.path.split("?")[0] != "/api/update":
            self.send_error(404, "Not Found")
            return
        length = int(self.headers.get("Content-Length") or 0)
        try:
            payload = json.loads(self.rfile.read(length).decode("utf-8") or "{}")
        except Exception:  # noqa: BLE001
            self._json({"error": "请求体不是合法 JSON"}, 400)
            return
        groups = payload.get("groups") or list(DEFAULT_UPDATE_GROUPS)
        if isinstance(groups, str):
            groups = [g.strip() for g in groups.split(",") if g.strip()]
        groups = [g for g in groups if g in ALLOWED_GROUPS]
        if not groups:
            self._json({"error": "没有合法的数据分组（可选：" + " / ".join(sorted(ALLOWED_GROUPS)) + "）"}, 400)
            return
        with _lock:
            if _job["running"]:
                self._json({"error": "已有更新任务在运行，请等待完成", "running": True}, 409)
                return
            _job.update({
                "running": True,
                "ok": None,
                "error": None,
                "started_at": _now(),
                "finished_at": None,
                "steps": _reset_steps(groups),
                "log": [f"== 开始更新（分组：{', '.join(groups)}）=="],
            })
        threading.Thread(target=_run_update, args=(groups,), daemon=True).start()
        self._json({"started": True, "groups": groups})

    def log_message(self, fmt: str, *args) -> None:  # 精简访问日志
        sys.stderr.write("[%s] %s\n" % (time.strftime("%H:%M:%S"), fmt % args))


def main() -> int:
    ap = argparse.ArgumentParser(description="llm-rankings 可视化界面本地服务")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--host", default="127.0.0.1",
                    help="监听地址；Docker 内运行用 0.0.0.0（对外仍由端口映射 + Host 校验限制）")
    ap.add_argument("--open", action="store_true", help="启动后自动打开浏览器")
    args = ap.parse_args()

    if not (HERE / "index.html").exists():
        print(f"错误：找不到 {HERE / 'index.html'}", file=sys.stderr)
        return 1
    if not (HERE / "data.js").exists():
        print("提示：ui/data.js 不存在，先运行 `uv run build_ui_data.py` 生成界面数据。",
              file=sys.stderr)

    httpd = ThreadingHTTPServer((args.host, args.port), Handler)
    shown_host = "127.0.0.1" if args.host in ("0.0.0.0", "::") else args.host
    url = f"http://{shown_host}:{args.port}/"
    print("=" * 66)
    print("  大模型能力排行榜 · 可视化控制台")
    print(f"  地址：{url}" + ("（Docker 容器内）" if args.host != "127.0.0.1" else ""))
    print(f"  根目录：{ROOT}")
    if PUBLIC_READONLY:
        print("  模式：**公开只读**（PUBLIC_READONLY=1）—— 已下线 /api/update 与 /api/status")
        print(f"  Host 白名单：{', '.join(sorted(ALLOWED_HOSTS))}")
    else:
        print("  模式：本地（可一键更新）")
        print("  一键更新：页面右上角按钮（或命令行 uv run refresh_data.py）")
    print("  停止服务：Ctrl+C")
    print("=" * 66)
    if args.open:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n已停止。")
    finally:
        httpd.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
