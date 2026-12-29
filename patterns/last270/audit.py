"""Audit projections by enumerating the period, then all pairs of ninths."""

from collections import Counter
from itertools import product
from math import gcd
import gzip
import json

import check

if not __debug__:
    raise RuntimeError("Enable assertions")


def projection():
    both = {10, 22, 28, 40, 70, 88, 100, 250}
    by_region = {0: {30, 150, 210}, 1: {42, 60, 66, 126, 198, 270, 330, 378, 396, 462}}
    binary = {28: (4, 0), 40: (8, 2), 60: (4, 2), 100: (4, 2)}
    for m in check.core.mixed:
        seen = set()
        for x in range(144):
            z = x % 3 + 3 * (x % 2)
            if m in both and z >= 3:
                continue
            if m == 420 and z not in (0, 1):
                continue
            if any(m in mods and z != a for a, mods in by_region.items()):
                continue
            period, value = binary.get(m, (1, 0))
            if x % period == value:
                seen.add(x % gcd(m, 144))
        assert seen == {r for r in range(gcd(m, 144)) if check.allowed(m, r)}
    print("mixed labels", len(check.core.mixed))


def direct(z, q, j, k, t):
    # Residues on the CRT grid, x = 2q mod 16 and x = z+3j mod 27.
    spots = {
        10: (0, 0),
        22: (0, 0),
        28: (0, 0),
        30: (0, 0),
        40: (2, 0),
        42: (0, 1),
        60: (2, 1),
        66: (0, 1),
        100: (2, 0),
        126: (0, 1),
        150: (0, 0),
        250: (0, 0),
        270: (0, 1 + 3 * t),
        378: (0, 1 + 3 * k),
    }
    active = [
        m
        for m, (x, y) in spots.items()
        if (2 * q - x) % gcd(m, 16) == 0 and (z + 3 * j - y) % gcd(m, 27) == 0
    ]
    return (
        sum(1000 // gcd(m, 125) for m in active if m % 5 == 0),
        sum(m % 7 == 0 for m in active),
        sum(m % 11 == 0 for m in active),
    )


def physical():
    pairs = Counter()
    cells = 0
    for k, t in product(range(9), repeat=2):
        per = {}
        for a in range(3):
            block = [x for x in (k, t) if x % 3 == a] + list(range(a, 9, 3))
            per.update({x: a + 3 * i for i, x in enumerate(dict.fromkeys(block))})
        assert set(per.values()) == set(range(9))
        pair = per[k], per[t]
        pairs[pair] += 1
        for z, q, j in product(range(2), range(8), range(9)):
            expect = direct(z, q, j, k, t)
            assert check.widths(z, q, per[j], pair) == expect
            cells += 1
    assert set(pairs) == set(check.orbits)
    print("pairs", sum(pairs.values()), "representatives", len(pairs), "cells", cells)


def transcript():
    with gzip.open(check.here / "111.gz") as stream:
        counts = Counter(k[0] for k, v in json.load(stream))
    print("records", sorted(counts.items()))
    totals = []
    for mode in ("fast", "signed"):
        row, verdict = (check.here / (mode + ".txt")).read_text().splitlines()
        assert verdict == "PASS"
        fields = row.split()
        assert fields[:3] == ["tests", str(counts["p"]), "margin"]
        totals.append(int(fields[3]))
    assert min(totals) > 0 and abs(totals[0] - totals[1]) <= 1
    print("margins", *totals)


if __name__ == "__main__":
    projection()
    physical()
    transcript()
    print("PASS")
