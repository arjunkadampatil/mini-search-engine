export type Mode = 'tfidf' | 'bm25' | 'bm25_pagerank';

export const MODES: { value: Mode; label: string }[] = [
  { value: 'tfidf', label: 'TF-IDF' },
  { value: 'bm25', label: 'BM25' },
  { value: 'bm25_pagerank', label: 'BM25 + PageRank' },
];

export const DEFAULT_MODE: Mode = 'bm25_pagerank';

export function isMode(value: string | null): value is Mode {
  return MODES.some((m) => m.value === value);
}

export interface Segment {
  text: string;
  hit: boolean;
}

export interface Hit {
  id: number;
  title: string;
  url: string;
  score: number;
  snippet: Segment[];
}

export interface SearchResults {
  query: string;
  mode: Mode;
  total: number;
  page: number;
  size: number;
  hits: Hit[];
  did_you_mean: string | null;
  took_ms: number;
}

export interface Doc {
  id: number;
  title: string;
  url: string;
  length: number;
  pagerank: number;
  inlinks: number;
  text: string;
}

export interface Stats {
  documents: number;
  pages_crawled: number;
  duplicates_removed: number;
  terms: number;
  postings: number;
  positions: number;
  words: number;
  links: number;
  avg_doc_length: number;
  built_at: string;
  build_seconds: number;
  index_bytes: number;
  queries_served: number;
  avg_latency_ms: number | null;
  p95_latency_ms: number | null;
  duplicate_examples: { title: string; url: string; duplicate_of: string; distance: number }[];
}

export class ApiError extends Error {
  constructor(
    message: string,
    readonly status: number,
  ) {
    super(message);
  }
}

async function get<T>(path: string, params: Record<string, string | number> = {}, signal?: AbortSignal): Promise<T> {
  const qs = new URLSearchParams(Object.entries(params).map(([k, v]) => [k, String(v)])).toString();
  let res: Response;
  try {
    res = await fetch(qs ? `${path}?${qs}` : path, { signal });
  } catch (e) {
    if ((e as Error).name === 'AbortError') throw e;
    throw new ApiError('Could not reach the search server. It may be waking up; try again in a few seconds.', 0);
  }
  if (!res.ok) {
    const body = await res.json().catch(() => null);
    const detail = typeof body?.detail === 'string' ? body.detail : `The server answered ${res.status}.`;
    throw new ApiError(detail, res.status);
  }
  return res.json() as Promise<T>;
}

export const api = {
  search: (q: string, mode: Mode, page: number, signal?: AbortSignal) => get<SearchResults>('/api/search', { q, mode, page }, signal),
  suggest: (q: string, signal?: AbortSignal) => get<{ suggestions: string[] }>('/api/suggest', { q }, signal).then((r) => r.suggestions),
  doc: (id: number, signal?: AbortSignal) => get<Doc>(`/api/doc/${id}`, {}, signal),
  stats: (signal?: AbortSignal) => get<Stats>('/api/stats', {}, signal),
};

export function searchHref(q: string, mode: Mode = DEFAULT_MODE, page = 1) {
  const params = new URLSearchParams({ q });
  if (mode !== DEFAULT_MODE) params.set('mode', mode);
  if (page > 1) params.set('page', String(page));
  return `/search?${params}`;
}

export function displayUrl(url: string) {
  try {
    const u = new URL(url);
    return `${u.host}${decodeURIComponent(u.pathname).replace(/\/$/, '').replaceAll('/', ' › ')}`;
  } catch {
    return url;
  }
}

export function formatBytes(n: number) {
  if (n < 1024) return `${n} B`;
  if (n < 1024 ** 2) return `${(n / 1024).toFixed(1)} KB`;
  return `${(n / 1024 ** 2).toFixed(1)} MB`;
}

export const formatNumber = (n: number) => n.toLocaleString('en-US');
