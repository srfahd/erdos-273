"""Enumerate the 125-point overlaps and credit supports of odd540Y."""

from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def cylinder(m, r):
    return sum(1 << x for x in range(r, 125, m))


digits = tuple(cylinder(5, r) for r in range(5))
children = tuple(cylinder(25, r) for r in range(25))
cases = ("000", "001", "010", "011", "100", "101", "110", "111", "300")
checked = 0
for p, code, q, y, leaf in product((3, 7), cases, range(8), range(9), (19, 39)):
    t = 10 - p
    fixed = [digits[0], digits[1], children[9], 1 << 14, 1 << leaf]  # 10,30,150,250,750
    if y == 0:
        fixed.append(digits[4])  # 270
    if q % 2:
        fixed.extend((digits[2], children[4]))  # 60,100
    if q % 4 == 1 or q == t:
        fixed.append(digits[3])  # 40 or 240
    z, h, w = map(int, code)
    mark540 = z == 0 and q % 2 == h and y == w
    assert (q == p) + (q % 4 == 2) <= 1
    choices = children if q == p or q % 4 == 2 else (0,)  # 400 or 600
    for extra, r, s in product(choices, digits if mark540 else (0,), (0, *digits)):
        # s is the contribution of 810 in a single twenty-seventh.
        union = extra | r
        for k in fixed:
            union |= k
        A = 8 * sum(k.bit_count() for k in (*fixed, extra, r))
        assert A == (
            456
            + 200 * (y == 0)
            + 240 * (q % 2)
            + 200 * (q % 4 == 1)
            + 40 * (q == p)
            + 40 * (q % 4 == 2)
            + 200 * (q == t)
            + 200 * mark540
        )
        credit = max(0, A - 1000)
        if not y and q == p and code != "010":
            credit += 96
        if not y and q % 2 == 0 and code == "000":
            credit += 56
        if s and (q % 4 == 1 or q == t):
            credit += 96
        remaining = A + 8 * s.bit_count() - credit
        assert remaining >= (union | s).bit_count() * 8
        assert credit == 0 or remaining >= 800
        checked += 1

print("octants", 2, "codes", len(cases), "cells", checked)
print("PASS")
