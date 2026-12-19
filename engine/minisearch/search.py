"""Query evaluation and ranking over the SQLite index."""

from __future__ import annotations

import bisect
import json
import math
import re
import sqlite3
import time
import zlib
from array import array
from collections import Counter, OrderedDict
from dataclasses import dataclass
from pathlib import Path

from .postings import decode
from .query import And, Node, Not, Or, Phrase, Query, Term, parse
from .text import STOPWORDS, WORD, normalize, to_term

MODES = ("tfidf", "bm25", "bm25_pagerank")
K1, B = 1.2, 0.75
PAGERANK_WEIGHT = 0.2


@dataclass
class Hit:
    id: int
    title: str
    url: str
    score: float
    snippet: list[dict]


@dataclass
class Results:
    query: str
    mode: str
    total: int
    page: int
    size: int
    hits: list[Hit]
    did_you_mean: str | None
    took_ms: float


def damerau_levenshtein(a: str, b: str, limit: int = 2) -> int:
    """Optimal string alignment distance; returns limit + 1 as soon as it must exceed limit."""
    if abs(len(a) - len(b)) > limit:
        return limit + 1
    prev2: list[int] = []
    prev = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        cur = [i] + [0] * len(b)
        for j in range(1, len(b) + 1):
            cost = a[i - 1] != b[j - 1]
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + cost)
            if i > 1 and j > 1 and a[i - 1] == b[j - 2] and a[i - 2] == b[j - 1]:
                cur[j] = min(cur[j], prev2[j - 2] + 1)
        if min(cur) > limit:
            return limit + 1
        prev2, prev = prev, cur
    return prev[-1]


class Index:
    def __init__(self, path: str | Path, cache_terms: int = 512):
        self.path = Path(path)
        self.db = sqlite3.connect(f"file:{self.path.as_posix()}?mode=ro", uri=True, check_same_thread=False)
        self.meta = {k: json.loads(v) for k, v in self.db.execute("SELECT key, value FROM meta")}
        rows = self.db.execute("SELECT id, title, url, length, norm, pr_norm FROM docs ORDER BY id").fetchall()
        self.n = len(rows)
        self.titles = [r[1] for r in rows]
        self.urls = [r[2] for r in rows]
        self.lengths = [r[3] for r in rows]
        self.norms = [r[4] for r in rows]
        self.pr = [r[5] for r in rows]
        self.avgdl = sum(self.lengths) / max(1, self.n)
        words = self.db.execute("SELECT word, df FROM words ORDER BY word").fetchall()
        self.words = [w for w, _ in words]
        self.word_df = dict(words)
        self.by_initial: dict[str, list[tuple[str, int]]] = {}
        for w, df in words:
            self.by_initial.setdefault(w[0], []).append((w, df))
        self._cache: OrderedDict[str, tuple[int, dict[int, array]]] = OrderedDict()
        self._cache_size = cache_terms
        self.latencies: list[float] = []

    # --- postings -----------------------------------------------------------------------------------------------

    def postings(self, term: str) -> dict[int, array]:
        return self._entry(term)[1]

    def df(self, term: str) -> int:
        return self._entry(term)[0]

    def _entry(self, term: str) -> tuple[int, dict[int, array]]:
        if term in self._cache:
            self._cache.move_to_end(term)
            return self._cache[term]
        row = self.db.execute("SELECT df, postings FROM terms WHERE term = ?", (term,)).fetchone()
        entry = (row[0], dict(decode(row[1]))) if row else (0, {})
        self._cache[term] = entry
        if len(self._cache) > self._cache_size:
            self._cache.popitem(last=False)
        return entry

    # --- boolean matching ---------------------------------------------------------------------------------------

    def match(self, node: Node | None) -> set[int]:
        match node:
            case None:
                return set()
            case Term(term=t):
                return set(self.postings(t))
            case Phrase():
                return self._phrase(node)
            case Or(children=cs):
                return set().union(*(self.match(c) for c in cs))
            case And(children=cs):
                pos = [c for c in cs if not isinstance(c, Not)]
                neg = [c.child for c in cs if isinstance(c, Not)]
                found = set.intersection(*(self.match(c) for c in pos)) if pos else set(range(self.n))
                for c in neg:
                    found -= self.match(c)
                return found
            case Not(child=c):
                return set(range(self.n)) - self.match(c)
        raise TypeError(node)

    def _phrase(self, node: Phrase) -> set[int]:
        lists = [(self.postings(t), off) for t, off in node.terms]
        docs = set.intersection(*(set(p) for p, _ in lists))
        found = set()
        for doc in docs:
            starts = {p - lists[0][1] for p in lists[0][0][doc]}
            for plist, off in lists[1:]:
                starts &= {p - off for p in plist[doc]}
                if not starts:
                    break
            if starts:
                found.add(doc)
        return found

    # --- scoring ------------------------------------------------------------------------------------------------

    def idf_bm25(self, term: str) -> float:
        df = self.df(term)
        return math.log(1 + (self.n - df + 0.5) / (df + 0.5))

    def score(self, terms: list[str], candidates: set[int] | None, mode: str, pr_weight: float) -> dict[int, float]:
        scores: dict[int, float] = {}
        for term in terms:
            plist = self.postings(term)
            if not plist:
                continue
            if mode == "tfidf":
                w = math.log(self.n / len(plist))
                for doc, pos in plist.items():
                    if candidates is None or doc in candidates:
                        scores[doc] = scores.get(doc, 0.0) + (1 + math.log(len(pos))) * w * w / self.norms[doc]
            else:
                idf = self.idf_bm25(term)
                for doc, pos in plist.items():
                    if candidates is None or doc in candidates:
                        tf = len(pos)
                        denom = tf + K1 * (1 - B + B * self.lengths[doc] / self.avgdl)
                        scores[doc] = scores.get(doc, 0.0) + idf * tf * (K1 + 1) / denom
        for doc in candidates or ():
            scores.setdefault(doc, 0.0)  # boolean matches with no positive terms (e.g. NOT x) still count
        if mode == "bm25_pagerank" and scores:
            top = max(scores.values()) or 1.0
            scores = {d: (1 - pr_weight) * s / top + pr_weight * self.pr[d] for d, s in scores.items()}
        return scores

    # --- search -------------------------------------------------------------------------------------------------

    def search(
        self, text: str, mode: str = "bm25_pagerank", page: int = 1, size: int = 10, pr_weight: float = PAGERANK_WEIGHT
    ) -> Results:
        t0 = time.perf_counter()
        if mode not in MODES:
            raise ValueError(f"mode must be one of {MODES}")
        q = parse(text)
        ranked = self.rank(q, mode, pr_weight)
        start = (page - 1) * size
        hits = [
            Hit(doc, self.titles[doc], self.urls[doc], round(score, 6), self.snippet(doc, q))
            for doc, score in ranked[start : start + size]
        ]
        did_you_mean = self.correct(text)
        took = (time.perf_counter() - t0) * 1000
        self.latencies.append(took)
        del self.latencies[:-1000]
        return Results(text, mode, len(ranked), page, size, hits, did_you_mean, round(took, 2))

    def rank(self, q: Query, mode: str, pr_weight: float = PAGERANK_WEIGHT) -> list[tuple[int, float]]:
        candidates = self.match(q.root) if q.boolean else None
        scores = self.score(q.terms, candidates, mode, pr_weight)
        return sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))

    # --- snippets -----------------------------------------------------------------------------------------------

    def text(self, doc: int) -> str:
        (blob,) = self.db.execute("SELECT text FROM docs WHERE id = ?", (doc,)).fetchone()
        return zlib.decompress(blob).decode()

    def snippet(self, doc: int, q: Query, width: int = 220) -> list[dict]:
        text = self.text(doc)
        if not text.strip():
            return []
        hits = self._hits(text, set(q.terms))
        lo = 0
        if hits:  # the window starting just before a hit that covers the most distinct query terms, earliest first
            best, inside, j = (-1, 0), Counter(), 0
            for start, _, term in hits:
                while j < len(hits) and hits[j][1] <= start - 30 + width:
                    inside[hits[j][2]] += 1
                    j += 1
                if len(inside) > best[0]:
                    best = (len(inside), max(0, start - 30))
                if inside[term]:
                    inside[term] -= 1
                    if not inside[term]:
                        del inside[term]
            lo = best[1]
        hi = min(len(text), lo + width)
        if lo > 0:  # start and end on whole words
            space = text.find(" ", lo, lo + 30)
            lo = space + 1 if space >= 0 else lo
        if hi < len(text):
            space = text.rfind(" ", hi - 30, hi)
            hi = space if space > lo else hi
        segments, cursor = [], lo
        for start, end, _ in hits:
            if start >= lo and end <= hi:
                if start > cursor:
                    segments.append({"text": text[cursor:start], "hit": False})
                segments.append({"text": text[start:end], "hit": True})
                cursor = end
        if hi > cursor:
            segments.append({"text": text[cursor:hi], "hit": False})
        for seg in segments:
            seg["text"] = re.sub(r"\s+", " ", seg["text"])
        if segments:
            segments[0]["text"] = ("… " if lo > 0 else "") + segments[0]["text"].lstrip()
            segments[-1]["text"] = segments[-1]["text"].rstrip() + (" …" if hi < len(text) else "")
        return segments

    @staticmethod
    def _hits(text: str, wanted: set[str]) -> list[tuple[int, int, str]]:
        """Character spans of the words in text whose index term is wanted.

        Instead of stemming every word, a regex first finds words that start like a wanted term (a Porter stem keeps
        the word's prefix except, at most, its last letter), and only those are stemmed to confirm.
        """
        if not wanted:
            return []
        prefixes = sorted({re.escape(t[:-1] if len(t) > 2 else t) for t in wanted}, key=len, reverse=True)
        pattern = re.compile(rf"(?<![a-z0-9])(?:{'|'.join(prefixes)})")
        norm = normalize(text)
        hits = []
        for m in pattern.finditer(norm):
            word = WORD.match(norm, m.start())
            if word and to_term(word.group()) in wanted:
                hits.append((word.start(), word.end(), to_term(word.group())))
        return hits

    # --- spelling and suggestions -------------------------------------------------------------------------------

    def correct_word(self, word: str) -> str | None:
        """The closest vocabulary word (edit distance <= 2, ties to the more common word), or None if word is fine."""
        w = word.lower()
        if not w.isalpha() or len(w) < 3 or w in STOPWORDS or w in self.word_df:
            return None
        term = to_term(w)
        if term and self.df(term) >= 3:
            return None
        limit = 1 if len(w) <= 4 else 2
        best: tuple[int, int, str] | None = None
        # Typos rarely hit the first letter; also looking under the second letter catches a swapped first pair.
        for cand, df in (*self.by_initial.get(w[0], ()), *self.by_initial.get(w[1], ())):
            if abs(len(cand) - len(w)) > limit:
                continue
            d = damerau_levenshtein(w, cand, limit)
            if d <= limit and (best is None or (d, -df) < best[:2]):
                best = (d, -df, cand)
        return best[2] if best else None

    def correct(self, text: str) -> str | None:
        changed = False

        def fix(m: re.Match) -> str:
            nonlocal changed
            if m.group(0) in ("AND", "OR", "NOT"):
                return m.group(0)
            better = self.correct_word(m.group(0))
            if better:
                changed = True
                return better
            return m.group(0)

        fixed = re.sub(r"[A-Za-z]+", fix, text)
        return fixed if changed else None

    def suggest(self, prefix: str, limit: int = 8) -> list[str]:
        """Completes the last word of the input with the most common vocabulary words that start with it."""
        head, _, last = prefix.lower().rpartition(" ")
        if not last:
            return []
        lo = bisect.bisect_left(self.words, last)
        hi = bisect.bisect_left(self.words, last + "\uffff")
        best = sorted(self.words[lo:hi], key=lambda w: (-self.word_df[w], w))[:limit]
        return [f"{head} {w}".strip() for w in best]

    # --- stats --------------------------------------------------------------------------------------------------

    def stats(self) -> dict:
        lat = sorted(self.latencies)
        dupes = self.db.execute(
            "SELECT d.title, d.url, o.title, d.distance FROM dupes d JOIN docs o ON o.id = d.dup_of LIMIT 20"
        ).fetchall()
        return {
            **self.meta,
            "index_bytes": self.path.stat().st_size,
            "queries_served": len(self.latencies),
            "avg_latency_ms": round(sum(lat) / len(lat), 2) if lat else None,
            "p95_latency_ms": round(lat[int(len(lat) * 0.95)], 2) if lat else None,
            "duplicate_examples": [{"title": t, "url": u, "duplicate_of": o, "distance": d} for t, u, o, d in dupes],
        }
