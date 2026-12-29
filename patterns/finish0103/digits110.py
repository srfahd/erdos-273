"""Enumerate overlaps for the H, J and G alternatives of end110F on 125 points."""

from collections import Counter
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def residue(m, r):
    return sum(1 << i for i in range(r, 125, m))


# Relabel the five digits to put 10, 30, 40 and 70 in 0, 1, 2 and 3.
D = [residue(5, r) for r in range(5)]
freq = Counter()
for d60, a150, a250, d270 in product(range(5), range(25), range(125), range(5)):
    child = residue(25, a150)
    four = D[0] | D[1] | D[2] | D[d60]
    bare = four | child
    outside = bare | (1 << a250)
    inside = outside | D[d270]
    other = D[0] | D[1] | D[d60] | child | (1 << a250) | D[d270]
    assert 1048 - 8 * inside.bit_count() >= 48
    if bare.bit_count() < 105:
        assert 848 - 8 * outside.bit_count() >= 40
        freq["H"] += 1
        continue
    assert bare.bit_count() == 105 and (a150 % 5 == 3) != (d60 == 3)
    branch = "G" if d60 == 3 else "J"
    if branch == "J":
        assert (D[3] & ~child).bit_count() == 20
    if D[d270] & four:
        assert 1048 - 8 * inside.bit_count() >= 200
        freq[branch + "1"] += 1
    else:
        assert 848 - 8 * other.bit_count() >= 40
        freq[branch + "3"] += 1
assert sum(freq.values()) == 78125
for k in sorted(freq):
    print(k, freq[k])
print("total", sum(freq.values()))
print("PASS")
