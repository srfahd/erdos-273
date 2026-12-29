"""Physical weights and their upper prefix bounds on the retained rows."""

from fractions import Fraction as Q
from functools import cache
from itertools import product

axes = (5, 7, 11)
bits = tuple(product(range(2), repeat=3))


def cell(z, h, k, row, q, addr, g):
    # 28 is on the even half. 40 is on quarter 1.
    length = 208 + 240*(z == 0) + 200*(q == 1) + 40*(q%2 == k)
    length += 200*(z == 1 and q%2 == h) + 200*(row and z == addr)
    b = z*(1+row) + (q%2 == 0)
    c = 1+z
    widths = Q(length, 1000), Q(b, 7), Q(c, 11)
    v = tuple(a/p for a, p in zip(g, axes))
    upper = tuple(max(x, min(Q(1), a*(1-w))) for x, a, w in zip(v, g, widths))
    U, V, W = upper
    vp = max(v[1], min(Q(1), g[1] * (1 - Q(b+2-z, 7))))
    remaining = 2 + int(z == 1 and q%2 != h)
    B = max(Q(), U-remaining*v[0])*(V-vp)
    assert 0 <= B <= (U-v[0])*(V-v[1])
    if q == 1:
        assert B == 0
    values = {None: (U*V-B)*W}
    for key in bits:
        ratios = tuple(
            (u-x)/(1-x) if not flag and x < 1 else Q(1)
            for u, x, flag in zip(upper, v, key)
        )
        value = ratios[0]*ratios[1]
        if B and not any(key[:2]):
            value -= B/((1-v[0])*(1-v[1]))
        assert 0 <= value <= 1
        values[key] = value*ratios[2]
    return values


def prefixes(row):
    x, y, a, b = sorted(row, reverse=True)
    return (x+y+a+b)/4, (x+y)/2, x, x


def strips(p):
    u, v, x, _ = p
    return 2*u-v, 2*v-x, x, x


@cache
def factors(caps, z, addr, n):
    if z >= 3:
        return {}, {}
    assert 77 <= n <= 81 and addr in (-1, 0)
    g = tuple(Q(1000, 1000-d) for d in caps)
    r = n-54 if z else n-72
    inner, mean = {}, {}
    for h, k in product(range(2), repeat=2):
        rows = [[cell(z, h, k, m, q, addr, g) for q in range(4)] for m in range(2)]
        for key in (None, *bits):
            a, b = [prefixes(x[key] for x in row) for row in rows]
            assert all(x >= y for x, y in zip(a, b))
            mix = tuple(((n-r)*x+r*y)/n for x, y in zip(a, b))
            inner[key] = tuple(map(max, inner.get(key, a), a))
            mean[key] = tuple(map(max, mean.get(key, mix), mix))

    W = {}
    for key in bits:
        I, M = strips(inner[key]), strips(mean[key])
        O = tuple((n*y-27*x)/(n-27) for x, y in zip(I, M))
        assert all(0 <= t <= 1 for t in I+O)
        W[key] = I, O
    return W, (inner[None], mean[None])
