"""Enumerate the two quarter credits on all 125 points of the 5-axis."""

from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def cylinder(r, m):
    return sum(1 << x for x in range(r, 125, m))


# Relabel the five distinct digits of 10, 30, 60, 40 and 100 as 0,...,4.
# Permute children of digit 4 to put 100,150 at 4,9 modulo 25.
# Both leaves still range over every residue modulo 125.
whole = [cylinder(j, 5) for j in range(5)]
children = [cylinder(4, 25), cylinder(9, 25)]
leaves = [cylinder(j, 125) for j in range(125)]


def truncated(parts):
    occupied = total = 0
    for part in parts:
        total += 8 * part.bit_count()
        occupied |= part
    overlap = total - 8 * occupied.bit_count()
    return total, min(overlap, max(0, total - 800))


def profile(digit, a, b):
    # b = -1 leaves 750 out of the physical count.
    fixed = whole[:3] + children + [leaves[a]]
    if b >= 0:
        fixed.append(leaves[b])
    base = 88 + 8 * (b >= 0)
    guaranteed = {}
    ordinary = {}
    for q in (1, 3):
        credit = excess = 0
        for inside, count in ((False, 72), (True, 9)):
            parts = fixed.copy()
            if q == 1:
                parts.append(whole[3])
            if inside:
                parts.append(whole[digit])
            length, available = truncated(parts)
            assert length == 600 + base + 200 * (q == 1) + 200 * inside
            credit += count * available
            excess += count * max(0, length - 1000)
        guaranteed[q] = credit
        ordinary[q] = excess
    assert ordinary == {1: 9 * base, 3: 0}
    c1 = guaranteed[1] - ordinary[1]
    c3 = guaranteed[3]
    assert min(c1, c3) >= 0
    if digit == 3:
        assert c1 >= (200 - base) * 9
    else:
        assert c3 >= 80 * 9
        # A half or whole test may use both quarters together.
        assert c1 + c3 >= 88 * 9
    return c1, c3, c1 + c3


print("750 digit270 assignments min_extra_q1 min_extra_q3 min_extra_both")
count = 0
for present, digit in product((False, True), (3, 4)):
    options = range(125) if present else (-1,)
    table = [profile(digit, a, b) for a, b in product(range(125), options)]
    count += len(table)
    print("R0" if present else "unmarked", digit, len(table), *map(min, zip(*table)))
assert count == 31500
print("assignments", count, "cell profiles", 4 * count)
print("PASS")
