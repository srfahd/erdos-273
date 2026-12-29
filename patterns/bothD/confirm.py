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

direct = {"0002", "0012", "1010N", "1013", "1110N", "1113"}
half = {"1002", "1010Y", "1011", "1102", "1110Y"}


def cells():
    assert set(verifier.leaves()) == direct | half | {"0102", "0112", "1111"}
    for k in ("0102", "0112"):
        for t in product("S", "LS", "LS"):
            yield k, "".join(t)
    for k in direct | half:
        for t in product("EFS" if k in direct else "FS", "LS", "LS"):
            yield k, "".join(t)


def files(grid, directory, expected):
    shapes(grid)
    paths = sorted((directory / grid).glob("*.gz"))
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
    assert counts == Counter(expected)
    return paths


def run(directory=here, partition=None):
    assert set(sys.argv[4:]) <= {"--fast", "--paired"}
    grid = sys.argv[3]
    if partition is None:
        assert grid in ("333D", "555D")
        expected = list(cells())
    else:
        expected = list(partition(grid))
    paths = files(grid, directory, expected)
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
            extra44=grid[2] != "0",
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
        len(expected),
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
