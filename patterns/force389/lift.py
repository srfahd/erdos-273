"""Enumerate the 1,006 pairs preserving whole tests and the two full odd regions."""

from pathlib import Path
from itertools import product, permutations
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.lift import free, test


def run():
    P = free(10, 34)
    hits = swap = 0
    for a, b in product(range(36), range(72)):
        Q = free(a, b)
        good = all(r % 6 in (0, 1, 2, 4) and r not in (6, 30) for r in (a, b)) and not (
            a % 12 == 10 and b % 24 == 22 and (a - b) % 9 != 0
        )
        direct = Q[3:] == P[3:] and all(test(P[j], Q[j]) for j in (0, 1, 2))
        matched = Q[3:] == P[3:] and any(
            all(test(P[i], Q[j]) for i, j in enumerate(perm))
            for perm in permutations((0, 1, 2))
        )
        assert matched == good, (a, b, good, matched)
        hits += matched
        swap += matched and not direct
        if good:
            assert direct == (b not in (42, 66))
    assert hits == 1006 and swap == 44
    print("Pairs", hits, "of which requiring an exchange of the even regions", swap)
    print("PASS")


if __name__ == "__main__":
    run()
