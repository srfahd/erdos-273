"""Exhaust all remaining triples and the four placements of 396."""

from pathlib import Path
import sys
from collections import Counter

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from chain270Z.audit import frontier, totals, compare


def next_frontier():
    counts, left = frontier()
    free = {(c, tag): set("0135") for c, tags in left.items() for tag in tags}
    for path in sorted(here.glob("*.gz")):
        c, suffix = path.stem.split("-")
        tag, dest = suffix[:3], suffix[3:]
        assert dest in ("0", "1", "S")
        for z in ("35" if dest == "S" else dest):
            free[c, tag].remove(z)
    for (c, tag), allowed in free.items():
        expected = {"100": "", "010": "0", "000": "0135", "101": "0135"}[tag]
        assert allowed == set(expected)
        if not allowed:
            left[c].remove(tag)
    return counts, left, free


if __name__ == "__main__":
    counts, left, free = next_frontier()
    assert totals(counts, left) == {"000": 1640, "010": 734, "101": 600}
    numbers = Counter()
    for (c, tag), allowed in free.items():
        numbers[tag] += counts[c] * len(allowed)
    print("including 396", sorted(numbers.items()), sum(numbers.values()))
    assert sum(numbers.values()) == 9694
    compare(here)
    print("PASS")
