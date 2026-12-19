import { useState } from 'react';
import { Link, useNavigate } from 'react-router';
import { Logo } from '../components/Layout';
import { ModeSwitch } from '../components/Results';
import SearchBox from '../components/SearchBox';
import { api, DEFAULT_MODE, formatNumber, searchHref, type Mode } from '../lib/api';
import { useApi } from '../lib/useApi';

const EXAMPLES = [
  { q: 'binary search tree', note: 'ranked words' },
  { q: '"dynamic programming"', note: 'exact phrase' },
  { q: 'sorting AND (stable OR parallel)', note: 'boolean' },
  { q: 'python -snake', note: 'exclude a word' },
  { q: 'dijkstra algoritm', note: 'spelling fix' },
];

export default function Home() {
  const navigate = useNavigate();
  const [mode, setMode] = useState<Mode>(DEFAULT_MODE);
  // Also wakes the API up on a cold start while the visitor is still typing.
  const { data: stats } = useApi('stats', (s) => api.stats(s));
  return (
    <div className="mx-auto flex max-w-2xl flex-col items-center pt-[8vh] text-center">
      <h1 className="flex items-center gap-3 text-5xl sm:text-6xl">
        <img src="/favicon.svg" alt="" width="56" height="56" className="h-12 w-12 sm:h-14 sm:w-14" />
        <Logo />
      </h1>
      <p className="muted mt-3">
        Search {stats ? formatNumber(stats.documents) : 'thousands of'} Wikipedia computer-science articles with an index built from scratch.
      </p>
      <div className="mt-8 w-full">
        <SearchBox large autoFocus onSearch={(q) => navigate(searchHref(q, mode))} />
      </div>
      <div className="mt-4">
        <ModeSwitch mode={mode} onChange={setMode} />
      </div>
      <section aria-labelledby="examples" className="mt-10 w-full">
        <h2 id="examples" className="muted font-sans text-sm font-medium">
          Try one
        </h2>
        <ul className="mt-3 flex flex-wrap justify-center gap-2">
          {EXAMPLES.map((e) => (
            <li key={e.q}>
              <Link
                to={searchHref(e.q, mode)}
                className="inline-flex items-center gap-2 rounded-full border border-slate-300 bg-white px-3 py-1.5 text-sm text-slate-800 hover:border-primary hover:text-primary dark:border-slate-700 dark:bg-slate-900 dark:text-slate-100 dark:hover:border-indigo-400 dark:hover:text-indigo-300"
              >
                <code className="font-mono text-[13px]">{e.q}</code>
                <span className="muted text-xs">{e.note}</span>
              </Link>
            </li>
          ))}
        </ul>
      </section>
    </div>
  );
}
