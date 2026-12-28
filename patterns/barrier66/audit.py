"""Alternative all-real audit by direct evaluation at rectangle corners."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd, lcm, prod
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from barrier66.confirm import read
from barrier0100.confirm import (
    D,
    activities,
    area,
    cells,
    high_profile,
    mass,
    mixed,
    refined_profile,
    regions,
    revised,
    scale,
    tables,
    tail,
)

expected = {"0100000", "0100100", "0100103", "0101000", "0101100"}
epsilon = Q(1, 10**10)
# Measure lengths in units of one atom on the corresponding prime axis.
S, V, W = 5**7, 7**6, 11**5
unit = S // 5 - S // 25
limit = S - S // 5
assert tuple(map(max, list(zip(*mixed.values()))[2:])) == (7, 6, 5)
assert mixed[28][:2] == (2, 0)


@cache
def cuts(r):
    """Use only the positive depths actually present in this pair state."""
    xs = {0, V} | {V // 7**a for a, _ in r}
    ys = {0, W} | {W // 11**b for _, b in r}
    result = []
    for u, v in product(sorted(xs), sorted(ys)):
        # V and W stand for moving upper endpoints, always at least as
        # large as every positive-depth length on the respective axis.
        cost = sum(min(u, V // 7**a) * min(v, W // 11**b) for a, b in r)
        result.append((u, v, cost))
    return result


@cache
def corners(state, box):
    i, j, r = state
    x0, x1, y0, y1 = box

    def value(cut, x, y):
        u, v, cost = cut
        if u == V:
            u -= x
        if v == W:
            v -= y
        return (i - x) * v + (j - y) * u + cost

    x, y = (x0 + x1) // 2, (y0 + y1) // 2
    best = max(cuts(r), key=lambda cut: value(cut, x, y))
    return tuple(value(best, b, c) for b, c in product(box[:2], box[2:]))


def verify(box, depth, terms, other):
    # The same cut is used at the four corners for each pair state.
    # This gives one bilinear lower bound throughout the closed box.
    low = [0] * 4
    for state, n in terms.items():
        for k, v in enumerate(corners(state, box)):
            low[k] += n * v
    points = product(box[:2], box[2:])
    if all(v + other(x, y) > 0 for v, (x, y) in zip(low, points, strict=True)):
        return 1, depth
    a, b, c, d = box
    if depth % 2 == 0:
        t = (a + b) // 2
        assert a < t < b, box
        parts = (a, t, c, d), (t, b, c, d)
    else:
        t = (c + d) // 2
        assert c < t < d, box
        parts = (a, b, c, t), (a, b, t, d)
    left, right = (verify(part, depth + 1, terms, other) for part in parts)
    return left[0] + right[0], max(left[1], right[1])


def prepare(shape, belongs):
    # Rebuild each rank directly from the eligible labels at this point.
    # The binary threshold of 28 detects the inner half even if 28 is
    # actually assigned elsewhere. Its ternary threshold is zero.
    for n, eligible in activities(shape):
        active = [triple for m, triple in eligible.items() if belongs(m)]
        f = sum(S // 5**k for k, i, j in active if not i and not j)
        targets = active.count((1, 1, 0))
        ranks = []
        for h in range(8):
            group = [
                (i, j)
                for k, i, j in active
                if k <= h and (i or j) and not (h == 1 and (k, i, j) == (1, 1, 0))
            ]
            x = sum(V // 7**i for i, j in group if j == 0)
            y = sum(W // 11**j for i, j in group if i == 0)
            r = tuple(sorted((i, j) for i, j in group if i and j))
            ranks.append((x, y, r))
        yield n, 28 in eligible, f, targets, ranks


def solve(z, loc, X, extra_at_zero=Q()):
    shape, pure = D[z]
    widths, level = shape
    assert level == 5

    def belongs(m):
        specific = m % 3 == 0 if type(m) == int else m[0]
        return (z if specific else 3 * (z // 3)) in loc[m]

    price = Counter()
    for m in pure:
        if belongs(m):
            n = sum(min(w, 256 // gcd(m, 256)) for w in widths[: 243 // gcd(m, 243)])
            price[m % 4 == 2] += Q(n, lcm(m, 256 * 243))
    profile = (high_profile if z < 2 else refined_profile)(shape)
    high = [(i, Q(X[z][i], scale) * mass(i) * profile[i[:2]]) for i in cells]
    rest = [(g, cost) for (j, g), cost in tail.items() if belongs((j, g))]
    # Quarter zero contains the 40 class. The aligned binary conditions
    # of 60 and 100 each select the even quarters.
    lengths = [0] * 4
    if z < 2:
        for m in (10, 30, 40, 60, 100, 150, 250):
            if belongs(m):
                a, _, k, i, j = mixed[m]
                assert 1 <= a <= 3 and k and not (i or j)
                for q in range(0, 4, 2 ** (a - 1)):
                    lengths[q] += S // 5**k
    lengths = sorted(min(limit, v) for v in lengths)
    assert lengths[0] == lengths[1]
    events = list(prepare(shape, belongs))
    # Include every hinge in the discount, so after clearing denominators
    # only affine interpolation in the cap at 5 is needed.
    points = {0, limit, *lengths}
    for _, _, f, t, _ in events:
        points.update(f + k * unit for k in range(t + 1) if f + k * unit <= limit)
    boxes = deepest = 0
    for a in sorted(points):
        L = S - a
        H = [Q(max(m - a, 0), L) for m in lengths]
        outer, inner = (H[2] + H[3]) / 2, H[0]
        assert 0 <= inner <= outer <= 1 - Q(S // 5, L)
        terms = Counter()
        single = 0
        for n, inside, f, t, ranks in events:
            single += n * max(0, f - a)
            h = inner if inside else outer
            factor = 2 * (L * (1 - h) - S // 5)
            assert factor.denominator == 1
            terms[ranks[0]] += n * int(factor)
            # Linear interpolation using triangular weights on all
            # integer target counts. At most two weights are positive.
            left = max(0, t * unit - max(0, a - f))
            i, j, r = ranks[1]
            weights = [max(0, unit - abs(left - k * unit)) for k in range(t + 1)]
            assert sum(weights) == unit
            for k, u in enumerate(weights):
                if u:
                    terms[i + k * (V // 7), j, r] += 2 * n * u
            for k in range(2, 8):
                terms[ranks[k]] += 2 * n * (S // 5**k - S // 5 ** (k + 1))
        assert min(terms.values()) >= 0

        @cache
        def other(b, c):
            # Direct values of the remaining terms, in the same units.
            v, w = V - b, W - c
            gamma = Q(S, L), Q(V, v), Q(W, w)
            total = Q(single, area * L) - Q(sum(widths), 256 * 243) - epsilon
            if z == 0:
                total -= extra_at_zero * gamma[0]
            total += price[True] * (1 - sum(H) / 4) + price[False] * (1 - inner)
            for g, cost in rest:
                mult = prod(y for p, y in zip((5, 7, 11), gamma) if g % p == 0)
                total += cost * mult * (1 - inner if g % 5 else 1)
            for i, base in high:
                r = prod(
                    y if yes else (p - y) / (p - 1)
                    for p, y, yes in zip((7, 11), gamma[1:], i[3:])
                )
                h = outer if i[0] == 1 else inner
                r *= gamma[0] if i[2] else (5 - gamma[0] - 5 * h) / 4
                total += base * r
            return total * (2 * area * L * v * w)

        rect = (0, V - V // 7, 0, W - W // 11)
        count, depth = verify(rect, 0, terms, other)
        boxes += count
        deepest = max(deepest, depth)
    corners.cache_clear()
    return len(points), boxes, deepest


def run():
    note, update = map(Path, sys.argv[1:])
    tables(note)
    K, E = revised(note, update)
    assert E == 64
    paths = sorted((here / "real").glob("*.json"))
    assert {path.stem for path in paths} == expected
    print("word region sections rectangles max_depth")
    for path in paths:
        loc, X = read(path.stem, path, K)
        for z in regions:
            print(path.stem, z, *solve(z, loc, X), flush=True)
    print("minimum surplus above", epsilon)
    print("PASS")


if __name__ == "__main__":
    run()
