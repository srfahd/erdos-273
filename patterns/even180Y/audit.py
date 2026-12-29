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
from even180Y.verify import grids, key, region1


def recompute(l, u, caps, n):
    d, e, f = (1000 - c for c in caps)
    qs = range(u, 8, 2 ** (l - 1))
    den = d * e * f
    high = Counter()
    pure = Counter()
    bits_all = tuple(product(range(2), repeat=3))

    def survivors(q, y, t, W, T):
        # Mark 180 on third T, 378 on ninth W and 198 on third t.
        a = 208 + 200 * (q % 4 == 1) + 40 * (q % 2)
        a += 200 * (q % 2 == 0 and y % 3 == T)
        b = 1 + (q == 0) + (q % 2 == 0) + (y % 3 == 0) + (y == W)
        c = 2 + int(y % 3 == t)
        A = max(1000, min(d * 5, 5000 - 5 * a))
        B = max(1000, min(e * 7, 7000 - 1000 * b))
        C = max(1000, min(f * 11, 11000 - 1000 * c))
        G = max(1000, min(e * 7, 5000 - 1000 * b))
        # Width away from G in units of gamma_5 / 5000.
        width = 1000 * (3 - int(q % 4 == 1)) - 200 * (q % 2)
        # The discount only applies at rank zero on both 5 and 7.
        extra = max(0, A - max(1000, width)) * (B - G)
        return A, B, C, extra

    # Expand all 81 placements of the three marks.
    for t, W, T in product(range(3), range(9), range(3)):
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
    assert region1(l, u, caps, n) == (high, pure)


def run():
    positions = Counter()
    jobs = set()
    for grid in grids:
        cert = json.load(gzip.open(here / f"{grid}-{key}-E.gz"))
        for row, weight in cert:
            if row[0] == "p" and row[1] == 1:
                n = 80 if grid in ("331T", "551T") else 81
                jobs.add((row[2], row[3], tuple(row[4:7]), n))
    for job in sorted(jobs):
        recompute(*job)
        positions[job[-1]] += 1
    print("checks", len(jobs))
    for n, count in sorted(positions.items()):
        print("rows", n, "checks", count)
    print("PASS")


if __name__ == "__main__":
    run()
