"""Joint rows of 126 and 270 after the other location restrictions."""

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
from quarter66.check import domains, verify, test, pairs, T, update, core, Check, rows, free
from high389 import prices


@lru_cache(None)
def grid_for(cut):
    grid = domains(cut)
    if cut not in ("330", "550"):
        return grid
    # Delete one complete ternary row in region 0, with arbitrary address.
    G = set(free(10, 6))
    U = [x for x in range(16 * 243) if x % 144 in G and x % 486]
    for l in (2, 3):
        for u in range(1 << (l - 1)):
            V = rows.Domain([x for x in U if (x // 2) % (1 << (l - 1)) == u], 4, 5)
            grid[l, u] = Check(V, grid[1, 0].groups)
    return grid


def cases():
    names = {
        f"{cut}-{suffix}"
        for cut in (
            "330", "333D", "333T", "335T", "35X", "53X", "550",
            "553D", "553T", "555D", "555O"
        )
        for suffix in ("000JJ", "001JJ", "110JJ", "1111J", "1113J", "111EJ")
        if (cut, suffix) != ("333T", "111EJ")
    }
    assert names == {p.stem for p in here.glob("*.gz")}
    return sorted(names)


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
def factors(name, z, l, u, a, b, short, row378=False):
    side, half, fifth = map(int, name[:3])
    strong = z == 1
    quarters = [q for q in range(4) if q % (1 << (l - 1)) == u]
    # For 80 rows there are at least 8 hits. Their order does not matter.
    n, hits, inner = (80, 8, 27) if short else (9, 1, 3)

    def length5(q, i):
        return Q(
            208
            + 240 * (z == 0)
            + 200 * (z == 1 and q % 2 == half)
            + 40 * (q % 2 == fifth)
            + 200 * (q == side)
            + 200 * (z == 0 and i < hits),
            1000,
        )

    rows = range(n)
    assert max(length5(q, i) for q in quarters for i in rows) <= 1
    h = {(q, i): discount(5, a, length5(q, i)) for q in quarters for i in rows}
    line = [pack(sorted(h[q, i] for q in quarters)) for i in rows]
    mixed = {}
    for j in range(3):
        col = sorted(r[j] for r in line)
        assert col[0] == col[inner - 1]
        mixed[j, False] = col[0]
        mixed[j, True] = sum(col[inner:]) / (n - inner)

    pure = {}
    high = {}
    alpha = 1 - Q(200, 1000 - a)
    beta = 1 - Q(1000, 7 * (1000 - b))
    for address in range(3 if strong else 1):
        def seven(q, i):
            if not strong:
                return Q(0)
            # With 180 free we may put the single row of 378 at 0.
            count = 1 + (q % 2 == 0) + (i % 3 == address) + (row378 and i == 0)
            return discount(7, b, Q(count, 7))

        def update_max(table, idx, value):
            assert 0 <= value <= 1
            table[idx] = max(table.get(idx, Q(0)), value)

        # A pure cylinder meets a fixed fraction of a compatible binary row.
        for j in range(3):
            amount = 1 << (3 - max(l, j + 1))
            pay = []
            for i in rows:
                vals = [(1 - h[q, i]) * (1 - seven(q, i)) for q in quarters]
                pay.append(sum(sorted(vals, reverse=True)[:amount]) / amount)
            update_max(pure, (j, False), max(pay))
            update_max(pure, (j, True), sum(pay) / n)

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
                assert col[0] == col[inner - 1]
                update_max(high, (j, False, c, d), col[0])
                update_max(high, (j, True, c, d), sum(col[inner:]) / (n - inner))
    return mixed, pure, high


def replay(name, cert, K, E, grid, *, row378=None, small88=False):
    cut, name = name.split("-")

    def allowed(m, z, residue):
        if m == 88 and not small88 and name[3] == "E":
            return residue == 0
        if m == 378 and row378 is not None:
            return (z == 1) == row378
        if m == 126:
            return z == 1
        if m == 192 and cut.endswith("O"):
            return z != 8 - int(cut[0])
        return True

    def price(grid, key, z, l, u, a, b, c, order):
        X = grid[l, u]
        demand, listed, w, tail = test(z, 2, a, b, c, 5, 0, order, data=[X])
        if z > 1:
            return demand, listed, w, tail
        short = z == 0 and cut in ("330", "550")
        mixed, pure, high = factors(name[:3], z, l, u, a, b, short, bool(row378))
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
        return demand, listed, adjusted, tail

    key = name[:3] + ("1IJ" if small88 else "0" + name[3:])
    return verify(
        cert, key, K, E, grid, pricer=price, allowed_address=allowed,
        free256=cut[-1] not in "DT", small88=small88
    )


if __name__ == "__main__":
    K, E = prices.table(update, core)
    values = []
    for name in cases():
        grid = grid_for(name.split("-")[0])
        print(name, end=" ", flush=True)
        values.append(replay(name, json.load(gzip.open(here / (name + ".gz"))), K, E, grid))
    print("minimum", min(values))
    print("PASS")
