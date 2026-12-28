"""Exact weighted contradictions after removing full ternary rows."""

from collections import Counter, defaultdict
from pathlib import Path
from math import gcd, lcm
import sys, json, gzip

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
relax = False
if __name__ == "__main__":
    relax = "--relax" in sys.argv
    args = [x for x in sys.argv[3:] if x not in ("--fast", "--relax")]
    leaf_args = (
        [args]
        if args
        else [line.split() for line in (here / "manifest.txt").read_text().splitlines()]
    )
    sys.argv = sys.argv[:3] + ["--fast"] * ("--fast" in sys.argv)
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


def gridof(side, z162, alpha, beta, z486):
    assert side in (0, 1) and z162 in (3, 5) and z486 in (-1, 0, 1, 2)
    assert alpha in ((7, 8, 15, 16) if side == 0 else (11, 12, 15, 16))
    assert beta == 0 or beta in ((11, 12, 15, 16) if side == 0 else (7, 8, 15, 16))
    J = 5 if z486 in (0, 1) else 4
    M = 256 * 3**J
    labels = rows.enumerate_labels()
    for m in (36, 72, 96, 108, 162, 192, 256):
        del labels[0][0][m]
    if J == 5:
        del labels[0][0][486]

    def widths(z, l, u):
        if z in (0, 1):
            return [256 // 2**l] * (3 ** (J - 1) - (z == z486))
        total = 39 if z == (3, 5)[side] else 43
        n = 18 - 3 * (total == 43) - (z == z162)
        narrow = 9 if z == 3 else 0
        half = alpha if z == 3 else beta
        if l == 1:
            W = [total] * (n - narrow) + [half] * narrow
        elif u == 1:
            W = [half] * n
        else:
            assert u == 3
            W = [total - half] * (n - narrow)
        return sorted(W * 3 ** (J - 4), reverse=True)

    # These are artificial row diagrams. The genuine column addresses are
    # not used for a single price. Compatibility below uses z,l,u directly.
    q = 2 * (1 - side)
    grid = {}
    for l in range(1, 5):
        for u in (range(2 ** (l - 1)) if l < 4 else (q, q + 4)):
            zs = [0, 1]
            if l == 1:
                zs.extend([3, 5])
            elif l == 3 and u in (1, 3):
                zs.extend([3, 5] if beta else [3])
            live = []
            for z in zs:
                for i, w in enumerate(widths(z, l, u)):
                    start = 3 * i + z % 3
                    if start % 2 != z // 3:
                        start += 3**J
                    live.extend(start + 2 * 3**J * h for h in range(w))
            obj = Check(rows.Domain(sorted(live), 8, J), labels)
            grid[l, u] = obj
            for z in zs:
                W = widths(z, l, u)
                assert obj.ms[z] == sum(W)
                if z >= 3:
                    obj.f[z] = refine(rows, obj, z)
                for m, prices0 in obj.V.items():
                    n = sum(
                        min(w, 256 // gcd(m, 256)) for w in W[: 3**J // gcd(m, 3**J)]
                    )
                    fee = -((-n * S) // lcm(m, M))
                    assert fee >= prices0[z]
                    obj.V[m] = tuple(
                        c if i != z else fee for i, c in enumerate(prices0)
                    )
    return grid


def subtree(l, u, depth, q):
    def group(h):
        if depth == 4 and h % 4 == q:
            return h
        return h % 2 ** (min(depth, 3) - 1)

    return {group(h) for h in range(u, 8, 2 ** (l - 1))}


def inside(d, h):
    return h == -1 or ((d == h // 2) == (h % 2 == 0))


def charge(listed, rates, side, grid, z486, a352, mode):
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
            listed[z, l, u, m, -1]
            + sum(
                listed[z, l, u, m, h]
                for h in range(6)
                if m % 9 or inside(a % 9 // 3, h)
            )
            for l, u in grid
            for z in (0, 1, 3, 5)
            if (a - 2 * u - z // 3) % gcd(m, 2**l) == 0 and (m % 3 or a % 3 == z % 3)
        )

    def tail(j, b):
        return max(
            sum(
                rates[z, l, h % (1 << (l - 1)), b, r]
                for l in range(1, 5)
                for z in A
                for r in range(-1, 6)
                if not j or inside(d, r)
            )
            for A in ([(z,) for z in Z] if j else [(0, 1), (3, 5)])
            for h in range(8)
            for d in range(3)
        )

    def branch(m, b):
        if mode < 0:
            return m != -mode or b % 6 != 4
        if mode == 1:
            return m not in (126, 198) or b % 6 == 4 and b % 9 == 1
        if mode == 2:
            if m in (126, 198, 396):
                if b % 6 != 4:
                    return False
                if m == 198:
                    return b % 9 == 4

        return True

    M = grid[1, 0].labels
    assert required.keys() <= M
    low = sum(
        (
            cost(m, required[m])
            if m in required
            else max(
                cost(m, b)
                for b in range(gcd(m, 144))
                if branch(m, b)
                and (m != 180 or b % 6 != 0 or b % 9 == 0)
                and (m != 126 or b % 6 != 4 or b % 9 == 1)
                if (m != 486 or z486 == -1 or z486 == 2 and b % 2)
                and (
                    m != 352
                    or not a352
                    or (
                        (b % 2 == 0 and b != 8)
                        if a352 == -88
                        else (
                            b % 8 == a352
                            if a352 in (3, 7)
                            else (b == abs(a352)) == (a352 > 0)
                        )
                    )
                )
            )
        )
        for m in M
    )
    losses = {}
    if relax:
        for m, r in required.items():
            t = gcd(48, m)
            losses[m] = [F(cost(m, a) - cost(m, r), S) for a in range(t)]
    return F(low, S), sum(t * tail(j, b) for (j, b), t in rem.items()), losses


def verify(cert, K, E, s, z162, alpha, beta, z486, a352=0, mode=0):
    assert a352 in (0, 3, 7, 8, 12, -8, -12, -88)
    missing = -1
    if 10 <= z486 < 20:
        z486, missing = divmod(z486 - 10, 2)
        assert z486 in (0, 1)
    assert mode in (0, -126, -198, -396, 1, 2)
    grid = gridof(s, z162, alpha, beta, z486)
    split = 2 * (1 - s)
    odd = (3, 5) if beta else (3,)
    X = [[F(0)] * 96 for _ in range(6)]
    D = defaultdict(F)
    bounds = {}
    listed = defaultdict(int)
    rates = defaultdict(F)
    demand = F(0)
    norm = 0

    def add(z, i, h, value):
        D[z if T[i][1] else 3 * (z // 3), i, h] += value

    sub = {}
    quota = defaultdict(F)
    limit = {}

    def part(z, l, u, h):
        assert (
            z in (0, 1)
            and 0 <= h < 6
            and (h < 2 or (z == 1 and z486 not in (0, 1)))
            and (z486 not in (0, 1) or missing != -1)
        )
        if (z, l, u, h) not in sub:
            J = 5 if z == z486 else 4
            M = 256 * 3**J
            points = [
                x
                for x in range(M)
                if x % 2**l == 2 * u
                and x % 3 == z
                and inside(x % 9 // 3, h)
                and (z != z486 or x % 243 != z + 3 * missing)
            ]
            nrows = (1 + h % 2) * 3 ** (J - 2) - (z == z486 and h == missing)
            assert len(points) == nrows * (256 // 2**l)
            data = Check(rows.Domain(points, 8, J), grid[l, u].groups)
            for m, prices0 in data.V.items():
                n = min(256 // 2**l, 256 // gcd(m, 256)) * min(
                    nrows, 3**J // gcd(m, 3**J)
                )
                fee = -((-n * S) // lcm(m, M))
                assert fee >= prices0[z]
                data.V[m] = tuple(c if i != z else fee for i, c in enumerate(prices0))
            sub[z, l, u, h] = data
        return sub[z, l, u, h]

    def high_part(z, l, u, i, y):
        if l == 1:
            X[z][i] += y
            return
        assert T[i][0] >= l
        amount = mu[i] * y
        if z >= 3:
            j0 = 24 + i % 24
            X[z][j0] += amount / mu[j0]
            for j in range(j0 + 24, i + 1, 24):
                add(z, j, u, amount / mu[j])
            return
        X[z][i % 24] += amount / mu[i % 24]
        for j in range(i % 24 + 24, i + 1, 24):
            for h in subtree(l, u, T[j][0], split):
                add(z, j, h, amount / mu[j])

    for (tag, z, *args), v in cert:
        assert type(v) == int and type(z) == int and z in Z
        assert all(type(a) == int for a in (args[:-1] if tag == "p" else args))
        if tag == "p":
            l, u, *choice, a, b, c, order = args
            assert len(choice) <= 1 and (not choice or 0 <= choice[0] < 6)
            child = choice[0] if choice else -1
            assert (
                z in (0, 1, 3, 5)
                and v > 0
                and (l, u) in grid
                and (l == 1 or z < 2 or (z in odd and l == 3 and u in (1, 3)))
            )
            d, price, w, r = test(
                z,
                2,
                a,
                b,
                c,
                5,
                0,
                order,
                data=[grid[l, u] if child < 0 else part(z, l, u, child)],
            )
            demand += v * d
            norm += v
            for m, y in price.items():
                listed[z, l, u, m, child] += v * y
            for m, y in r.items():
                rates[z, l, u, m, child] += v * y
            for i, y in enumerate(w):
                if not y:
                    continue
                if child >= 0 and T[i][1] == 2:
                    for digit in range(3):
                        if inside(digit, child):
                            quota[z, l, u, i, digit] += v * y
                    fraction = F(26, 27) if z == z486 and child == missing == 0 else 1
                    high_part(z, l, u, i - 8, v * y * mu[i] / mu[i - 8] * fraction)
                else:
                    high_part(z, l, u, i, v * y)
        elif tag == "t":
            l, u, i = args
            assert (
                z < 2
                and (l, u) in grid
                and 0 <= i < 96
                and T[i][0] >= l
                and T[i][1] == 2
            )
            limit[z, l, u, i] = -v
        elif tag == "H":
            (j,) = args
            assert v >= 0 and 0 <= j < len(grid[1, 0].forms)
            for i, sign in grid[1, 0].forms[j]:
                X[z][i] += v * sign / mu[i]
        elif tag == "D":
            h, j, i = args
            assert 24 <= j < i < 96 and v >= 0 and (z < 2 or z in odd and j >= 48)
            assert T[j][0] == T[i][0] and h in (
                (1, 3) if z >= 3 else groups(T[i][0], split)
            )
            assert all(a <= b for a, b in zip(T[j], T[i]))
            add(z, i, h, v)
            add(z, j, h, -v * mu[i] / mu[j])
        else:
            assert tag == "eq"
            (i,) = args
            assert (
                24 <= i < 96
                and (z < 2 or z in odd and i >= 48)
                and (T[i][1] or z % 3 == 0)
            )
            bounds[z, i] = -v
    for key in set(limit) | {k[:4] for k in quota}:
        z, l, u, i = key
        t = max(limit.get(key, 0), *(quota[key + (d,)] for d in range(3)))
        high_part(z, l, u, i, t)
        high_part(z, l, u, i - 8, -t * mu[i] / mu[i - 8])
    for i in range(24, 96):
        for z in (0, 1, *odd):
            if z >= 3 and i < 48 or z % 3 and not T[i][1]:
                continue
            t = max(D[z, i, h] for h in ((1, 3) if z >= 3 else groups(T[i][0], split)))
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

    low, tail, losses = charge(listed, rates, s, grid, z486, a352, mode)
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
    if losses:
        print(
            "relax",
            json.dumps(
                {
                    m: [(gap - x) * 10**15 // norm for x in delta]
                    for m, delta in losses.items()
                }
            ),
            flush=True,
        )


if __name__ == "__main__":
    K, E = prices.table(update, core)
    for name, *params in leaf_args:
        print(name, end=" ", flush=True)
        verify(json.load(gzip.open(here / name)), K, E, *map(int, params))
    print("PASS")
