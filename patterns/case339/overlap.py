"""Sharp union bound for the fourteen mandatory classes under the stated filters."""

from fractions import Fraction as F
from itertools import product
from math import lcm
from collections import Counter

START = {4: 1, 6: 1, 12: 3, 16: 2, 18: 5}
groups = ((10, 30, 40, 60), (28, 42), (22,))
M = tuple(START) + (36, 72) + sum(groups, ())
assert lcm(*M) == 55440
U = {x for x in range(144) if all(x % m != r for m, r in START.items())}


def allowed():
    for a, b in product(range(36), range(72)):
        A = {x for x in U if x % 36 == a}
        B = {x for x in U if x % 72 == b}
        if not (A - B and B - A):
            continue
        if a % 2 == b % 2 == 0 and (a % 4 == 2 or b % 8 == 2):
            continue
        yield a, b, sorted(U - A - B)


def compute(V):
    odd = sum(x % 2 for x in V)
    even = [x for x in V if x % 2 == 0]
    # Minimize the product of unused addresses over the six binary/ternary choices.
    best = 10**9
    for b, c, d in product(range(0, 6, 2), range(0, 8, 2), range(0, 12, 2)):
        v = [(x, 4 - (x % 6 == b) - (x % 8 == c) - (x % 12 == d)) for x in even]
        # The two subtractions on the 7 axis can be minimized independently.
        w = 7 * sum(y for x, y in v)
        i, e = max((sum(y for x, y in v if x % 4 == e), e) for e in (0, 2))
        j, f = max((sum(y for x, y in v if x % 6 == f), f) for f in (0, 2, 4))
        if w - i - j < best:
            best = w - i - j
            res = (b, c, d, e, f)
    return 385 * odd + 10 * best, res


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("assertions required")
    L = 55440
    table = [(*compute(V), a, b) for a, b, V in allowed()]
    print(
        "pairs",
        len(table),
        "distribution",
        sorted(Counter(t[0] for t in table).items()),
    )
    count, (b, c, d, e, f), a, h = min(table)
    assert count == 12860 and len(table) == 373
    head = {**START, 36: a, 72: h}
    phases = {10: 0, 30: b, 40: c, 60: d, 28: e, 42: f, 22: 0}
    for p, group in zip((5, 7, 11), groups):
        for j, m in enumerate(group):
            head[m] = next(
                x for x in range(m) if x % (m // p) == phases[m] and x % p == j
            )
    assert sum(all(x % m != r for m, r in head.items()) for x in range(L)) == count
    print("minimum gaps", count, "attained at", sorted(head.items()))
    total = sum(F(1, m) for m in M)
    print("sum", total, "bound", total + F(count, L))
