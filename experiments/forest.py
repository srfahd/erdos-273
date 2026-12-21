"""Extra overlap at the fixed 5040-core placement of barrier/weighted.md."""

from fractions import Fraction
from math import gcd, lcm
from core import Q, CORE, EXTRA, classes, D
from itertools import combinations

a = (0, 1, 0, 9, 2, 5, 5, 27, 6, 2, 2, 23, 28, 3, 106, 29)
U = 0
for m, r in zip(CORE, a):
    U |= classes(Q, m)[r]
Y = (1 << Q) - 1 - U


def prep(Y, m):
    v = classes(Q, gcd(Q, m))
    cnt = [(c & Y).bit_count() for c in v]
    top = max(cnt)
    return [(top - vv, c & Y) for vv, c in zip(cnt, v)]


def pair(L, extras):
    scores = {}
    for m, n in combinations(extras, 2):
        if Q % gcd(m, n):
            continue
        P = lcm(m, n, Q)
        x = sorted((w * (P // lcm(Q, m)), c) for w, c in L[m])
        y = sorted((w * (P // lcm(Q, n)), c) for w, c in L[n])
        best = P
        for u, c in x:
            if u >= best:
                break
            for v, d in y:
                if u + v >= best:
                    break
                best = min(best, u + v + (c & d).bit_count())
        if best:
            scores[m, n] = Fraction(best, P)
    return scores


L = {m: prep(Y, m) for m in EXTRA}
s = pair(L, EXTRA)
print("free", Y.bit_count(), "positive pair costs", len(s))
print("pair 96,108", s[96, 108])


def greedy(s):
    used = set()
    tot = Fraction()
    E = []
    for (m, n), x in sorted(s.items(), key=lambda x: -x[1]):
        if m not in used and n not in used:
            used.update((m, n))
            E.append((m, n))
            tot += x
    return tot, E


print("disjoint pairs", greedy(s)[0])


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
                b = D
                for w, c in Y:
                    if w >= b:
                        break
                    b = min(b, w + (a & c).bit_count() * cost)
                V[i] += b
        return V

    t = sum(min(calc(m)) for m in H if comp(m) == m)
    return Fraction(t, D), [(m, n) for m in H for n in H[m] if m < n]


bound, edges = tree(s)
print("forest", len(edges), "edges", bound)
if bound != Fraction(25305643, 5334336000):
    raise ArithmeticError("unexpected forest cost")
