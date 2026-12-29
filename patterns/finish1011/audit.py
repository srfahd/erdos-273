"""Independent expansion with integer survival numerators under the four digit exclusions."""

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
from finish1011.verify import bands


def recompute(z, l, u, caps):
    d, e, f = (1000 - c for c in caps)
    qs = range(u, 8, 2 ** (l - 1))
    den = d * e * f
    high = Counter()
    pure = Counter()
    bits_all = tuple(product(range(2), repeat=3))

    def survivors(q, y, X, t):
        # Singleton lengths at 5 in thousandths. 180 is on the first
        # third of region 0, on odd q. The ninth X of 270 is in region 1.
        count = 208 + 240 * (z == 0) + 200 * (q % 4 == 1) + 40 * (q % 2)
        count += (
            200 * (z == 0 and q % 2 == 0)
            + 200 * (z == 1 and y == X)
            + 200 * (z == 0 and q % 2 == 1 and y % 3 == 0)
        )
        # At 7 mark 112, 28, 42 and 126. At 11 mark 22, 66 and 198.
        b = (q == 0) + (q % 2 == 0) + z * (1 + (y % 3 == 0))
        c = 1 + z + int(z == 1 and y % 3 == t)
        A = max(1000, min(d * 5, 5000 - 5 * count))
        B = max(1000, min(e * 7, 7000 - 1000 * b))
        C = max(1000, min(f * 11, 11000 - 1000 * c))
        G = max(1000, min(e * 7, 6000 - 1000 * b - 1000 * z))
        # Width away from G in units of gamma_5 / 5000.
        width = 1000 * (2 + z - int(q % 4 == 1) - int(z == q % 2 == 0)) - 200 * (
            2 - z
        ) * (q % 2)
        # The discount only applies at rank zero on both 5 and 7.
        extra = max(0, A - max(1000, width)) * (B - G)
        return A, B, C, extra

    for X, t in product(range(9 if z else 1), range(3 if z else 1)):
        rows = [[survivors(q, y, X, t) for q in qs] for y in range(9)]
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
                vals = sorted(sum(r[left:w]) for r in lists)
                # The outer ternary strip has length 54, or six ninths.
                cut = 9 if bits is None else 6
                dst[key + (False,)] = max(
                    dst[key + (False,)], Q(vals[-1], (w - left) * sc)
                )
                dst[key + (True,)] = max(
                    dst[key + (True,)], Q(sum(vals[:cut]), (w - left) * sc * cut)
                )
    return high, pure


def run():
    paths = {
        here / g / ("E" + b + c + ".gz")
        for g, b, c in product(("333T", "555T"), "LS", "LS")
    }
    assert paths == set(here.glob("*/*.gz"))
    cases = set()
    for path in sorted(paths):
        cert = json.load(gzip.open(path))
        for row, v in cert:
            if row[0] == "p" and row[1] < 2:
                cases.add((*row[1:4], tuple(row[4:7])))
    assert {t[0] for t in cases} == {0, 1}
    for job in sorted(cases):
        assert recompute(*job) == bands(*job), job
    print(
        "files",
        len(paths),
        "width checks",
        len(cases),
        "region 0",
        sum(t[0] == 0 for t in cases),
        "region 1",
        sum(t[0] == 1 for t in cases),
    )
    print("PASS")


if __name__ == "__main__":
    run()
