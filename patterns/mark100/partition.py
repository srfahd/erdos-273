"""Verify the H1 split at 5 when 100 occupies G.

On quarter 1 of Y, work in units of 1/125 before the density factor.
If the six cylinders of 10, 30, 40, 270, 100 and 150 overlap, their
complement after adding 250 has at least 19 units, still avoiding 100.
Otherwise 100 and 150 are disjoint cylinders in G, and 270 is outside G.
"""

from collections import Counter
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def cylinder(r, m):
    return set(range(r, 125, m))


def run():
    # Permute the first digits of 10, 30, 40 and G to 0, 1, 2 and 3.
    fixed = set().union(*(cylinder(r, 5) for r in (0, 1, 2)))
    common = cylinder(3, 5)
    counts = Counter()
    for a270, a100, a150 in product(range(5), range(3, 25, 5), range(25)):
        u, v = cylinder(a100, 25), cylinder(a150, 25)
        six = fixed | cylinder(a270, 5) | u | v
        nominal = 4 * 25 + 2 * 5
        collision = len(six) < nominal
        for a250 in range(125):
            available = 125 - len(six | {a250})
            assert collision == (available >= 19)
            assert available - (125 - nominal - 1) >= 5 * collision
            if collision:
                assert len(common - u) == 20
                counts["overlap"] += 1
            else:
                assert a270 == 4 and u.isdisjoint(v)
                assert u | v <= common and len(common - u - v) == 15
                counts["distinct"] += 1
    assert counts == {"overlap": 75625, "distinct": 2500}
    print("choices", sum(counts.values()))
    for key in ("overlap", "distinct"):
        print(key, counts[key])
    print("PASS")


if __name__ == "__main__":
    run()
