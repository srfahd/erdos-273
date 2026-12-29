"""On the 010 and 011 triples, exclude 270 on the small parity."""

import gzip
import json
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from extend355.confirm import core, verifier, shapes

tuples = ("330T", "331T", "333D", "333T", "335T", "551T", "553T", "555D", "555T")


def check(g, k, cert):
    assert k in ("0103", "0113")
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
    margins = []
    for b, c in product("LS", repeat=2):
        m = core.check(
            g,
            k,
            cert,
            jobs,
            verifier.B,
            keep70=True,
            boost=True,
            parity112="L",
            parity352=b,
            parity448=c,
            tail_grid=True,
        )
        assert m > 0
        margins.append(m)
    return tests, double, *margins


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    verifier.start(*map(Path, sys.argv[1:3]))
    paths = set()
    results = []
    for grid in tuples:
        shapes(grid)
        for k in ("0103", "0113"):
            path = here / f"{grid}-{k}.gz"
            paths.add(path)
            out = check(grid, k, json.load(gzip.open(path)))
            results.append(out)
            print(grid, k, *out, flush=True)
    assert paths == set(here.glob("*.gz")) and len(results) == len(paths) == 18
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
