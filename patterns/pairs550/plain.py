"""Verify the first partition into orientation and parity cells."""

from collections import Counter
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "extend355"))
from confirm import core, verifier, decode, shapes, audit


def residual(grid):
    out = {("1010Y", "E" + u + v) for u, v in product("LS", repeat=2)}
    out.update(("1111", "E" + u + "L") for u in "LS")
    if grid == "550T":
        out.update(("1102", "E" + u + "L") for u in "LS")
        out.update(("1110Y", "E" + u + v) for u, v in product("LS", repeat=2))
    return out


def files(grid):
    assert grid in ("551D", "550T")
    shapes(grid)
    paths = sorted((here / grid).glob("*.gz"))
    counts = Counter()
    for path in paths:
        g, key, args = decode(path)
        assert grid == g
        for seq in product("EFS", "LS", "LS"):
            if all(
                a is None or a == b or (a == "L" and b in "EF")
                for a, b in zip(args, seq)
            ):
                counts[key, "".join(seq)] += 1
    allcells = {
        (k, "".join(t)) for k in verifier.leaves() for t in product("EFS", "LS", "LS")
    }
    assert len(allcells) == 168 and residual(grid) < allcells
    assert counts == Counter(allcells - residual(grid))
    return paths


def run():
    assert set(sys.argv[4:]) <= {"--fast", "--paired"}
    grid = sys.argv[3]
    paths = files(grid)
    verifier.start(*map(Path, sys.argv[1:3]))
    gaps, jobs = {}, {}
    widths = set()
    tests = special = 0
    for path in paths:
        _, key, (a, b, c) = decode(path)
        cert = json.load(gzip.open(path))
        count = 0
        for row, v in cert:
            if row[0] != "p":
                continue
            count += 1
            req, flag = core.request(grid, row, key)
            special += flag
            if (req, flag) not in jobs:
                jobs[req, flag] = core.compute_price((req, flag))
            z, l, u = row[1:4]
            if z < 2:
                widths.add((z, l, u, key[:4], req[1], len(req[0][0]), a == "E"))
        margin = core.check(
            grid,
            key,
            cert,
            jobs,
            verifier.B,
            keep70=True,
            boost=True,
            parity112=a,
            parity352=b,
            parity448=c,
            extra44=grid == "551D",
            tail_grid=True,
        )
        assert margin > 0
        gaps[path.stem] = margin
        tests += count
        print(path.stem, count, margin, flush=True)
    for job in sorted(widths):
        audit(*job)
    print(
        "cells",
        168 - len(residual(grid)),
        "files",
        len(paths),
        "tests",
        tests,
        "double events",
        special,
    )
    print("widths", len(widths), "minimum", min(gaps, key=gaps.get), min(gaps.values()))
    print("PASS")


if __name__ == "__main__":
    run()
