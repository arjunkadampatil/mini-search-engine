"""HTTP API. Run: INDEX_PATH=data/index.sqlite uvicorn minisearch.api:app"""

from __future__ import annotations

import os
from contextlib import asynccontextmanager
from dataclasses import asdict
from typing import Annotated, Literal

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.gzip import GZipMiddleware

from .search import PAGERANK_WEIGHT, Index

Mode = Literal["tfidf", "bm25", "bm25_pagerank"]


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.index = Index(os.environ.get("INDEX_PATH", "data/index.sqlite"))
    yield
    app.state.index.db.close()


app = FastAPI(
    title="Mini Search Engine API",
    version="1.0.0",
    description="Search over Wikipedia computer-science articles with a hand-built inverted index.",
    lifespan=lifespan,
    docs_url="/api/docs",
    redoc_url=None,
    openapi_url="/api/openapi.json",
)
app.add_middleware(GZipMiddleware, minimum_size=1000)


def index() -> Index:
    return app.state.index


@app.get("/api/search", summary="Search the index")
async def search(
    q: Annotated[str, Query(min_length=1, max_length=200, description='Words, "phrases", AND / OR / NOT, -word')],
    mode: Mode = "bm25_pagerank",
    page: Annotated[int, Query(ge=1, le=100)] = 1,
    size: Annotated[int, Query(ge=1, le=50)] = 10,
    pr_weight: Annotated[float, Query(ge=0, le=1, description="PageRank share of the final score")] = PAGERANK_WEIGHT,
) -> dict:
    return asdict(index().search(q, mode, page, size, pr_weight))


@app.get("/api/suggest", summary="Autocomplete the last word")
async def suggest(q: Annotated[str, Query(max_length=200)] = "", limit: Annotated[int, Query(ge=1, le=20)] = 8) -> dict:
    return {"query": q, "suggestions": index().suggest(q, limit)}


@app.get("/api/doc/{doc_id}", summary="One indexed document")
async def doc(doc_id: int) -> dict:
    ix = index()
    row = ix.db.execute("SELECT id, title, url, length, pagerank, inlinks FROM docs WHERE id = ?", (doc_id,)).fetchone()
    if not row:
        raise HTTPException(404, "No document with that id")
    keys = ("id", "title", "url", "length", "pagerank", "inlinks")
    return {**dict(zip(keys, row, strict=True)), "text": ix.text(doc_id)}


@app.get("/api/stats", summary="Index and query statistics")
async def stats() -> dict:
    return index().stats()


@app.get("/api/health", summary="Health check")
async def health() -> dict:
    return {"status": "ok", "documents": index().n}
