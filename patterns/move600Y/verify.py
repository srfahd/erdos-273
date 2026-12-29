"""Force the odd half at 400 and region 0 at 600 when 180 is in region 1 and 750 in region 0."""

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
from loc1110Y.verify import core, verifier, shapes, original, key
from full331.audit import entry
from join210.audit import mean
from twins1111.verify import fees

from dataclasses import dataclass
from functools import partial
from pairs550.mark import Mark
from math import gcd

ordinary = core.weights


@cache
def region1(l, u, caps, n, reg, j, p, x, h196=-2, h396=-1):
    assert n in (80, 81)
    qs = range(u, 8, 2 ** (l - 1))

    @cache
    def cell(q, at126, at378, at198, at180, at396):
        a = Q(
            208
            + 40 * (q == p)
            + 40 * (x == 10 + q % 4)
            + 40 * (q % 2)
            + 200 * (q % 4 == 1)
            + 200 * (reg == 1 and q % 2 == 1 and at180),
            1000,
        )
        b = Q(1 + (q % 2 == 0) + (q == 0) + at126 + at378 + (q == j), 7) + Q(
            q % 2 == h196, 49
        )
        c = Q(2 + at198 + int(at396 and q % 2 == h396), 11)
        return entry((a, b, c), caps, 1, 1 + (q % 4 == 1) + Q(q % 2, 5))

    @cache
    def bands(at126, at378, at198, at180, at396):
        row = [cell(q, at126, at378, at198, at180, at396) for q in qs]
        values = {}
        for bits in row[0]:
            nums = sorted((r[bits] for r in row), reverse=True)
            for i in range(1 if bits is None else l, 5):
                w = 2 ** (4 - max(i, l))
                left = 0 if bits is None else w // 2
                values[i, bits] = mean(nums[left:w])
        return values

    matrices = set()
    for W, t, T, H in product(
        range(9), range(3), range(3), range(3) if h396 >= 0 else [-1]
    ):
        matrices.add(
            tuple(
                sorted(
                    (y % 3 == 0, y == W, y % 3 == t, y % 3 == T, y % 3 == H)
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
def region0(l, u, caps, n, reg, t, r, p, x, h196=-2):
    high, pure = Counter(), Counter()

    def cell(q, y):
        active = reg == 0 and q % 2 == 0 and y % 3 == t
        a = Q(
            448
            + 40 * (q == p)
            + 40 * (x == q % 4)
            + 8 * (r == 0)
            + 240 * (q % 2)
            + 200 * (q % 4 == 1)
            + 200 * (y == 0)
            + 200 * active,
            1000,
        )
        b = Q((q % 2 == 0) + (q == 0), 7) + Q(q % 2 == h196, 49)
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
    p: int = -2
    x: int = -2

    def extra(self, z, q, y):
        return (
            super().extra(z, q, y)
            + 40 * (q == self.p)
            + 40 * (self.x == 10 * z + q % 4)
            + 8 * (z == 0 == self.r750)
        )


def widths(z, l, u, orientation, caps, n, *args, octant, h196=-2, h396=-1, **kwargs):
    b = kwargs["physical"]
    assert (
        orientation == "1110" and kwargs["align112"] and n in ((80, 81) if z else (81,))
    )
    if not z:
        return region0(l, u, caps, n, b.region, b.third, b.r750, b.p, b.x, h196)
    return region1(l, u, caps, n, b.region, octant, b.p, b.x, h196, h396)


from next180Y.verify import low


def compare(code, cert, j, p, x, h196=-2, h396=-1):
    g = "333T"
    flags = "ESL"
    assert h396 in (-1, 0, 1)
    assert h196 in (-2, -1, 0, 1)
    assert code in ("110", "001")
    reg, half, t = map(int, code)
    assert reg == half and j in (-1, 0, 2, 4, 6)
    assert p == -2 or 0 <= p < 8
    assert x in (-2, 0, 1, 2, 3, 10, 11, 12, 13)
    r = 0
    branch = Placement(-1, reg, reg, t, -1, -1, r, p, x)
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
            c1 += (
                factor
                * (112 - 8 * (r == 0) - 20 * (p >= 0 and p % 4 == 1) - 40 * (x == 1))
                * core.inside(1, l, u)
            )
            c3 += factor * (96 if l < 3 else 80) * core.inside(3, l, u)

    def limited(*args, **kwargs):
        v = low(*args, **kwargs, region=r, octant=j)
        L = args[2]
        for m, addr in ((400, p), (600, x), (196, h196)):
            if addr == -2:
                continue
            d = gcd(24, m)
            c = [sum(L[pos, m] for pos in core.positions(d, y)) for y in range(d)]
            if m == 196:
                b = max(c[1::2]) if addr == -1 else c[2 * addr]
            elif m == 400:
                b = c[2 * addr % 8]
            else:
                (y,) = [
                    k
                    for k in range(24)
                    if k % 3 == addr // 10 and k % 8 == 2 * (addr % 10)
                ]
                b = c[y]
            v -= Q(max(c) - b, core.S)
        if h396 >= 0:
            # The maximum has already been restricted to region 1.
            c = [sum(L[pos, 396] for pos in core.positions(12, y)) for y in (4, 10)]
            v -= Q(max(c) - c[h396], core.S)
        assert v >= min(c1, c3) >= 0
        return v - min(c1, c3)

    assert core.low is original and core.weights is ordinary and weight > 0
    core.low = limited
    core.weights = partial(widths, octant=j, h196=h196, h396=h396)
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
    results = []
    used = set()
    for x in (-2, 10, 11, 12, 13):
        for p in (range(0, 8, 2) if x == -2 else range(1, 8, 2) if x == 11 else (-2,)):
            path = here / (
                ("even" if x == -2 else str(x))
                + ("-" + str(p % 4) if x in (-2, 11) else "")
                + ".gz"
            )
            used.add(path)
            cert = json.load(gzip.open(path))
            for j in (0, 2, 4, 6):
                out = compare("110", cert, j, p, x)
                print(x, p, j, *out, flush=True)
                results.append(out)
    assert used == set(here.glob("*.gz")) and len(used) == 7 and len(results) == 44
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
