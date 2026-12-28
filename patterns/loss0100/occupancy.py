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
def discounts(d, z, sixty=0, extra150=False):
    """Mean discount in each binary rank band after compression."""
    assert z in (0, 1, 3, 5) and sixty in (0, 1)
    if z >= 3:
        return ZERO
    H = losses(d)
    if extra150 and z == 0:
        # Saturation at alpha_0 can spoil convexity between t=3 and t=4.
        H = tuple(min(H[4], Q(max(0, 200 * n + 40 - d), 1000 - d)) for n in range(5))
    j = 2 - z
    if z == sixty:
        first = (3 * H[j + 1] - H[j]) / 2
        first = min(first, (H[j + 1] + H[j + 2]) / 2)
    else:
        first = (H[j + 1] + H[j]) / 2
    return first, H[j], H[j], H[j]


@cache
def cylinder_discount(d, z, valuation, sixty=0, extra150=False):
    """Use the physical mean at valuation one, the minimum otherwise."""
    outer, inner, _, _ = discounts(d, z, sixty, extra150)
    return (outer + inner) / 2 if valuation == 1 else inner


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
