"""Simultaneous row and column deletion, keeping the old geometry for every other cut."""

from functools import cache
from math import gcd, lcm
from fractions import Fraction as Q
from close150.confirm import (
    geometry as original_geometry,
    retained as original_retained,
    up,
)


@cache
def retained(cut):
    if "-" not in cut:
        return original_retained(cut)
    pair, base = cut.split("-")
    assert pair[:2] in ("33", "35", "53", "55") and base in ("0S", "10", "11", "1S")
    flag = pair[2:]
    assert flag in ("", "J", "O", "3", "5", "3D", "5D")
    labels = set(original_retained(base))
    assert {96, 108, 192} <= labels
    if flag[:1] in ("3", "5"):
        labels.remove(192)
    return sorted(labels - {96, 108})


@cache
def geometry(cut, z, l, u):
    if "-" not in cut:
        return original_geometry(cut, z, l, u)
    pair, base = cut.split("-")
    labels = retained(cut)
    (w, j), fees = original_geometry(base, z, l, u)
    x, d = map(int, pair[:2])
    flag = pair[2:]
    assert j == 5 and len(w) >= 45
    assert tuple(sorted(w, reverse=True)) == w
    kept = tuple(v - 8 * (z == d) - 4 * (str(z) == flag[:1]) for v in w[9 * (z == x) :])
    assert min(kept) > 0
    if z < 2:
        assert kept == w
        return (w, j), {m: fees[m] for m in labels}
    costs = {}
    for m in labels:
        cells = sum(min(v, 256 // gcd(m, 256)) for v in kept[: 243 // gcd(m, 243)])
        costs[m] = min(fees[m], up(Q(cells, lcm(m, 256 * 243))))
    # 192 pays in one region only. Zero its price at forbidden destinations.
    if flag == "J" or (flag == "O" and z == d):
        costs[192] = 0
    if flag.endswith("D"):
        costs[256] = 0
    return (kept, j), costs
