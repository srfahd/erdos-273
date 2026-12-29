"""Re-use archived 1010Y vectors for compulsory placements at 378 and 336."""

from collections import Counter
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
grids = ("330T", "331T", "333D", "333T", "335T", "551T", "553T", "555D", "555T")


def vectors(grid, target):
    base = grid if grid.endswith("D") or grid[2] == "1" else grid[0] * 3 + "T"
    seen = Counter()
    for path in sorted((here.parent / "pure576" / "w").glob(base + "-1010Y-E*.gz")):
        source, code, flags = decode(path)
        assert base == source and code == key and flags[0] == "E"
        for seq in product("E", "LS", "LS"):
            if all(a is None or a == b for a, b in zip(flags, seq)):
                seen[seq] += 1
        if grid in ("333T", "553T") and flags[1] == "S":
            assert target == 378 and flags[2] is None
            yield path, flags, "H1"
            yield path, flags, "G270"
        else:
            yield path, flags, "plain"
    assert seen == Counter(product("E", "LS", "LS"))


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    verifier.start(*map(Path, sys.argv[1:3]))
    gaps = {378: [], 336: []}
    widths, files = set(), set()
    tests = special = 0
    for target in gaps:
        assert target % 6 == 0 and target in core.mixed
        for grid in grids if target == 378 else ("555D",):
            shapes(grid)
            for path, flags, branch in vectors(grid, target):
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
                        assert grid in ("333T", "553T") and branch in ("H1", "G270")
                        price = corrected(req, flag, branch, pos)
                    if z == 1:
                        assert price[target] >= 0
                        price = {**price, target: 0}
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
                    parity112=flags[0],
                    parity352=flags[1],
                    parity448=flags[2],
                    tail_grid=True,
                    ninth=1 if branch == "H1" else None,
                )
                assert gap > 0 and count
                gaps[target].append(gap)
                tests += count
                print(grid, target, path.stem, branch, count, gap, flush=True)
    for job in sorted(widths):
        audit(*job)
    print("files", len(files), "comparisons", sum(map(len, gaps.values())))
    print("tests", tests, "double events", special, "widths", len(widths))
    for m in gaps:
        print("minimum", m, min(gaps[m]))
    print("PASS")


if __name__ == "__main__":
    run()
