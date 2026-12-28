"""Check ordered row deletion and the pure-label bounds for 0130103."""

from collections import Counter
from itertools import product
from math import gcd, lcm
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from routes389.audit import T, zone

N = 243
patterns = set()
labels = (108, 162, 486)


def rows(z):
    return [r for r in range(N) if r % 3 == z % 3]


def locations(z, m):
    d = gcd(m, N)
    return [None] + [r for r in range(d) if r % 3 == z % 3]


def erased(r, triple):
    return any(s is not None and r % gcd(m, N) == s for m, s in zip(labels, triple))


def audit_large(z):
    # For 162 and 486 in one fibre these positions need not be isomorphic.
    # Check the upper bound against the actual row maxima for every pair.
    tested = nested = 0
    for s, t in product(locations(z, 162), locations(z, 486)):
        remaining = [r for r in rows(z) if not erased(r, (None, s, t))]
        k = 81 - 3 * (s is not None) - (t is not None)
        duplicate = s is not None and t is not None and t % 81 == s
        assert len(remaining) == k + duplicate
        nested += int(duplicate)
        pattern = (8,) * k
        patterns.add(pattern)
        for j in range(6):
            d = 3**j
            number = max(Counter(r % d for r in remaining[:k]).values())
            assert number == min(k, N // d)
        tested += 1
    assert (tested, nested) == (2296, 81)
    return tested, nested


def audit_small(z):
    # Each omitted row for 108 is pessimistic even if its binary digit misses.
    widths = Counter(x % N for x in range(16 * N) if x % 144 in T and zone(x) == z)
    w = sorted(widths.values(), reverse=True)
    assert w == [3] * 27 + [1 if z == 3 else 3] * 27
    tested = 0
    for triple in product(*(locations(z, m) for m in labels)):
        paid = sum(N // gcd(m, N) for m, r in zip(labels, triple) if r is not None)
        target = w[paid:]
        actual = sorted(
            [u for r, u in widths.items() if not erased(r, triple)], reverse=True
        )
        assert len(actual) >= len(target)
        assert all(u >= v for u, v in zip(actual, target))
        patterns.add(tuple(target))
        tested += 1
    assert tested == 22960
    return tested


def fees(w, M, m):
    k, N = M
    n = sum(min(u, k // gcd(m, k)) for u in w[: N // gcd(m, N)])
    return n, lcm(k * N, m)


def audit_fees():
    # The pure bound on 16 columns must equal the bound after the lift to
    # 256 columns. Test all gcds against the larger grid. Any further factor
    # in the modulus scales both denominators by the same amount.
    count = 0
    for w in patterns:
        for i, j in product(range(1, 9), range(6)):
            m = 2**i * 3**j
            a, b = fees(w, (16, N), m)
            c, d = fees([16 * v for v in w], (256, N), m)
            assert a * d == c * b
            if len(w) % 3 == 0:
                assert all(x == y == z for x, y, z in zip(w[::3], w[1::3], w[2::3]))
                e, f = fees(w[::3], (16, N // 3), m)
                assert a * f == e * b
            count += 1
    return count


if __name__ == "__main__":
    for z in (0, 1):
        print("large", z, "positions and nested", *audit_large(z))
    for z in (3, 5):
        print("small", z, "positions", audit_small(z))
    print("patterns", len(patterns), "bounds", audit_fees())
    print("PASS")
