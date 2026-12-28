"""Audit the uniform row bounds and all 54 possible row deletions at 162."""

from collections import Counter
from itertools import permutations, product
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("Enable assertions")


def pure_labels():
    # The seven initial labels, the four placement restrictions and 162 are gone.
    first = {4, 6, 12, 16, 18, 36, 72, 96, 108, 162, 192, 256}
    v = 2
    while v <= 10**6:
        m = v
        while m <= 10**6:
            if (
                m > 2
                and m not in first
                and all((m + 1) % p for p in range(2, isqrt(m + 1) + 1))
            ):
                yield m
            m *= 3
        v *= 2


labels = tuple(sorted(pure_labels()))
assert len(labels) == 28


def fits(a, b):
    """Regions in original coordinates, with their two roles chosen before tests."""
    head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: a, 72: b}
    U = [x for x in range(144) if all(x % m != t for m, t in head.items())]
    assert [x for x in U if x % 2] == [x for x in range(144) if x % 6 in (3, 5)]
    rows = [Counter(x % 9 for x in U if x % 2 == 0 and x % 3 == j) for j in range(3)]
    for j, k in permutations(range(3), 2):
        if all(len(rows[t]) >= 2 and max(rows[t].values()) >= 3 for t in (j, k)):
            if sorted(rows[k].values(), reverse=True)[:2] == [3, 3]:
                return j, k
    raise AssertionError((a, b, rows))


def widths(side, z, l, u, cut=1):
    """Decreasing widths in columns modulo 256, one entry per live row modulo 81."""
    assert side in (0, 1) and z in (0, 1, 3, 5)
    assert 1 <= l <= 4 and 0 <= u < 2 ** (l - 1)
    assert l < 4 or u % 4 == 2 * (1 - side)
    if z < 2:
        return (256 // 2**l,) * (27 - (z == cut))
    assert l == 1
    # A row modulo 9 splits into three modulo 27. In the 108 region
    # removing a largest row gives a lower bound regardless of the actual row.
    rows = [48] * 3 + ([16] * 3 if z == 3 else [48] * 3)
    if z == (5, 3)[side]:
        rows.pop(0)
    # First restrict binary columns for 96, 192, 256.
    zones = {96: (3, 5)[side], 192: (5, 3)[side], 256: None}
    loss = sum(256 // gcd(m, 256) for m, w in zones.items() if w in (None, z))
    after = tuple(w - loss for w in rows)
    assert min(after) > 0
    return tuple(w for w in after for _ in range(3))


def cap(W, m):
    """Uniform multiplicity bound for any placement of m on these rows."""
    size = 256 // gcd(m, 256)
    n = 81 // gcd(m, 81)
    return sum(min(size, w) for w in W[:n])


def audit():
    # Only the 50 exceptions are new. Include every pair in the larger transfer.
    all_pairs = Counter()
    exceptions = Counter()
    profiles = Counter()
    for a, b in product(range(36), range(72)):
        if a in (6, 30) or any(t % 6 in (3, 5) for t in (a, b)):
            continue
        roles = fits(a, b)
        all_pairs[roles] += 1
        if b in (6, 30) or (a % 12 == 10 and b % 24 == 22 and (a - b) % 9):
            exceptions[roles] += 1
            head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: a, 72: b}
            U = [
                x for x in range(0, 144, 2) if all(x % m != r for m, r in head.items())
            ]
            key = tuple(
                tuple(
                    sorted(
                        Counter(x % 9 for x in U if x % 3 == t).values(), reverse=True
                    )
                )
                for t in roles
            )
            if (a, b) == (10, 6):
                assert key == ((3, 1), (3, 3))
            profiles[key] += 1
    assert all_pairs == {(0, 1): 1044, (1, 0): 12}
    assert exceptions == {(0, 1): 44, (1, 0): 6}
    print("original ternary digits for regions 3,5", sorted(all_pairs.items()))
    print("including exceptions", sorted(exceptions.items()))

    assert profiles == {((3, 1), (3, 3, 3)): 38, ((3, 1), (3, 3)): 12}
    print("exceptional row widths", sorted(profiles.items()))

    # All sites, one row cut in region 0 or 1, every pure label.
    # Since each of these sites is a Cartesian product, its gcd maximum
    # is exactly the product of the one-dimensional maxima.
    cases = 0
    for side in (0, 1):
        for z in (0, 1):
            for l in range(1, 5):
                q = 2 * (1 - side)
                for u in (range(2 ** (l - 1)) if l < 4 else (q, q + 4)):
                    columns = [
                        x for x in range(0, 256, 2) if x // 2 % 2 ** (l - 1) == u
                    ]
                    for cut in (0, 1):
                        W = widths(side, z, l, u, cut)
                        for r in range(4 * cut, 162, 6):
                            rows = [y for y in range(z, 81, 3) if y != r % 81]
                            assert W == (len(columns),) * len(rows)
                            for m in labels:
                                x = max(
                                    Counter(n % gcd(m, 256) for n in columns).values()
                                )
                                y = max(Counter(n % gcd(m, 81) for n in rows).values())
                                assert x * y == cap(W, m)
                                cases += 1
        for z in (3, 5):
            W = widths(side, z, 1, 0)
            for m in labels:
                # The same bound on the 6912-grid, times the lifting factor.
                small = sum(
                    min(256 // gcd(m, 256), w) for w in W[::3][: 27 // gcd(m, 27)]
                )
                assert cap(W, m) * gcd(m, 81) * 27 == small * gcd(m, 27) * 81
    assert cases == 2 * 18 * 54 * 28
    print("full-region pure maxima", cases)
    print("PASS")


if __name__ == "__main__":
    audit()
