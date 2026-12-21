"""Tail lower bounds for blanket worst-phase wheel estimates."""

from math import isqrt, prod
from fractions import Fraction as F

END = 65536
GRID = 128
SIZE = 23 * GRID
UNIT = 10**31


def primes(N):
    ok = bytearray([1]) * (N + 1)
    for p in range(2, isqrt(N) + 1):
        if ok[p]:
            ok[p * p :: p] = bytes(1 + (N - p * p) // p)
    return [p for p in range(3, N + 1, 2) if ok[p]]


def wheel():
    ps = primes(END)
    W = prod(F(p - 2, p - 1) for p in ps if p < 10000)
    ratios = [F(1591, 10000), F(1069, 10000), F(8838, 100000), W]
    offsets = [int(r * UNIT) for r in ratios]
    for cap, r in zip((97, 997, 4297, 9973), ratios):
        if r > prod(F(p - 2, p - 1) for p in ps if p <= cap):
            raise ArithmeticError()
    v = [0] * SIZE
    for t in range(1, 65):
        j = (t**GRID).bit_length() - 1
        v[j] += UNIT // 2 ** (t + 1)
    z = [(1 << j) * UNIT for j in range(GRID)]
    for j in range(GRID):
        for _ in range(7):
            z[j] = isqrt(z[j] * UNIT)
    zs = [z[i % GRID] << (i // GRID) for i in range(SIZE)]
    sums = [0] * len(offsets)
    for p in ps:
        a, b = (1, 1) if p <= 7 else (20, 13)
        if p > 4300:
            tot = 0
            mom = 0
            active = len(offsets)
            for i in range(SIZE - 1, -1, -1):
                while (
                    active and 20 * offsets[active - 1] * zs[i] <= 7 * (p - 1) * UNIT**2
                ):
                    active -= 1
                    sums[active] += (
                        20 * offsets[active] * mom - 7 * (p - 1) * UNIT**2 * tot
                    ) // (13 * (p - 1) * UNIT**2)
                if not active:
                    break
                tot += v[i]
                mom += v[i] * zs[i]
            if active:
                raise ArithmeticError()
        if p > 97:
            y = b * p
            u = [(x * (y - a) + w * a) // y for x, w in zip(v, [0] * GRID + v)]
        else:
            u = [x * (b * p - a) // (b * p) for x in v]
            for t in range(1, 41):
                j = (
                    ((p - 2 + t * (p - 1)) ** GRID) // ((p - 2) ** GRID)
                ).bit_length() - 1
                r = a * (p - 1)
                s = b * p ** (t + 1)
                if s > UNIT * r:
                    break
                for i in range(SIZE - j):
                    u[i + j] += v[i] * r // s
        v = u
    return [F(x, UNIT) for x in sums]


if __name__ == "__main__":
    cost = wheel()
    print([float(x) for x in cost])
    if cost[-1] <= F(1, 1000):
        raise ArithmeticError("too small")
