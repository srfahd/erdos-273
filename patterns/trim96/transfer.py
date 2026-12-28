"""Audit the 50 exceptions on original positions, including post-removal widths."""

from collections import Counter
from functools import cache
from itertools import product, combinations
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("Enable assertions")


def classes():
    m = 2
    while m <= 10**6:
        n = m
        while n <= 10**6:
            if n > 2 and n not in (4, 6, 12, 16, 18, 36, 72) and all(
                (n + 1) % k for k in range(2, isqrt(n + 1) + 1)
            ):
                yield n
            n *= 3
        m *= 2


old = {gcd(144, m) for m in classes()}
new = {gcd(864, m) for m in classes() if m not in (96, 108)}
assert old == {16, 18, 36, 48, 72, 144}
assert new == {32, 54, 96, 108, 216, 288, 432, 864}


def free(a, b):
    head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: a, 72: b}
    U = [x for x in range(144) if all(x % m != r for m, r in head.items())]
    assert [x for x in U if x % 2] == [x for x in range(1, 144, 2) if x % 6 != 1]
    even = [[x for x in U if x % 6 == v] for v in (0, 4)]
    assert sum(map(len, even)) + 48 == len(U)
    return tuple(tuple(xs) for xs in sorted(even, key=len))


def widths(U, n):
    return tuple(sorted(Counter(x % n for x in U).values(), reverse=True))


def peak(U, d):
    return max(Counter(x % d for x in U).values())


def expand(U):
    return tuple(x + 144 * j for x in U for j in range(6))


template = free(10, 6)


def pre(U, j):
    return widths(U, 9) == widths(template[j], 9) and all(
        peak(U, d) <= peak(template[j], d) for d in old
    )


def shapes(j, i96, i108):
    W = [6] * 3 + [2 if j == 0 else 6] * 3
    if i96 == j:
        W = [w - 1 for w in W]
    if i108 == j:
        W.pop(0)
    return tuple(W)


def cap(d, W):
    assert d % 27 == 0 or d % 32 == 0
    return min(864 // d, max(W) if d % 27 == 0 else len(W))


def check_templates():
    # In original coordinates, these give the transformed test residues
    # (27, 11) modulo 96 and (3, 23) modulo 108 respectively.
    for i, r in enumerate((90, 10)):
        for k, s in enumerate((66, 22)):
            for j in (0, 1):
                V = [x for x in expand(template[j]) if x % 96 != r and x % 108 != s]
                W = shapes(j, i, k)
                assert widths(V, 27) == W
                assert all(peak(V, d) == cap(d, W) for d in new)


@cache
def post(U, j, r, s):
    i = j if r >= 0 else 1 - j
    k = j if s >= 0 else 1 - j
    W = shapes(j, i, k)
    V = [x for x in expand(U) if x % 96 != r and x % 108 != s]
    Y = sorted({x % 27 for x in V}, key=lambda y: -sum(x % 27 == y for x in V))
    assert len(Y) >= len(W)
    pieces = [[x for x in V if x % 27 == y][:w] for y, w in zip(Y, W)]
    assert tuple(map(len, pieces)) == W
    sel = [x for piece in pieces for x in piece]
    assert all(peak(sel, d) <= cap(d, W) for d in new)


def placements(subsets, m):
    # A class missing one eligible subset could be reassigned to region 0
    # in the price proof for that subset.
    result = {}
    for j in range(2):
        for r in range(0, m, 2):
            if all(any(x % m == r for x in expand(Z[j])) for Z in subsets):
                assert r not in result
                result[r] = j
    return result


def audit():
    check_templates()
    pairs = Counter()
    seen = Counter()
    for a, b in product(range(36), range(72)):
        if a in (6, 30) or any(t % 6 in (3, 5) for t in (a, b)):
            continue
        if b not in (6, 30) and not (a % 12 == 10 and b % 24 == 22 and (a - b) % 9):
            continue
        U, V = free(a, b)
        assert pre(U, 0)
        subsets = []
        for rows in combinations(sorted({x % 9 for x in V}), 2):
            sub = tuple(x for x in V if x % 9 in rows)
            assert pre(sub, 1)
            subsets.append((U, sub))
        assert len(subsets) in (1, 3)
        p = placements(subsets, 96)
        q = placements(subsets, 108)
        if len(subsets) == 3:
            assert set(q.values()) == {0}
        pairs[len(subsets), len(p), len(q)] += 1
        for r, s in product(p, q):
            for Z in subsets:
                for j in (0, 1):
                    post(Z[j], j, r if p[r] == j else -1, s if q[s] == j else -1)
            seen[p[r], q[s]] += 1
    assert sum(pairs.values()) == 50
    for key, n in sorted(pairs.items()):
        print(n, "pairs with (#subsets, #96, #108)", key)
    for key, n in sorted(seen.items()):
        print(n, "placements (96,108), narrow=0, wide=1", key)
    print("PASS")


if __name__ == "__main__":
    audit()
