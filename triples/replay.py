"""Recompute the finite minima with fixed-period masks and sorted exception costs."""

import os
import subprocess
from fractions import Fraction
from math import gcd, prod
from pathlib import Path
from tempfile import TemporaryDirectory

import replay
from triples.check import LIMIT, SCALE


def make_charge():
    # Sieve by prime factors, including the last prime itself.
    size = 10**6 + 2
    factors = [[] for _ in range(size)]
    for p in range(2, size):
        if not factors[p]:
            for n in range(p, size, p):
                factors[n].append(p)
    groups = {}
    for m in range(4, size - 1, 2):
        ps = factors[m]
        if len(factors[m + 1]) != 1 or factors[m + 1][0] != m + 1:
            continue
        if len(ps) < 5 or sum(p > 7 for p in ps) < 3:
            continue
        numerator = prod(2 if p < 509 else 3 for p in ps if p >= 11)
        if numerator * 25000 > m:
            g = gcd(m, replay.L)
            groups.setdefault(g, []).append((numerator, m))
    tables = []
    for g, items in groups.items():
        size = replay.L // g
        values = []
        for k in range(size + 1):
            values.append(
                [
                    -((-a * k * replay.H) // (m * size))
                    for a, m in items
                    if a * k * 25000 > m * size
                ]
            )
        tables.append((replay.cols(g), values))
    default = [-(-replay.H // 25000)] * LIMIT

    def charge(U):
        prices = default.copy()
        for parts, values in tables:
            k = max((part & ~U).bit_count() for part in parts)
            prices.extend(values[k])
        prices.sort(reverse=True)
        return sum(prices[:LIMIT])

    return charge


def main():
    with TemporaryDirectory() as temp:
        binary = Path(temp) / "pairs"
        cpp = Path(__file__).with_name("pairs.cpp")
        subprocess.run(
            [
                os.environ.get("CXX", "c++"),
                "-std=c++17",
                "-O3",
                "-ftrapv",
                str(cpp),
                "-o",
                str(binary),
            ],
            check=True,
        )
        for mode in ("count", "load"):
            rows = subprocess.check_output([binary, mode], text=True).splitlines()
            w = {int(b): Fraction(int(v), SCALE) for b, v in map(str.split, rows)}
            if len(w) != 48:
                raise ArithmeticError("missing shell")
            if mode == "count":
                replay.check(w, Fraction(154662, 10**6), make_charge())
            else:
                replay.check(w, Fraction(159, 1000))


if __name__ == "__main__":
    main()
