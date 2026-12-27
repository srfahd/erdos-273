"""Verify the reduction in case 389 for every even 36 and every 72."""

from collections import Counter
from itertools import permutations, product, combinations
from functools import cache

if not __debug__:
    raise RuntimeError("Assertions required")
original = [(6, 10), (6, 66), (10, 34), (10, 6), (10, 3)]
basis = original + [(6, 3), (6, 22), (6, 30)]


def free(a, b):
    H = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: a, 72: b}
    U = [x for x in range(144) if all(x % m != r for m, r in H.items())]
    return [
        tuple(tuple(x for x in U if x % 2 == s and x % 9 == r) for r in range(j, 9, 3))
        for s in (0, 1)
        for j in range(3)
    ]


@cache
def traits(T):
    return (
        tuple(sorted(map(len, T))),
        tuple(
            max(Counter(x % m for row in T for x in row).values(), default=0)
            for m in (16, 18, 36, 48, 72, 144)
        ),
    )


@cache
def test(P, Q):
    w, A = traits(P)
    if any(x > y for x, y in zip(w, traits(Q)[0])):
        return False
    for v in set(permutations(w)):
        for V in product(*(combinations(r, k) for r, k in zip(Q, v))):
            if all(y <= x for x, y in zip(A, traits(V)[1])):
                return True
    return False


def fits(P, Q):
    for ids in ((0, 1, 2), (3, 4, 5)):
        if not any(
            all(test(P[i], Q[j]) for i, j in zip(ids, order))
            for order in permutations(ids)
        ):
            return False
    return True


def run():
    roots = {p: free(*p) for p in basis}
    hits = Counter()
    extended = Counter()
    for a, b in product(range(0, 36, 2), range(72)):
        Q = free(a, b)
        k = next(k for k, P in roots.items() if fits(P, Q))
        assert (k not in original) == (
            a in (6, 30) and (b % 6 in (3, 5) or b % 24 == 22 or a + b == 36)
        )
        hits[k] += 1
        if k not in original:
            extended[a] += 1
    print("first matching template", [(k, hits[k]) for k in basis])
    print(
        "all pairs", sum(hits.values()), "ordinary only", sum(hits[k] for k in original)
    )
    print("using ridge-four by residue at 36", sorted(extended.items()))
    assert (
        sum(hits.values()) == 1296
        and sum(extended.values()) == 56
        and set(extended) == {6, 30}
    )


if __name__ == "__main__":
    run()
