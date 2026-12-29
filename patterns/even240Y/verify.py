"""110, 400 in quarter 3, 600 in quarter 2 or 3, and 240 in an even octant away from G."""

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
from move600Y.verify import (
    core, verifier, shapes, original, ordinary, key, low, mean, entry,
    region1, Placement, fees,
)


@cache
def region0(l, u, caps, p, x, a240):
    n = 81
    high, pure = Counter(), Counter()

    def cell(q, y):
        a = Q(
            456
            + 40 * (q == p)
            + 40 * (x == q % 4)
            + 240 * (q % 2)
            + 200 * (q % 4 == 1)
            + 200 * (y == 0)
            + 200 * (q == a240),
            1000,
        )
        b = Q((q % 2 == 0) + (q == 0), 7) + Q(q % 2 == 0, 49)
        k = 3 if y == 0 else 2 + (q % 4 == 1) + Q(1 + q % 2, 5) + Q(1, 25)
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



def widths(z, l, u, orientation, caps, n, *args, octant, **kwargs):
    b = kwargs["physical"]
    assert orientation == "1110" and kwargs["align112"] and n == 81
    if not z:
        return region0(l, u, caps, b.p, b.x, b.octant)
    assert z == 1
    return region1(l, u, caps, n, 1, octant, b.p, b.x, 0, 1)


def compare(cert, j, p, x, a240):
    assert j in (0, 2, 4, 6) and p in (3, 7) and x in (2, 3) and a240 in (0, 2, 4, 6)
    branch = Placement(a240, 1, 1, 0, -1, 0, 0, p, x)
    jobs = {}
    tests = double = 0
    c1 = c3 = even = Q()
    for row, v in cert:
        if row[0] != "p":
            continue
        pair = core.request("333T", row, key, physical=branch)
        z, l, u = row[1:4]
        cost = fees(pair, z, l, u, "F")
        assert jobs.setdefault(pair, cost) == cost
        tests += 1
        double += pair[1]
        if z < 2:
            assert len(pair[0][0][0]) == 81
        if z == 0:
            factor = Q(9 * v, 24 * 81 * (1000 - row[4]))
            c1 += factor * 104 * core.inside(1, l, u)
            c3 += factor * (96 if l < 3 else 80) * core.inside(3, l, u)
            even += factor * 24 * core.inside(a240, l, u)

    def limited(*args, **kwargs):
        v = low(*args, **kwargs, region=0, octant=j)
        L = args[2]
        (addr600,) = [a for a in range(24) if a % 3 == 0 and a % 8 == 2 * x]
        for m, d, addr in ((400, 8, 2 * p % 8), (600, 24, addr600), (196, 4, 0)):
            c = [sum(L[pos, m] for pos in core.positions(d, y)) for y in range(d)]
            v -= Q(max(c) - c[addr], core.S)
        # 396 is already restricted to region 1.
        c = [sum(L[pos, 396] for pos in core.positions(12, y)) for y in (4, 10)]
        v -= Q(max(c) - c[1], core.S)
        assert v >= even + min(c1, c3) >= 0
        return v - even - min(c1, c3)

    assert core.low is original and core.weights is ordinary
    core.low = limited
    core.weights = partial(widths, octant=j)
    try:
        m = core.check(
            "333T", key, cert, jobs, verifier.B,
            keep70=True, boost=True, parity112="E", parity352="S", parity448="L",
            tail_grid=True, physical=branch,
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
    for x, a240 in product((2, 3), (0, 2, 4, 6)):
        path = here / ("two.gz" if a240 % 4 == 2 else f"zero-{x}.gz")
        used.add(path)
        cert = json.load(gzip.open(path))
        for p, j in product((3, 7), (0, 2, 4, 6)):
            out = compare(cert, j, p, x, a240)
            print(x, a240, p, j, *out, flush=True)
            results.append(out)
    assert used == set(here.glob("*.gz")) and len(used) == 3 and len(results) == 64
    print(
        "files", len(used), "comparisons", len(results),
        "tests", sum(v[0] for v in results), "double events", sum(v[1] for v in results),
    )
    print("minimum", min(v[-1] for v in results))
    print("PASS")


if __name__ == "__main__":
    run()
