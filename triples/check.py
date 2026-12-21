"""Recompute both certificates for the three-large-primes theorem."""

import os
import subprocess
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from pathlib import Path
from tempfile import TemporaryDirectory

from bounds import power, primes, stage
from core import D, Q, classes, excess
from triples.mod105 import tail

SCALE = 10**15
N = 10**9
H = 10**6
LIMIT = 66


def small():
    """Recompute the cost through 7 by the calculation in PROOF.md §4."""
    h = power(2, len(primes) - 2)
    total = F(1, h)
    for k in range(2, h.bit_length()):
        if primes[2**k + 1]:
            total += F(1, 2**k)
    prev = {2: F(1)}
    for q in (3, 5, 7):
        total += stage(q, F(1), prev, 10**10, {})
        prev[q] = F(1)
    if total >= F(1066208, 10**6):
        raise ArithmeticError("small prime estimate")
    return F(1066208, 10**6)


def truncation():
    bases = 2, 3, 5, 7
    levels = [range(power_limit(p) + 1) for p in bases]
    missing = F(35, 16)
    for a, b, c, d in product(*levels):
        n = 2**a * 3**b * 5**c * 7**d
        if n <= N:
            missing -= F(8 * a * (b + 1) * (c + 1) * (d + 1), 35 * n)
    mean = pairs = omitted = 0
    mgf = 1
    large_base = large_power = many_tags = 0
    for p in range(11, 504):
        if not primes[p]:
            continue
        large_base += 2 * missing * (1 + mean + pairs) / (p - 1)
        large_power += 2 * omitted * (F(35, 16) + mean) / (p - 1)
        many_tags += 2 * F(35, 16) * mgf * F(326, 3**25) / (p - 1)
        omitted += F(2, power(p, H) * (p - 1))
        pairs += F(2, (p - 1) ** 2) + mean * F(2, p - 1)
        mean += F(2, p - 1)
        mgf *= 1 + F(4, p - 3)
    return large_base, large_power, many_tags


def power_limit(p):
    t = 0
    while p ** (t + 1) <= N:
        t += 1
    return t


def factors(m):
    p = 2
    while p * p <= m:
        if m % p == 0:
            yield p
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        yield m


def penalty(limit):
    """Charge at most limit exceptional moduli, with a threshold of 1/25000."""
    weights = defaultdict(list)
    for m in range(4, 10**6 + 1, 2):
        if not primes[m + 1]:
            continue
        ps = list(factors(m))
        if len(ps) < 5 or ps[-3] <= 7:
            continue
        w = F(prod(2 if p <= 503 else 3 for p in ps if p > 7), m)
        if w > F(1, 25000):
            weights[gcd(m, Q)].append(w)
    tables = []
    for g, ws in sorted(weights.items()):
        length = Q // g
        row = []
        for k in range(length + 1):
            # Charge the excess above threshold, rounded up in units of 1/D.
            value = sum((max(0, w * k / length - F(1, 25000)) for w in ws), F(0))
            row.append(-((-D * value) // 1))
        tables.append((classes(Q, g), row))
    fixed = -((-D * limit) // 25000)

    def cost(U):
        result = fixed
        for parts, row in tables:
            length = Q // len(parts)
            low = length
            for part in parts:
                low = min(low, (U & part).bit_count())
                if not low:
                    break
            result += row[length - low]
        return result

    return cost


def verify(executable, mode, base):
    loaded = mode == "load"
    text = subprocess.check_output([executable, mode], text=True)
    values = {}
    for line in text.splitlines():
        b, n = map(int, line.split())
        if b in values or n < 0:
            raise ValueError("invalid row")
        values[b] = F(n, SCALE)
    if set(values) != {b for b in range(2, Q + 1, 2) if Q % b == 0}:
        raise ValueError("incomplete shells")
    rest = sum(tail(loaded))
    raw = base + sum(values.values()) + rest
    target = F(159, 1000) if loaded else F(154662, 10**6)
    charge = None if loaded else penalty(LIMIT)
    discount = excess(values, target, charge)
    print(mode, "shells", len(values), "sum", sum(values.values()), flush=True)
    print("tail", f"{float(rest):.15f}", "raw", f"{float(raw):.15f}")
    print("discount", discount, "upper", f"{float(raw - discount):.15f}")
    if raw >= 1 + target or discount < target or raw - discount >= 1:
        raise ArithmeticError(mode)
    print("PASS", mode, flush=True)


def main():
    errors = truncation()
    print("truncations", *(f"{float(v):.15f}" for v in errors), flush=True)
    base = small() + sum(errors)
    with TemporaryDirectory() as temp:
        executable = Path(temp) / "pairs"
        source = Path(__file__).with_name("pairs.cpp")
        subprocess.run(
            [
                os.environ.get("CXX", "c++"),
                "-std=c++17",
                "-O3",
                "-ftrapv",
                str(source),
                "-o",
                str(executable),
            ],
            check=True,
        )
        for mode in ("count", "load"):
            verify(executable, mode, base)


if __name__ == "__main__":
    main()
