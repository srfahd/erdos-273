"""Audit the residual placements P and C after locating 150 and 210."""

from collections import Counter
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from locate210.audit import partition, reconcile, regions


def main():
    _, deferred = partition()
    excluded, remaining = Counter(), Counter()
    for (cut, branch), n in deferred.items():
        if branch == "C":
            for y in regions:
                if y == 0:
                    excluded["G-" + cut] += n
                else:
                    remaining["C"] += n
        if branch == "P":
            for a, b, c, d, e in product(regions, repeat=5):
                if a != 1:
                    tag = "X"
                elif b != 1:
                    tag = "R"
                elif c != 1:
                    tag = "K"
                elif d != 1:
                    tag = "Z"
                elif e >= 3:
                    tag = "H"
                else:
                    remaining["P"] += n
                    continue
                excluded[tag + "-" + cut] += n
    assert remaining == {"P": 1892 * 2, "C": 2048 * 3}
    assert sum(excluded.values()) + sum(remaining.values()) == 1892 * 1024 + 2048 * 4
    print("excluded extensions", sum(excluded.values()))
    print("deferred P", remaining["P"], "deferred C", remaining["C"])
    reconcile(here, excluded)
    print("PASS")


if __name__ == "__main__":
    main()
