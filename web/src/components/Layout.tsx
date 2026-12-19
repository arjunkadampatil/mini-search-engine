import { useEffect, useState, type ReactNode } from 'react';
import { Link, NavLink, useLocation } from 'react-router';

const NAV = [
  { to: '/', label: 'Search' },
  { to: '/stats', label: 'Stats' },
  { to: '/about', label: 'How it works' },
];

function ThemeToggle() {
  const [dark, setDark] = useState(() => document.documentElement.classList.contains('dark'));
  useEffect(() => {
    document.documentElement.classList.toggle('dark', dark);
  }, [dark]);
  return (
    <button
      type="button"
      onClick={() => {
        localStorage.setItem('theme', dark ? 'light' : 'dark');
        setDark(!dark);
      }}
      className="btn btn-ghost h-10 w-10 shrink-0 px-0"
      aria-label={dark ? 'Switch to light mode' : 'Switch to dark mode'}
    >
      <svg aria-hidden="true" viewBox="0 0 24 24" className="h-5 w-5" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
        {dark ? (
          <>
            <circle cx="12" cy="12" r="4" />
            <path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4" />
          </>
        ) : (
          <path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z" />
        )}
      </svg>
    </button>
  );
}

export function Logo({ className = '' }: { className?: string }) {
  return (
    <span className={`font-display font-extrabold tracking-tight ${className}`}>
      <span className="text-primary dark:text-indigo-300">Mini</span>
      <span className="text-accent-ink dark:text-cyan-300">Search</span>
    </span>
  );
}

export default function Layout({ children }: { children: ReactNode }) {
  const { pathname } = useLocation();
  useEffect(() => {
    window.scrollTo(0, 0);
  }, [pathname]);
  const home = pathname === '/';
  return (
    <div className="flex min-h-screen flex-col">
      <a href="#main" className="btn btn-primary sr-only focus:not-sr-only focus:absolute focus:left-2 focus:top-2 focus:z-50">
        Skip to content
      </a>
      <header className="border-b border-slate-200 dark:border-slate-800">
        <div className="mx-auto flex max-w-6xl items-center gap-2 px-3 py-2.5 sm:gap-4 sm:px-4">
          {!home && (
            <Link to="/" className="flex shrink-0 items-center gap-2 text-lg" aria-label="Mini Search home">
              <img src="/favicon.svg" alt="" width="28" height="28" />
              <Logo className="hidden sm:inline" />
            </Link>
          )}
          <nav aria-label="Main" className="flex gap-0.5 sm:gap-1">
            {NAV.map((n) => (
              <NavLink
                key={n.to}
                to={n.to}
                end
                className={({ isActive }) =>
                  `whitespace-nowrap rounded-lg px-2 py-2 text-sm font-medium sm:px-3 ${
                    isActive ? 'bg-primary-soft text-primary dark:bg-indigo-500/15 dark:text-indigo-300' : 'text-slate-600 hover:bg-slate-100 dark:text-slate-300 dark:hover:bg-slate-800'
                  }`
                }
              >
                {n.label}
              </NavLink>
            ))}
          </nav>
          <div className="ml-auto">
            <ThemeToggle />
          </div>
        </div>
      </header>
      <main id="main" className="mx-auto w-full max-w-6xl flex-1 px-4 py-6">
        {children}
      </main>
      <footer className="border-t border-slate-200 dark:border-slate-800">
        <div className="mx-auto flex max-w-6xl flex-col gap-2 px-4 py-5 text-sm sm:flex-row sm:items-center sm:justify-between">
          <p className="muted">
            Article text from{' '}
            <a className="link" href="https://en.wikipedia.org/">
              Wikipedia
            </a>
            , licensed{' '}
            <a className="link" href="https://creativecommons.org/licenses/by-sa/4.0/">
              CC BY-SA 4.0
            </a>
            .
          </p>
          <p className="muted">
            Built by Arjun Kadam ·{' '}
            <a className="link" href="https://github.com/arjunkadampatil/mini-search-engine">
              Source on GitHub
            </a>
          </p>
        </div>
      </footer>
    </div>
  );
}
