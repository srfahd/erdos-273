"""Force the even half of region 1 at 336 in 1110Y."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache, partial
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from loc1110Y.verify import core, verifier, grids, shapes, restrict, original, key
from full331.audit import entry
from join210.audit import mean

ordinary = core.weights


@cache
def region1(l, u, caps, n, octant=-2, half=-1):
    assert n in (80, 81) and half in (-1, 0, 1)
    qs = range(u, 8, 2 ** (l - 1))

    @cache
    def cell(q, at126, at378, at198, at396):
        a = Q(208 + 40 * (q % 2) + 200 * (q % 4 == 1), 1000)
        b = Q(1 + (q % 2 == 0) + (q == 0) + (q == octant) + at126 + at378, 7)
        c = Q(2 + at198 + (at396 and q % 2 == half), 11)
        return entry((a, b, c), caps, 1, 1 + (q % 4 == 1))

    @cache
    def bands(at126, at378, at198, at396):
        row = [cell(q, at126, at378, at198, at396) for q in qs]
        values = {}
        for bits in row[0]:
            nums = sorted((r[bits] for r in row), reverse=True)
            for i in range(1 if bits is None else l, 5):
                w = 2 ** (4 - max(i, l))
                left = 0 if bits is None else w // 2
                values[i, bits] = mean(nums[left:w])
        return values

    matrices = set()
    for W, t, V in product(range(9), range(3), range(3 if half >= 0 else 1)):
        matrices.add(
            tuple(
                sorted(
                    (y % 3 == 0, y == W, y % 3 == t, half >= 0 and y % 3 == V)
                    for y in range(9)
                )
            )
        )
    high, pure = Counter(), Counter()
    for matrix in sorted(matrices):
        rows = [bands(*line) for line in matrix]
        for i, bits in rows[0]:
            vals = sorted(r[i, bits] for r in rows)
            count = 9 if bits is None else 6
            result = (9 * sum(vals[:count]) - (81 - n) * vals[0]) / (
                9 * count - (81 - n)
            )
            target = pure if bits is None else high
            index = (i,) if bits is None else (i, bits)
            target[index + (False,)] = max(target[index + (False,)], vals[-1])
            target[index + (True,)] = max(target[index + (True,)], result)
    return high, pure


@cache
def region0(l, u, caps, octant):
    qs = range(u, 8, 2 ** (l - 1))
    high, pure = Counter(), Counter()

    def cell(q, on_ninth):
        a = Q(448 + 240 * (q % 2) + 200 * (q % 4 == 1) + 200 * on_ninth, 1000)
        b = Q((q % 2 == 0) + (q == 0) + (q == octant), 7)
        return entry((a, b, Q(1, 11)), caps, 0, 2 + (q % 4 == 1))

    lines = [[cell(q, t) for q in qs] for t in (0, 1)]
    for bits in lines[0][0]:
        rows = [sorted((r[bits] for r in line), reverse=True) for line in lines]
        for i in range(1 if bits is None else l, 5):
            w = 2 ** (4 - max(i, l))
            left = 0 if bits is None else w // 2
            x, y = [mean(r[left:w]) for r in rows]
            vals = sorted([x] * 8 + [y])
            if bits is None:
                pure[i, False], pure[i, True] = vals[-1], mean(vals)
            else:
                high[i, bits, False], high[i, bits, True] = vals[-1], mean(vals[:6])
    return high, pure


def widths(z, l, u, orientation, caps, n, *args, region, octant, **kwargs):
    assert orientation == "1110" and kwargs["align112"] and z in (0, 1)
    if z == 1:
        return region1(l, u, caps, n, octant if region == 1 else -2)
    if region == 0:
        assert n == 81
        return region0(l, u, caps, octant)
    return ordinary(z, l, u, orientation, caps, n, *args, **kwargs)


def low(g, k, L, *args, region, octant, **kwargs):
    v = restrict(g, k, L, *args, **kwargs, locations={330: "1", 378: "1", 396: "1"})
    assert 336 in core.mixed
    fees = [sum(L[pos, 336] for pos in core.positions(24, r)) for r in range(24)]
    if region == -1:
        best = max(f for r, f in enumerate(fees) if r % 6 != 4 or r % 4 != 0)
    elif region == 3:
        best = max(fees[1::2])
    else:
        assert region in (0, 1) and 0 <= octant < 8
        assert region == 0 or octant % 2 == 1
        best = max(
            f
            for r, f in enumerate(fees)
            if r % 6 == 4 * region and r % 8 == (2 * octant) % 8
        )
    v -= Q(max(fees) - best, core.S)
    assert v >= 0
    return v


def plan():
    for g in grids:
        for flags in (("E",) if g.endswith("D") else ("ELL", "ELS", "ESL", "ESS")):
            name = g + "-" + flags
            if g != "333T" or flags not in ("ELL", "ESL"):
                yield g, flags, -1, -1, name
                continue
            yield g, flags, 3, -1, name + "-S"
            for q in (1, 3, 5, 7):
                yield g, flags, 1, q, name + "-1" + str(q % 4)
            for q in range(8):
                suffix = "" if flags == "ELL" or q % 2 else str(q if q < 6 else 2)
                yield g, flags, 0, q, name + "-0" + suffix


def coverage(rows):
    for g, s, t, x in product(grids, "LS", "LS", range(48)):
        q = x // 2 % 8
        if x % 6 == 4 and q % 2 == 0:
            continue
        hits = 0
        for grid, flags, z, j, name in rows:
            if grid != g or not ("E" + s + t).startswith(flags):
                continue
            if (
                z == -1
                or (z == 3 and x % 2 == 1)
                or (z in (0, 1) and x % 6 == 4 * z and q == j)
            ):
                hits += 1
        if x % 6 not in (0, 4) and x % 2 == 0:
            # There is no retained region here. An inactive 336 may be
            # charged nominally to a small address.
            continue
        assert hits == 1


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    assert core.low is original and core.weights is ordinary and key == "1110Y"
    verifier.start(*map(Path, sys.argv[1:3]))
    assert len(grids) == 9
    for g in grids:
        shapes(g)
    rows = list(plan())
    coverage(rows)
    paths = set()
    results = []
    price = cache(core.compute_price)
    try:
        for g, flags, z, j, name in rows:
            path = here / (name + ".gz")
            paths.add(path)
            cert = json.load(gzip.open(path))
            jobs = {}
            count = double = 0
            for row, v in cert:
                if row[0] != "p":
                    continue
                pair = core.request(g, row, key)
                jobs[pair] = price(pair)
                count += 1
                double += pair[1]
            core.low = partial(low, region=z, octant=j)
            core.weights = partial(widths, region=z, octant=j)
            b, c = flags.ljust(3, "A")[1:]
            margin = core.check(
                g,
                key,
                cert,
                jobs,
                verifier.B,
                keep70=True,
                boost=True,
                parity112="E",
                parity352=b if b != "A" else None,
                parity448=c if c != "A" else None,
                extra44=g != "330T",
                tail_grid=True,
            )
            assert count > 0 and margin > 0
            print(g, flags, z, j, count, double, margin, flush=True)
            results.append((count, double, margin))
    finally:
        core.weights = ordinary
        core.low = original
    assert paths == set(here.glob("*.gz")) and len(results) == 54
    print(
        "files",
        len(paths),
        "comparisons",
        len(results),
        "tests",
        sum(v[0] for v in results),
        "double events",
        sum(v[1] for v in results),
    )
    print("minimum", min(v[2] for v in results))
    print("PASS")


if __name__ == "__main__":
    run()
