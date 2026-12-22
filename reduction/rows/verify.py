import small_exact as e
import numpy as np
from math import gcd, lcm, isqrt
from fractions import Fraction as F

base = list(zip(e.CORE, e.a)) + e.base
B = lcm(*(m for m, r in base + e.anchors))
assert B == 1058400
assert all(e.allowed(m) for m, r in base + e.anchors)
assert len(dict(base + e.anchors)) == 28
idx = np.arange(B)
free = np.ones(B, dtype=np.int64)
for m, r in base:
    free[idx % m == r] = 0
for m, r in e.anchors:
    g = gcd(m, e.Q)
    p = m // g
    assert p in (2, 3, 5, 7)
    v = p
    while e.Q % (v * p) == 0:
        v *= p
    a = [j for j in range(r, m, g) if j // v % p == 0]
    assert len(a) == 1
    free[idx % m == a[0]] = 0
W = free * np.array(e.weights)[idx % 6]
assert F(int(W.sum()), B * 10000) == e.V


def agg(g):
    return W.reshape(-1, g).sum(axis=0).max()


from functools import lru_cache

agg = lru_cache(None)(agg)
A = F()
for m in e.enum():
    if m in dict(base + e.anchors) or m < 4 or not e.allowed(m):
        continue
    g = gcd(B, m)
    A += F(int(agg(g)), 10000 * lcm(B, m))
assert A == e.A
# Compress via tensor rows in base p. A sorted digit is axis -2, index by consecutive CRT shifts.
for p, r, b in [
    (2, 2, 32),
    (2, 4, 32),
    (2, 8, 32),
    (3, 3, 27),
    (5, 1, 25),
    (7, 1, 49),
    (2, 16, 32),
    (3, 9, 27),
    (5, 5, 25),
    (7, 7, 49),
]:
    inv = pow(B // b, -1, b)
    T = (np.arange(b) * inv % b) * (B // b)
    T2 = (np.arange(B // b) * pow(b, -1, B // b) % (B // b)) * b
    ids = ((T[:, None] + T2[None, :]) % B).reshape(-1, p, r, B // b)
    free[ids] = np.sort(free[ids], axis=1)[:, ::-1, :, :]
den = np.gcd(idx // 2, 16) * np.gcd(idx // 3, 9) * np.gcd(idx, 1225)
rows = np.array([np.bincount(den[j::6], weights=free[j::6]) for j in range(6)], int)
gcp = np.bincount(den)
for line in open("prices"):
    g, c, *t = map(int, line.split())
    assert gcp[g] == c and np.array_equal(rows[:, g], t)
print("Rechecked all individual small classes and 135 prices.")
from collections import defaultdict

Fedges = defaultdict(list)
vis = set()
for m, n in e.edges:
    Fedges[m].append(n)
    Fedges[n].append(m)
D = lcm(B, *e.EXTRA)


@lru_cache(None)
def A(g):
    return W.reshape(-1, g).sum(axis=0).tolist()


def dfs(m, p=0):
    assert m not in vis
    vis.add(m)
    g = gcd(m, B)
    mx = max(A(g))
    cur = [(mx - a) * (D // lcm(B, m)) for a in A(g)]
    for n in Fedges[m]:
        if n == p:
            continue
        sub = dfs(n, m)
        f = gcd(n, B)
        r = gcd(f, g)
        assert r == gcd(m, n)
        P = lcm(f, g)
        mul = D // lcm(m, n, B)
        incompatible = [
            min((s for j, s in enumerate(sub) if j % r != b), default=1000 * D * 10000)
            for b in range(r)
        ]
        sf = [incompatible[j % r] for j in range(g)]
        for i, a in enumerate(A(P)):
            sf[i % g] = min(sf[i % g], sub[i % f] + a * mul)
        cur = [x + y for x, y in zip(cur, sf)]
    return cur


v = sum(min(dfs(m)) for m in list(Fedges) if m not in vis)
assert F(v, D) == e.bound / e.ROOT
print("Forest value", v, D)
