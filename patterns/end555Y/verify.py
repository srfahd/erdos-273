"""The last 555T-1110Y-ESL case with an extra credit at 810."""

import gzip
import json
from fractions import Fraction as Q
from functools import partial
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from last333Y.verify import (
    core,
    verifier,
    shapes,
    original,
    ordinary,
    key,
    low,
    widths,
    Placement,
    fees,
    compare as basic,
)


def final(cert, j, inside):
    assert j in (0, 2, 4, 6)
    branch = Placement(-1, 0, 0, 1, -1, -1, 0)
    jobs = {}
    tests = double = 0
    b1 = b3 = Q()
    for row, v in cert:
        if row[0] != "p":
            continue
        pair = core.request("555T", row, key, physical=branch)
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
        c = [sum(L[pos, 196] for pos in core.positions(4, y)) for y in range(4)]
        v -= Q(max(c) - c[0], core.S)
        c = [sum(L[pos, 396] for pos in core.positions(12, y)) for y in (4, 10)]
        v -= Q(max(c) - c[1], core.S)
        c = [sum(L[pos, 810] for pos in core.positions(6, y)) for y in range(6)]
        if inside:
            v -= Q(max(c) - c[0], core.S)
            v -= 32 * b1 + min(104 * b1, 80 * b3) / 3
        else:
            v -= Q(max(c) - max(c[1:]), core.S)
        credit = min(104 * b1, 96 * b3)
        assert v >= credit >= 0
        return v - credit

    assert core.low is original and core.weights is ordinary
    core.low = limited
    core.weights = partial(widths, octant=j, s=0, h=1)
    try:
        m = core.check(
            "555T",
            key,
            cert,
            jobs,
            verifier.B,
            keep70=True,
            boost=True,
            parity112="E",
            parity352="S",
            parity448="L",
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
    shapes("555T")
    used, results = set(), []
    for j in (0, 2, 4, 6):
        for name, s, h in (
            ("small", -1, -1),
            ("odd", 1, -1),
            ("even", 0, 0),
            ("inside", 0, 1),
            (f"away{j%4}", 0, 1),
        ):
            path = here / (name + ".gz")
            used.add(path)
            cert = json.load(gzip.open(path))
            if (s, h) == (0, 1):
                out = final(cert, j, name == "inside")
            else:
                out = basic("ESL", cert, j, s, h, "555T")
            print(j, s, h, name, *out, flush=True)
            results.append(out)
    assert used == set(here.glob("*.gz")) and len(used) == 6 and len(results) == 20
    print(
        "files",
        len(used),
        "comparisons",
        len(results),
        "tests",
        sum(x[0] for x in results),
        "double events",
        sum(x[1] for x in results),
    )
    print("minimum", min(x[-1] for x in results))
    print("PASS")


if __name__ == "__main__":
    run()
