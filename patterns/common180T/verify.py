"""Check the 011-G branch with an optional marked column at 400."""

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
from pure576 import first as base
from pure576.companions import Q, mean, entry, lengths
from fine70.replay import virtual

core = base.core
key = base.key


@dataclass(frozen=True)
class Case(base.Case):
    zone: str = "0135"
    column: int = -1
    side: int = -1

    def extra(self, z, q, y):
        return (
            super().extra(z, q, y) + 8 * (self.zone == str(z)) + 40 * (q == self.column)
        )


@cache
def physical_widths(z, level, arm, caps, n, branch):
    octant, column, side = branch.marked, branch.column, branch.side
    assert n in (80, 81)
    if z == 1 and n == 81 and side < 0 and branch.octant < 0:
        return base.new_widths(level, arm, caps, octant, column)
    qs = [q for q in range(8) if q % 2 ** (level - 1) == arm]

    def physical(q, y, t):
        a, b, c = lengths(z, q % 4, y, 1, 0, 1, 0, 0)
        a += Q(branch.extra(z, q, y), 1000)
        b += Q((q == 0) + z * ((y == t) + (q == octant)), 7) + Q(q % 2 == side, 49)
        outside = (
            2 - z + (q % 4 == 1) + (z == 0 and q % 2 == 0) + Q(z == 1 and q % 4 == 3, 5)
        )
        return entry((a, b, c), caps, z, outside)

    high, pure = Counter(), Counter()
    for t in range(1 + z):
        matrix = [[physical(q, y, t) for q in qs] for y in range(9)]
        for bits in matrix[0][0]:
            rows = [sorted((e[bits] for e in row), reverse=True) for row in matrix]
            for a in range(1 if bits is None else level, 5):
                w = 2 ** (4 - max(a, level))
                lo = 0 if bits is None else w // 2
                bands = sorted([mean(row[lo:w]) for row in rows] * 9)[81 - n :]
                if bits is None:
                    pure[a, False] = max(pure[a, False], bands[-1])
                    pure[a, True] = max(pure[a, True], mean(bands))
                else:
                    high[a, bits, False] = max(high[a, bits, False], bands[-1])
                    high[a, bits, True] = max(high[a, bits, True], mean(bands[:-27]))
    return high, pure


def widths(z, level, arm, orient, caps, n, *args, **kwargs):
    branch = kwargs["physical"]
    assert orient == "1010" and n in (80, 81) and kwargs["align112"]
    if z == 0 and branch.side < 0:
        return base.ordinary(z, level, arm, orient, caps, n, *args, **kwargs)
    assert z in (0, 1) and branch.zone in ("0", "135", "0135")
    return physical_widths(z, level, arm, caps, n, branch)


def restrict(grid, k, L, *args, **kwargs):
    (branch,) = (item for item in args if isinstance(item, Case))
    charge = base.restrict(grid, k, L, *args, **kwargs)
    for m in (196, 400, 750):
        assert m in base.unrestricted
        t = gcd(24, m)
        fees = [sum(L[pos, m] for pos in core.positions(t, r)) for r in range(t)]
        if m == 196:
            assert t == 4
            if branch.side == -1:
                continue
            best = max(fees[1::2]) if branch.side == -2 else fees[2 * branch.side]
        elif m == 750:
            assert t == 6
            best = max(
                fees[r] for r in range(6) if str(3 * (r % 2) + r % 3) in branch.zone
            )
        else:
            assert t == 8
            col = branch.column
            if col == -1:
                continue
            best = max(fees[1::2]) if col == -2 else fees[2 * col % 8]
        charge -= Q(max(fees) - best, core.S)
    assert charge >= 0
    return charge


@cache
def price(pair, removed):
    req, flag = pair
    if not removed:
        return base.price(pair, 0, False)
    n = len(req[0][0])
    assert n in (80, 81) and not flag and removed in (9, 36)
    if n == 81:
        return base.price(pair, removed // 9, False)
    original = core.compute_price(pair)
    deep = virtual(req, "G270")
    r = removed - 1
    assert deep.keys() == original.keys()
    return {m: ((53 - r) * v + r * deep[m] + 52) // 53 for m, v in original.items()}


def evaluate(grid, branch, flags, path):
    assert branch.marked in (0, 2, 4, 6)
    assert branch.column in range(-2, 8)
    cert = json.load(gzip.open(path))
    jobs = {}
    tests = special = weight = 0
    for row, v in cert:
        if row[0] != "p":
            continue
        z, l, u = row[1:4]
        req, flag = pair = core.request(grid, row, key, physical=branch)
        tests += 1
        special += flag
        weight += v
        removed = 0
        if z == 0:
            removed = 36 if l >= 2 and u % 2 == 1 else 9
        if z < 2 and branch.method == "G":
            assert branch.loss(z, l, u, req[1][0], len(req[0][0]))[1] == 0
        cost = price(pair, removed)
        assert jobs.setdefault(pair, cost) == cost
    margin = core.check(
        grid,
        key,
        cert,
        jobs,
        base.verifier.B,
        keep70=True,
        boost=True,
        parity112="E",
        parity352=flags[1],
        parity448=flags[2],
        physical=branch,
        tail_grid=True,
    )
    assert weight and margin > 0
    return tests, special, margin


def plan(grid):
    for b, c in product("LS", repeat=2):
        flags = "E" + b + c
        if grid in ("330T", "553T", "551T"):
            zones = ("0", "135") if flags == "ESL" and grid != "330T" else ("0135",)
            for zone in zones:
                yield flags, zone, -1, -1
        else:
            assert grid in ("331T", "335T")
            yield flags, "135", -1, -1
            for col in (-2, *range(8)):
                sides = (-2, 0, 1) if flags == "ESS" and col in (1, 5) else (-1,)
                for side in sides:
                    yield flags, "0", col, side


def filename(grid, flags, zone, column, side):
    suffix = {-2: "S", -1: "X"}
    col = column if column <= 4 else column - 4
    return (
        here / grid / f"{flags}-{zone}-{suffix.get(col,col)}-{suffix.get(side,side)}.gz"
    )


def run():
    assert set(sys.argv[4:]) <= {"--fast", "--paired", "--cross"}
    grid = sys.argv[3]
    assert grid in ("330T", "331T", "335T", "551T", "553T")
    base.verifier.start(*map(Path, sys.argv[1:3]))
    base.shapes(grid)
    for z in range(2):
        n = 81 - int(int(grid[2]) == z)
        assert core.geometry(grid, z, 1, 0)[0][0] == (128,) * n
    original = base.grid, core.weights, core.low
    paths = set()
    results = []
    try:
        base.grid, core.weights, core.low = grid, widths, restrict
        for flags, zone, column, side in plan(grid):
            path = filename(grid, flags, zone, column, side)
            paths.add(path)
            row = []
            for q in range(0, 8, 2):
                branch = Case(-1, 0, 1, 1, "G", q, zone, column, side)
                n, d, gap = evaluate(grid, branch, flags, path)
                results.append((n, d, gap))
                row.append(gap)
            print(grid, flags, zone, column, side, n, d, *row, flush=True)
    finally:
        base.grid, core.weights, core.low = original
    assert paths == set((here / grid).glob("*.gz"))
    print(
        "files",
        len(paths),
        "comparisons",
        len(results),
        "tests",
        sum(x[0] for x in results),
        "double events",
        sum(x[1] for x in results),
    )
    print("minimum", min(x[2] for x in results))
    print("PASS")


if __name__ == "__main__":
    run()
