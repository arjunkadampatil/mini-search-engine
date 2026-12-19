export interface MethodScores {
  mode: string;
  label: string;
  p10: number;
  mrr: number;
  ndcg10: number;
}

const METRICS = [
  { key: 'p10', label: 'Precision@10' },
  { key: 'mrr', label: 'MRR' },
  { key: 'ndcg10', label: 'nDCG@10' },
] as const;

// Validated with the dataviz palette checker (all pairs, light on white and dark on slate-900).
const SERIES = ['fill-[#0891b2]', 'fill-[#4f46e5] dark:fill-[#6366f1]', 'fill-[#ea580c]'];
const SWATCH = ['bg-[#0891b2]', 'bg-[#4f46e5] dark:bg-[#6366f1]', 'bg-[#ea580c]'];

const W = 640;
const H = 280;
const PAD = { top: 24, right: 8, bottom: 32, left: 36 };
const BAR = 36;
const GAP = 4;

export default function EvalChart({ methods }: { methods: MethodScores[] }) {
  const plotW = W - PAD.left - PAD.right;
  const plotH = H - PAD.top - PAD.bottom;
  const groupW = plotW / METRICS.length;
  const y = (v: number) => PAD.top + plotH * (1 - v);
  const ticks = [0, 0.25, 0.5, 0.75, 1];
  return (
    <figure className="card">
      <figcaption className="font-display font-semibold text-slate-900 dark:text-white">Retrieval quality by ranking method</figcaption>
      <ul className="mt-2 flex flex-wrap gap-x-4 gap-y-1 text-sm" aria-label="Legend">
        {methods.map((m, i) => (
          <li key={m.mode} className="flex items-center gap-1.5">
            <span aria-hidden="true" className={`h-3 w-3 rounded-sm ${SWATCH[i]}`} />
            {m.label}
          </li>
        ))}
      </ul>
      <svg viewBox={`0 0 ${W} ${H}`} className="mt-2 w-full" role="img" aria-label="Grouped bar chart; the same numbers are in the table below.">
        {ticks.map((t) => (
          <g key={t}>
            <line x1={PAD.left} x2={W - PAD.right} y1={y(t)} y2={y(t)} className={t === 0 ? 'stroke-slate-400 dark:stroke-slate-600' : 'stroke-slate-200 dark:stroke-slate-800'} />
            <text x={PAD.left - 6} y={y(t)} dy="0.32em" textAnchor="end" className="fill-slate-500 text-[11px] dark:fill-slate-400">
              {t.toFixed(2)}
            </text>
          </g>
        ))}
        {METRICS.map((metric, g) => {
          const width = methods.length * BAR + (methods.length - 1) * GAP;
          const x0 = PAD.left + g * groupW + (groupW - width) / 2;
          return (
            <g key={metric.key}>
              {methods.map((m, i) => {
                const v = m[metric.key];
                const x = x0 + i * (BAR + GAP);
                const h = Math.max(0, y(0) - y(v));
                const top = Math.min(y(v), y(0) - 4);
                return (
                  <g key={m.mode} className="group">
                    <title>{`${m.label}, ${metric.label}: ${v.toFixed(3)}`}</title>
                    <rect x={x - GAP / 2} y={PAD.top} width={BAR + GAP} height={plotH} className="fill-transparent group-hover:fill-slate-500/10" />
                    <path d={`M${x},${y(0)} V${top + 4} q0,-4 4,-4 h${BAR - 8} q4,0 4,4 V${y(0)} Z`} className={SERIES[i]} style={{ display: h > 0 ? undefined : 'none' }} />
                    <text x={x + BAR / 2} y={y(v) - 6} textAnchor="middle" className="fill-slate-700 text-[11px] font-medium tabular-nums dark:fill-slate-200">
                      {v.toFixed(2)}
                    </text>
                  </g>
                );
              })}
              <text x={PAD.left + g * groupW + groupW / 2} y={H - 10} textAnchor="middle" className="fill-slate-600 text-[12px] font-medium dark:fill-slate-300">
                {metric.label}
              </text>
            </g>
          );
        })}
      </svg>
    </figure>
  );
}
