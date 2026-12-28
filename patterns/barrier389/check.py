"""Exact obstruction in a specified family of binary tests at (10,6)."""

import gzip, json, sys, math, itertools
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.check import free, core, update, Check, rows, rem
from halves339.check import test, T, S, F, mu, basic
from high389 import prices

P = 10**11
Z = (0, 1, 3, 5)

common = [
    (0, 0, 0),
    (248, 306, 286),
    (400, 163, 286),
    (200, 143, 182),
    (449, 306, 273),
    (600, 143, 91),
    (0, 143, 91),
    (248, 163, 286),
    (200, 163, 196),
    (200, 143, 286),
    (200, 286, 286),
    (200, 163, 182),
    (400, 143, 182),
    (200, 143, 273),
]
caps = {
    True: sorted(
        set(
            common
            + list(
                itertools.product(
                    [200, 248, 400, 449], [143, 163, 286, 306], [273, 286]
                )
            )
        )
    ),
    False: sorted(
        set(
            common
            + list(
                itertools.product(
                    [0, 200, 248], [0, 143, 163, 286, 306], [91, 182, 196, 273, 286]
                )
            )
        )
    ),
}


def groups(a, q):
    if a == 2:
        return [0, 1]
    if a == 3:
        return list(range(4))
    return [0, 1, 2, 3, q + 4]


def high(X, D, q, K):
    for z in Z:
        assert len(X[z]) == 96 and all(type(v) == int and v >= 0 for v in X[z])
        for form in rows.forms():
            assert sum(X[z][i] * sign for i, sign in form) >= 0, (z, form)
    for z in (0, 1):
        assert len(D[z]) == 72
        for i in range(24, 96):
            v = D[z][i - 24]
            assert len(v) == len(groups(T[i][0], q)) and all(
                type(x) == int and x >= 0 for x in v
            )
            assert sum(v) == X[z][i] - X[z][i - 24]
            if not T[i][1]:
                assert D[0][i - 24] == D[1][i - 24]
            for j in range(24, i):
                if T[j][0] == T[i][0] and all(x <= y for x, y in zip(T[j], T[i])):
                    assert all(x <= y for x, y in zip(D[z][j - 24], v)), (z, j, i)
    for i, j in enumerate(basic):
        assert X[0][j] == X[1][j] and X[3][j] == X[5][j]
        used = X[0][j] + X[3][j] + sum(X[z][i] - X[z][j] for z in Z)
        assert used * mu[i] * S <= K[i] * P, (i, float(used * mu[i] * S / (K[i] * P)))


def price(X, D, q, z, l, u, i):
    if l == 1:
        return X[z][i]
    value = X[z][i % 24]
    for j in range(i % 24 + 24, i + 1, 24):
        a = T[j][0]

        def branch(h):
            return h if a == 4 and h % 4 == q else h % 2 ** (min(a, 3) - 1)

        keep = {branch(h) for h in range(u, 8, 2 ** (l - 1))}
        value += sum(c for k, c in zip(groups(a, q), D[z][j - 24]) if k in keep)
    return value


def grid(side):
    head = {
        96: (27, 11)[side],
        108: (23, 3)[side],
        192: (11, 27)[side],
        256: (43, 59)[side],
        768: 23,
    }
    U = set(free(10, 6))
    live = [
        x
        for x in range(6912)
        if x % 144 in U and all(x % m != r for m, r in head.items())
    ]
    g = rows.enumerate_labels()
    for m in (36, 72, *head):
        del g[0][0][m]
    q = 2 * (1 - side)
    for l in range(1, 5):
        for u in (range(2 ** (l - 1)) if l < 4 else (q, q + 4)):

            def take(U, a, b):
                return Check(
                    rows.Domain([x for x in U if x // 2 % 2 ** (l - 1) == u], a, b), g
                )

            c = take(live, 8, 3)
            if l > 1:
                c.V = take(sorted(U), 4, 2).V
            for z in Z if l == 1 else (0, 1):
                yield z, l, u, c


def run(side, data, K):
    placements, x, d = data
    X = {int(k): v for k, v in x.items()}
    D = {int(k): v for k, v in d.items()}
    q = 2 * (1 - side)
    high(X, D, q, K)
    print("high pass", side, flush=True)
    loc = {}
    for m, choices in placements:
        if type(m) == list:
            m = tuple(m)
        t = math.gcd(48, m) if type(m) == int else 16 * 3 ** m[0]
        assert m not in loc and all(
            type(r) == type(v) == int and 0 <= r < t and v > 0 for r, v in choices
        )
        assert len(choices) == 1
        assert sum(v for r, v in choices) == P
        spec = {
            10: (2, 0),
            22: (2, 0),
            28: (4, 0),
            40: (8, 2 * side),
            70: (2, 0),
            88: (8, 2 * q),
            100: (4, 2 * side),
            112: (16, 2 * q),
            30: (6, 0),
            60: (6, 0),
            42: (6, 4),
            66: (6, 4),
        }
        if m in spec:
            n, u = spec[m]
            assert all(r % n == u for r, v in choices)
        if m == 60:
            assert all(r % 4 == 2 * (1 - side) for r, v in choices)
        loc[m] = (t, choices)
    counts, lowest = 0, F(1)
    for z, l, u, C in grid(side):
        assert (
            len(C.V) == 28
            and len(C.labels) == 545
            and set(loc) == set(C.labels) | set(rem)
        )

        def fraction(m):
            n, c = loc[m]
            return sum(
                v
                for r, v in c
                if (r - (2 * u + z // 3)) % math.gcd(n, 2**l) == 0
                and (n % 3 or r % 3 == z % 3)
            )

        w = {m: fraction(m) for m in loc}
        order = sorted(set(C.labels) - set(C.V), key=lambda m: (-w[m], m))
        xw = [price(X, D, q, z, l, u, i) * mu[i] for i in range(96)]
        for a, b, c in caps[z < 2]:
            area, pr, highs, rates = test(z, 2, a, b, c, 5, 0, order, data=[C])
            listed = F(sum(w[m] * max(0, f - 1) for m, f in pr.items()), S)
            tail = sum(w[j, g] * rates[g] * v for (j, g), v in rem.items())
            total = listed + tail + sum(v * y for v, y in zip(highs, xw))
            gap = total / P - area
            counts += 1
            if gap < lowest:
                lowest = gap
                focus = (z, l, u, a, b, c)
    print(
        "side",
        side,
        "tests",
        counts,
        "minimum",
        lowest * 10**15 // 1,
        "at",
        focus,
        flush=True,
    )
    assert counts == 862 and lowest > F(1, math.lcm(2916, 65536))


if __name__ == "__main__":
    K, E = prices.table(update, core)
    data = json.load(gzip.open(here / "points.json.gz"))
    assert set(data) == {"0", "1"}
    for s in [0, 1]:
        run(s, data[str(s)], K)
    print("PASS")
