"""Find the residue pairs admitting the full-width (6,10) comparison."""

from itertools import product
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.lift import free, fits, traits


def run():
    P = free(6, 10)
    hits = []
    assert traits(P[3]) == traits(P[5]) and traits(P[3])[0] == (8, 8, 8)
    for a, b in product(range(36), range(72)):
        Q = free(a, b)
        allowed = (
            a % 6 in (0, 1, 2, 4)
            and a % 12 != 10
            and b % 6 in (0, 1, 2, 4)
            and b % 24 != 22
            and not (a in (6, 30) and (a + b) % 36 == 0)
        )
        assert fits(P, Q) == allowed
        if not allowed:
            continue
        assert all(traits(Q[t]) == traits(P[t]) for t in (3, 4, 5))
        hits.append((a, b))
    even = sum(a % 2 == 0 for a, b in hits)
    assert len(hits) == 941 and even == 671
    print("Pairs", len(hits), "of which even at 36", even)
    print("Counts by a36", [sum(a == x for a, b in hits) for x in range(36)])
    print("PASS")


if __name__ == "__main__":
    run()
