"""The last placements in 333T-1110Y with 180 and 750 in region 0."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache, partial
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
    fees,
)


from rest333Y.verify import Placement
from short240Y.verify import region1


@cache
def region0(l, u, caps, n, reg, t, r, hh):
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
        b = Q(q % 2 == hh, 49) + Q((q % 2 == 0) + (q == 0), 7)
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
            result = (9 * sum(vals[:count]) - (81 - n) * vals[0]) / (
                9 * count - (81 - n)
            )
            target = pure if bits is None else high
            index = (i,) if bits is None else (i, bits)
            target[index + (False,)] = vals[-1]
            target[index + (True,)] = result
    return high, pure


def widths(z, l, u, orientation, caps, n, *args, octant, s, h, **kwargs):
    b = kwargs["physical"]
    assert orientation == "1110" and kwargs["align112"] and n == 81
    assert (b.region, b.third, b.r750) == (0, 1, 0)
    if not z:
        return region0(l, u, caps, n, 0, 1, 0, s)
    return region1(l, u, caps, n, 0, octant, -2, -2, s, h, -1)


def compare(flags, cert, j, s, h, g="333T"):
    assert j in (0, 2, 4, 6) and s in (-2, -1, 0, 1) and h in (-1, 0, 1)
    assert g in ("333T", "555T")
    branch = Placement(-1, 0, 0, 1, -1, -1, 0)
    jobs = {}
    tests = double = 0
    b1 = b3 = Q()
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
            b1 += factor * core.inside(1, l, u)
            b3 += factor * core.inside(3, l, u)

    def limited(*args, **kwargs):
        v = low(*args, **kwargs, region=0, octant=j)
        L = args[2]
        if s != -2:
            c = [sum(L[pos, 196] for pos in core.positions(4, y)) for y in range(4)]
            v -= Q(max(c) - (max(c[1::2]) if s == -1 else c[2 * s]), core.S)
        if h >= 0:
            c = [sum(L[pos, 396] for pos in core.positions(12, y)) for y in (4, 10)]
            v -= Q(max(c) - c[h], core.S)
        c = [sum(L[pos, 810] for pos in core.positions(6, y)) for y in range(6)]
        extra = min(Q(max(c) - max(c[1:]), core.S), Q(max(c) - c[0], core.S) + 32 * b1)
        credit = min(104 * b1, 96 * b3)
        assert v >= credit + extra >= 0
        return v - credit - extra

    assert core.low is original and core.weights is ordinary
    core.low = limited
    core.weights = partial(widths, octant=j, s=s, h=h)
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
    for flags in ("ELL", "ELS", "ESS"):
        cases = (
            [(-2, -1, "base")]
            if flags == "ELS"
            else [(-1, -1, "base"), (1, -1, "odd"), (0, 0, "even0"), (0, 1, "even1")]
        )
        for s, h, name in cases:
            path = here / f"{flags}-{name}.gz"
            used.add(path)
            cert = json.load(gzip.open(path))
            for j in (0, 2, 4, 6):
                out = compare(flags, cert, j, s, h)
                print(flags, s, h, j, *out, flush=True)
                results.append(out)
    assert used == set(here.glob("*.gz")) and len(used) == 9 and len(results) == 36
    print(
        "files",
        len(used),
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
