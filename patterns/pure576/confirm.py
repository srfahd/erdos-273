"""Two compulsory classes on the original even parity."""

import gzip, json, sys
from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "fine70"))
from replay import core, verifier, decode, shapes, audit, corrected
from short import price as short_price

targets = (432, 576)
grids = ("330T", "331T", "333D", "333T", "335T", "551T", "553T", "555D", "555T")
scale = 10**15
N = 256 * 243


def compare(grid, path, widths, branch="plain"):
    jobs = {}
    gain = Q()
    source, key, (a, b, c) = decode(path)
    cert = json.load(gzip.open(path))
    W = Counter()
    L = Counter()
    count = special = 0
    for row, v in cert:
        if row[0] != "p":
            continue
        z, l, u = pos = tuple(row[1:4])
        W[z] += v
        count += 1
        req, flag = job = core.request(grid, row, key)
        special += flag
        if branch != "plain":
            assert key == "1010Y" and a == "E" and branch in ("H1", "G270")
        cost = (short_price if grid[2] == "0" else corrected)(
            req, flag, "G270" if branch == "G270" else "H1", pos
        )
        if job in jobs:
            assert jobs[job] == cost
        jobs[job] = cost
        if branch == "H1" and z == 0 and (l, u) in ((2, 1), (3, 1)):
            rows = len(req[0][0])
            gain += v * Q(40 * (rows - 72), 24 * 81 * (1000 - req[1][0]))
        shape, fees = core.geometry(grid, z, l, u)
        factor = Q(1)
        if z < 2:
            args = (z, l, u, key[:4], req[1], len(shape[0]))
            widths.add((*args, a == "E"))
            _, pure = core.weights(*args, keep70=True, boost=True, align112=a == "E")
            factor = pure[4, False]
        for m in targets:
            assert m % 144 == 0 and m % 16 == 0
            L[m, pos] += v * fees[m] * factor / core.S
    weight = sum(W.values())
    assert weight > 0
    try:
        gap = core.check(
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
    except AssertionError as error:
        ((failed, value),) = error.args
        assert failed == key and value <= 0
        gap = value * scale // weight
    margins = []
    for m in targets:
        scores = [sum(L[m, p] for p in core.positions(24, r)) for r in range(24)]
        gross = Q(gap * weight, scale) + max(scores) + gain
        large = max(scores[::2])
        cost = max(W[3], W[5])
        margins.extend([(gross - large) * scale // weight, -((-N * gross) // cost)])
    return count, special, gap, *margins


def plans(grid):
    seen = Counter()
    common = grid[0] * 3 + "T"
    entries = {}
    if grid.endswith("D"):
        # Independent re-evaluation of the surviving orientation keys.
        folder = here.parent / "bothD" / grid
        for path in folder.glob(grid + "-1010Y-[FS]*.gz"):
            entries[path] = ("plain",)
        for path in (here / "w").glob(grid + "-*.gz"):
            entries[path] = ("H1", "G270") if "-1010Y-ES" in path.stem else ("plain",)
    else:
        for a in "FS":
            entries[here.parent / "mark100" / (common + "-1010Y-" + a + ".gz")] = (
                "plain",
            )
        if grid[2] == "1":
            entries[here / "w" / (grid + "-1010Y-E.gz")] = (
                ("H1", "G270") if grid == "331T" else ("plain",)
            )
        else:
            entries[here / "w" / (common + "-1010Y-EL.gz")] = ("plain",)
            entries[here / "w" / (common + "-1010Y-ES.gz")] = ("H1", "G270")
    for path, branches in sorted(entries.items()):
        _, key, flags = decode(path)
        assert branches == ("plain",) or (
            branches == ("H1", "G270") and key == "1010Y" and flags[0] == "E"
        )
        for seq in product("EFS", "LS", "LS"):
            if all(a is None or a == b for a, b in zip(flags, seq)):
                seen[key, seq] += 1
        for branch in branches:
            yield path, branch
    expected = Counter()
    keys = (
        ("0102", "0112", "1002", "1102", "1011", "1110Y", "1010Y")
        if grid.endswith("D")
        else ("1010Y",)
    )
    for k in keys:
        parities = "E" if k in ("1002", "1102", "1011", "1110Y") else "EFS"
        expected.update((k, seq) for seq in product(parities, "LS", "LS"))
    assert seen == expected


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    verifier.start(*map(Path, sys.argv[1:3]))
    tests = special = 0
    files = set()
    widths = set()
    collected = []
    print(
        "grid file branch tests special initial margin432 points432 margin576 points576"
    )
    for grid in grids:
        shapes(grid)
        for path, branch in plans(grid):
            row = compare(grid, path, widths, branch)
            print(grid, path.stem, branch, *row, flush=True)
            assert min(row[3:]) > 0
            assert row[4] >= 97 and row[6] >= 61
            if grid.endswith("D"):
                assert row[4] >= 109 and row[6] >= 73
            tests += row[0]
            special += row[1]
            files.add(path)
            collected.append(row[3:])
    assert {p for p in files if p.parent == here / "w"} == set(
        (here / "w").glob("*.gz")
    )
    print(
        "files",
        len(files),
        "comparisons",
        len(collected),
        "tests",
        tests,
        "special",
        special,
    )
    print("minima", *map(min, zip(*collected)))
    print("sets of widths", len(widths), "with aligned 112", sum(w[-1] for w in widths))
    for job in sorted(widths):
        audit(*job)
    print("PASS")


if __name__ == "__main__":
    run()
