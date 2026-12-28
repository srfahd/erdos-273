"""Exact rank-zero discounts for 0130100, using the independent mixed kernel."""

from functools import cache
from math import lcm, prod
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
sys.path.insert(0, str(here.parent / "trim162"))
from trim162.confirm import Q, P, mixed, experiment, activities, histogram, A, J

ZERO = (Q(0),) * 4


@cache
def losses(d):
    assert type(d) == int and 0 <= d <= 800
    H = tuple(Q(max(0, 200 * n - d), 1000 - d) for n in range(5))
    assert H[4] == 1 - Q(200, 1000 - d)
    return H


@cache
def discounts(d, z, depth=1, u=0, side=None, h=None, mode="common"):
    """Mean discount in each binary rank band after compression."""
    assert z in (0, 1, 3, 5) and 1 <= depth <= 3 and 0 <= u < 2 ** (depth - 1)
    assert mode in ("weak", "common", "pooled", "exact", "none")
    if mode == "none" or z >= 3:
        return ZERO
    H = losses(d)
    if mode == "exact":
        assert side in (0, 1) and h in (0, 1)
        # Each quarter has two columns modulo 16. Sort the list so
        # smaller losses occur on the innermost columns.
        f = sorted(
            H[1 + (z == 0) + (z == 0 and i % 2 == h) + (i % 4 == side)]
            for i in range(8)
            if i % 2 ** (depth - 1) == u
        )

        def mean(v):
            return sum(v, Q()) / len(v) if v else Q()

        return tuple(mean(f[a:b]) for a, b in ((4, 8), (2, 4), (1, 2), (0, 1)))

    assert depth == 1
    if mode == "weak":
        return (H[3], *ZERO[1:]) if z == 0 else ZERO
    if z == 0:
        first = H[3] if mode == "common" else (3 * H[3] - H[2]) / 2
        assert first <= (H[3] + H[4]) / 2 <= H[4]
        return first, H[2], H[2], H[2]
    return (H[1] + H[2]) / 2, H[1], H[1], H[1]


@cache
def cylinder_discount(d, z, valuation):
    """Minimum discount for a physical cylinder on a whole region.

    Use valuation 1 for a pure label with v2=1. Use 0 for an unlisted
    group without 5, or for a pure label of higher binary valuation.
    """
    assert z in (0, 1, 3, 5)
    if z >= 3:
        return Q()
    H = losses(d)
    if valuation == 1:
        return (H[2] + 3 * H[3]) / 4 if z == 0 else (3 * H[1] + H[2]) / 4
    return H[2] if z == 0 else H[1]


def high_ratio(i, gamma, discount):
    """Multiplier of the original reference mass, before high_profile."""
    ratio = prod(
        y if bit else (p - y) / (p - 1) for p, y, bit in zip(P[1:], gamma[1:], i[3:])
    )
    five = gamma[0] if i[2] else (5 - gamma[0] - 5 * discount[i[0] - 1]) / 4
    assert five >= 0
    return five * ratio


@cache
def strips(shape):
    hist = histogram(shape, A, J)
    ans = []
    for (a, b), (n, _) in hist.items():
        labels = {
            m: t[2:] for m, t in mixed.items() if m % 5 and t[0] <= a and t[1] <= b
        }
        ans.append((min(4, a) - 1, n, labels))
    return ans


def task(req):
    """Compute ceil(S * (usual increment - discounted rank-zero increment))."""
    shape, caps, order, discount = req
    assert len(discount) == 4 and all(0 <= v <= losses(caps[0])[4] for v in discount)
    ordinary = activities(shape)
    price = experiment(caps, 5, 0)
    if not any(discount):
        return price(order, ordinary)
    # A second event with labels prime to 5 contributes exactly B0,
    # because integrating the unchanged pair cost over 5 has mass one.
    # Combine the two events before rounding, using an integer scale.
    scale = lcm(*(v.denominator for v in discount))
    events = [(n * scale, active) for n, active in ordinary]
    for j, n, active in strips(shape):
        if discount[j]:
            events.append((-n * int(scale * discount[j]), active))
    gross = price(order, events)
    assert all(v >= 0 for v in gross.values())
    # ceil(ceil(scale * x) / scale) = ceil(x).
    return {m: -((-v) // scale) for m, v in gross.items()}
