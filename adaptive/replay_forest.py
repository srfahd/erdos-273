from core import CORE, EXTRA, Q
from functools import lru_cache
from math import gcd, lcm
from itertools import combinations
from collections import Counter
import sys

H = lcm(Q, *EXTRA) * 10**6
assert H == 16003008000000000


def mask(g, i):
    return sum(1 << j for j in range(i, Q, g))


overall = (1 << Q) - 1
r3, r5 = mask(6, 3), mask(6, 5)
A = (
    96,
    108,
    180,
    192,
    100,
    150,
    162,
    210,
    196,
    240,
    336,
    486,
    640,
    756,
    540,
    768,
    256,
    378,
    250,
    448,
    750,
    400,
)


@lru_cache(None)
def options(d):
    return tuple(mask(d, i) for i in range(d))


def calculate(M, F, a, b, cap):
    def mass(S):
        return 100 * S.bit_count() - a * (S & r3).bit_count() - b * (S & r5).bit_count()

    states = {}
    for m in M:
        table = {F & s: mass(F & s) * (H // lcm(m, Q)) for s in options(gcd(m, Q))}
        peak = max(table.values())
        states[m] = sorted((peak - v, s) for s, v in table.items() if peak - v < cap)

    def score(i, j, k):
        top = cap
        for u, x in states[i]:
            if u >= top:
                break
            for v, y in states[j]:
                if v + u >= top:
                    break
                top = min(top, u + v + k * mass(x & y))
            if top == 0:
                break
        return top

    forest = {i: {} for i in M}
    edges = []
    for i, j in combinations(M, 2):
        if Q % gcd(i, j):
            continue
        k = H // lcm(Q, i, j)
        v = score(i, j, k)
        if v >= cap:
            return True
        if v:
            edges.append((v, i, j, k))
    grp = {i: {i} for i in M}
    for v, i, j, k in sorted(edges, reverse=True):
        if i in grp[j]:
            continue
        forest[i][j] = forest[j][i] = k
        group = grp[i] | grp[j]
        for t in group:
            grp[t] = group
    while len(forest):
        i = next(i for i, adj in forest.items() if len(adj) <= 1)
        adj = forest.pop(i)
        choices = states.pop(i)
        if not choices:
            return True
        if not adj:
            cap -= min(u for u, x in choices)
            if cap <= 0:
                return True
            continue
        ((j, k),) = adj.items()
        del forest[j][i]
        new = []
        for cost, y in states[j]:
            if cost >= cap:
                continue
            best = cap - cost
            for u, x in choices:
                if u >= best:
                    break
                best = min(best, u + k * mass(y & x))
            if cost + best < cap:
                new.append((cost + best, y))
        states[j] = sorted(new)
    return False


def verify(row):
    raw, gap, a, b, *path = map(int, row.split())
    V = overall
    for m, u in zip(CORE, path):
        V &= ~options(m)[u]
    for k in (7, 14, 22, 44, 83):
        M = (A if k <= 22 else EXTRA)[:k]
        if calculate(M, V, a, b, gap) or calculate(M, V, 0, 0, raw * 100):
            return k
    raise ValueError(row)


if __name__ == "__main__":
    print(Counter(map(verify, open(sys.argv[1]))))
