import { Link } from 'react-router';
import EvalChart, { type MethodScores } from '../components/EvalChart';
import evaluation from '../data/eval.json';
import { searchHref } from '../lib/api';

const PIPELINE = [
  ['Crawl', 'A polite crawler walks Wikipedia category pages from 19 computer-science seed categories, obeys robots.txt, sends at most one request per second with a user agent that names this project, and can resume where it stopped.'],
  ['Clean', 'Article HTML is reduced to headings, paragraphs and lists; references, infoboxes, tables and navigation boxes are dropped. Links to other articles are kept for PageRank.'],
  ['Analyse', 'Text is lower-cased, accents are folded, words are split, stopwords removed and the rest stemmed with a Porter stemmer written for this project. Positions still count the stopwords, so phrase queries stay exact.'],
  ['Deduplicate', 'Each page gets a 64-bit SimHash over 3-word shingles. Pages within 3 bits of an earlier page are dropped, found with the 4-block pigeonhole trick instead of comparing every pair.'],
  ['Index', 'A positional inverted index is written to one SQLite file: for each term, a varint-encoded postings list of document gaps and position gaps. Document lengths, TF-IDF norms and PageRank are stored next to it.'],
  ['Rank', 'Queries are scored with BM25 or TF-IDF over the postings, optionally blended with PageRank computed by power iteration over the link graph.'],
];

const SYNTAX = [
  ['binary search tree', 'Ranked: any of the words, best matches first'],
  ['"dynamic programming"', 'Exact phrase'],
  ['sorting AND stable', 'Both words'],
  ['heap OR stack', 'Either word'],
  ['python NOT snake', 'Exclude a word (also: python -snake)'],
  ['(sorting OR searching) algorithm', 'Group with parentheses; NOT binds tighter than AND, AND tighter than OR'],
];

export default function About() {
  const methods = evaluation.methods as MethodScores[];
  return (
    <div className="mx-auto max-w-3xl space-y-12">
      <header>
        <h1 className="text-3xl font-bold">How it works</h1>
        <p className="muted mt-2">
          Every part of this search engine, from the crawler to the ranking, is written from scratch in Python. No Elasticsearch, Lucene or search library is used. The API runs in under 512 MB of memory, reading the index from
          disk.
        </p>
      </header>

      <section aria-labelledby="pipeline">
        <h2 id="pipeline" className="text-2xl font-semibold">
          Pipeline
        </h2>
        <ol className="mt-4 space-y-3">
          {PIPELINE.map(([name, text], i) => (
            <li key={name} className="card flex gap-4">
              <span aria-hidden="true" className="grid h-8 w-8 shrink-0 place-items-center rounded-full bg-primary-soft font-display font-bold text-primary dark:bg-indigo-500/15 dark:text-indigo-300">
                {i + 1}
              </span>
              <div>
                <h3 className="font-semibold">{name}</h3>
                <p className="mt-1 text-sm leading-relaxed">{text}</p>
              </div>
            </li>
          ))}
        </ol>
      </section>

      <section aria-labelledby="syntax">
        <h2 id="syntax" className="text-2xl font-semibold">
          Query syntax
        </h2>
        <div className="mt-4 overflow-x-auto rounded-card border border-slate-200 dark:border-slate-800">
          <table className="w-full text-left text-sm">
            <thead className="bg-slate-100 dark:bg-slate-900">
              <tr>
                <th scope="col" className="px-3 py-2 font-semibold">Query</th>
                <th scope="col" className="px-3 py-2 font-semibold">Meaning</th>
              </tr>
            </thead>
            <tbody>
              {SYNTAX.map(([q, meaning]) => (
                <tr key={q} className="border-t border-slate-200 dark:border-slate-800">
                  <td className="px-3 py-2">
                    <Link to={searchHref(q)} className="link font-mono text-[13px]">
                      {q}
                    </Link>
                  </td>
                  <td className="px-3 py-2">{meaning}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <p className="muted mt-3 text-sm">Operators must be upper case. Misspelled words get a “Did you mean” suggestion (edit distance up to 2 over the index vocabulary), and the search box completes the last word with common terms.</p>
      </section>

      <section aria-labelledby="ranking">
        <h2 id="ranking" className="text-2xl font-semibold">
          Ranking
        </h2>
        <dl className="mt-4 space-y-3 text-sm leading-relaxed">
          <div className="card">
            <dt className="font-semibold">TF-IDF</dt>
            <dd className="mt-1">
              Sum over query terms of (1 + log tf) · idf², divided by the document’s vector length (lnc.ltc cosine without the constant query norm), with idf = log(N / df).
            </dd>
          </div>
          <div className="card">
            <dt className="font-semibold">BM25</dt>
            <dd className="mt-1">k1 = 1.2, b = 0.75, idf = log(1 + (N − df + 0.5) / (df + 0.5)).</dd>
          </div>
          <div className="card">
            <dt className="font-semibold">BM25 + PageRank</dt>
            <dd className="mt-1">
              (1 − w) · BM25 / max BM25 + w · PageRank, where PageRank is log-scaled to 0–1 and w = {evaluation.pr_weight} by default (the API takes <code>pr_weight</code>). PageRank uses damping 0.85 and spreads the rank of pages without
              out-links evenly.
            </dd>
          </div>
        </dl>
      </section>

      <section aria-labelledby="evaluation">
        <h2 id="evaluation" className="text-2xl font-semibold">
          Evaluation
        </h2>
        {methods.length === 0 ? (
          <p className="muted mt-3">The evaluation has not been run on this index yet.</p>
        ) : (
          <>
            <p className="mt-3 text-sm leading-relaxed">
              {evaluation.queries} test queries with relevance labels drafted with AI assistance and reviewed by Arjun (graded 0–2, judged on the pooled top 10 of all three methods). Precision@10 and MRR count grade 1 and 2 as relevant; nDCG@10 uses the grades. BM25 scored best, so it is the default; adding PageRank lifts broad, well-linked overview pages, which helps some queries and hurts others.
            </p>
            <div className="mt-4">
              <EvalChart methods={methods} />
            </div>
            <div className="mt-4 overflow-x-auto rounded-card border border-slate-200 dark:border-slate-800">
              <table className="w-full text-left text-sm" data-testid="eval-table">
                <caption className="sr-only">Evaluation scores by ranking method</caption>
                <thead className="bg-slate-100 dark:bg-slate-900">
                  <tr>
                    <th scope="col" className="px-3 py-2 font-semibold">Method</th>
                    <th scope="col" className="px-3 py-2 text-right font-semibold">P@10</th>
                    <th scope="col" className="px-3 py-2 text-right font-semibold">MRR</th>
                    <th scope="col" className="px-3 py-2 text-right font-semibold">nDCG@10</th>
                  </tr>
                </thead>
                <tbody>
                  {methods.map((m) => (
                    <tr key={m.mode} className="border-t border-slate-200 tabular-nums dark:border-slate-800">
                      <th scope="row" className="px-3 py-2 font-medium">{m.label}</th>
                      <td className="px-3 py-2 text-right">{m.p10.toFixed(3)}</td>
                      <td className="px-3 py-2 text-right">{m.mrr.toFixed(3)}</td>
                      <td className="px-3 py-2 text-right">{m.ndcg10.toFixed(3)}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </>
        )}
      </section>

      <section aria-labelledby="credits">
        <h2 id="credits" className="text-2xl font-semibold">
          Credits
        </h2>
        <ul className="mt-3 list-disc space-y-2 pl-5 text-sm leading-relaxed">
          <li>
            Article text comes from{' '}
            <a className="link" href="https://en.wikipedia.org/">
              English Wikipedia
            </a>{' '}
            and is used under{' '}
            <a className="link" href="https://creativecommons.org/licenses/by-sa/4.0/">
              CC BY-SA 4.0
            </a>
            ; every result links to its article.
          </li>
          <li>
            The fetcher and the rolling-hash SimHash grew out of my coursework for Search Engines &amp; Information Retrieval (Spring 2026),{' '}
            <a className="link" href="https://github.com/arjunkadampatil/SEIR_Projects">
              SEIR_Projects
            </a>
            .
          </li>
          <li>Porter stemmer after M. F. Porter, “An algorithm for suffix stripping” (1980); BM25 after Robertson and Zaragoza; PageRank after Brin and Page (1998).</li>
        </ul>
      </section>
    </div>
  );
}
