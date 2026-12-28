"""Whole-region subset transport before the pure reservations."""

from itertools import product, permutations, combinations
from functools import cache
from collections import Counter
from math import gcd
from confirm import head
from kernel import pure

# Keep all pure prices except those of 96 and 108. A proof with
# additional reservations can ignore the corresponding checks here.
rest = sorted(set(pure) - {96})
assert len(rest) == 31

if not __debug__:
    raise RuntimeError("Enable assertions")


def physical(a, b):
    H = {**head, 36: a, 72: b}
    U = [x for x in range(144) if all(x % m != r for m, r in H.items())]
    return tuple(
        tuple(tuple(x for x in U if x % 2 == s and x % 9 == u) for u in range(r, 9, 3))
        for s, r in ((1, 2), (1, 0), (0, 0), (0, 1))
    )


@cache
def maxima(rows):
    return tuple(
        max(Counter(x % gcd(m, 144) for row in rows for x in row).values(), default=0)
        for m in rest
    )


@cache
def fits(template, actual):
    # Both original odd regions are full, including both half tests.
    if sum(map(len, template)) == 24:
        return actual == template
    goal = maxima(template)
    for w in set(permutations(map(len, template))):
        for chosen in product(*(combinations(row, k) for k, row in zip(w, actual))):
            if all(x <= y for x, y in zip(maxima(chosen), goal)):
                return True
    return False


def main():
    template = physical(10, 34)
    assert [sorted(map(len, T)) for T in template] == [
        [8, 8, 8],
        [8, 8, 8],
        [0, 3, 3],
        [0, 2, 3],
    ]
    count = 0
    for a, b in product(range(36), range(72)):
        wanted = (
            all(x % 2 == 0 or x % 6 == 1 for x in (a, b))
            and a not in (6, 30)
            and b not in (6, 30, 42, 66)
            and not (a % 12 == 10 and b % 24 == 22 and a % 9 != b % 9)
        )
        match = all(fits(p, q) for p, q in zip(template, physical(a, b)))
        assert match == wanted, (a, b, match, wanted)
        count += match
    assert count == 962
    print("matches before reservation", count)


if __name__ == "__main__":
    main()
