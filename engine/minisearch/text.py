"""Tokenization shared by the indexer and the query parser.

Positions count every word, stopwords included, so a phrase such as "theory of computation" matches documents where
"theori" and "comput" are exactly two positions apart even though "of" is not indexed.
"""

import re
import unicodedata
from collections.abc import Iterator
from dataclasses import dataclass
from functools import lru_cache

from .porter import stem

# A standard English stopword list (the classic SMART/van Rijsbergen core), kept short so queries like "the who" still
# have content words.
STOPWORDS = frozenset(
    """a about above after again against all am an and any are as at be because been before being below between both
    but by can could did do does doing down during each few for from further had has have having he her here hers
    herself him himself his how i if in into is it its itself just me more most my myself no nor not of off on once
    only or other our ours ourselves out over own same she should so some such than that the their theirs them
    themselves then there these they this those through to too under until up very was we were what when where which
    while who whom why will with would you your yours yourself yourselves also""".split()
)

WORD = re.compile(r"[a-z0-9]+(?:[+#]+|(?:['’][a-z]+)?)")
MAX_WORD = 40


@dataclass(frozen=True, slots=True)
class Token:
    word: str  # lowercased surface form, e.g. "algorithms"
    term: str  # index term, e.g. "algorithm"; "" for stopwords
    position: int
    start: int  # character offsets in the normalised text
    end: int


ASCII_LOWER = {c: c + 32 for c in range(ord("A"), ord("Z") + 1)}


@lru_cache(maxsize=4096)
def _fold(ch: str) -> str:
    ch = unicodedata.normalize("NFKD", ch)[0]
    low = ch.lower()
    return low if len(low) == 1 else ch


def normalize(text: str) -> str:
    """Lowercase and strip accents, keeping character offsets aligned one-to-one with the input."""
    table = ASCII_LOWER | {ord(c): _fold(c) for c in set(text) if ord(c) > 127}
    return text.translate(table)


@lru_cache(maxsize=65536)
def to_term(word: str) -> str:
    word = word.replace("’", "'")
    if word.endswith("'s"):
        word = word[:-2]
    word = word.replace("'", "")
    if word in STOPWORDS or len(word) > MAX_WORD:
        return ""
    if word.isdigit() or any(c in word for c in "+#"):
        return word  # numbers, C++, C#
    return stem(word)


def tokens(text: str) -> Iterator[Token]:
    for i, m in enumerate(WORD.finditer(normalize(text))):
        word = m.group()
        yield Token(word, to_term(word), i, m.start(), m.end())


def terms(text: str) -> list[str]:
    """Index terms in order (stopwords removed)."""
    return [t.term for t in tokens(text) if t.term]
