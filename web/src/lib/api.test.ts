import { afterEach, describe, expect, it, vi } from 'vitest';
import { mockFetch } from '../test/fixtures';
import { api, ApiError, displayUrl, formatBytes, formatNumber, isMode, searchHref } from './api';

afterEach(() => vi.unstubAllGlobals());

describe('helpers', () => {
  it('builds search links, leaving defaults out', () => {
    expect(searchHref('a b')).toBe('/search?q=a+b');
    expect(searchHref('"x" -y', 'tfidf', 3)).toBe('/search?q=%22x%22+-y&mode=tfidf&page=3');
  });

  it('validates modes', () => {
    expect(isMode('bm25')).toBe(true);
    expect(isMode('pagerank')).toBe(false);
    expect(isMode(null)).toBe(false);
  });

  it('formats URLs, sizes and numbers', () => {
    expect(displayUrl('https://en.wikipedia.org/wiki/C%2B%2B')).toBe('en.wikipedia.org › wiki › C++');
    expect(displayUrl('not a url')).toBe('not a url');
    expect(formatBytes(512)).toBe('512 B');
    expect(formatBytes(2048)).toBe('2.0 KB');
    expect(formatBytes(5 * 1024 ** 2)).toBe('5.0 MB');
    expect(formatNumber(1234567)).toBe('1,234,567');
  });
});

describe('api', () => {
  it('sends the query, mode and page', async () => {
    const calls = mockFetch({ '/api/search': () => ({ hits: [] }), '/api/suggest': () => ({ suggestions: ['graph'] }) });
    await api.search('graph theory', 'bm25', 2);
    expect(Object.fromEntries(calls[0].searchParams)).toEqual({ q: 'graph theory', mode: 'bm25', page: '2' });
    expect(await api.suggest('gra')).toEqual(['graph']);
  });

  it('turns error bodies into ApiError', async () => {
    mockFetch({ '/api/doc/*': () => new Response(JSON.stringify({ detail: 'No document with that id' }), { status: 404 }) });
    await expect(api.doc(5)).rejects.toMatchObject({ message: 'No document with that id', status: 404 });
    mockFetch({ '/api/stats': () => new Response('oops', { status: 502 }) });
    await expect(api.stats()).rejects.toMatchObject({ message: 'The server answered 502.' });
  });

  it('explains network failures and passes aborts through', async () => {
    vi.stubGlobal('fetch', vi.fn().mockRejectedValue(new TypeError('Failed to fetch')));
    await expect(api.stats()).rejects.toBeInstanceOf(ApiError);
    const abort = Object.assign(new Error('aborted'), { name: 'AbortError' });
    vi.stubGlobal('fetch', vi.fn().mockRejectedValue(abort));
    await expect(api.stats()).rejects.toBe(abort);
  });
});
