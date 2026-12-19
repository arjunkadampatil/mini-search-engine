"""Compact postings: each term's list is one blob of varints.

For every document (in increasing id order): doc-id gap, term frequency, then the gaps between positions.
"""

from array import array


def write_varint(buf: bytearray, n: int) -> None:
    while n >= 0x80:
        buf.append((n & 0x7F) | 0x80)
        n >>= 7
    buf.append(n)


def encode_doc(buf: bytearray, doc_gap: int, positions: list[int]) -> None:
    write_varint(buf, doc_gap)
    write_varint(buf, len(positions))
    prev = 0
    for p in positions:
        write_varint(buf, p - prev)
        prev = p


def decode(blob: bytes) -> list[tuple[int, array]]:
    """[(doc_id, positions), ...] in doc order."""
    out: list[tuple[int, array]] = []
    i, n, doc = 0, len(blob), 0
    values = array("I")
    # Decode every varint first (tight loop), then walk the numbers.
    while i < n:
        shift = value = 0
        while True:
            b = blob[i]
            i += 1
            value |= (b & 0x7F) << shift
            if b < 0x80:
                break
            shift += 7
        values.append(value)
    j = 0
    while j < len(values):
        doc += values[j]
        tf = values[j + 1]
        pos = array("I", values[j + 2 : j + 2 + tf])
        for k in range(1, tf):
            pos[k] += pos[k - 1]
        out.append((doc, pos))
        j += 2 + tf
    return out
