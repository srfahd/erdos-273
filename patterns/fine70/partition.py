"""Check the split at 5 independently of the comparison code."""

from collections import Counter
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def overlap(whole, fine):
    used = {u for u in range(25) if u % 5 in whole}
    return 5 * len(whole) + len(fine) - len(used.union(fine))


def run():
    # The distinct digits of 10, 30 and G are 0, 1 and 2.
    counts = Counter()
    for a40, a60, a270, a100, a150 in product(
        (3, 4), (3, 4), range(5), range(25), range(25)
    ):
        even = overlap((0, 1, a60, a270), (a150,))
        odd = overlap((0, 1, a40, a270), (a100, a150))
        if even:
            counts["even"] += 1
        elif odd:
            counts["quarter"] += 1
        else:
            assert a40 == a60 and a100 != a150 and a100 % 5 == a150 % 5
            assert {0, 1, a40, a270, a150 % 5} == set(range(5))
            assert (a270 == 2) != (a150 % 5 == 2)
            counts["270" if a270 == 2 else "150"] += 1
    assert sum(counts.values()) == 12500
    for key in ("even", "quarter", "270", "150"):
        print(key, counts[key])
    print("PASS")


if __name__ == "__main__":
    run()
