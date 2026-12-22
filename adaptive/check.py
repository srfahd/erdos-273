"""Recompute the uniform certificate with adaptive weights, including the six-row policy."""

import os
from adaptive.replay import replay
import subprocess
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
from tempfile import TemporaryDirectory

from core import CORE, D, Q, EXTRA, classes
from .forest import verify
from triples.check import small

UNIT = 10**18
H = 10**6 * lcm(Q, *EXTRA)
PRIMES = (
    11,
    13,
    17,
    19,
    23,
    29,
    31,
    37,
    41,
    43,
    47,
    53,
    59,
    61,
    67,
    71,
    73,
    79,
    83,
    89,
    97,
)
LIMIT = 73


def grid_shell(j):
    return gcd(j // 2, 8) * gcd(j // 3, 3) * gcd(j, 35)


def tables(data):
    lines = iter(data.splitlines())
    v = F(35, 16)
    raw = small()
    tags = []
    credit = 0
    shells = {g for g in range(2, Q + 1, 2) if Q % g == 0}
    denom = {g: 0 for g in range(1, Q // 6 + 1) if (Q // 6) % g == 0}
    for j in range(Q):
        denom[grid_shell(j)] += 1
    total = {g: [0, 0] for g in shells}
    for q in PRIMES:
        if q > LIMIT:
            break
        p, a, b, sub, cost = map(int, next(lines).split())
        assert q == p and 100 <= a <= 100 * p and 100 <= b <= 100 * p
        t = F(a, 100 * p) * (1 + F(b, 100 * (p - 1)))
        fee = v * t - F(sub, UNIT)
        raw += fee
        v *= 1 + t
        assert fee >= F(cost, UNIT)
        c, ntags = map(int, next(lines).split())
        assert 0 <= c <= cost
        credit += c
        labels = set()
        for _ in range(ntags):
            d, i, n, *pairs = map(int, next(lines).split())
            assert d in (2, 6) and (d, i) not in labels
            labels.add((d, i))
            assert 2 * n == len(pairs) and i != 0
            rates = {}
            for g, w in zip(pairs[::2], pairs[1::2]):
                assert w >= 0 and g not in rates and (i > 0 or i == -g)
                rates[g] = -((-H * w) // (UNIT * denom[g]))
            tags.append((d, rates))
        weights = {}
        for line in lines:
            if line == "END":
                break
            g, full, part = map(int, line.split())
            assert g not in weights and 0 <= part <= full
            k = sum(gcd(j, Q) == g for j in range(Q))
            total[g][0] += full
            total[g][1] += part
            weights[g] = tuple(H * x // (UNIT * k) for x in total[g])
        assert set(weights) == shells
        print(p, a, b, f"{float(fee):.12f}", c, ntags, flush=True)
    assert next(lines, None) is None
    global TARGET
    TARGET = F(1 + ((raw - 1) * 10**6 // 1), 10**6)
    assert raw < 1 + TARGET
    single = {}
    keep = []
    for d, rates in tags:
        if len(rates) > 1:
            keep.append((d, rates))
        else:
            ((g, h),) = rates.items()
            single[d, g] = single.get((d, g), 0) + h
    tags = keep + [(d, {g: h}) for (d, g), h in single.items()]
    print(
        "raw", f"{float(raw):.15f}", "credit", credit, "labels", len(tags), flush=True
    )
    return raw, credit, tags, weights


def encode(credit, tags, weights):
    assert (TARGET * H).denominator == 1
    data = [
        f"{H} {int(TARGET * H)} {credit * H // UNIT}",
        " ".join(map(str, (len(EXTRA), *EXTRA))),
        str(len(weights)),
        *(f"{g} {a} {b}" for g, (a, b) in weights.items()),
        str(len(tags)),
    ]
    for d, rates in tags:
        pairs = " ".join(f"{g} {w}" for g, w in rates.items())
        data.append(f"{d} {len(rates)} {pairs}")
    return "\n".join(data) + "\n"


def finish(raw, leaves):
    assert D % H == 0
    from collections import Counter

    counts = Counter()
    extra = 100 * D
    for line in leaves:
        k, gap = verify(line)
        if gap < 0:
            raise ArithmeticError((line, F(-gap, 100 * D)))
        counts[k] += 1
        extra = min(extra, gap)
    print("forests", len(leaves), counts, "least surplus", F(extra, 100 * D))
    print("discount", TARGET, "raw minus threshold", f"{float(raw - TARGET):.15f}")
    print("PASS")


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    with TemporaryDirectory() as output:

        def compile_cpp(name):
            src = Path(__file__).with_name(name + ".cpp")
            exe = Path(output) / name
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
            return exe

        stage = compile_cpp("stages")
        stages = "".join(
            subprocess.check_output([stage, str(j)], text=True)
            for j, q in enumerate(PRIMES, 4)
            if q <= LIMIT
        )
        raw, credit, tags, weights = tables(stages)
        data = encode(credit, tags, weights)
        leaves = subprocess.check_output(
            [compile_cpp("search")], text=True, input=data
        ).splitlines()
        replay(compile_cpp, stages, data, leaves)
        finish(raw, leaves)


if __name__ == "__main__":
    main()
