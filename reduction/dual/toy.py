"""Cross-check lower.cpp on the three primes 101,103,107 and N=100000."""

from math import gcd, isqrt, prod
from fractions import Fraction as F
import subprocess
from pathlib import Path

N = 10**5
K = 14
H = 10**12
choices = (101, 103, 107)
raw = subprocess.check_output(
    ["./lower", str(N), str(choices[-1])], text=True
).splitlines()
lim = N * 2 * choices[-1] + 1
sieve = bytearray([1]) * (lim + 1)
for p in range(2, isqrt(lim) + 1):
    if sieve[p]:
        sieve[p * p :: p] = bytes(1 + (lim - p * p) // p)
si = [1]
for p in (2, 3, 5, 7):
    for n in list(si):
        while n <= H // p:
            n *= p
            si.append(n)
si.sort()
sh = {}
for row in Path("prices").read_text().splitlines():
    g, t, *a = map(int, row.split())
    sh[g] = [F(x * y, t * 10000) for x, y in zip(a, (10000, 0, 8700, 9784, 9570, 8708))]
for quote, q in zip(raw, choices):
    pr = [p for p in range(11, q) if sieve[p]]

    def c(p):
        return {
            11: 148,
            13: 149,
            17: 152,
            19: 147,
            23: 161,
            29: 159,
            31: 157,
            37: 160,
        }.get(p, 20)

    def b(p):
        return 100 if p <= 37 else 13

    den = prod(b(p) * p ** (K + 1) for p in pr)

    def law(d):
        h = [1] + [0] * K
        for p in pr:
            a = c(p)
            t = 0
            while d % p == 0:
                t += 1
                d //= p
            pmf = [(p * b(p) - a) * p**K] + [
                a * (p - 1) * p ** (K - e) for e in range(1, K + 1)
            ]
            h = [sum(h[i - j] * pmf[j] for j in range(t, i + 1)) for i in range(K + 1)]
        return h if d == 1 else None

    base = law(1)
    w = {}
    costs = {s: [[0] * (K + 1) for _ in range(2)] for s in si}
    for i in range(1, N + 1):
        if not sieve[2 * i * q + 1]:
            continue
        d = i
        for p in (2, 3, 5, 7):
            while d % p == 0:
                d //= p
        if d not in w:
            w[d] = law(d)
        if w[d] is None:
            continue
        j = i // d
        z = costs[j // 3 if j % 3 == 0 else j][int(j % 3 == 0)]
        for k, r in enumerate(w[d]):
            z[k] += r
    for p in (2, 3, 5, 7):
        for i in si:
            if i % p == 0:
                z = costs[i]
                u = costs[i // p]
                for r in (0, 1):
                    for k in range(K + 1):
                        z[r][k] += u[r][k]
    total = [F() for _ in range(6)]
    for s, (X, Y) in costs.items():
        v = sh[gcd(s, 1058400 // 6)]
        a = sum(max(0, 20 * x - 7 * q * t) for x, t in zip(X, base))
        z = sum(max(0, 20 * (x + y) - 7 * q * t) for x, y, t in zip(X, Y, base))
        if z:
            for j in range(6):
                total[j] += (v[j] * z + (v[(j + 2) % 6] + v[(j + 4) % 6]) * a) * F(
                    8, 35 * s * 13 * q * den
                )
    exact = max(total)
    lower = F(int(quote.split()[4]), 10**17)
    assert lower <= exact < lower + F(1, 10**11)
    print(q, float(lower), float(exact), float(exact - lower))
