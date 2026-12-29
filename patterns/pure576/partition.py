"""Check the two disjunctions when the third of 180 misses the ninth of 270."""

from itertools import product
from collections import Counter


def overhead(digits, children):
    return (
        5 * (len(digits) - len(set(digits)))
        + len(children)
        - len({c for c in children if c % 5 not in digits})
    )


count = Counter()
for f, h, c, b, x, y in product(
    (3, 4),
    (0, 1, 3, 4),
    [n for n in range(25) if n % 5 != 2],
    range(25),
    range(5),
    range(5),
):
    for odd in (0, 1):
        a = overhead([0, 1, f, x], [b, c]) if odd else overhead([0, 1, h, x], [b])
        if a:
            name = "T"
        elif not odd:
            name = "F" if b % 5 == 2 else "A" if x == 2 else None
        elif x == y == 2:
            name = "G"
        else:
            assert x == 2 and b % 5 != 2
            assert (
                overhead([0, 1, f, y], [b, c]) > 0 and overhead([0, 1, h, y], [b]) > 0
            )
            name = "Y"
        assert name
        count[odd, name] += 1
assert sum(count.values()) == 200000
for (h, method), n in sorted(count.items()):
    print("0" + str(h) + "1", method, n)
print("PASS")
