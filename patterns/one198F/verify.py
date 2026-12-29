"""On the 010 and 011 triples, put 198 in region 1."""

import gzip
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from small270F.verify import core, verifier, shapes, tuples

keys = ("0100N", "0101N", "0110N", "0111N")


def check(g, k, cert):
    assert k in keys
    jobs = {}
    tests = double = 0
    for row, v in cert:
        if row[0] != "p":
            continue
        pair = core.request(g, row, k)
        if pair not in jobs:
            jobs[pair] = core.compute_price(pair)
        tests += 1
        double += pair[1]
    m = core.check(
        g,
        k,
        cert,
        jobs,
        verifier.B,
        keep70=True,
        boost=True,
        parity112="L",
        tail_grid=True,
    )
    assert tests > 0 and m > 0
    return tests, double, m


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    verifier.start(*map(Path, sys.argv[1:3]))
    paths = set()
    results = []
    for grid in tuples:
        shapes(grid)
        for k in keys:
            path = here / f"{grid}-{k}.gz"
            paths.add(path)
            out = check(grid, k, json.load(gzip.open(path)))
            results.append(out)
            print(grid, k, *out, flush=True)
    assert paths == set(here.glob("*.gz")) and len(results) == len(paths) == 36
    print(
        "files",
        len(paths),
        "comparisons",
        sum(len(v) - 2 for v in results),
        "tests",
        sum(v[0] for v in results),
        "double events",
        sum(v[1] for v in results),
        "minimum",
        min(min(v[2:]) for v in results),
    )
    print("PASS")


if __name__ == "__main__":
    run()
