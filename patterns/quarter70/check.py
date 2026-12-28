"""Verify the dyadic partitions with exact coefficients on each supplied grid."""

from pathlib import Path
from collections import defaultdict
from math import gcd
import gzip, json, sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.check import core, update, free, Check, rows, g, rem
from halves339.check import test, T, S, F, mu, basic, pos, Z


def domains():
    U = free(10, 6)
    ans = {}
    for l in (1, 2, 3):
        for u in range(1 << (l - 1)):
            V = rows.Domain([x for x in U if (x // 2) % (1 << (l - 1)) == u], 4, 2)
            ans[l, u] = Check(V, g)
            assert ans[l, u].ms[:2] == [24 >> (l - 1)] * 2
    assert ans[1, 0].ms == [24, 24, 0, 4, 0, 6]
    return ans


def options(depth):
    return range(2 if depth == 2 else 4)


def subtree(l, u, depth):
    if depth == 2:
        return [u % 2]
    return [u, u + 2] if l == 2 else [u]


def charge(listed, rates, grid, key):
    side, half60, mode88 = int(key[0]), int(key[1]), key[2]
    spec = {30: 0, 42: 1, 60: 0, 66: 1}
    even = {10, 22, 28, 40, 88} | set(spec)

    def allowed88(b):
        if mode88 in "01":
            return b % 4 == 2 * int(mode88)
        return b == 2 * side + 4 * (mode88 == "e")

    def cost(m):
        n = gcd(8, m)
        allowed = [*Z] if m % 3 == 0 else [0, 3]
        if m in even:
            allowed = [spec.get(m, 0)]

        if m == 70:
            allowed = [3]

        def pieces(z, b):
            for t in (z,) if m % 3 == 0 else (z, z + 1, z + 2):
                for l in (1, 2, 3):
                    for u in range(1 << (l - 1)):
                        if (2 * u + t // 3 - b) % gcd(n, 1 << l) == 0:
                            yield listed[t, l, u, m]

        return max(
            sum(pieces(z, b))
            for z in allowed
            for b in range(z // 3, n, 2)
            if (m != 28 or b == 0)
            and (m != 40 or b == 2 * side)
            and (m != 60 or b == 2 * half60)
            and (m != 88 or allowed88(b))
        )

    def tail(j, b):
        return max(
            sum(rates[z, l, h % (1 << (l - 1)), b] for l in (1, 2, 3) for z in A)
            for A in ([(z,) for z in Z] if j else [(0, 1), (3, 5)])
            for h in range(4)
        )

    return F(sum(cost(m) for m in grid[1, 0].labels), S), sum(
        t * tail(j, b) for (j, b), t in rem.items()
    )


def verify(cert, key, K, E, grid):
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
                    for h in subtree(l, u, T[j][0]):
                        add(z, j, h, amount / mu[j])
        elif tag == "H":
            (j,) = args
            assert v >= 0 and 0 <= j < len(grid[1, 0].forms)
            for i, sign in grid[1, 0].forms[j]:
                X[z][i] += v * sign / mu[i]
        elif tag == "D":
            h, j, i = args
            assert z < 2 and 24 <= j < i < 96 and v >= 0
            assert T[j][0] == T[i][0] and h in options(T[i][0])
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
            t = max(D[z, i, h] for h in options(T[i][0]))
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
    low, tail = charge(listed, rates, grid, key)
    gap = demand - low - tail - high
    assert norm > 0
    print(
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
    from high389 import prices

    grid = domains()
    K, E = prices.table(update, core)
    data = {n.stem[1:]: n for n in here.glob("*.gz")}
    assert set(data) == {
        "000",
        "001",
        "010",
        "011",
        "100",
        "10s",
        "10e",
        "110",
        "11s",
        "11e",
    }
    for key, name in sorted(data.items()):
        print(name.name, end=" ", flush=True)
        verify(json.load(gzip.open(name)), key, K, E, grid)
    print("PASS")
