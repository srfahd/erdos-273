"""Finite-degree obstruction for Erdős #273. Run from the repository root."""

import os
import subprocess
from bisect import bisect_right
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path
from tempfile import TemporaryDirectory

from core import D, Q, classes, excess
from triples.check import small

LIMIT = 650
TARGET = F(157901, 10**6)
UNIT = 10**17
PRICE = 10**14
LAMBDA = PRICE // 400000


def outer():
    """Any modulus above 50 million has raw charge at most 2e-6."""
    groups = [
        (F(5, 3), (11,)),
        (F(19, 10), (13,)),
        (F(7, 4), (17,)),
        (F(16, 9), (19,)),
        (F(21, 10), (23, 29, 31)),
        (F(12, 5), (37, 41)),
        (F(11, 4), (43, 47, 53)),
        (F(3), (59, 61, 67, 71, 73, 79)),
    ]
    ratios = sorted((c / p for c, ps in groups for p in ps), reverse=True)
    most = prod(ratios[:6]) / 2
    for counts in product(*(range(1 + min(len(ps), 5)) for _, ps in groups)):
        if sum(counts) > 5:
            continue
        num = prod(c**i for (c, _), i in zip(groups, counts))
        den = 2 * prod(prod(ps[:i]) for (_, ps), i in zip(groups, counts))
        most = max(most, num / max(50000001, den))
    if most >= F(1, 500000):
        raise ArithmeticError("outer charge")
    return most


def run():
    with TemporaryDirectory() as tmp:
        exe = Path(tmp) / "rank"
        subprocess.run(
            [
                os.environ.get("CXX", "c++"),
                "-std=c++17",
                "-O3",
                "-ftrapv",
                str(Path(__file__).with_name("rank.cpp")),
                "-o",
                str(exe),
            ],
            check=True,
        )
        lines = subprocess.check_output([exe], text=True).splitlines()
    weights = defaultdict(list)
    values = {}
    stages = {}
    for line in lines:
        kind, *fields = line.split()
        if kind == "extra":
            g, a, b = map(int, fields)
            weights[g].append(-(-a * PRICE // b))
        elif kind == "shell":
            g, n = map(int, fields)
            values[g] = F(n, UNIT)
        elif kind == "stage":
            q, n = map(int, fields)
            stages[q] = n
        else:
            raise ValueError(line)
    if set(values) != {b for b in range(2, Q + 1, 2) if Q % b == 0} or sum(
        values.values()
    ) != F(sum(stages.values()), UNIT):
        raise ArithmeticError("inconsistent table")
    if len(stages) != 106 or max(stages) != 601:
        raise ArithmeticError("stages")
    print(
        "extra",
        sum(map(len, weights.values())),
        "stages",
        len(stages),
        "shells",
        len(values),
        flush=True,
    )
    return weights, values


def penalty(weights):
    """Upper bound in units of 1/D on the additional probability outside U."""
    tables = []
    for g, ws in weights.items():
        n = Q // g
        ws = sorted(ws)[-LIMIT:]
        sums = [0]
        for x in ws:
            sums.append(sums[-1] + x)
        row = [0]
        for k in range(1, n + 1):
            # Sum the positive parts of w*k/n - LAMBDA over this group.
            z = bisect_right(ws, LAMBDA * n // k)
            num = (sums[-1] - sums[z]) * k - (len(ws) - z) * LAMBDA * n
            row.append(-((-D * num) // (n * PRICE)))
        if row[-1]:
            tables.append((n, classes(Q, g), row))
    fixed = -((-D * LIMIT * LAMBDA) // PRICE)

    def cost(U):
        total = fixed
        for n, parts, table in tables:
            low = n
            for part in parts:
                low = min(low, (U & part).bit_count())
                if not low:
                    break
            total += table[n - low]
        return total

    return cost


def main():
    print("outer", outer(), flush=True)
    weights, values = run()
    before = small() + sum(values.values())
    discount = excess(values, TARGET, penalty(weights))
    print(
        "before",
        before,
        "discount",
        discount,
        "upper",
        f"{float(before - discount):.15f}",
    )
    if discount < TARGET or before - discount >= 1:
        raise ArithmeticError("discount")
    print("PASS", LIMIT + 1)


if __name__ == "__main__":
    main()
