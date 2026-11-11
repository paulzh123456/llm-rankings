# llm-rankings 可视化界面（含一键更新数据管线）
# 运行：docker compose up -d --build   →  http://127.0.0.1:8765
FROM python:3.12-slim

ENV PYTHONUTF8=1 \
    PYTHONIOENCODING=utf-8 \
    PYTHONDONTWRITEBYTECODE=1 \
    TZ=Asia/Shanghai \
    UV_CACHE_DIR=/root/.cache/uv

RUN apt-get update \
    && apt-get install -y --no-install-recommends tzdata \
    && rm -rf /var/lib/apt/lists/*

# uv：一键更新管线以 `uv run <PEP723 脚本>` 方式拉起取数/重建脚本
RUN pip install --no-cache-dir uv

WORKDIR /app
COPY . /app

# 预热依赖缓存（fetchers 脚本声明 pandas/pyarrow/requests），
# 首次容器内更新免下载；配合 compose 的 uv-cache 命名卷可跨容器重建保留
RUN uv venv /opt/warmup \
    && uv pip install --python /opt/warmup/bin/python pandas pyarrow requests \
    && rm -rf /opt/warmup

EXPOSE 8765

# 容器内必须监听 0.0.0.0（端口映射才能转发进来）；
# 对外暴露仍由 compose 的 127.0.0.1 端口发布 + serve_ui 的 Host 校验双重限制
CMD ["uv", "run", "ui/serve_ui.py", "--host", "0.0.0.0", "--port", "8765"]
