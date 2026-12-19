"""Query parsing.

Grammar (operators are upper case; NOT binds tighter than AND, AND tighter than OR):

    query   := or
    or      := and ("OR" and)*
    and     := unary ("AND"? unary)*
    unary   := ("NOT" | "-") unary | "(" or ")" | '"' phrase '"' | word

A query with no operators, phrases or parentheses is a plain ranked query: documents containing any of the words
are scored. As soon as one appears, the query is boolean and adjacent operands are joined with AND.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from .text import tokens


@dataclass(frozen=True)
class Term:
    word: str
    term: str


@dataclass(frozen=True)
class Phrase:
    text: str
    terms: tuple[tuple[str, int], ...]  # (term, offset from the first term); stopwords keep their slot


@dataclass(frozen=True)
class And:
    children: tuple[Node, ...]


@dataclass(frozen=True)
class Or:
    children: tuple[Node, ...]


@dataclass(frozen=True)
class Not:
    child: Node


Node = Term | Phrase | And | Or | Not


@dataclass
class Query:
    raw: str
    root: Node | None
    boolean: bool
    terms: list[str] = field(default_factory=list)  # positive terms, for scoring and highlighting


LEX = re.compile(r'"([^"]*)"?|(\()|(\))|(?<![\w-])(-)(?=[\w"(])|([^\s()"]+)')
OPERATORS = {"AND", "OR", "NOT"}


def lex(text: str) -> list[tuple[str, str]]:
    out = []
    for phrase, lparen, rparen, minus, word in LEX.findall(text):
        if lparen:
            out.append(("(", lparen))
        elif rparen:
            out.append((")", rparen))
        elif minus:
            out.append(("NOT", minus))
        elif word:
            out.append((word, word) if word in OPERATORS else ("WORD", word))
        else:
            out.append(("PHRASE", phrase))
    return out


class _Parser:
    def __init__(self, toks: list[tuple[str, str]]):
        self.toks = toks
        self.i = 0

    def peek(self) -> str | None:
        return self.toks[self.i][0] if self.i < len(self.toks) else None

    def take(self) -> tuple[str, str]:
        tok = self.toks[self.i]
        self.i += 1
        return tok

    def parse(self) -> Node | None:
        node = self.or_()
        while self.i < len(self.toks):  # a stray ")" or operator: skip it and keep what follows
            self.i += 1
            rest = self.or_()
            node = _join(And, [node, rest])
        return node

    def or_(self) -> Node | None:
        parts = [self.and_()]
        while self.peek() == "OR":
            self.take()
            parts.append(self.and_())
        return _join(Or, parts)

    def and_(self) -> Node | None:
        parts = [self.unary()]
        while self.peek() not in (None, "OR", ")"):
            if self.peek() == "AND":
                self.take()
            parts.append(self.unary())
        return _join(And, parts)

    def unary(self) -> Node | None:
        kind = self.peek()
        if kind is None:
            return None
        if kind == "NOT":
            self.take()
            child = self.unary()
            return Not(child) if child else None
        if kind == "(":
            self.take()
            node = self.or_()
            if self.peek() == ")":
                self.take()
            return node
        kind, value = self.take()
        if kind in ("PHRASE", "WORD"):  # a hyphenated word such as machine-learning is a phrase too
            return phrase(value)
        return None  # an operator with nothing to join, e.g. "AND cats"


def phrase(text: str) -> Node | None:
    toks = [t for t in tokens(text) if t.term]
    if not toks:
        return None
    if len(toks) == 1:
        return Term(toks[0].word, toks[0].term)
    first = toks[0].position
    return Phrase(text, tuple((t.term, t.position - first) for t in toks))


def _join(kind: type[And] | type[Or], parts: list[Node | None]) -> Node | None:
    kept = [p for p in parts if p is not None]
    if not kept:
        return None
    if len(kept) == 1:
        return kept[0]
    flat: list[Node] = []
    for p in kept:
        flat.extend(p.children if isinstance(p, kind) else [p])
    return kind(tuple(flat))


def positive_terms(node: Node | None) -> list[str]:
    match node:
        case Term(term=t):
            return [t]
        case Phrase(terms=ts):
            return [t for t, _ in ts]
        case And(children=cs) | Or(children=cs):
            return [t for c in cs for t in positive_terms(c)]
        case _:
            return []


def parse(text: str) -> Query:
    toks = lex(text)
    boolean = any(kind != "WORD" for kind, _ in toks)
    if boolean:
        root = _Parser(toks).parse()
    else:
        found = [Term(t.word, t.term) for t in tokens(text) if t.term]
        root = _join(Or, found)
    seen = dict.fromkeys(positive_terms(root))
    return Query(text, root, boolean, list(seen))
