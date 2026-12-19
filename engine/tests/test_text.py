from nltk.stem.porter import PorterStemmer

from minisearch.porter import stem
from minisearch.text import STOPWORDS, normalize, terms, to_term, tokens


def test_tokens_keep_positions_across_stopwords():
    toks = [(t.term, t.position) for t in tokens("Theory of Computation, C++ and C# in Python's café") if t.term]
    assert toks == [("theori", 0), ("comput", 2), ("c++", 3), ("c#", 5), ("python", 7), ("cafe", 8)]


def test_token_offsets_point_into_the_original_text():
    text = "Ångström units, Naïve Bayes"
    for t in tokens(text):
        assert normalize(text[t.start : t.end]) == t.word


def test_stopwords_and_possessives():
    assert terms("the and of") == []
    assert to_term("the") == ""
    assert to_term("dijkstra's") == "dijkstra"
    assert "also" in STOPWORDS


def test_numbers_are_kept_and_not_stemmed():
    assert terms("IPv6 in 1998") == ["ipv6", "1998"]


def test_overlong_tokens_are_dropped():
    assert terms("a" * 80 + " tree") == ["tree"]


PAPER_EXAMPLES = {
    "caresses": "caress",
    "ponies": "poni",
    "ties": "ti",
    "cats": "cat",
    "feed": "feed",
    "agreed": "agre",
    "plastered": "plaster",
    "motoring": "motor",
    "conflated": "conflat",
    "hopping": "hop",
    "filing": "file",
    "happy": "happi",
    "relational": "relat",
    "conditional": "condit",
    "digitizer": "digit",
    "hopefulness": "hope",
    "triplicate": "triplic",
    "revival": "reviv",
    "adoption": "adopt",
    "controll": "control",
    "roll": "roll",
    "generalizations": "gener",
}


def test_porter_matches_the_paper():
    for word, expected in PAPER_EXAMPLES.items():
        assert stem(word) == expected, word


def test_porter_agrees_with_nltk_original_algorithm():
    nltk = PorterStemmer(mode=PorterStemmer.ORIGINAL_ALGORITHM)
    text = (
        "Search engines crawl the web, index documents and rank them by relevance. Inverted indexes map every term to "
        "the documents containing it; positional postings allow phrase queries. Ranking functions such as BM25 "
        "combine term frequency, inverse document frequency and length normalization. Hyperlinks between pages form "
        "a graph whose stationary distribution, PageRank, estimates authority. Near-duplicate detection uses "
        "fingerprints; stemming conflates morphological variants like connections, connected and connecting."
    )
    words = {w for w in normalize(text).replace(",", " ").replace(".", " ").replace(";", " ").split() if len(w) > 2}
    assert {w: stem(w) for w in words} == {w: nltk.stem(w) for w in words}
