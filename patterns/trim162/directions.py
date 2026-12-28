"""Audit the 11 compatible address sets and simultaneous ternary-row cuts."""

from collections import Counter
import gzip, json
from itertools import product
from math import gcd
from pathlib import Path
from transfer import labels

here = Path(__file__).resolve().parent


def required(s):
    return {
        10: (2, 0),
        22: (2, 0),
        28: (4, 0),
        30: (6, 0),
        40: (8, 2 * s),
        42: (6, 4),
        60: (12, 6 * (1 - s)),
        66: (6, 4),
        88: (8, 4 * (1 - s)),
        100: (4, 2 * s),
        112: (16, 4 * (1 - s)),
    }


def coverage(m, a, s):
    q = 2 * (1 - s)
    return {
        (3 * (x % 2) + x % 3, l, (x // 2) % 2 ** (l - 1))
        for x in range(a, 48, gcd(48, m))
        if x % 6 not in (1, 2)
        for l in range(1, 2 if x % 2 else 5)
        if l != 4 or (x // 2) % 4 == q
    }


def verify(s):
    raw = json.load(gzip.open(here.parent / "barrier389" / "points.json.gz"))[str(s)][0]
    prescribed = {m: r for m, [(r, w)] in raw if type(m) == int}
    for m, (t, a) in sorted(required(s).items()):
        assert t == gcd(m, 48) and a == prescribed[m]
        support = coverage(m, a, s)
        allowed = {r for r in range(t) if coverage(m, r, s) <= support}
        assert allowed == {
            r for r in range(t) if r == a or (m % 3 == 0 and r % 6 in (1, 2))
        }
        print("side", s, "modulus", m, "mod", t, "allowed", sorted(allowed))


def rows486():
    # In region 1, use one of 27 classes at 162 and one of 81 at 486.
    # A nested pair permits discarding an arbitrary additional row.
    old = tuple(range(1, 243, 3))
    divisors = {gcd(m, 243) for m in labels if m != 486}
    counts = Counter()
    for r, t in product(range(4, 162, 6), range(4, 486, 6)):
        rows = [y for y in old if y % 81 != r % 81 and y != t % 243]
        counts[len(rows)] += 1
        assert len(rows) == 77 + (t % 162 == r)
        rows = rows[:77]
        for d in divisors:
            actual = max(Counter(y % d for y in rows).values())
            assert actual == min(len(rows), 243 // d)
    assert counts == {77: 2106, 78: 81}
    print("surviving rows before trimming", sorted(counts.items()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for s in (0, 1):
        verify(s)
    rows486()
    print("PASS")
