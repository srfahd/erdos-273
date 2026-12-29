"""Reprice the odd half of 180 on the signed F comparisons in 1110Y."""

from fractions import Fraction as Q
import gzip
from itertools import product
import json
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

folder = Path(__file__).resolve().parents[1] / "digit1110Y"
grids = ("333D", "555D", "330T", "331T", "333T", "335T", "551T", "553T", "555T")


def revised(g, flags, old, size):
    cert = json.load(gzip.open(folder / f"{g}-1110Y-{flags}.gz"))
    tests = [(r, v) for r, v in cert if r[0] == "p"]
    assert size == len(tests) and all(v > 0 for r, v in tests)
    weight = sum(v for r, v in tests)

    def coefficient(q, max_level):
        return sum(
            Q(v, 24 * 81 * (1000 - row[4]))
            for row, v in tests
            if row[1] == 0
            and row[2] <= max_level
            and q % 2 ** (row[2] - 1) == row[3]
        )

    n = 80 if g == "330T" else 81
    b1, b3 = coefficient(1, 3), coefficient(3, 3)
    remove = 88 * 9 * coefficient(1, 2) if n == 81 else 0
    add = (n - 54) * min(200 * b1, 88 * b1 + 80 * b3)
    return old + ((add - remove) * 10**15 // weight)


def run():
    output = (folder / "replay.txt").read_text().splitlines()
    assert output[-1] == "PASS"
    margins = {}
    for line in output:
        fields = line.split()
        if len(fields) != 6 or fields[2] != "F":
            continue
        g, flags, _, tests, double, old = fields
        assert (g, flags) not in margins and int(old) < 0
        new = revised(g, flags, int(old), int(tests))
        assert new > 0
        margins[g, flags] = new
        print(g, flags, old, new)
    assert set(margins) == set(product(grids, ("ELL", "ELS", "ESL", "ESS")))
    print("comparisons", len(margins), "minimum", min(margins.values()))
    print("PASS")


if __name__ == "__main__":
    run()
