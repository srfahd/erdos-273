"""Independent expansion with integer survival numerators for the new physical widths in 1110Y."""

from collections import Counter
from fractions import Fraction as Q
import gzip
import json
from itertools import product
from pathlib import Path
import sys

from math import prod

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from next180Y.verify import Placement, cases, region0, region1


def recompute(z, l, u, caps, q336, n, reg, third, r):
    d, e, f = (1000 - c for c in caps)
    qs = range(u, 8, 2 ** (l - 1))
    den = d * e * f
    high = Counter()
    pure = Counter()
    bits_all = tuple(product(range(2), repeat=3))

    def count(q, y, T):
        a = 208 + 200 * (q % 4 == 1) + 40 * (q % 2)
        if z == 0:
            a += 240 + 200 * (q % 2) + 200 * (y == 0) + 8 * (r == 0)
        if z == reg and q % 2 == reg and y % 3 == T:
            a += 200
        return a

    # Compare every third in R1 and both disjoint thirds in R0 with
    # the representative in the mixed discounts and ordinary excess.
    br = Placement(-1, reg, reg, third, -1, -1, r)
    mixed, excess = br.loss(z, l, u, caps[0], n)
    for T in (range(3) if z == 1 else (1, 2) if third else (0,)):
        table = [[count(q, y, T) for q in qs] for y in range(9)]
        exp = Q(
            sum(sorted([sum(max(0, v - 1000) for v in row) for row in table] * 9)[:n]),
            len(qs) * d * n,
        )
        assert exp == excess
        rows = [sorted(max(0, min(800, a) - caps[0]) for a in row) for row in table]
        for i in range(l, 5):
            w = 2 ** (4 - i)
            sums = sorted([sum(row[w // 2 : w]) for row in rows] * 9)[:n]
            assert mixed[0][i - 1] == Q(sums[0], max(1, w // 2) * d)
            assert mixed[1][i - 1] == Q(sum(sums[27:]), (n - 27) * max(1, w // 2) * d)

    def survivors(q, y, t, W, T):
        a = count(q, y, T)
        b = (q == 0) + (q % 2 == 0) + z * ((q == q336) + 1 + (y % 3 == 0) + (y == W))
        c = 1 + z + int(z == 1 and y % 3 == t)
        A = max(1000, min(d * 5, 5000 - 5 * a))
        B = max(1000, min(e * 7, 7000 - 1000 * b))
        C = max(1000, min(f * 11, 11000 - 1000 * c))
        G = max(1000, min(e * 7, 6000 - 1000 * b - 1000 * z))
        # Width away from G in units of gamma_5 / 5000.
        width = 1000 * (2 + z - int(q % 4 == 1)) - 200 * (1 - z + q % 2)
        if z == reg == 0 and q % 2 == 0 and y % 3 == T:
            width = 1000
        # The discount only applies at rank zero on both 5 and 7.
        extra = max(0, A - max(1000, width)) * (B - G)
        return A, B, C, extra

    # In R1 expand all 81 choices for 198, 378 and the third of 180.
    # The third does not affect the R1 calculation if 180 belongs to R0.
    for t, W, T in product(
        range(3 if z else 1),
        range(9 if z else 1),
        range(3) if z else (1, 2) if third else (0,),
    ):
        rows = [[survivors(q, y, t, W, T) for q in qs] for y in range(9)]
        for bits in bits_all + (None,):
            # None indexes the pure bound, with no rank decomposition.
            def value(r):
                A, B, C, E = r
                if bits is None:
                    return (A * B - E) * C
                i, j, k = bits
                a, b, c = (1000 if bit else a - 1000 for bit, a in zip(bits, r))
                return (a * b - E * int(not i and not j)) * c

            sc = den * (
                385
                if bits is None
                else prod(1 if i else p - 1 for i, p in zip(bits, (5, 7, 11)))
            )
            lists = [sorted(map(value, row), reverse=True) for row in rows]
            for a in range(1 if bits is None else l, 5):
                w = 2 ** (4 - max(a, l))
                left = 0 if bits is None else w // 2
                dst = pure if bits is None else high
                key = (a,) if bits is None else (a, bits)
                vals = sorted([sum(r[left:w]) for r in lists] * 9)[-n:]
                cut = n if bits is None else n - 27
                dst[key + (False,)] = max(
                    dst[key + (False,)], Q(vals[-1], (w - left) * sc)
                )
                dst[key + (True,)] = max(
                    dst[key + (True,)], Q(sum(vals[:cut]), (w - left) * sc * cut)
                )
    if z:
        assert region1(l, u, caps, n, reg, q336) == (high, pure)
    else:
        assert n == 81 and region0(l, u, caps, n, reg, third, r) == (high, pure)


def run():
    positions = Counter()
    jobs = set()
    files = set()
    comparisons = 0
    for grid in ("551T", "553T", "333D", "555D", "333T"):
        for flags, code, r, octant, name in cases(grid):
            comparisons += 1
            files.add(name)
            for row, weight in json.load(gzip.open(here / (name + ".gz"))):
                if row[0] != "p" or row[1] > 1:
                    continue
                z, l, u = row[1:4]
                n = 81 - (grid == "551T" and z == 1)
                reg, half, t = map(int, code)
                assert reg == half and (not reg or t == 0)
                jobs.add((z, l, u, tuple(row[4:7]), octant, n, reg, t, r))
    assert len(files) == 61 and comparisons == 88
    print("files", len(files), "comparisons", comparisons)
    for job in sorted(jobs):
        recompute(*job)
        positions[job[0], job[5]] += 1
    print("checks", len(jobs))
    for (z, n), count in sorted(positions.items()):
        print("region", z, "rows", n, "checks", count)
    print("PASS")


if __name__ == "__main__":
    run()
