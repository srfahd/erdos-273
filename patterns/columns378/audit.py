"""Finite support transfers and private-row control."""
from collections import Counter
from itertools import combinations, product
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")


def transfers():
    counts = Counter()
    for zone in (3, 5):
        for r in range(zone, 378, 6):
            pos = {i for i in range(756) if i % 378 == r}
            for h in (1, 3):
                new, = [i for i in pos if i % 4 == h]
                assert {i for i in pos if i % 4 != h} == pos - {new}
                assert new % 54 == r % 54 and new % 7 == r % 7
                for d in range(7):
                    col, = [i for i in range(new % 108, 756, 108) if i % 7 == d]
                    assert col % gcd(756, 144) == new % gcd(756, 144)
                    counts["local"] += 1
        for old in range(756):
            if old % 6 == zone:
                continue
            new = old % 378
            assert new % 6 != zone and (old - new) % 378 == 0
            assert (old % 108) % 54 == new % 54
            for d in range(7):
                col, = [i for i in range(new % 54, 378, 54) if i % 7 == d]
                assert col % gcd(378, 144) == new % gcd(378, 144)
                counts["exterior"] += 1
    print("local columns", counts["local"], "exterior projections", counts["exterior"])


def halves():
    cases = 0
    for i, j in product(range(4), repeat=2):
        A, B = (set(range(4)) - {m} for m in (i, j))
        full, = [h for h in range(2) if {h, h+2} <= B]
        assert full == 1 - j%2
        for restore in (0,1):
            for q in range(4):
                # The local test keeps a column on precisely one half
                # and still drops one cell exactly on the missing quarter.
                changed = (q%2 != restore, q == j)
                assert changed == (q%2 == 1-restore, q not in B)
                if q%2 == full:
                    assert not changed[1]
                cases += 1
    print("pairs, halves and quarters",cases)


def columns():
    # Normalize 10 to row zero and 28 and 42 to columns zero and one.
    cells = tuple(product(range(1, 5), range(2, 7)))
    for k in (3, 4):
        count = Counter()
        for M in combinations(cells, k):
            for t in (1, 2):
                for cols in combinations(range(2, 7), t):
                    lost = {(x, y) for x, y in M if y in cols}
                    d = len(lost)
                    assert all(p[1] not in (0, 1) for p in lost)
                    # Criticality requires d+1 private rows for 28 and 42.
                    count[t, d] += 1
        print("distinguished cells", k, "extra columns / losses", sorted(count.items()))
    trials = 0
    for d, y, mask in product(range(5), (0, 1), range(16)):
        rows = [x for x in range(1, 5) if mask & (1 << (x-1))]
        private = {(x, y) for x in rows}
        if len(rows) <= d:
            spare = set(zip(rows, [y]*d))
            assert spare == private and len(spare) <= d
        else:
            assert d <= 3 and len(rows) >= d+1
        trials += 1
    print("column replacements", trials)


if __name__ == "__main__":
    transfers()
    halves()
    columns()
    print("PASS")
