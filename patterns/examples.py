"""Recount all the witnesses and identify the first six classes at the hard prefixes."""

from collections import Counter
from itertools import product, combinations
from math import gcd, isqrt
from pathlib import Path

here = Path(__file__).resolve().parent
D = sorted(
    (
        m
        for m in range(4, 5041)
        if 5040 % m == 0 and all((m + 1) % d for d in range(2, isqrt(m + 1) + 1))
    ),
    key=lambda m: (720 % m != 0, m),
)


def counts(r, period):
    freq = [0] * period
    for m, a in zip(D, r):
        assert a == -1 or 0 <= a < m
        if a >= 0:
            for i in range(a, period, m):
                freq[i] += 1
    return freq.count(0), freq.count(1)


def graph(r):
    return tuple(
        (a - b) % gcd(m, n) == 0 for (m, a), (n, b) in combinations(zip(D, r), 2)
    )


def check():
    assert len(D) == 25 and __debug__
    print("moduli", *D)
    targets = (871, 888, 892, 900, 1017, 1042, 1463, 1257)
    lines = (here / "examples.txt").read_text().splitlines()
    assert len(lines) == len(targets)
    for i, (line, want) in enumerate(zip(lines, targets)):
        s, t, *r = map(int, line.split())
        assert len(r) == 25 and t == want and (i == 7 or min(r) >= 0)
        first = counts(r[:6], 720)
        assert s == first[1]
        g, u = counts(r, 5040)
        assert (g if i < 6 else 5040 - u) == t
        if i == 5:
            assert [r[D.index(m)] for m in (4, 6, 10, 12, 16, 18, 36, 72)] == [
                0,
                1,
                0,
                3,
                3,
                5,
                17,
                9,
            ]
        print("first six", *first, "whole family", g, u)

    by_signature = {}
    for a in product(range(2), range(2), range(12), range(4), range(6)):
        r = (0,) + a
        by_signature.setdefault(counts(r, 720), set()).add(graph(r))
    assert len(set.union(*by_signature.values())) == 220
    assert (
        min(f for f, s in by_signature) == 247
        and max(s for f, s in by_signature) == 429
    )
    for key in [(248, 427), (247, 429), (250, 423)]:
        assert len(by_signature[key]) == 1
    h = Counter()
    for line in (here.parent / "cut/next/phases.txt").read_text().splitlines():
        r = list(map(int, line.split()[:6]))
        assert len(r) == 6
        key = counts(r, 720)
        assert graph(r) in by_signature[key]
        h[key] += 1
    assert h == {(248, 427): 3, (247, 429): 6, (250, 423): 12}
    print("21 sample prefixes", sorted(h.items()))


if __name__ == "__main__":
    check()
