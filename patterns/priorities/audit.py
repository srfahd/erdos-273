from collections import Counter
import bisect
from functools import lru_cache
from itertools import product
from barrier import check, assign, active, g, D, F, mass, rows

C, x, d = check(3)
print("regions", C.ms)
assert all(
    (assign(m) // 3, assign(m) % 3 if m % 3 == 0 else -1) in C.rooms[m]
    for m in C.labels
)
assert assign(10) == 0
grid = set(
    product(
        (0, 200, 248, 400, 449, 600),
        (0, 143, 163, 286, 306, 429),
        (0, 91, 99, 182, 190, 273, 286, 364, 380),
    )
)
grid.update(tuple(line[1:4]) for line in d["caps"])
print(len(grid))
assert all(
    all(0 <= c * p <= 1000 * (p - 1) for c, p in zip(caps, (5, 7, 11))) for caps in grid
)


def rankprofile(U, z, A, B):
    widths = Counter(y % 3**U.J for y in U if (y % 2) * 3 + y % 3 == z)
    v = sorted(widths.values(), reverse=True)
    byrank = Counter()
    for yi, wid in enumerate(v):
        for xi in range(wid):
            a = U.I - xi.bit_length() if xi else U.I
            b = U.J
            while yi and yi >= 3 ** (U.J - b):
                b -= 1
            byrank[a, b] += 1
    cnt = Counter()
    for (a, b), m in byrank.items():
        rr, ss = 2 ** (A - U.I), 3 ** (B - U.J)
        for i in range(rr):
            aa = a if a < U.I else A - i.bit_length()
            for j in range(ss):
                bb = b
                if b == U.J:
                    bb = B
                    while j and j >= 3 ** (B - bb):
                        bb -= 1
                cnt[aa, bb] += m
    return cnt


def full(z, p, q, r):
    L = {
        m: (a, b, *[w[(5, 7, 11).index(j)] for j in (p, q, r)])
        for labels, _ in g[1:]
        for m, (a, b, *w) in labels.items()
    }
    A, B, G, H, I = map(max, zip(*L.values()))
    profile = rankprofile(C.U, z, A, B)
    assert sum(profile.values()) * C.mod == C.ms[z] * (2**A * 3**B)
    pure = []
    V = [1000 * q ** (H - d) for d in range(1, H + 1)]
    W = [1000 * r ** (I - e) for e in range(1, I + 1)]
    Delta = p**G
    masks = []
    for (i, j), wt in profile.items():
        activecells = [
            (c, d, e)
            for m, (a, b, c, d, e) in L.items()
            if active(z, m) and a <= i and b <= j
        ]
        singleton = sum(1000 * p ** (G - c) for c, d, e in activecells if d == e == 0)
        cond = []
        for k in range(G + 1):
            pairs = [(d, e) for c, d, e in activecells if k >= c]
            nx = sum(V[d - 1] for d, e in pairs if d > 0 and e == 0)
            ny = sum(W[e - 1] for d, e in pairs if d == 0 and e > 0)
            nt = [activecells.count((1, 1, 0)), activecells.count((1, 0, 1))]
            mixed = Counter((d, e) for d, e in pairs if d > 0 and e > 0)
            if nx or ny or mixed:
                cond.append((k, nx, ny, nt, tuple(mixed.items())))
        if singleton or cond:
            masks.append((wt, singleton, cond))

    @lru_cache(None)
    def maxrect(mx, my, X, Y, mixed):
        if not mixed:
            return max(0, mx * Y) + max(0, my * X)
        val = 0
        for a in [0, *V, X]:
            for b in [0, *W, Y]:
                mix = sum(
                    min(V[d - 1], a) * min(W[e - 1], b) * n for (d, e), n in mixed
                )
                val = max(val, mx * b + my * a + mix)
        return val

    def cost(caps, t):
        dp, dq, dr = [caps[(5, 7, 11).index(i)] for i in (p, q, r)]
        Q, R = q**H * (1000 - dq), r**I * (1000 - dr)
        mass = (
            [Delta * (1000 - dp) - 1000 * p ** (G - 1)]
            + [(p - 1) * 1000 * p ** (G - k - 1) for k in range(1, G)]
            + [1000]
        )
        u = 0
        for wt, singleton, cond in masks:
            a = singleton - Delta * dp
            u += wt * max(0, a) * Q * R
            for k, nx, ny, nt, mixed in cond:
                n, b = 0, 0
                if k == 1 and a < 0:
                    n, b = divmod(min(-a, nt[t] * mass[k]), mass[k])
                for l, f in [(n, mass[k] - b), (n + 1, b)]:
                    if f:
                        mx = nx - q**H * dq - (l * V[0] if not t else 0)
                        my = ny - r**I * dr - (l * W[0] if t else 0)
                        u += wt * f * maxrect(mx, my, Q, R, mixed)
        return F(u, sum(mass) * Q * R * (2**A * 3**B))

    return cost


tot = 0
for z in [0, 1, 2, 5]:
    pure = sum(rows.third(C.U, m)[z] for m in g[0][0] if active(z, m))
    need = F(C.ms[z], C.mod)
    tasks = {p: full(z, p, *[k for k in (5, 7, 11) if p != k]) for p in (5, 7, 11)}
    worst = F(1)
    for caps in sorted(grid):
        w = rows.tailweights(C.f[z], *caps)
        high = sum(mass[i] * w[i] * x[z][i] for i in range(96)) / D
        for p, t in product((5, 7, 11), (0, 1)):
            lo = tasks[p](caps, t)
            test = pure + lo + high - need
            assert test > 0
            if test < worst:
                arg = (caps, p, t)
            worst = min(test, worst)
            tot += 1
    print(z, tot, int(worst * 10**15), arg, flush=True)

assert tot == 8040
