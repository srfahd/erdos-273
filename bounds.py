"""Cotas racionales por compresión de congruencias."""

import sys
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt, prod

from core import Q, excess


def sieve(n):
    v = bytearray([1]) * (n + 1)
    v[0] = v[1] = 0
    for p in range(2, isqrt(n) + 1):
        if v[p]:
            v[p * p :: p] = bytes(1 + (n - p * p) // p)
    return v


def power(p, n):
    t = 1
    while t * p <= n:
        t *= p
    return t


def composite(n):
    if n < len(primes):
        return not primes[n]
    # One-sided test. Pseudoprimes stay in the upper bound.
    return gcd(n, primeprod) > 1 or pow(2, n - 1, n) != 1


@lru_cache(maxsize=1)
def weights(prefix, N):
    """Integer masses D*Pr(T=d) and D*Pr(d divides T) for d even."""
    v = {1: (1, 1)}
    D = 1
    total = F(1)
    for p, cp in prefix:
        x, y = cp.numerator, cp.denominator
        total *= int(p != 2) + cp / (p - 1)
        h = power(p, N)
        D *= y * p * h
        nxt = {}
        for d, (w, a) in v.items():
            if p != 2:
                nxt[d] = (w * (y * p - x) * h, a * y * p * h)
            t = p
            while d * t <= N:
                nxt[d * t] = (w * x * (p - 1) * (h // t), a * x * p * (h // t))
                t *= p
        v = nxt
    keys = sorted(v)
    steps = [[d for d in keys if d % (2 * p) == 0] for p, _ in prefix]
    return v, D, total, steps


def stage(q, c, prev, N, losses):
    """Infinite first moment with exclusions inside the finite filter."""
    M = N * 10
    R = power(q, M) * (q - 1)
    v, D, total, steps = weights(tuple(prev.items()), N)
    total /= q - 1
    excluded = 0
    z = {}
    for d, (_, a) in v.items():
        t = q
        s = R // (q - 1)
        while d * t <= M:
            if composite(d * t + 1):
                r = R // t
                s -= r
                excluded += a * r
            t *= q
        z[d] = s
    # Prefix sums give R*Z_q(d) over all even divisors of d.
    for p, indices in zip(prev, steps):
        for d in indices:
            z[d] += z[d // p]
    x, y = c.numerator, c.denominator
    credit = sum(w * min(x * z[d], (x - y) * R) for d, (w, _) in v.items())
    if q >= 11:
        values = defaultdict(int)
        for d, (w, a) in v.items():
            values[gcd(d, Q)] += w * max(0, x * z[d] - (x - y) * R)
        for d, t in values.items():
            losses[d] += F(t, y * D * R)
    return c * total - F(x * excluded + credit, y * D * R)


primes = sieve(10**7 + 1)
primeprod = prod(n for n, v in enumerate(primes[:997]) if v)


def tail(prev):
    third = 13 * prod(
        1 + c * F(7 * p * p - 2 * p + 1, (p - 1) ** 3)
        for p, c in prev.items()
        if p != 2
    )
    return third * (
        sum(F(1, (q - 1) ** 3) for q in range(750, 10000) if primes[q])
        + F(1, 16 * 4999**2)
    )


def run(mixed):
    print("Two large factors" if mixed else "Largest prime factor", flush=True)
    if mixed:
        cs = {11: F(16667, 10000), 13: F(195, 100), 17: F(177, 100), 19: F(178, 100)}
    else:
        cs = {
            p: F(v, 100)
            for p, v in zip(
                [11, 13, 17, 19, 23, 29, 31, 37, 41, 43],
                [167, 164, 177, 185, 196, 215, 223, 225, 230, 245],
            )
        }
    prev = {2: F(1)}
    losses = defaultdict(F)
    surcharge = F(0)
    h = power(2, len(primes) - 2)
    s = F(1, h)
    r = 4
    while r <= h:
        if primes[r + 1]:
            s += F(1, r)
        r *= 2
    for q in range(3, 750 if mixed else 44):
        if not primes[q]:
            continue
        c = F(1) if q <= 7 else cs.get(q, F(11, 4) if q <= 31 else F(3))
        term = stage(q, c, prev, 10**10, losses)
        s += term
        if mixed and q >= 29:
            r = c * max(F(2, q), F(1, 50))
            surcharge += term * r / (1 - r)
        if not mixed or q <= 19:
            prev[q] = c
        if q <= 43 or q in (97, 199, 499, 743):
            print(q, "cumulative", f"{float(s):.12f}", flush=True)
    if mixed:
        t = tail(prev)
        print("tail", f"{float(t):.12f}", flush=True)
        s += t
        surcharge += t * F(3, 47)
        print("surcharge", f"{float(surcharge):.12f}", flush=True)
    discount = excess(losses, F(159, 1000) if mixed else F(1602, 10000))
    print("discount", discount, "upper", f"{float(s - discount):.12f}", flush=True)
    limit = F(1156095 if mixed else 1160133, 10**6)
    required = F(159, 1000) if mixed else F(1602, 10000)
    if (
        s >= limit
        or discount < required
        or s - discount >= (F(998, 1000) if mixed else F(1))
    ):
        raise ArithmeticError("Insufficient bound")
    if s - discount + surcharge >= 1:
        raise ArithmeticError("Insufficient mixed load bound")
    print("PASS", flush=True)


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["smooth"], ["mixed"]):
        sys.exit("python3 bounds.py [smooth|mixed]")
    if "smooth" not in sys.argv:
        run(True)
    if "mixed" not in sys.argv:
        run(False)
