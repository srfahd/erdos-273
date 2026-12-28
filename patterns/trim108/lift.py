"""Audit prices on the representative and enumerate every cut in the 50 exceptions."""

from collections import Counter
from functools import cache
from itertools import permutations, product
from math import gcd, isqrt, lcm

L = 864
# The first seven small classes and the two reserved ones have been removed.
pure = tuple(
    sorted(
        n
        for a in range(1, 20)
        for b in range(13)
        if (n := 2**a * 3**b) <= 10**6
        and n not in (2, 4, 6, 12, 16, 18, 36, 72, 96, 108)
        and all((n + 1) % p for p in range(2, isqrt(n + 1) + 1))
    )
)
assert len(pure) == 31
divisors = tuple(sorted({gcd(m, L) for m in pure}))
assert all(d % 27 == 0 or d % 32 == 0 for d in divisors)


def widths(z, z96, z108):
    assert z in (3, 5) and z96 in (3, 5) and z108 in (3, 5)
    w = (6, 6, 6) + ((2, 2, 2) if z == 3 else (6, 6, 6))
    if z == z96:
        w = tuple(n - 1 for n in w)
    return w[1:] if z == z108 else w


def cap(w, d):
    assert d in divisors
    return min(L // d, max(w) if d % 27 == 0 else len(w))


def check_grid(grid, z96, z108):
    """Call after constructing Check objects on the representative over 864."""
    for (level, arm), obj in grid.items():
        assert set(obj.V) == set(pure)
        assert obj.mod == L
        for z in (0, 1, 3, 5) if level == 1 else (0, 1):
            V = [x for x in obj.U if 3 * (x % 2) + x % 3 == z]
            assert all((x // 2) % (1 << (level - 1)) == arm for x in V)
            w = widths(z, z96, z108) if z >= 3 else (32 // 2**level,) * 9
            assert tuple(sorted(Counter(x % 27 for x in V).values(), reverse=True)) == w
            for m, prices in obj.V.items():
                d = gcd(L, m)
                n = cap(w, d)
                assert max(Counter(x % d for x in V).values()) == n
                assert prices[z] == -((-(10**16) * n) // lcm(m, L))


@cache
def audit(points, z):
    """One old region lifted to 864. Check all 48 x 54 pairs of even residues."""
    for r, s in product(range(0, 96, 2), range(0, 108, 2)):
        rows = {}
        for x in points:
            if x % 96 != r and x % 108 != s:
                rows.setdefault(x % 27, []).append(x)
        rows = sorted(rows.values(), key=len, reverse=True)
        for z96, z108 in product((3, 5), repeat=2):
            if z != z96 and any(x % 96 == r for x in points):
                continue
            if z != z108 and any(x % 108 == s for x in points):
                continue
            w = widths(z, z96, z108)
            assert len(rows) >= len(w)
            assert all(len(row) >= n for row, n in zip(rows, w))
            V = tuple(x for row, n in zip(rows, w) for x in row[:n])
            physical(V, w)


@cache
def physical(V, w):
    assert len(set(V)) == sum(w)
    for d in divisors:
        assert max(Counter(x % d for x in V).values()) <= cap(w, d)


def run():
    count = 0
    cases = Counter()
    for a, b in product(range(36), range(72)):
        if a in (6, 30) or a % 6 in (3, 5):
            continue
        if b not in (6, 30) and not (a % 12 == 10 and b % 24 == 22 and (a - b) % 9):
            continue
        head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: a, 72: b}
        U = [x for x in range(L) if all(x % m != t for m, t in head.items())]
        assert [x for x in U if x % 2] == [x for x in range(L) if x % 6 in (3, 5)]
        V = [tuple(x for x in U if x % 2 == 0 and x % 3 == j) for j in range(3)]
        for idx, jdx in permutations(range(3), 2):
            regions = {3: V[idx], 5: V[jdx]}
            if not all(
                len(
                    rowcounts := sorted(
                        Counter(x % 27 for x in region).values(), reverse=True
                    )
                )
                >= 6
                and all(
                    v >= t
                    for v, t in zip(
                        rowcounts, (6, 6, 6) + ((2, 2, 2) if z == 3 else (6, 6, 6))
                    )
                )
                for z, region in regions.items()
            ):
                continue
            for z, region in regions.items():
                audit(region, z)
            cases[idx, jdx] += 1
            count += 1
            break
        else:
            raise AssertionError((a, b))
    assert count == 50
    print("Pairs", count, "even cuts", count * 48 * 54)
    print("Old ternary digits for regions 3 and 5", sorted(cases.items()))
    print("Remaining pure labels", len(pure), "divisors", divisors)
    print("PASS")


if __name__ == "__main__":
    run()
