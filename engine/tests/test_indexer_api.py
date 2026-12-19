import json
import sqlite3
from contextlib import closing

import pytest
from fastapi.testclient import TestClient

from minisearch import api
from minisearch.indexer import main, read_sample
from minisearch.indexer import wiki_title as title_of
from tests.conftest import PAGES


def test_index_tables(index_path):
    db = sqlite3.connect(index_path)
    meta = dict(db.execute("SELECT key, value FROM meta"))
    assert meta["documents"] == "9" and meta["pages_crawled"] == "10" and meta["duplicates_removed"] == "1"
    assert db.execute("SELECT df FROM terms WHERE term = 'tree'").fetchone() == (2,)
    assert db.execute("SELECT df FROM words WHERE word = 'binary'").fetchone() == (2,)
    assert db.execute("SELECT COUNT(*) FROM words WHERE df < 2").fetchone() == (0,)


def test_links_follow_redirects_and_duplicates(index):
    bst, search_algo, ml, toc = (index.titles.index(t) for t in (
        "Binary search tree", "Binary search algorithm", "Machine learning", "Theory of computation"
    ))  # fmt: skip
    db = index.db
    inlinks = dict(db.execute("SELECT id, inlinks FROM docs"))
    assert inlinks[search_algo] == 1  # linked as "Binary search algorithm" and "Binary search": one edge
    assert inlinks[ml] == 1  # the link to the removed mirror counts for the page that was kept
    assert inlinks[toc] == 1
    assert inlinks[bst] == 2


def test_wiki_title():
    assert title_of("https://en.wikipedia.org/wiki/C%2B%2B") == "C++"
    assert title_of("https://en.wikipedia.org/wiki/Hash_table") == "Hash table"


def test_sample_export_and_rebuild(tmp_path):
    crawl = tmp_path / "crawl.sqlite"
    db = sqlite3.connect(crawl)
    db.execute("CREATE TABLE pages (url, requested, title, text, links, fetched_at)")
    for i, p in enumerate(PAGES):
        db.execute(
            "INSERT INTO pages VALUES (?, ?, ?, ?, ?, ?)",
            (p["url"], p.get("requested", p["url"]), p["title"], p["text"], json.dumps(p["links"]), i),
        )
    db.commit()
    db.close()
    sample = tmp_path / "sample" / "pages.jsonl.gz"
    main(["--crawl", str(crawl), "--export-sample", "4", "--out", str(sample)])
    assert [p["title"] for p in read_sample(sample)] == [p["title"] for p in PAGES[:4]]
    out = tmp_path / "index.sqlite"
    main(["--sample", str(sample), "--out", str(out)])
    assert count_docs(out) == 4
    main(["--crawl", str(crawl), "--out", str(out)])
    assert count_docs(out) == 9


def count_docs(path):
    with closing(sqlite3.connect(path)) as db:
        return db.execute("SELECT COUNT(*) FROM docs").fetchone()[0]


@pytest.fixture(scope="module")
def client(index_path, monkeypatch_module):
    monkeypatch_module.setenv("INDEX_PATH", str(index_path))
    with TestClient(api.app) as c:
        yield c


@pytest.fixture(scope="module")
def monkeypatch_module():
    with pytest.MonkeyPatch.context() as mp:
        yield mp


def test_api_search(client):
    r = client.get("/api/search", params={"q": '"binary search" -array', "mode": "bm25"})
    assert r.status_code == 200
    body = r.json()
    assert body["total"] == 1 and body["hits"][0]["title"] == "Binary search tree"
    assert {"text", "hit"} <= set(body["hits"][0]["snippet"][0])
    assert client.get("/api/search", params={"q": "tree", "mode": "nope"}).status_code == 422
    assert client.get("/api/search", params={"q": ""}).status_code == 422


def test_api_suggest_doc_stats_health(client):
    assert client.get("/api/suggest", params={"q": "comp"}).json()["suggestions"][0] == "computer"
    doc = client.get("/api/doc/0").json()
    assert doc["title"] == "Binary search tree" and doc["text"].startswith("A binary search tree")
    assert client.get("/api/doc/999").status_code == 404
    stats = client.get("/api/stats").json()
    assert stats["documents"] == 9 and stats["queries_served"] >= 1
    assert client.get("/api/health").json() == {"status": "ok", "documents": 9}
    assert client.get("/api/openapi.json").json()["info"]["title"] == "Mini Search Engine API"
