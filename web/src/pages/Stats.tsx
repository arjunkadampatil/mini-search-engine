import { api, formatBytes, formatNumber } from '../lib/api';
import { useApi } from '../lib/useApi';

export default function Stats() {
  const { data, error } = useApi('stats', (s) => api.stats(s));
  if (error) {
    return (
      <div role="alert" className="card border-red-200 bg-red-50 text-red-800 dark:border-red-900 dark:bg-red-950/40 dark:text-red-200">
        {error.message}
      </div>
    );
  }
  const tiles: [string, string, string?][] = data
    ? [
        ['Documents', formatNumber(data.documents), `from ${formatNumber(data.pages_crawled)} crawled pages`],
        ['Near-duplicates removed', formatNumber(data.duplicates_removed), 'SimHash, Hamming distance ≤ 3'],
        ['Distinct terms', formatNumber(data.terms), `${formatNumber(data.positions)} positions`],
        ['Index size', formatBytes(data.index_bytes), 'one SQLite file, text included'],
        ['Average latency', data.avg_latency_ms === null ? '—' : `${data.avg_latency_ms.toFixed(1)} ms`, data.p95_latency_ms === null ? 'no queries yet' : `p95 ${data.p95_latency_ms.toFixed(1)} ms over ${formatNumber(data.queries_served)} queries`],
        ['Links in the graph', formatNumber(data.links), 'used for PageRank'],
        ['Average document length', `${formatNumber(Math.round(data.avg_doc_length))} terms`],
        ['Vocabulary for spelling', `${formatNumber(data.words)} words`, 'seen in at least 2 articles'],
      ]
    : [];
  return (
    <div>
      <h1 className="text-3xl font-bold">Index statistics</h1>
      <p className="muted mt-1">{data ? `Built ${new Date(data.built_at).toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' })} in ${data.build_seconds} s.` : 'Loading…'}</p>
      <dl className="mt-6 grid grid-cols-1 gap-4 min-[480px]:grid-cols-2 lg:grid-cols-4" aria-busy={!data}>
        {tiles.map(([label, value, note]) => (
          <div key={label} className="card" data-testid="stat">
            <dt className="muted text-sm">{label}</dt>
            <dd className="mt-1 font-display text-2xl font-bold text-slate-900 dark:text-white">{value}</dd>
            {note && <dd className="muted mt-1 text-xs">{note}</dd>}
          </div>
        ))}
      </dl>
      {data && data.duplicate_examples.length > 0 && (
        <section className="mt-10" aria-labelledby="dupes">
          <h2 id="dupes" className="text-xl font-semibold">
            Near-duplicates that were dropped
          </h2>
          <div className="mt-3 overflow-x-auto rounded-card border border-slate-200 dark:border-slate-800">
            <table className="w-full text-left text-sm">
              <thead className="bg-slate-100 dark:bg-slate-900">
                <tr>
                  <th scope="col" className="px-3 py-2 font-semibold">Dropped page</th>
                  <th scope="col" className="px-3 py-2 font-semibold">Kept page</th>
                  <th scope="col" className="px-3 py-2 text-right font-semibold">Bits apart</th>
                </tr>
              </thead>
              <tbody>
                {data.duplicate_examples.map((d) => (
                  <tr key={d.url} className="border-t border-slate-200 dark:border-slate-800">
                    <td className="px-3 py-2">
                      <a href={d.url} className="link">
                        {d.title}
                      </a>
                    </td>
                    <td className="px-3 py-2">{d.duplicate_of}</td>
                    <td className="px-3 py-2 text-right tabular-nums">{d.distance}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>
      )}
    </div>
  );
}
