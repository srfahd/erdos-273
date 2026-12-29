"""Shorten the two targets on odd q when 100 occupies their common digit."""

import gzip
import json
import sys
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "fine70"))
from replay import core, verifier, virtual, independent, mixed, decode, shapes, audit

grids = ("330T", "331T", "333D", "333T", "335T", "551T", "553T", "555D", "555T")
key = "1010Y"


@cache
def both(req):
    # This endpoint uses the ordinary (unbundled) calculation.
    assert mixed[70] == (1, 0, 1, 1, 0) and mixed[210] == (1, 1, 1, 1, 0)
    labels = {**mixed, 70: (1, 0, 2, 1, 0), 210: (1, 1, 2, 1, 0)}
    if "--fast" not in sys.argv:
        return independent(req, labels)
    from all270 import signed

    original = signed.mixed
    assert original == mixed
    try:
        signed.mixed = labels
        price = signed.task(req)
    finally:
        signed.mixed = original
    if "--cross" in sys.argv:
        assert price == independent(req, labels)
    return price


def prices(req, flag, pos, use150):
    ordinary = core.compute_price((req, flag))
    z, l, u = pos
    if z > 1:
        return ordinary
    assert not flag or z == 1
    qs = [q for q in range(4) if q % (2 ** (l - 1)) == u]
    # Nominal length, in thousandths, before the term for 270.
    floor = min(
        208
        + 240 * (z == 0)
        + 200 * (q == 1)
        + 40 * (q % 2)
        + 200 * (z == 0 and q % 2 == 0)
        for q in qs
    )
    if req[1][0] > floor:
        return ordinary
    k = int(all(q % 2 for q in qs)) + int(z == 0 and use150)
    if not k:
        return ordinary
    other = both(req) if z == 1 else virtual(req, "G150")
    assert ordinary.keys() == other.keys()
    return {m: ((4 - k) * v + k * other[m] + 3) // 4 for m, v in ordinary.items()}


def plan(grid):
    seen = Counter()
    for path in sorted(here.glob("*.gz")):
        base, code, flags = decode(path)
        assert code == key
        source = grid[0] * 3 + "T"
        if flags[0] == "E" and grid in ("331T", "333D", "551T", "555D"):
            source = grid
        if base != source:
            continue
        for seq in product("EFS", "LS", "LS"):
            if all(a is None or a == b for a, b in zip(flags, seq)):
                seen[seq] += 1
        if grid == "333T" and flags[:2] == ("E", "S"):
            yield path, flags, "H1"
            yield path, flags, "distinct"
        else:
            yield path, flags, "basic"
    assert seen == Counter(product("EFS", "LS", "LS"))


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    verifier.start(*map(Path, sys.argv[1:3]))
    gaps = []
    files = set()
    widths = set()
    tests = special = 0
    for g in grids:
        shapes(g)
        for path, flags, branch in plan(g):
            cert = json.load(gzip.open(path))
            files.add(path)
            jobs = {}
            count = 0
            for row, v in cert:
                if row[0] != "p":
                    continue
                count += 1
                req, flag = job = core.request(g, row, key)
                special += flag
                z, l, u = row[1:4]
                if z < 2:
                    n = len(req[0][0])
                    assert n == 81 - (str(z) == g[2])
                    widths.add((z, l, u, key[:4], req[1], n, flags[0] == "E"))
                cost = prices(req, flag, (z, l, u), branch == "distinct")
                if job in jobs:
                    assert jobs[job] == cost
                jobs[job] = cost
            margin = core.check(
                g,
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
            assert margin > 0 and count
            gaps.append(margin)
            tests += count
            print(g, path.stem, branch, count, margin, flush=True)
    for job in sorted(widths):
        audit(*job)
    assert files == set(here.glob("*.gz"))
    print("cells", 12 * len(grids), "files", len(files), "comparisons", len(gaps))
    print(
        "tests",
        tests,
        "double events",
        special,
        "widths",
        len(widths),
        "minimum",
        min(gaps),
    )
    print("PASS")


if __name__ == "__main__":
    run()
