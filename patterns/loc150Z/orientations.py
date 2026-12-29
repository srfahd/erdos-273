"""Check both loss implementations before binary compression."""

from itertools import product
from fractions import Fraction as Q
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from loc150Z.check import cuts, bounds
from loc150Z.confirm import saving, domain


def run():
    n = 0
    for d, z, odd in product(range(801), (0, 1), (False, True)):
        e, l = bounds(z, d, odd)
        assert (e, l, l, l) == saving(d, z, odd)
        assert 0 <= l <= e <= Q(800 - d, 1000 - d)
        for a, b, c in product((1, 3, 5, 7), (1, 3), (1, 3)):
            units = []
            for x in range(1, 8, 2):
                count = 200 * (1 + (z == 0) + (x == a) + (z == 0 and x % 4 == b))
                count += 40 * ((z == 1) + (x % 4 == c))
                count += 8 * odd
                units.append(Q(max(0, min(count, 800) - d), 1000 - d))
            units.sort()
            for k in (1, 2, 4):
                assert sum(units[:k]) >= sum((l, l, e, e)[:k])
            n += 1
    assert n == 51264
    for cut in cuts():
        grids = domain(cut)
        assert all(set(grids[z][0][0]) == {128} for z in (0, 1))
    print("orientations with caps", n)
    print("geometries", len(cuts()))
    print("PASS")


if __name__ == "__main__":
    run()
