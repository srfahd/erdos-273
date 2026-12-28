"""Verify the dyadic partitions with exact coefficients on each supplied grid."""

from pathlib import Path
from collections import defaultdict
from math import gcd
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
from itertools import product

part = sys.argv.pop() if sys.argv[-1] in ("D", "T") else "DT"
sys.path.insert(0, str(here.parent))
from choice389.check import core, update, free, Check, rows, g, rem
from halves339.check import test, T, S, F, mu, basic, pos, Z


from columns1100.check import grid as whole
from functools import lru_cache


@lru_cache(None)
def domains(cut):
    X = whole(cut).X
    ans = {(1, 0): X}
    U = free(10, 6)
    for l in (2, 3):
        for u in range(1 << (l - 1)):
            V = rows.Domain([x for x in U if (x // 2) % (1 << (l - 1)) == u], 4, 2)
            ans[l, u] = Check(V, X.groups)
    return ans


def harmonics(z, l, u, a, key):
    if z > 1:
        return [F(0)] * 3
    side, h = int(key[0]), int(key[1])
    counts = sorted(
        1 + (z == 0) + (z == 0 and q % 2 == h) + (q == side)
        for q in range(4)
        if q % (1 << (l - 1)) == u
    )
    H = [max(F(0), F(200 * n - a, 1000 - a)) for n in counts]
    return [sum(H[2:]) / 2 if l == 1 else F(0), H[1] if l < 3 else F(0), H[0]]


def options(depth):
    return range(2 if depth == 2 else 4)


def subtree(l, u, depth):
    if depth == 2:
        return [u % 2]
    return [u, u + 2] if l == 2 else [u]


def charge(listed, rates, grid, key):
    side, half60 = int(key[0]), int(key[1])
    spec = {30: 0, 42: 1, 60: 0, 66: 1}
    even = {10, 28, 40, 70, 88, 256} | set(spec)

    def addressed(m, b):
        if m != 88 or side == 0:
            return True
        if key[2] == "0":
            return b % 4 == 0
        return b == {"s": 2, "e": 6}[key[2]]

    def cost(m):
        n = gcd(8, m)
        allowed = [*Z] if m % 3 == 0 else [0, 3]
        if m in even:
            allowed = [spec.get(m, 0)]

        if m == 22:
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
            and addressed(m, b)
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
            H = harmonics(z, l, u, a, key)
            if max(H) > 0:
                coeff = [1 - 5 * h / (5 - F(1000, 1000 - a)) for h in H]
                assert min(coeff) >= 0
                w = [
                    y if T[i][2] else y * coeff[min(2, T[i][0] - 1)]
                    for i, y in enumerate(w)
                ]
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
    return gap * 10**15 // norm


if __name__ == "__main__":
    from high389 import prices

    K, E = prices.table(update, core)
    suffixes = ("00", "01", "100", "10s", "10e", "110", "11s", "11e")
    names = {f"{z}{z}{z}{kind}-{s}" for z, kind, s in product("35", part, suffixes)}
    assert {p.stem for p in here.glob("*.gz") if p.stem[3] in part} == names
    minimum = 10**15
    for name in sorted(names):
        cut, key = name.split("-")
        cert = json.load(gzip.open(here / (name + ".gz")))
        print(name, end=" ", flush=True)
        minimum = min(minimum, verify(cert, key, K, E, domains(cut)))
    print("minimum", minimum)
    print("PASS")
