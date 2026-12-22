import os
import subprocess as sp
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, prod
from pathlib import Path
from tempfile import TemporaryDirectory

from adaptive import check as t
from adaptive.replay import replay

from high import errors, mult, primes, tail

SRC = Path(t.__file__).resolve().parent
BASE = Path(__file__).resolve().parent
GOAL = F(171750, 10**6)
LIMIT = 1301
COUNT = 29


def exceptional():
    p = primes(281)
    L = F(1, 100000)
    X, Y, Z, W = sorted((mult(i) / i for i in p), reverse=True)[:4]
    T = max(mult(i) / i for i in p if i >= 31)
    assert T == F(194, 3100)
    assert (
        max(
            X * Y * Z * W * T / 2,
            X * Y * Z * T / 2 * F(158, 1100),
            X * Y * T / 30 * F(158, 1100),
        )
        < L
    )
    assert max(X * Y * Z / 2, X * Y / 30) * F(3, 281) < L
    assert max(X * Y * Z * T / 12, X * Y * T / 120) < L
    result = []
    for k, hs in [(3, (30, 60, 90)), (4, (2, 4, 6, 8, 10))]:
        for ps in combinations(p, k):
            if ps[-1] < 31:
                continue
            u = prod(ps)
            if u * min(hs) >= 3**k * 10**5:
                continue
            v = prod(int(100 * mult(r)) for r in ps)
            for h in hs:
                m = h * u
                if v * 10**5 <= m * 100**k:
                    continue
                if all((1 + m) % i for i in range(2, isqrt(m + 1) + 1)):
                    result.append((F(v, m * 100**k), m))
    return sorted(result, reverse=True)


def read():
    qlist = [q for q in primes(LIMIT + 1) if q >= 31]
    rows = (BASE / "table").read_text().splitlines()
    assert len(qlist) == len(rows)
    fees = {i: 0 for i in range(2, 5041, 2) if 5040 % i == 0}
    total = 0
    for q, line in zip(qlist, rows):
        p, *data = map(int, line.split())
        assert q == p and len(data) == 2 * len(fees) and data[::2] == list(fees)
        for g, y in zip(data[::2], data[1::2]):
            assert y >= 0
            total += y
            if q <= 397 or 709 <= q <= 739:
                fees[g] += y
    assert sum(fees.values()) == 24174830443457
    return F(total, 10**15), fees


def check(stages, compile_cpp):
    t.LIMIT = 29
    raw, credit, tags, shells = t.tables(stages)
    feesum, fees = read()
    err = errors(LIMIT)
    rem = tail(LIMIT)
    raw += feesum + sum(err) + sum(rem)
    for g, w in fees.items():
        n = sum(gcd(i, 5040) == g for i in range(5040))
        z = w * t.H // (n * 10**15)
        shells[g] = tuple(v + z for v in shells[g])
    print(
        "table",
        feesum,
        "errors",
        list(map(float, err)),
        "tail",
        list(map(float, rem)),
        flush=True,
    )
    print("base", float(raw), "space", float(1 + GOAL - raw), flush=True)
    costs = exceptional()
    print("candidates", len(costs), flush=True)
    assert len(costs) >= COUNT + 1
    cap = sum(x for x, m in costs[:COUNT])
    raw += cap
    print(
        "count",
        COUNT,
        "sum",
        float(cap),
        "next",
        float(costs[COUNT][0]),
        "raw",
        float(raw),
        flush=True,
    )
    assert raw < F(1171741159, 10**9) < 1 + GOAL
    t.TARGET = GOAL
    inp = t.encode(credit, tags, shells)
    leaves = sp.check_output([compile_cpp("search")], text=True, input=inp).splitlines()
    replay(compile_cpp, stages, inp, leaves)
    t.finish(raw, leaves)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    with TemporaryDirectory() as output:

        def compile_cpp(name):
            exe = Path(output) / name
            sp.run(
                [
                    os.environ.get("CXX", "c++"),
                    "-O3",
                    "-std=c++17",
                    "-ftrapv",
                    SRC / (name + ".cpp"),
                    "-o",
                    exe,
                ],
                check=True,
            )
            return exe

        stage = compile_cpp("stages")
        stages = "".join(
            sp.check_output([stage, str(j)], text=True) for j in range(4, 10)
        )
        check(stages, compile_cpp=compile_cpp)


if __name__ == "__main__":
    main()
