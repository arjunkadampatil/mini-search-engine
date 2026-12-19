"""Builds the search index: crawled pages -> SimHash dedup -> positional inverted index + PageRank, in one SQLite file.

python -m minisearch.indexer --crawl data/crawl.sqlite --out data/index.sqlite
python -m minisearch.indexer --sample data/sample/pages.jsonl.gz --out data/index.sqlite
"""

from __future__ import annotations

import argparse
import gzip
import json
import math
import sqlite3
import time
import zlib
from array import array
from collections import Counter
from collections.abc import Iterable, Iterator
from pathlib import Path
from urllib.parse import unquote, urldefrag, urlsplit

from .pagerank import pagerank
from .postings import encode_doc
from .simhash import near_duplicates, shingles, simhash
from .text import tokens

SCHEMA = """
CREATE TABLE docs (
  id INTEGER PRIMARY KEY, url TEXT NOT NULL, title TEXT NOT NULL, length INTEGER NOT NULL,
  norm REAL NOT NULL, pagerank REAL NOT NULL, pr_norm REAL NOT NULL, inlinks INTEGER NOT NULL, text BLOB NOT NULL
);
CREATE TABLE terms (
  term TEXT PRIMARY KEY, df INTEGER NOT NULL, cf INTEGER NOT NULL, postings BLOB NOT NULL
) WITHOUT ROWID;
CREATE TABLE words (word TEXT PRIMARY KEY, df INTEGER NOT NULL) WITHOUT ROWID;
CREATE TABLE dupes (url TEXT NOT NULL, title TEXT NOT NULL, dup_of INTEGER NOT NULL, distance INTEGER NOT NULL);
CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT NOT NULL) WITHOUT ROWID;
"""


def read_crawl(path: Path) -> Iterator[dict]:
    db = sqlite3.connect(path)
    for url, requested, title, text, links in db.execute(
        "SELECT url, requested, title, text, links FROM pages ORDER BY fetched_at"
    ):
        yield {"url": url, "requested": requested, "title": title, "text": text, "links": json.loads(links)}


def read_sample(path: Path) -> Iterator[dict]:
    with gzip.open(path, "rt", encoding="utf-8") as f:
        for line in f:
            yield json.loads(line)


def doc_text(page: dict) -> str:
    return f"{page['title']}\n\n{page['text']}"


def wiki_title(url: str) -> str:
    return unquote(urlsplit(url).path.rsplit("/", 1)[-1]).replace("_", " ")


def build(pages: Iterable[dict], out: Path, source: str = "", log=print) -> dict:
    t0 = time.time()
    pages = list(pages)
    log(f"{len(pages)} pages read")

    # 1. Fingerprint every page for near-duplicate detection. Tokens are not kept: at 5,000 pages they would need
    #    more than a gigabyte, so pass 2 tokenizes again.
    analysed = [(p, simhash(shingles([t.term for t in tokens(doc_text(p)) if t.term]))) for p in pages]
    dup_of = near_duplicates((i, fp) for i, (_, fp) in enumerate(analysed))
    log(f"{len(dup_of)} near-duplicates removed by SimHash")

    # 2. Positional postings, written straight into per-term byte arrays in doc-id order.
    postings: dict[str, bytearray] = {}
    last_doc: dict[str, int] = {}
    cf: Counter[str] = Counter()
    df: Counter[str] = Counter()
    word_df: Counter[str] = Counter()
    doc_terms: list[tuple[array, array]] = []  # per doc: term ids and tfs, for TF-IDF norms
    term_ids: dict[str, int] = {}
    kept: list[dict] = []
    kept_of: dict[int, int] = {}  # page index -> doc id
    lengths: list[int] = []
    for i, (p, _fp) in enumerate(analysed):
        if i in dup_of:
            continue
        doc = len(kept)
        kept_of[i] = doc
        kept.append(p)
        positions: dict[str, list[int]] = {}
        toks = list(tokens(doc_text(p)))
        for t in toks:
            if t.term:
                positions.setdefault(t.term, []).append(t.position)
        word_df.update({t.word for t in toks if t.term and t.word.isalpha() and len(t.word) > 1})
        ids, tfs = array("I"), array("I")
        for term, pos in positions.items():
            buf = postings.setdefault(term, bytearray())
            encode_doc(buf, doc - last_doc.get(term, 0), pos)
            last_doc[term] = doc
            df[term] += 1
            cf[term] += len(pos)
            ids.append(term_ids.setdefault(term, len(term_ids)))
            tfs.append(len(pos))
        doc_terms.append((ids, tfs))
        lengths.append(sum(len(pos) for pos in positions.values()))
    n = len(kept)
    log(f"{n} documents, {len(postings)} terms indexed")

    # 3. TF-IDF vector lengths (lnc weighting: 1 + log tf, times idf), for cosine normalisation.
    idf_by_id = [0.0] * len(term_ids)
    for term, tid in term_ids.items():
        idf_by_id[tid] = math.log(n / df[term])
    norms = [
        math.sqrt(sum(((1 + math.log(tf)) * idf_by_id[tid]) ** 2 for tid, tf in zip(ids, tfs, strict=True))) or 1.0
        for ids, tfs in doc_terms
    ]

    # 4. PageRank over links between indexed pages. Links name pages by title; redirects are matched through the
    #    title that was requested as well as the canonical one.
    by_title: dict[str, int] = {}
    for doc, p in enumerate(kept):
        for name in (p["title"], wiki_title(p["url"]), wiki_title(p.get("requested") or p["url"])):
            by_title.setdefault(name.lower(), doc)
    for i, original in dup_of.items():  # links to a removed duplicate count for the page that was kept
        if original in kept_of:
            by_title.setdefault(analysed[i][0]["title"].lower(), kept_of[original])
    edges = {(doc, by_title[t.lower()]) for doc, p in enumerate(kept) for t in p["links"] if t.lower() in by_title}
    edges = {(a, b) for a, b in edges if a != b}
    ranks = pagerank(n, edges)
    inlinks = Counter(b for _, b in edges)
    logs = [math.log(r) for r in ranks] or [0.0]
    lo, hi = min(logs), max(logs)
    pr_norm = [(x - lo) / (hi - lo) if hi > lo else 0.0 for x in logs]
    log(f"PageRank over {len(edges)} links")

    # 5. Write everything into one SQLite file.
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(".tmp")
    tmp.unlink(missing_ok=True)
    db = sqlite3.connect(tmp)
    db.executescript(SCHEMA)
    db.executemany(
        "INSERT INTO docs VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (
            (doc, urldefrag(p["url"]).url, p["title"], lengths[doc], norms[doc], ranks[doc], pr_norm[doc], inlinks[doc],
             zlib.compress(p["text"].encode(), 6))
            for doc, p in enumerate(kept)
        ),
    )  # fmt: skip
    db.executemany(
        "INSERT INTO terms VALUES (?, ?, ?, ?)", ((t, df[t], cf[t], bytes(b)) for t, b in sorted(postings.items()))
    )
    db.executemany("INSERT INTO words VALUES (?, ?)", sorted((w, c) for w, c in word_df.items() if c >= 2))
    db.executemany(
        "INSERT INTO dupes VALUES (?, ?, ?, ?)",
        (
            (analysed[i][0]["url"], analysed[i][0]["title"], kept_of[o], (analysed[i][1] ^ analysed[o][1]).bit_count())
            for i, o in dup_of.items()
        ),
    )
    stats = {
        "documents": n,
        "pages_crawled": len(pages),
        "duplicates_removed": len(dup_of),
        "terms": len(postings),
        "postings": sum(df.values()),
        "positions": sum(cf.values()),
        "words": sum(1 for c in word_df.values() if c >= 2),
        "links": len(edges),
        "avg_doc_length": sum(lengths) / max(1, n),
        "source": source,
        "built_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "build_seconds": round(time.time() - t0, 1),
    }
    db.executemany("INSERT INTO meta VALUES (?, ?)", ((k, json.dumps(v)) for k, v in stats.items()))
    db.commit()
    db.execute("VACUUM")
    db.close()
    tmp.replace(out)
    log(f"index written to {out} ({out.stat().st_size / 1e6:.1f} MB) in {stats['build_seconds']} s")
    return stats


def export_sample(crawl: Path, out: Path, n: int) -> None:
    """Writes the first n crawled pages as gzipped JSON lines (the small sample kept in git)."""
    out.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(out, "wt", encoding="utf-8", compresslevel=9) as f:
        for i, page in enumerate(read_crawl(crawl)):
            if i >= n:
                break
            f.write(json.dumps(page, ensure_ascii=False) + "\n")


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(description="Build the search index.")
    src = p.add_mutually_exclusive_group(required=True)
    src.add_argument("--crawl", type=Path, help="crawl database from minisearch.crawler")
    src.add_argument("--sample", type=Path, help="gzipped JSON lines of pages")
    p.add_argument("--out", type=Path, default=Path("data/index.sqlite"))
    p.add_argument("--export-sample", type=int, metavar="N", help="with --crawl: write the first N pages to --out")
    a = p.parse_args(argv)
    if a.export_sample:
        export_sample(a.crawl, a.out, a.export_sample)
        return
    pages = read_crawl(a.crawl) if a.crawl else read_sample(a.sample)
    build(pages, a.out, source=str(a.crawl or a.sample))


if __name__ == "__main__":
    main()
