"""Charge high powers only above the spare coverage at a middle prime."""

import os
import subprocess as sp
import sys
from bisect import bisect_right
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory

from dozen.middle import (
    GRID,
    HERE,
    LIMIT,
    PRIMES,
    START,
    C,
    K,
    S,
    add_prime,
    ceil,
    cost,
    cum_mass,
    inflate,
    initial,
    intervals,
    profile,
    rank,
    sieve,
    update,
    upper,
    wheel,
)

# Last prime, cutoff X, exponent of 10, Rankin denominator, depth, level.
ROWS = (
    (107, 5 * 10**9, 120, 6, 2, 104),
    (109, 5 * 10**9, 120, 6, 2, 109),
    (109, 4 * 10**8, 100, 6, 1, 92),
)


STRONG = (
    (109, 2500000000, 101, 6, 2, 112),
    (109, 400000000, 100, 6, 1, 105),
)


def threshold(last, q, d, level):
    s = PRIMES[PRIMES.index(last) + 1]
    if d == 1:
        return max(F(level, q), F(1, 5))
    if last == 109 and level == 112 and q == 113:
        return 1 - F(7, q * q)
    return max(F(s - 1, q), 1 - F(q - level, q) ** 2, F(21, 100))


def charge(q, mom, table, d, theta, mult):
    """S times mult E[(B*D/(q^d*(q-1)) - (1-1/mult-theta))_+]."""
    a, b, x = table
    denom = q**d * (q - 1)
    threshold = denom * (1 - 1 / mult - theta)
    assert threshold > 0
    top, bot = threshold.numerator, threshold.denominator
    u = 0
    for j, w in enumerate(mom):
        if j == K:
            u += w * a[0]
        elif w:
            i = bisect_right(x, (S * top) // (bot << j))
            u += w * (a[i] - (top * b[i]) // (bot << j))
    return ceil(u * mult.numerator, denom * mult.denominator * S)


def run(curve, counts, last, cutoff, exponent, j, d, level, direct=False):
    assert (
        last in (103, 107, 109)
        and 1 <= d <= 2
        and 0 < level < PRIMES[PRIMES.index(last) + 1]
    )
    assert START <= cutoff < LIMIT and LIMIT % cutoff == 0
    assert exponent > 0 and 2 <= j <= 20
    assert (S, GRID, C, K) == (10**30, 64, 2048, 36)
    prime = sieve(10 * START if direct else START)
    assert tuple(p for p in range(128) if prime[p]) == PRIMES
    base = initial(curve, last)
    third, prod, powers = 13 * S, S, 0
    special = (last, d, level) == (109, 2, 112)
    bound = 1100 if special else 1000
    for p in range(2, bound + 1):
        if not prime[p]:
            continue
        if p <= last:
            a, b, c, e = profile(last, p)
        else:
            theta = threshold(last, p, d, level)
            gap = (1 - theta) / 2
            if special and p == 113:
                gap = (1 - theta) * F(11, 20)
            elif d == 2:
                gap = min(gap, F(2 if special and p > 139 else 1, 2 * p))
            mult = 1 / (1 - theta - gap)
            powers += charge(p, [S], cum_mass(base), d, theta, mult)
            # T_p has tails min(1,mult/p^i). Only the first can saturate.
            assert 1 <= mult <= p * p
            first = min(F(p), mult)
            later = mult / first
            a, b = first.numerator, first.denominator
            c, e = later.numerator, later.denominator
        prod = rank(a, b, c, e, p, j, 1, prod)
        if p > 13:
            base = add_prime(base, p, a, b, c, e)
        if p > 2:
            z = (p - 1) ** 3
            third += ceil(
                third * a * (7 * e * z + c * (19 * p * p - 20 * p + 7)), b * e * p * z
            )
    table = cum_mass(base)
    mom = [S] + [0] * K
    pay = 0
    theta = threshold(last, bound + 1, d, level)
    assert theta == (F(1, 5) if d == 1 else F(21, 100))
    for p, m, t in intervals(prime, counts, cutoff, direct):
        if m <= bound:
            continue
        if p <= bound:
            p = bound + 1
            t = prime.count(1, p, m + 1)
        if m <= cutoff:
            a, b = (127, 100) if special else (13, 10)
            prod = rank(a, b, 1, 1, p, j, t, prod)
        else:
            assert p > cutoff
            a, b = 2, 1
        mom = update(mom, p, t, a, b)
        third = inflate(third, p, t, a, b)
        if p > cutoff:
            pay += t * cost(p, mom, table, a, b)
        else:
            powers += t * charge(p, mom, table, d, theta, F(a, b))

    growth = F(21, 10)
    assert 2**39 < LIMIT and 7 * LIMIT < F(701, 100) * (LIMIT - 8)
    assert (1 - F(2804, 390000)) ** (-100) < growth < 4
    far = F(2 * 32 * third, 27 * 39 * S * LIMIT**2) * growth / (1 - growth / 4)
    target = 10**exponent * S**j
    lo, hi = 1, 10 ** (30 + ceil(exponent, j)) + 1
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid**j <= target:
            lo = mid
        else:
            hi = mid
    assert lo**j <= target < (lo + 1) ** j
    return F(pay, S), far, F(prod, lo) * wheel(j), F(powers, S)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    args = [s for s in sys.argv[1:] if s != "--direct"]
    rows = [tuple(map(int, args))] if args else ROWS + STRONG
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
        "last cutoff exponent j depth level finite far large powers total (scale 10^15)",
        flush=True,
    )
    for row in rows:
        costs = run(
            outputs["smooth"], outputs["quotients"], *row, direct="--direct" in sys.argv
        )
        print(*row, *(upper(x) for x in costs), upper(sum(costs)), flush=True)


if __name__ == "__main__":
    main()
