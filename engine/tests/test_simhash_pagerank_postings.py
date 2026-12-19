import random

import pytest

from minisearch.pagerank import pagerank
from minisearch.postings import decode, encode_doc
from minisearch.simhash import hamming, mix, near_duplicates, rolling_hash, shingles, simhash
from minisearch.text import terms
from tests.conftest import ML_TEXT

random.seed(7)
VOCAB = [f"w{i}" for i in range(400)]


def article(n=600):
    return [random.choice(VOCAB) for _ in range(n)]


def test_rolling_hash_is_the_seir_polynomial():
    assert rolling_hash("ab") == ord("a") + ord("b") * 53
    assert rolling_hash("") == 0
    assert 0 <= rolling_hash("x" * 100) < 2**64


def test_mix_spreads_short_hashes_over_all_bits():
    top_bits = {mix(rolling_hash(w)) >> 63 for w in VOCAB}
    assert top_bits == {0, 1}


def test_shingles_count_repeats():
    assert shingles(["a", "b", "c", "a", "b", "c"]) == {"a b c": 2, "b c a": 1, "c a b": 1}
    assert shingles(["solo"]) == {"solo": 1}


def test_small_edits_stay_close_and_unrelated_pages_do_not():
    a = article()
    b = list(a)
    b[100] = "edited"
    b[400] = "changed"
    fa, fb, fc = simhash(shingles(a)), simhash(shingles(b)), simhash(shingles(article()))
    assert hamming(fa, fb) <= 3
    assert hamming(fa, fc) > 10


def test_real_text_near_duplicate():
    other = "Graph theory is the study of graphs which model pairwise relations between objects."
    fp = simhash(shingles(terms(ML_TEXT)))
    assert hamming(fp, simhash(shingles(terms("Copied from Wikipedia. " + ML_TEXT)))) <= 3
    assert hamming(fp, simhash(shingles(terms(other)))) > 3


def test_near_duplicates_keeps_the_first_of_each_group():
    a, c = article(), article()
    b = list(a)
    b[10] = "x"
    fps = [(0, simhash(shingles(a))), (1, simhash(shingles(c))), (2, simhash(shingles(b))), (3, simhash(shingles(a)))]
    assert near_duplicates(fps) == {2: 0, 3: 0}
    assert simhash({}) == 0


def test_pagerank_basics():
    assert pagerank(0, []) == []
    ranks = pagerank(3, [(0, 1), (1, 2), (2, 0)])
    assert ranks == pytest.approx([1 / 3] * 3)
    hub = pagerank(4, [(1, 0), (2, 0), (3, 0), (0, 1)])
    assert max(range(4), key=hub.__getitem__) == 0
    assert sum(hub) == pytest.approx(1)


def test_pagerank_dangling_pages_spread_their_rank():
    ranks = pagerank(3, [(0, 1)])  # pages 1 and 2 have no out-links
    assert sum(ranks) == pytest.approx(1)
    assert ranks[1] > ranks[0] == pytest.approx(ranks[2])


def test_postings_round_trip():
    buf = bytearray()
    docs = [(3, [1, 5, 300]), (5, [0]), (1005, [7, 100_000])]
    last = 0
    for doc, pos in docs:
        encode_doc(buf, doc - last, pos)
        last = doc
    assert [(d, list(p)) for d, p in decode(bytes(buf))] == docs
