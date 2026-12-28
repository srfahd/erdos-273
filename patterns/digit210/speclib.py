"""Optional integer calculation with a separate rank-one discount in the ternary direction."""

from functools import cache
from math import lcm
import sys
from loss0100.fast import c_int64, c_int, area, S, A, J, histogram, mixed, losses


@cache
def events(shape, bands):
    # Clearing n*discount instead of discount cancels the 53 or 54 outer rows.
    rows = [
        (a, b, n, n * bands[int(b == 1)][min(a, 4) - 1])
        for (a, b), (n, _) in histogram(shape, A, J).items()
    ]
    scale = lcm(*(x.denominator for _, _, _, x in rows))
    assert scale <= 2000 and sum(n for _, _, n, _ in rows) <= area
    data = []
    assert all(a >= 1 and b >= 1 for a, b, n, x in rows if n)
    for a, b, n, x in rows:
        assert 0 <= x <= n and (scale * x).denominator == 1
        data.extend((a, b, n * scale, int(x * scale)))
    return scale, (c_int64 * len(data))(*data)


from ctypes import CDLL, POINTER
from pathlib import Path

library = CDLL(str(Path(__file__).with_name("special.so")))
price = library.price
price.argtypes = [
    c_int,
    c_int,
    c_int,
    POINTER(c_int),
    c_int,
    POINTER(c_int64),
    POINTER(c_int64),
    c_int,
    c_int,
]
price.restype = c_int


def shared_price(req):
    assert req[1][1] <= 714
    engine = library.shared_price
    engine.argtypes = price.argtypes
    engine.restype = c_int
    return special(req, engine)


def special(req, engine=price):
    shape, caps, order, bands = req
    assert len(bands) == 2 and all(len(row) == 4 for row in bands)
    assert all(0 <= x <= losses(caps[0])[4] for row in bands for x in row)
    assert len(caps) == 3 and all(
        type(d) == int and 0 <= p * d <= 1000 * (p - 1)
        for p, d in zip((5, 7, 11), caps)
    )
    assert len(order) == len(mixed) and set(order) == mixed.keys()
    labels = (c_int * (5 * len(order)))(*(v for m in order for v in mixed[m]))
    scale, ev = events(shape, bands)
    totals = (c_int64 * (2 * len(order)))()
    if engine(
        *caps, labels, len(ev) // 4, ev, totals, order.index(70), order.index(210)
    ):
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
