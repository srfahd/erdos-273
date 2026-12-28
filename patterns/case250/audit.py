"""Enumerate the six additional labels in case C."""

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
        if branch != "C":
            continue
        addresses = product((1, 3, 5), regions, regions, (0, 3), regions, regions)
        for a, b, c, d, e, f in addresses:
            if b != 1:
                tag = "R"
            elif c >= 3:
                tag = "H"
            elif d:
                tag = "L"
            elif a != 1:
                tag = "X"
            elif e != 1:
                tag = "K"
            elif f != 1:
                tag = "Z"
            else:
                remaining[c] += n
                continue
            excluded[tag + "-" + cut] += n
    assert remaining == {0: 2048, 1: 2048}
    assert sum(excluded.values()) + sum(remaining.values()) == 6144 * 4**4 * 2
    print("excluded extensions", sum(excluded.values()))
    print("deferred C", sum(remaining.values()))
    reconcile(here, excluded)
    print("PASS")


if __name__ == "__main__":
    main()
