"""Enumerate orbits of simultaneous binary and ternary frame restrictions, unaudited external rows untouched."""

from itertools import product
from math import gcd
from collections import Counter

if not __debug__:
    raise RuntimeError("Enable assertions")

m = (10, 22, 28, 30, 40, 42, 60, 66, 88, 100, 112)
template = ((0, 0, 0, 0, 0, 4, 6, 4, 4, 0, 4), (0, 0, 0, 0, 2, 4, 0, 4, 0, 2, 0))
mod = [gcd(48, t) for t in m]


def orbit(t):
    # Independent first ternary relabelling and binary digit exchanges within each binary prefix on the transformed evens.
    for flip in range(2):
        for bits in product(range(2), repeat=7):

            def perm(x):
                a, b, c = x // 2 % 2, x // 4 % 2, x // 8 % 2
                y = (
                    2 * (a ^ bits[0])
                    + 4 * (b ^ bits[a + 1])
                    + 8 * (c ^ bits[a + 2 * b + 3])
                )
                r = x % 3 if not flip or x % 3 == 2 else 1 - x % 3
                return y + 16 * ((r - y) % 3)

            yield tuple(perm(x) % d for x, d in zip(t, mod))


orbits = [set(orbit(t)) for t in template]
for s, O in enumerate(orbits):
    assert O.isdisjoint(orbits[1 - s])
    print("s", s, "orbit size", len(O))
seen = Counter()
for vals in product(*(range(0, d, 2) for d in mod)):
    a = dict(zip(m, vals))
    s = int((a[40] - a[28]) % 4 != 0)
    ok = (
        a[30] % 3 in (0, 1)
        and a[42] % 3 == 1 - a[30] % 3
        and a[60] % 3 == a[30] % 3
        and a[66] % 3 == a[42] % 3
        and a[28] % 4 == a[88] % 4
        and a[112] % 8 == a[88] % 8
        and a[40] % 8 != a[88] % 8
        and a[40] % 4 == a[100] % 4
        and a[40] % 4 != a[60] % 4
    )
    assert ok == (vals in orbits[s])
    if ok:
        seen[s] += 1
print(seen, "PASS")
