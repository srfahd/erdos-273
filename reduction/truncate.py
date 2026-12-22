"""Directed bounds for discarded grid states and large prime powers."""

from fractions import Fraction as F
from math import isqrt

P = 200000
S = 10**30
H = 10**14
LIMIT = 10**60


def ceil(a, b):
    return -(-a // b)


def root(p):
    """Integer upper bound for S times the fifth root of p."""
    low, high = 0, 12 * S
    while low + 1 < high:
        m = (low + high) // 2
        if m**5 >= p * S**5:
            high = m
        else:
            low = m
    assert (high - 1) ** 5 < p * S**5 <= high**5
    return high


def compute():
    primes = bytearray([1]) * (P + 1)
    for p in range(2, isqrt(P) + 1):
        if primes[p]:
            primes[p * p :: p] = bytes(1 + (P - p * p) // p)
    tau = moment = S
    bigT = power = 0
    count = 0
    for p in range(2, P + 1):
        if not primes[p]:
            continue
        c = (
            F(1)
            if p <= 7
            else {
                11: F(148, 100),
                13: F(149, 100),
                17: F(152, 100),
                19: F(147, 100),
                23: F(161, 100),
                29: F(159, 100),
                31: F(157, 100),
                37: F(160, 100),
            }.get(p, F(20, 13))
        )
        if p > 7:
            count += 1
            bigT += ceil(2 * c.numerator * moment, c.denominator * (p - 1))
            power += ceil(2 * c.numerator * tau * p, c.denominator * (p - 1))
        tau += ceil(tau * c.numerator, c.denominator * (p - 1))
        z = F(root(p), p * S)
        factor = 1 - c / p + c * F(p - 1, p) * (1 / (1 - z) ** 2 - 1)
        moment = ceil(moment * factor.numerator, factor.denominator)
    assert LIMIT == (10**12) ** 5
    return count, F(bigT, S * 10**12), F(power, S * H)


if __name__ == "__main__":
    count, a, b = compute()
    print("primes", count)
    print("states", a, float(a))
    print("powers", b, float(b))
    print("total", float(a + b))
    if a + b >= F(26, 10**6):
        raise ArithmeticError("truncation")
