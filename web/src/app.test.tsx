import { act, render, screen, waitFor, within } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter, useLocation } from 'react-router';
import { afterEach, describe, expect, it, vi } from 'vitest';
import App from './App';
import EvalChart from './components/EvalChart';
import { DOC, mockFetch, RESULTS, STATS } from './test/fixtures';

function Where() {
  const { pathname, search } = useLocation();
  return <output data-testid="location">{pathname + search}</output>;
}

function renderAt(path: string) {
  return render(
    <MemoryRouter initialEntries={[path]}>
      <App />
      <Where />
    </MemoryRouter>,
  );
}

const location = () => screen.getByTestId('location').textContent;

afterEach(() => {
  vi.unstubAllGlobals();
  vi.useRealTimers();
});

describe('home', () => {
  it('searches with the chosen ranking', async () => {
    mockFetch({ '/api/stats': () => STATS, '/api/suggest': () => ({ suggestions: [] }), '/api/search': () => RESULTS });
    renderAt('/');
    expect(await screen.findByText(/Search 4,987 Wikipedia/)).toBeInTheDocument();
    await userEvent.click(screen.getByRole('radio', { name: 'TF-IDF' }));
    await userEvent.type(screen.getByRole('combobox', { name: 'Search' }), 'heap sort{Enter}');
    expect(location()).toBe('/search?q=heap+sort&mode=tfidf');
    expect(document.title).toBe('heap sort · Mini Search');
  });

  it('links the example queries', () => {
    mockFetch({ '/api/stats': () => STATS });
    renderAt('/');
    expect(screen.getByRole('link', { name: /"dynamic programming"/ })).toHaveAttribute('href', '/search?q=%22dynamic+programming%22');
  });
});

describe('search box', () => {
  it('suggests completions and moves through them with the keyboard', async () => {
    const calls = mockFetch({ '/api/stats': () => STATS, '/api/suggest': () => ({ suggestions: ['binary search', 'binary heap'] }) });
    renderAt('/');
    const box = screen.getByRole('combobox', { name: 'Search' });
    await userEvent.type(box, 'binary se');
    const options = await screen.findAllByRole('option');
    expect(options.map((o) => o.textContent)).toEqual(['binary search', 'binary heap']);
    expect(calls.at(-1)?.searchParams.get('q')).toBe('binary se');
    expect(within(options[0]).getByText('arch').tagName).toBe('B');

    await userEvent.keyboard('{ArrowDown}{ArrowDown}');
    expect(box).toHaveValue('binary heap');
    expect(box).toHaveAttribute('aria-activedescendant', options[1].id);
    await userEvent.keyboard('{ArrowUp}');
    expect(box).toHaveValue('binary search');
    await userEvent.keyboard('{Escape}');
    expect(box).toHaveValue('binary se');
    expect(box).toHaveAttribute('aria-expanded', 'false');

    await userEvent.keyboard('{ArrowDown}');
    expect(box).toHaveAttribute('aria-expanded', 'true');
    await userEvent.pointer({ target: screen.getAllByRole('option')[1], keys: '[MouseLeft]' });
    expect(location()).toBe('/search?q=binary+heap');
  });

  it('clears the input', async () => {
    mockFetch({ '/api/stats': () => STATS, '/api/suggest': () => ({ suggestions: [] }) });
    renderAt('/');
    const box = screen.getByRole('combobox', { name: 'Search' });
    await userEvent.type(box, 'abc');
    await userEvent.click(screen.getByRole('button', { name: 'Clear search' }));
    expect(box).toHaveValue('');
    expect(box).toHaveFocus();
    await userEvent.keyboard('{Enter}');
    expect(location()).toBe('/');
  });
});

describe('results', () => {
  it('shows hits with highlighted snippets, latency and pages', async () => {
    const calls = mockFetch({ '/api/search': () => RESULTS });
    renderAt('/search?q=binary+search+tree');
    expect(await screen.findByText('Binary search tree')).toBeInTheDocument();
    expect(screen.getByTestId('result-stats')).toHaveTextContent('About 23 results (4.2 ms)');
    const marks = screen.getAllByTestId('snippet')[0].querySelectorAll('mark');
    expect([...marks].map((m) => m.textContent)).toEqual(['binary', 'search', 'tree']);
    expect(screen.getByRole('link', { name: /Binary search tree/ })).toHaveAttribute('href', RESULTS.hits[0].url);
    expect(screen.getAllByRole('link', { name: 'Indexed text' })[0]).toHaveAttribute('href', '/doc/7?q=binary%20search%20tree');
    expect(screen.getByRole('link', { name: 'Page 3' })).toHaveAttribute('href', '/search?q=binary+search+tree&page=3');
    expect(screen.getByText('1')).toHaveAttribute('aria-current', 'page');
    expect(calls[0].searchParams.get('mode')).toBe('bm25');

    await userEvent.click(screen.getByRole('radio', { name: 'BM25 + PageRank' }));
    expect(location()).toBe('/search?q=binary+search+tree&mode=bm25_pagerank');
    await waitFor(() => expect(calls.at(-1)?.searchParams.get('mode')).toBe('bm25_pagerank'));
  });

  it('offers a spelling correction and handles no results', async () => {
    mockFetch({ '/api/search': () => ({ ...RESULTS, total: 0, hits: [], did_you_mean: 'dijkstra algorithm', page: 2 }) });
    renderAt('/search?q=dijkstra+algoritm&mode=tfidf&page=2');
    expect(await screen.findByRole('link', { name: 'dijkstra algorithm' })).toHaveAttribute('href', '/search?q=dijkstra+algorithm&mode=tfidf');
    expect(screen.getByText(/did not match any article/)).toBeInTheDocument();
  });

  it('shows page numbers beyond the first and API errors', async () => {
    mockFetch({ '/api/search': () => ({ ...RESULTS, page: 5, total: 1 }) });
    const { unmount } = renderAt('/search?q=x&page=5');
    expect(await screen.findByTestId('result-stats')).toHaveTextContent('Page 5 of about 1 result');
    unmount();
    mockFetch({ '/api/search': () => new Response(JSON.stringify({ detail: 'boom' }), { status: 500 }) });
    renderAt('/search?q=x');
    expect(await screen.findByRole('alert')).toHaveTextContent('boom');
  });

  it('asks for a query when there is none', () => {
    renderAt('/search');
    expect(screen.getByText('Type a query to search.')).toBeInTheDocument();
  });
});

describe('other pages', () => {
  it('shows a document with headings and attribution', async () => {
    mockFetch({ '/api/doc/*': () => DOC });
    renderAt('/doc/7?q=bst');
    expect(await screen.findByRole('heading', { level: 1, name: 'Binary search tree' })).toBeInTheDocument();
    expect(screen.getByRole('heading', { level: 2, name: 'Operations' })).toBeInTheDocument();
    expect(screen.getByRole('link', { name: /Back to results/ })).toHaveAttribute('href', '/search?q=bst');
    expect(screen.getByText('31')).toBeInTheDocument();
    expect(screen.getAllByRole('link', { name: 'CC BY-SA 4.0' })).toHaveLength(2);
  });

  it('handles bad and missing documents', async () => {
    renderAt('/doc/abc');
    expect(screen.getByRole('heading', { name: 'Document not found' })).toBeInTheDocument();
    mockFetch({ '/api/doc/*': () => new Response(JSON.stringify({ detail: 'No document with that id' }), { status: 404 }) });
    renderAt('/doc/999');
    expect(await screen.findByText('There is no indexed document with that id.')).toBeInTheDocument();
  });

  it('shows index statistics', async () => {
    mockFetch({ '/api/stats': () => STATS });
    renderAt('/stats');
    expect(await screen.findByText('4,987')).toBeInTheDocument();
    expect(screen.getByText('50.0 MB')).toBeInTheDocument();
    expect(screen.getByText('21.5 ms')).toBeInTheDocument();
    expect(screen.getByText('p95 60.3 ms over 12 queries')).toBeInTheDocument();
    expect(screen.getByRole('cell', { name: 'Sorting' })).toBeInTheDocument();
    expect(document.title).toBe('Index statistics · Mini Search');
  });

  it('reports a stats error', async () => {
    mockFetch({ '/api/stats': () => new Response('{}', { status: 503 }) });
    renderAt('/stats');
    expect(await screen.findByRole('alert')).toHaveTextContent('503');
  });

  it('explains how it works and has a 404 page', () => {
    renderAt('/about');
    expect(screen.getByRole('heading', { name: 'Query syntax' })).toBeInTheDocument();
    expect(screen.getByRole('link', { name: '"dynamic programming"' })).toBeInTheDocument();
    renderAt('/nowhere');
    expect(screen.getByRole('heading', { name: 'Page not found' })).toBeInTheDocument();
  });

  it('toggles dark mode and remembers it', async () => {
    renderAt('/about');
    await userEvent.click(screen.getByRole('button', { name: 'Switch to dark mode' }));
    expect(document.documentElement).toHaveClass('dark');
    expect(localStorage.getItem('theme')).toBe('dark');
    await userEvent.click(screen.getByRole('button', { name: 'Switch to light mode' }));
    expect(document.documentElement).not.toHaveClass('dark');
  });
});

describe('evaluation chart', () => {
  it('labels every bar and gives each a tooltip', () => {
    const methods = [
      { mode: 'tfidf', label: 'TF-IDF', p10: 0.5, mrr: 0.7, ndcg10: 0.6 },
      { mode: 'bm25', label: 'BM25', p10: 0.6, mrr: 0.8, ndcg10: 0 },
    ];
    const { container } = render(<EvalChart methods={methods} />);
    expect(screen.getByRole('list', { name: 'Legend' })).toHaveTextContent('TF-IDFBM25');
    const titles = [...container.querySelectorAll('title')].map((t) => t.textContent);
    expect(titles).toContain('BM25, MRR: 0.800');
    expect(titles).toHaveLength(6);
    expect(screen.getByText('0.80')).toBeInTheDocument();
  });
});

it('debounces suggestions', async () => {
  vi.useFakeTimers({ shouldAdvanceTime: true });
  const calls = mockFetch({ '/api/stats': () => STATS, '/api/suggest': () => ({ suggestions: [] }) });
  renderAt('/');
  const user = userEvent.setup({ advanceTimers: vi.advanceTimersByTime });
  await user.type(screen.getByRole('combobox', { name: 'Search' }), 'abc');
  await act(() => vi.advanceTimersByTimeAsync(200));
  expect(calls.filter((c) => c.pathname === '/api/suggest').map((c) => c.searchParams.get('q'))).toEqual(['abc']);
});
