"""Optional stronger unrestricted tail bound for profile 1 of the grid experiment."""

from fractions import Fraction as F
from math import prod, isqrt
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from finite import ceil, cum_mass, step_small, update_s, inflate, cost, S, C, GRID, K, N


def generate():
    src = Path(__file__).with_name("wheel13.cpp")
    with TemporaryDirectory() as work:
        exe = Path(work) / "wheel13"
        subprocess.run(
            [
                os.environ.get("CXX", "c++"),
                "-std=c++17",
                "-O3",
                "-ftrapv",
                str(src),
                "-o",
                str(exe),
            ],
            check=True,
        )
        return subprocess.check_output([exe], text=True).splitlines()


def b0():
    # Profile 1 of the grid experiment
    ps = [2, 3, 5, 7, 11, 13]
    c = [F(1)] * 4 + [F(148, 100), F(149, 100)]
    mu = prod(int(p != 2) + a / (p - 1) for p, a in zip(ps, c))
    third = F(13) * prod(
        1 + a * F(7 * p * p - 2 * p + 1, (p - 1) ** 3) for p, a in zip(ps[1:], c[1:])
    )
    v = [0] * (C + 1)
    for line in generate():
        m, b = map(int, line.split())
        den = m
        num = 1
        L = 1
        for p, a in zip(ps, c):
            t = 0
            while m % p == 0:
                t += 1
                m //= p
            L *= t + int(p != 2)
            num *= a.numerator * (p - 1) if t else a.denominator * p - a.numerator
            den *= a.denominator * p
        assert m == 1
        w = F(num, den)
        v[(b**GRID - 1).bit_length()] += ceil(b * w.numerator * S, w.denominator)
        mu -= L * w
        third -= (L**3 - b**3) * w
    v[C] = ceil(mu.numerator * S, mu.denominator)
    print("overflow", v[C] / S)
    return v, ceil(third.numerator * S, third.denominator)


def run():
    prime = bytearray([1]) * N
    for p in range(2, isqrt(N - 1) + 1):
        if prime[p]:
            prime[p * p :: p] = bytes(1 + (N - 1 - p * p) // p)
    v, E = b0()
    print("base first and third", sum(v) / S, E / S, flush=True)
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
        v = step_small(v, p, a, b)
        E += ceil(E * a * (7 * p * p - 2 * p + 1), b * (p - 1) ** 3)
    print("small factors first and third", sum(v) / S, E / S, flush=True)
    table = cum_mass(v)
    n = 500
    mom = [S] + [0] * K
    finite = 0
    cuts = [
        4300,
        10000,
        30000,
        50000,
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
                if n > 4300:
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

    for cut, v in (
        (100000, 1449),
        (140000, 1029),
        (200000, 714),
        (500000, 281),
        (1000000, 146),
    ):
        if (finite - values[cut] + tail) * 10**6 >= v * S:
            raise ArithmeticError("insufficient bound")


if __name__ == "__main__":
    run()
