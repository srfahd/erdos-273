"""Joint upper charges outside a rectangle, using the split prefix profile."""

import os
import subprocess as sp
import sys
from fractions import Fraction as F
from math import gcd, isqrt
from functools import lru_cache
from pathlib import Path
from tempfile import TemporaryDirectory

from branches.tail import root_up
from reduction.pairs.joint.joint import cost, inflate, update
from reduction.tail.finite import C, GRID, K, S, ceil, cum_mass

HERE = Path(__file__).resolve().parent
LIMIT = 10**12
START = isqrt(LIMIT)
PRIMES = (
    2,
    3,
    5,
    7,
    11,
    13,
    17,
    19,
    23,
    29,
    31,
    37,
    41,
    43,
    47,
    53,
    59,
    61,
    67,
    71,
    73,
    79,
    83,
    89,
    97,
    101,
    103,
    107,
    109,
    113,
    127,
)
FIRST = (
    100,
    100,
    100,
    100,
    157,
    162,
    170,
    174,
    191,
    193,
    194,
    212,
    214,
    234,
    244,
    268,
    251,
    260,
)
LATER = (
    100,
    100,
    100,
    100,
    158,
    164,
    157,
    152,
    166,
    193,
    194,
    228,
    246,
    257,
    260,
    265,
    200,
    203,
)


LEVEL = 50


def profile(last, p):
    if p <= last:
        i = PRIMES.index(p)
        if i < len(FIRST):
            return FIRST[i], 100, LATER[i], 100
        return 268, 100, 240, 100
    k = PRIMES[PRIMES.index(last) + 1] - 1
    if p**2 * (p - k) > (p - LEVEL) ** 3 and 4 * p**3 > 5 * (p - LEVEL) ** 3:
        return p**3, (p - LEVEL) ** 3, 1, 1
    if p < 5 * k:
        return p, p - k, 1, 1
    return 5, 4, 1, 1


def trials(p, a, b, c, d):
    # Each entry gives exponent, first moment factor, bin shift and probability.
    for t in range(int(p == 2), 61 if p <= 13 else 21):
        mult = t + int(p != 2)
        h = (mult**GRID - 1).bit_length()
        if t == 0:
            n, m = b * p - a, b * p
        elif t == 1:
            n, m = a * (d * p - c), b * d * p * p
        else:
            n, m = a * c * (p - 1), b * d * p ** (t + 1)
        yield t, mult, h, n, m


def add_prime(u, p, a, b, c, d):
    v = [0] * (C + 1)
    step = 61 if p <= 13 else 21
    base = b * d * p**step
    for _, k, h, n, m in trials(p, a, b, c, d):
        mult = k * n * (base // m)
        for i, z in enumerate(u):
            if z:
                v[min(i + h, C)] += z * mult
    v[C] += (step + 2) * a * c * sum(u)
    return [ceil(z, base) for z in v]


def initial(curve, last):
    # The raw table includes states beyond the cutoff. Subtract lower bounds
    # only in the same bins where the retained raw states were inserted.
    vals = []
    u = [S] + [0] * C
    for p in (2, 3, 5, 7, 11, 13):
        args = profile(last, p)
        vals.append((p, list(trials(p, *args))))
        u = add_prime(u, p, *args)
    seen = 0

    def sub(i, d, h, z):
        nonlocal seen
        if i == len(vals):
            u[min(C, h)] -= z
            seen += 1
            return
        p, t = vals[i]
        for j, k, x, a, b in t:
            if d * p**j > LIMIT:
                break
            sub(i + 1, d * p**j, h + x, z * k * a // b)

    sub(0, 1, 0, S)
    assert min(u) >= 0 and seen == 100907
    for line in curve.splitlines():
        j, w = map(int, line.split())
        assert 1 <= j <= 3600 and w > 0
        u[(j**GRID - 1).bit_length()] += ceil(w * j * S, 10**18)
    return u


def sieve(n):
    prime = bytearray([1]) * (n + 1)
    prime[:2] = bytes(2)
    for p in range(2, isqrt(n) + 1):
        if prime[p]:
            prime[p * p :: p] = bytes(1 + (n - p * p) // p)
    return prime


def intervals(prime, counts, cutoff, direct=False):
    # All block limits are inclusive. Start with a direct sieve.
    n = 701
    while n <= START:
        m = min(START, n + n // 64 - 1)
        t = prime.count(1, n, m + 1)
        if t:
            yield n, m, t
        n = m + 1
    last, cnt = START, prime.count(1, 2, START + 1)
    # Check every reported value through 10^7 against an ordinary sieve.
    i, checked, known = START, START, cnt
    for line in counts.splitlines():
        p, w = map(int, line.split())
        assert p == LIMIT // i
        i -= 1
        if direct and p < len(prime):
            known += prime.count(1, checked + 1, p + 1)
            assert w == known
            checked = p
        if p > last and (p - last >= last // 64 or p == cutoff):
            assert 0 <= w - cnt <= p - last
            yield last + 1, p, w - cnt
            last, cnt = p, w
    assert last == LIMIT and i == 0


def expup(a, b, t):
    v = S
    x = ceil(S * a, b)
    while t:
        if t & 1:
            v = ceil(v * x, S)
        t >>= 1
        if t:
            x = ceil(x * x, S)
    return v


@lru_cache(None)
def wheel(j):
    """Fraction remaining after requiring 2|m and gcd(m+1,1155)=1.

    j=0 starts from the projection sum already restricted to even m.
    Otherwise the denominator is the unrestricted Rankin product.
    """
    mod = 3 * 5 * 7 * 11
    dist = {1: S}
    excess = 0
    for p in (2, 3, 5, 7, 11):
        a, b, c, d = profile(103, p)
        # Normalize separately over the exponents at each prime.
        start = int(p == 2 and j == 0)
        if j:
            top = root_up(p, j)
            lo, hi = F(top - 1, S * p), F(top, S * p)
        else:
            lo = hi = F(1, p)

        def mass(x, e):
            return x**e * (1 if e == 0 else F(a, b) if e == 1 else F(a * c, b * d))

        def up(x):
            return ceil(x.numerator * S, x.denominator)

        denominator = int(start == 0) + mass(lo, 1) + mass(lo, 2) / (1 - lo)
        excess += up(mass(hi, 100) / (1 - hi) / denominator)
        local = {}
        for e in range(int(p == 2), 100):
            key = pow(p, e, mod)
            local[key] = local.get(key, 0) + up(mass(hi, e) / denominator)
        new = {}
        for u, w in dist.items():
            for v, h in local.items():
                k = u * v % mod
                new[k] = new.get(k, 0) + ceil(w * h, S)
        dist = new
    peak = max(
        sum(w for u, w in dist.items() if gcd(1 + r * u, mod) == 1)
        for r in range(mod)
        if gcd(r, mod) == 1
    )
    return F(peak + excess, S)


def rank(a, b, c, d, p, j, t, prod):
    u, v = root_up(p, j), S * p
    den = b * v * d * (v - u)
    num = a * u * (d * (v - u) + c * u)
    return ceil(prod * expup(num + den, den, t), S)


def run(curve, counts, last, cutoff, exponent, j, max_power, direct=False):
    assert LEVEL == 50 and 4 * 701**3 < 5 * (701 - LEVEL) ** 3
    assert last in (103, 107) and max_power == 3
    assert START <= cutoff < LIMIT and LIMIT % cutoff == 0
    assert exponent > 0 and 2 <= j <= 20 and 1 <= max_power <= 10
    assert (S, GRID, C, K) == (10**30, 64, 2048, 36)
    prime = sieve(10 * START if direct else START)
    assert tuple(p for p in range(128) if prime[p]) == PRIMES
    base = initial(curve, last)
    third, prod = 13 * S, S
    even, powers = S, 0
    for p in range(2, 701):
        if not prime[p]:
            continue
        a, b, c, d = profile(last, p)
        # Before adjoining p, even bounds the projection sum on even cofactors.
        if p > last:
            powers += ceil(even * a, b * p**max_power * (p - 1))
        even = (even if p > 2 else 0) + ceil(
            even * a * (d * (p - 1) + c), b * d * p * (p - 1)
        )
        prod = rank(a, b, c, d, p, j, 1, prod)
        if p > 13:
            base = add_prime(base, p, a, b, c, d)
        if p > 2:
            z = (p - 1) ** 3
            third += ceil(
                third * a * (7 * d * z + c * (19 * p * p - 20 * p + 7)),
                b * d * p * z,
            )
    table = cum_mass(base)
    mom = [S] + [0] * K
    pay = 0
    for p, m, t in intervals(prime, counts, cutoff, direct):
        if m <= cutoff:
            a, b = 5, 4
            prod = rank(a, b, 1, 1, p, j, t, prod)
            even = ceil(even * expup(4 * (p - 1) + 5, 4 * (p - 1), t), S)
        else:
            assert p > cutoff
            a, b = 2, 1
        mom = update(mom, p, t, a, b)
        third = inflate(third, p, t, a, b)
        if p > cutoff:
            pay += t * cost(p, mom, table, a, b)

    # Dyadic tail. Each interval starts at x >= 10^12 > 2^39.
    growth = F(21, 10)
    assert 2**39 < LIMIT and 7 * LIMIT < F(701, 100) * (LIMIT - 8)
    assert (1 - F(2804, 390000)) ** (-100) < growth < 4
    far = F(2 * 32 * third, 27 * 39 * S * LIMIT**2) * growth / (1 - growth / 4)

    # Lower bound for S times 10^(exponent/j), checked by integer powers.
    target = 10**exponent * S**j
    lo, hi = 1, 10 ** (30 + ceil(exponent, j)) + 1
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid**j <= target:
            lo = mid
        else:
            hi = mid
    assert lo**j <= target < (lo + 1) ** j
    # For q > 700, use the full even product and sum over all integers q-1.
    powers += ceil(5 * even, 4 * max_power * 699**max_power)
    return F(pay, S), far, F(prod, lo) * wheel(j), F(powers, S) * wheel(0)


def upper(x):
    return ceil(x.numerator * 10**15, x.denominator)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    args = [s for s in sys.argv[1:] if s != "--direct"]
    rows = (
        [tuple(map(int, args))]
        if args
        else [(103, 10000000, 62, 5, 3), (107, 40000000, 72, 6, 3)]
    )
    outputs = {}
    with TemporaryDirectory() as work:
        for name in ("quotients", "smooth"):
            binary = Path(work) / name
            sp.run(
                [
                    os.environ.get("CXX", "c++"),
                    "-std=c++17",
                    "-O3",
                    "-ftrapv",
                    HERE / (name + ".cpp"),
                    "-o",
                    binary,
                ],
                check=True,
            )
            outputs[name] = sp.check_output([binary], text=True)
    print(
        "last cutoff exponent j max_power finite far large powers total (scale 10^15)",
        flush=True,
    )
    for row in rows:
        costs = run(
            outputs["smooth"], outputs["quotients"], *row, direct="--direct" in sys.argv
        )
        print(*row, *(upper(x) for x in costs), upper(sum(costs)), flush=True)


if __name__ == "__main__":
    main()
