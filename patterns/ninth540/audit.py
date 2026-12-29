"""Cross-check all possible physical addresses before replacing by the compressed cases."""

from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from ninth540.verify import mark
from odd1111T.verify import structure


def direct(q, r, col, h, X, T, W, t, V, y):
    # Return width lengths in independent 1/1000,1/49,1/11 and child units.
    a = (
        208
        + 40 * (q % 2)
        + 200 * (q % 4 == 1)
        + 40 * (q == col)
        + 200 * (y == X)
        + 200 * (q % 2 == h and y == T)
    )
    b = 7 * (1 + (q % 2 == 0) + (q == 0) + (y % 3 == 0) + (q == r) + (y == W)) + (
        q % 2 == 0
    )
    c = 2 + (y % 3 == t) + (q % 2 == 1 and y % 3 == V)
    k = 5 * (1 + (q % 4 == 1)) + (q % 2)
    return (a, b, c, k)


def fulltest():
    for r, col, h in product(range(0, 8, 2), (3, 7), range(2)):
        cells = []
        arrs = []
        mats = []
        for rel in range(2):
            c, rows, m = structure(1, 0, h, rel, True, 1, r, True, col, 0, True)
            cells.append(
                {
                    (a * 1000, b * 49, c0 * 11, k * 5): i
                    for i, ((a, b, c0), k) in enumerate(c)
                }
            )
            arrs.append({tuple(a): i for i, a in enumerate(rows)})
            mats.append(set(m))
        reference = [set(), set()]
        n = [0, 0]
        for X, T, W, t, V in product(range(9), range(9), range(9), range(3), range(3)):
            rel = int(T != X)
            n[rel] += 1
            rows = []
            for y in range(9):
                line = tuple(
                    sorted(
                        cells[rel][direct(q, r, col, h, X, T, W, t, V, y)]
                        for q in range(8)
                    )
                )
                rows.append(arrs[rel][line])
            reference[rel].add(tuple(sorted(rows)))
        assert reference == mats
        assert n == [729, 5832]
        assert tuple(map(len, mats)) == (53, 190)
        print(r, col, h, *n, *map(len, mats))


def bands():
    jobs = 0
    for col, h, X, T, l in product((3, 7), range(2), range(9), range(9), range(1, 4)):
        for arm in range(1 << (l - 1)):
            qs = range(arm, 8, 2 ** (l - 1))
            caps = 346
            grid = [
                [
                    208
                    + 40 * (q == col)
                    + 40 * (q % 2)
                    + 200 * (q % 4 == 1)
                    + 200 * (y == X)
                    + 200 * (q % 2 == h and y == T)
                    for q in qs
                ]
                for y in range(9)
            ]
            b = mark(2, col, h, int(X != T), 1)
            B, E = b.loss(1, l, arm, caps, 81)
            assert not E
            for a in range(l, 5):
                w = 2 ** (4 - a)
                vals = sorted(
                    sum(sorted(max(0, min(i, 800) - caps) for i in r)[w // 2 : w])
                    for r in grid
                )
                d = (1000 - caps) * (w - w // 2)
                assert B[0][a - 1] == Q(vals[0], d)
                assert B[1][a - 1] == Q(sum(vals[3:]), d * 6)
            jobs += 1
    assert jobs == 2268
    print("bands", jobs)


if __name__ == "__main__":
    fulltest()
    bands()
    print("PASS")
