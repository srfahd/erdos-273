from core import *
from itertools import combinations


def weighted_discount(U, a, b, k):
    r3, r5 = classes(Q, 6)[3::2]

    def count(z, a=a, b=b):
        return 100 * z.bit_count() - a * (r3 & z).bit_count() - b * (r5 & z).bit_count()

    free = ((1 << Q) - 1) ^ U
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
    if k > 22:
        A = EXTRA[:k]
    else:
        A = A[:k]
    opts = {}
    for m in A:
        assert m in EXTRA
        a = [free & c for c in classes(Q, gcd(m, Q))]
        top = max(count(x) for x in a)
        opts[m] = sorted(((top - count(x)) * (D // lcm(Q, m)), x) for x in a)
    edges = []
    for i, j in combinations(opts, 2):
        if Q % gcd(i, j):
            continue
        p = D // lcm(Q, i, j)
        w = 100 * D
        for a, x in opts[i]:
            if a >= w:
                break
            for b, y in opts[j]:
                if a + b >= w:
                    break
                w = min(w, a + b + count(x & y) * p)
        if w:
            edges.append((w, i, j, p))
    par = {m: m for m in A}
    adj = {m: [] for m in A}

    def root(m):
        while m != par[m]:
            m = par[m]
        return m

    for w, i, j, p in sorted(edges, reverse=True):
        if root(i) != root(j):
            par[root(i)] = root(j)
            adj[i].append((j, p))
            adj[j].append((i, p))

    def solve(i, prev):
        r = list(opts[i])
        for j, p in adj[i]:
            if j == prev:
                continue
            u = solve(j, i)
            for k, (a, x) in enumerate(r):
                w = 100 * D
                for b, y in u:
                    if b >= w:
                        break
                    w = min(w, b + count(x & y) * p)
                r[k] = (a + w, x)
        return sorted(r)

    return sum(solve(i, 0)[0][0] for i in A if adj[i] and par[i] == i)


def verify(line):
    H = 10**6 * lcm(Q, *EXTRA)
    need, wn, a, b, *r = map(int, line.split())
    assert len(r) == len(CORE)
    U = 0
    for m, j in zip(CORE, r):
        U |= classes(Q, m)[j]
    for k in (7, 14, 22, 44, 83):
        for aa, bb, n in ((a, b, wn), (0, 0, 100 * need)):
            gap = n * (D // H)
            d = weighted_discount(U, aa, bb, k)
            if d >= gap:
                return k, d - gap
    return -1, d - gap
