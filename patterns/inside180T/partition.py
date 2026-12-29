"""Audit the two overlap bounds on the 125 residues modulo 125."""

from collections import Counter
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def classes(mod):
    return [sum(1 << x for x in range(i, 125, mod)) for i in range(mod)]


digit, child, leaf = map(classes, (5, 25, 125))
# The digits of 10, 30 and G are 0, 1 and 2, respectively.
common = digit[0] | digit[1]
count = Counter()
for h, a, b, j, k in product((0, 1, 3, 4), range(5), range(5), child, leaf):
    # 000. Test the even half on Y and the other two ninths of T.
    t = common | digit[h] | digit[a] | j | k
    loss_t = min(6, 106 - t.bit_count())
    loss_y = min(31, 131 - (t | digit[b]).bit_count())
    if 2 * loss_t + loss_y >= 6 + 2 * 5:
        name = "T0"
    else:
        # The Y cell at quarter 1 contains 150 and 270.
        assert not j & ~digit[b] and (a == 2) != (b == 2)
        name = "GTY1" if a == 2 else "GYY1"
    count[name] += 1
assert sum(count.values()) == 312500
for name in sorted(count):
    print("000", name, count[name])

# 010. Use all choices for both children and the leaf without imposing
# further digit restrictions. Count in units of 1/125 and truncate at 100.
total = 0
least = 125
for f, a, b in product((3, 4), range(5), range(5)):
    t = common | digit[f] | digit[a]
    y = common | digit[a] | digit[b]
    all_five = t | digit[b]
    for i, j, k in product(child, child, leaf):
        fine = i | j | k
        u = min(36, 136 - (all_five | fine).bit_count())
        v = min(11, 111 - (t | fine).bit_count())
        w = min(11, 111 - (y | fine).bit_count())
        least = min(least, u + v + w)
        total += 1
assert total == 3906250 and least == 22
print("010 D1", total, "minimum", least)
print("PASS")
