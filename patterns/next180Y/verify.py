"""Joint positions of 180, 270, 336 and 750 in 1110Y."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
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
from twins1111.verify import fees

from dataclasses import dataclass
from functools import partial
from pairs550.mark import Mark
from parityY.verify import large, small
from math import gcd

ordinary = core.weights


@cache
def region1(l, u, caps, n, reg, j):
    assert n in (80, 81)
    qs = range(u, 8, 2 ** (l - 1))

    @cache
    def cell(q, at126, at378, at198, at180):
        a = Q(
            208
            + 40 * (q % 2)
            + 200 * (q % 4 == 1)
            + 200 * (reg == 1 and q % 2 == 1 and at180),
            1000,
        )
        b = Q(1 + (q % 2 == 0) + (q == 0) + at126 + at378 + (q == j), 7)
        c = Q(2 + at198, 11)
        return entry((a, b, c), caps, 1, 1 + (q % 4 == 1) + Q(q % 2, 5))

    @cache
    def bands(at126, at378, at198, at180):
        row = [cell(q, at126, at378, at198, at180) for q in qs]
        values = {}
        for bits in row[0]:
            nums = sorted((r[bits] for r in row), reverse=True)
            for i in range(1 if bits is None else l, 5):
                w = 2 ** (4 - max(i, l))
                left = 0 if bits is None else w // 2
                values[i, bits] = mean(nums[left:w])
        return values

    matrices = set()
    for W, t, T in product(range(9), range(3), range(3)):
        matrices.add(
            tuple(
                sorted((y % 3 == 0, y == W, y % 3 == t, y % 3 == T) for y in range(9))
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
def region0(l, u, caps, n, reg, t, r):
    high, pure = Counter(), Counter()

    def cell(q, y):
        active = reg == 0 and q % 2 == 0 and y % 3 == t
        a = Q(
            448
            + 8 * (r == 0)
            + 240 * (q % 2)
            + 200 * (q % 4 == 1)
            + 200 * (y == 0)
            + 200 * active,
            1000,
        )
        b = Q((q % 2 == 0) + (q == 0), 7)
        k = 3 if active else 2 + (q % 4 == 1) + Q(1 + q % 2, 5)
        return entry((a, b, Q(1, 11)), caps, 0, k)

    grid = [[cell(q, y) for q in range(u, 8, 2 ** (l - 1))] for y in range(9)]
    for bits in grid[0][0]:
        rows = [sorted((r[bits] for r in row), reverse=True) for row in grid]
        for i in range(1 if bits is None else l, 5):
            w = 2 ** (4 - max(i, l))
            left = 0 if bits is None else w // 2
            vals = sorted(mean(row[left:w]) for row in rows)
            count = 9 if bits is None else 6
            result = (9 * sum(vals[:count]) - (81 - n) * vals[0]) / (
                9 * count - (81 - n)
            )
            target = pure if bits is None else high
            index = (i,) if bits is None else (i, bits)
            target[index + (False,)] = vals[-1]
            target[index + (True,)] = result
    return high, pure


@dataclass(frozen=True)
class Placement(Mark):
    r750: int = -1

    def extra(self, z, q, y):
        return super().extra(z, q, y) + 8 * (z == 0 == self.r750)


def widths(z, l, u, orientation, caps, n, *args, octant, **kwargs):
    b = kwargs["physical"]
    assert (
        orientation == "1110" and kwargs["align112"] and n in ((80, 81) if z else (81,))
    )
    if not z:
        return region0(l, u, caps, n, b.region, b.third, b.r750)
    return region1(l, u, caps, n, b.region, octant)


def low(g, k, L, *args, region, octant, **kwargs):
    v = restrict(g, k, L, *args, **kwargs, locations={330: "1", 378: "1", 396: "1"})
    for m in large + small + (750, 336):
        d = gcd(24, m)
        c = [sum(L[pos, m] for pos in core.positions(d, r)) for r in range(d)]
        if m == 750 and region >= 0:
            b = c[4 * region]
        elif m == 336:
            b = max(c[4], c[16]) if octant < 0 else c[16 if octant % 4 == 0 else 4]
        else:
            b = max(c[int(m in small) :: 2])
        v -= Q(max(c) - b, core.S)
    return v


def compare(g, flags, cert, reg, t, r, j):
    branch = Placement(-1, reg, reg, t, -1, -1, r)
    jobs = {}
    tests = double = weight = 0
    c1 = c3 = Q()
    for row, v in cert:
        if row[0] != "p":
            continue
        pair = core.request(g, row, key, physical=branch)
        z, l, u = row[1:4]
        cost = fees(pair, z, l, u, "F")
        assert jobs.setdefault(pair, cost) == cost
        weight += v
        tests += 1
        double += pair[1]
        if z < 2:
            n = len(pair[0][0][0])
            assert n == 81 - int(z == 1 and g == "551T")
        if z == 0:
            factor = Q(9 * v, 24 * 81 * (1000 - row[4]))
            c1 += factor * (112 - 8 * (r == 0)) * core.inside(1, l, u)
            c3 += factor * (88 if l < 3 else 80) * core.inside(3, l, u)

    def limited(*args, **kwargs):
        v = low(*args, **kwargs, region=r, octant=j)
        assert v >= min(c1, c3) >= 0
        return v - min(c1, c3)

    assert core.low is original and core.weights is ordinary and weight > 0
    core.low = limited
    core.weights = partial(widths, octant=j)
    try:
        m = core.check(
            g,
            key,
            cert,
            jobs,
            verifier.B,
            keep70=True,
            boost=True,
            parity112="E",
            parity352=flags[1],
            parity448=flags[2],
            tail_grid=True,
            physical=branch,
        )
    except AssertionError as err:
        ((label, gap),) = err.args
        assert g == "333T" and label == key and gap < 0
        m = gap * 10**15 // weight
    finally:
        core.low = original
        core.weights = ordinary
    assert m < 0 if g == "333T" else m > 0
    return tests, double, m


def cases(g):
    for flags in (("ESL",) if g == "333T" else ("ELL", "ELS", "ESL", "ESS")):
        for code in ("000", "001", "110"):
            split = flags == "ESL" and (
                g in ("333D", "333T") or (g in ("551T", "553T") and code != "110")
            )
            for r in ((0, 1) if split else (-1,)):
                name = f"{g}-{flags}-{code}" + ("" if r < 0 else "-" + str(r))
                octants = (
                    g == "333T"
                    or r == 0
                    and (g, code) in (("333D", "110"), ("551T", "000"), ("553T", "000"))
                )
                for j in ((0, 2, 4, 6) if octants else (-1,)):
                    yield flags, code, r, j, name


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    verifier.start(*map(Path, sys.argv[1:3]))
    paths = set()
    results = []
    for g in ("551T", "553T", "333D", "555D", "333T"):
        shapes(g)
        block = []
        for flags, code, r, j, name in cases(g):
            path = here / (name + ".gz")
            paths.add(path)
            cert = json.load(gzip.open(path))
            reg, half, t = map(int, code)
            assert reg == half and (reg == 0 or t == 0)
            out = compare(g, flags, cert, reg, t, r, j)
            print(g, flags, code, r, j, *out, flush=True)
            block.append(out)
        results += block
        print(
            "tuple", g, len(block), min(v[2] for v in block), max(v[2] for v in block)
        )
    assert paths == set(here.glob("*.gz")) and len(paths) == 61
    assert sum(m > 0 for _, _, m in results) == 64 and len(results) == 88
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
    print(
        "positive",
        sum(m > 0 for _, _, m in results),
        "minimum positive",
        min(m for _, _, m in results if m > 0),
    )
    print("PASS")


if __name__ == "__main__":
    run()
