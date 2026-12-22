"""Independent exact check of the q = 101 calculation on shorter smooth lists."""

from fractions import Fraction as F
from itertools import product
from math import isqrt, lcm
import os
from pathlib import Path
import subprocess as sp
from tempfile import TemporaryDirectory

q = 101
L, H, H1 = 40, 720, 120
scale = 10**16


def prime(p):
    return p > 1 and all(p % i for i in range(2, isqrt(p) + 1))


primes = [p for p in range(11, q) if prime(p)]
values = (148, 149, 152, 147, 161, 159, 157, 160)
cs = dict(zip(primes, [F(a, 100) for a in values]))
P = [1] + [0] * (L - 1)
den = 1
moment = F(1)
C = F(0)
tags = []
for p in primes:
    c = cs.get(p, F(20, 13))
    a, b = c.as_integer_ratio()
    C += c / (p - 1)
    moment *= 1 + 2 * c / (p - 3)
    weights = [(b * p - a) * p ** (L - 1)] + [
        a * (p - 1) * p ** (L - 1 - i) for i in range(1, L)
    ]
    den *= b * p**L
    P = [sum(P[j-i] * weights[i] for i in range(j+1)) for j in range(L)]
    tags += [(p, i, p**i, a, b * p**i) for i in range(1, L)]


def smooth(x):
    for p in [2, 3, 5, 7]:
        while x % p == 0:
            x //= p
    return x == 1


xs = [x for x in range(2, H+1, 2) if smooth(x)]
X = 35 * lcm(*xs)
prob = [8 * X // (35 * x) for x in xs]
divs = [sum(1 << j for j, b in enumerate(xs) if x % b == 0) for x in xs]
mx = max(d.bit_count() for d in divs)
small = sum(x <= H1 for x in xs)
missing = F(35, 16) - F(sum(w * d.bit_count() for w, d in zip(prob, divs)), X)

# Direct CRT phases. Each bit records one candidate even divisor.
sieves = {
    p: [sum(1 << i for i, b in enumerate(xs) if (1 + b * u) % p)
        for u in range(p)]
    for p in (3, 5, 7, 11, 13, 17)
}
full = [[0] * (mx+1) for _ in range(7)]
high = [[0] * (mx+1) for _ in range(7)]
for u in product(*[range(int(p < 11), p) for p in sieves]):
    g = sum((u[t+3] == 0) << t for t in range(3))
    if g == 7:
        continue
    mask = -1
    for p, r in zip(sieves, u):
        mask &= sieves[p][r]
    count = [0] * (mx+1)
    for i in range(len(xs)-1, -1, -1):
        count[(mask & divs[i]).bit_count()] += prob[i]
        if i == small or i == 0:
            dest = high[g] if i else full[g]
            for j in range(mx):
                dest[j] = max(dest[j], sum((k-j) * count[k] for k in range(j+1, mx+1)))

# Scale all hinges by X * 13(q-1) * d0 and leave the R masses in units of 1/den.
ds = [1 + r * (r+1)//2 for r in range(L)]
d0 = lcm(*ds)


def generic(arr, g, k):
    value = 0
    for r in range(L-k):
        d = ds[k+r]
        j, m = divmod(7 * (q-1), 20 * d)
        if j < mx:
            value += P[r] * ((20*d-m)*arr[g][j] + m*arr[g][j+1]) * (d0//d)
    return value


hinges = [[sum(P[r] * max(0, 20 * j * ds[k+r] - 7 * (q-1)) * (d0//ds[k+r])
                for r in range(L-k)) for j in range(mx+1)] for k in range(6)]
weights = [[0] * L for _ in range(7)]
rest = [[0] * L for _ in range(7)]
pay = 0


def add(k, v, num, denom, select):
    global pay
    g = sum((v % p == 0) << t for t, p in enumerate((11, 13, 17)))
    weight, rem = divmod(den * num, denom)
    assert rem == 0
    weights[g][k] += weight
    if not select:
        rest[g][k] += weight
        return
    w = q * v
    mask = 0
    for i, b in enumerate(xs[:small]):
        m = 1 + b * w
        if any(m % p == 0 for p in tests if p < 2 * w + 1):
            continue
        if v > 10000 or pow(2, m-1, m) == 1:
            mask |= 1 << i
    pay += weight * sum(prob[i] * hinges[k][(divs[i] & mask).bit_count()]
                        for i in range(small))


tests = [p for p in range(3, 998, 2) if prime(p)]
add(0, 1, 1, 1, True)
for j, (p, k, v, a, b) in enumerate(tags):
    add(k, v, a, b, k <= 5 and v <= 20000)
    for t, l, w, c, d in tags[:j]:
        if t != p and k+l < L:
            add(k+l, v*w, a*c, b*d, k+l <= 5 and max(v, w) <= 20000)

plain = 0
for g in range(7):
    for k in range(L):
        generic_full = generic(full, g, k)
        plain += weights[g][k] * generic_full
        pay += rest[g][k] * generic_full
        pay += (weights[g][k] - rest[g][k]) * generic(high, g, k)
answer = F((q-1) * pay + plain, q * X * den**2 * 13 * (q-1) * d0)
answer += F(20, 13 * (q-1)) * (
    missing * (1 + C + C**2 / 2) + F(35 * 8000, 16 * 3**L) * moment
)

# Reuse the production calculation at a smaller smooth bound, for one stage only.
code = Path(__file__).with_name("high.cpp").read_text()
for old, new in [
    ("H = 100000000000000LL", f"H = {H}"),
    ("H1 = 1000000000", f"H1 = {H1}"),
    ("M = 3000", "M = 64"),
    ("n == 4604 && xs.size() == 23864", f"n == {small} && xs.size() == {len(xs)}"),
    ("if (q > low)", f"if (q == {q})"),
    ("s.update(q);", f"if (q == {q}) break;\n    s.update(q);"),
    ("totals[j] + tail", "totals[j]"),
]:
    assert code.count(old) == 1, old
    code = code.replace(old, new)
with TemporaryDirectory() as td:
    source, exe = Path(td)/"test.cpp", Path(td)/"test"
    source.write_text(code)
    sp.run([os.environ.get("CXX", "c++"), "-std=c++17", "-O3", "-ftrapv",
            source, "-o", exe], check=True)
    lines = sp.check_output([exe], text=True).splitlines()
upper = F(int(next(line for line in lines if line.startswith("97 ")).split()[1]), scale)
assert 0 <= upper - answer < F(1, 10**10)
print("q = 101, exact comparison within 10^-10", float(answer), float(upper))

