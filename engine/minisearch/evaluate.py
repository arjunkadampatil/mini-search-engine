"""Offline evaluation: Precision@10, MRR and nDCG@10 for each ranking method over hand-labelled queries.

    python -m minisearch.evaluate --index data/index.sqlite                 # score, update README, web data, chart
    python -m minisearch.evaluate --index data/index.sqlite --pool out.json # top 20 of every method, for labelling
    python -m minisearch.evaluate --index data/index.sqlite --review eval/labels_review.md  # file for a person to check
    python -m minisearch.evaluate --apply eval/labels_review.md            # copy the checked labels back

Labels live in eval/queries.json as {"query": ..., "relevant": {"Article title": grade}}, grade 2 = highly relevant,
1 = relevant; anything unlabelled counts as 0.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import time
from pathlib import Path

from .query import parse
from .search import MODES, PAGERANK_WEIGHT, Index

LABELS = {"tfidf": "TF-IDF", "bm25": "BM25", "bm25_pagerank": "BM25 + PageRank"}
COLORS = {"tfidf": "#0891b2", "bm25": "#4f46e5", "bm25_pagerank": "#ea580c"}  # validated categorical palette
K = 10


def precision_at(ranked: list[str], grades: dict[str, int], k: int = K) -> float:
    return sum(1 for t in ranked[:k] if grades.get(t, 0) > 0) / k


def reciprocal_rank(ranked: list[str], grades: dict[str, int]) -> float:
    return next((1 / i for i, t in enumerate(ranked, 1) if grades.get(t, 0) > 0), 0.0)


def ndcg_at(ranked: list[str], grades: dict[str, int], k: int = K) -> float:
    dcg = sum((2 ** grades.get(t, 0) - 1) / math.log2(i + 1) for i, t in enumerate(ranked[:k], 1))
    ideal = sorted(grades.values(), reverse=True)[:k]
    idcg = sum((2**g - 1) / math.log2(i + 1) for i, g in enumerate(ideal, 1))
    return dcg / idcg if idcg else 0.0


def ranked_titles(index: Index, query: str, mode: str, n: int = K) -> list[str]:
    return [index.titles[doc] for doc, _ in index.rank(parse(query), mode)[:n]]


def evaluate(index: Index, queries: list[dict]) -> dict:
    per_query = []
    for q in queries:
        row = {"query": q["query"]}
        for mode in MODES:
            ranked = ranked_titles(index, q["query"], mode)
            row[mode] = {
                "p10": precision_at(ranked, q["relevant"]),
                "rr": reciprocal_rank(ranked, q["relevant"]),
                "ndcg10": ndcg_at(ranked, q["relevant"]),
            }
        per_query.append(row)
    n = len(queries)
    methods = [
        {
            "mode": mode,
            "label": LABELS[mode],
            "p10": round(sum(r[mode]["p10"] for r in per_query) / n, 4),
            "mrr": round(sum(r[mode]["rr"] for r in per_query) / n, 4),
            "ndcg10": round(sum(r[mode]["ndcg10"] for r in per_query) / n, 4),
        }
        for mode in MODES
    ]
    return {
        "date": time.strftime("%Y-%m-%d"),
        "queries": n,
        "documents": index.n,
        "k": K,
        "pr_weight": PAGERANK_WEIGHT,
        "methods": methods,
        "per_query": per_query,
    }


def pool(index: Index, queries: list[dict], depth: int = 20) -> list[dict]:
    """The union of every method's top `depth` for each query, with labels so far, for judging by hand."""
    out = []
    for q in queries:
        titles = dict.fromkeys(t for mode in MODES for t in ranked_titles(index, q["query"], mode, depth))
        out.append({"query": q["query"], "candidates": {t: q.get("relevant", {}).get(t) for t in titles}})
    return out


REVIEW_ROW = re.compile(r"^\| *([012]) *\| *\[(.+?)\]\(")


def review(index: Index, queries: list[dict], depth: int = K) -> str:
    """A Markdown file listing each query's pooled top `depth` with the proposed label, for checking by a person."""
    lines = [
        "# Relevance labels: review",
        "",
        "Each table is the union of the top 10 results of TF-IDF, BM25 and BM25 + PageRank for one query.",
        "Change the number in the **Label** column where you disagree: 2 = the article is about the topic,",
        "1 = it covers the topic substantially, 0 = not relevant. **Ranks** shows the position under TF-IDF / BM25 /",
        "BM25 + PageRank (– = not in that top 10). Labels are read back with `python -m minisearch.evaluate --apply`.",
    ]
    for n, q in enumerate(queries, 1):
        ranks = {mode: ranked_titles(index, q["query"], mode, depth) for mode in MODES}
        parsed = parse(q["query"])
        lines += ["", f"## {n}. {q['query']}", "", "| Label | Article | Snippet | Ranks |", "|---|---|---|---|"]
        for title in dict.fromkeys(t for mode in MODES for t in ranks[mode]):
            doc = index.titles.index(title)
            snippet = "".join(s["text"] for s in index.snippet(doc, parsed, width=140)).replace("|", "/")
            where = " / ".join(str(ranks[m].index(title) + 1) if title in ranks[m] else "–" for m in MODES)
            label = q.get("relevant", {}).get(title, 0)
            lines.append(f"| {label} | [{title}]({index.urls[doc]}) | {snippet} | {where} |")
    return "\n".join(lines) + "\n"


def apply_review(text: str, queries: list[dict]) -> None:
    """Copies the labels from an edited review file back into the queries (grade 0 is stored as absent)."""
    sections = re.split(r"^## \d+\. ", text, flags=re.M)[1:]
    if len(sections) != len(queries):
        raise ValueError(f"review has {len(sections)} queries, expected {len(queries)}")
    for q, section in zip(queries, sections, strict=True):
        if section.splitlines()[0].strip() != q["query"]:
            raise ValueError(f"review section {section.splitlines()[0]!r} does not match {q['query']!r}")
        labels = {m.group(2): int(m.group(1)) for line in section.splitlines() if (m := REVIEW_ROW.match(line))}
        q["relevant"] = {t: g for t, g in labels.items() if g > 0}


def markdown(result: dict) -> str:
    rows = "\n".join(
        f"| {m['label']} | {m['p10']:.3f} | {m['mrr']:.3f} | {m['ndcg10']:.3f} |" for m in result["methods"]
    )
    best = max(result["methods"], key=lambda m: m["ndcg10"])
    return (
        f"| Ranking | Precision@10 | MRR | nDCG@10 |\n|---|---|---|---|\n{rows}\n\n"
        f"{result['queries']} queries over {result['documents']:,} documents, evaluated on {result['date']}. "
        f"Best nDCG@10: {best['label']}. PageRank weight w = {result['pr_weight']}."
    )


def svg_chart(result: dict) -> str:
    """A static light-mode grouped bar chart for the README, with direct value labels and a legend."""
    w, h, left, top, bottom = 720, 330, 44, 56, 36
    plot_w, plot_h = w - left - 12, h - top - bottom
    metrics = [("p10", "Precision@10"), ("mrr", "MRR"), ("ndcg10", "nDCG@10")]
    methods = result["methods"]
    bar, gap = 44, 4
    group_w = plot_w / len(metrics)

    def y(v: float) -> float:
        return top + plot_h * (1 - v)

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        'font-family="Inter, Segoe UI, Helvetica, Arial, sans-serif" role="img" '
        'aria-label="Retrieval quality by ranking method">',
        f'<rect width="{w}" height="{h}" rx="12" fill="#ffffff"/>',
        '<text x="16" y="26" font-size="15" font-weight="600" fill="#0f172a">'
        "Retrieval quality by ranking method</text>",
    ]
    x = 16.0
    for m in methods:
        parts.append(f'<rect x="{x}" y="36" width="10" height="10" rx="2" fill="{COLORS[m["mode"]]}"/>')
        parts.append(f'<text x="{x + 15}" y="45" font-size="12" fill="#475569">{m["label"]}</text>')
        x += 30 + 7 * len(m["label"])
    for t in (0, 0.25, 0.5, 0.75, 1):
        stroke = "#94a3b8" if t == 0 else "#e2e8f0"
        parts.append(f'<line x1="{left}" x2="{w - 12}" y1="{y(t):.1f}" y2="{y(t):.1f}" stroke="{stroke}"/>')
        parts.append(
            f'<text x="{left - 6}" y="{y(t) + 4:.1f}" font-size="11" text-anchor="end" fill="#64748b">{t:.2f}</text>'
        )
    for g, (key, name) in enumerate(metrics):
        width = len(methods) * bar + (len(methods) - 1) * gap
        x0 = left + g * group_w + (group_w - width) / 2
        for i, m in enumerate(methods):
            v, bx = m[key], x0 + i * (bar + gap)
            top_y = min(y(v), y(0) - 4)
            parts.append(
                f'<path d="M{bx:.1f},{y(0):.1f} V{top_y + 4:.1f} q0,-4 4,-4 h{bar - 8} q4,0 4,4 V{y(0):.1f} Z" '
                f'fill="{COLORS[m["mode"]]}"><title>{m["label"]}, {name}: {v:.3f}</title></path>'
            )
            parts.append(
                f'<text x="{bx + bar / 2:.1f}" y="{y(v) - 6:.1f}" font-size="11" font-weight="500" '
                f'text-anchor="middle" fill="#334155">{v:.2f}</text>'
            )
        parts.append(
            f'<text x="{left + g * group_w + group_w / 2:.1f}" y="{h - 12}" font-size="12" font-weight="500" '
            f'text-anchor="middle" fill="#475569">{name}</text>'
        )
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def write_outputs(result: dict, root: Path) -> None:
    (root / "engine/eval/results.json").write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8", newline="\n")
    summary = {k: v for k, v in result.items() if k != "per_query"}
    (root / "web/src/data/eval.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8", newline="\n")
    (root / "docs").mkdir(exist_ok=True)
    (root / "docs/eval-chart.svg").write_text(svg_chart(result), encoding="utf-8", newline="\n")
    readme = root / "README.md"
    if readme.exists():
        text = readme.read_text(encoding="utf-8")
        block = f"<!-- eval:start -->\n{markdown(result)}\n<!-- eval:end -->"
        readme.write_text(re.sub(r"<!-- eval:start -->.*?<!-- eval:end -->", lambda _: block, text, flags=re.S),
                          encoding="utf-8", newline="\n")  # fmt: skip


def main(argv: list[str] | None = None) -> None:
    root = Path(__file__).resolve().parents[2]
    p = argparse.ArgumentParser(description="Evaluate the ranking methods on hand-labelled queries.")
    p.add_argument("--index", type=Path, default=Path("data/index.sqlite"))
    p.add_argument("--queries", type=Path, default=root / "engine/eval/queries.json")
    p.add_argument("--pool", type=Path, help="write the judging pool here instead of scoring")
    p.add_argument("--review", type=Path, help="write a Markdown review file of the labelled pool instead of scoring")
    p.add_argument("--apply", type=Path, help="copy the labels from an edited review file into --queries and stop")
    p.add_argument("--root", type=Path, default=root, help="repository root for the outputs")
    a = p.parse_args(argv)
    doc = json.loads(a.queries.read_text(encoding="utf-8"))
    queries = doc["queries"]
    if a.apply:
        apply_review(a.apply.read_text(encoding="utf-8"), queries)
        a.queries.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        return
    index = Index(a.index)
    if a.review:
        a.review.write_text(review(index, queries), encoding="utf-8", newline="\n")
        return
    if a.pool:
        a.pool.write_text(
            json.dumps(pool(index, queries), indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
        )
        return
    result = evaluate(index, queries)
    write_outputs(result, a.root)
    print(markdown(result))


if __name__ == "__main__":
    main()
