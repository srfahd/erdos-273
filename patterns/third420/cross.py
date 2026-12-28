"""Recalculate the nested events directly at every rank."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check import files, here, request, nested
import gzip
import json
from concurrent.futures import ProcessPoolExecutor


from functools import lru_cache
from itertools import product
from math import lcm
from kernel import P, S, depth, mixed, area
from row270.sieve import activities, strips, ZERO


@lru_cache(maxsize=6)
def experiment(caps):
    p, target = 5, 0
    assert 7 * (1000 - caps[1]) >= 2000
    q, r = sorted(set(P) - {p})

    def axis(t):
        size = t ** depth[P.index(t)]
        delta = caps[P.index(t)]
        D = size * (1000 - delta)
        ticks = [D] + [1000 * (size // t**i) for i in range(1, depth[P.index(t)] + 1)]
        assert ticks == sorted(ticks, reverse=True)
        return D, ticks, -delta * size

    L, u, initial = axis(p)
    V, v, x0 = axis(q)
    W, w, y0 = axis(r)
    mass = [a - b for a, b in zip(u, u[1:] + [0])]
    unit = mass[1]
    # The mixed part can change slope only at powers actually occurring.
    types = sorted(
        set(
            (e[P.index(q)], e[P.index(r)])
            for _, _, *e in mixed.values()
            if e[P.index(q)] and e[P.index(r)]
        )
    )
    grid = list(
        product(
            sorted({0, V} | {v[i] for i, j in types}),
            sorted({0, W} | {w[j] for i, j in types}),
        )
    )
    jumps = {
        (i, j): tuple(min(s, v[i]) * min(t, w[j]) for s, t in grid) for i, j in types
    }
    zero = (0,) * len(grid)

    def next_term(N, i, j):
        more, look = N
        if (i, j) not in look:
            look[i, j] = (tuple(map(int.__add__, more, jumps[i, j])), {})
        return look[i, j]

    @lru_cache(maxsize=60000)
    def score(x, y, N):
        if N is zero:
            return max(x, 0) * W + max(y, 0) * V
        return max(x * t + y * s + n for (s, t), n in zip(grid, N))

    def band(x, y, N, count, balance):
        # The union always fills rank one. The second target has the first
        # unit of suppression, followed by every other ordinary target.
        x += v[1]
        count += 1
        # Integrate by the length of the surviving target intervals.
        full, part = divmod(max(0, count * unit + min(balance, 0)), unit)
        dx, dy = (0, w[1]) if target else (v[1], 0)
        x += full * dx
        y += full * dy
        value = (unit - part) * score(x, y, N)
        if part:
            value += part * score(x + dx, y + dy, N)
        return value

    def constant(x, y, N, balance):
        # The mass of rank zero occupied by the union is v - s.
        extra = u[1] - min(unit, max(0, -balance))
        return extra * score(x + v[1], y, N) + (mass[0] - extra) * score(x, y, N)

    def price(order, events):
        totals = dict.fromkeys(order, 0)
        for size, eligible in events:
            x = [x0] * len(u)
            y = [y0] * len(u)
            N = [(zero, {})] * len(u)
            last = [0] * len(u)
            balance, count = initial, 0
            # The negative strip events contain only labels prime to 5.
            pre = 70 in eligible
            assert pre == (210 in eligible)
            if pre:
                assert eligible[70] == eligible[210] == eligible[420] == (1, 1, 0)
                for h in range(len(u)):
                    if h == 0:
                        last[h] = constant(x0, y0, zero, balance)
                    elif h == 1:
                        last[h] = band(x0, y0, zero, count, balance)
                    elif h:
                        x[h] += 2 * v[1]
                        last[h] = mass[h] * score(x[h], y[h], zero)
                    totals[70] += size * last[h]
            for n in filter(eligible.__contains__, order):
                if n in (70, 210, 420):
                    continue
                k, i, j = eligible[n]
                gain = 0
                if not i + j:
                    old = balance
                    balance += u[k]
                    gain = (max(0, balance) - max(0, old)) * V * W
                    if old >= 0:
                        totals[n] += size * gain
                        continue
                    active = (0, 1)
                else:
                    active = range(k, len(u))
                for h in active:
                    if h == 1 and k == 1 and (i, j) == (1 - target, target):
                        count += 1
                    elif i * j:
                        N[h] = next_term(N[h], i, j)
                    elif i:
                        x[h] += v[i]
                    elif j:
                        y[h] += w[j]
                    if h == 0 and pre:
                        cost = constant(x[h], y[h], N[h][0], balance)
                    elif h == 1 and pre:
                        cost = band(x[h], y[h], N[h][0], count, balance)
                    else:
                        cost = mass[h] * score(x[h], y[h], N[h][0])
                    gain += cost - last[h]
                    last[h] = cost
                assert gain >= 0
                totals[n] += size * gain
        denom = area * L * V * W
        return {n: (t * S + denom - 1) // denom for n, t in totals.items()}

    return price


def direct(req):
    shape, caps, order, D = req
    ordinary = activities(shape)
    assert all(70 in active and 210 in active for _, active in ordinary)
    price = experiment(caps)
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


def compare(req):
    a = direct(req)
    b = nested(req)
    assert a == b, [(k, a[k], b[k]) for k in a if a[k] != b[k]]


if __name__ == "__main__":
    jobs = set()
    for path in files(here):
        cut, key = path.stem.split("-")
        for r, v in json.load(gzip.open(path)):
            if r[0] == "p":
                req, flag = request(cut, r, key)
                if flag == 2:
                    jobs.add(req)
    print("nested jobs", len(jobs))
    with ProcessPoolExecutor(max_workers=int(sys.argv[1])) as pool:
        for _ in pool.map(compare, sorted(jobs), chunksize=4):
            pass
    print("matched prices", len(jobs) * len(mixed))
    print("PASS")
