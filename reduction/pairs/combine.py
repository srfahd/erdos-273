"""Exact final comparison. Run from the repository root after regenerating the input tables."""

from fractions import Fraction as F
from pathlib import Path
from math import isqrt
from tempfile import TemporaryDirectory
import subprocess as sp
import os
from reduction.mixed.extra import phase, S


folder = Path(__file__).resolve().parent


def read_charges():
    data = "".join(f"{g} {x}\n" for g, x in phase().items())
    with TemporaryDirectory() as td:
        exe = Path(td) / "exception"
        sp.run(
            [
                os.environ.get("CXX", "c++"),
                "-O3",
                "-std=c++17",
                "-ftrapv",
                folder / "exceptions.cpp",
                "-o",
                exe,
            ],
            check=True,
        )
        return sp.check_output([exe], text=True, input=data)


root = Path(__file__).resolve().parents[2]


def lines(file):
    return (root / file).read_text().splitlines()


def run():
    small = next(
        line
        for line in lines("checks/rows-small.txt")
        if line.startswith("exact selected threshold")
    )
    R = F(small.split()[-1])
    twelve = lines("reduction/twelve/check.txt")
    below = F(sum(int(line.split()[-1]) for line in twelve if line[0].isdigit()), 2**57)
    above = F(
        sum(
            int(line.split()[-1])
            for line in lines("checks/rows.txt")
            if line[0].isdigit() and 41 <= int(line.split()[0]) <= 97
        ),
        2**57,
    )
    assert below == F(8622674315347804, 2**57) and above == F(2403302570162712, 2**57)
    assert R > F(90806255, 10**9)
    finite = [list(map(int, l.split())) for l in lines("checks/pairs.txt")]
    assert [r[0] for r in finite] == [
        q for q in range(101, 998) if all(q % p for p in range(2, isqrt(q) + 1))
    ]
    assert all(len(r) == 5 and min(r) > 0 for r in finite)
    high = dict(
        tuple(map(int, l.split())) for l in lines("reduction/pairs/high.txt")[3:]
    )
    for cutoff, idx in [(149, 1), (173, 3)]:
        cost = sum(z[idx] + z[idx + 1] for z in finite if z[0] <= cutoff)
        bound = F(cost + high[cutoff], S)
        print(
            "cut",
            cutoff,
            "low",
            cost,
            "high",
            high[cutoff],
            "total",
            bound,
            float(bound),
            flush=True,
        )
        assert bound == F(76895643845486 if idx == 1 else 71942201459625, S)
    spare = R - below - above - bound
    print(
        "available", R, "early", below, above, "spare", spare, float(spare), flush=True
    )

    big = F(161, 100)
    outer = max(
        big * F(160, 100) * F(159, 100) * F(157, 100) * F(20, 13) ** 2 / 2000000000,
        big**7 / (2 * 11 * 13 * 17 * 19 * 23 * 29 * 101),
    )
    cost = 0
    prev = S
    records = read_charges().splitlines()
    print("outside", outer, "records", len(records))
    for k, line in enumerate(records, 1):
        p, v = map(int, line.split())
        assert p >= 101 and prev >= v > 0
        if F(cost + v, S) >= spare:
            assert F(v, S) >= outer and k == 347742
            print(
                "count",
                k - 1,
                "penalty",
                cost,
                "next",
                v,
                "margin",
                spare - F(cost, S),
                float(spare - F(cost, S)),
            )
            print("PASS required for this placement", k)
            return
        prev = v
        cost += v
    raise ArithmeticError("insufficient charges")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
