import { useEffect, useState } from 'react';

interface State<T> {
  key: string;
  data?: T;
  error?: Error;
}

// Loads data for `key`, cancelling the previous request when the key changes. `key` must capture every input of `load`.
export function useApi<T>(key: string | null, load: (signal: AbortSignal) => Promise<T>) {
  const [state, setState] = useState<State<T>>({ key: '' });
  useEffect(() => {
    if (key === null) return;
    const ac = new AbortController();
    load(ac.signal).then(
      (data) => setState({ key, data }),
      (error: Error) => {
        if (!ac.signal.aborted) setState({ key, error });
      },
    );
    return () => ac.abort();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [key]);
  const current = state.key === key;
  return { data: current ? state.data : undefined, error: current ? state.error : undefined, loading: key !== null && !current };
}
