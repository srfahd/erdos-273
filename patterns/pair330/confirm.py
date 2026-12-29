"""Force the two mixed labels 330 and 396 into region 1 in 1010Y."""

import gzip
from itertools import product
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "extend355"))
from confirm import core, verifier, shapes, decode, audit

key = "1010Y"
grids = ("333D", "555D", "330T", "331T", "333T", "335T", "551T", "553T", "555T")


def plan(grid):
    return {"330T": "333T", "335T": "333T", "553T": "555T"}.get(grid, grid)


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    verifier.start(*map(Path, sys.argv[1:3]))
    gaps = {330: [], 396: []}
    widths, files = set(), set()
    tests = special = 0
    jobs = {}
    for grid in grids:
        shapes(grid)
        for m in ((330, 396) if grid.endswith("D") else (330,)):
            assert m in core.mixed
            for b, c in product("LS", repeat=2):
                suffix = "E" + b + c
                source = plan(grid)
                path = here / f"N{m}" / f"{source}-{key}-{suffix}.gz"
                files.add(path)
                assert decode(path) == (source, key, ("E", b, c))
                cert = json.load(gzip.open(path))
                count = 0
                for row, v in cert:
                    if row[0] != "p":
                        continue
                    req, flag = job = core.request(grid, row, key)
                    z, l, u = row[1:4]
                    if z < 2:
                        n = len(req[0][0])
                        assert n == 81 - (str(z) == grid[2])
                        widths.add((z, l, u, key[:4], req[1], n, True))
                    if job not in jobs:
                        jobs[job] = core.compute_price(job)
                    count += 1
                    special += flag
                gap = core.check(
                    grid,
                    key,
                    cert,
                    jobs,
                    verifier.B,
                    keep70=True,
                    boost=True,
                    parity112="E",
                    parity352=b,
                    parity448=c,
                    tail_grid=True,
                    outside330=m == 330,
                    location396="N" if m == 396 else None,
                )
                assert gap > 0 and count
                gaps[m].append(gap)
                tests += count
                print(grid, m, source, suffix, count, gap, flush=True)
    for job in sorted(widths):
        audit(*job)
    assert files == set(here.glob("N*/*.gz"))
    print("files", len(files), "comparisons", sum(map(len, gaps.values())))
    print("tests", tests, "double events", special, "jobs", len(jobs), "widths", len(widths))
    for m in gaps:
        print("minimum", m, min(gaps[m]))
    print("PASS")


if __name__ == "__main__":
    run()
