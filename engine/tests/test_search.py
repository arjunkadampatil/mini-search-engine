import pytest

from minisearch.search import Index, damerau_levenshtein
from tests.conftest import titles


def test_bm25_ranks_the_most_specific_page_first(index):
    r = index.search("binary search tree", "bm25")
    assert titles(r)[0] == "Binary search tree"
    assert r.total == 3
    assert r.took_ms >= 0
    assert [h.score for h in r.hits] == sorted((h.score for h in r.hits), reverse=True)


def test_tfidf_mode(index):
    r = index.search("java bytecode", "tfidf")
    assert titles(r) == ["Java (programming language)"]


def test_pagerank_blend_changes_scores_and_stays_bounded(index):
    plain = index.search("tree", "bm25")
    blended = index.search("tree", "bm25_pagerank", pr_weight=0.5)
    assert set(titles(plain)) == set(titles(blended))
    assert all(0 <= h.score <= 1 for h in blended.hits)
    only_pr = index.search("tree", "bm25_pagerank", pr_weight=1.0)
    prs = [index.pr[h.id] for h in only_pr.hits]
    assert prs == sorted(prs, reverse=True)


def test_unknown_mode(index):
    with pytest.raises(ValueError):
        index.search("tree", "pagerank-only")


def test_phrase_requires_adjacent_terms(index):
    assert titles(index.search('"theory of computation"', "bm25")) == ["Theory of computation"]
    loose = index.search("theory computation", "bm25")
    assert {"Theory of computation", "Computability"} <= set(titles(loose))


def test_boolean_operators(index):
    langs = {"Python (programming language)", "Java (programming language)"}
    assert set(titles(index.search("programming AND language", "bm25"))) == langs
    assert titles(index.search("programming -python", "bm25")) == ["Java (programming language)"]
    assert titles(index.search("programming NOT java", "bm25")) == ["Python (programming language)"]
    either = index.search("graphs OR bytecode", "bm25")
    assert set(titles(either)) == {"Graph theory", "Java (programming language)"}
    assert index.search("python AND java", "bm25").total == 0


def test_not_alone_matches_everything_else(index):
    r = index.search("NOT tree", "bm25", size=50)
    assert r.total == index.n - 2
    assert "Binary search tree" not in titles(r)


def test_duplicate_page_is_not_returned(index):
    r = index.search('"machine learning"', "bm25")
    assert titles(r) == ["Machine learning"]


def test_pagination(index):
    first = index.search("computer", "bm25", page=1, size=2)
    second = index.search("computer", "bm25", page=2, size=2)
    assert first.total == second.total >= 3
    assert len(first.hits) == 2
    assert not set(titles(first)) & set(titles(second))


def test_snippet_highlights_query_words(index):
    hit = index.search("sorted array", "bm25").hits[0]
    marked = [s["text"].lower() for s in hit.snippet if s["hit"]]
    assert "sorted" in marked and "array" in marked
    joined = "".join(s["text"] for s in hit.snippet)
    assert "  " not in joined and "\n" not in joined


def test_snippet_window_moves_to_the_matches(index):
    hit = index.search("medicine", "bm25").hits[0]
    assert hit.snippet[0]["text"].startswith("… ")
    assert any(s["hit"] and s["text"] == "medicine" for s in hit.snippet)


def test_damerau_levenshtein():
    assert damerau_levenshtein("graph", "graph") == 0
    assert damerau_levenshtein("garph", "graph") == 1
    assert damerau_levenshtein("algoritm", "algorithm") == 1
    assert damerau_levenshtein("tree", "binary") == 3
    assert damerau_levenshtein("abcdef", "uvwxyz") == 3


def test_did_you_mean(index):
    r = index.search("binray serch", "bm25")
    assert r.did_you_mean == "binary search"
    assert index.search("binary search", "bm25").did_you_mean is None
    assert index.correct("python AND jav") is None  # too short to correct with confidence
    assert index.correct("graph AND machne") == "graph AND machine"


def test_suggest(index):
    assert index.suggest("bin")[0] == "binary"
    assert index.suggest("binary sea") == ["binary search"]
    assert index.suggest("") == []
    assert index.suggest("zzz") == []


def test_stats(index):
    s = index.stats()
    assert s["documents"] == index.n == 9
    assert s["duplicates_removed"] == 1
    assert s["duplicate_examples"][0]["duplicate_of"] == "Machine learning"
    assert s["index_bytes"] > 0
    assert s["avg_latency_ms"] is not None


def test_postings_cache_evicts(index_path):
    small = Index(index_path, cache_terms=2)
    for t in ("tree", "graph", "java"):
        small.postings(t)
    assert list(small._cache) == ["graph", "java"]
    small.postings("graph")
    assert list(small._cache) == ["java", "graph"]
    assert small.postings("nosuchterm") == {}
