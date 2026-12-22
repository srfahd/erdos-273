"""Join the unrestricted six-row policy through 29 to the pair table from 31 on."""

from fractions import Fraction as F
from math import gcd
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess as sp
import os
import sys
import transport.check as t
from core import Q
from high import mult, primes, tail
from triples.check import power

BASE = Path(__file__).resolve().parent
GRID = BASE.parent / "transport"
COUNT = 19
TARGET = F(169400, 10**6)
BUDGET = F(496, 10**6)


def exceptions():
    # Bound every unlisted charge by 21 millionths.
    from itertools import combinations
    from math import prod, isqrt

    threshold = F(21, 10**6)
    ps = primes(101)
    costs = []
    for k, ds in ((2, (210,)), (3, (30, 42))):
        for P in combinations(ps, k):
            if P[-1] < 31:
                continue
            for d in ds:
                m = d * prod(P)
                if all((1 + m) % i for i in range(2, isqrt(m + 1) + 1)):
                    costs.append((prod(mult(p) for p in P) / m, m))
    costs.sort(reverse=True)
    total = sum(w for w, _ in costs[:COUNT])
    assert len(set(m for _, m in costs)) == len(costs)
    assert costs[COUNT - 1][0] > threshold and total < BUDGET
    print("largest", *(m for _, m in costs[:COUNT]), "sum", total, flush=True)
    return BUDGET


def errors(q0):
    missing = F(245, 144)
    levels = [
        [2**i for i in range(1, 30)],
        [3**i for i in range(19)],
        [5**i for i in range(13)],
        [7**i for i in range(11)],
    ]
    for a, A in enumerate(levels[0], 1):
        for b, B in enumerate(levels[1], 1):
            for d, C in enumerate(levels[2], 1):
                for f, D in enumerate(levels[3], 1):
                    n = A * B * C * D
                    if n <= 10**9:
                        missing -= F(8 * (a * (b - 1) + (a + 1) // 2) * d * f, 35 * n)
    mean = pairs = triples = omitted = 0
    mgf = 1
    large = high = many = 0
    for p in primes(q0 + 1):
        c = mult(p)
        b = c if p <= 53 else F(1)
        t = c / p * (1 + b / (p - 1))
        v = c * b / (p - 1) ** 2
        large += t * missing * (1 + mean + pairs + triples)
        high += t * F(245, 144) * omitted * (1 + mean + pairs)
        many += t * F(245, 144) * mgf * F(2626, 3**25)
        omitted += c * b / (power(p, 10**6) * (p - 1))
        mgf *= 1 + c / p * (1 + 3 * b / (p - 3)) * 2
        triples += t * pairs + v * mean + v / (p - 1)
        pairs += mean * t + v
        mean += t
    return large, high, many


def compile_tables(directory):
    def build(name, source):
        exe = Path(directory) / name
        file = exe.with_suffix(".cpp")
        file.write_text(source)
        sp.run(
            [
                os.environ.get("CXX", "c++"),
                "-O3",
                "-std=c++17",
                "-ftrapv",
                file,
                "-o",
                exe,
            ],
            check=True,
        )
        return exe

    def change(text, old, new, n=1):
        assert text.count(old) == n
        return text.replace(old, new)

    # Keep both conditional caps equal to the pair profile on the early grid.
    grid = change((GRID / "stages.cpp").read_text(), "193, 194", "191, 191", 2)
    grid = change(grid, "158, 164, 157, 152, 166", "157, 162, 170, 174, 191")
    grid = change(grid, "i <= 18", "i <= 9")
    out = sp.check_output([build("grid", grid)], text=True)
    for record in out.split("END")[:-1]:
        p, a, b, _, _ = map(int, record.split()[:5])
        assert a == b == mult(p) * 100

    return out, build("search", (GRID / "search.cpp").read_text())


def run():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    with TemporaryDirectory() as directory:
        out, exe = compile_tables(directory)
        t.PRIMES = (11, 13, 17, 19, 23, 29)
        t.TARGET = TARGET
        raw, credit, tags, shells = t.tables(out)
        table = {}
        for line in Path(sys.argv[1]).read_text().splitlines():
            g, x = map(int, line.split())
            assert g not in table and x >= 0
            table[g] = F(x, 10**15)
        assert set(table) == set(shells)
        for g, x in table.items():
            raw += x
            n = sum(gcd(i, Q) == g for i in range(Q))
            add = x * t.H // n
            shells[g] = tuple(v + add for v in shells[g])
        er, hi = [x - y for x, y in zip(errors(709), errors(29))], tail()
        raw += sum(er) + sum(hi)
        print(
            "table", float(sum(table.values())), "errors", *map(float, er), flush=True
        )
        print("tail", *map(float, hi), "total", float(raw), flush=True)
        raw += exceptions()
        assert raw < 1 + TARGET
        print("exceptions", COUNT, "combined", float(raw), flush=True)
        data = t.encode(credit, tags, shells)
        leaves = sp.check_output([exe], text=True, input=data).splitlines()
        t.finish(raw, leaves)


if __name__ == "__main__":
    run()
