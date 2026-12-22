"""Lower bound for extending high.md without screening products of three earlier primes."""

from math import gcd, isqrt
from collections import Counter

S = 10**14
H = 10**6
maxq = 997
N = 10
xs = [2]
for p in (2, 3, 5, 7):
    for d in xs[:]:
        while p * d <= H:
            d *= p
            xs.append(d)
xs.sort()
weights = []
for g in range(8):
    u = (11 if g & 1 else 1) * (13 if g & 2 else 1) * (17 if g & 4 else 1)
    f = {x: int(gcd(1 + x * u, 255255) == 1) for x in xs}
    for p in (2, 3, 5, 7):
        for x in xs:
            if x * p <= H:
                f[x * p] += f[x]
    c = Counter()
    for x in xs:
        c[f[x]] += 8 * S // (35 * x)
    weights.append(list(c.items()))
P = [S] + [0] * N
A = [[0] * 8 for _ in range(4)]
A[0][0] = S
tot = 0
for q in range(11, maxq + 1):
    if any(q % p == 0 for p in range(2, isqrt(q) + 1)):
        continue
    if q > 173:
        charge = 0
        for g in range(8):
            for r, prob in enumerate(P):
                D = 1 + (r + 3) * (r + 4) // 2 + (r + 3) * (r + 2) * (r + 1) // 6
                fee = sum(
                    w * max(0, 20 * j * D - 7 * (q - 1)) for j, w in weights[g]
                ) // (13 * (q - 1) * D)
                charge += prob * A[3][g] * fee // (S * S)
        tot += charge
        if q in [101, 113, 127, 149, 173, 199, 251, 331, 499, 701, 997]:
            print(q, tot, tot / S)
    num, den = (
        (
            dict(
                zip(
                    [11, 13, 17, 19, 23, 29, 31, 37],
                    [148, 149, 152, 147, 161, 159, 157, 160],
                )
            )[q],
            100,
        )
        if q <= 37
        else (20, 13)
    )
    for k in (3, 2, 1):
        for g in range(8):
            t = {11: 1, 13: 2, 17: 4}.get(q, 0)
            A[k][g | t] += A[k - 1][g] * num // (den * q)
    law = [S * (den * q - num) // (den * q)] + [
        S * num * (q - 1) // (den * q ** (j + 1)) for j in range(1, N + 1)
    ]
    P = [sum(P[r - j] * law[j] for j in range(r + 1)) // S for r in range(N + 1)]
