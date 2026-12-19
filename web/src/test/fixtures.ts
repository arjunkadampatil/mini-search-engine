import { vi } from 'vitest';
import type { Doc, SearchResults, Stats } from '../lib/api';

export const RESULTS: SearchResults = {
  query: 'binary search tree',
  mode: 'bm25_pagerank',
  total: 23,
  page: 1,
  size: 10,
  took_ms: 4.2,
  did_you_mean: null,
  hits: [
    {
      id: 7,
      title: 'Binary search tree',
      url: 'https://en.wikipedia.org/wiki/Binary_search_tree',
      score: 0.91,
      snippet: [
        { text: 'A ', hit: false },
        { text: 'binary', hit: true },
        { text: ' ', hit: false },
        { text: 'search', hit: true },
        { text: ' ', hit: false },
        { text: 'tree', hit: true },
        { text: ' is a rooted binary tree …', hit: false },
      ],
    },
    { id: 3, title: 'AVL tree', url: 'https://en.wikipedia.org/wiki/AVL_tree', score: 0.5, snippet: [{ text: 'A self-balancing tree.', hit: false }] },
  ],
};

export const STATS: Stats = {
  documents: 4987,
  pages_crawled: 5000,
  duplicates_removed: 13,
  terms: 120345,
  postings: 2000000,
  positions: 9000000,
  words: 40000,
  links: 90000,
  avg_doc_length: 1800.4,
  built_at: '2026-12-19T10:00:00Z',
  build_seconds: 95.2,
  index_bytes: 52_428_800,
  queries_served: 12,
  avg_latency_ms: 21.5,
  p95_latency_ms: 60.25,
  duplicate_examples: [{ title: 'Sorting (copy)', url: 'https://en.wikipedia.org/wiki/Sorting_copy', duplicate_of: 'Sorting', distance: 2 }],
};

export const DOC: Doc = {
  id: 7,
  title: 'Binary search tree',
  url: 'https://en.wikipedia.org/wiki/Binary_search_tree',
  length: 1500,
  pagerank: 0.00042,
  inlinks: 31,
  text: 'A binary search tree is a rooted binary tree.\n\nOperations\nSearching starts at the root.',
};

type Route = (url: URL) => unknown;

// Replaces fetch with handlers keyed by path; a handler returning a Response is passed through as is.
export function mockFetch(routes: Record<string, Route>) {
  const calls: URL[] = [];
  const fn = vi.fn(async (input: RequestInfo | URL) => {
    const url = new URL(String(input), 'http://localhost');
    calls.push(url);
    const route = Object.entries(routes).find(([path]) => url.pathname === path || (path.endsWith('*') && url.pathname.startsWith(path.slice(0, -1))));
    if (!route) return new Response(JSON.stringify({ detail: 'Not Found' }), { status: 404 });
    const body = route[1](url);
    return body instanceof Response ? body : new Response(JSON.stringify(body), { status: 200, headers: { 'content-type': 'application/json' } });
  });
  vi.stubGlobal('fetch', fn);
  return calls;
}
