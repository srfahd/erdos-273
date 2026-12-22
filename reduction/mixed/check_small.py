"""Cross-check the q=101 stage at smaller smooth cutoff by direct enumeration."""

from fractions import Fraction as F
from functools import cache
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import subprocess as sp
from tempfile import TemporaryDirectory
import sys
import os

Q = 101
S = 10000
K = 28
H = 5000
U = 10**17
prices = Path(sys.argv[1])
raw = {}
for row in prices.read_text().splitlines():
    g, t, *a = map(int, row.split())
    v = [x * y for x, y in zip(a, (10000, 0, 8700, 9784, 9570, 8708))]
    raw[g] = (max(v), max(sum(v[::2]), sum(v[1::2])) - max(v), 10000 * t)
sm = [1]
for p in (2, 3, 5, 7):
    for i in list(sm):
        while i <= S // p:
            i *= p
            sm.append(i)
sm.sort()
test = [p for p in range(3, Q, 2) if all(p % q for q in range(2, isqrt(p) + 1))]
primes = test[3:]
assert primes[0] == 11
cs = (148, 149, 152, 147, 161, 159, 157, 160)


def c(i):
    return (cs[i], 100) if i < len(cs) else (20, 13)


power = {}
den = 1
mean = F(1)
mom = F(1)
for i, p in enumerate(primes):
    a, b = c(i)
    power[p] = [(b * p - a) * p ** (K - 1)] + [
        a * (p - 1) * p ** (K - 1 - j) for j in range(1, K)
    ]
    den *= b * p**K
    mean += F(a, b * (p - 1))
    mom *= 1 + F(2 * a, b * (p - 3))


def excluding(r):
    h = [1] + [0] * (K - 1)
    for p in primes:
        if p == r:
            continue
        h = [sum(power[p][i] * h[k - i] for i in range(k + 1)) for k in range(K)]
    return h


base = excluding(0)[0]
tags = {}
for p in primes:
    h = excluding(p)
    for i in range(1, K):
        key = p**i if p**i <= H else 0
        z = tags.setdefault(key, [0] * K)
        for k in range(i, K):
            z[k] += sum(power[p][j] * h[k - j] for j in range(i, k + 1))
allcounts = excluding(0)
assert all(sum(z[k] for z in tags.values()) == k * allcounts[k] for k in range(K))


def possible(n):
    return all(n % p for p in test) and pow(2, n - 1, n) == 1


@cache
def fee(d):
    n = 2 * d * Q
    return (Q - 1) * (Q * possible(n + 1) + possible(n * Q + 1)) + 1


L = Q * Q * (Q - 1)
total = F()
loss = F(175, 24)
mult = lcm(*range(1, K))
for s in sm:
    div = [i for i in sm if s % i == 0]
    both = [i for i in div if i % 3] + [3 * i for i in div]
    d = gcd(s, 176400)
    beta, extra, mden = raw[d]
    loss -= F(8 * len(both), 35 * s)
    for terms, w in ((both, beta), ([i for i in both if i % 3], extra)):
        if not w:
            continue
        const = 20 * sum(fee(i) for i in terms) - 7 * L
        num = max(0, const) * base * mult
        for tag, z in tags.items():
            coef = 20 * (
                sum(fee(i * tag) for i in terms) if tag else len(terms) * Q * Q
            )
            for k in range(1, K):
                num += max(0, const + coef * k) * z[k] * (mult // k)
        total += F(8 * w * num, 35 * s * mden * den * mult * 13 * L)
omitted = (loss * mean + F(175 * (K + 1), 24 * 3**K) * mom) * F(10, 13 * (Q - 1))
with TemporaryDirectory() as tmp:
    exe = Path(tmp) / "linear"
    sp.run(
        [
            os.environ.get("CXX", "c++"),
            "-O3",
            "-std=c++17",
            "-ftrapv",
            "-DSMOOTH=10000LL",
            "-DMAX_PRIME=101",
            Path(__file__).with_name("linear.cpp"),
            "-o",
            exe,
        ],
        check=True,
    )
    lines = sp.check_output([exe, prices], text=True).splitlines()
    q, upper, tail = map(int, lines[0].split()[:3])
    assert q == Q
    for exact, z in [(total, upper), (omitted, tail)]:
        check = F(z, U)
        print(float(exact), float(check), float(check - exact))
        assert exact <= check < exact + F(1, 10**11)
print("PASS")
