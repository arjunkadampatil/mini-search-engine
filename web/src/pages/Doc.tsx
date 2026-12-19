import { Link, useParams, useSearchParams } from 'react-router';
import { api, formatNumber, searchHref } from '../lib/api';
import { useApi } from '../lib/useApi';

export default function Doc() {
  const { id } = useParams();
  const [params] = useSearchParams();
  const q = params.get('q');
  const valid = /^\d+$/.test(id ?? '');
  const { data, error, loading } = useApi(valid ? `doc:${id}` : null, (s) => api.doc(Number(id), s));

  if (!valid || error) {
    return (
      <div className="card mx-auto max-w-lg text-center" role="alert">
        <h1 className="text-2xl font-bold">Document not found</h1>
        <p className="muted mt-2">{error && error.message !== 'No document with that id' ? error.message : 'There is no indexed document with that id.'}</p>
        <Link to="/" className="btn btn-primary mt-4">
          New search
        </Link>
      </div>
    );
  }
  if (loading || !data) {
    return <p className="muted" aria-busy="true">Loading document…</p>;
  }

  return (
    <article className="mx-auto max-w-3xl">
      {q && (
        <Link to={searchHref(q)} className="link text-sm">
          ← Back to results for “{q}”
        </Link>
      )}
      <h1 className="mt-3 text-3xl font-bold">{data.title}</h1>
      <p className="mt-1 text-sm">
        <a href={data.url} className="link break-all">
          {data.url}
        </a>
      </p>
      <dl className="mt-4 grid grid-cols-3 gap-3 text-sm">
        {[
          ['Indexed terms', formatNumber(data.length)],
          ['In-links', formatNumber(data.inlinks)],
          ['PageRank', data.pagerank.toExponential(2)],
        ].map(([k, v]) => (
          <div key={k} className="card p-3">
            <dt className="muted text-xs">{k}</dt>
            <dd className="mt-0.5 font-semibold text-slate-900 dark:text-white">{v}</dd>
          </div>
        ))}
      </dl>
      <div className="mt-6 space-y-3 leading-relaxed" data-testid="doc-text">
        {/* The crawler writes each section heading after an empty line. */}
        {data.text.split('\n').map((line, i, lines) =>
          line.trim() === '' ? null : i > 0 && lines[i - 1] === '' ? (
            <h2 key={i} className="pt-3 text-xl font-semibold">
              {line}
            </h2>
          ) : (
            <p key={i}>{line}</p>
          ),
        )}
      </div>
      <p className="muted mt-8 border-t border-slate-200 pt-4 text-sm dark:border-slate-800">
        Text of the Wikipedia article{' '}
        <a href={data.url} className="link">
          “{data.title}”
        </a>{' '}
        as crawled, licensed under{' '}
        <a href="https://creativecommons.org/licenses/by-sa/4.0/" className="link">
          CC BY-SA 4.0
        </a>
        . Tables, references and navigation boxes were removed.
      </p>
    </article>
  );
}
