"""Finite tests for omitting one column with a prescribed pair of cells."""

from itertools import product
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("Enable assertions")


def need(rows, same):
    # Enumerate rows chosen for the two marked cells. Above their current
    # capacities fill any deficit with otherwise unnecessary positions.
    if same is None:
        return sum(rows)
    if same:
        extra = min(max(0, 2 - n) for n in rows)
    else:
        extra = min((rows[i] == 0) + (rows[j] == 0)
                    for i in range(5) for j in range(i))
    return sum(rows) + extra


def criterion():
    count = 0
    for rows in product(range(8), repeat=5):
        n = sum(rows)
        for same in (None, False, True):
            enough = need(rows, same)
            exception = same is not None and (max(rows) <= 1 if same else sum(i > 0 for i in rows) <= 1)
            for slots in range(max(1 if same is None else 2, n - 1), max(3, n + 3)):
                assert (enough > slots) == (n > slots or
                                             n == slots and exception)
                count += 1
    print("pair capacities", count)


def counts():
    # Keep one existing type 5 row or more, and restore one column.
    # Up to six old cells per free row is an upper range even without 42.
    calls = valid = 0
    for free in range(1, 5):
        for old in product(range(7), repeat=free):
            for restored in product(range(2), repeat=free):
                row = tuple(i+j for i, j in zip(old, restored)) + (0,)*(5-free)
                for same in (None, False, True):
                    limit = need(row, same)
                    for b in (0, 1):
                        if sum(restored) < 1+b:
                            continue
                        for e in range(6):
                            k = sum(old) + e
                            if k < (1 if same is None else 2):
                                continue
                            calls += 1
                            if limit <= k+b:
                                continue
                            valid += 1
                            assert e+b <= free
                            if same is None:
                                assert e+b < free
                            if b and k >= 4:
                                assert e <= free-2
                            if free <= 3 and k >= 4:
                                assert e <= 2-b
    print("omitted column cases", calls, "resistant", valid)


def four(m):
    # Of four distinguished labels, reserve a subset injectively.
    # Each extra slot may coincide with one of those reserved cells,
    # or hit none of them, including slots outside the four labels.
    count = 0
    for e in range(4):
        for reserve in product(range(2), repeat=m):
            cells = [i for i in range(m) if reserve[i]]
            if m-len(cells) > e:
                continue
            for hits in product(cells + [None], repeat=e):
                unshared = [i for i in cells if i not in hits]
                assert len(cells) >= m-e and len(unshared) >= m-2*e
                if e <= 1:
                    assert len(unshared) >= m-2
                count += 1
    print(m, "distinguished labels", count)


def transfers():
    for m in (126, 378, 630):
        assert gcd(m, 144) == 18
        assert all((m+1) % d for d in range(2, isqrt(m+1)+1))
    count = lifts = simultaneous = 0
    for region in (3, 5):
        for x in range(126):
            if x % 6 == region:
                ninths = list(range(x, 378, 126))
                assert len({a % 54 for a in ninths}) == 3
                for a in ninths:
                    assert a % 7 == x % 7 and a % 18 == x % 18
                for y in range(7):
                    cells = {a for a in range(630) if a % 18 == x % 18
                             and a % 7 == y}
                    assert len(cells) == 5 and len({a % 5 for a in cells}) == 5
                    lifts += len(cells)
            else:
                for m in (378, 630):
                    for a in range(x, m, 126):
                        assert a % 126 == x and a % 6 != region
                        count += 1
                for a, b in product(range(x, 378, 126), range(x, 630, 126)):
                    assert a % 126 == b % 126 == x
                    simultaneous += 1
    print("exterior projections", count, "interior cells", lifts,
          "common projections", simultaneous)


if __name__ == "__main__":
    criterion()
    counts()
    four(3)
    four(4)
    transfers()
    print("PASS")
