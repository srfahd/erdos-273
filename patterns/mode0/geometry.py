from itertools import product
from math import gcd
import sys

if not __debug__:
    raise ValueError("assertions required")
from pathlib import Path

src = Path(__file__).resolve().parent
sys.path.insert(0, str(src))
import rectangles as geo

D = {4: 1, 6: 1, 12: 3, 16: 2, 18: 5}


def free(k, d):
    return all(k % m != t for m, t in d.items())


odd = 0
for t, r in product(range(1, 36, 2), range(1, 72, 2)):
    s = [i for i in range(1, 144, 2) if free(i, {**D, 36: t, 72: r})]
    assert any(all(j in s for j in range(i, 144, 72)) for i in range(1, 72, 2))
    odd += 1
print("odd", odd)
amin = {mask: [[1000] * 3 for _ in range(2)] for mask in range(16)}


# 96 and 192 must project to residues 2 and 1 modulo 3 respectively
def r(m, z):
    return [a for a in range(0, m, 2) if z is None or a % 3 == z]


ss = {
    (s, z): sum(1 << x for x in range(4 * s // 2, 256, 4) if x % 16 != 2)
    for s in (0, 1)
    for z in range(3)
}


def mask(m, a):
    return sum(1 << x for x in range(a % gcd(m, 256), 256, gcd(m, 256)))


binary = 0
for a, b, c in product(r(96, 2), r(192, 1), r(256, None)):
    ma = a // 2 % 2 + 4 * (b // 2 % 2) + 8 * (c // 2 % 2)
    for z in range(3):
        v = mask(256, c)
        if z == 2:
            v |= mask(96, a)
        if z == 1:
            v |= mask(192, b)
        for s in (0, 1):
            n = (ss[s, z] & ~v).bit_count()
            for k in (ma, ma + 2):
                amin[k][s][z] = min(amin[k][s][z], n)
    binary += 1
assert all(tuple(map(tuple, amin[k])) == geo.shape(k)[0] for k in range(16))
print("binary", binary)
qmin = {v: [[1000] * 3 for _ in range(2)] for v in (0, 1)}
ternary = 0
T0 = {z: sum(1 << j for j in range(z, 243, 3)) for z in range(3)}


def t(m, a):
    return sum(1 << j for j in range(a % gcd(m, 243), 243, gcd(m, 243)))


for a, b, c in product(r(108, 2), r(162, 1), r(486, 2)):
    v = a // 2 % 2
    for z in range(3):
        ts = T0[z]
        if z == 1:
            ts &= ~t(162, b)
        if z == 2:
            ts &= ~t(486, c)
        qs = ts & ~t(108, a)
        for h in (0, 1):
            qmin[v][h][z] = min(qmin[v][h][z], (qs if v == h else ts).bit_count())
    ternary += 1
assert all(tuple(map(tuple, qmin[k // 2 % 2])) == geo.shape(k)[1] for k in range(16))
print("ternary", ternary)
