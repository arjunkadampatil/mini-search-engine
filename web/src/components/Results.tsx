import { Link } from 'react-router';
import { displayUrl, MODES, searchHref, type Hit, type Mode } from '../lib/api';

export function ModeSwitch({ mode, onChange }: { mode: Mode; onChange: (m: Mode) => void }) {
  return (
    <fieldset className="flex flex-wrap items-center gap-2">
      <legend className="sr-only">Ranking</legend>
      <span aria-hidden="true" className="muted text-sm">
        Ranking
      </span>
      <div className="inline-flex rounded-full border border-slate-300 bg-white p-0.5 dark:border-slate-700 dark:bg-slate-900">
        {MODES.map((m) => (
          <label
            key={m.value}
            className={`cursor-pointer rounded-full px-3 py-1.5 text-sm font-medium has-[:focus-visible]:outline-2 has-[:focus-visible]:outline-offset-2 has-[:focus-visible]:outline-primary ${
              mode === m.value ? 'bg-primary text-white' : 'text-slate-700 hover:bg-slate-100 dark:text-slate-200 dark:hover:bg-slate-800'
            }`}
          >
            <input type="radio" name="mode" value={m.value} checked={mode === m.value} onChange={() => onChange(m.value)} className="sr-only" />
            {m.label}
          </label>
        ))}
      </div>
    </fieldset>
  );
}

export function ResultItem({ hit, query }: { hit: Hit; query: string }) {
  return (
    <li className="min-w-0" data-testid="result">
      <a href={hit.url} className="group block">
        <span className="muted block truncate text-xs">{displayUrl(hit.url)}</span>
        <h2 className="mt-0.5 font-sans text-lg font-medium leading-snug text-primary group-hover:underline dark:text-indigo-300">{hit.title}</h2>
      </a>
      <p className="mt-1 text-sm leading-relaxed text-slate-700 dark:text-slate-300" data-testid="snippet">
        {hit.snippet.map((s, i) => (s.hit ? <mark key={i}>{s.text}</mark> : <span key={i}>{s.text}</span>))}
      </p>
      <p className="mt-1 text-xs">
        <Link to={`/doc/${hit.id}?q=${encodeURIComponent(query)}`} className="link">
          Indexed text
        </Link>
        <span className="muted"> · score {hit.score.toFixed(3)}</span>
      </p>
    </li>
  );
}

export function Pagination({ query, mode, page, pages }: { query: string; mode: Mode; page: number; pages: number }) {
  if (pages <= 1) return null;
  const first = Math.max(1, Math.min(page - 4, pages - 9));
  const numbers = Array.from({ length: Math.min(10, pages) }, (_, i) => first + i);
  const cls = 'grid h-10 min-w-10 place-items-center rounded-card px-2 text-sm font-medium';
  return (
    <nav aria-label="Pages" className="mt-8 flex flex-wrap items-center justify-center gap-1">
      {page > 1 && (
        <Link to={searchHref(query, mode, page - 1)} className={`${cls} link`} rel="prev">
          Previous
        </Link>
      )}
      {numbers.map((n) =>
        n === page ? (
          <span key={n} aria-current="page" className={`${cls} bg-primary text-white`}>
            {n}
          </span>
        ) : (
          <Link key={n} to={searchHref(query, mode, n)} className={`${cls} text-slate-700 hover:bg-slate-100 dark:text-slate-200 dark:hover:bg-slate-800`} aria-label={`Page ${n}`}>
            {n}
          </Link>
        ),
      )}
      {page < pages && (
        <Link to={searchHref(query, mode, page + 1)} className={`${cls} link`} rel="next">
          Next
        </Link>
      )}
    </nav>
  );
}
