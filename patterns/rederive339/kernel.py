"""Independent finite-rank calculation. Every value is an integer or a Fraction."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache, lru_cache
from itertools import product
from math import gcd, lcm, prod, isqrt

P = 5, 7, 11
S = 10**16
fixed = {4: 1, 6: 1, 12: 3, 16: 2, 18: 5, 36: 11, 72: 2, 108: 35}
cells = list(product(range(1, 5), range(3), range(2), range(2), range(2)))
rad = sorted({gcd(m, 385) for m in range(1, 386)})


def smooth(n=2, i=0, t=()):
    if i == 5:
        yield n, t
        return
    j = int(i == 0)
    while n <= 10**11:
        yield from smooth(n, i + 1, t + (j,))
        j += 1
        n *= (2, 3, 5, 7, 11)[i]


def data():
    primes = {
        n: t
        for n, t in smooth()
        if n <= 10**6
        and n >= 4
        and n not in fixed
        and all((n + 1) % d for d in range(2, isqrt(n + 1) + 1))
    }
    rem = {
        (j, g): Q(1, (1 + j) * prod(p - 1 for p in P if g % p == 0))
        for j in (0, 1)
        for g in rad
    }
    for n, _ in smooth():
        if n <= 10**6 or pow(2, n, n + 1) != 1:
            rem[int(n % 3 == 0), gcd(n, 385)] -= Q(1, n)
    assert min(rem.values()) > 0
    return primes, rem


listed, tail = data()
mixed = {n: t for n, t in listed.items() if gcd(n, 385) != 1}
pure = sorted(set(listed) - set(mixed))
assert len(mixed) == 517 and len(pure) == 32
A, J, *depth = map(max, zip(*mixed.values()))
area = 2**A * 3**J


def points(z, h, head=fixed):
    return [
        x
        for x in range(432)
        if 3 * (x % 2) + x % 3 == z
        and (h == 2 or x // 2 % 2 == h)
        and all(x % m != r for m, r in head.items())
    ]


def descriptor(U):
    shape = tuple(sorted(Counter(x % 27 for x in U).values(), reverse=True))
    prices = tuple(
        Q(max(Counter(x % gcd(n, 432) for x in U).values(), default=0), lcm(n, 432))
        for n in pure
    )
    return shape, prices


def geometry():
    def traits(head, z):
        return tuple(descriptor(points(z, h, head)) for h in range(3))

    def signature(head):
        return tuple(
            tuple(sorted(traits(head, z) for z in range(i, i + 3))) for i in (0, 3)
        )

    ref = signature(fixed)
    assert traits(fixed, 0) == traits(fixed, 1)
    for a, b, j in product((11, 35), range(2, 72, 8), range(3)):
        assert ref == signature({**fixed, 36: a, 72: b, 108: 46 - a + 36 * j})


@cache
def profile(shape, A, J):
    # Count intersections with initial rectangles, then take second differences.
    def cumulative(a, b):
        if a > A or b > J:
            return 0
        w, h = 2 ** (A - a), 3 ** (J - b)
        return sum(
            min(w, x * 2 ** (A - 4)) * max(0, min(3 ** (J - 3), h - i * 3 ** (J - 3)))
            for i, x in enumerate(shape)
        )

    count = Counter()
    for a, b in product(range(1, A + 1), range(J + 1)):
        v = (
            cumulative(a, b)
            - cumulative(a + 1, b)
            - cumulative(a, b + 1)
            + cumulative(a + 1, b + 1)
        )
        assert v >= 0
        if v:
            count[a, b] = v
    assert sum(count.values()) * 432 == sum(shape) * 2**A * 3**J
    return count


def up(x):
    return -((-x * S) // 1)


@cache
def ranks(shape, p, target):
    q, r = sorted(set(P) - {p})

    def parse(n):
        a, b, *e = mixed[n]
        k, d, f = (e[P.index(i)] for i in (p, q, r))
        return k, d, f

    return [
        (v, {n: parse(n) for n, (x, y, *_) in mixed.items() if x <= a and y <= b})
        for (a, b), v in profile(shape, A, J).items()
    ]


@lru_cache(maxsize=6)
def experiment(caps, p, target):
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
        for size, eligible in events:
            x = [x0] * len(u)
            y = [y0] * len(u)
            N = [(zero, {})] * len(u)
            last = [0] * len(u)
            balance, count = initial, 0
            for n in filter(eligible.__contains__, order):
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
                    else:
                        cost = mass[h] * score(x[h], y[h], N[h][0])
                    gain += cost - last[h]
                    last[h] = cost
                assert gain >= 0
                totals[n] += size * gain
        denom = area * L * V * W
        return {n: (t * S + denom - 1) // denom for n, t in totals.items()}

    return price


@cache
def low(shape, caps, p, target, order):
    assert set(order) == set(mixed) and len(order) == len(mixed)
    return experiment(caps, p, target)(order, ranks(shape, p, target))
