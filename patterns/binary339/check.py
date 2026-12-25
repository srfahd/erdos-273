"""Exact check for one family of low assignments in configuration 339.

Pass the absolute path to the released note-25 directory.  Add --fast to
use its compiled integer accelerator. No optimization package is required.
"""

from collections import defaultdict
import gzip
import json
import math
import os
import sys
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
here = Path(__file__).resolve().parent
src = Path(sys.argv[1]).resolve()
os.chdir(src)
sys.path.insert(0, str(src))
import low
import rows
from rows import F, SCALE as S, CELLS as T, MASS as mu

if "--fast" in sys.argv:
    from joint_fast import FastCheck as Check, FastPair as Pair
else:
    from joint_exact import JointCheck as Check, Pair


def read_table(fn):
    (scale, _, _, _, err), *data = [
        list(map(int, line.split())) for line in Path(fn).read_text().splitlines()
    ]
    assert scale == S and [tuple(line[:5]) for line in data] == T
    return [a - b for *_, a, b in data], err


K0, E0 = read_table("early/early.txt")
K1, E = read_table("outerx/high.txt")
K = [a + b for a, b in zip(K0, K1)]
assert E0 == 0 and E == 281437906704
assert sum(K0) == 829189206450314 and sum(K1) == 272896066954993
rem = low.remainders()
g = rows.enumerate_labels()
# A canonical period with the required sorted row widths.  The addresses
# in the statement concern only the specified low digits.
for m in (36, 72, 96, 108, 162, 192, 256, 486):
    del g[0][0][m]
n = 2**8 * 3**5
W = ((64, 64, 64), (47, 43, 39))
H = ((81, 78, 71), (81, 78, 80))
BINS = (
    [x for x in range(256) if x % 4 == 0],
    [x for x in range(256) if x % 4 == 2 and x % 16 != 2],
)


def keep(x):
    z = x % 3
    if x % 2:
        return z == 2 and x % 8 == 7 and x % 9 == 8
    s = x // 2 % 2
    return x % 256 in BINS[s][: W[s][z]] and x % 243 // 3 < H[s][z]


U = rows.Domain([x for x in range(n) if keep(x)], 8, 5)
X = Check(U, g)
Z = (0, 1, 2, 3, 5)
assert X.ms == [8991, 8346, 7664, 0, 0, 864]
halves = [
    Check(rows.Domain([x for x in U if x // 2 % 2 == s], 8, 5), g) for s in range(2)
]
assert [v.ms[:3] for v in halves] == [[5184, 4992, 4544], [3807, 3354, 3120]]
assert all(all(not f for f in B.f[2][:3]) for B in halves)


# Upper bounds for arbitrary sets of binary and ternary digits of the
# indicated sizes. The canonical addresses never determine pure prices.
def rect(w, h, a, b):
    return min(F(1), F(w * 2**a, 256)) * min(F(1), F(h * 3**b, 243))


for m, (a, b, *_) in g[0][0].items():
    assert m == 2**a * 3**b
    for s, B in enumerate(halves + [X]):
        prices = []
        for z in range(3):
            values = [rect(W[d][z], H[d][z], a, b) for d in ((s,) if s < 2 else (0, 1))]
            prices.append(rows.up((max(values) if a > 1 else sum(values)) / m))
        prices.extend([0, 0, rows.up(rect(32, 27, a, b) / m)])
        assert all(x >= y for x, y in zip(prices, B.V[m]))
        B.V[m] = tuple(prices)

pairs = {}


required = {10: None, 22: None, 30: 0, 42: 1, 66: 2}
assert all(
    m in X.labels and m % 4 == 2 and (m % 3 != 0) == (z is None)
    for m, z in required.items()
)


def test(z, s, i, j, k, p, t, order):
    assert z in (0, 1, 2, 5) and p in (5, 7, 11) and t in (0, 1)
    assert 0 <= i <= 800 and 0 <= 7 * j <= 6000 and 0 <= 11 * k <= 10000
    assert s in (0, 1, 2) and (z != 5 or s == 2)
    B = X if s == 2 else halves[s]
    if (B, p) not in pairs:
        pairs[B, p] = Pair(B.U, g, p)
    pair = pairs[B, p]
    assert all(type(a) == int for a in order) and sorted(order) == sorted(pair.labels)
    caps = (i, j, k)
    v = pair.prices(z, dict(zip((5, 7, 11), caps)), t, order)
    v.update({m: y[z] for m, y in B.V.items()})
    assert set(v) == X.labels
    weights = rows.tailweights(B.f[z], *caps)
    rates = {
        b: math.prod(F(1000, 1000 - h) for q, h in zip((5, 7, 11), caps) if b % q == 0)
        for b in low.RAD
    }
    return F(B.ms[z], n), v, weights, rates


def verify(cert):
    weights = [[F(0)] * 96 for _ in range(6)]
    delta = defaultdict(F)
    rates = defaultdict(F)
    listed = defaultdict(F)
    demand = fee = F(0)
    norm = 0

    def dv(z, i, y):
        delta[z if T[i][1] else 0, i] += y

    for (tag, *args), v in cert:
        assert type(v) == int and type(tag) == str
        if tag == "p":
            assert all(type(a) == int for a in args[:-1])
        else:
            assert all(type(a) == int or a is None for a in args)
        if tag == "p":
            assert v > 0
            z, s = args[:2]
            d, price, w, r = test(*args)
            demand += v * d
            for m, u in price.items():
                listed[z, s, m] += v * u
            norm += v
            for i, y in enumerate(w):
                if s == 2:
                    weights[z][i] += v * y
                elif i < 24:
                    assert y == 0
                else:
                    if s == 0:
                        weights[z][i % 24] += v * y * mu[i] / mu[i % 24]
                    else:
                        weights[z][i] += v * y
                    dv(z, i, v * y * (1 - 2 * s))
            for b in low.RAD:
                rates[z, s, b] += v * r[b]
        elif tag == "H":
            z, j = args
            assert v >= 0 and z in Z and 0 <= j < len(X.forms)
            for i, sign in X.forms[j]:
                weights[z][i] += v * sign / mu[i]
        elif tag in ("d0", "d1"):
            z, i, j = args
            assert v >= 0 if tag == "d0" else v <= 0
            assert z in (0, 1, 2) and 24 <= j < 96
            if i is not None:
                assert 24 <= i < 96 and all(a <= b for a, b in zip(T[i], T[j]))
            for a, sign in ((i, -1), (j, 1)):
                if a is None:
                    continue
                dv(z, a, v * sign * mu[j] / mu[a])
                if tag == "d1":
                    weights[z][a] -= v * sign * mu[j] / mu[a]
                    weights[z][a % 24] += v * sign * mu[j] / mu[a % 24]
        else:
            raise ValueError("Unknown record")
    assert norm > 0
    # Residual coefficients on D_0 are bounded by 0 <= D_0 <= X.
    for (z, i), v in delta.items():
        weights[z][i] += max(F(0), v)

    def charge(values, m, specific, shared, bound):
        options = [(z,) for z in Z] if specific else [(0, 1, 2), (3, 5)]
        if bound:
            options = [(required[m],)] if specific else [(0, 1, 2)]
        return max(
            sum(
                values[z, 2, m]
                + (values[z, 0, m] + values[z, 1, m] if shared else values[z, s, m])
                for z in zs
            )
            for zs in options
            for s in (0, 1)
        )

    costs = {
        m: charge(listed, m, not m % 3, m % 4 != 0, m in required) for m in X.labels
    }
    fee = F(sum(costs.values()), S)
    tail = sum(rem[j, b] * charge(rates, b, j, False, False) for j, b in rem)
    # First maximize over the specific coefficients. Then use the common cells.
    common = [[F(0)] * 96 for _ in range(2)]
    cell = [F(0)] * 96
    for i, (_, b, *_) in enumerate(T):
        base = i - 8 * b
        rho = max(F(0), *(w[i] for w in weights)) if b else F(0)
        cell[i] += rho
        for s in (0, 1):
            common[s][base] += (mu[i] / mu[base]) * (
                sum(weights[z][i] for z in range(3 * s, 3 * s + 3)) - rho
            )
    for i, (_, b, *_) in enumerate(T):
        if not b:
            cell[i] += max(F(0), common[0][i], common[1][i])
    high = (sum(r * u for r, u in zip(cell, K)) + E * max(cell)) / S
    margin = (demand - fee - tail - high) / norm
    for key, v in (
        ("demand", demand),
        ("listed", fee),
        ("remainder", tail),
        ("high", high),
    ):
        print(key, "floor at 10^15", v * 10**15 // norm)
    print("margin floor at 10^15", margin * 10**15 // 1)
    assert margin > 0
    print("PASS")


if __name__ == "__main__":
    with gzip.open(here / "cert.json.gz", "rt") as f:
        certificate = json.load(f)
    print("listed labels", len(X.labels), "fixed assignments", len(required))
    for tag in ("p", "H", "d0", "d1"):
        print(tag, sum(k[0] == tag for k, v in certificate))
    verify(certificate)
