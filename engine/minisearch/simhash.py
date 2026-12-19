"""SimHash near-duplicate detection.

Based on my SEIR Assignment 2: a polynomial rolling hash (base 53, mod 2^64) per feature, and a 64-bit fingerprint
where every feature votes on every bit with its weight. Two changes make it work on whole documents:

* The rolling hash of a word shorter than about ten letters stays below 2^58 (53^10 is about 2^57), so the top bits
  nearly always voted "0" and unrelated pages shared them. The hash is now passed through the splitmix64 finalizer,
  which spreads every input bit over all 64 output bits.
* Features are 3-word shingles instead of single words, so two articles that merely share a topic vocabulary do not
  collide, while copies with small edits still do.

Candidate pairs are found with the pigeonhole trick: split the 64 bits into 4 blocks of 16; two fingerprints within
3 bits of each other must agree exactly on at least one block.
"""

from collections import Counter, defaultdict
from collections.abc import Iterable, Sequence

MASK = (1 << 64) - 1
BASE = 53


def rolling_hash(s: str) -> int:
    h = 0
    for i, ch in enumerate(s):
        h = (h + ord(ch) * pow(BASE, i, 1 << 64)) & MASK
    return h


def mix(h: int) -> int:
    """splitmix64 finalizer."""
    h = (h ^ (h >> 30)) * 0xBF58476D1CE4E5B9 & MASK
    h = (h ^ (h >> 27)) * 0x94D049BB133111EB & MASK
    return h ^ (h >> 31)


def shingles(words: Sequence[str], k: int = 3) -> Counter[str]:
    if len(words) < k:
        return Counter([" ".join(words)]) if words else Counter()
    return Counter(" ".join(words[i : i + k]) for i in range(len(words) - k + 1))


def simhash(features: Counter[str] | dict[str, int]) -> int:
    v = [0] * 64
    for feature, weight in features.items():
        h = mix(rolling_hash(feature))
        for bit in range(64):
            v[bit] += weight if (h >> bit) & 1 else -weight
    return sum(1 << bit for bit in range(64) if v[bit] > 0)


def hamming(a: int, b: int) -> int:
    return (a ^ b).bit_count()


def near_duplicates(fingerprints: Iterable[tuple[int, int]], max_distance: int = 3) -> dict[int, int]:
    """Maps each duplicate id to the earlier id it duplicates. Ids are kept in input order (first one wins)."""
    blocks: list[defaultdict[int, list[tuple[int, int]]]] = [defaultdict(list) for _ in range(4)]
    dupes: dict[int, int] = {}
    for doc_id, fp in fingerprints:
        keys = [(fp >> (16 * i)) & 0xFFFF for i in range(4)]
        match = next(
            (
                other
                for i, key in enumerate(keys)
                for other, other_fp in blocks[i][key]
                if hamming(fp, other_fp) <= max_distance
            ),
            None,
        )
        if match is not None:
            dupes[doc_id] = match
            continue
        for i, key in enumerate(keys):
            blocks[i][key].append((doc_id, fp))
    return dupes
