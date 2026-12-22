from split.replay import forest, stats
from replay import H, L, check, cols
from fractions import Fraction as F
from math import gcd, isqrt, prod

N = 10**6 + 2
sieve = bytearray([1]) * N
for p in range(2, isqrt(N) + 1):
    if sieve[p]:
        sieve[p * p :: p] = bytes(1 + (N - 1 - p * p) // p)
factors = [[] for i in range(N // 2)]
for p in range(11, N // 2):
    if sieve[p]:
        for i in range(p, N // 2, p):
            factors[i].append(p)


def cap(p):
    a = next(
        x
        for b, x in (
            (11, 157),
            (13, 162),
            (17, 170),
            (19, 174),
            (31, 191),
            (41, 212),
            (53, 230),
            (89, 239),
            (127, 230),
            (709, 200),
            (N, 300),
        )
        if p <= b
    )
    return F(a, 100)


got = {}
for i in range(2, N // 2):
    if not sieve[2 * i + 1]:
        continue
    k = len(factors[i])
    if k >= 4 or (k == 3 and i % 3 == 0):
        got[2 * i] = prod(
            cap(p) ** (1 + (p <= 53 and i % (p * p) == 0)) for p in factors[i]
        ) / (2 * i)
del factors
th = F(1, 50000)
active = [(gcd(m, L), w) for m, w in got.items() if w > th]
print("all", len(got), "active", len(active), "max", max(got.values()), flush=True)
rows = []
for g in set(g for g, w in active):
    w = [w for d, w in active if d == g]
    t = L // g
    costs = [-(-sum(max(0, x * k / t - th) for x in w) * H // 1) for k in range(t + 1)]
    rows.append((cols(g), costs, t))


def pay(U):
    x = 150 * H // 50000
    for cells, costs, t in rows:
        k = 0
        for c in cells:
            k = max(k, t - (U & c).bit_count())
            if k == t:
                break
        x += costs[k]
    return x


import sys

xs = {int(g): F(int(w), 10**15) for g, w in map(str.split, open(sys.argv[1]))}
assert len(xs) == 48
check(xs, F(157900, 10**6), pay, forest)
print("forest", stats, flush=True)
