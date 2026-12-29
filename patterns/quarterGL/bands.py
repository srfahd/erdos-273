"""Two strips for word 0101100, including the cost of 270 in the marked rows."""

from fractions import Fraction as Q
from functools import cache
from itertools import product

ZERO = (Q(0),) * 4


def widths(z, s, h):
    # Put 40 on quarter 0. The halves of 60 and 100 are s and h.
    return tuple(
        208 + 240 * (z == 0) + 200 * (q == 0)
        + 200 * (z == 1 and q % 2 == s) + 40 * (q % 2 == h)
        for q in range(4)
    )


@cache
def saving(d, z, address, n):
    if z in (3, 5):
        return (ZERO, ZERO), (ZERO, ZERO)
    assert z in (0, 1) and address in (-1, 0)
    assert 77 <= n <= 81 and type(d) == int and 0 <= d <= 800
    # Of the n rows left at least r use 270. Discard any further benefit.
    r = (n - 72) if z == address else 0
    prefix = ([], [])
    for s, h in product(range(2), repeat=2):
        levels = sorted(widths(z, s, h))
        base = [max(0, min(800, x) - d) for x in levels]
        plus = [max(0, min(800, x + 200) - d) for x in levels]
        prefix[0].append(base)
        prefix[1].append([(n - r) * a + r * b for a, b in zip(base, plus)])

    bands, pure = [], []
    for rows, size in zip(prefix, (1, n)):
        p, q, t = (
            Q(min(sum(row[:k]) for row in rows), size * (1000 - d))
            for k in (1, 2, 4)
        )
        bands.append(((t - q) / 2, q - p, p, p))
        pure.append((t / 4, q / 2, p, p))
    inner, mean = bands
    outer = tuple((n * y - 27 * x) / (n - 27) for x, y in zip(inner, mean))
    assert all(0 <= v <= Q(800 - d, 1000 - d) for v in inner + outer)
    return (inner, outer), tuple(pure)
