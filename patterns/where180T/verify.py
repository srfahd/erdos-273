"""Restrict 180 on the T tuples, including the 80-row cases."""

from collections import Counter
from dataclasses import dataclass
from functools import cache
from itertools import product
from math import gcd
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from pure576.whole180 import (
    Q,
    core,
    verifier,
    key,
    unrestricted,
    ordinary,
    shapes,
    original_low,
    Position,
    entry,
    lengths,
    mean,
    widths,
)
from fine70.replay import corrected
from fine70.short import price as short


@dataclass(frozen=True)
class Case(Position):
    method: str = "plain"

    def loss(self, z, level, arm, cap, n):
        bands, excess = super().loss(z, level, arm, cap, n)
        assert n in (80, 81) and excess == 0
        if z == 0 and self.method in ("H0", "G150"):
            unit = Q(40 * (n - 72), n * (1000 - cap))
            if (level, arm) in ((2, 1), (3, 1)):
                excess = unit / (2 if level == 2 else 1)
            if self.method == "H0" and (level, arm) == (2, 0):
                excess = unit
        return bands, excess


@cache
def short_widths(level, arm, caps, third, half, octant):
    high, pure = Counter(), Counter()
    qs = [q for q in range(8) if q % (2 ** (level - 1)) == arm]

    def cell(q, y, t):
        a, b, c = lengths(1, q % 4, y, 1, 0, 1, 0, 0)
        a += Q(q % 2 == half and y % 3 == third, 5)
        b += Q((q == 0) + (y == t) + (q == octant), 7)
        excluded = 1 + (q % 4 == 1) + Q(q % 4 == 3, 5)
        return entry((a, b, c), caps, 1, excluded)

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
                retained = sorted([mean(row[lo:w]) for row in ranked] * 9)[1:]
                assert len(retained) == 80
                if bits is None:
                    pure[a, False] = max(pure[a, False], retained[-1])
                    pure[a, True] = max(pure[a, True], mean(retained))
                else:
                    high[a, bits, False] = max(high[a, bits, False], retained[-1])
                    high[a, bits, True] = max(high[a, bits, True], mean(retained[:-27]))
    return high, pure


def modified(z, level, arm, orient, caps, n, *args, **kwargs):
    branch = kwargs["physical"]
    assert orient == "1010" and n in (80, 81) and branch.region in (1, 3)
    if not z:
        return ordinary(z, level, arm, orient, caps, n, *args, **kwargs)
    assert z == 1 and kwargs.get("align112")
    half = branch.half if branch.region == 1 else -1
    f = widths if n == 81 else short_widths
    return f(level, arm, caps, branch.third, half, branch.octant)


def restricted(grid, k, L, *args, **kwargs):
    assert grid.endswith("T") and k == key
    (branch,) = (item for item in args if isinstance(item, Case))
    charge = original_low(grid, k, L, *args, **kwargs)
    for m in (330, 336, 378, 396):
        assert m in unrestricted and m % 6 == 0
        t = gcd(24, m)
        fees = [sum(L[pos, m] for pos in core.positions(t, r)) for r in range(t)]
        valid = [r for r in range(t) if r % 6 == 4]
        if m == 336:
            valid = [
                r
                for r in valid
                if r % 4 == 0
                and (branch.octant == -1 or r % 8 == 2 * branch.octant % 8)
            ]
        charge -= Q(max(fees) - max(fees[r] for r in valid), core.S)
    assert charge >= 0
    return charge


split = ("H0", "G150", "G270")
strings = ("ELL", "ELS", "ESL", "ESS")


tuples = ("330T", "331T", "333T", "335T", "551T", "553T", "555T")


def cases():
    for g in tuples:
        for code in ("100", "101"):
            yield g, code, "EAA", "plain", -1, g + "-10"
        if g[0] == "3":
            yield g, "300", "EAA", "plain", -1, g + "-30"
        else:
            for suffix, m in product(strings if g == "555T" else ("ELA", "ESA"), split):
                yield g, "300", suffix, m, -1, g + "-30-" + suffix
        if g in ("333T", "555T"):
            continue
        for code, suffix, m in product(("110", "111"), strings, split):
            extra = "-F" if g == "331T" and m == "G150" and suffix != "ELL" else ""
            yield g, code, suffix, m, -1, g + "-11-" + suffix + extra


@cache
def price(pair, action):
    req, flag = pair
    if action == "plain":
        return core.compute_price(pair)
    if len(req[0][0]) == 80:
        return short(req, flag, action, (0, 1, 0))
    assert len(req[0][0]) == 81
    return corrected(req, flag, action, (0, 1, 0), vertical=True)


def check(grid, code, suffix, method, q, path):
    assert q == -1
    branch = Case(q, *map(int, code), method)
    cert = json.load(gzip.open(path))
    jobs = {}
    tests = special = 0
    for row, _ in cert:
        if row[0] != "p":
            continue
        tests += 1
        pair = core.request(grid, row, key, physical=branch)
        special += pair[1]
        z = row[1]
        if z < 2:
            assert len(pair[0][0][0]) == 81 - int(grid[2] == str(z))
        action = method if z == 0 and method.startswith("G") else "plain"
        value = price(pair, action)
        assert jobs.setdefault(pair, value) == value
    b, c = (None if x == "A" else x for x in suffix[1:])
    margin = core.check(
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
        physical=branch,
        tail_grid=True,
    )
    assert tests > 0 and margin > 0
    return tests, special, margin


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    verifier.start(*map(Path, sys.argv[1:3]))
    for g in sorted({c[0] for c in cases()}):
        shapes(g)
    folder = here / "weights"
    names = {x[-1] for x in cases()}
    assert {p.stem for p in folder.glob("*.gz")} == names
    counts = []
    try:
        core.weights = modified
        core.low = restricted
        for grid, code, suffix, method, q, name in cases():
            row = check(grid, code, suffix, method, q, folder / (name + ".gz"))
            print(grid, code, suffix, method, q, *row, flush=True)
            counts.append(row)
    finally:
        core.low = original_low
        core.weights = ordinary
    print(
        "files",
        len(names),
        "comparisons",
        len(counts),
        "tests",
        sum(x[0] for x in counts),
        "double events",
        sum(x[1] for x in counts),
        "minimum",
        min(x[2] for x in counts),
    )
    print("PASS")


if __name__ == "__main__":
    run()
