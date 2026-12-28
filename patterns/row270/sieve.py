"""Loss at five with either orientation of 60 and a specified ternary destination for 270."""

from functools import cache
from fractions import Fraction as Q
from math import lcm
from loss0100.occupancy import (
    high_ratio,
    ZERO,
    experiment,
    activities,
    histogram,
    mixed,
    A,
    J,
)


@cache
def saving(d, z, half, address):
    """Output strips b>=2,b=1; minimum savings on pure labels; forced excess."""
    assert type(d) == int and 0 <= d <= 800
    assert z in (0, 1, 3, 5) and half in (0, 1, 2) and address in (0, 1, 3, 4, 5)
    if z > 1:
        return (ZERO, ZERO), (ZERO, ZERO), Q(0)
    # 40 occupies the first quarter numbered 0,1,2,3 in order of low bits.
    # Enumerate both possible halves of 100. In the region of 270,
    # one ninth of the rows receive one additional condition.
    q = 1000 - d
    base = (2 - z) * 200 + (40 if z == 0 else 0) + 8
    entries = [[], []]
    excess = []
    for orient in ((0, 1) if half == 2 else (half,)):
        for h in (0, 1):
            widths = [
                base
                + 200 * (j == 0)
                + 200 * (z == 1 and j % 2 == orient)
                + 40 * (j % 2 == h)
                for j in range(4)
            ]
            u = [x + 200 * (address == z) for x in widths]
            excess.append(
                sum(8 * max(0, x - 1000) + max(0, y - 1000) for x, y in zip(widths, u))
            )
            g = [sorted(max(0, min(800, n) - d) for n in row) for row in (widths, u)]
            entries[0].append(g[0])
            entries[1].append([8 * a + b for a, b in zip(*g)])
    vals = []
    pure = []
    for rows, scale in zip(entries, (q, 9 * q)):
        s, l, t = (Q(min(sum(x[:k]) for x in rows), scale) for k in (1, 2, 4))
        vals.append(((t - l) / 2, l - s, s, s))
        pure.append((t / 4, l / 2, s, s))
    lo, mean = vals
    hi = tuple((3 * b - a) / 2 for a, b in zip(lo, mean))
    assert all(0 <= v <= Q(800 - d, q) for v in lo + hi)
    return (lo, hi), tuple(pure), Q(min(excess), 36 * q)


@cache
def strips(shape):
    hist = histogram(shape, A, J)
    return [
        (
            int(b == 1),
            min(a, 4) - 1,
            n,
            {m: t[2:] for m, t in mixed.items() if m % 5 and t[0] <= a and t[1] <= b},
        )
        for (a, b), (n, _) in hist.items()
    ]


def task(req):
    shape, caps, order, D = req
    ordinary = activities(shape)
    price = experiment(caps, 5, 0)
    if D == (ZERO, ZERO):
        return price(order, ordinary)
    factor = lcm(*(x.denominator for line in D for x in line))
    events = [(n * factor, active) for n, active in ordinary]
    for b, a, n, active in strips(shape):
        if D[b][a]:
            events.append((-n * int(D[b][a] * factor), active))
    gross = price(order, events)
    assert all(v >= 0 for v in gross.values())
    return {m: -((-v) // factor) for m, v in gross.items()}


if __name__ == "__main__":
    for d in range(801):
        for z in (0, 1):
            for h in (0, 1, 2):
                for a in (0, 1, 3):
                    try:
                        saving(d, z, h, a)
                    except AssertionError:
                        print(d, z, h, a)
                        raise
    print("PASS")


@cache
def accelerated(shape):
    """Use the archive's optional integer accelerator on each separate strip."""
    import os, sys
    from pathlib import Path

    cwd = Path.cwd()
    try:
        os.chdir(Path(sys.argv[1]).resolve())
        from joint_fast import FastPair
        from rows import SCALE
    finally:
        os.chdir(cwd)
    assert SCALE == 10**16
    p = FastPair.__new__(FastPair)
    p.p, p.q, p.r = 5, 7, 11
    p.labels = mixed
    p.powers = tuple(max(x) for x in list(zip(*mixed.values()))[2:])
    p.area = 2**A * 3**J
    hist = histogram(shape, A, J)
    idx = list((a, b) for a in range(1, A + 1) for b in range(J + 1))
    p.f = {None: [hist.get(i, (0, 0))[0] for i in idx]}
    for band in (0, 1):
        for strip in range(3):
            p.f[band, strip] = [
                n if (int(b == 1), min(a - 1, 2)) == (band, strip) else 0
                for n, (a, b) in zip(p.f[None], idx)
            ]
    assert all(
        n == sum(row[k] for tag, row in p.f.items() if tag is not None)
        for k, n in enumerate(p.f[None])
    )
    return p


def accelerate(req):
    shape, caps, order, D = req
    p = accelerated(shape)
    delta = dict(zip((5, 7, 11), caps))
    gross = p.prices(None, delta, 0, order)
    perm = sorted(order, key=lambda m: m % 5 == 0)
    for r, line in enumerate(D):
        assert line[2] == line[3]
        for j, d in enumerate(line[:3]):
            if not d:
                continue
            c = p.prices((r, j), delta, 0, perm)
            for m in order:
                if m % 5:
                    gross[m] -= max(0, c[m] - 1) * d.numerator // d.denominator
                    assert gross[m] >= 0
    return gross
