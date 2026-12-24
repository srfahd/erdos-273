"""Finite diagnosis after 36 and 72. Run with cases.csv from Pérez, Note 25.

Each profile records the three widths in each region and the individual
maxima for gcds of listed 2,3-smooth labels against 144. Sorting within
a parity keeps the 10 assignment. This is diagnostic information only.
"""

import csv
from collections import Counter
from functools import lru_cache
import sys


def region(x):
    return 3 * (x % 2) + x % 3


def mask(m, t):
    return sum(1 << x for x in range(t, 144, m))


@lru_cache(None)
def bins(m):
    return tuple(mask(m, t) for t in range(m))


@lru_cache(None)
def scatter(domain, z):
    occupancy = tuple(
        sorted((domain & mask(9, t)).bit_count() for t in range(z % 3, 9, 3))
    )
    peaks = tuple(
        max((domain & h).bit_count() for h in bins(m))
        for m in (16, 18, 36, 48, 72, 144)
    )
    return occupancy, peaks


def analyze(row):
    head = (4, 6, 12, 16, 18)
    U = sum(1 << x for x in range(144) if all(x % m != row[f"a{m}"] for m in head))
    groups = tuple(sum(1 << x for x in range(144) if region(x) == z) for z in range(6))
    even = mask(2, 0)

    def gaps(domain):
        # Each residue mod 144 lifts five times mod 720. Class 10 takes
        # one of those lifts exactly when parity agrees.
        return 5 * domain.bit_count() - (domain & mask(2, row["a10"])).bit_count()

    def signature(domain):
        slots = [scatter(domain & h, z) for z, h in enumerate(groups)]
        return tuple(sorted(slots[:3]) + sorted(slots[3:]))

    assert gaps(U) == row["uncovered"]
    first = set()
    outcomes = Counter()
    for a, h in enumerate(bins(36)):
        V = U & ~h
        first.add(signature(V))
        for b, k in enumerate(bins(72)):
            D = V & ~k
            outcomes[gaps(D), signature(D)] += 1
    assert sum(outcomes.values()) == 36 * 72
    least = min(v for v, _ in outcomes)
    best = [n for (v, _), n in outcomes.items() if v == least]
    return (
        row["once"],
        row["case"],
        row["a10"],
        gaps(U),
        len(first),
        len(outcomes),
        least,
        sum(best),
        len(best),
    )


if __name__ == "__main__":
    data = []
    with open(sys.argv[1]) as f:
        for record in csv.DictReader(f):
            row = {k: int(v) for k, v in record.items()}
            if row["once"] == 383:
                continue
            data.append(analyze(row))
    print("S,case,a10,gaps6,profiles36,profiles36_72,min_gaps8,pairs_min,profiles_min")
    for line in data:
        print(*line, sep=",")
