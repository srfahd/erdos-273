"""Binary quarters in placement P with 150 in region one."""

from copy import copy
from fractions import Fraction as Q
from functools import lru_cache

from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent), str(here.parent / "quarter66")]
from quarter66.check import verify, test, pairs, T, update, core, Check, rows, free
from high389 import prices


from loss0100.check import setup
from close150.manifest import names


def grid_for(cut):
    X = setup(cut).X
    grid = {(1, 0): X}
    # Each large region keeps full binary rows. Only the count matters.
    n = [81, 81]
    if cut[0] in "01":
        n[int(cut[0])] -= 3
        if cut[1] in "01":
            n[int(cut[1])] -= 1
    elif cut[0] in "35" and cut[2] in "01":
        n[int(cut[2])] -= 1
    V = set(free(10, 6))
    U = [
        x
        for x in range(16 * 243)
        if x % 144 in V and x % 3 < 2 and x % 2 == 0 and x % 243 // 3 < n[x % 3]
    ]
    assert len(U) == 8 * sum(n)
    for l in (2, 3):
        for u in range(1 << (l - 1)):
            part = rows.Domain([x for x in U if x // 2 % 2 ** (l - 1) == u], 4, 5)
            grid[l, u] = Check(part, X.groups)
    return grid, n


def pack(row):
    """Row from inner to outer, returned at binary ranks 1, 2 and >=3."""
    return (
        sum(row[2:]) / 2 if len(row) == 4 else Q(0),
        row[1] if len(row) >= 2 else Q(0),
        row[0],
    )


@lru_cache(None)
def losses(key, z, l, u, d, n, mode="P"):
    s, h, p, j = map(int, key)
    xs = [q for q in range(4) if q % (1 << (l - 1)) == u]
    # At most 81-n of the nine hits of 270 can have been deleted.
    hits = n - 72 if j == z else 0
    base = [
        (200 if mode == "C" else 208)
        + 200 * (z == 0)
        + 40 * (z == (1 if mode == "P" else 0))
        + 200 * (q == s)
        + 200 * (z == 0 and q % 2 == h)
        + 40 * (q % 2 == p)
        for q in xs
    ]
    offsets = [200] * hits + [0] * (n - hits)
    excess = sum(max(0, x + e - 1000) for x in base for e in offsets)
    rows = [
        sorted(Q(max(0, min(800, x + e) - d), 1000 - d) for x in base) for e in (0, 200)
    ]

    def blend(a):
        return [v + (w - v) * hits / a for v, w in zip(*rows)]

    mixed = {
        (k, bool(t)): v
        for t, line in enumerate((rows[0], blend(n - 27)))
        for k, v in enumerate(pack(line))
    }
    pure = {}
    for j, line in enumerate((rows[0], blend(n))):
        for i in range(3):
            part = line[: 2 ** (2 - i)]
            pure[i, bool(j)] = sum(part) / len(part)
    return mixed, pure, Q(excess, len(xs) * n * (1000 - d))


def replay(name, cert, K, E, grid, n, mode="P"):
    cut, key = name.split("-")
    dest = {
        126: [1],
        150: [1],
        210: [1],
        330: [1],
        378: [1],
        396: [1],
        270: [0, 1] if key[3] == "2" else [int(key[3])],
        88: [3],
    }
    assert mode in ("P", "C", "F0")
    if mode == "F0":
        dest = {126: [1], 150: [0], 210: [0], 88: [3]}
        if key[3] != "2":
            dest[270] = [3, 5] if key[3] == "3" else [int(key[3])]
    if mode == "C":
        dest.update({150: [0], 250: [3], 280: [0]})
    if cut.endswith("B"):
        dest[96] = [0, 1, int(cut[0])]
    if cut == "LSX":
        dest.update({108: [0, 1], 162: [3, 5]})
    if cut.endswith("S"):
        dest[486] = [3, 5]
    if cut.endswith("O"):
        dest[192] = [0, 1, int(cut[0])]

    def price(grid, label, z, l, u, a, b, c, order):
        X = grid[l, u]
        demand, listed, w, tail = test(z, 2, a, b, c, 5, 0, order, data=[X])
        if z > 1:
            return demand, listed, w, tail
        mixed, pure, excess = losses(key, z, l, u, a, n[z], mode)
        demand *= 1 + excess
        alpha = 1 - Q(200, 1000 - a)
        adjusted = [
            y if C or not alpha else y * (1 - mixed[min(2, A - 1), B == 1] / alpha)
            for y, (A, B, C, _, _) in zip(w, T)
        ]
        for m in X.V:
            j = min(2, (m & -m).bit_length() - 2)
            listed[m] -= int(listed[m] * pure[j, m % 9 != 0])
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

    return verify(
        cert,
        key[:3] + ("1JJ" if mode == "F0" else "1IJ"),
        K,
        E,
        grid,
        pricer=price,
        free256=not cut.endswith("D"),
        destinations=dest,
    )


def run(here, cuts, mode="P"):
    K, E = prices.table(update, core)
    values = []
    for cut in cuts:
        grid, n = grid_for(cut)
        for path in sorted(here.glob(cut + "-*.gz")):
            print(path.stem, end=" ", flush=True)
            values.append(
                replay(path.stem, json.load(gzip.open(path)), K, E, grid, n, mode)
            )
    print("minimum", min(values))
    print("PASS")


if __name__ == "__main__":
    run(here, names(here))
