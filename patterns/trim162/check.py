"""Exact weighted contradictions after removing full ternary rows."""

from collections import Counter, defaultdict
from pathlib import Path
from math import gcd, lcm
import sys, json, gzip

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from barrier389.check import (
    free,
    core,
    update,
    Check,
    rows,
    rem,
    test,
    T,
    S,
    F,
    mu,
    basic,
    prices,
    groups,
)
from halves339.check import pos, Z

from trim162.refine import refine


def gridof(case, side):
    rows486 = case in (1, 2)
    opposite = case == 2
    cut162 = (1, 1, 1, 1, 0, 0, 3, 3)[case]
    U = set(free(10, 6))
    if case == 7:
        # Representative (0,6) has all three width-3 rows in region 5.
        U.update(x for x in range(144) if x % 6 == 5 and x % 4 == 3 and x % 16 != 3)
    head = {
        96: (27, 11)[side],
        108: (23, 3)[side],
        192: (11, 27)[side],
        256: (43, 59)[side],
        162: 39 if cut162 == 3 else 4 * cut162,
    }
    J = 5 if rows486 else 4
    M = 256 * 3**J
    if rows486:
        head[486] = 0 if opposite else 58
    g = rows.enumerate_labels()
    for m in (36, 72, *head):
        del g[0][0][m]
    live = [
        x for x in range(M) if x % 144 in U and all(x % m != r for m, r in head.items())
    ]
    q = 2 * (1 - side)
    grid = {
        (l, u): Check(
            rows.Domain([x for x in live if x // 2 % 2 ** (l - 1) == u], 8, J), g
        )
        for l in range(1, 5)
        for u in (range(2 ** (l - 1)) if l < 4 else (q, q + 4))
    }
    for (l, u), obj in grid.items():
        if l == 1:
            for z in [3, 5]:
                obj.f[z] = refine(rows, obj, z)
        for z in ((0, 1) if l > 1 else (0, 1, 3, 5)):
            if z < 2:
                W = [256 // 2**l] * (
                    (81 - 3 * z - (z != opposite)) if rows486 else (27 - (z == cut162))
                )
            else:
                W = [48] * 3 + ([16] if z == 3 else [48]) * 3
                if case == 7 and z == 5:
                    W = [48] * 9
                if z == (5, 3)[side]:
                    W.pop(0)
                loss = 1 + 8 * (z == (3, 5)[side]) + 4 * (z == (5, 3)[side])
                W = sorted([w - loss for w in W] * 3 ** (J - 3), reverse=True)
                if z == cut162:
                    W.pop(0)
            hist = Counter(x % 3**J for x in obj.U if 3 * (x % 2) + x % 3 == z)
            assert sorted(hist.values(), reverse=True) == W
            for m, prices0 in obj.V.items():
                top = sum(min(w, 256 // gcd(m, 256)) for w in W[: 3**J // gcd(m, 3**J)])
                price = -((-top * S) // lcm(m, M))
                assert price >= prices0[z]
                obj.V[m] = tuple(c if i != z else price for i, c in enumerate(prices0))
    return grid


def subtree(l, u, depth, q):
    def group(h):
        if depth == 4 and h % 4 == q:
            return h
        return h % 2 ** (min(depth, 3) - 1)

    return {group(h) for h in range(u, 8, 2 ** (l - 1))}


def charge(listed, rates, side, grid, small):
    required = {
        10: 0,
        22: 0,
        28: 0,
        30: 0,
        40: 2 * side,
        42: 4,
        60: 6 * (1 - side),
        66: 4,
        88: 4 * (1 - side),
        100: 2 * side,
        112: 4 * (1 - side),
    }
    assert all(0 <= r < gcd(48, m) for m, r in required.items())

    def cost(m, a):
        return sum(
            listed[z, l, u, m]
            for l, u in grid
            for z in (0, 1, 3, 5)
            if (a - 2 * u - z // 3) % gcd(m, 2**l) == 0 and (m % 3 or a % 3 == z % 3)
        )

    def tail(j, b):
        return max(
            sum(rates[z, l, h % (1 << (l - 1)), b] for l in range(1, 5) for z in A)
            for A in ([(z,) for z in Z] if j else [(0, 1), (3, 5)])
            for h in range(8)
        )

    M = grid[1, 0].labels
    assert required.keys() <= M
    low = sum(
        (
            cost(m, required[m])
            if m in required
            else max(
                cost(m, b)
                for b in range(gcd(m, 48))
                if not (small and m == 486) or b % 2
            )
        )
        for m in M
    )
    return F(low, S), sum(t * tail(j, b) for (j, b), t in rem.items())


def verify(cert, case, K, E):
    assert case in range(8)
    s = int(case not in (0, 4, 6))
    grid = gridof(case, s)
    split = 2 * (1 - s)
    X = [[F(0)] * 96 for _ in range(6)]
    D = defaultdict(F)
    bounds = {}
    listed = defaultdict(int)
    rates = defaultdict(F)
    demand = F(0)
    norm = 0

    def add(z, i, h, value):
        D[z if T[i][1] else 0, i, h] += value

    for (tag, z, *args), v in cert:
        assert type(v) == int and type(z) == int and z in Z
        assert all(type(a) == int for a in (args[:-1] if tag == "p" else args))
        if tag == "p":
            l, u, a, b, c, order = args
            assert z in (0, 1, 3, 5) and v > 0 and (l, u) in grid and (l == 1 or z < 2)
            d, price, w, r = test(z, 2, a, b, c, 5, 0, order, data=[grid[l, u]])
            demand += v * d
            norm += v
            for m, y in price.items():
                listed[z, l, u, m] += v * y
            for m, y in r.items():
                rates[z, l, u, m] += v * y
            for i, y in enumerate(w):
                if not y:
                    continue
                if l == 1:
                    X[z][i] += v * y
                    continue
                assert T[i][0] >= l
                amount = v * mu[i] * y
                X[z][i % 24] += amount / mu[i % 24]
                for j in range(i % 24 + 24, i + 1, 24):
                    for h in subtree(l, u, T[j][0], split):
                        add(z, j, h, amount / mu[j])
        elif tag == "H":
            (j,) = args
            assert v >= 0 and 0 <= j < len(grid[1, 0].forms)
            for i, sign in grid[1, 0].forms[j]:
                X[z][i] += v * sign / mu[i]
        elif tag == "D":
            h, j, i = args
            assert z < 2 and 24 <= j < i < 96 and v >= 0
            assert T[j][0] == T[i][0] and h in groups(T[i][0], split)
            assert all(a <= b for a, b in zip(T[j], T[i]))
            add(z, i, h, v)
            add(z, j, h, -v * mu[i] / mu[j])
        else:
            assert tag == "eq"
            (i,) = args
            assert 24 <= i < 96 and z < 2 and (T[i][1] or z == 0)
            bounds[z, i] = -v
    for i in range(24, 96):
        for z in range(2 if T[i][1] else 1):
            t = max(D[z, i, h] for h in groups(T[i][0], split))
            if (z, i) in bounds:
                t = max(t, bounds[z, i])
            X[z][i] += t
            X[z][i - 24] -= t * mu[i] / mu[i - 24]
    # X here acts on mass-weighted cells. Pay for specific excess first.
    C = defaultdict(F)
    cells = [F(0)] * 96
    for i in range(96):
        for z in range(6):
            C[z // 3, basic[i]] += X[z][i] * mu[i] / mu[basic[i]]
    for i in pos:
        cells[i] = max(F(0), *(x[i] for x in X))
        for p in (0, 1):
            C[p, basic[i]] -= cells[i] * mu[i] / mu[basic[i]]
    for i in range(96):
        if not T[i][1]:
            cells[i] = max(F(0), C[0, i], C[1, i])
    high = (sum(b * c for b, c in zip(K, cells)) + E * max(cells)) / S

    low, tail = charge(listed, rates, s, grid, small=case == 3)
    gap = demand - low - tail - high
    assert norm > 0
    print(
        s,
        "tests",
        sum(k[0] == "p" for k, v in cert),
        "terms",
        len(cert),
        "margin",
        gap * 10**15 // norm,
        flush=True,
    )
    assert gap > 0


if __name__ == "__main__":
    K, E = prices.table(update, core)
    for k in range(8):
        print(f"fr{k}", end=" ")
        verify(json.load(gzip.open(here / f"fr{k}.gz")), k, K, E)
    print("PASS")
