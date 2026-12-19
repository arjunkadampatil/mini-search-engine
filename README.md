# Mini Search Engine

[![CI](https://github.com/arjunkadampatil/mini-search-engine/actions/workflows/ci.yml/badge.svg)](https://github.com/arjunkadampatil/mini-search-engine/actions/workflows/ci.yml)
![Python 3.12](https://img.shields.io/badge/python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.128-009688?logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=black)
![License: MIT](https://img.shields.io/badge/license-MIT-4F46E5)

A web search engine written from scratch over **4,949 Wikipedia computer-science articles**. It has a polite crawler, a positional inverted index stored in SQLite, BM25 and TF-IDF ranking blended with PageRank, and SimHash near-duplicate removal. Queries support exact phrases, AND/OR/NOT, spelling correction and autocomplete. No Elasticsearch, Lucene or search library is used.

**Live demo:** https://mini-search-arjunkadam.vercel.app · **API docs:** https://mini-search-engine-api-phqj.onrender.com/api/docs

> The API runs on Render's free plan and sleeps when idle, so the first search after a quiet spell can take up to a minute while it wakes up.

![Search results for "binary search tree"](docs/results.png)

| Dark mode, phrase + NOT | Spelling correction | 360 px phone |
|---|---|---|
| ![Results in dark mode](docs/results-dark.png) | !["Did you mean" for a misspelled query](docs/did-you-mean.png) | ![Results on a 360 px phone](docs/mobile.png) |

## Features

| | |
|---|---|
| **Polite crawler** | Walks Wikipedia category pages breadth-first from 19 CS seed categories. It obeys `robots.txt` (including `Crawl-delay`), sends at most one request per second, names the project and repo in its user agent, limits category depth, backs off on 429/5xx, and resumes from its SQLite frontier after a stop. |
| **Text processing** | Lower-casing, accent folding, a SMART-style stopword list, and a Porter stemmer written for this project (checked against NLTK's original-algorithm mode). `C++`, `C#` and numbers are kept intact. |
| **Positional inverted index** | One SQLite file. Each term has a varint-encoded postings blob of doc-id gaps and position gaps. Document lengths, TF-IDF norms and PageRank are stored per document. The API reads postings from disk on demand through a small LRU cache. |
| **Near-duplicate removal** | 64-bit SimHash over 3-word shingles. Pages within 3 bits of an earlier page are dropped, and candidate pairs come from the 4×16-bit pigeonhole trick instead of comparing every pair. **51 near-duplicates removed** from 5,000 crawled pages. All 51 were redirects into a section of an article already crawled (`Binary_CORDIC` → `CORDIC#Binary`), which the crawler's URL check missed because of the `#fragment`. The crawler now strips fragments, and SimHash stays as the safety net. |
| **Ranking** | BM25 (k1 = 1.2, b = 0.75) by default, TF-IDF (lnc.ltc cosine), or BM25 blended with PageRank: `(1 − w)·BM25/max + w·PageRank`, with PageRank log-scaled to 0–1 and `w = 0.2` by default (configurable per request). PageRank uses power iteration with damping 0.85 and spreads dangling mass evenly. |
| **Query language** | `"exact phrases"` (stopwords keep their slot, so `"theory of computation"` is exact), `AND`, `OR`, `NOT` / `-word`, and parentheses. NOT binds tighter than AND, and AND tighter than OR. Plain queries are ranked OR. |
| **Did you mean** | Damerau-Levenshtein distance ≤ 2 over the indexed vocabulary (words seen in ≥ 2 articles), restricted by length and leading letters, with ties going to the more common word. |
| **Autocomplete** | Completes the last word of the query by prefix over the vocabulary, most frequent first, through an accessible ARIA combobox. |
| **Snippets** | The window with the most distinct query terms, highlighted. A regex on stem prefixes finds candidate words, so the whole article is never stemmed. |
| **Stats page** | Documents, terms, duplicates removed (with examples), index size, and average and p95 query latency. |

## Evaluation

20 queries with **relevance labels drafted with AI assistance and reviewed by Arjun** for this repository (not a standard test collection), stored in [`engine/eval/queries.json`](engine/eval/queries.json). Each query was judged on the pooled top 10 of all three methods: 2 = the article is about the topic, 1 = it covers the topic substantially, unlisted = not relevant. Precision@10 and MRR count grades 1 and 2 as relevant; nDCG@10 uses the grades. Every judgement can be checked in [`engine/eval/labels_review.md`](engine/eval/labels_review.md), which lists each query's pooled results with a snippet and their label.

<!-- eval:start -->
| Ranking | Precision@10 | MRR | nDCG@10 |
|---|---|---|---|
| TF-IDF | 0.465 | 0.736 | 0.513 |
| BM25 | 0.615 | 0.950 | 0.776 |
| BM25 + PageRank | 0.570 | 0.933 | 0.748 |

20 queries over 4,949 documents, evaluated on 2026-12-19. Best nDCG@10: BM25. PageRank weight w = 0.2.
<!-- eval:end -->

![Precision@10, MRR and nDCG@10 for TF-IDF, BM25 and BM25 + PageRank](docs/eval-chart.svg)

**What the numbers say**
- **BM25 beats TF-IDF on every metric.** Cosine-normalised TF-IDF strongly favours short articles. For "sql query optimization" its top 10 is mostly short pages about SQL standard revisions, with no relevant result at all.
- **PageRank did not help on average** (nDCG@10 0.748 vs 0.776). It lifts broad, heavily linked overview pages. That helps on broad queries ("balanced binary search tree" 0.64 → 0.72, "lexical analysis parser" 0.72 → 0.84) and hurts on specific ones ("functional programming language" puts *C (programming language)* first). So BM25 is the default, and the blend stays available in the ranking switch. The weight w = 0.2 was fixed before the evaluation and was not tuned on these labels, which would overfit 20 queries.
- **Coverage limits:** a 5,000-page crawl has no dedicated article for some topics, such as *SQL injection* and *Functional programming*, which caps precision on those queries for every method.

Reproduce with `uv run python -m minisearch.evaluate --index data/index.sqlite`. It rewrites this table, the chart and the About page data.

## Architecture

```mermaid
flowchart LR
  subgraph Build["Offline build (script / CI)"]
    W[(Wikipedia<br/>/wiki/ pages)] -->|robots.txt, ≤1 req/s| C[Crawler<br/>crawl.sqlite]
    C --> T[Tokenize · stopwords · Porter]
    T --> S[SimHash dedup]
    S --> I[Positional postings<br/>varint blobs]
    C -->|links| P[PageRank]
    I --> X[(index.sqlite)]
    P --> X
  end
  X -->|GitHub release asset,<br/>baked into the image| A
  subgraph Render["Render (Docker, 512 MB)"]
    A[FastAPI<br/>/api/search · suggest · doc · stats · health]
  end
  subgraph Vercel
    UI[React + Vite + Tailwind] -->|/api rewrite| A
  end
  U((Browser)) --> UI
```

## Tech stack

- **Engine:** Python 3.12 using only the standard library (`sqlite3`, `array`, `zlib`, `re`); `requests`, `beautifulsoup4` and `lxml` are used only by the crawler.
- **API:** FastAPI + Uvicorn, served from a `python:3.12-slim` Docker image.
- **Web:** React 19, React Router 7, Vite 8, Tailwind CSS 4, TypeScript; Inter and Plus Jakarta Sans fonts.
- **Testing:** pytest + coverage, ruff, Vitest + Testing Library, and Playwright in real Chrome.
- **Hosting:** Render (API) and Vercel (UI).

## Run it locally

Prerequisites: [uv](https://docs.astral.sh/uv/) and Node 22.

```bash
# 1. API on the committed 400-page sample (about 20 s to index)
cd engine
uv sync
uv run python -m minisearch.indexer --sample data/sample/pages.jsonl.gz --out data/index.sqlite
INDEX_PATH=data/index.sqlite uv run uvicorn minisearch.api:app --port 8000

# 2. Web UI (dev server proxies /api to :8000)
cd web
npm ci
npm run dev            # http://localhost:5173
```

To use the full index instead, download `index.sqlite.gz` from the [latest release](https://github.com/arjunkadampatil/mini-search-engine/releases) and gunzip it to `engine/data/index.sqlite`. You can also rebuild it yourself:

```bash
cd engine
uv run python -m minisearch.crawler --db data/crawl.sqlite --max-pages 5000   # about 3 h at 1 req/s; resumable
uv run python -m minisearch.indexer --crawl data/crawl.sqlite --out data/index.sqlite
```

### Environment variables

| Variable | Where | Default | Purpose |
|---|---|---|---|
| `INDEX_PATH` | API | `data/index.sqlite` | Path of the SQLite index |
| `PORT` | API (Docker) | `8000` | Port Uvicorn listens on (Render sets it) |
| `INDEX_URL` | Docker build arg | the release asset | Gzipped index to bake into the image; pass it empty to index the sample instead |
| `API_URL` | Vite dev/preview | `http://127.0.0.1:8000` | Where `/api` is proxied locally |

No secrets are needed anywhere. [`.env.example`](.env.example) lists these variables.

## API

Interactive docs live at `/api/docs` (OpenAPI at `/api/openapi.json`).

| Endpoint | Description |
|---|---|
| `GET /api/search?q=&mode=bm25_pagerank&page=1&size=10&pr_weight=0.2` | Ranked results with highlighted snippet segments, `total`, `did_you_mean` and `took_ms`. `mode` is `tfidf`, `bm25` or `bm25_pagerank`. |
| `GET /api/suggest?q=binary%20se` | Completions for the last word: `{"suggestions": ["binary search", …]}` |
| `GET /api/doc/{id}` | The indexed text of one document, with its URL, length, PageRank and in-link count |
| `GET /api/stats` | Index statistics, latency so far and duplicate examples |
| `GET /api/health` | `{"status": "ok", "documents": N}` (Render health check) |

```bash
curl 'https://mini-search-engine-api-phqj.onrender.com/api/search?q=%22hash+table%22+-cryptographic&mode=bm25'
```

## Tests

| Suite | What it covers | Result |
|---|---|---|
| `pytest` (engine) | Tokenizer, Porter (paper examples + NLTK cross-check), postings, SimHash, PageRank, phrase and boolean parsing, BM25/TF-IDF ranking, snippets, spelling, suggestions, index builder, evaluation metrics, API, and the crawler against a fake HTTP session | 59 tests, 98% coverage (CI requires ≥ 85%) |
| Vitest (web) | API client, search box keyboard and autocomplete, results, pagination, ranking switch, did-you-mean, document, stats and about pages, dark mode, chart | 22 tests, 99% statements |
| Playwright | Production build + real API on the sample index in real Chrome, desktop and 360 px: every page, search with autocomplete, phrase and boolean narrowing, ranking switch, spelling fix, pagination; fails on any page or console error | 10 tests |
| Docker | The image builds, answers `/api/health` and `/api/search` within a 512 MB memory limit | CI job |

```bash
cd engine && uv run pytest --cov
cd web && npm test && npm run test:e2e   # e2e needs the API on :8000
```

## Performance

Measured on the full 4,949-document index:

- **Index file:** 31 MB, including the compressed article text. 60,782 distinct terms, 3.6 million positions. Build time: about 150–190 s.
- **Memory:** 68 MB resident after a warm-up of queries, against Render's 512 MB limit.
- **Cold start:** 1.1 s from process start to the first answered search (the index is read from disk, not loaded into RAM).
- **Latency:** median 18 ms and p95 41 ms (server time, snippets included, on a laptop) over 25 queries: the 20 evaluation queries plus phrase, boolean, NOT-only and misspelled ones. On Render the first request after idling also waits for the free instance to wake.

## Deployment

- **API on Render:** [`render.yaml`](render.yaml) defines a Docker web service (free plan, Singapore, health check `/api/health`). The [`Dockerfile`](Dockerfile) downloads the gzipped index from the GitHub release at build time, so the repo stays small and the image starts without building anything.
- **UI on Vercel:** set the project root to `web/`. [`web/vercel.json`](web/vercel.json) rewrites `/api/*` to the Render service and sends every other path to the SPA.

## Roadmap

- Incremental re-indexing instead of full rebuilds
- Query-time synonym expansion (e.g. *BST* → *binary search tree*)
- Learning the PageRank weight from the labelled queries instead of fixing it
- A second labeller and agreement statistics for the evaluation set

## Credits

- Solo project by **Arjun Kadam**.
- The page fetcher and the polynomial rolling hash + SimHash started as my coursework for *Search Engines & Information Retrieval* (Spring 2026) in [SEIR_Projects](https://github.com/arjunkadampatil/SEIR_Projects). This repo reworks them: SimHash now mixes hashes with splitmix64 and uses 3-word shingles, because the original word-level hash left the top bits nearly constant.
- Article text is from [English Wikipedia](https://en.wikipedia.org/) under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Every result links back to its article, and the committed sample and the released index carry the same licence for that text.
- Porter, *An algorithm for suffix stripping* (1980); Robertson & Zaragoza, *The Probabilistic Relevance Framework: BM25 and Beyond* (2009); Brin & Page, *The Anatomy of a Large-Scale Hypertextual Web Search Engine* (1998); Charikar, *Similarity estimation techniques from rounding algorithms* (2002).

## License

Code: [MIT](LICENSE) © 2026 Arjun Kadam. Wikipedia text in `engine/data/sample/` and the released index: CC BY-SA 4.0.
