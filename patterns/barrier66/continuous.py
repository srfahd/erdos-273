"""Lower bound for all real caps at 5, 7 and 11 on a fixed integral point."""

from collections import Counter
from concurrent.futures import ProcessPoolExecutor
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
from barrier66.confirm import aligned, read, words
from barrier0100.confirm import (
    U,
    V,
    W,
    unit,
    area,
    high_profile,
    refined_profile,
    cells,
    mass,
    high_ratio,
    D,
    transform,
    jumps,
    mixed,
    tail,
    specific,
    regions,
    scale,
    tables,
    revised,
)

max5, max7, max11 = (T[0] - T[1] for T in (U, V, W))
# Subtract this much in full-period mass before testing strict positivity.
epsilon = Q(1, 10**10)


@cache
def jets(state):
    """Coefficients of 1, b, c and bc at each candidate of the pair maximum."""
    x, y, r = state
    out = []
    J = jumps(r)
    for i, j in product(range(5), repeat=2):
        s, t = (V[0] if i == 4 else V[i] if i else 0), (
            W[0] if j == 4 else W[j] if j else 0
        )
        # Upper endpoints V[0]-b and W[0]-c dominate all breakpoints.
        n = J[3 * (i - 1 if i < 4 else 0) + (j - 1 if j < 4 else 0)] if i * j else 0
        out.append(
            (
                x * t + y * s + n,
                -t - y * (i == 4),
                -s - x * (j == 4),
                int(i == 4) + int(j == 4),
            )
        )
    return tuple(out)


def evaluate(coef, b, c):
    a0, a1, a2, a3 = coef
    return a0 + b * a1 + c * (a2 + b * a3)


def prove_box(offset, terms):
    div = lcm(*(x.denominator for x in offset))
    init = [int(v * div) for v in offset]
    data = [(jets(state), n * div) for state, n in terms.items() if n]
    stack = [(0, max7, 0, max11, 0)]
    count = 0
    deepest = 0
    while stack:
        b0, b1, c0, c1, level = stack.pop()
        b = (b0 + b1) // 2
        c = (c0 + c1) // 2
        coef = init.copy()
        for choices, n in data:
            # One admissible breakpoint, chosen at the centre, used on
            # this whole box. The maximum is at least this bilinear form.
            best = max(choices, key=lambda a: a[0] + b * a[1] + c * (a[2] + b * a[3]))
            for i in range(4):
                coef[i] += n * best[i]
        if all(evaluate(coef, j, k) > 0 for j, k in product((b0, b1), (c0, c1))):
            count += 1
            deepest = max(deepest, level)
            continue
        if evaluate(coef, b, c) <= 0 or level > 48:
            raise ArithmeticError((b, c, level))
        if (b1 - b0) * max11 >= (c1 - c0) * max7:
            assert b0 < b < b1
            stack.extend(((b0, b, c0, c1, level + 1), (b, b1, c0, c1, level + 1)))
        else:
            assert c0 < c < c1
            stack.extend(((b0, b1, c0, c, level + 1), (b0, b1, c, c1, level + 1)))
    return count, deepest


def check(args, extra_at_zero=Q()):
    word, z, path, K = args
    loc, X = read(word, path, K)
    h = int(word[3])
    shape, rounded = D[z]
    widths, j = shape
    assert j == 5
    w = {m: d.get(z if specific(m) else 3 * (z // 3), 0) for m, d in loc.items()}
    order = tuple(sorted(m for m in mixed if w[m]))
    single, ordinary, outer, inner, bands = transform(order, w, shape)
    points = {0, max5}
    for a, t, _ in bands:
        points.update(x for k in range(t + 1) if 0 <= (x := a + k * unit) <= max5)
    assert all(a in points or a > max5 for a in single)
    if extra_at_zero:
        assert word == "0100103"
        if z < 2:
            thresholds = (448, 688, 800) if z == 0 else (208, 248, 448)
            points.update(i * (U[0] // 1000) for i in thresholds)
    profile = (high_profile if z < 2 else refined_profile)(shape)
    high = Counter()
    for i in cells:
        high[(min(i[0], 2), 0, *i[2:])] += X[z][i] * mass(i) * profile[i[:2]]
    pure = Counter()
    for m in rounded:
        n = sum(min(t, 256 // gcd(m, 256)) for t in widths[: 243 // gcd(m, 243)])
        pure[m % 4 == 2] += w[m] * Q(n, lcm(m, 256 * 243))
    demand = scale * (Q(sum(widths), 256 * 243) + epsilon)

    def fixed(cut, H):
        L = U[0] - cut
        s = 2 * sum(n * max(0, a - cut) for a, n in single.items())
        adjusted = demand + (scale * extra_at_zero * Q(U[0], L) if z == 0 else 0)
        pure_sum = pure[True] * (1 - (H[0] + H[1]) / 2) + pure[False] * (1 - H[1])

        def val(b, c):
            v, r = V[0] - b, W[0] - c
            gamma = Q(U[0], L), Q(V[0], v), Q(W[0], r)
            top = sum(value * high_ratio(i, gamma, H) for i, value in high.items())
            rem = sum(
                w[j, g]
                * value
                * prod(y for p, y in zip((5, 7, 11), gamma) if g % p == 0)
                * (1 - H[1] if g % 5 else 1)
                for (j, g), value in tail.items()
            )
            return (s + 2 * area * L * (pure_sum + top + rem - adjusted)) * v * r

        a, b, c, d = (val(x, y) for x, y in product((0, max7), (0, max11)))
        return a, (c - a) / max7, (b - a) / max11, (a + d - b - c) / (max7 * max11)

    boxes = depth = 0
    for cut in sorted(points):
        H = aligned(Q(cut, 5**7), z, h)
        L = U[0] - cut
        terms = Counter()
        for table, d in ((outer, H[0]), (inner, H[1])):
            f = 2 * (L - U[1] - L * d)
            assert f >= 0 and int(f) == f
            for key, n in table.items():
                terms[key] += n * int(f)
        for (a, t, (x, y, r)), n in bands.items():
            q, rem = divmod(max(0, t * unit + min(0, a - cut)), unit)
            terms[x + q * V[1], y, r] += 2 * n * (unit - rem)
            if rem:
                terms[x + (q + 1) * V[1], y, r] += 2 * n * rem
        for key, n in ordinary.items():
            terms[key] += 2 * n
        assert min(terms.values()) >= 0
        try:
            t, d = prove_box(fixed(cut, H), terms)
        except ArithmeticError as e:
            raise ArithmeticError((word, z, cut, e.args)) from e
        boxes += t
        depth = max(depth, d)
    return word, z, len(points), boxes, depth


def run():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    K, E = revised(note, update)
    files = sorted((here / "real").glob("*.json"))
    assert {path.stem for path in files} == set(words) - {"0101103"}
    jobs = [(path.stem, z, path, K) for path in files for z in regions]
    print("word region sections rectangles max_depth")
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        for record in pool.map(check, jobs):
            print(*record, flush=True)
    print("minimum surplus above", epsilon)
    print("PASS")


if __name__ == "__main__":
    run()
