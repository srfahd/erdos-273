"""Audit the remaining locations, binary orientations and reserved overlap."""

from collections import Counter
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from lifts396Z.audit import next_frontier


def inventory():
    sizes, remaining, where396 = next_frontier()
    bits = tuple(map("".join, product("01", repeat=3)))
    needed = {(cut, t, b) for cut, ts in remaining.items() for t in ts for b in bits}
    extra = {(cut, "100", b) for cut in ("333T", "555T") for b in bits}
    covered = set()
    files = Counter()
    for path in sorted(here.glob("*.gz")):
        cut, t, b = path.stem.split("-")
        assert t in ("000", "010", "100", "101", "10J") and b in bits
        files[t] += 1
        for tag in ("100", "101") if t == "10J" else (t,):
            item = cut, tag, b
            assert item not in covered, item
            covered.add(item)
    assert covered == needed | extra, (
        sorted(needed - covered),
        sorted(covered - needed - extra),
    )
    assert files == {"000": 248, "010": 168, "100": 2, "101": 138, "10J": 14}
    print("files", sorted(files.items()), sum(files.values()))
    print("orientations required", len(needed), "additional", len(extra))
    assignments = Counter()
    lifts = Counter()
    for cut in sorted(remaining):
        print(cut, sizes[cut], *sorted(remaining[cut]))
        for tag in remaining[cut]:
            assignments[tag] += sizes[cut]
            lifts[tag] += sizes[cut] * len(where396[cut, tag])
    assert assignments == {"000": 1640, "010": 734, "101": 600}
    assert lifts == {"000": 6560, "010": 734, "101": 2400}
    print("assignments", sorted(assignments.items()), sum(assignments.values()))
    print("including 396", sorted(lifts.items()), sum(lifts.values()))


def overlap():
    # Keep whole first digits. Finer cylinders may be taken disjoint
    # when computing a lower bound for their overlap.
    checked = 0
    for d, retained in ((48, 29), (88, 74)):
        assert 8 * (d - retained) == 200 - d
        for u, v, w, t, x, y, z in product(range(5), repeat=7):
            # Normalize 10 to digit zero. Other whole labels are
            # 30, 40, 60, 270 in that order. Fine labels are 100,150,250.
            fine = ((d - 48, x), (40, y), (8, z))
            all_five = (0, u, v, w, t)
            unmarked = (0, u, v, w)
            other = (0, u, w, t)

            def loss(big):
                digits = set(big)
                return 200 * (len(big) - len(digits)) + sum(
                    a for a, r in fine if r in digits
                )

            # Credit numerators use the common denominator 8d.
            n = 8 * d
            if len(set(all_five)) < 5:
                i, j, k = 200 * n, 0, 0
            else:
                a = sum(s for s, r in fine if r == v)
                i, j, k = d * n, (200 - d) * a, (d - a) * n
            assert 0 <= i <= n * min(200 + d, loss(all_five))
            assert 0 <= j <= n * min(d - retained, loss(unmarked))
            assert 0 <= k <= n * min(d, loss(other))
            # For nonnegative weights A,B, the two linear forms
            # meet at B/A=(200-d)/d. Check both endpoints and the join.
            assert i + 8 * j >= n * d and (i + 8 * j) * d + k * (200 - d) >= 200 * n * d
            checked += 1
    print("overlap checks", checked)


if __name__ == "__main__":
    inventory()
    overlap()
    print("PASS")
