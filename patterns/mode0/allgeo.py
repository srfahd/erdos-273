"""Audit all binary and ternary placements, allowing 256 and 486 anywhere."""

from itertools import product
from math import gcd
import rectangles as geo

if not __debug__:
    raise RuntimeError("assertions required")

D = {4: 1, 6: 1, 12: 3, 16: 2, 18: 5}
odd = 0
for a, b in product(range(1, 36, 2), range(1, 72, 2)):
    d = {**D, 36: a, 72: b}
    U = {i for i in range(1, 144, 2) if all(i % m != t for m, t in d.items())}
    assert any(all(j in U for j in range(i, 144, 72)) for i in range(1, 72, 2))
    odd += 1
print("odd", odd)


def mark(mod, a, n):
    g = gcd(mod, n)
    return sum(1 << x for x in range(a % g, n, g))


def residues(m, z):
    return [a for a in range(0, m, 2) if a % 3 == z]


def zero():
    return [[1000] * 3 for _ in range(2)]


def frozen(A):
    return tuple(map(tuple, A))


B = [sum(1 << i for i in range(2 * s, 256, 4) if i % 16 != 2) for s in (0, 1)]
bmin = {(u, w, t): zero() for u, w, t in product(range(2), range(2), range(3))}
binary = 0
for a, b, c in product(residues(96, 2), residues(192, 1), range(256)):
    key = a // 2 % 2, b // 2 % 2, 2 if c % 2 else c // 2 % 2
    for z, bits in enumerate((0, mark(192, b, 256), mark(96, a, 256))):
        for s in (0, 1):
            count = (B[s] & ~bits & ~mark(256, c, 256)).bit_count()
            bmin[key][s][z] = min(bmin[key][s][z], count)
    binary += 1
print("binary", binary)
T = [mark(3, z, 243) for z in range(3)]
tmin = {(v, r): zero() for v, r in product(range(2), [0, 1, 2, 5])}
ternary = 0
for a, b, c in product(residues(108, 2), residues(162, 1), range(486)):
    key = a // 2 % 2, 5 if c % 2 else c % 3
    take = mark(162, b, 243)
    if not c % 2:
        take |= mark(486, c, 243)
    ts = mark(108, a, 243)
    for s in (0, 1):
        kept = ~take
        if key[0] == s:
            kept &= ~ts
        for z in range(3):
            count = (T[z] & kept).bit_count()
            tmin[key][s][z] = min(tmin[key][s][z], count)
    ternary += 1
print("ternary", ternary)
masks = set()
for u, v, w, t, r in product(range(2), range(2), range(2), range(3), [2, 0, 1, 5]):
    mask = u + 2 * v + 4 * w + 8 * (t == 1) + 16 * [2, 0, 1, 5].index(r) + 64 * (t == 2)
    assert geo.shape(mask) == (frozen(bmin[u, w, t]), frozen(tmin[v, r]))
    assert geo.odd(mask) == (32 - (t == 2), 27 - (r == 5))
    masks.add(mask)
assert masks == {i for i in range(128) if i < 64 or i % 16 < 8}
print("masks", len(masks))
print("PASS")
