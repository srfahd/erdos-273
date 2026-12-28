"""Verify the exchanges by set inclusion on the period 420."""

from functools import cache
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Enable assertions")


@cache
def cls(m, r):
    assert 420 % m == 0
    return frozenset(range(r % m, 420, m))


def within(region, m, r):
    part = cls(6, region) & cls(m, r)
    assert part
    return part


def shifts(r0):
    r1 = 8 - r0
    odd = range(1, 70, 2)
    pairs = triples = 0
    for a, b in combinations(odd, 2):
        left = within(r0, 70, a)
        right = within(r0, 70, b)
        two = cls(70, a) | cls(210, min(right))
        assert left | right <= two
        pairs += 1
        for c, h in product(odd, (1, 3)):
            if c in (a, b):
                continue
            third = within(r0, 70, c) & cls(4, h)
            assert len(third) == 1
            assert left | right | third <= two | cls(420, min(third))
            triples += 1
    swaps = 0
    for a, b in product(odd, repeat=2):
        if a == b or a % 5 != b % 5:
            continue
        old70 = cls(70, a)
        old210 = within(r1, 70, b)
        digit = cls(10, a)
        assert old70 | old210 | within(r0, 10, a) <= digit
        for z in (r0, r1):
            section = within(z, 10, a)
            assert cls(30, min(section)) == section
        assert (old70 | old210) & cls(6, r1) <= within(r1, 10, a)
        new210 = cls(210, min(within(r1, 70, a)))
        assert (old70 | old210) & cls(6, r1) == (new210 | cls(70, b)) & cls(6, r1)
        for h in (1, 3):
            lift = old210 & cls(4, h)
            assert len(lift) == 1 and lift == cls(420, min(lift))
        for t in range(1, 28, 2):
            if (t - b) % 7 == 0:
                assert len(cls(28, t) & old210) == 1
        swaps += 1
    for x in range(420):
        if x % 6 != r1:
            assert cls(420, x) <= cls(210, x) and not cls(210, x) & cls(6, r1)
    return pairs, triples, swaps


if __name__ == "__main__":
    print("R0 pairs triples swaps")
    for r in (3, 5):
        print(r, *shifts(r))
    print("PASS")
