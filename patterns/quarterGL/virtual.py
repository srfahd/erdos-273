"""Price a three-quarter condition using two binary thresholds."""

from copy import copy
from math import lcm
import sys
from row270.sieve import (
    Q, mixed, strips, experiment, histogram, A, J,
    accelerate as regular_fast, accelerated, task as regular,
)


def average(a, b):
    return {m: (a[m]+b[m]+1)//2 for m in a}


def prices(job):
    shape, caps, order, bands, z = job
    short = {70, 210} if not z else {70}
    req = job[:-1]
    if "--fast" in sys.argv:
        gross = regular_fast(req)
        if z >= 3:
            return gross
        p = copy(accelerated(shape))
        p.labels = p.labels.copy()
        p.events = {}
        for m in short:
            assert p.labels[m][0] == 1
            p.labels[m] = (2, *p.labels[m][1:])
        delta = dict(zip((5, 7, 11), caps))
        old = accelerated(shape).prices(None, delta, 0, order)
        new = p.prices(None, delta, 0, order)
        # All strip deductions depend only on the list prime to five.
        ans = {m: gross[m] + (new[m]-old[m]+1)//2 for m in order}
        assert all(x >= 0 for x in ans.values())
        return ans
    if "--signed" in sys.argv:
        from all270.signed import task
        full = task(req)
        if z >= 3:
            return full
        return average(full, signed(req, short))

    if z >= 3:
        return regular(req)
    # Evaluate both halves of binary rank one in a single event list.
    scale = lcm(*(x.denominator for line in bands for x in line))
    events = []
    for (a, b), (n, _) in histogram(shape, A, J).items():
        full = {m: t[2:] for m, t in mixed.items() if t[0] <= a and t[1] <= b}
        if a == 1:
            events.append((n*scale, full))
            events.append((n*scale, {m: t for m, t in full.items() if m not in short}))
        else:
            events.append((2*n*scale, full))
    for b, a, n, active in strips(shape):
        if bands[b][a]:
            events.append((-2*n*int(bands[b][a]*scale), active))
    gross = experiment(caps, 5, 0)(order, events)
    assert all(v >= 0 for v in gross.values())
    return {m: -((-v)//(2*scale)) for m, v in gross.items()}


def signed(req, short):
    from all270.signed import c_int64, c_int, price, area, S, events, losses
    shape, caps, order, bands = req
    assert len(bands) == 2 and all(len(row) == 4 for row in bands)
    assert all(0 <= x <= losses(caps[0])[4] for row in bands for x in row)
    assert len(caps) == 3 and all(
        type(d) == int and 0 <= p * d <= 1000 * (p - 1)
        for p, d in zip((5, 7, 11), caps)
    )
    assert len(order) == len(mixed) and set(order) == mixed.keys()
    labels = (c_int * (5 * len(order)))(*(v for m in order for v in mixed[m]))
    for m in short:
        slot = 5 * order.index(m)
        assert labels[slot] == 1
        labels[slot] = 2
    scale, ev = events(shape, bands)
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
