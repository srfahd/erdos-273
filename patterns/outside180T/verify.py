"""Mixed comparisons when 180 misses the ninth of 270 in the seven T grids."""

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
from pure576.companions import Q, entry, lengths, mean

core = base.core
grids = ("553T", "335T", "333T", "555T", "330T", "331T", "551T")


@dataclass(frozen=True)
class Case(base.Case):
    at400: int = -1
    zone750: str = "X"

    def extra(self, z, q, y):
        return (
            super().extra(z, q, y)
            + 8 * (z == 0 and self.zone750 == "0")
            + 40 * (q == self.at400)
        )

    @cache
    def loss(self, z, level, arm, cap, n):
        bands, excess = base.Position.loss(self, z, level, arm, cap, n)
        assert n in (80, 81) and self.third == 1 and excess == 0
        if not z:
            qs = [q for q in range(8) if q % 2 ** (level - 1) == arm]
            even = sum(q % 2 == 0 for q in qs)
            quarter = sum(q % 4 == 1 for q in qs)
            count = (n - 54) * (
                even if "T0" in self.method else quarter if "T1" in self.method else 0
            )
            count += (n - 72) * (
                even * ("Y0" in self.method) + quarter * self.method.count("Y1")
            )
            excess = Q(40 * count, len(qs) * n * (1000 - cap))
        return bands, excess


@cache
def short_widths(level, arm, caps, octant, at400):
    high, pure = Counter(), Counter()
    qs = [q for q in range(8) if q % 2 ** (level - 1) == arm]

    def cell(q, y, t):
        a, b, c = lengths(1, q % 4, y, 1, 0, 1, 0, 0)
        a += Q(q == at400, 25)
        b += Q((q == 0) + (y == t) + (q == octant), 7)
        excluded = 1 + (q % 4 == 1) + Q(q % 4 == 3, 5)
        return entry((a, b, c), caps, 1, excluded)

    for t in (0, 1):
        matrix = [[cell(q, y, t) for q in qs] for y in range(9)]
        for bits in matrix[0][0]:
            ranked = [sorted([v[bits] for v in row], reverse=True) for row in matrix]
            for a in range(1 if bits is None else level, 5):
                w = 2 ** (4 - max(a, level))
                lo = 0 if bits is None else w // 2
                bands = sorted(mean(r[lo:w]) for r in ranked)
                if bits is None:
                    pure[a, False] = max(pure[a, False], bands[-1])
                    pure[a, True] = max(pure[a, True], (9 * sum(bands) - bands[0]) / 80)
                else:
                    high[a, bits, False] = max(high[a, bits, False], bands[-1])
                    high[a, bits, True] = max(
                        high[a, bits, True], (9 * sum(bands[:6]) - bands[0]) / 53
                    )
    return high, pure


def widths(z, level, arm, orient, caps, n, *args, **kwargs):
    branch = kwargs["physical"]
    assert n in (80, 81) and branch.region == 0 and kwargs.get("align112")
    if z == 0:
        return base.ordinary(z, level, arm, orient, caps, n, *args, **kwargs)
    assert z == 1 and orient == "1010"
    calc = base.new_widths if n == 81 else short_widths
    return calc(level, arm, caps, branch.marked, branch.at400)


def restrict(grid, key, L, *args, **kwargs):
    (branch,) = (item for item in args if isinstance(item, Case))
    charge = base.restrict(grid, key, L, *args, **kwargs)
    for m in (400, 750):
        if (m == 400 and branch.at400 == -1) or (m == 750 and branch.zone750 == "X"):
            continue
        assert m in base.unrestricted
        t = gcd(24, m)
        fees = [sum(L[pos, m] for pos in core.positions(t, r)) for r in range(t)]
        if m == 750:
            assert t == 6 and branch.zone750 in ("0", "135")
            best = fees[0] if branch.zone750 == "0" else max(fees[1:])
        else:
            assert t == 8 and branch.at400 in [-2, *range(8)]
            best = max(fees[1::2]) if branch.at400 == -2 else fees[2 * branch.at400 % 8]
        charge -= Q(max(fees) - best, core.S)
    assert charge >= 0
    return charge


@cache
def price(pair, t, y, child):
    req, flag = pair
    if not (t or y):
        return base.price(pair, 0, child)
    assert not child and not flag
    n = len(req[0][0])
    assert n in (80, 81)
    rows = 27 * t + 9 * y - (81 - n)
    den = n - 27
    if n == 81:
        return base.price(pair, 3 * t + y, False)
    full = core.compute_price(pair)
    other = base.virtual(req, "G270")
    assert full.keys() == other.keys()
    return {
        m: ((den - rows) * v + rows * other[m] + den - 1) // den
        for m, v in full.items()
    }


def evaluate(branch, flags, path):
    cert = json.load(gzip.open(path))
    jobs = {}
    tests = special = 0
    for row, _ in cert:
        if row[0] != "p":
            continue
        z, l, u = row[1:4]
        req, flag = pair = core.request(base.grid, row, base.key, physical=branch)
        tests += 1
        special += flag
        if z < 2:
            assert len(req[0][0]) == 81 - (str(z) == base.grid[2])
        t = z == 0 and "GT" in branch.method and l >= 2 and u % 2 == branch.half
        y = z == 0 and "GY" in branch.method
        child = z == 0 and "GF" in branch.method
        cost = price(pair, t, y, child)
        assert jobs.setdefault(pair, cost) == cost
    margin = core.check(
        base.grid,
        base.key,
        cert,
        jobs,
        base.verifier.B,
        keep70=True,
        boost=True,
        parity112="E",
        parity352=None if flags[0] == "A" else flags[0],
        parity448=None if flags[1] == "A" else flags[1],
        physical=branch,
        tail_grid=True,
    )
    assert tests and margin > 0
    return tests, special, margin


strong = ("333T", "555T")
octants = (0, 2, 4, 6)


def methods(grid, half):
    if not half:
        return ("T0", "GFY1", "GT")
    if grid not in strong:
        return ("T1", "Y1Y0")
    return ("T1GY", "T1GFY1", "T1Y0Y1", "GTY1Y1Y0")


def strings(grid, half, method):
    if not half:
        if method == "T0":
            return ["AA"]
        if method == "GT" and grid != "333T":
            return ["AA"]
        if grid in ("330T", "551T", "553T"):
            return ["AA"]
    elif grid == "553T" and method == "T1":
        return ["LL", "LS", "SL", "SS"]
    elif grid == "333T" and method != "GTY1Y1Y0":
        return ["LA", "SL", "SS"]
    return ["LA", "SA"]


def cases(grid, half, method):
    for flags in strings(grid, half, method):
        mark = (grid == "333T" and method == "GFY1") or (
            half == 1 and (grid in strong or (grid == "331T" and flags == "SA"))
        )
        split = grid == "333T" and method == "GTY1Y1Y0" and flags == "SA"
        for q in (octants if mark else (None,)):
            for zone in (("135", "0") if split else ("X",)):
                for s in ([-2, *range(8)] if zone == "0" else [-1]):
                    branch = Case(-1, 0, half, 1, method, q, s, zone)
                    name = f"{grid}-0{half}1-{method}-E{flags}"
                    if zone == "135":
                        name += "-outside"
                    if zone == "0":
                        name += "-400" + (
                            "S" if s == -2 else str(s if s <= 4 else s - 4)
                        )
                    yield flags, branch, name


def partition(options):
    counts = Counter()
    for flags, branch, name in options:
        for b, c, q, s, zone in product(
            "LS", "LS", octants, [-2, *range(8)], ("0", "135")
        ):
            if flags[0] not in ("A", b) or flags[1] not in ("A", c):
                continue
            if branch.marked not in (None, q):
                continue
            if branch.at400 not in (-1, s):
                continue
            if branch.zone750 not in ("X", zone):
                continue
            counts[b, c, q, s, zone] += 1
    assert len(counts) == 4 * 4 * 9 * 2 and set(counts.values()) == {1}


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    base.verifier.start(*map(Path, sys.argv[1:3]))
    original = base.grid, core.weights, core.low
    paths = set()
    counts = []
    try:
        core.weights, core.low = widths, restrict
        for grid in grids:
            base.grid = grid
            base.shapes(grid)
            for h in (0, 1):
                for method in methods(grid, h):
                    options = list(cases(grid, h, method))
                    partition(options)
                    for flags, branch, name in options:
                        path = here / "weights" / (name + ".gz")
                        paths.add(path)
                        row = evaluate(branch, flags, path)
                        counts.append(row)
                        print(
                            name,
                            branch.marked,
                            branch.zone750,
                            branch.at400,
                            *row,
                            flush=True,
                        )
    finally:
        base.grid, core.weights, core.low = original
    assert paths == set((here / "weights").glob("*.gz"))
    print("files", len(paths), "comparisons", len(counts))
    print(
        "tests", sum(x[0] for x in counts), "double events", sum(x[1] for x in counts)
    )
    print("minimum", min(x[2] for x in counts))
    print("PASS")


if __name__ == "__main__":
    run()
