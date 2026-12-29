"""Independent check of the credits for G270 after excluding the digit G at 150."""

from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def truncated(digits, children):
    # Units of 1/25 at 5. Dropping 250, 400 and 750 only decreases the saving.
    a = 5 * len(digits) + len(children)
    covered = set(children)
    for d in digits:
        covered.update(range(d, 25, 5))
    return min(a - len(covered), max(0, a - 20))


G = 2
minimum = [1000, 1000]
count = survive = 0
for d40, d60, d240, a, b in product((3, 4), (3, 4), range(5), range(25), range(25)):
    if a % 5 == G:
        continue
    count += 1
    for i, children in enumerate(((a,), (a, b))):
        ds = (0, 1, (d60, d40)[i], d240)
        score = truncated(ds + (G,), children) + 8 * truncated(ds, children)
        minimum[i] = min(minimum[i], score)
        assert score >= 5
    # In quarter 3 only one octant contains 240.
    even = truncated((0, 1, d60, G), (a,))
    odd = 2 * truncated((0, 1, d40, G), (a, b)) + truncated((0, 1, d240, G), (a, b))
    if even >= 1 or odd >= 2:
        continue
    survive += 1
    assert d40 == d60 == d240
    assert set((0, 1, G, d40, a % 5)) == set(range(5))
    assert b % 5 == a % 5 and a != b

print("assignments", count, "octant minima", *minimum, "survivors", survive)
print("PASS")
