"""Reprice the two verified margins when 40 shares the digit of 70 and 210."""

from fractions import Fraction as Q
import gzip
import json
from math import ceil
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from columns1100.confirm import domain, mixed
from agree.confirm import cuts


def change(i, j, n):
    assert 0 <= i <= 248 and 306 <= j <= 310 and 77 <= n <= 81

    def loss(k):
        return Q(max(0, 1000 * k - 7 * j), 7000 - 7 * j)

    share = Q(n - 54, n)
    old = Q(23, 77) * Q(
        200000 - max(0, i - 208) * (7 * j - 2000),
        (1000 - i) * (7000 - 7 * j),
    )
    ordinary = loss(3) - loss(1)
    marked = loss(4) - loss(2)
    assert marked >= ordinary > 0
    new = Q(50, 1000 - i) * (ordinary + share * (marked - ordinary))
    # Forgo improvements. This makes the change a nonnegative debit.
    return Q(n, 486) * max(0, old - new)


def scores(stem):
    lines = (here / (stem + ".txt")).read_text().splitlines()
    assert lines[-1] == "PASS"
    d = 0 if stem == "replay" else 1
    table = {row.split()[d]: int(row.split()[-1]) for row in lines[1:-2]}
    assert len(table) == len(lines) - 3 and table.keys() == cuts()
    return table


def run():
    assert mixed[40] == (3, 0, 1, 0, 0)
    left, right = scores("replay"), scores("confirm")
    print("geometry debit first second")
    results = []
    for cut in sorted(cuts()):
        shape, _ = domain(cut)[1]
        assert shape[1] == 5 and set(shape[0]) == {128}
        cert = json.load(gzip.open(here / f"F-{cut}.gz"))
        units = sum(v for row, v in cert if row[0] == "p")
        cost = sum(
            v * change(row[3], row[4], len(shape[0]))
            for row, v in cert if row[0] == "p" and row[1] == 1
        )
        debit = ceil(cost * 10**15 / units)
        a, b = left[cut] - debit, right[cut] - debit
        assert min(a, b) > 0
        print(cut, debit, a, b)
        results.append((a, b))
    print("minima", *(min(col) for col in zip(*results)))
    print("PASS")


if __name__ == "__main__":
    run()
