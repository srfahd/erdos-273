"""Check the exchanges on the two grids of private residues, without a solver."""

from collections import Counter
from itertools import permutations, product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from trim88.exchange import audit


def classify(points):
    if any(
        all(x == a or y == b for x, y in points)
        for a, b in product(range(3), range(4))
    ):
        return "cross"
    if any(
        all((i, j) in points for i, j in enumerate(cols))
        for cols in permutations(range(4), 3)
    ):
        return "matching"
    for axis, key in enumerate(("rows", "columns")):
        counts = Counter(pair[axis] for pair in points)
        if len(counts) == 2 and min(counts.values()) >= 2:
            return key
    raise AssertionError(points)


if __name__ == "__main__":
    for c in (1, 2):
        audit(c)

    # In a class a modulo 60 write x = a + 60t. The two lifts are
    # determined by t modulo 3 and modulo 4 respectively.
    cells = [(t % 3, t % 4) for t in range(12)]
    assert len(set(cells)) == 12
    outcomes = Counter()
    minima = {}
    for mask in range(1 << 12):
        points = {p for i, p in enumerate(cells) if (mask >> i) & 1}
        key = classify(points)
        outcomes[key] += 1
        minima[key] = min(minima.get(key, 13), len(points))
    for k in ("cross", "matching", "rows", "columns"):
        print(k, outcomes[k], "minimum size", minima[k])
    assert minima == {"cross": 0, "matching": 3, "rows": 4, "columns": 4}
    print("PASS")
