"""Charge the unlisted 11-smooth tail by its two coordinate depths."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import gcd


@cache
def groups():
    # Import the same residual series used by the base verifier.
    from kernel import smooth, tail

    rest = Counter(tail)
    charges = Counter()
    for n, (a, b, _, _, _) in smooth():
        if n <= 10**6 or pow(2, n, n + 1) != 1:
            continue
        assert n <= 10**11 and a >= 1
        g = gcd(n, 385)
        key = min(a, 8), min(b, 5), g
        charges[key] += Q(1, n)
        rest[int(b > 0), g] -= Q(1, n)
    assert len(charges) == 303 and min(rest.values()) >= 0
    return charges, rest


@cache
def factor(shape, a, b):
    widths, j = shape
    assert j == 5 and all(0 < w <= 128 for w in widths)
    assert tuple(sorted(widths, reverse=True)) == widths
    x, y = 256 >> a, 243 // 3**b
    return Q(sum(min(x, w) for w in widths[:y]), x * y)


def saving(cut, R, geometry, positions):
    """Difference between the two charges for the finite part of the tail."""
    charges, _ = groups()
    shapes = {pos: geometry(cut, *pos)[0] for pos, g in R}

    @cache
    def cost(a, b, g):
        t = 2 ** min(3, a) * 3 ** int(b > 0)
        return max(
            sum(
                R[pos, g] * factor(shapes[pos], a, b)
                for pos in positions(t, r)
                if pos in shapes
            )
            for r in range(t)
        )

    @cache
    def old(j, g):
        t = 8 * 3**j
        return max(sum(R[pos, g] for pos in positions(t, r)) for r in range(t))

    ans = Q()
    for (a, b, g), mass in charges.items():
        delta = old(int(b > 0), g) - cost(a, b, g)
        assert delta >= 0
        ans += delta * mass
    return ans
