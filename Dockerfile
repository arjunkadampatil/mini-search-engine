# syntax=docker/dockerfile:1
# Search API image. The index is downloaded from a GitHub release at build time (INDEX_URL); build with
# --build-arg INDEX_URL= to index the small committed sample instead.

FROM python:3.12-slim AS deps
COPY --from=ghcr.io/astral-sh/uv:0.9 /uv /usr/local/bin/uv
WORKDIR /app
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy UV_PYTHON_DOWNLOADS=never
COPY engine/pyproject.toml engine/uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project

FROM deps AS index
ARG INDEX_URL=https://github.com/arjunkadampatil/mini-search-engine/releases/download/index-v1/index.sqlite.gz
COPY engine/minisearch ./minisearch
COPY engine/data/sample ./data/sample
RUN if [ -n "$INDEX_URL" ]; then \
      .venv/bin/python -c "import gzip, shutil, sys, urllib.request; shutil.copyfileobj(gzip.open(urllib.request.urlopen(sys.argv[1])), open('data/index.sqlite', 'wb'))" "$INDEX_URL"; \
    else \
      .venv/bin/python -m minisearch.indexer --sample data/sample/pages.jsonl.gz --out data/index.sqlite; \
    fi \
 && .venv/bin/python -c "import sqlite3; print(sqlite3.connect('data/index.sqlite').execute('SELECT COUNT(*) FROM docs').fetchone()[0], 'documents')"

FROM python:3.12-slim
WORKDIR /app
RUN useradd --create-home --uid 1000 app
COPY --from=deps /app/.venv ./.venv
COPY engine/minisearch ./minisearch
COPY --from=index /app/data/index.sqlite ./data/index.sqlite
ENV PATH=/app/.venv/bin:$PATH INDEX_PATH=/app/data/index.sqlite PORT=8000 PYTHONUNBUFFERED=1
USER app
EXPOSE 8000
CMD ["sh", "-c", "exec uvicorn minisearch.api:app --host 0.0.0.0 --port ${PORT} --proxy-headers --forwarded-allow-ips='*'"]
