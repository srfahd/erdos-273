"""Joint 180 and 750 comparison for 331T, 335T and parts of 555T in 1110Y."""

import gzip
import json
from fractions import Fraction as Q
from functools import partial
from pathlib import Path
from itertools import product
import sys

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
    widths,
    Placement,
    fees,
)


def compare(g, flags, cert, code, r, j):
    reg, half, t = map(int, code)
    branch = Placement(-1, reg, half, t, -1, -1, r)
    jobs = {}
    tests = double = 0
    b = [Q() for i in range(4)]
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
            assert len(pair[0][0][0]) == 81 - int(z == 1 and g == "331T")
        if z == 0:
            factor = Q(v, 216 * (1000 - row[4]))
            for i in range(4):
                if core.inside(i, l, u):
                    b[i] += factor

    e = int(r == 0)
    extra = min((112 - 8 * e) * b[1], 80 * b[3] + 8 * (1 + e) * min(7 * b[1], b[3]))
    if code == "000":
        extra += 40 * (b[0] + b[2])

    def limited(*args, **kwargs):
        v = low(*args, **kwargs, region=r, octant=j)
        L = args[2]
        c = [sum(L[pos, 810] for pos in core.positions(6, y)) for y in range(6)]
        gain = min(
            Q(max(c) - max(c[1:]), core.S),
            Q(max(c) - c[0], core.S) + Q(88 + 8 * e, 3) * b[1],
        )
        assert v >= extra + gain >= 0
        return v - extra - gain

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


def cases(g):
    for flags, code, r in product(
        ("ELL", "ELS", "ESL", "ESS"), ("000", "001", "110"), (0, 1)
    ):
        if (g, flags, code, r) == ("555T", "ESL", "001", 0):
            continue
        split = r == 0 and (
            (g == "331T" and flags == "ESL")
            or (g == "335T" and flags == "ESL" and code != "110")
            or (g == "555T" and (code != "110" or flags in ("ELL", "ESL")))
        )
        for j in ((0, 2, 4, 6) if split else (-1,)):
            yield flags, code, r, j


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    assert key == "1110Y"
    verifier.start(*map(Path, sys.argv[1:3]))
    paths = set()
    results = []
    for g in ("331T", "335T", "555T"):
        shapes(g)
        block = []
        for flags, code, r, j in cases(g):
            path = here / f"{g}-{flags}-{code[0]}-{r}.gz"
            paths.add(path)
            cert = json.load(gzip.open(path))
            out = compare(g, flags, cert, code, r, j)
            print(g, flags, code, r, j, *out, flush=True)
            block.append(out)
        results += block
        print("tuple", g, len(block), min(v[2] for v in block))
    assert paths == set(here.glob("*.gz")) and len(paths) == 48
    assert len(results) == 113
    print(
        "files",
        len(paths),
        "comparisons",
        len(results),
        "tests",
        sum(v[0] for v in results),
        "double events",
        sum(v[1] for v in results),
        "minimum",
        min(v[-1] for v in results),
    )
    print("PASS")


if __name__ == "__main__":
    run()
