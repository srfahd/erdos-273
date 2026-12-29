"""Independent expansion with integer survival numerators for the final 331T comparisons."""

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
from even1111T.extra import Case, widths


def recompute(z, l, u, caps, q336, col):
    d, e, f = (1000 - c for c in caps)
    qs = range(u, 8, 2 ** (l - 1))
    den = d * e * f
    high = Counter()
    pure = Counter()
    bits_all = tuple(product(range(2), repeat=3))

    def count(q, y, X):
        # The third of 180 is zero in R0. The ninth of 270 is X in R1.
        a = 208 + 240 * (z == 0) + 200 * (q % 4 == 1) + 40 * (q % 2)
        a += 200 * (z == 0 and q % 2 == 1) + 200 * (z == 1 and y == X)
        a += 200 * (z == 0 and q % 2 == 0 and y % 3 == 0)
        a += 8 * (z == 0 and col is not None) + 40 * (q == col)
        assert a <= 936
        return a

    def survivors(q, y, X, t, W):
        # Mark 28, 112 and, in R1, 42, 126, 336 and 378 at 7.
        b = (q == 0) + (q % 2 == 0)
        b += z * (1 + (y % 3 == 0) + (q == q336) + (y == W))
        # At 11 mark 22, 66 and 198.
        c = 1 + z + int(z == 1 and y % 3 == t)
        a = count(q, y, X)
        A = max(1000, min(d * 5, 5000 - 5 * a))
        B = max(1000, min(e * 7, 7000 - 1000 * b))
        C = max(1000, min(f * 11, 11000 - 1000 * c))
        G = max(1000, min(e * 7, 6000 - 1000 * b - 1000 * z))
        # Width away from G in units of gamma_5 / 5000.
        width = 1000 * (2 + z - int(q % 4 == 1))
        width -= 200 * (1 - z + q % 2)
        if z == 0 and q % 2 == 0 and y % 3 == 0:
            width = 1000
        # The discount only applies at rank zero on both 5 and 7.
        extra = max(0, A - max(1000, width)) * (B - G)
        return A, B, C, extra

    losses = [
        sorted(max(0, min(800, count(q, y, 0)) - caps[0]) for q in qs) for y in range(9)
    ]
    n = 81 - z
    mark = Case(-1, 0, 0, 0, q336, "F", col)
    bands, excess = mark.loss(z, l, u, caps[0], n)
    assert not excess
    for a in range(l, 5):
        w = 2 ** (4 - a)
        scale = (w - w // 2) * d
        actual = sorted([sum(r[w // 2 : w]) for r in losses] * 9)[:n]
        assert bands[0][a - 1] == Q(actual[0], scale)
        assert bands[1][a - 1] == Q(sum(actual[27:]), scale * (n - 27))

    # Visit all 243 triples of physical placements in R1.
    for X, t, W in product(
        range(9 if z else 1), range(3 if z else 1), range(9 if z else 1)
    ):
        rows = [[survivors(q, y, X, t, W) for q in qs] for y in range(9)]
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
    assert widths(
        z, l, u, "1111", caps, n, keep70=True, boost=True, align112=True, physical=mark
    ) == (high, pure)


def run():
    positions = Counter()
    paths = set()
    for q336, col in product(range(0, 8, 2), (None, *range(-1, 8))):
        ref = "out" if col is None else str(col if col <= 4 else col - 4)
        path = here / "extra" / "331T" / f"{q336 % 4 if q336 == 6 else q336}-{ref}.gz"
        paths.add(path)
        cert = json.load(gzip.open(path))
        for z in (0, 1):
            # One cap triple per represented region in each comparison.
            row = next((r for r, v in cert if r[0] == "p" and r[1] == z), None)
            if row:
                recompute(z, row[2], row[3], tuple(row[4:7]), q336, col)
                positions[z] += 1
    assert len(paths) == 21 and positions == Counter({0: 40, 1: 40})
    print("files", len(paths), "region 0", positions[0], "region 1", positions[1])
    print("PASS")


if __name__ == "__main__":
    run()
