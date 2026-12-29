"""Verify partial residue assignments and compute exact pure unions by CRT."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import gcd, lcm, isqrt
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
N = 256 * 243
words = ("0100100", "0101100")
frame = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: 10, 72: 6}
removed = {96: 42, 192: 90, 256: 58, 108: 22, 162: 58, 486: 94}
regions = {0: 5, 1: 3, 3: 0, 5: 4}


def intersect(p, q):
    m, a = p
    n, b = q
    g = gcd(m, n)
    if (b - a) % g:
        return None
    h = n // g
    return m * h, a + m * (((b - a) // g * pow(m // g, -1, h)) % h)


def test(word):
    labels, _ = json.loads((here.parent / "barrier66/real" / (word + ".json")).read_text())
    zones = {m: rows[0][0] for m, rows in labels if type(m) == int}
    assert len(zones) == 544
    data = json.loads((here / (word + ".json")).read_text())
    A = {m: r for m, r, *_ in data}
    assert len(A) == len(data) == 557
    assert set(A) == set(frame) | set(removed) | set(zones)
    assert all(A[m] == r for m, r in (frame | removed).items())
    assert all(A[m] % gcd(m, 6) == regions[z] % gcd(m, 6) for m, z in zones.items())
    assert all(A[m] % 4 == 1 for m in (40, 60, 100))
    assert A[28] % 4 == 3
    assert A[210] % 5 == A[70] % 5
    assert len({A[m] % 7 for m in (28, 42, 70, 126, 210)}) == 5
    assert len({A[m] % 22 for m in (22, 66, 88)}) == 3
    marks = 0
    for m, r, *points in data:
        assert 0 <= r < m and all((m + 1) % i for i in range(2, isqrt(m + 1) + 1))
        assert points
        for x in points:
            assert [d for d in A if x % d == A[d]] == [m]
        if m in zones and m % 3 and zones[m] == 0:
            assert {x % 6 for x in points} == {3, 5}
        marks += len(points)
    hole = next(x for x in range(N) if all(x % d != b for d, b in A.items()))
    print(word, "classes", len(A), "private marks", marks, "uncovered", hole)
    lifts = {x % 2100 for x in range(A[100], 210000, 100)
             if all(d == 100 or x % d != b for d, b in A.items())}
    print("private lifts of 100 modulo 2100", len(lifts))
    assert len(lifts) >= 4

    pure = {m for m in zones if gcd(m, 385) == 1}
    assert len(pure) == 27
    assert {m for m in pure if zones[m] < 2} == {1458, 39366}
    assert all(zones[m] == 1 for m in (1458, 39366))
    assert intersect((1458, A[1458]), (39366, A[39366])) is None
    for z in (3, 5):
        grid = [x for x in range(regions[z], N, 6)
                if all(x % m != a for m, a in (frame | removed).items())]
        widths = sorted(Counter(x % 243 for x in grid).values(), reverse=True)
        assert widths == ([35] * 27 + [3] * 27 if z == 3 else [47] * 41)
        columns = {}
        for x in grid:
            columns.setdefault(x % 243, set()).add(x % 256)
        if z == 3:
            common = {122, 186, 250}
            extra = {x for x in range(256) if x % 8 == 6}
            for y, row in columns.items():
                assert y % 9 in (3, 6)
                assert row == (common if y % 9 == 6 else common | extra)
        else:
            assert all(row == next(iter(columns.values())) for row in columns.values())
            assert all(x % 4 == 2 for x in grid)

        def volume(p):
            m, r = p
            k = gcd(m, N)
            return Q(k * sum((x - r) % k == 0 for x in grid), m)

        parts = [(m, A[m]) for m in sorted(pure) if zones[m] == z or m == 65536]
        assert zones[65536] == 3
        gross = Q()
        for m, a in parts:
            maximum = sum(min(w, 256 // gcd(256, m))
                          for w in widths[:243 // gcd(243, m)])
            maximum *= Q(N, lcm(N, m))
            assert volume((m, a)) == maximum
            gross += maximum
        overlaps = {}
        for p, q in combinations(parts, 2):
            both = intersect(p, q)
            if both is None:
                continue
            assert all(intersect(both, k) is None for k in parts if k not in (p, q))
            overlaps[p[0], q[0]] = volume(both)
        loss = sum(overlaps.values(), Q())
        expected = Q(1, 768) if z == 5 else (Q(8, 9) if word == "0100100" else Q(56, 243))
        assert 0 < loss == expected < 3
        print("region", z, "gross", gross, "loss", loss, "union", gross - loss)
        for (m, n), v in sorted(overlaps.items()):
            print(m, n, v)


if __name__ == "__main__":
    for w in words:
        test(w)
    print("PASS")
