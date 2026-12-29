"""Physical comparisons for 180 in 1010Y on the seven T grids."""

import gzip, json
from dataclasses import dataclass
from functools import cache
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from pure576 import first as base
from outside180T.verify import short_widths

core, Q = base.core, base.Q


@dataclass(frozen=True)
class Mark(base.Case):
    @cache
    def loss(self, z, level, arm, cap, n):
        bands, excess = super().loss(z, level, arm, cap, n)
        if z:
            return bands, excess
        qs = [q for q in range(8) if q % (2 ** (level - 1)) == arm]
        relevant = sum((q % 4 == 1 if self.half else q % 2 == 0) for q in qs)
        unit = n * len(qs) * (1000 - cap)
        rate = 48 + 40 * self.half
        assert excess == Q((n - 72) * relevant * rate, unit)
        if self.method == "plain":
            return bands, excess
        assert n == 81
        if self.half:
            assert self.method == "D1"
            if {1, 3} <= set(qs):
                excess *= 2
        elif self.method == "T0":
            excess += Q((n - 63) * relevant * 40, unit)
        else:
            assert self.method in ("Y1", "GYY1", "GTY1")
            count = sum(q % 4 == 1 for q in qs)
            excess += Q((n - 72) * count * 40, unit)
        return bands, excess


def widths(z, level, arm, orient, caps, n, *args, **kwargs):
    branch = kwargs["physical"]
    assert orient == "1010" and branch.region == branch.third == 0
    assert n in (80, 81) and kwargs.get("align112")
    if z == 0:
        return base.ordinary(z, level, arm, orient, caps, n, *args, **kwargs)
    assert z == 1
    return (base.new_widths if n == 81 else short_widths)(
        level, arm, caps, branch.marked, None
    )


def evaluate(grid, branch, flags, path):
    cert = json.load(gzip.open(path))
    jobs = {}
    tests = special = 0
    for row, _ in cert:
        if row[0] != "p":
            continue
        z, l, u = row[1:4]
        req, flag = pair = core.request(grid, row, base.key, physical=branch)
        tests += 1
        special += flag
        sixths = 0
        if z == 0 and branch.method in ("GTY1", "GYY1"):
            assert len(req[0][0]) == 81 and branch.half == 0
            if branch.method == "GYY1":
                sixths = 1
            elif l >= 2 and u % 2 == 0:
                sixths = 3
        cost = base.price(pair, sixths, False)
        assert jobs.setdefault(pair, cost) == cost
    margin = core.check(
        grid,
        base.key,
        cert,
        jobs,
        base.verifier.B,
        keep70=True,
        boost=True,
        parity112="E",
        parity352=flags[1],
        parity448=flags[2],
        physical=branch,
        tail_grid=True,
    )
    assert tests and margin > 0
    return tests, special, margin


def plan(grid, half):
    if half:
        return ("plain",) if grid in ("330T", "553T") else ("D1",)
    if grid == "333T":
        return ("T0", "GTY1", "GYY1")
    if grid == "555T":
        return ("T0", "Y1")
    return ("plain",)


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    base.verifier.start(*map(Path, sys.argv[1:3]))
    grids = ("330T", "331T", "333T", "335T", "551T", "553T", "555T")
    original = base.grid, core.weights, core.low
    paths, results = set(), []
    try:
        core.weights, core.low = widths, base.restrict
        for grid in grids:
            base.grid = grid
            base.shapes(grid)
            for half in (0, 1):
                for method, b, c, q in product(
                    plan(grid, half), "LS", "LS", range(0, 8, 2)
                ):
                    flags = "E" + b + c
                    branch = Mark(-1, 0, half, 0, method, q)
                    name = f"{grid}-0{half}0-{method}-{flags}"
                    path = here / (name + ".gz")
                    paths.add(path)
                    row = evaluate(grid, branch, flags, path)
                    print(name, q, *row, flush=True)
                    results.append(row)
    finally:
        base.grid, core.weights, core.low = original
    assert paths == set(here.glob("*.gz")) and len(paths) == 68 and len(results) == 272
    print(
        "comparisons",
        len(results),
        "tests",
        sum(x[0] for x in results),
        "double events",
        sum(x[1] for x in results),
    )
    print("minimum", min(x[2] for x in results))
    print("PASS")


if __name__ == "__main__":
    run()
