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

M = 16 * 81
live = (0, 1, 3, 5)
original = {x for x in range(M) if x % 144 in T}
divisors = [d for d in range(2, M + 1, 2) if M % d == 0]
assert len(divisors) == 20


def widths(points, z):
    c = Counter(x % 81 for x in points if zone(x) == z)
    return sorted(c.values(), reverse=True)


def profile(w):
    # A full row has 8 columns. Column and row indices start at zero.
    bands = [(4, 8), (2, 4), (1, 2), (0, 1)]
    ranks = [(27, 81), (9, 27), (3, 9), (1, 3), (0, 1)]
    for a, (lo, hi) in enumerate(bands, 1):
        for b, (u, v) in enumerate(ranks):
            count = sum(max(0, min(hi, n) - lo) for n in w[u:v])
            yield a, b, Fraction(count, (hi - lo) * (v - u))


def signature(points):
    # All possible gcds with M of an even modulus, including all pure labels.
    return [
        max(Counter(x % d for x in points if zone(x) == z).values())
        for d, z in product(divisors, live)
    ]


def main():
    rows = 0
    for target in (0, 1):
        sample = {x for x in original if x % 162 != 4 * target}
        pure = signature(sample)
        for z in live:
            w = widths(sample, z)
            if z in (0, 1):
                assert w == [8] * (27 - (z == target))
                for a, b, value in profile(w):
                    assert value == (
                        0
                        if b == 0
                        else Fraction(17, 18) if b == 1 and z == target else 1
                    )
            else:
                assert w == [3] * 9 + [1 if z == 3 else 3] * 9
                assert w == widths(original, z)
        for r in range(162):
            if zone(r) != target:
                continue
            rows += 1
            delta = (4 * target - r) * 16 * pow(16, -1, 81)
            perm = [(x + delta * (zone(x) == target)) % M for x in range(M)]
            assert len(set(perm)) == M
            assert all(
                y % 16 == x % 16 and zone(y) == zone(x) for x, y in enumerate(perm)
            )
            for d in divisors:
                assert all(y % d == perm[x % d] % d for x, y in enumerate(perm))
            given = {x for x in original if x % 162 != r}
            assert {perm[x] for x in given} == sample
            assert signature(given) == pure
    assert rows == 54
    print(
        "rows",
        rows,
        "partitions",
        rows * len(divisors),
        "maxima",
        rows * len(divisors) * len(live),
    )
    print("PASS")


if __name__ == "__main__":
    main()
