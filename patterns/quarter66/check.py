"""Verify the dyadic partitions with exact coefficients on each supplied grid."""

from pathlib import Path
from collections import defaultdict
from math import gcd
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
from itertools import product

from cases import select

if __name__ == "__main__":
    files = select(here, [v for v in sys.argv[3:] if v != "--fast"])
sys.argv = sys.argv[:3] + (["--fast"] if "--fast" in sys.argv[3:] else [])
sys.path.insert(0, str(here.parent))
from choice389.check import core, update, free, Check, rows, g, rem
from halves339.check import test, T, S, F, mu, basic, pos, Z


from columns1100.check import grid as whole
from halves339.check import pairs
from copy import copy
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

    choices = []
    for side, h, p in product(*(range(2) if c == "2" else [int(c)] for c in key[:3])):
        counts = sorted(
            200 * (2 - z + (z == int(len(key) == 6) and q % 2 == h) + (q == side))
            + 40 * (not z)
            + 40 * (q % 2 == p)
            + 8
            for q in range(4)
            if q % (1 << (l - 1)) == u
        )
        choices.append([max(F(0), F(min(800, n) - a, 1000 - a)) for n in counts])
    inner = min(c[0] for c in choices)
    mid = min(c[1] for c in choices) if l < 3 else F()
    outer = (
        min(F(800 - a, 1000 - a), (min(map(sum, choices)) - inner - mid) / 2)
        if l == 1
        else F()
    )
    return outer, mid, inner


def options(depth):
    return range(2 if depth == 2 else 4)


def subtree(l, u, depth):
    if depth == 2:
        return [u % 2]
    return [u, u + 2] if l == 2 else [u]


def charge(listed, rates, grid, key, allowed_address=None, free256=False, small88=False, destinations=None):
    side, half60 = int(key[0]), int(key[1])

    spec = {30: 0, 42: 1, 60: 0, 66: int(key[3]), 150: 0}
    if key[3] == "0":
        spec.update({60: 1, 198: 0, 270: 0})
        if key[5] != "J":
            spec[180] = int(key[5])
    if key[4] == "I":
        spec[198] = 1
    even = {10, 22, 28, 40, 70, 88, 100, 250, 256} | set(spec)
    if small88:
        assert key[3:] == "1IJ"
        spec.update({60: 1, 270: 0})
        even.discard(88)
        even.add(270)
    if free256:
        even.discard(256)

    def addressed(m, b):
        if m == 88 and key[3] == "0":
            return (
                key[4] == "J"
                or (key[4] == "E" and b in (0, 4))
                or str(b // 2) == key[4]
            )
        return m != 100 or key[2] == "2" or b == 2 * int(key[2])

    def cost(m):
        n = gcd(8, m)
        allowed = [*Z] if m % 3 == 0 else [0, 3]
        if m in even:
            allowed = [spec.get(m, 0)]

        if small88 and m == 88:
            allowed = [3]
        if m == 198 and key[4] == "N":
            allowed = [0, 3, 5]

        if destinations is not None and m in destinations:
            allowed = destinations[m]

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
            and (m != 40 or (b in (0, 2) if side == 2 else b == 2 * side))
            and (m != 60 or half60 == 2 or b == 2 * half60)
            and addressed(m, b)
            and (allowed_address is None or allowed_address(m, z, b))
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


def price_quarter(grid, key, z, l, u, a, b, c, order):
    d, price, w, r = test(z, 2, a, b, c, 5, 0, order, data=[grid[l, u]])
    H = harmonics(z, l, u, a, key)
    if max(H) > 0:
        coeff = [1 - 5 * h / (5 - F(1000, 1000 - a)) for h in H]
        assert min(coeff) >= 0
        w = [
            y if T[i][2] else y * coeff[min(2, T[i][0] - 1)]
            for i, y in enumerate(w)
        ]

    if max(H) > 0:
        raw = pairs[grid[l, u], 5]
        width = 1 + max(t[1] for t in raw.labels.values())
        perm = sorted(order, key=lambda m: m % 5 == 0)
        for band, h in enumerate(H):
            if h == 0:
                continue
            part = copy(raw)
            part.events = {}
            part.f = [
                [
                    v if min(2, k // width) == band else 0
                    for k, v in enumerate(xs)
                ]
                for xs in raw.f
            ]
            val = part.prices(z, {5: a, 7: b, 11: c}, 0, perm)
            for m, y in val.items():
                if m % 5:
                    price[m] -= int(max(0, y - 1) * h)
        mean = (
            (2 * H[0] + H[1] + H[2]) / 4
            if l == 1
            else (H[1] + H[2]) / 2 if l == 2 else H[2]
        )
        for m in grid[l, u].V:
            h = mean if m % (1 << (l + 1)) else H[-1]
            price[m] -= int(price[m] * h)
        for bn in r:
            if bn % 5:
                r[bn] *= 1 - H[-1]
        assert min(price.values()) >= 0
    return d, price, w, r


def verify(cert, key, K, E, grid, *, pricer=price_quarter, allowed_address=None, free256=False, small88=False, destinations=None):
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
            d, price, w, r = pricer(grid, key, z, l, u, a, b, c, order)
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
    low, tail = charge(listed, rates, grid, key, allowed_address, free256, small88, destinations)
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

    margins = []
    for name in files:
        cut, key = name.split("-")
        assert (
            cut in ("333T", "555T", "555D", "333D")
            and len(key) == 5
            and all(c in "012" for c in key[:3])
            and key[3] in "35"
            and key[4] in "JNI"
        )
        print(name, end=" ", flush=True)
        margins.append(
            verify(json.load(gzip.open(here / (name + ".gz"))), key, K, E, domains(cut))
        )
    print("minimum", min(margins))
    print("PASS")
