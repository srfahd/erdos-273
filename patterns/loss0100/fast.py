"""Optional exact accelerator for occupancy.task. See fast.cpp for the build command."""

from ctypes import CDLL, c_int, c_int64, POINTER
from functools import cache
from pathlib import Path
from math import lcm
import sys
from loss0100.occupancy import losses, histogram, mixed, A, J
from kernel import depth, S, area

if not __debug__:
    raise RuntimeError("Enable assertions")
assert (A, J, depth, len(mixed)) == (15, 9, [7, 6, 5], 517)
assert {(i, j) for a, b, k, i, j in mixed.values() if i and j} == {
    (i, j) for i in (1, 2, 3) for j in (1, 2, 3)
}
price = CDLL(str(Path(__file__).with_name("prices5.so"))).price
price.argtypes = [
    c_int,
    c_int,
    c_int,
    POINTER(c_int),
    c_int,
    POINTER(c_int64),
    POINTER(c_int64),
]
price.restype = c_int


@cache
def events(shape, discount):
    scale = lcm(*(x.denominator for x in discount))
    assert scale <= 2000
    data = []
    for (a, b), (n, _) in histogram(shape, A, J).items():
        data.extend((a, b, n * scale, n * int(scale * discount[min(a, 4) - 1])))
    assert all(n >= 0 for n in data[2::4]) and sum(data[2::4]) <= area * scale
    return scale, (c_int64 * len(data))(*data)


def task(req):
    shape, caps, order, discount = req
    assert len(discount) == 4 and all(0 <= x <= losses(caps[0])[4] for x in discount)
    assert all(
        type(d) == int and 0 <= p * d <= 1000 * (p - 1)
        for p, d in zip((5, 7, 11), caps)
    )
    assert len(caps) == 3 and len(order) == len(mixed) and set(order) == mixed.keys()
    labels = (c_int * (5 * len(order)))(*(v for m in order for v in mixed[m]))
    scale, ev = events(shape, discount)
    totals = (c_int64 * (2 * len(order)))()
    if price(*caps, labels, len(ev) // 4, ev, totals):
        raise ArithmeticError
    D = area * scale * 78125 * 117649 * 161051
    for d in caps:
        D *= 1000 - d
    raw = bytes(totals)
    ans = {}
    for i, m in enumerate(order):
        val = int.from_bytes(raw[i * 16 : i * 16 + 16], sys.byteorder, signed=True)
        assert val >= 0
        ans[m] = (val * S + D - 1) // D
    return ans
