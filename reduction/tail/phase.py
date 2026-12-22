"""Scalar tail certificate by integration over the 13-smooth component."""

import os
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from finite import ceil, cum_mass, step_small, update_s, inflate, cost, S, C, GRID, K
from fractions import Fraction as F
from math import prod, isqrt

N = 300000000


def b0(prime, light, full):
    ps = [2, 3, 5, 7, 11, 13]
    c = [F(1)] * 4 + [F(148, 100), F(149, 100)]
    mu = prod(int(p != 2) + a / (p - 1) for p, a in zip(ps, c))
    third = F(13) * prod(
        1 + a * F(7 * p * p - 2 * p + 1, (p - 1) ** 3) for p, a in zip(ps[1:], c[1:])
    )
    E = ceil(third.numerator * S, third.denominator)
    # Omitted 13-smooth states
    t = 10**14

    def preserved(i, n, P, power=1):
        if i == len(ps):
            return P
        p = ps[i]
        a = c[i].numerator
        b = c[i].denominator
        k = 0
        total = 0
        if p != 2:
            total += preserved(i + 1, n, P * (b * p - a) // (b * p), power)
        while n <= t // p:
            n *= p
            k += 1
            total += preserved(
                i + 1,
                n,
                P * a * (p - 1) * (k + (p != 2)) ** power // (b * p ** (k + 1)),
                power,
            )
        return total

    tail = ceil(mu.numerator * S, mu.denominator) - preserved(0, 1, S)
    E -= preserved(0, 1, S, 3)
    E += ceil(int(light[0].split()[2]) * S, 10**18)
    allv = [S] + [0] * C
    pure = [S] + [0] * 32
    for p in range(17, 500):
        if not prime[p]:
            continue
        a, b = {
            17: (152, 100),
            19: (147, 100),
            23: (161, 100),
            29: (159, 100),
            31: (157, 100),
            37: (160, 100),
        }.get(p, (20, 13))
        if p == 17:
            E += ceil(E * a * (7 * p * p - 2 * p + 1), b * (p - 1) ** 3)
            continue
        allv = step_small(allv, p, a, b)
        pure = [
            (z * p * (b * p - a) + 2 * y * a * (p - 1)) // (b * p * p)
            for y, z in zip([0] + pure, pure)
        ]
        E += ceil(E * a * (7 * p * p - 2 * p + 1), b * (p - 1) ** 3)
    # Remove the squarefree part with at most 32 prime factors using lower masses.
    omitted = ceil(tail * sum(allv), S)
    for k, z in enumerate(pure):
        allv[k * GRID] -= z
    assert min(allv) >= 0

    def curves(lines):
        v = [0] * (C + 1)
        v[C] = omitted
        curves = [0] * (C + 1)
        for line in lines:
            k, j, w = map(int, line.split())
            if k == -2:
                continue
            h = (j**GRID - 1).bit_length()
            if k < 0:
                curves[h] += j * w
            else:
                v[min(C, k * GRID + h)] += ceil(j * w * S, 10**36)
        for i, x in enumerate(curves):
            if x:
                for j, y in enumerate(allv):
                    v[min(C, i + j)] += ceil(x * y, 10**36)
        return v

    x = curves(light)
    y = curves(full)
    # If T_17=k, one choice of exponent in the sampled divisor uses the
    # full wheel, and k choices use the light wheel.
    p, a, b = 17, 152, 100
    v = [0] * (C + 1)
    for k in range(21):
        jump = ((k + 1) ** GRID - 1).bit_length()
        num, den = (b * p - a, b * p) if k == 0 else (a * (p - 1), b * p ** (k + 1))
        for i in range(C + 1):
            v[min(C, i + jump)] += ceil(num * (k * x[i] + y[i]), den)
    v[C] += ceil(23 * a * sum(x), b * p**21)
    return v, E


def run(light, full):
    prime = bytearray([1]) * N
    for p in range(2, isqrt(N - 1) + 1):
        if prime[p]:
            prime[p * p :: p] = bytes(1 + (N - 1 - p * p) // p)
    v, E = b0(prime, light, full)
    print("small factors first and third", sum(v) / S, E / S, flush=True)
    table = cum_mass(v)
    n = 500
    mom = [S] + [0] * K
    finite = 0
    cuts = [
        500,
        1000,
        2000,
        3000,
        4300,
        10000,
        30000,
        50000,
        60000,
        62500,
        65000,
        66000,
        67000,
        67500,
        70000,
        75000,
        80000,
        90000,
        100000,
        120000,
        140000,
        160000,
        180000,
        200000,
        250000,
        300000,
        500000,
        1000000,
        2000000,
        5000000,
        10000000,
        100000000,
        N,
    ]
    values = {}
    for cut in cuts:
        while n <= min(cut, N - 1):
            m = min(cut + 1, N, n + max(1, n // 512))
            t = prime.count(1, n, m)
            if t:
                mom = update_s(mom, n, t)
                E = inflate(E, n, t)
                if n > 500:
                    finite += t * cost(n, mom, table)
            n = m
        values[cut] = finite
        print("cut", cut, finite / S, E / S, flush=True)
    # Elementary numerical comparisons used only for the final analytic bound.
    assert 4**13 < N and N % 2 == 0
    assert (1 + F(11, 13 * 10**5 - 11)) ** (10**5) < F(7, 3)
    # prime count in [N,2N) <= N log4/log N < N/13 if N>=10^8
    # third moment growth < exp(11/13) < 7/3
    # sum 2*(N/13)*(7/3)*E/N^3 times 1/(1-7/12) < E/N^2
    tail = ceil(E, N * N)
    for cut, z in values.items():
        print(cut, (finite - z + tail) / S)
    for cut, bound in [
        (4300, 18019),
        (10000, 8896),
        (50000, 1996),
        (67000, 1493),
        (100000, 993),
        (140000, 700),
        (200000, 481),
        (500000, 179),
        (1000000, 84),
    ]:
        if (finite - values[cut] + tail) * 10**6 >= bound * S:
            raise ArithmeticError("insufficient bound")
    print("PASS")


if __name__ == "__main__":
    with TemporaryDirectory() as work:
        exe = Path(work) / "phase"
        subprocess.run(
            [
                os.environ.get("CXX", "c++"),
                "-O3",
                "-std=c++17",
                "-ftrapv",
                str(Path(__file__).with_name("phase.cpp")),
                "-o",
                str(exe),
            ],
            check=True,
        )
        tables = [
            subprocess.check_output([exe, str(p)], text=True).splitlines()
            for p in (13, 17)
        ]
    run(*tables)
