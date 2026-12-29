"""Exclude 1011 with 198 in region 1 on seven tuples."""

from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from bothD.confirm import core, verifier, files, audit, decode

ordinary = core.low


def restrict(grid, key, L, *args, **kwargs):
    assert key == "1011" and 198 in core.mixed and 198 not in core.retained(grid)
    charge = ordinary(grid, key, L, *args, **kwargs)
    fees = [sum(L[pos, 198] for pos in core.positions(6, r)) for r in range(6)]
    assert [r for r in range(6) if 3 * (r % 2) + r % 3 == 1] == [4]
    return charge - Q(max(fees) - fees[4], core.S)


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    verifier.start(*map(Path, sys.argv[1:3]))
    core.low = restrict
    expected = [("1011", "E" + b + c) for b, c in product("LS", repeat=2)]
    grids = ("333D", "555D", "330T", "331T", "335T", "551T", "553T")
    jobs, widths, margins = {}, set(), []
    tests = double = 0
    for g in grids:
        for path in files(g, here, expected):
            _, k, (a, b, c) = decode(path)
            assert k == "1011" and a == "E"
            cert = json.load(gzip.open(path))
            count = 0
            for row, v in cert:
                if row[0] != "p":
                    continue
                count += 1
                pair = core.request(g, row, k)
                req, flag = pair
                if pair not in jobs:
                    jobs[pair] = core.compute_price(pair)
                double += flag
                z, l, u = row[1:4]
                if z < 2:
                    widths.add((z, l, u, k, req[1], len(req[0][0]), True))
            margin = core.check(
                g,
                k,
                cert,
                jobs,
                verifier.B,
                keep70=True,
                boost=True,
                parity112=a,
                parity352=b,
                parity448=c,
                tail_grid=True,
            )
            assert count > 0 and margin > 0
            tests += count
            margins.append(margin)
            print(path.stem, count, margin, flush=True)
    for job in sorted(widths):
        audit(*job)
    print(
        "cells",
        len(grids) * len(expected),
        "files",
        len(margins),
        "tests",
        tests,
        "double events",
        double,
    )
    print("widths", len(widths), "minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    run()
