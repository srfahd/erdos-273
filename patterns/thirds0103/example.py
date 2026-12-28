"""Lift one integral regional point to congruences, testing local private points only."""

from math import gcd
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[1]


def residue(m, *requirements):
    assert all(m % q == 0 for q, r in requirements)
    return next(x for x in range(m) if all(x % q == r for q, r in requirements))


def region(m, z):
    return (6, {0: 5, 1: 3, 3: 0, 5: 4}[z]) if m % 3 == 0 else (2, int(z == 0))


def assignment():
    # Coordinates are original. On odd integers q=(x+1)/2.
    data = json.loads((root / "quarters1103" / "point.json").read_text())[0]
    dest = {}
    for m, items in data:
        if type(m) == int:
            [(z, v)] = items
            assert v == 10**11
            dest[m] = z
    assert len(dest) == 544
    dest.update({108: 5, 162: 5, 486: 5, 96: 3, 192: 3, 256: 3})
    assert all(
        dest[m] == 0
        for m in (10, 22, 28, 30, 40, 60, 70, 100, 150, 180, 240, 250, 270, 420)
    )
    assert all(dest[m] == 1 for m in (42, 66, 126, 198, 210))
    special = {
        10: [(5, 0)],
        22: [(11, 0)],
        28: [(4, 3), (7, 0)],
        30: [(5, 1)],
        40: [(8, 1), (5, 2)],
        42: [(7, 4)],
        60: [(4, 1), (5, 3)],
        66: [(11, 1)],
        70: [(5, 4), (7, 1)],
        88: [(8, 2), (11, 3)],
        100: [(4, 1), (25, 4)],
        112: [(16, 7), (7, 6)],
        126: [(9, 0), (7, 5)],
        150: [(25, 9)],
        180: [(4, 3), (9, 2), (5, 2)],
        198: [(9, 6), (11, 2)],
        210: [(5, 4), (7, 2)],
        240: [(16, 3), (5, 3)],
        250: [(125, 14)],
        270: [(27, 26), (5, 2)],
        420: [(4, 3), (5, 4), (7, 3)],
    }
    result = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: 10, 72: 6}
    for m, z in sorted(dest.items()):
        extra = special.get(m, [])
        if m not in special and z < 2:
            if m % 11 == 0:
                extra = [(11, 9)]
            elif m % 7 == 0:
                extra = [(7, 6)]
            elif m % 5 == 0:
                extra = [(5, 0)]
            else:
                assert m in (1458, 39366) and z == 1
                extra = [(9, 3)]
        assert m not in result
        result[m] = residue(m, region(m, z), *extra)
        if m % 3 == 0:
            x = result[m]
            assert (3, 5, 4, 1, 2, 0)[3 * (x % 2) + x % 3] == z
        else:
            assert z == 3 * (1 - result[m] % 2)
    return result


def run():
    a = assignment()
    occupied = (10, 30, 40, 60, 100, 150, 180, 240, 250, 270)
    excess = sum(
        max(0, sum(x % m == a[m] for m in occupied) - 1)
        for x in range(16 * 27 * 125)
        if x % 6 in (3, 5)
    )
    assert excess == 50
    print("overlap units", excess)

    def private(m, x):
        return x % m == a[m] and all(x % k != u for k, u in a.items() if k != m)

    # Search within a fixed finite window. Every reported witness is checked individually.
    tests = {30: 270, 40: 240, 60: 180, 70: 420, 112: 336, 210: 420, 250: 750}
    for m in [
        10,
        22,
        28,
        30,
        40,
        42,
        60,
        66,
        70,
        112,
        100,
        126,
        150,
        180,
        198,
        210,
        240,
        250,
        270,
        420,
    ]:
        mod = tests.get(m, m)
        lifts = [y for y in range(a[m], mod, m) if mod % 3 or y % 6 != 1]
        hits = []
        for y in lifts:
            x = next((x for x in range(y, 5000000, mod) if private(m, x)), None)
            assert x is not None, (m, y)
            hits.append(x)
        print(m, a[m], len(hits), hits)
    # Simultaneous projections, with common higher digits of 7.
    for m in (70, 420):
        for f in range(4, 125, 5):
            if f % 25 == 9 or f == 14:
                continue
            base = residue(
                60 * 25 * 7 * 11, (6, 5), (4, 3), (125, f), (7, a[m] % 7), (11, 10)
            )
            for k, b in a.items():
                if k != m:
                    assert (base - b) % gcd(60 * 25 * 7 * 11, k) != 0, (m, f, k)
    print("simultaneous pairs at least 19/25")
    from fractions import Fraction as Q
    import sys

    sys.path.insert(0, str(root))
    from more420.projections import scores, other_scores, project

    name = "555T-1110Y"
    for source, only in ((scores, False), (other_scores, False), (other_scores, True)):
        value, cert = next((v, c) for tag, v, c in source() if tag == name)
        ratio, excluded = project(name, cert, value, only)[0, 0]
        # Check the weighted budgets directly. Both quarters have at least 19/25.
        W = sum(v for k, v in cert if k[0] == "p")
        cost = sum(
            Q(v * 10**6, (1000 - k[4]) * (1000 - k[5]))
            * sum(q % 2 ** (k[2] - 1) == k[3] for q in (0, 2))
            for k, v in cert
            if k[:2] == ["p", 0] and (not only or k[2] > 1 and k[3] % 2 == 0)
        )
        assert not excluded and ratio <= Q(19, 25)
        assert Q(420 * W * value, 10**15) <= Q(19, 50) * cost
        print("required ppm ceiling", -((-(10**6) * ratio) // 1))
    missing = next(x for x in range(100000) if all(x % k != v for k, v in a.items()))
    print("classes", len(a), "first gap", missing)
    print("PASS")


if __name__ == "__main__":
    run()
