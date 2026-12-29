"""Place 336 in region 1 with 330 in 333D-1010Y."""

import gzip
from itertools import product
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "fine70"))
from replay import core, verifier, corrected, shapes, decode, audit

key = "1010Y"
grids = ("333D",)


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    verifier.start(*map(Path, sys.argv[1:3]))
    gaps = []
    widths, files = set(), set()
    tests = special = 0
    for grid, branch, b, c in product(grids, ("H1", "G270"), "LS", "LS"):
        shapes(grid)
        path = here / "out336" / f"{grid}-{key}-E{b}{c}.gz"
        files.add(path)
        assert decode(path) == (grid, key, ("E", b, c))
        cert = json.load(gzip.open(path))
        jobs = {}
        count = 0
        for row, v in cert:
            if row[0] != "p":
                continue
            req, flag = job = core.request(grid, row, key)
            z, l, u = pos = tuple(row[1:4])
            if z < 2:
                n = len(req[0][0])
                assert n == 81
                widths.add((z, l, u, key[:4], req[1], n, True))
            price = corrected(req, flag, branch, pos)
            if z == 1 and l >= 2 and u % 2 == 0:
                assert 336 in price and price[336] >= 0
                price = {**price, 336: 0}
            if job in jobs:
                assert jobs[job] == price
            jobs[job] = price
            count += 1
            special += flag
        gap = core.check(
            grid, key, cert, jobs, verifier.B,
            keep70=True, boost=True, parity112="E", parity352=b, parity448=c,
            inside330=True, tail_grid=True, ninth=1 if branch == "H1" else None,
        )
        assert gap > 0 and count
        gaps.append(gap)
        tests += count
        print(grid, branch, "E" + b + c, count, gap, flush=True)
    for job in sorted(widths):
        audit(*job)
    assert files == set(here.glob("out336/*.gz"))
    print("files", len(files), "tests", tests, "double events", special, "widths", len(widths))
    print("minimum", min(gaps))
    print("PASS")


if __name__ == "__main__":
    run()
