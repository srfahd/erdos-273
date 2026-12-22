"""Invert the same one-sided test by binary search in the null term."""

from pathlib import Path
from fractions import Fraction as F
import sys
import test_rows as run


def upper(table, scorepath, batches):
    run.evaluate(table, scorepath, batches)
    goal = 10**90 * (1 << run.LEVEL)
    values = [int(line.split()[1]) for line in Path(scorepath).read_text().splitlines()]

    def product(k):
        v = 10**90
        for y in values:
            v = v * (run.UNIT + k - y) // run.UNIT
        return v

    lo = 0
    hi = int(((run.LIMIT * run.S - table.error) / table.bound) * run.UNIT)
    if product(hi) < goal:
        print("No endpoint below the specified threshold")
        return
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if product(mid) >= goal:
            hi = mid
        else:
            lo = mid
    assert product(lo) < goal <= product(hi)
    u = F(table.error * run.UNIT + table.bound * hi, run.UNIT * run.S)
    print("first crossing", hi, "confidence endpoint", u)
    print(
        "upper endpoint rounded up",
        run.ceil(u.numerator * 10**9, u.denominator),
        "/",
        10**9,
    )


if __name__ == "__main__":
    if sys.argv[1:] != ["replay", "draws.bin", "second.bin"]:
        raise ValueError("use replay draws.bin second.bin")
    run.main(upper)
