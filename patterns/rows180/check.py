"""Replay the eight certificates for 0101000, 555T F, on the Note 25 grid."""

from copy import copy
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent), str(here.parent / "quarter66")]
from quarter66.check import domains, verify, test, pairs, T, update, core
from high389 import prices


def cases():
    leaves = set()
    for region, half in product(range(2), repeat=2):
        for offset in range(2 - region):
            root = f"{region}{half}{offset}"
            if root in ("011", "110"):
                leaves.update((root + "-N126", root + "-S1"))
            else:
                leaves.add(root)
    assert sorted(p.stem for p in here.glob("*.gz")) == sorted(leaves)
    return sorted(leaves)


def pack(row):
    """Row from inner to outer, returned at binary ranks 1, 2 and >=3."""
    return (
        sum(row[2:]) / 2 if len(row) == 4 else Q(0),
        row[1] if len(row) >= 2 else Q(0),
        row[0],
    )


def discount(p, cap, length):
    alpha = 1 - Q(1000, p * (1000 - cap))
    return min(alpha, max(Q(0), (1000 * length - cap) / (1000 - cap)))


@lru_cache(None)
def factors(name, z, l, u, a, b):
    f, side, offset = map(int, name[:3])
    strong = name.endswith("-S1") and z == 1
    quarters = [q for q in range(4) if q % (1 << (l - 1)) == u]
    # The extra row of 270 is numbered 0, within the first third.
    def length5(q, i):
        return Q(
            208
            + 240 * (z == 0)
            + 240 * (z == 1 and q % 2 == 1)
            + 40 * (z == 0 and q % 2 == 1)
            + 200 * (q == 1)
            + 200 * (z == f and q % 2 == side and i % 3 == offset)
            + 200 * (z == 0 and i == 0),
            1000,
        )

    rows = range(9)
    excess = sum(
        max(Q(0), length5(q, i) - 1) for i in rows for q in quarters
    ) * Q(1000, (1000 - a) * 9 * len(quarters))
    h = {(q, i): discount(5, a, length5(q, i)) for q in quarters for i in rows}
    line = [pack(sorted(h[q, i] for q in quarters)) for i in rows]
    mixed = {}
    for j in range(3):
        col = sorted(r[j] for r in line)
        assert col[0] == col[2]
        mixed[j, False] = col[0]
        mixed[j, True] = sum(col[3:]) / 6

    pure = {}
    high = {}
    alpha = 1 - Q(200, 1000 - a)
    beta = 1 - Q(1000, 7 * (1000 - b))
    for address in range(3 if strong else 1):
        def seven(q, i):
            if not strong:
                return Q(0)
            return discount(7, b, Q(1 + (q % 2 == 0) + (i % 3 == address), 7))

        def update_max(table, idx, value):
            assert 0 <= value <= 1
            table[idx] = max(table.get(idx, Q(0)), value)

        # A pure cylinder meets a fixed fraction of a compatible binary row.
        for j in range(3):
            n = 1 << (3 - max(l, j + 1))
            pay = []
            for i in rows:
                vals = [(1 - h[q, i]) * (1 - seven(q, i)) for q in quarters]
                pay.append(sum(sorted(vals, reverse=True)[:n]) / n)
            update_max(pure, (j, False), max(pay))
            update_max(pure, (j, True), sum(pay) / 9)

        # At fixed low indicators, sort the PRODUCT on the physical grid.
        for c, d in product((0, 1), repeat=2):
            def factor(q, i):
                x = 1 if c or alpha == 0 else 1 - h[q, i] / alpha
                y = 1 if d or beta == 0 else 1 - seven(q, i) / beta
                return Q(x * y)

            by_row = [
                pack(sorted((factor(q, i) for q in quarters), reverse=True))
                for i in rows
            ]
            for j in range(3):
                col = sorted((r[j] for r in by_row), reverse=True)
                assert col[0] == col[2]
                update_max(high, (j, False, c, d), col[0])
                update_max(high, (j, True, c, d), sum(col[3:]) / 6)
    return excess, mixed, pure, high


def replay(name, cert, K, E, grid):
    f, side, offset = map(int, name[:3])

    def allowed(m, z, residue):
        if m == 180:
            return residue == 2 * side
        if m != 126 or "-" not in name:
            return True
        return (z == 1) == name.endswith("-S1")

    def price(grid, key, z, l, u, a, b, c, order):
        X = grid[l, u]
        demand, listed, w, tail = test(z, 2, a, b, c, 5, 0, order, data=[X])
        if z > 1:
            return demand, listed, w, tail
        excess, mixed, pure, high = factors(name, z, l, u, a, b)
        adjusted = [
            y * high[min(2, A - 1), B == 1, C, D]
            for y, (A, B, C, D, _) in zip(w, T)
        ]
        for m in X.V:
            j = min(2, (m & -m).bit_length() - 2)
            listed[m] -= int(listed[m] * (1 - pure[j, m % 9 != 0]))
        for g in tail:
            if g % 5:
                tail[g] *= 1 - mixed[2, False]

        raw = pairs[X, 5]
        width = 1 + max(t[1] for t in raw.labels.values())
        perm = sorted(order, key=lambda m: m % 5 == 0)
        for band, h in mixed.items():
            if not h:
                continue
            part = copy(raw)
            part.events = {}
            part.f = [
                [
                    v if (min(2, k // width), k % width == 1) == band else 0
                    for k, v in enumerate(xs)
                ]
                for xs in raw.f
            ]
            for m, val in part.prices(z, {5: a, 7: b, 11: c}, 0, perm).items():
                if m % 5:
                    listed[m] -= int(max(0, val - 1) * h)
        assert min(listed.values()) >= 0
        return demand * (1 + excess), listed, adjusted, tail

    # 40, 60 and 100 use half 1, 66 region 0, 88 quarter 0.
    key = "11100" + str(f)
    return verify(cert, key, K, E, grid, pricer=price, allowed_address=allowed)


if __name__ == "__main__":
    K, E = prices.table(update, core)
    grid = domains("555T")
    values = []
    for name in cases():
        print(name, end=" ", flush=True)
        values.append(replay(name, json.load(gzip.open(here / (name + ".gz"))), K, E, grid))
    print("minimum", min(values))
    print("PASS")
