"""Costs beyond both sides of two finite rectangles, with outward rounding."""

from fractions import Fraction as F
from math import isqrt

S = 10**30
Y = 2**20


def ceiling(a, b):
    return -(-a // b)


def exp_bound(x):
    assert 0 < x < 100
    v = (1 - x / 10000) ** (-10000)
    return F(ceiling(v.numerator * S, v.denominator), S)


def root_up(p, j):
    # Upper bound for S*p^(1/j). Newton iteration from above.
    a = S**j * p
    b = 1 << ceiling(a.bit_length(), j)
    while True:
        t = ((j - 1) * b + a // b ** (j - 1)) // j
        if t >= b:
            break
        b = t
    b += int(b**j < a)
    assert (b - 1) ** j < a <= b**j
    return b


def bounds(stages=None):
    group = stages is not None
    if group:
        caps = {
            int(p): (F(int(a), 100), F(int(b), 100))
            for rec in stages.split("END\n")
            if rec
            for p, a, b, *_ in [rec.splitlines()[0].split()]
        }
    # Both profiles have a=b=1 through 7. The layer profile is a common envelope.
    if group:
        n, j, c, last, hinge, scale = 36, 9, F(5, 4), 2, F(32, 27), 15
        ratio_log = F(588, 1000)
    else:
        n, j, c, last, hinge, scale = 60, 20, F(3), 3, F(1), 18
        ratio_log = F(1099, 1000)
    prime = bytearray([1]) * Y
    for p in range(2, isqrt(Y - 1) + 1):
        if prime[p]:
            prime[p * p :: p] = bytes(1 + (Y - 1 - p * p) // p)
    m = 13 * S
    prod = S
    for p in range(2, Y):
        if not prime[p]:
            continue
        if p <= 7:
            a, b = F(1), F(1)
        elif group and p >= 97:
            a, b = max(F(p, p - 96), c), F(1)
        else:
            a, b = caps[p] if group else (F(3), F(3 if p <= 53 else 1))
        A, B = a.numerator, a.denominator
        C, D = b.numerator, b.denominator
        if p > 2:
            z = (p - 1) ** 3
            m += ceiling(
                m * A * (7 * D * z + C * (19 * p * p - 20 * p + 7)), B * D * p * z
            )
        u, v = root_up(p, j), S * p
        prod += ceiling(prod * A * u * (D * (v - u) + C * u), B * v * D * (v - u))
    print("M20 upper", ceiling(m, S), "Rankin product below Y", ceiling(prod, S))

    def lower_exp(x):
        val = term = F(1)
        for i in range(1, 12):
            term = term * x / i
            val += term
        return val

    assert lower_exp(ratio_log) > F(n, 20) and lower_exp(F(694, 1000)) > 2
    assert exp_bound(F(69, 100)) < 2
    # From Y to 2^n, then the remaining dyadic blocks.
    moment = F(m, S) * exp_bound(F(701, 100) * c * (ratio_log + F(14, 138)))
    growth = exp_bound(F(701, 50 * n) * last)
    assert growth < 4
    far = moment * 2 * hinge * growth / (n * 2 ** (2 * n) * (1 - growth / 4))
    # For Y<=p<=2^n the maximum of p^(1/j)/log p is at 2^n in both cases.
    assert n % j == 0 and 2**20 * n**j <= 2**n * 20**j
    high = c * F(1001, 1000) * F(100 * 2 ** (n // j), 69 * n) * F(7 * (n - 20) + 14, 10)
    large = F(prod, S) * exp_bound(high) / 10**scale
    print(
        "rectangle",
        2**n,
        "10^" + str(scale * j),
        "far",
        float(far),
        "large",
        float(large),
    )
    return far, large
