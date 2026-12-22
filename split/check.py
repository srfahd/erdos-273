"""Split prime coordinates into their first digit and the rest. Check 53-smooth moduli."""

import os
import subprocess
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm
from pathlib import Path
from tempfile import TemporaryDirectory

from triples.check import small

from core import EXTRA, D, Q, classes, excess


def discount(U):
    free = ((1 << Q) - 1) ^ U
    A = (
        96,
        108,
        180,
        192,
        100,
        150,
        162,
        210,
        196,
        240,
        336,
        486,
        640,
        756,
        540,
        768,
        256,
        378,
        250,
        448,
        750,
        400,
    )
    opts = {}
    for m in A:
        assert m in EXTRA
        a = [free & c for c in classes(Q, gcd(m, Q))]
        top = max(x.bit_count() for x in a)
        opts[m] = sorted(((top - x.bit_count()) * (D // lcm(Q, m)), x) for x in a)
    edges = []
    for i, j in combinations(opts, 2):
        if Q % gcd(i, j):
            continue
        p = D // lcm(Q, i, j)
        w = D
        for a, x in opts[i]:
            if a >= w:
                break
            for b, y in opts[j]:
                if a + b >= w:
                    break
                w = min(w, a + b + (x & y).bit_count() * p)
        if w:
            edges.append((w, i, j, p))
    par = {m: m for m in A}
    adj = {m: [] for m in A}

    def root(m):
        while m != par[m]:
            m = par[m]
        return m

    for w, i, j, p in sorted(edges, reverse=True):
        if root(i) != root(j):
            par[root(i)] = root(j)
            adj[i].append((j, p))
            adj[j].append((i, p))

    def solve(i, prev):
        r = list(opts[i])
        for j, p in adj[i]:
            if j == prev:
                continue
            u = solve(j, i)
            for k, (a, x) in enumerate(r):
                w = D
                for b, y in u:
                    if b >= w:
                        break
                    w = min(w, b + (x & y).bit_count() * p)
                r[k] = (a + w, x)
        return sorted(r)

    return sum(solve(i, 0)[0][0] for i in A if adj[i] and par[i] == i)


def certificate(binary, search):
    records = iter(subprocess.check_output([binary], text=True).splitlines())
    v = F(35, 16)
    raw = small()
    unit = 10**18
    for q in (11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53):
        p, a, b, sub, cost = map(int, next(records).split())
        if q != p or not (100 <= a <= p * 100 and 100 <= b <= p * 100):
            raise ArithmeticError("prime or multiplier")
        t = F(a, 100 * p) * (1 + F(b, 100 * (p - 1)))
        fee = v * t - F(sub, unit)
        v *= 1 + t
        raw += fee
        weights = {}
        for row in records:
            if row == "END":
                break
            k, m = map(int, row.split())
            weights[k] = F(m, unit)
        if fee < F(cost, unit):
            raise ArithmeticError("lower bound exceeded upper")
        print(p, a, b, f"{float(fee):.12f}", f"{float(raw):.12f}", flush=True)
    threshold = F(163521, 10**6)
    d = search(weights, threshold, leaf_bonus=discount)
    print("discount", d, "upper", f"{float(raw - d):.15f}")
    if raw >= F(1163520849, 10**9) or d < threshold:
        raise ArithmeticError("bound too large")
    print("PASS")


def run(search=excess):
    with TemporaryDirectory() as output:
        cpp = Path(__file__).with_name("smooth.cpp")
        binary = Path(output) / "smooth"
        subprocess.run(
            [
                os.environ.get("CXX", "c++"),
                "-O3",
                "-std=c++17",
                "-ftrapv",
                str(cpp),
                "-o",
                str(binary),
            ],
            check=True,
        )
        certificate(binary, search)


if __name__ == "__main__":
    run()
