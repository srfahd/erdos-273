"""Join the layered upper bounds to the weighted core search."""

from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess as sp
import os
from adaptive.replay import replay
from adaptive import check as t

BASE = Path(__file__).resolve().parent
GRID = BASE.parent / "adaptive"
COUNT = 1563
TARGET = F(171750, 10**6)
M = 40000000
THETA = F(70, 10**8)


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def factors(p):
    early = {
        11: (157, 158),
        13: (162, 164),
        17: (170, 157),
        19: (174, 152),
        23: (191, 166),
        29: (193, 193),
    }
    if p <= 29:
        return early[p]
    return (
        next(
            cap
            for hi, cap in [
                (31, 194),
                (41, 212),
                (53, 240),
                (71, 255),
                (101, 275),
                (1009, 285),
            ]
            if p <= hi
        ),
    )


def surcharges():
    ps = [p for p in range(11, 1010) if prime(p)]
    excess = {}

    def rec(i, x, y, d):
        # x is a lower bound for m, y/d the product of multipliers.
        if 10**8 * y > 70 * d * max(x, M):
            assert i < len(ps)
            for m in range((M // x + 1) * x, (10**8 * y + 70 * d - 1) // (70 * d), x):
                if prime(m + 1):
                    excess[m] = max(excess.get(m, F(0)), F(y, d * m) - THETA)
        elif x >= M:
            return
        for k in range(i, len(ps)):
            p = ps[k]
            if p == 1009:
                u, v, w = x, y, d
                while True:
                    u *= p
                    v *= 285
                    w *= 100
                    assert 10**8 * v <= 70 * w * max(u, M)
                    if u >= M:
                        break
            else:
                u, v, w = x, y, d
                for a in factors(p):
                    u *= p
                    v *= a
                    w *= 100
                    rec(k + 1, u, v, w)

    rec(0, 2, 1, 1)
    return excess


def read():
    primes = [q for q in range(31, 6501) if all(q % p for p in range(2, isqrt(q) + 1))]
    rows = (BASE / "table").read_text().splitlines()
    assert len(rows) == len(primes)
    shells = {g: 0 for g in range(2, 5041, 2) if 5040 % g == 0}
    err = 0
    for q, line in zip(primes, rows):
        p, e, *pairs = map(int, line.split())
        assert p == q and e >= 0 and len(pairs) % 2 == 0
        err += e
        seen = set()
        for g, x in zip(pairs[::2], pairs[1::2]):
            assert g in shells and g not in seen and x >= 0
            seen.add(g)
            shells[g] += x
        assert (not seen and e == 0) or seen == shells.keys()
    return F(err, 10**16), {g: F(s, 10**16) for g, s in shells.items()}


def run():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    with TemporaryDirectory() as directory:

        def compile_cpp(name):
            exe = Path(directory) / name
            sp.run(
                [
                    os.environ.get("CXX", "c++"),
                    "-O3",
                    "-std=c++17",
                    "-ftrapv",
                    GRID / (name + ".cpp"),
                    "-o",
                    exe,
                ],
                check=True,
            )
            return exe

        stage = compile_cpp("stages")
        t.LIMIT = 29
        data = "".join(
            sp.check_output([stage, str(j)], text=True) for j in range(4, 10)
        )
        stages = data
        raw, credit, tags, shells = t.tables(stages)
        err, fees = read()
        raw += err + sum(fees.values())
        print("table", sum(fees.values()), "error", err, flush=True)
        for g, x in fees.items():
            n = sum(gcd(i, 5040) == g for i in range(5040))
            z = x * t.H // n
            shells[g] = tuple(v + z for v in shells[g])
        items = surcharges()
        extra = sum(items.values())
        assert len(items) == 1517 and extra < F(119591, 10**9)
        raw += COUNT * THETA + extra
        print(
            "exceptions",
            COUNT,
            "surcharges",
            len(items),
            float(extra),
            "raw",
            float(raw),
            flush=True,
        )
        t.TARGET = TARGET
        assert raw < F(1171749650, 10**9) < 1 + TARGET
        data = t.encode(credit, tags, shells)
        leaves = sp.check_output(
            [compile_cpp("search")], input=data, text=True
        ).splitlines()
        replay(compile_cpp, stages, data, leaves)
        t.finish(raw, leaves)


if __name__ == "__main__":
    run()
