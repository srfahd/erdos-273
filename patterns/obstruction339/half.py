"""Rational check of the additional half tests for the mode-0 obstruction."""

from functools import lru_cache
from itertools import product
from pathlib import Path
import sys, json

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "priorities"))
from barrier import check, active, g, D, F, mass, rows, Pair, Check, S, T

C, x, d = check(0)
assert d["ms"] == {"36": 11, "72": 35}
assert active(1, 126) and active(2, 198)
assert all(active(z, m) for z in range(3) for m in (88, 112))
raw = json.loads((here / "halfdata.json").read_text())
N = 10**10
f = {int(m): v for m, v in raw["y"].items()}
assert set(f) == {m for m in C.labels if not m % 4}
assert all(type(v) == int and 0 <= v <= N for v in f.values())
assert len(raw["dv"]) == 3 and all(
    len(l) == 72 and all(type(v) == int for v in l) for l in raw["dv"]
)
for z, count in enumerate((19, 17, 15)):
    menu = raw["menu"][str(z)]
    assert len(menu) == count
    assert all(all(type(n) == int for n in entry) for entry in menu)
    assert all(
        0 <= a <= 800
        and 0 <= b <= 857
        and 0 <= c <= 909
        and p in (5, 7, 11)
        and t in (0, 1)
        for a, b, c, p, t in menu
    )


def half(z, u, m):
    if not active(z, m):
        return 0
    if m % 4 == 2:
        return N
    return f[m] if u == 0 else N - f[m]


R = [[x[z][i] - x[z][i % 24] for i in range(96)] for z in range(3)]
DV = [[0] * 24 + l for l in raw["dv"]]
L = [
    (i, j)
    for i in range(96)
    for j in range(96)
    if sum(T[j]) - sum(T[i]) == 1 and all(v <= w for v, w in zip(T[i], T[j]))
]


assert all(
    0 <= DV[z][j] - DV[z][i] <= R[z][j] - R[z][i] for z in range(3) for i, j in L
)
assert all(DV[0][i] == DV[1][i] == DV[2][i] for i in range(96) if not T[i][1])
assert all(0 <= DV[z][i] <= R[z][i] for z in range(3) for i in range(96))


def setup(z, u):
    H = Check(rows.Domain([t for t in C.U if t // 2 % 2 == u], 4, 2), g)
    X = [x[z][i] - DV[z][i] if u else x[z][i % 24] + DV[z][i] for i in range(96)]
    assert all(X[i] <= X[j] for i, j in L)
    pair = {p: Pair(H.U, g, p) for p in (5, 7, 11)}
    order = sorted(pair[5].labels, key=lambda m: (-half(z, u, m), m))
    pure = sum(rows.third(H.U, m)[z] * half(z, u, m) / N for m in g[0][0])
    for m in (96, 192, 256, 768):
        for n in (162, 486):
            if active(z, n):
                pure -= F(half(z, u, m) * (2 if m == 256 else 6), N * m * n)
    base = pure - F(H.ms[z], 144)
    return H, X, pair, order, base


for z in range(3):
    for u in range(2):
        H, X, pair, order, base = setup(z, u)
        worst = F(10)
        for a, b, c, p, t in raw["menu"][str(z)]:
            price = pair[p].prices(z, {5: a, 7: b, 11: c}, t, order)
            low = F(sum((price[m] - 1) * half(z, u, m) for m in order), S * N)
            high = (
                sum(
                    v * q * w
                    for v, q, w in zip(mass, X, rows.tailweights(H.f[z], a, b, c))
                )
                / D
            )
            worst = min(worst, base + low + high)
        print("constant", z, u, len(raw["menu"][str(z)]), int(worst * 10**15))
        assert worst > 0

for z in range(3):
    for u in range(2):
        H, X, pair, order, base = setup(z, u)
        o = pair[5]
        A, B, *_ = map(max, zip(*o.labels.values()))

        @lru_cache(None)
        def price(r, a, b, c, t):
            old = o.f
            prof = [list(row) for row in old]
            for i in range(A * (B + 1)):
                if (min(4, i // (B + 1) + 1), min(2, i % (B + 1))) != r:
                    prof[z][i] = 0
            o.f = prof
            o.events.clear()
            vals = o.prices(z, {5: a, 7: b, 11: c}, t, order)
            o.f = old
            high = (
                sum(
                    v * q * w
                    for v, q, w, tag in zip(
                        mass, X, rows.tailweights(H.f[z], a, b, c), T
                    )
                    if tag[:2] == r
                )
                / D
            )
            h = high * (N * S) // 1
            # thresholds at both half-specific markers. All v2=1 markers have weight 1.
            cuts = sorted({N, 0, half(z, u, 88), half(z, u, 112)})
            y = [
                (
                    v1,
                    v2,
                    sum(
                        (vals[m] - 1) * min(v2 - v1, max(0, half(z, u, m) - v1))
                        for m in order
                    ),
                )
                for v1, v2 in zip(cuts, cuts[1:])
            ]
            return h, y

        ranks = list(product(range(2, 5), (1, 2)))
        worst = None
        count = 0
        for a, b, c in sorted({tuple(k[:3]) for k in raw["menu"][str(z)]}):
            for j, k, h, t in product(
                (0, 71, 142),
                (0, 45, 90),
                ((0, 71, 142) if z == 1 else (0, 45, 90) if z == 2 else (0,)),
                (0, 1),
            ):
                if b < j + h * (z == 1) or c < k + h * (z == 2):
                    continue
                score = base * (N * S) // 1
                for r in ranks:
                    b0 = b - (r[0] < 4) * j - h * (r[1] < 2 and z == 1)
                    c0 = c - (r[0] < 3) * k - h * (r[1] < 2 and z == 2)
                    h0, y = price(r, a, b0, c0, t)
                    score += h0
                    for i, (l, _, _) in enumerate(y):
                        # A marker of weight at most l is absent on this layer.
                        b1 = b0 - j * (r[0] >= 4 and half(z, u, 112) <= l)
                        c1 = c0 - k * (r[0] >= 3 and half(z, u, 88) <= l)
                        score += price(r, a, b1, c1, t)[1][i][2]
                count += 1
                if worst is None or score < worst:
                    worst = score
                    arg = (a, b, c, j, k, h, t)
        print("half-adaptive", z, u, count, worst // (10 * N), arg, flush=True)
        assert count == (326, 812, 758)[z] and worst > 0
print("PASS")
