"""Price one rank-one event with simultaneous targets at 7 and 11."""

from functools import lru_cache
from itertools import product
from math import lcm
from kernel import P, S, depth, mixed, area
from row270.sieve import activities, strips, ZERO


@lru_cache(maxsize=6)
def experiment(caps, group):
    p, target = 5, 0
    h = int(330 in group)
    g = len(group)-h
    assert group == (70, 210) + (420,)*(g-2) + (330,)*h
    assert g in (2,3) and h in (0,1)
    from fractions import Fraction as Q
    assert Q(1000*g,7*(1000-caps[1])) + Q(1000*h,11*(1000-caps[2])) <= 1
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
        # Spend spare capacity on the shared digit first. One unit
        # removes its entire rank-one interval, removing all grouped targets.
        if balance >= -unit:
            x += count * v[1]
            shorter = max(-balance, 0)
            return (unit - shorter) * score(x + g*v[1], y + h*w[1], N) + shorter * score(
                x, y, N
            )
        balance += unit
        # Integrate by the length of the surviving target intervals.
        full, part = divmod(max(0, count * unit + min(balance, 0)), unit)
        dx, dy = (0, w[1]) if target else (v[1], 0)
        x += full * dx
        y += full * dy
        value = (unit - part) * score(x, y, N)
        if part:
            value += part * score(x + dx, y + dy, N)
        return value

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
            assert all((m in eligible) == pre for m in group)
            if pre:
                assert all(eligible[m] == (1, int(m!=330), int(m==330)) for m in group)
                for h in range(len(u)):
                    if h == 1:
                        last[h] = band(x0, y0, zero, count, balance)
                    elif h:
                        x[h] += g*v[1]
                        y[h] += int(330 in group)*w[1]
                        last[h] = mass[h] * score(x[h], y[h], zero)
                    totals[70] += size * last[h]
            for n in filter(eligible.__contains__, order):
                if n in group:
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
                    active = (1,)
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
                    if h == 1 and pre:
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


def special(req, group):
    shape, caps, order, D = req
    ordinary = activities(shape)
    assert all(m in active for _, active in ordinary for m in group)
    price = experiment(caps, group)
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
