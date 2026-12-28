"""Alternative exact check of 1010 and 1110, after the C placement table."""

import gzip
import json
import sys
from copy import copy
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import lcm, prod
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from close150.check import (
    T,
    core,
    grid_for,
    losses,
    pairs,
    prices,
    test,
    update,
    verify,
)
from strong250.manifest import names


@cache
def diagrams(z, l, u, half, loc):
    # Every relative row for 378, 198, 396 is allowed. Only 126 has been
    # normalized. Equal diagrams up to permutation of complete rows coincide.
    qs = [q for q in range(8) if q % (1 << (l - 1)) == u]
    out = set()
    for x, y, d, h in (
        product(range(9), range(3), range(3), range(2)) if z == 1 else [(0, 0, 0, 0)]
    ):

        def active(q, t):
            A = 200 + 40 * (q % 2) + 200 * (q % 4 == 1)
            B = int(q % 2 == 0) + int(q == loc and loc < 4)
            C = 1
            if z == 0:
                A += 240 + 200 * (q % 2 == half) + 200 * (t == 0)
            else:
                B += 1 + (t % 3 == 0) + (t == x)
                C += 1 + (t % 3 == y) + (q % 2 == h and t % 3 == d)
            return Q(A, 1000), Q(B, 7), Q(C, 11)

        out.add(tuple(sorted(tuple(active(q, t) for q in qs) for t in range(9))))
    return out


@cache
def surviving(z, l, u, half, loc, caps, n):
    """Discount ratios relative to the ordinary high coefficients."""
    assert z in (0, 1) and 77 <= n <= 81
    diagrams0 = diagrams(z, l, u, half, loc)
    factors = {}
    ratios = list(product((0, 1), repeat=3))
    for lengths in {p for rows in diagrams0 for row in rows for p in row}:
        vals, reduced = [], []
        for p, c, s in zip((5, 7, 11), caps, lengths):
            gamma = Q(1000, 1000 - c)
            alpha = 1 - gamma / p
            discount = min(alpha, max(Q(), gamma * (s - Q(c, 1000))))
            vals.append(1 - discount)
            reduced.append(1 - discount / alpha if alpha else Q(1))
        factors[lengths] = {
            bits: prod(Q(1) if b else r for b, r in zip(bits, reduced))
            for bits in ratios
        }
        factors[lengths][None] = prod(vals)
    # Clear all denominators before the finite sorts.
    maximum = {}
    for bits in [None] + ratios:
        scale = lcm(*(v[bits].denominator for v in factors.values()))
        N = {k: int(v[bits] * scale) for k, v in factors.items()}
        for rows in diagrams0:
            work = [sorted((N[x] for x in row), reverse=True) for row in rows]
            for a in range(1 if bits is None else l, 5):
                right = min(1 << (4 - a), len(work[0]))
                left = 0 if bits is None else right // 2
                line = sorted(sum(row[left:right]) for row in work)
                # Nine copies per row, discarding the smallest 81-n entries.
                start = 0 if bits is None else 3
                area = scale * (right - left)
                for flag, num, den in (
                    (False, line[-1], 1),
                    (
                        True,
                        9 * sum(line[: 9 - start]) - (81 - n) * line[0],
                        n - 9 * start,
                    ),
                ):
                    k = bits, a, flag
                    value = Q(num, den * area)
                    assert 0 <= value <= 1
                    maximum[k] = max(maximum.get(k, Q()), value)
    return maximum


def replay(cut, key, cert, grid, n, K, E):
    assert key[:4] in ("1010", "1110") and len(key) == 6
    loc, extra = map(int, key[4:])
    assert loc in (0, 1, 3, 7, 8, 9)
    assert extra == 0 or (extra in (1, 3) and key.startswith("1110"))
    dest = {
        88: [3],
        126: [1],
        150: [0],
        210: [1],
        250: [3],
        270: [0],
        280: [0],
        330: [1],
        378: [1],
        396: [1],
    }
    if cut.endswith("B"):
        dest[96] = [0, 1, int(cut[0])]
    if cut.endswith("O"):
        dest[192] = [0, 1, int(cut[0])]
    if cut.endswith("S"):
        dest[486] = [3, 5]
    if cut == "LSX":
        dest.update({108: [0, 1], 162: [3, 5]})

    def addresses(m, z, b):
        if m != 112 or loc == 9:
            return True
        if loc == 8:
            return b % 2 == 1
        if loc == 7:
            return b % 4 != 0
        return b == 2 * loc

    def prices_for(grid, label, z, l, u, a, b, c, order):
        X = grid[l, u]
        demand, listed, w, tail = test(z, 2, a, b, c, 5, 0, order, data=[X])
        if z > 1:
            h = Q(max(0, 8 - a), 1000 - a)
            alpha = Q(800 - a, 1000 - a)
            w = [
                v if C or not h else v * (1 - h / alpha)
                for v, (_, _, C, _, _) in zip(w, T)
            ]
            H = {(i, t): h for i in range(3) for t in (False, True)}
            for m in X.V:
                listed[m] -= int(listed[m] * h)
        else:
            H, _, excess = losses(key[:4], z, l, u, a, n[z], "C")
            demand *= 1 + excess
            if extra and z == 0 and extra % (1 << (l - 1)) == u:
                demand += Q(
                    (120 if extra == 1 else 80) * (n[z] - 72), 24 * 81 * (1000 - a)
                )
            A = surviving(z, l, u, int(key[1]) if z == 0 else 0, loc, (a, b, c), n[z])
            w = [v * A[t[2:], t[0], t[1] == 1] if v else 0 for v, t in zip(w, T)]
            for m in X.V:
                j = min(4, (m & -m).bit_length() - 1)
                listed[m] -= int(listed[m] * (1 - A[None, j, m % 9 != 0]))
        for g in tail:
            if g % 5:
                tail[g] *= 1 - H[2, False]
        raw = pairs[X, 5]
        width = 1 + max(t[1] for t in raw.labels.values())
        perm = sorted(order, key=lambda m: m % 5 == 0)
        for val in set(H.values()) - {Q()}:
            part = copy(raw)
            part.events = {}
            part.f = [
                [
                    v if H[min(2, k // width), k % width == 1] == val else 0
                    for k, v in enumerate(xs)
                ]
                for xs in raw.f
            ]
            for m, cost in part.prices(z, {5: a, 7: b, 11: c}, 0, perm).items():
                if m % 5:
                    listed[m] -= int(max(0, cost - 1) * val)
        assert min(listed.values()) >= 0
        return demand, listed, w, tail

    return verify(
        cert,
        key[:3] + "1IJ",
        K,
        E,
        grid,
        pricer=prices_for,
        allowed_address=addresses,
        free256=not cut.endswith("D"),
        destinations=dest,
    )


if __name__ == "__main__":
    K, E = prices.table(update, core)
    names(here)
    paths = sorted(here.glob("*.gz"))
    shapes, values = {}, []
    for path in paths:
        cut, key = path.stem.split("-")
        if cut not in shapes:
            shapes[cut] = grid_for(cut)
        print(path.stem, end=" ", flush=True)
        values.append(replay(cut, key, json.load(gzip.open(path)), *shapes[cut], K, E))
    print("minimum", min(values))
    print("PASS")
