"""Enumerate the two single violations, including the case of two absent classes."""

from pathlib import Path
import sys
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from chain270Z.audit import compare
from lifts396Z.audit import next_frontier


if __name__ == "__main__":
    counts, left, _ = next_frontier()
    tested = set()
    for path in here.glob("*.gz"):
        c, tag, m = path.stem.split("-")
        assert tag in left[c] and m in ("112", "196")
        tested.add((c, tag, int(m)))
    passed = hits = 0
    for c, tags in sorted(left.items()):
        for tag in tags:
            for a, b in product((0, 3), repeat=2):
                k = sum(z == 3 and (c, tag, m) in tested
                        for z, m in ((a, 112), (b, 196)))
                assert k == (a == 3) + (b == 3)
                hits += counts[c] * k
                passed += counts[c] * (k == 0)
    print("including both parities", 4 * passed, "applications", hits, "left", passed)
    assert (passed, hits) == (2974, 11896)
    compare(here)
    print("PASS")
