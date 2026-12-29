"""Place 336 in the half of 28 in region 1 in the eight other tuples at 1010Y."""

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
grids = ("330T", "331T", "333T", "335T", "551T", "553T", "555D", "555T")


def plan(grid, b, c):
    source = "333T" if grid == "335T" else grid
    split = grid in ("331T", "333T", "335T", "555T")
    cases = ("013", "5") if source == "333T" and c == "L" else ("0135",)
    assert "".join(cases) == "0135"
    for mask in cases:
        for branch in (("H1", "G270") if split else ("plain",)):
            path = here / mask / f"{source}-{key}-E{b}{c}.gz"
            assert decode(path) == (source, key, ("E", b, c))
            yield path, mask, branch


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    verifier.start(*map(Path, sys.argv[1:3]))
    gaps = []
    widths, files = set(), set()
    tests = special = 0
    for grid in grids:
        shapes(grid)
        for b, c in product("LS", repeat=2):
            for path, mask, branch in plan(grid, b, c):
                files.add(path)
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
                        assert n == 81 - (str(z) == grid[2])
                        widths.add((z, l, u, key[:4], req[1], n, True))
                    if branch == "plain":
                        price = core.compute_price(job)
                    else:
                        assert grid[2] in "135"
                        price = corrected(req, flag, branch, pos)
                    if str(z) not in mask or (z == 1 and l >= 2 and u % 2 == 0):
                        assert price[336] >= 0
                        price = {**price, 336: 0}
                    if z != 1:
                        assert price[378] >= 0 and price[396] >= 0
                        price = {**price, 378: 0, 396: 0}
                    if job in jobs:
                        assert jobs[job] == price
                    jobs[job] = price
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
                    inside330=True,
                    ninth=1 if branch == "H1" else None,
                )
                assert gap > 0 and count
                gaps.append(gap)
                tests += count
                print(grid, path.stem, mask, branch, count, gap, flush=True)
    for job in sorted(widths):
        audit(*job)
    assert files == set(here.glob("*/*.gz"))
    print("files", len(files), "comparisons", len(gaps))
    print("tests", tests, "double events", special, "widths", len(widths))
    print("minimum", min(gaps))
    print("PASS")


if __name__ == "__main__":
    run()
