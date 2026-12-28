"""Audit the exceptional rows, pure maxima, and whole-region occupations."""

from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from routes389.audit import T, zone

live = (0, 1, 3, 5)


def widths(points, z, N):
    c = Counter(x % N for x in points if zone(x) == z)
    return sorted(c.values(), reverse=True)


def profile(w, N):
    # A full row has 8 columns. Column and row indices start at zero.
    bands = [(4, 8), (2, 4), (1, 2), (0, 1)]
    ranks = [(v // 3, v) for v in (243, 81, 27, 9, 3, 1) if v <= N]
    for a, (lo, hi) in enumerate(bands, 1):
        for b, (u, v) in enumerate(ranks):
            count = sum(max(0, min(hi, n) - lo) for n in w[u:v])
            yield a, b, Fraction(count, (hi - lo) * (v - u))


def signature(points, divisors):
    # All possible gcds with M of an even modulus, including all pure labels.
    return [
        max(Counter(x % d for x in points if zone(x) == z).values())
        for d, z in product(divisors, live)
    ]


def audit(N):
    M = 16 * N
    original = {x for x in range(M) if x % 144 in T}
    divisors = [d for d in range(2, M + 1, 2) if M % d == 0]
    assert len(divisors) == (20 if N == 81 else 24)
    rows = 0
    for target in (0, 1):
        sample = {x for x in original if x % (2 * N) != 4 * target}
        pure = signature(sample, divisors)
        for z in live:
            w = widths(sample, z, N)
            if z in (0, 1):
                assert w == [8] * (N // 3 - (z == target))
                for a, b, value in profile(w, N):
                    assert value == (
                        0
                        if b == 0
                        else (
                            Fraction(2 * N // 9 - 1, 2 * N // 9)
                            if b == 1 and z == target
                            else 1
                        )
                    )
            else:
                assert w == [3] * (N // 9) + [1 if z == 3 else 3] * (N // 9)
                assert w == widths(original, z, N)
        for r in range(2 * N):
            if zone(r) != target:
                continue
            rows += 1
            delta = (4 * target - r) * 16 * pow(16, -1, N)
            perm = [(x + delta * (zone(x) == target)) % M for x in range(M)]
            assert len(set(perm)) == M
            assert all(
                y % 16 == x % 16 and zone(y) == zone(x) for x, y in enumerate(perm)
            )
            for d in divisors:
                assert all(y % d == perm[x % d] % d for x, y in enumerate(perm))
            given = {x for x in original if x % (2 * N) != r}
            assert {perm[x] for x in given} == sample
            assert signature(given, divisors) == pure
    assert rows == 2 * N // 3
    print(
        "modulus",
        2 * N,
        "rows",
        rows,
        "partitions",
        rows * len(divisors),
        "maxima",
        rows * len(divisors) * len(live),
    )


if __name__ == "__main__":
    audit(81)
    audit(243)
    print("PASS")
