import { Link, useNavigate, useSearchParams } from 'react-router';
import { ModeSwitch, Pagination, ResultItem } from '../components/Results';
import SearchBox from '../components/SearchBox';
import { api, DEFAULT_MODE, formatNumber, isMode, searchHref } from '../lib/api';
import { useApi } from '../lib/useApi';

const MAX_PAGES = 100;

export default function Search() {
  const [params] = useSearchParams();
  const navigate = useNavigate();
  const q = params.get('q')?.trim() ?? '';
  const modeParam = params.get('mode');
  const mode = isMode(modeParam) ? modeParam : DEFAULT_MODE;
  const page = Math.min(MAX_PAGES, Math.max(1, Number(params.get('page')) || 1));
  const key = q ? JSON.stringify([q, mode, page]) : null;
  const { data, error, loading } = useApi(key, (s) => api.search(q, mode, page, s));
  const pages = data ? Math.min(MAX_PAGES, Math.ceil(data.total / data.size)) : 0;

  return (
    <div className="max-w-3xl">
      <h1 className="sr-only">{q ? `Results for ${q}` : 'Search'}</h1>
      <SearchBox key={q} initial={q} onSearch={(next) => navigate(searchHref(next, mode))} />
      <div className="mt-3">
        <ModeSwitch mode={mode} onChange={(m) => navigate(searchHref(q, m), { replace: true })} />
      </div>

      {!q && <p className="muted mt-8">Type a query to search.</p>}

      <div aria-live="polite" aria-busy={loading}>
        {/* Same rhythm as the real results, and taller than the screen, so nothing moves when they arrive. */}
        {loading && (
          <div className="animate-pulse" aria-label="Loading results">
            <div className="mt-4 h-5 w-52 rounded bg-slate-200 dark:bg-slate-800" />
            <ul className="mt-6 space-y-7">
              {Array.from({ length: 10 }, (_, i) => (
                <li key={i} className="space-y-2">
                  <div className="h-4 w-48 rounded bg-slate-200 dark:bg-slate-800" />
                  <div className="h-6 w-72 max-w-full rounded bg-slate-200 dark:bg-slate-800" />
                  <div className="h-11 w-full rounded bg-slate-200 dark:bg-slate-800" />
                  <div className="h-4 w-32 rounded bg-slate-200 dark:bg-slate-800" />
                </li>
              ))}
            </ul>
          </div>
        )}

        {error && (
          <div role="alert" className="card mt-6 border-red-200 bg-red-50 text-red-800 dark:border-red-900 dark:bg-red-950/40 dark:text-red-200">
            {error.message}
          </div>
        )}

        {data && (
          <>
            <p className="muted mt-4 text-sm" data-testid="result-stats">
              {data.total === 0 ? 'No results' : `${data.page > 1 ? `Page ${data.page} of about` : 'About'} ${formatNumber(data.total)} result${data.total === 1 ? '' : 's'}`}{' '}
              ({data.took_ms.toFixed(1)} ms)
            </p>
            {data.did_you_mean && (
              <p className="mt-3 text-base" data-testid="did-you-mean">
                <span className="text-red-700 dark:text-red-300">Did you mean: </span>
                <Link to={searchHref(data.did_you_mean, mode)} className="link font-semibold italic">
                  {data.did_you_mean}
                </Link>
              </p>
            )}
            {data.total === 0 ? (
              <div className="mt-6 text-sm">
                <p>
                  Your search <b>{q}</b> did not match any article.
                </p>
                <ul className="muted mt-3 list-disc space-y-1 pl-5">
                  <li>Check the spelling, or use fewer or more general words.</li>
                  <li>Phrases in quotes must appear exactly; remove the quotes to match the words anywhere.</li>
                  <li>The index covers Wikipedia computer-science articles only.</li>
                </ul>
              </div>
            ) : (
              <ol className="mt-6 space-y-7">
                {data.hits.map((h) => (
                  <ResultItem key={h.id} hit={h} query={q} />
                ))}
              </ol>
            )}
            <Pagination query={q} mode={mode} page={data.page} pages={pages} />
          </>
        )}
      </div>
    </div>
  );
}
