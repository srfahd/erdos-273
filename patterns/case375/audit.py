"""Audit the middle certificate using different coordinates for high charges."""

import sys, runpy, gzip, json
from pathlib import Path
from math import lcm
from fractions import Fraction as Q

if not __debug__ or len(sys.argv) != 2:
    raise SystemExit("Run python3 -B audit.py /path/to/expanded/note-25")
D = str(Path(__file__).resolve().parent)
sys.argv = [D + "/check.py", str(Path(sys.argv[1]).resolve()), "--fast"]
module = runpy.run_path(D + "/check.py")
X = module["Verify"]("odd22", "")
cells = module["T"]
A = module["mass"]
K = module["K"]
W = module["W"]
G = module["G"]
E = module["E"]
S = module["S"]
B = module["B"]
DS = module["ds"]
assert X.X.tags[0] == X.X.tags[1] == X.X.tags[2]
assert X.X.tags[3] != X.X.tags[5]

assert all(isinstance(x, int) for x in G)
# Use an exact larger scale for signed mass multipliers.
Z = (0, 1, 2, 3, 5)
base = [cells.index((a, 0, c, d, e)) for a, b, c, d, e in cells]
N = lcm(B, *[m.numerator for m in A])
assert N % B == 0
unit = [int(Q(N, m)) for m in A]
assert all(q * m == N for m, q in zip(A, unit))
wts = [[[int(w * N) for w in row] for row in block] for block in W]
assert all(
    Q(w, N) == v for u, u_ in zip(wts, W) for r, r_ in zip(u, u_) for w, v in zip(r, r_)
)
scales = [Q(m, A[t]) for m, t in zip(A, base)]
r6 = [int(6 * m) for m in scales]
assert all(Q(r, 6) == m for r, m in zip(r6, scales))
seen = set()
period = lcm(4, 6, 12, 16, 18, 36, 72, 96, 108, 192)
mask = sum(
    1 << n
    for n in range(period)
    if n % 4
    and n % 6 != 1
    and n % 12 != 3
    and n % 16 != 3
    and n % 18 != 5
    and n % 36 != 17
    and n % 72 != 9
)
from itertools import product

pure = (96, 192, 108)
from functools import lru_cache


def union_price(z, has96, has108, has192):
    if z == 5:
        return 12 * has96 + 16 * has108 + 6 * has192
    # Analytic strip packing at period 1728.
    A = 18 * has96 + 9 * has192
    B = 16 * has108
    return A + B - A * B // 144


def calc(s, z, m, positive):
    hits = {i: sum(n % m == i for n in s) for i in range(m) if i % 2 * 3 + i % 3 == z}
    if positive:
        return max(i for i, v in hits.items() if v == max(hits.values()))
    return max(v for v in hits.values() if v < max(hits.values()))


@lru_cache(None)
def alternate(code):
    # Use the numerically last maximizing placement at every positive branch.
    s = [n for n in range(1728) if mask >> n & 1]
    skip = set()
    bound = None
    for bit, m, z in zip(code, pure, [3, 3, 5]):
        v = calc(s, z, m, bit == "1")
        if bit == "1":
            s = [n for n in s if n % m != v]
            skip.add(m)
        else:
            bound = m, z, v
    R = module["rows"]
    t = R.Domain(s, 6, 3)
    obj = R.Checker(t, module["g"])
    return obj, skip, bound


def audit(f, cert):
    rows, shifts, cuts = cert
    answer = X.check(f, cert)
    demand = 0
    slot = [0] * 6
    low = {m: [0] * 6 for m in X.obs}
    weights = [[0] * 96 for z in range(6)]
    for h, l in rows:
        z, prices, v = X.q(h) if type(h) == int else X.make(*h[:6], tuple(h[6]))
        demand += S * X.X.ms[z] * l
        slot[z] += l
        for m, p in zip(X.obs, prices):
            low[m][z] += l * p
        for t, a in enumerate(v):
            weights[z][t] += a * l * (N // B)
    demand //= X.X.mod
    if X.code:
        Y, skip, bound = alternate(X.code)
        assert X.X.mod == period and Y.ms == X.X.ms and Y.f == X.X.f and Y.V == X.X.V
        if bound is not None:
            m, q, n = bound
            low[m][q] = Q(n * S * slot[q], period).__ceil__()
    else:
        skip = set(pure)
        best = max(
            sum(slot[t] * union_price(t, i == t, j == t, k == t) for t in Z)
            for i, j, k in product(*[[f[m]] if m in f else Z for m in (96, 108, 192)])
        )
        demand -= Q(best * S, period).__ceil__()
    for m, prices in low.items():
        if m in skip:
            continue
        spec = m % 3 == 0 if type(m) == int else m[0] == 1
        if spec:
            p = prices
        else:
            p = [sum(prices[:3]), 0, 0, sum(prices[3:]), 0, 0]
        demand -= p[f[m]] if m in f else max(p)
    for z, col, k in shifts:
        for i, sig in X.X.forms[col]:
            weights[z][i] += unit[i] * sig * k
    cost = [0] * 96
    for h, pi, l in cuts:
        seen.add(h)
        direct = isinstance(W[h], DS.Direct)
        bound = isinstance(W[h], DS.Bound)
        if direct:
            assert len({z // 3 for z in pi[:3]}) == 1
        demand += l * G[h]
        for t, j in enumerate(base):
            if t == j:
                continue
            coefficients = [l * r[t] for r in wts[h]]
            M = max(coefficients)
            if not bound:
                cost[t] += M * 6
            if direct:
                if not bound:
                    cost[j] += r6[t] * (
                        max(sum(coefficients[:3]), sum(coefficients[3:])) - M
                    )
            else:
                for s in [0, 3]:
                    weights[s][j] -= (
                        r6[t] * M
                    )  # all b=0 costs store coefficients in units of 6N
            for z, k in zip(pi, coefficients):
                if z == 4:
                    continue
                weights[z][t] -= k
                if not direct:
                    weights[z][j] += r6[t] * k
    # Undo the scale mismatch in any b=0 shifts before optimising each cell.
    for z, col, k in shifts:
        for i, sig in X.X.forms[col]:
            if base[i] == i:
                weights[z][i] += 5 * unit[i] * sig * k
    for t, j in enumerate(base):
        if t == j:
            continue
        M = max(0, *[weights[z][t] for z in Z])
        cost[t] += 6 * M
        for s in [0, 3]:
            weights[s][j] += r6[t] * (sum(weights[z][t] for z in range(s, s + 3)) - M)
    for t, j in enumerate(base):
        if t != j:
            continue
        cost[t] += max(
            0, *[sum(weights[z][t] for z in range(s, s + 3)) for s in (0, 3)]
        )
    assert min(cost) >= 0
    m = Q(
        6 * N * demand - sum(a * b for a, b in zip(cost, K)) - max(cost) * E,
        6 * N * S * sum(l for h, l in rows),
    )
    assert m >= answer > 0 and m - answer < Q(1, 10**13), (m, answer)
    return answer


values = []
for tag in ["odd22", "both", "odd28"]:
    with gzip.open(D + "/" + tag + ".json.gz", "rt") as f:
        raw = json.load(f)
    tests = {"": module["Verify"](tag, "")}
    for i, leaf in enumerate(raw):
        if "" in leaf and (i % 83):
            continue
        for code, cert in leaf.items():
            if code not in tests:
                tests[code] = module["Verify"](tag, code)
            X = tests[code]
            values.append(audit(X.f[i], cert))
    print(tag, len(values), int(min(values) * 10**15))
print(
    "count",
    len(values),
    "margin",
    int(min(values) * 10**15),
    "masks",
    len(seen),
    sorted(seen),
)
