from math import gcd, isqrt, prod, comb
from fractions import Fraction as F
from collections import Counter
import itertools

S = 10**22
xs = [
    2**i * 3**j * 5**k * 7**l
    for i, j, k, l in itertools.product(range(1, 20), range(13), range(9), range(8))
    if 2**i * 3**j * 5**k * 7**l <= 10**6
]
roots = {u: Counter() for u in (1, 11, 13, 17, 143, 187, 221, 2431)}
for x in xs:
    ds = [y for y in xs if x % y == 0]
    for u, c in roots.items():
        c[sum(gcd(1 + u * y, 255255) == 1 for y in ds)] += 8 * S // (35 * x)
prev = []
tot = 0
for q in range(11, 998):
    if any(q % i == 0 for i in range(2, isqrt(q) + 1)):
        continue
    if q > 173:
        laws = [S] + [0] * 10
        wt = Counter()
        for p, a, b in prev:
            laws = [
                (
                    laws[i] * (b * p - a) * p**i
                    + sum(
                        laws[i - j] * a * (p - 1) * p ** (i - j)
                        for j in range(1, i + 1)
                    )
                )
                // (b * p ** (i + 1))
                for i in range(11)
            ]
        for (p, a, b), (t, c, d), (v, e, f) in itertools.combinations(prev, 3):
            wt[gcd(p * t * v, 2431)] += S * a * c * e // (p * t * v * b * d * f)
        for u, c in roots.items():
            for r, m in enumerate(laws):
                D = sum(comb(r + 3, i) for i in range(4))
                z = sum(max(0, 20 * j * D - 7 * (q - 1)) * w for j, w in c.items())
                tot += wt[u] * m * z // (S * S * 13 * (q - 1) * D)
    if q in (331, 499, 701, 997):
        print(q, tot, tot / S)
    prev.append(
        (
            q,
            *(
                [
                    (148, 100),
                    (149, 100),
                    (152, 100),
                    (147, 100),
                    (161, 100),
                    (159, 100),
                    (157, 100),
                    (160, 100),
                ][len(prev)]
                if q <= 37
                else (20, 13)
            ),
        )
    )
