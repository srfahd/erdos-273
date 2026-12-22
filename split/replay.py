"""Second core search using the same stage costs and pruning forest leaves."""

from split.check import run
from core import EXTRA
from itertools import combinations
from functools import lru_cache
from math import gcd, lcm
from replay import check, H, L, cols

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
assert set(A) <= set(EXTRA) and len(A) == len(set(A))
periods = {m: cols(gcd(m, L)) for m in A}
edges = [(m, n, H // lcm(m, n, L)) for m, n in combinations(A, 2) if L % gcd(m, n) == 0]
stats = [0, 0]


@lru_cache(maxsize=5000)
def forest(U, left):
    stats[0] += 1
    r = {}
    for m in A:
        ex = H // lcm(m, L)
        counts = [((c & U).bit_count() * ex, c & ~U) for c in periods[m]]
        v = min(counts)[0]
        r[m] = [(t - v, a) for t, a in counts if t - v < left]
    good = []
    for m, n, w in edges:
        t = min(u + v + (x & y).bit_count() * w for u, x in r[m] for v, y in r[n])
        if t >= left:
            return True
        if t > 0:
            good.append((t, m, n, w))
    components = {m: frozenset([m]) for m in A}
    adj = {m: {} for m in A}
    for _, m, n, w in sorted(good, reverse=True):
        if components[m] != components[n]:
            s = components[m] | components[n]
            components.update(dict.fromkeys(s, s))
            adj[m][n] = adj[n][m] = w
    stats[1] += 1
    while any(adj.values()):
        m = next(m for m in A if len(adj[m]) == 1)
        n, w = adj[m].popitem()
        del adj[n][m]
        r[n] = [
            (t + min(u + w * (x & y).bit_count() for u, y in r[m]), x) for t, x in r[n]
        ]
        del r[m]
    total = sum(min(t for t, x in row) for row in r.values())
    return total >= left


def search(weights, threshold, leaf_bonus):
    # Rebuild the forest by eliminating leaves, independently of leaf_bonus.
    result = check(weights, threshold, leaf_test=forest)
    print("leaf tests", stats[0], "forests", stats[1])
    return result


if __name__ == "__main__":
    run(search)
