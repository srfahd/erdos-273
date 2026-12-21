"""Desperdicio forzoso de las clases pequeñas en Erdős 273."""

from math import gcd, isqrt, lcm
from fractions import Fraction


CORE = (4, 6, 10, 12, 16, 18, 30, 36, 40, 60)
EXTRA = (72, 96, 100, 108, 150, 162, 192, 250, 256, 486, 750, 768)
Q = lcm(*CORE)
DEN = lcm(Q, *(lcm(Q, m) for m in EXTRA))


def masks(m):
    base = ((1 << Q) - 1) // ((1 << m) - 1)
    return [base << j for j in range(m)]


def excess():
    if len(set(CORE + EXTRA)) != len(CORE + EXTRA):
        raise ValueError("Módulo repetido")
    for m in CORE + EXTRA:
        d = m
        for p in (2, 3, 5):
            while d % p == 0:
                d //= p
        if d != 1 or m < 4 or any((m + 1) % k == 0 for k in range(2, isqrt(m + 1) + 1)):
            raise ValueError(m)

    charges = {}
    for m in EXTRA:
        g = gcd(Q, m)
        charges[g] = charges.get(g, 0) + DEN // lcm(Q, m)
    fees = [(cost, masks(g)) for g, cost in charges.items()]
    steps = []
    period = 1
    for m in CORE:
        steps.append(masks(m)[: gcd(m, period)])
        period = lcm(period, m)

    best = DEN

    def search(i, U, loss):
        nonlocal best
        bound = loss
        for cost, parts in fees:
            bound += cost * min((U & part).bit_count() for part in parts)
            if bound >= best:
                return
        if i == len(CORE):
            best = bound
            return
        options = sorted(
            ((U & part).bit_count() * (DEN // Q), part) for part in steps[i]
        )
        for extra, part in options:
            if bound + extra >= best:
                break
            search(i + 1, U | part, loss + extra)

    search(0, 0, 0)
    return Fraction(best, DEN)


if __name__ == "__main__":
    print(excess())
