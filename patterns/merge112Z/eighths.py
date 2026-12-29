"""Refine the two outer quarters into an eighth and three eighths."""
from fractions import Fraction as Q
from functools import cache
from itertools import product
from chain270Z.bands import saving, widths


@cache
def split(d, z, addr, n):
    bands, _ = saving(d, z, addr, n)
    if z >= 3:
        return bands, bands
    r = n - 72 if addr == z else 0
    q = 1000 - d
    strip = []
    for count, marked in ((1, 0), (n, r)):
        rows = []
        for s, h in product(range(2), repeat=2):
            levels = sorted(widths(z, s, h))
            baseline = [max(0, min(800, x) - d) for x in levels]
            plus = [max(0, min(800, x + 200) - d) for x in levels]
            row = [Q((count - marked) * a + marked * b, count * q)
                   for a, b in zip(baseline, plus) for _ in range(2)]
            rows.append(row)
        p, t, b = [min(sum(row[:k]) for row in rows) for k in (4, 5, 8)]
        strip.append((t - p, (b - t) / 3))
    inner, mean = strip
    outer = tuple((n * y - 27 * x) / (n - 27) for x, y in zip(inner, mean))
    assert all(v >= 0 for v in inner + outer)

    def adjust(h):
        return tuple((Q(min(800 - d, row[h] * q // 1), q), *band[1:])
                     for row, band in zip((inner, outer), bands))
    return adjust(0), adjust(1)
