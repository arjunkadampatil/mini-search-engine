import { useEffect, useId, useRef, useState, type FormEvent, type KeyboardEvent } from 'react';
import { api } from '../lib/api';

interface Props {
  initial?: string;
  onSearch: (q: string) => void;
  large?: boolean;
  autoFocus?: boolean;
}

export default function SearchBox({ initial = '', onSearch, large = false, autoFocus = false }: Props) {
  const [value, setValue] = useState(initial);
  const [typed, setTyped] = useState('');
  const [suggestions, setSuggestions] = useState<string[]>([]);
  const [open, setOpen] = useState(false);
  const [active, setActive] = useState(-1);
  const listId = useId();
  const input = useRef<HTMLInputElement>(null);

  useEffect(() => {
    if (!typed.trim()) return;
    const ac = new AbortController();
    const timer = setTimeout(() => {
      api.suggest(typed, ac.signal).then(
        (s) => {
          setSuggestions(s.filter((x) => x !== typed.trim().toLowerCase()));
          setActive(-1);
        },
        () => undefined,
      );
    }, 120);
    return () => {
      clearTimeout(timer);
      ac.abort();
    };
  }, [typed]);

  const shown = open && suggestions.length > 0 && typed.trim() !== '';

  function submit(q: string) {
    setOpen(false);
    setSuggestions([]);
    if (q.trim()) onSearch(q.trim());
  }

  function onKeyDown(e: KeyboardEvent<HTMLInputElement>) {
    if (!shown) {
      if (e.key === 'ArrowDown' && suggestions.length) setOpen(true);
      return;
    }
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
      e.preventDefault();
      const n = suggestions.length;
      const next = e.key === 'ArrowDown' ? (active + 1) % n : (active - 1 + n) % n;
      setActive(next);
      setValue(suggestions[next]);
    } else if (e.key === 'Escape') {
      setOpen(false);
      setValue(typed);
    }
  }

  function onSubmit(e: FormEvent) {
    e.preventDefault();
    submit(value);
  }

  return (
    <form role="search" onSubmit={onSubmit} className="relative w-full">
      <label htmlFor={`${listId}-input`} className="sr-only">
        Search
      </label>
      <div
        className={`flex items-center gap-2 border border-slate-300 bg-white shadow-sm focus-within:border-primary focus-within:ring-2 focus-within:ring-primary/30 dark:border-slate-700 dark:bg-slate-900 dark:focus-within:border-indigo-400 ${
          shown ? 'rounded-t-[22px] border-b-transparent' : 'rounded-full'
        } ${large ? 'px-5 py-3' : 'px-4 py-2'}`}
      >
        <svg aria-hidden="true" viewBox="0 0 24 24" className="h-5 w-5 shrink-0 text-slate-500" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round">
          <circle cx="11" cy="11" r="7" />
          <path d="m20 20-3.5-3.5" />
        </svg>
        <input
          id={`${listId}-input`}
          ref={input}
          type="search"
          role="combobox"
          aria-expanded={shown}
          aria-controls={listId}
          aria-autocomplete="list"
          aria-activedescendant={shown && active >= 0 ? `${listId}-${active}` : undefined}
          autoComplete="off"
          spellCheck={false}
          autoFocus={autoFocus}
          enterKeyHint="search"
          maxLength={200}
          placeholder="Search algorithms, data structures, languages…"
          value={value}
          onChange={(e) => {
            setValue(e.target.value);
            setTyped(e.target.value);
            setOpen(true);
          }}
          onKeyDown={onKeyDown}
          onFocus={() => setOpen(true)}
          onBlur={() => setOpen(false)}
          className={`min-w-0 flex-1 bg-transparent text-slate-900 outline-none placeholder:text-slate-500 focus-visible:outline-none dark:text-white dark:placeholder:text-slate-400 ${large ? 'text-lg' : 'text-base'}`}
        />
        {value && (
          <button
            type="button"
            aria-label="Clear search"
            onClick={() => {
              setValue('');
              setTyped('');
              setSuggestions([]);
              input.current?.focus();
            }}
            className="grid h-8 w-8 shrink-0 place-items-center rounded-full text-slate-500 hover:bg-slate-100 dark:hover:bg-slate-800"
          >
            <svg aria-hidden="true" viewBox="0 0 24 24" className="h-4 w-4" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round">
              <path d="M6 6l12 12M18 6 6 18" />
            </svg>
          </button>
        )}
        <button type="submit" className="btn btn-primary min-h-9 rounded-full px-4 py-1.5">
          Search
        </button>
      </div>
      <ul
        id={listId}
        role="listbox"
        aria-label="Suggestions"
        hidden={!shown}
        className="absolute inset-x-0 top-full z-20 overflow-hidden rounded-b-[22px] border border-t-0 border-slate-300 bg-white pb-2 shadow-lg dark:border-slate-700 dark:bg-slate-900"
      >
        <li role="presentation" className="mx-4 mb-1 border-t border-slate-200 dark:border-slate-700" />
        {suggestions.map((s, i) => (
          <li
            key={s}
            id={`${listId}-${i}`}
            role="option"
            aria-selected={i === active}
            onMouseDown={(e) => {
              e.preventDefault();
              setValue(s);
              submit(s);
            }}
            className={`flex cursor-pointer items-center gap-3 px-5 py-1.5 text-slate-800 dark:text-slate-100 ${i === active ? 'bg-slate-100 dark:bg-slate-800' : 'hover:bg-slate-50 dark:hover:bg-slate-800/60'}`}
          >
            <svg aria-hidden="true" viewBox="0 0 24 24" className="h-4 w-4 shrink-0 text-slate-400" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round">
              <circle cx="11" cy="11" r="7" />
              <path d="m20 20-3.5-3.5" />
            </svg>
            <span>
              {s.toLowerCase().startsWith(typed.toLowerCase()) ? (
                <>
                  {s.slice(0, typed.length)}
                  <b>{s.slice(typed.length)}</b>
                </>
              ) : (
                s
              )}
            </span>
          </li>
        ))}
      </ul>
    </form>
  );
}
