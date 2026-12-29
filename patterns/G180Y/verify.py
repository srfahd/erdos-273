"""Exclude the common digit at 180 in the even half of region 0."""

from fractions import Fraction as Q
from functools import partial
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from G270Y.verify import (
    core,
    verifier,
    grids,
    shapes,
    original,
    key,
    widths,
    ordinary,
    restrict,
    prices,
)
from pairs550.mark import Mark


def compare(g, flags, cert, third):
    assert third in (0, 1)
    branch = Mark(-1, 0, 0, third, -1)
    jobs = {}
    tests = double = 0
    c1 = c3 = Q()
    for row, v in cert:
        if row[0] != "p":
            continue
        pair = core.request(g, row, key, physical=branch)
        z, l, u = pos = tuple(row[1:4])
        cost = prices(*pair, pos, rows=54)
        assert jobs.setdefault(pair, cost) == cost
        tests += 1
        double += pair[1]
        if z == 0:
            n = len(pair[0][0][0])
            assert n == 81 - int(g == "330T")
            factor = Q((n - 72) * v, 24 * 81 * (1000 - row[4]))
            c1 += factor * 112 * core.inside(1, l, u)
            c3 += factor * (88 if n == 81 and l < 3 else 80) * core.inside(3, l, u)
    bonus = min(c1, c3)

    def limited(*args, **kwargs):
        v = restrict(*args, **kwargs, locations={330: "1", 378: "1", 396: "1"})
        assert 0 <= bonus <= v
        L = args[2]
        fees = [sum(L[pos, 336] for pos in core.positions(24, r)) for r in range(24)]
        result = v - bonus - Q(max(fees) - max(fees[4], fees[16]), core.S)
        assert result >= 0
        return result

    assert core.low is original and tests > 0
    core.low = limited
    try:
        margin = core.check(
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
    assert margin > 0
    return tests, double, margin


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    assert key == "1110Y" and core.low is original and core.weights is ordinary
    verifier.start(*map(Path, sys.argv[1:3]))
    results = []
    used = set()
    core.weights = partial(widths, region=-1, octant=-2)
    try:
        for g in grids:
            shapes(g)
            for flags in ("ELL", "ELS", "ESL", "ESS"):
                name = f"{g}-{key}-{flags}.gz"
                path = next(
                    d / name
                    for d in (here, here.parent / "G270Y", here.parent / "digit1110Y")
                    if (d / name).exists()
                )
                used.add(path)
                cert = json.load(gzip.open(path))
                for third in (0, 1):
                    values = compare(g, flags, cert, third)
                    print(g, flags, third, *values, flush=True)
                    results.append(values)
    finally:
        core.weights = ordinary
    local = {p for p in used if p.parent == here}
    assert local == set(here.glob("*.gz")) and len(local) == 6
    assert len(used) == 36 and len(results) == 72
    print(
        "files",
        len(used),
        "new",
        len(local),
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
