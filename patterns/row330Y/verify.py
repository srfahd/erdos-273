"""Check the two regions of 750 and all three codes of 180 with one missing row in region 0."""

from fractions import Fraction as Q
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
    key,
    low,
    Placement,
    ordinary,
    fees,
    region0,
    region1,
    partial,
)

from away750Y.verify import region1 as marked1, Placement as RegionOne


def widths(z, l, u, orientation, caps, n, *args, octant, **kwargs):
    b = kwargs["physical"]
    assert orientation == "1110" and kwargs["align112"] and n == 80 + z
    if not z:
        return region0(l, u, caps, n, b.region, b.third, int(isinstance(b, RegionOne)))
    if isinstance(b, RegionOne):
        assert octant == -1
        return marked1(l, u, caps, n, b.region, -1)
    return region1(l, u, caps, n, b.region, octant)


def compare(g, flags, cert, reg, t, r, j):
    branch = (
        Placement(-1, reg, reg, t, -1, -1, r)
        if r == 0
        else RegionOne(-1, reg, reg, t, -1, -1, -1)
    )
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
            assert n == 80 + z
        if z == 0:
            factor = Q(8 * v, 24 * 81 * (1000 - row[4]))
            if reg == t == 0:
                extra = 40 * factor * (core.inside(0, l, u) + core.inside(2, l, u))
                c1 += extra
                c3 += extra
            c1 += factor * (112 - 8 * (r == 0)) * core.inside(1, l, u)
            c3 += factor * (88 + 8 * (r == 0) if l < 3 else 80) * core.inside(3, l, u)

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
    finally:
        core.low = original
        core.weights = ordinary
    assert m > 0
    return tests, double, m


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    verifier.start(*map(Path, sys.argv[1:3]))
    shapes("330T")
    paths = set()
    results = []
    for flags, code, r in product(
        ("ELL", "ELS", "ESL", "ESS"), ("000", "001", "110"), (0, 1)
    ):
        path = here / f"{flags}-{code}-{r}.gz"
        cert = json.load(gzip.open(path))
        ans = compare("330T", flags, cert, int(code[0]), int(code[2]), r, -1)
        print(flags, code, r, *ans, flush=True)
        results.append(ans)
        paths.add(path)
    assert paths == set(here.glob("*.gz")) and len(paths) == 24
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
