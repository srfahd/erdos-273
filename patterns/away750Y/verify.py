"""Test 750 in region 1 with all possible positions of 400 in 333T-1110Y-ESL."""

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
from next180Y.verify import core, verifier, shapes, low, original, key
from full331.audit import entry
from join210.audit import mean
from twins1111.verify import fees

from dataclasses import dataclass
from pairs550.mark import Mark

ordinary = core.weights


@cache
def region1(l, u, caps, n, reg, b400):
    assert n == 81
    qs = range(u, 8, 2 ** (l - 1))

    @cache
    def cell(q, at126, at378, at198, at180):
        a = Q(
            216
            + 40 * (q == b400)
            + 40 * (q % 2)
            + 200 * (q % 4 == 1)
            + 200 * (reg == 1 and q % 2 == 1 and at180),
            1000,
        )
        b = Q(1 + (q % 2 == 0) + (q == 0) + at126 + at378, 7)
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
def region0(l, u, caps, n, reg, t, b400):
    high, pure = Counter(), Counter()

    def cell(q, y):
        active = reg == 0 and q % 2 == 0 and y % 3 == t
        a = Q(
            448
            + 40 * (q == b400)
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
    b400: int = -1

    def extra(self, z, q, y):
        return super().extra(z, q, y) + 8 * (z == 1) + 40 * (q == self.b400)


def widths(z, l, u, orientation, caps, n, *args, **kwargs):
    b = kwargs["physical"]
    assert orientation == "1110" and kwargs["align112"] and n == 81
    if not z:
        return region0(l, u, caps, n, b.region, b.third, b.b400)
    return region1(l, u, caps, n, b.region, b.b400)


def compare(g, flags, cert, reg, t, b400):
    branch = Placement(-1, reg, reg, t, -1, -1, b400)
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
            assert n == 81
        if z == 0:
            factor = Q(9 * v, 24 * 81 * (1000 - row[4]))
            c1 += factor * (112 - 20 * (b400 % 4 == 1)) * core.inside(1, l, u)
            c3 += factor * (88 if l < 3 else 80) * core.inside(3, l, u)

    def limited(*args, **kwargs):
        v = low(*args, **kwargs, region=1, octant=-1)
        assert 400 in core.mixed
        L = args[2]
        c = [sum(L[pos, 400] for pos in core.positions(8, a)) for a in range(8)]
        b = c[2 * b400 % 8] if b400 >= 0 else max(c[1::2])
        v -= Q(max(c) - b, core.S)
        assert v >= min(c1, c3) >= 0
        return v - min(c1, c3)

    assert core.low is original and core.weights is ordinary and weight > 0
    core.low = limited
    core.weights = widths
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

    assert m > 0
    return tests, double, m


def cases():
    for code in ("001", "110"):
        for o in range(-1, 8):
            if code == "001" and o in (3, 7):
                path = here / "001.gz"
            else:
                path = here.parent / "next180Y" / f"333T-ESL-{code}-1.gz"
            yield code, o, path


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    verifier.start(*map(Path, sys.argv[1:3]))
    shapes("333T")
    paths = set()
    results = []
    for code, o, path in cases():
        cert = json.load(gzip.open(path))
        reg, half, t = map(int, code)
        assert reg == half
        out = compare("333T", "ESL", cert, reg, t, o)
        print(code, o, path.name, *out, flush=True)
        results.append(out)
        paths.add(path)
    assert len(paths) == 3 and len(results) == 18
    assert {p for p in paths if p.parent == here} == set(here.glob("*.gz"))
    print(
        "files",
        len(paths),
        "comparisons",
        len(results),
        "tests",
        sum(x[0] for x in results),
        "double events",
        sum(x[1] for x in results),
        "minimum",
        min(x[2] for x in results),
    )
    print("PASS")


if __name__ == "__main__":
    run()
