"""Count all binary and ternary choices for the six projected classes."""

from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Assertions required")


def addresses(m, a, n):
    d = gcd(m, n)
    return sum(1 << x for x in range(a % d, n, d))


# In half 1, all three classes are on the binary axis of region 0.
b1 = sum(1 << x for x in range(2, 256, 4) if x % 16 != 2)
minima = [1000, 1000]
count = 0
for a, b, c in product(range(6, 96, 12), range(2, 256, 4), range(6, 768, 12)):
    left = b1 & ~addresses(256, b, 256)
    other = left & ~addresses(96, a, 256) & ~addresses(768, c, 256)
    minima[0] = min(minima[0], left.bit_count())
    minima[1] = min(minima[1], other.bit_count())
    count += 1
assert count == 32768 and minima == [47, 38]
print("Half 1 choices, minima", count, minima)

# In half 0 distinguish rows hit by the class at 72.
b0 = sum(1 << x for x in range(0, 256, 4))
minima = [1000, 1000]
count = 0
for a in range(0, 192, 12):
    left = b0 & ~addresses(192, a, 256)
    other = left & ~addresses(72, 0, 256)
    minima[0] = min(minima[0], left.bit_count())
    minima[1] = min(minima[1], other.bit_count())
    count += 1
assert count == 16 and minima == [60, 28]
print("Half 0 choices, minima", count, minima)

ternary = addresses(3, 0, 243)
minima = [1000, 1000]
count = 0
for a, b in product(range(0, 162, 6), range(0, 486, 6)):
    left = ternary & ~addresses(162, a, 243) & ~addresses(486, b, 243)
    wide = left & ~addresses(72, 0, 243)
    minima[0] = min(minima[0], left.bit_count())
    minima[1] = min(minima[1], wide.bit_count())
    count += 1
assert count == 2187 and minima == [77, 50]
print("Ternary choices, minima", count, minima)

# All remaining odd positions are a rectangle.
odd = [
    x
    for x in range(1, 62208, 2)
    if all(
        x % m != a
        for m, a in {4: 1, 6: 1, 12: 3, 16: 2, 18: 5, 36: 11, 72: 0, 108: 35}.items()
    )
]
assert (
    len(odd) == 64 * 18
    and len({x % 256 for x in odd}) == 64
    and len({x % 243 for x in odd}) == 18
)
print("PASS")
