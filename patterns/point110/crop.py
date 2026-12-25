"""One reduced-domain comparison on the supplied rational point."""

from check import rows, Pair, Check, F, S, D, N, mass
from pathlib import Path
import math, json, low

here = Path(__file__).resolve().parent
pt = json.loads((here / "point.json").read_text())
head = {4: 1, 6: 1, 12: 3, 16: 2, 18: 5, 36: 11, 72: 0, 108: 35}
g = rows.enumerate_labels()
for m in (36, 72, 108):
    del g[0][0][m]
U = rows.Domain(
    [u for u in range(432) if u % 4 == 2 and all(u % m != v for m, v in head.items())],
    4,
    3,
)
C = Check(U, g)
demand = F(C.ms[0], 432)
assert demand == F(1, 16)
placements = {int(m): choices for m, choices in pt["placements"].items()}
assert set(placements) == C.labels
assert all(len(u) == 1 and u[0][0] == N for u in placements.values())
active = {m for m, ((_, z, h),) in placements.items() if z == 0 and h in (1, 2)}
P = (96, 256, 768)
Q = (162, 486)
assert set(P + Q) <= active
assert all(rows.third(U, m)[0] == F(1, 3 * m if m == 256 else m) for m in P)
assert all(rows.third(U, m)[0] == F(3, 8 * m) for m in Q)
for m in P + Q:
    del g[0][0][m]
columns = 48 - (8 + 1 + 1)
height = 81 - (3 + 1)
n = 256 * 243
A = rows.Domain(
    [
        u
        for u in range(n)
        if u % 4 == 2 and u % 256 < 4 * columns and u % 3 == 0 and u % 243 < 3 * height
    ],
    8,
    5,
)
B = Check(A, g)
assert len(A) == B.ms[0] == columns * height
demand = F(len(A), n)
caps = {5: 449, 7: 306, 11: 273}
pair = Pair(A, g, 5)
order = sorted(pair.labels, key=lambda m: (m not in active, m))
prices = pair.prices(0, caps, 0, order)
listed = F(sum(prices[m] for m in prices if m in active), S)
pure = F(sum(C.V[m][0] for m in g[0][0] if m in active), S)
extra = sum(
    u * math.prod(F(1000, 1000 - a) for p, a in caps.items() if b % p == 0)
    for (_, b), u in low.remainders().items()
)
weights = rows.tailweights(B.f[0], *caps.values())
high = (
    sum(f * w * (x - d) for f, w, x, d in zip(mass, weights, pt["x"][0], pt["dv"][0]))
    / D
)
slack = listed + pure + high - demand
print("Raw slack upper bound, ceiling x 10^15", math.ceil(slack * 10**15))
print("Entire omitted low remainder, ceiling x 10^15", math.ceil(extra * 10**15))
print("Resulting deficit, floor x 10^15", math.floor((-slack - extra) * 10**15))
assert 0 > slack + extra
print("PASS")
