"""Three more parity strings of 333T-1110Y, reserving 001 with 750 in region 0."""

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import cache, partial
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from next180Y.verify import (
    core,
    verifier,
    shapes,
    original,
    ordinary,
    key,
    low,
    mean,
    entry,
    Mark,
    fees,
)


@cache
def region1(l, u, caps, n, reg, j, r):
    assert n == 81
    qs = range(u, 8, 2 ** (l - 1))

    @cache
    def cell(q, at126, at378, at198, at180):
        a = Q(
            208
            + 8 * (r == 1)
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
            result = mean(vals[:count])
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
        k = 3 if active or y == 0 else 2 + (q % 4 == 1) + Q(1 + q % 2, 5)
        return entry((a, b, Q(1, 11)), caps, 0, k)

    grid = [[cell(q, y) for q in range(u, 8, 2 ** (l - 1))] for y in range(9)]
    for bits in grid[0][0]:
        rows = [sorted((r[bits] for r in row), reverse=True) for row in grid]
        for i in range(1 if bits is None else l, 5):
            w = 2 ** (4 - max(i, l))
            left = 0 if bits is None else w // 2
            vals = sorted(mean(row[left:w]) for row in rows)
            count = 9 if bits is None else 6
            result = mean(vals[:count])
            target = pure if bits is None else high
            index = (i,) if bits is None else (i, bits)
            target[index + (False,)] = vals[-1]
            target[index + (True,)] = result
    return high, pure


@dataclass(frozen=True)
class Placement(Mark):
    r750: int = -1

    def extra(self, z, q, y):
        return super().extra(z, q, y) + 8 * (z == self.r750)


def widths(z, l, u, orientation, caps, n, *args, octant, **kwargs):
    b = kwargs["physical"]
    assert orientation == "1110" and kwargs["align112"] and n == 81
    if not z:
        return region0(l, u, caps, n, b.region, b.third, b.r750)
    return region1(l, u, caps, n, b.region, octant, b.r750)


def compare(flags, cert, code, r, j):
    g = "333T"
    assert code in ("000", "001", "110") and r in (0, 1) and j in (0, 2, 4, 6)
    reg, half, t = map(int, code)
    branch = Placement(-1, reg, half, t, -1, -1, r)
    jobs = {}
    tests = double = 0
    c1 = c3 = even = extra810 = Q()
    for row, v in cert:
        if row[0] != "p":
            continue
        pair = core.request(g, row, key, physical=branch)
        z, l, u = row[1:4]
        cost = fees(pair, z, l, u, "F")
        assert jobs.setdefault(pair, cost) == cost
        tests += 1
        double += pair[1]
        if z < 2:
            assert len(pair[0][0][0]) == 81
        if z == 0:
            factor = Q(v, 216 * (1000 - row[4]))
            extra810 += factor * Q(88 + 8 * (r == 0), 3) * core.inside(1, l, u)
            if code == "000":
                even += factor * 40 * (core.inside(0, l, u) + core.inside(2, l, u))
            c1 += factor * (112 - 8 * (r == 0)) * core.inside(1, l, u)
            c3 += factor * ((88 + 8 * (r == 0)) if l < 3 else 80) * core.inside(3, l, u)

    def limited(*args, **kwargs):
        v = low(*args, **kwargs, region=r, octant=j)
        L = args[2]
        c = [sum(L[pos, 810] for pos in core.positions(6, y)) for y in range(6)]
        save = min(Q(max(c) - max(c[1:]), core.S), Q(max(c) - c[0], core.S) + extra810)
        assert v >= min(c1, c3) + even + save >= 0
        return v - min(c1, c3) - even - save

    assert core.low is original and core.weights is ordinary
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
    finally:
        core.low = original
        core.weights = ordinary
    assert tests > 0 and m > 0
    return tests, double, m


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    assert key == "1110Y"
    verifier.start(*map(Path, sys.argv[1:3]))
    shapes("333T")
    used, results = set(), []
    for flags, code, r in product(("ELL", "ELS", "ESS"), ("000", "001", "110"), (0, 1)):
        if code == "001" and r == 0:
            continue
        tag = "one" if code == "110" else "zero"
        path = here / f"{flags}-{tag}-{r}.gz"
        used.add(path)
        cert = json.load(gzip.open(path))
        for j in (0, 2, 4, 6):
            out = compare(flags, cert, code, r, j)
            print(flags, code, r, j, *out, flush=True)
            results.append(out)
    assert used == set(here.glob("*.gz")) and len(used) == 12 and len(results) == 60
    print(
        "files",
        len(used),
        "comparisons",
        len(results),
        "tests",
        sum(v[0] for v in results),
        "double events",
        sum(v[1] for v in results),
    )
    print("minimum", min(v[-1] for v in results))
    print("PASS")


if __name__ == "__main__":
    run()
