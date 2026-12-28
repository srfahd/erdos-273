"""Verify the exchanges with 420 and 630 on the common period 1260."""

from collections import Counter
from itertools import product
from math import isqrt, lcm

if not __debug__:
    raise RuntimeError("Enable assertions")


def classes(points, m):
    return {frozenset(x for x in points if x % m == a) for a in {x % m for x in points}}


def check(a):
    points = tuple(range(a, 1260, 210))
    halves = classes(points, 420)
    thirds = classes(points, 630)
    assert halves == classes(points, 4) and len(halves) == 2
    assert thirds == classes(points, 9) and len(thirds) == 3
    assert all(len(h & t) == 1 for h, t in product(halves, thirds))
    # Fixing the 7-digit for 126 and the 5-digit for 180 leaves
    # a third for 126 and a half of a third for 180.
    assert classes(points, 126) == thirds
    assert classes(points, 180) == {h & t for h, t in product(halves, thirds)}
    survivors = Counter()
    for mask in range(64):
        gaps = {x for i, x in enumerate(points) if mask & (1 << i)}
        covered = any(gaps <= h | t for h, t in product(halves, thirds))
        assert covered == any(len(gaps & h) < 2 for h in halves)
        if not covered:
            assert len(gaps) >= 4
            for t, cell in product(thirds, classes(points, 180)):
                if not cell & t:
                    assert gaps & (t | cell)
            survivors[len(gaps)] += 1
    return survivors


if __name__ == "__main__":
    assert lcm(420, 630) == 1260
    assert all(p % q for p in (421, 631) for q in range(2, isqrt(p) + 1))
    counts = Counter()
    for a in range(210):
        counts.update(check(a))
    print("placements", 210, "subsets", 210 * 64)
    print("surviving sizes", sorted(counts.items()))
    print("PASS")
