from math import gcd, isqrt
from collections import Counter, defaultdict
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")

pure = tuple(
    sorted(
        2**a * 3**b
        for a in range(1, 21)
        for b in range(14)
        if 72 < 2**a * 3**b <= 10**6
        and all((2**a * 3**b + 1) % p for p in range(2, isqrt(2**a * 3**b + 1) + 1))
    )
)
head = {4: 1, 6: 1, 12: 3, 16: 2, 18: 5}
u0 = {x for x in range(144) if all(x % m != v for m, v in head.items())}


def tag(U, z):
    rows = [x for x in U if (x % 2) * 3 + x % 3 == z]
    widths = tuple(sorted([sum(x % 9 == r for x in rows) for r in range(z % 3, 9, 3)]))
    maxima = tuple(
        max(Counter(x % gcd(m, 144) for x in rows).values(), default=0) for m in pure
    )
    return widths, maxima


def sig(U):
    tags = [tag(U, z) for z in range(6)]
    return tuple(sorted(tags[:3])), tuple(sorted(tags[3:]))


groups = defaultdict(set)
for a, b in product(range(36), range(72)):
    left = {x for x in u0 if x % 36 == a}
    right = {x for x in u0 if x % 72 == b}
    if left - right and right - left:
        groups[sig(u0 - left - right)].add((a, b))
all_groups = {min(v): v for v in groups.values()}
print("pure", pure)
print("signatures", len(all_groups), "pairs", sum(map(len, all_groups.values())))
bad = {
    (a, b)
    for a, b in product(range(36), range(72))
    if a % 2 == b % 2 == 0
    and ((a - 2) % gcd(36, 16) == 0 or (b - 2) % gcd(72, 16) == 0)
}
deleted = 0
for k, g in list(all_groups.items()):
    if g & bad:
        assert g <= bad
        deleted += len(all_groups.pop(k))
print("first", deleted)
assert deleted == 387
print("after", sorted((k, len(v)) for k, v in all_groups.items()))
assert len(all_groups) == 8
for k in [(0, 4), (0, 6), (0, 54), (2, 11), (11, 2), (0, 11)]:
    all_groups.pop(k)
g0 = all_groups[11, 0]
g1 = all_groups[11, 35]
assert len(g0) == 54 and len(g1) == 4
assert g0 == {(a, b) for a in (11, 35) for b in range(0, 72, 2) if b % 8 != 2}
assert g1 == {(a, b) for a in (11, 35) for b in range(72) if (a + b - 46) % 36 == 0}
for a, b in g0 | g1:
    assert not any(x % 36 == a or x % 72 == b for x in range(2, 144, 16))
for c in range(0, 40, 2):
    if c % 8 == 2:
        continue
    assert not any(x % 40 == c for x in range(2, 80, 16))
print("Remaining", len(g0 | g1))
print("PASS")
