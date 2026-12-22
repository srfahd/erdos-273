"""Cross-check the q=101 stage at smaller smooth cutoff by direct enumeration."""

from itertools import combinations
from fractions import Fraction as F
from functools import cache
from math import gcd, isqrt, lcm
from pathlib import Path
import subprocess as sp
from tempfile import TemporaryDirectory
import sys
import os

Q = 101
S = 1200
K = 25
H = 169
U = 10**16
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
mean = F(0)
second = F(0)
mom = F(1)
for i, p in enumerate(primes):
    a, b = c(i)
    power[p] = [(b * p - a) * p ** (K - 1)] + [
        a * (p - 1) * p ** (K - 1 - j) for j in range(1, K)
    ]
    den *= b * p**K
    second += F(a, b * (p - 1) ** 2) + mean * F(a, b * (p - 1))
    mean += F(a, b * (p - 1))
    mom *= 1 + F(2 * a, b * (p - 3))


def law(v):
    h = [1] + [0] * (K - 1)
    for p in primes:
        a = 0
        while v % p == 0:
            a += 1
            v //= p
        h = [sum(power[p][i] * h[k - i] for i in range(a, k + 1)) for k in range(K)]
    assert v == 1
    return h


tags = [p**i for p in primes for i in range(1, K) if p**i <= H]
joint = {(u, v): law(lcm(u, v)) for u, v in combinations(tags, 2)}
single = {u: law(u) for u in tags}
count = law(1)
extra = [
    (k - 1) * (k * count[k] - sum(y[k] for y in single.values())) for k in range(K)
]
for k in range(2, K):
    assert sum(y[k] for y in joint.values()) + extra[k] >= k * (k - 1) // 2 * count[k]


def possible(n):
    return all(n % p for p in test) and (n > 10**12 or pow(2, n - 1, n) == 1)


@cache
def fee(d):
    n = 2 * d * Q
    return (Q - 1) * (Q * possible(n + 1) + possible(n * Q + 1)) + 1


L = Q * Q * (Q - 1)
mult = lcm(*(k * (k - 1) // 2 for k in range(2, K)))


@cache
def rate(s):
    div = [x for x in sm if s % x == 0]

    def cost(v):
        return sum(fee(d * v) for d in div)

    a = 20 * cost(1) - 7 * L
    t = {u: cost(u) for u in tags}
    value = mult * (
        max(0, a) * count[0]
        + sum(max(0, a + 20 * t[u]) * h[1] for u, h in single.items())
    )

    def pair(b, c, h):
        return sum(
            max(0, a + 10 * k * (b + (k - 1) * c)) * h[k] * (mult // (k * (k - 1) // 2))
            for k in range(2, K)
        )

    for (u, v), h in joint.items():
        value += pair(t[u] + t[v], cost(u * v) if gcd(u, v) == 1 else 0, h)
    val = len(div) * Q**2
    value += pair(2 * val, val, extra)
    return F(value, 13 * L * mult * den)


want = []
for isrow, full in enumerate((F(35, 16), F(175, 48))):
    loss = full
    exact = F()
    for x in sm:
        if isrow and 3 * x > S:
            continue
        d = 3 * x if isrow else x
        mass = F(4, 35 * x)
        loss -= mass * sum(d % i == 0 for i in sm)
        if not isrow:
            exact += mass * rate(x)
        else:
            b, a, c0 = raw[gcd(x, 176400)]
            t = x
            while t % 3 == 0:
                t //= 3
            exact += mass * 2 * (b * rate(d) + a * rate(t)) / c0
    omit = (
        loss * (1 + mean + second) + full * F(1 + K * (K + 1) // 2, 3**K) * mom
    ) * F(20, 13 * (Q - 1))
    want.extend([exact, omit])
with TemporaryDirectory() as tmp:
    exe = Path(tmp) / "pairs"
    sp.run(
        [
            os.environ.get("CXX", "c++"),
            "-O3",
            "-std=c++17",
            "-ftrapv",
            f"-DSMOOTH={S}",
            f"-DSCREEN={H}",
            "-DMAX_PRIME=101",
            Path(__file__).with_name("pairs.cpp"),
            "-o",
            exe,
        ],
        check=True,
    )

    z = sp.check_output([exe, prices, "101", "101"], text=True).split()
    assert z[0] == "101" and len(z) == 7
    for v, w in zip(want, z[1:5]):
        bound = F(int(w), U)
        print(float(v), float(bound), float(bound - v))
        assert v <= bound < v + F(1, 10**10)
print("PASS")
