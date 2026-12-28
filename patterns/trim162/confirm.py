"""Recompute a fixed-address comparison after reserving 162 before compression."""

from pathlib import Path
from collections import Counter
from itertools import product
from functools import cache
import gzip, json, sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
sys.path.insert(0, str(here.parent / "rederive339"))
from directions import required
from argparse import ArgumentParser
from high389.confirm import revised
from rebuild import tables, forms, mass, high_total, group, base
from kernel import (
    Q,
    S,
    P,
    pure,
    mixed,
    cells,
    prod,
    gcd,
    lcm,
    experiment,
    tail,
    A,
    J,
    up,
)

rest = sorted(set(pure) - {96, 192, 256})
assert len(rest) == 29 and len(mixed) == 517 and len(tail) == 16


@cache
def location(z, l, u):
    return {
        x
        for x in range(48)
        if 3 * (x % 2) + x % 3 == z and (x // 2) % 2 ** (l - 1) == u
    }


def groups(a, q):
    if a == 2:
        return {0: {0, 2, 4, 6}, 1: {1, 3, 5, 7}}
    g = {h: {h, h + 4} for h in range(4)}
    if a == 4:
        g[q] = {q}
        g[q + 4] = {q + 4}
    return g


@cache
def geometry(case, z, l, u):
    """Guaranteed sorted row widths, without choosing particular residues."""
    side = int(case not in (0, 4, 6))
    assert z in (0, 1, 3, 5) and 1 <= l <= 4 and 0 <= u < 2 ** (l - 1)
    assert l == 1 or z < 2
    assert l < 4 or u % 4 == 2 * (1 - side)
    cut162 = (1, 1, 1, 1, 0, 0, 3, 3)[case]
    cut486 = (None, 1, 0, None, None, None, None, None)[case]
    j = 4 if cut486 is None else 5
    M = 256 * 3**j
    if z < 2:
        n = 3 ** (j - 1)
        widths = [256 // 2**l] * n
    else:
        expected = [
            {3: [39] * 3 + [7] * 3, 5: [43] * 5},
            {3: [43] * 2 + [11] * 3, 5: [39] * 6},
        ][side]
        if case == 7:
            expected[5] = [39] * 9
        widths = sorted(expected[z] * 3 ** (j - 3), reverse=True)
    if z == cut162:
        # A complete row modulo 81. Dropping the widest surviving
        # rows gives a lower bound even if the actual row is narrower.
        del widths[: 3 ** (j - 4)]
    if z == cut486:
        widths.pop(0)
    pure_fees = {}
    for m in rest:
        if m == 162 or (m == 486 and cut486 is not None):
            continue
        n = sum(min(w, 256 // gcd(m, 256)) for w in widths[: 3**j // gcd(m, 3**j)])
        pure_fees[m] = up(Q(n, lcm(m, M)))
    return (tuple(widths), j), pure_fees


@cache
def histogram(shape, I, B):
    widths, j = shape
    assert I >= 8 and B >= j

    # Rank a covers integer coordinates [2^(I-a-1),2^(I-a)).
    def span(p, t, k):
        return (p ** (t - k - 1) if k < t else 0, p ** (t - k))

    hist = {}
    for a, b in product(range(1, I + 1), range(B + 1)):
        lo, hi = span(2, I, a)
        start, end = span(3, B, b)
        factor = 3 ** (B - j)
        n = sum(
            max(0, min(hi, w * 2 ** (I - 8)) - lo)
            * max(0, min(end, (r + 1) * factor) - max(start, r * factor))
            for r, w in enumerate(widths)
        )
        if n:
            hist[a, b] = (n, (hi - lo) * (end - start))
    assert sum(x for x, y in hist.values()) == sum(widths) * 2 ** (I - 8) * 3 ** (B - j)
    return hist


@cache
def high_profile(shape):
    hist = histogram(shape, 8, shape[1])
    F = Counter()
    for (a, b), (n, d) in hist.items():
        key = min(a, 4), min(b, 2)
        F[key] = max(F[key], Q(n, d))
    return F


@cache
def refined_profile(shape):
    # Use direct areas of corners of the decreasing row diagram. Averages
    # over any one rank are largest on the innermost terminal strip of the
    # other rank. Thus no enumeration over all pairs of fine ranks is needed.
    W, j = shape
    coefficient = Counter()
    area = {}
    for a, b in product(range(1, 5), range(3)):
        x = 2 ** (8 - a)
        y = 3 ** (j - b)
        xs = x // 2 if a < 4 else 0
        ys = y // 3 if b < 2 else 0
        area[a, b] = (x - xs) * (y - ys)

        def fraction(tx, ty):
            h = 1 if tx and a == 4 else x
            k = 1 if ty and b == 2 else y
            return Q(sum(max(0, min(s, h) - xs) for s in W[ys:k]), (h - xs) * (k - ys))

        mean = fraction(False, False)
        by_x = fraction(True, False)
        by_y = fraction(False, True)
        top = fraction(True, True)
        assert top == high_profile(shape)[a, b]
        assert 0 <= mean <= min(by_x, by_y) <= max(by_x, by_y) <= top <= 1
        # Expand mean*X00 + by_x*(X10-X00) + by_y*(X01-X00)
        # + top*(X11-X10-X01+X00). Coincident corners cancel.
        x0 = min(3, a)
        y0 = min(1, b)
        w = area[a, b]
        coefficient[a, b] += w * top
        coefficient[a, y0] += w * (by_x - top)
        coefficient[x0, b] += w * (by_y - top)
        coefficient[x0, y0] += w * (mean - by_x - by_y + top)
    assert sum(coefficient.values()) == sum(W)
    return {i: v / area[i] for i, v in coefficient.items()}


@cache
def activities(shape):
    return [
        (n, {m: t[2:] for m, t in mixed.items() if t[0] <= a and t[1] <= b})
        for (a, b), (n, d) in histogram(shape, A, J).items()
    ]


def check(case, cert, B):
    side = int(case not in (0, 4, 6))
    held = required(side)
    assert len(held) == 11 and all(
        t == gcd(m, 48) and 0 <= r < t for m, (t, r) in held.items()
    )
    cut = 2 if case in (1, 2) else 1
    X, D = Counter(), Counter()
    slopes = {}
    tests, demand, weight = 0, Q(), 0
    q = 2 * (1 - side)
    rates = Counter()
    all_prices = {
        m: Counter() for m in (set(mixed) | set(rest)) - set((162, 486)[:cut])
    }
    assert set(held) <= set(all_prices)
    for k, v in cert:
        assert type(v) == int and (k[0] == "eq" or v > 0)
        tag, z = k[:2]
        assert type(z) == int and z in (0, 1, 2, 3, 5)
        if tag == "eq":
            _, z, j = k
            assert type(j) == int and 24 <= j < 96 and z < 2
            key = group(z, cells[j])
            assert key not in slopes
            slopes[key] = -v * mass(cells[j])
        elif tag == "H":
            _, z, j = k
            assert type(j) == int and 0 <= j < len(forms)
            for i, sign in forms[j]:
                X[group(z, i)] += sign * v
        elif tag == "D":
            _, z, h, j, i = k
            assert all(type(u) == int for u in k[1:])
            assert z < 2 and 24 <= j < i < 96
            lo, hi = cells[j], cells[i]
            assert lo[0] == hi[0] and h in groups(hi[0], q)
            assert all(a <= b for a, b in zip(lo, hi))
            D[group(z, hi), h] += v * mass(hi)
            D[group(z, lo), h] -= v * mass(hi)
        else:
            assert tag == "p"
            _, z, l, u, a, b, c, order = k
            assert all(type(x) == int for x in k[1:-1])
            caps = a, b, c
            assert all(0 <= p * x <= 1000 * (p - 1) for p, x in zip(P, caps))
            assert all(type(m) == int for m in order) and sorted(order) == sorted(mixed)
            shape, fees = geometry(case, z, l, u)
            digits = set(range(u, 8, 2 ** (l - 1)))
            grid = location(z, l, u)
            prices = experiment(caps, 5, 0)(order, activities(shape))
            # For each listed modulus compute the combined price for the
            # same reduced residue in every test where it is compatible.
            for m, price in (fees | prices).items():
                for residue in {x % gcd(48, m) for x in grid}:
                    all_prices[m][residue] += v * price
            tests += 1
            weight += v
            demand += v * Q(sum(shape[0]), 256 * 3 ** shape[1])
            gamma = [Q(1000, 1000 - x) for x in caps]
            for j, g in tail:
                rate = v * prod(y for p, y in zip(P, gamma) if not g % p)
                for r in {x % (16 * 3**j) for x in grid}:
                    rates[j, g, r] += rate
            for i in cells:
                r = prod(
                    y if bit else (p - y) / (p - 1)
                    for p, y, bit in zip(P, gamma, i[2:])
                )
                F = (refined_profile if z >= 3 else high_profile)(shape)
                a = v * mass(i) * r * F[i[:2]]
                if l == 1:
                    X[group(z, i)] += a
                elif a:
                    assert i[0] >= l
                    X[group(z, base(i, a=1))] += a
                    for depth in range(2, i[0] + 1):
                        cell = group(z, base(i, a=depth))
                        for h, group_digits in groups(depth, q).items():
                            if digits & group_digits:
                                D[cell, h] += a
    for z, i in {cell for cell, h in D} | set(slopes):
        slope = max(D[(z, i), h] for h in groups(i[0], q))
        if (z, i) in slopes:
            slope = max(slope, slopes[z, i])
        X[z, i] += slope
        X[z, base(i, a=i[0] - 1)] -= slope
    high = sum(high_total(X, *B))
    max_tail = sum(
        t * max(rates[j, g, r] for r in range(16 * 3**j)) for (j, g), t in tail.items()
    )

    def price(m, f):
        if m == 486 and case == 3:
            assert gcd(m, 48) == 6
            return max(f[3], f[5])
        if m in held:
            return f[held[m][1]]
        return max(f[r] for r in range(gcd(m, 48)))

    pure_total = Q(sum(price(m, f) for m, f in all_prices.items() if m in rest), S)
    mix_total = Q(sum(price(m, f) for m, f in all_prices.items() if m in mixed), S)
    assert len(all_prices) == 546 - cut
    print(
        "case",
        case,
        "side",
        side,
        "tests",
        tests,
        "records",
        len(cert),
        "weight",
        weight,
    )
    for name, v in [
        ("demand", demand),
        ("pure", pure_total),
        ("mixed", mix_total),
        ("high", high),
        ("tail", max_tail),
    ]:
        print(name, v * 10**15 // weight)
    gap = demand - pure_total - mix_total - high - max_tail
    print("margin", gap * 10**15 // weight)
    assert isinstance(gap, Q) and gap > 0


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("note", type=Path)
    parser.add_argument("update", type=Path)
    parser.add_argument("--case", type=int, choices=range(8))
    args = parser.parse_args()
    tables(args.note)
    B = revised(args.note, args.update)
    for case in (range(8) if args.case is None else [args.case]):
        source = here / f"fr{case}.gz"
        check(case, json.load(gzip.open(source)), B)
    print("PASS")
