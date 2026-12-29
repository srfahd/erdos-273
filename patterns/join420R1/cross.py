"""Integrate the union of 70 and 420 directly, retaining 210 under its own name."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from join420R1 import check as c
from collections import Counter
import gzip, json
from row270.sieve import histogram, A, J
from functools import lru_cache
from itertools import product
from kernel import P, S, depth, mixed, area


@lru_cache(maxsize=6)
def experiment(caps):
    p, target = 5, 0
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
        for size, eligible, plain, extra in events:
            x = [x0] * len(u)
            y = [y0] * len(u)
            N = [(zero, {})] * len(u)
            last = [0] * len(u)
            balance, count = initial, 0
            assert eligible[70] == eligible[420] == eligible[210] == (1, 1, 0)
            a0 = plain * L
            a1 = extra * L
            assert min(a0, a1) >= 0 and a0 + a1 <= mass[0]
            last[0] = a1 * score(x0 + v[1], y0, zero)
            for h in range(1, len(u)):
                x[h] += v[1]
                last[h] = mass[h] * score(x[h], y[h], zero)
            totals[420] += size * sum(last)
            for n in filter(eligible.__contains__, order):
                if n in (70, 420):
                    continue
                k, i, j = eligible[n]
                gain = 0
                if not i + j:
                    old = balance
                    balance += u[k]
                    gain = (max(0, balance) - max(0, old)) * V * W
                    if old >= 0 or not count:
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
                    if h == 1 and count:
                        cost = band(x[h], y[h], N[h][0], count, balance)
                    elif h == 0:
                        cost = a0 * score(x[h], y[h], N[h][0])
                        cost += a1 * score(x[h] + v[1], y[h], N[h][0])
                    else:
                        cost = mass[h] * score(x[h], y[h], N[h][0])
                    gain += cost - last[h]
                    last[h] = cost
                assert gain >= 0
                totals[n] += size * gain
        denom = area * L * V * W
        return {n: -((-t * S) // denom) for n, t in totals.items()}

    return price


def direct(req):
    (shape, caps, order, H), strip, delta, extra = req
    assert strip == 0 and not delta
    assert extra is not None
    plus, plain = extra
    v = c.Q(200, 1000 - caps[0])
    events = []
    for (a, b), (count, _) in histogram(shape, A, J).items():
        if not count:
            continue
        i, j = int(b == 1), min(a, 4) - 1
        active = {m: t[2:] for m, t in mixed.items() if t[0] <= a and t[1] <= b}
        events.append((count, active, plain[i][j], 1 - plus[i][j] - v))
    return experiment(caps)(order, events)


if not __debug__:
    raise RuntimeError("Enable assertions")
c.n.physical = c.prev.physical
c.core.factors = lambda z, l, u, caps, code: c.prev.terms(z, l, u, caps, code[:-2])[:3]
c.core.allowed = c.allowed
c.core.request = c.key
assert sys.argv[1:] == ["--signed"]
assert {p.stem for p in c.here.glob("*.gz")} == set(c.names)
print("case tests exact plus_one plus_two positive210")
for tag in c.names:
    code = (
        1,
        0,
        1,
        1,
        0,
        0,
        0,
        1,
        1,
        1,
        3,
        1,
        int(tag != "E"),
        {"N": 2, "Y": 1}.get(tag, 0),
    )
    totals = Counter()
    charges = Counter()
    count = 0
    with gzip.open(c.here / (tag + ".gz")) as stream:
        cert = json.load(stream)
    for k, v in cert:
        if k[0] != "p":
            continue
        original, extra = c.key(k, code, "555T")
        qs = set(q for q in range(8) if q % (2 ** (k[2] - 1)) == k[3])
        assert (extra is not None) == (k[1] == 1 and all(q % 2 == code[-2] for q in qs))
        if extra is None:
            continue
        count += 1
        exact = direct((original, 0, 0, extra))
        signed = c.prices((original, extra))
        for m in exact:
            err = signed[m] - exact[m]
            assert 0 <= err <= 2, (tag, m, err)
            totals[err] += 1
            if m in (70, 210, 420):
                assert exact[m] == signed[m], (tag, m, err)
                charges[m] += int(exact[m] > 0)
    assert charges[210] == count > 0
    print(tag, count, totals[0], totals[1], totals[2], charges[210], flush=True)
print("PASS")
