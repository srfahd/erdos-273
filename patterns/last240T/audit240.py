"""Audit truncated overlap at 5 on 125 leaves, in units of 1/125."""

from collections import Counter
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def classes(m):
    return [sum(1 << j for j in range(i, 125, m)) for i in range(m)]


digit, child, leaf = map(classes, (5, 25, 125))


def credit(*masks):
    union = total = 0
    for m in masks:
        union |= m
        total += m.bit_count()
    return min(max(total - 100, 0), total - union.bit_count())


def cases(a, b):
    # The digits of 10,30,G,40 are 0,1,2,3. Place 150 and 100 at children
    # 4 and 9 of the fifth digit. The leaves at 250 and 750 are a and b.
    x = [digit[0], digit[1], child[4], leaf[a], leaf[b]]
    y = [*x, digit[2]]
    for h in (0, 1, 4):
        yield "Y0", credit(*y, digit[h])
    if a % 5 != 4 or b % 5 != 4:
        yield "P0", credit(*y, digit[3])
        yield "P1", credit(*y, digit[3], child[9])
    for h, r in product((0, 1, 3, 4), range(5)):
        yield "even", credit(*y, digit[h], digit[r]) + 8 * credit(
            *x, digit[h], digit[r]
        )
    for r in (0, 1, 2, 4):
        yield "odd", 4 * credit(*y, digit[r], child[9])


rows = Counter()
minima = {}
for a, b in product(range(125), repeat=2):
    # Only use the private point of 750, excluding containment
    # in 10, 30, 150 or 250.
    if b % 5 < 2 or b % 25 == 4 or a == b:
        continue
    for tag, n in cases(a, b):
        minima[tag] = min(minima.get(tag, n), n)
        rows[tag] += 1
assert minima == {"Y0": 5, "P0": 1, "P1": 1, "even": 25, "odd": 40}
for tag in sorted(rows):
    print(tag, "assignments", rows[tag], "minimum", minima[tag])
print("PASS")
