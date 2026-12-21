"""Solapamiento en la disposición adversa de Erdős 273. Adaptado de experiments/forest.py."""

from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt, lcm

CORE = (4, 6, 10, 12, 16, 18, 30, 36, 40, 60, 28, 42, 70, 72, 112, 126)
Q = lcm(*CORE)


def allowed(m):
    t = m
    for p in (2, 3, 5, 7):
        while t % p == 0:
            t //= p
    return t == 1 and m >= 4 and all((m + 1) % p for p in range(2, isqrt(m + 1) + 1))


EXTRA = tuple(m for m in range(4, 10001, 2) if m not in CORE and allowed(m))
D = lcm(Q, *EXTRA)


@lru_cache(None)
def classes(n, g):
    word = ((1 << n) - 1) // ((1 << g) - 1)
    return tuple(word << j for j in range(g))


assert D % Q == 0
from itertools import combinations


a = (0, 1, 1, 9, 2, 5, 15, 11, 14, 27, 26, 18, 10, 65, 78, 53)
wt = 10000
wx = 8536
C3 = classes(Q, 6)[3]
C5 = classes(Q, 6)[5]


@lru_cache(maxsize=200000)
def measure(c):
    return (
        wt * c.bit_count()
        + (wx - wt) * (c & C3).bit_count()
        + (wx - wt) * (c & C5).bit_count()
    )


U = 0
for m, r in zip(CORE, a):
    U |= classes(Q, m)[r]
Y = (1 << Q) - 1 - U


anchors = [(96, 10), (108, 17), (100, 19), (196, 14)]
base = [
    (180, 123),
    (210, 192),
    (240, 22),
    (280, 230),
    (336, 330),
    (420, 318),
    (630, 503),
    (1008, 954),
]
EXTRA = tuple(m for m in EXTRA if m not in dict(anchors + base))
for m, r in base:
    Y &= ~classes(Q, m)[r]
ROOT = 1
regions = {0: Y}
for i, (m, r) in enumerate(anchors):
    p = m // gcd(m, Q)
    mask = classes(Q, gcd(m, Q))[r]
    ROOT *= p
    new = {}
    for k, t in regions.items():
        if t & mask:
            new[k + (1 << i)] = t & mask
        if t & ~mask:
            new[k] = t & ~mask
    regions = new
T = {}
for s in range(1 << len(anchors)):
    T[s] = []
    for k, t in regions.items():
        w = ROOT
        for i, (m, r) in enumerate(anchors):
            if k & ~s & (1 << i):
                p = m // gcd(m, Q)
                w = w // p * (p - 1)
        T[s].append((w, t))


@lru_cache(maxsize=200000)
def M(s, c):
    return sum(w * measure(c & t) for w, t in T[s] if c & t)


def touch(m):
    return sum(1 << i for i, (u, _) in enumerate(anchors) if Q % gcd(u, m))


touches = {n: touch(n) for n in EXTRA}


def prep(Y, m):
    v = classes(Q, gcd(Q, m))
    ts = touch(m)
    masks = {c & Y for c in v}
    for i, (u, r) in enumerate(anchors):
        if ts & (1 << i):
            sel = classes(Q, gcd(Q, u))[r]
            masks |= {c & ~sel for c in masks}
    cnt = [M(ts, c) for c in masks]
    top = max(cnt)
    return sorted((top - w, c) for w, c in zip(cnt, masks))


def pair(L, extras):
    scores = {}
    for m, n in combinations(extras, 2):
        if Q % gcd(m, n):
            continue
        P = lcm(m, n, Q)
        x = sorted((w * (P // lcm(Q, m)), c) for w, c in L[m])
        y = sorted((w * (P // lcm(Q, n)), c) for w, c in L[n])
        best = P * wt * ROOT
        for u, c in x:
            if u >= best:
                break
            for v, d in y:
                if u + v >= best:
                    break
                best = min(best, u + v + M(touches[m] | touches[n], c & d))
        if best:
            scores[m, n] = Fraction(best, P)
    return scores


L = {m: prep(Y, m) for m in EXTRA}
s = pair(L, EXTRA)
print("free", Y.bit_count(), "positive pair costs", len(s))


def tree(s):
    G = {}

    def comp(v):
        if v not in G:
            G[v] = v
        if G[v] != v:
            G[v] = comp(G[v])
        return G[v]

    from collections import defaultdict

    H = defaultdict(list)
    for (m, n), x in sorted(s.items(), key=lambda x: -x[1]):
        if comp(m) != comp(n):
            G[comp(m)] = comp(n)
            H[m].append(n)
            H[n].append(m)

    def calc(m, par=0):
        V = [w * (D // lcm(Q, m)) for w, _ in L[m]]
        for n in H[m]:
            if n == par:
                continue
            mn = calc(n, m)
            cost = D // lcm(m, n, Q)
            Y = sorted((w, c) for w, (_, c) in zip(mn, L[n]))
            for i, (_, a) in enumerate(L[m]):
                b = D * wt * ROOT
                for w, c in Y:
                    if w >= b:
                        break
                    b = min(b, w + M(touches[m] | touches[n], a & c) * cost)
                V[i] += b
        return V

    t = sum(min(calc(m)) for m in H if comp(m) == m)
    return Fraction(t, D), [(m, n) for m in H for n in H[m] if m < n]


bound, edges = tree(s)
print("forest", len(edges), "edges", bound)


print("gain", float(bound / (ROOT * wt)))
from math import prod, isqrt
from fractions import Fraction as F


def terms(n):
    for p in (2, 3, 5, 7):
        while n % p == 0:
            n //= p
    return n == 1


def prime(n):
    return all(n % p for p in range(2, isqrt(n) + 1))


V = F(M(0, Y), Q * ROOT * wt)
total = F(35, 16)


def enum(i=0, k=1, maxn=10**8):
    if i == 4:
        if k % 2 == 0:
            yield k
        return
    p = (2, 3, 5, 7)[i]
    while k <= maxn:
        yield from enum(i + 1, k, maxn)
        k *= p


A = F(0)
assert len(EXTRA) == len(set(EXTRA))
for n in enum():
    total -= F(1, n)
    if n < 4 or n in CORE or n in dict(base + anchors) or not prime(n + 1):
        continue
    s = touch(n)
    v = max(M(s, c & Y) for c in classes(Q, gcd(Q, n)))
    A += F(v, lcm(Q, n) * ROOT * wt)
if total < 0:
    raise ValueError(total)
print(
    "exact selected threshold",
    float(V),
    float(A),
    float(total),
    float(V - A - total + bound / (ROOT * wt)),
    V - A - total + bound / (ROOT * wt),
)
