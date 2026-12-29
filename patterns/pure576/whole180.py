"""Exclude region 1 and both small regions for 180 in 333D-1010Y and 555D-1010Y."""

from collections import Counter
from functools import cache
from itertools import product
from math import gcd
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pure576.companions import (
    Q,
    core,
    verifier,
    here,
    key,
    unrestricted,
    entry,
    lengths,
    mean,
    avg,
    ordinary,
    shapes,
)
from pure576.odd180 import Position, Odd, Both
from fine70.replay import corrected


@cache
def widths(level, arm, caps, third, half, octant):
    high, pure = Counter(), Counter()
    qs = [q for q in range(8) if q % (2 ** (level - 1)) == arm]

    def cell(q, y, t):
        a, b, c = lengths(1, q % 4, y, 1, 0, 1, 0, 0)
        a += Q(q % 2 == half and y % 3 == third, 5)
        b += Q((q == 0) + (y == t) + (q == octant), 7)
        excluded = 1 + (q % 4 == 1) + Q(q % 4 == 3, 5)
        return entry((a, b, c), caps, 1, excluded)

    # Evaluate all ninths of 378. Only permutations of the nine rows are discarded.
    matrices = {
        tuple(sorted(tuple(tuple(cell(q, y, t).items()) for q in qs) for y in range(9)))
        for t in range(9)
    }
    assert len(matrices) <= 3
    for data in matrices:
        matrix = [[dict(e) for e in row] for row in data]
        for bits in matrix[0][0]:
            ranked = [sorted([v[bits] for v in row], reverse=True) for row in matrix]
            for a in range(1 if bits is None else level, 5):
                w = 2 ** (4 - max(a, level))
                lo = 0 if bits is None else w // 2
                bands = sorted(mean(row[lo:w]) for row in ranked)
                if bits is None:
                    pure[a, False] = max(pure[a, False], bands[-1])
                    pure[a, True] = max(pure[a, True], avg(bands))
                else:
                    high[a, bits, False] = max(high[a, bits, False], bands[-1])
                    high[a, bits, True] = max(high[a, bits, True], avg(bands[:6]))
    return high, pure


original_low = core.low


def restrict(grid, octant):
    def modified(z, level, arm, orient, caps, n, *args, **kwargs):
        branch = kwargs["physical"]
        assert orient == "1010" and n == 81 and branch.region in (1, 3)
        if not z:
            return ordinary(z, level, arm, orient, caps, n, *args, **kwargs)
        assert z == 1 and kwargs.get("align112")
        half = branch.half if branch.region == 1 else -1
        return widths(level, arm, caps, branch.third, half, octant)

    def restricted(cut, k, L, *args, **kwargs):
        assert (cut, k) == (grid, key)
        charge = original_low(cut, k, L, *args, **kwargs)
        for m in (330, 336, 378, 396):
            assert m in unrestricted and m % 6 == 0
            t = gcd(24, m)
            prices = [sum(L[pos, m] for pos in core.positions(t, r)) for r in range(t)]
            valid = [r for r in range(t) if r % 6 == 4]
            if m == 336 and grid == "333D":
                valid = [
                    r
                    for r in valid
                    if r % 4 == 0 and (octant == -1 or (r // 2 - octant) % 4 == 0)
                ]
            charge -= Q(max(prices) - max(prices[r] for r in valid), core.S)
        assert charge >= 0
        return charge

    core.weights = modified
    core.low = restricted


def cases(grid):
    assert grid in ("333D", "555D")
    for code in ("100", "101"):
        yield code, -1, "plain", Position, "EAA", "10"
    split = (("G270", Position), ("H0", Both), ("G150", Odd))
    if grid == "333D":
        yield "300", -1, "plain", Position, "EAA", "30"
        octants = (0, 2, 4, 6)
    else:
        for method, cls in split:
            yield "300", -1, method, cls, "EAA", "30"
        octants = (-1,)
    for code, q, b, c in product(("110", "111"), octants, "LS", "LS"):
        suffix = "E" + b + c
        for method, cls in split:
            yield code, q, method, cls, suffix, suffix + (str(q % 4) if q >= 0 else "")


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    verifier.start(*map(Path, sys.argv[1:3]))
    jobs = {}
    counts = []
    folder = here / "whole180"
    plan = [
        (grid, code, q, method, cls, suffix, grid + "-" + name)
        for grid in ("333D", "555D")
        for code, q, method, cls, suffix, name in cases(grid)
    ]
    assert {p.stem for p in folder.glob("*.gz")} == {x[-1] for x in plan}
    for grid in ("333D", "555D"):
        shapes(grid)
    try:
        for grid, code, q, method, cls, suffix, name in plan:
            restrict(grid, q)
            cert = json.load(gzip.open(folder / (name + ".gz")))
            branch = cls(-1, *map(int, code))
            prices = {}
            tests = special = 0
            for row, _ in cert:
                if row[0] != "p":
                    continue
                tests += 1
                pos = tuple(row[1:4])
                req, flag = pair = core.request(grid, row, key, physical=branch)
                special += flag
                action = method if pos[0] == 0 and method.startswith("G") else "H0"
                job = (req, flag, action)
                if job not in jobs:
                    jobs[job] = corrected(req, flag, action, pos, vertical=True)
                assert prices.setdefault(pair, jobs[job]) == jobs[job]
            b, c = (None, None) if suffix == "EAA" else suffix[1:]
            margin = core.check(
                grid,
                key,
                cert,
                prices,
                verifier.B,
                keep70=True,
                boost=True,
                parity112="E",
                parity352=b,
                parity448=c,
                physical=branch,
                tail_grid=True,
            )
            assert margin > 0
            print(name, code, q, method, tests, special, margin, flush=True)
            counts.append((tests, special, margin))
    finally:
        core.low = original_low
        core.weights = ordinary
    assert len(counts) == 99 + 29
    print(
        "comparisons",
        len(counts),
        "tests",
        sum(x[0] for x in counts),
        "double events",
        sum(x[1] for x in counts),
        "minimum",
        min(x[2] for x in counts),
    )
    print(
        "price requests",
        len(jobs),
        "sets of refined widths",
        widths.cache_info().misses,
    )
    print("PASS")


if __name__ == "__main__":
    run()
