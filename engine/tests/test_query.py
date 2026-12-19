from minisearch.query import And, Not, Or, Phrase, Term, lex, parse


def test_plain_query_is_ranked_or():
    q = parse("binary search trees")
    assert not q.boolean
    assert q.root == Or((Term("binary", "binari"), Term("search", "search"), Term("trees", "tree")))
    assert q.terms == ["binari", "search", "tree"]


def test_phrase_keeps_stopword_gaps():
    q = parse('"theory of computation"')
    assert q.boolean
    assert q.root == Phrase("theory of computation", (("theori", 0), ("comput", 2)))


def test_single_word_phrase_is_a_term():
    assert parse('"graphs"').root == Term("graphs", "graph")


def test_precedence_not_and_or():
    q = parse("python OR java AND NOT c++")
    assert q.root == Or((Term("python", "python"), And((Term("java", "java"), Not(Term("c++", "c++"))))))
    assert q.terms == ["python", "java"]


def test_parentheses_and_implicit_and():
    q = parse("(sorting OR searching) algorithm")
    assert q.root == And((Or((Term("sorting", "sort"), Term("searching", "search"))), Term("algorithm", "algorithm")))


def test_minus_is_not_but_hyphenated_words_are_phrases():
    assert parse("graph -tree").root == And((Term("graph", "graph"), Not(Term("tree", "tree"))))
    assert parse("machine-learning AND x86").root == And(
        (Phrase("machine-learning", (("machin", 0), ("learn", 1))), Term("x86", "x86"))
    )


def test_lowercase_operators_are_words():
    assert not parse("trees and graphs").boolean


def test_broken_queries_do_not_crash():
    assert parse(")) OR (").root is None
    assert parse("NOT").root is None
    assert parse("AND cats").root == Term("cats", "cat")
    assert parse('"unclosed phrase').root == Phrase("unclosed phrase", (("unclos", 0), ("phrase", 1)))
    assert parse("graph ) tree").root == And((Term("graph", "graph"), Term("tree", "tree")))
    assert parse("the of").root is None


def test_lexer():
    assert lex('-x "y z" (OR)') == [
        ("NOT", "-"),
        ("WORD", "x"),
        ("PHRASE", "y z"),
        ("(", "("),
        ("OR", "OR"),
        (")", ")"),
    ]
