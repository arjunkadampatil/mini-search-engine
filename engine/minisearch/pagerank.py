"""PageRank by power iteration on the link graph between indexed pages."""

from collections.abc import Iterable


def pagerank(
    n: int, edges: Iterable[tuple[int, int]], damping: float = 0.85, tol: float = 1e-10, max_iter: int = 200
) -> list[float]:
    """Ranks sum to 1. Pages without out-links (dangling) spread their rank evenly over all pages."""
    if n == 0:
        return []
    out: list[set[int]] = [set() for _ in range(n)]
    for src, dst in edges:
        if src != dst:
            out[src].add(dst)
    rank = [1.0 / n] * n
    for _ in range(max_iter):
        dangling = sum(rank[i] for i in range(n) if not out[i])
        base = (1 - damping) / n + damping * dangling / n
        new = [base] * n
        for src, targets in enumerate(out):
            if targets:
                share = damping * rank[src] / len(targets)
                for dst in targets:
                    new[dst] += share
        delta = sum(abs(a - b) for a, b in zip(new, rank, strict=True))
        rank = new
        if delta < tol:
            break
    return rank
