"""Odd-half placements in region 1 at 180 with an optional octant at 400."""

from collections import Counter
from dataclasses import dataclass
from functools import cache
from itertools import product
from math import gcd, lcm
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from where180T import verify as base
from where180T.verify import Q, entry, lengths, core, verifier, key


@dataclass(frozen=True)
class Mark(base.Case):
    column: int = -1

    def extra(self, z, q, y):
        return super().extra(z, q, y) + 40 * (q == self.column)

    def loss(self, z, level, arm, cap, n):
        bands, excess = super().loss(z, level, arm, cap, n)
        if z == 0 and self.method in ("H0", "G150") and level == 1:
            excess += Q(40, 4 * 9 * (1000 - cap))
        return bands, excess


@cache
def structure(z, level, arm, third, column):
    qs = [q for q in range(8) if q % (2 ** (level - 1)) == arm]
    physical = Mark(-1, 1, 1, third, "plain", column)
    cells, rows = {}, {}

    @cache
    def cell(q, y, t, marked):
        a, b, c = lengths(z, q % 4, y, 1, 0, 1, 0, 0)
        a += Q(physical.extra(z, q, y), 1000)
        b += Q((q == 0) + z * ((y == t) + (q == marked)), 7)
        outside = (
            2 - z + (q % 4 == 1) + (z == 0 and q % 2 == 0) + Q(z == 1 and q % 4 == 3, 5)
        )
        return cells.setdefault(((a, b, c), outside), len(cells))

    def row(y, t, marked):
        r = tuple(sorted(cell(q, y, t, marked) for q in qs))
        return rows.setdefault(r, len(rows))

    matrices = {
        tuple(sorted(row(y, t, marked) for y in range(9)))
        for t in range(9 if z else 1)
        for marked in range(0, 8 if z else 1, 2)
    }
    return tuple(cells), tuple(rows), tuple(sorted(matrices))


@cache
def widths(z, level, arm, caps, third, column):
    cells, rows, matrices = structure(z, level, arm, third, column)
    high, pure = Counter(), Counter()
    values = [entry(counts, caps, z, forbidden) for counts, forbidden in cells]
    for bits in values[0]:
        nums = [v[bits] for v in values]
        d = lcm(*(x.denominator for x in nums))
        xvals = [x.numerator * (d // x.denominator) for x in nums]
        ranks = [sorted([xvals[k] for k in row], reverse=True) for row in rows]
        for a in range(1 if bits is None else level, 5):
            w = 2 ** (4 - max(a, level))
            lo = 0 if bits is None else w // 2
            sums = [sum(r[lo:w]) for r in ranks]
            den = d * (w - lo)
            if bits is None:
                pure[a, False] = Q(max(sums), den)
                total = max(sum(sums[r] for r in m) for m in matrices)
                pure[a, True] = Q(total, den * 9)
            else:
                high[a, bits, False] = Q(max(sums), den)
                total = max(sum(sorted(sums[r] for r in m)[:6]) for m in matrices)
                high[a, bits, True] = Q(total, den * 6)
    return high, pure


def modified(z, level, arm, orient, caps, n, *args, **kwargs):
    branch = kwargs["physical"]
    assert orient == "1010" and n == 81 and kwargs["align112"]
    assert z in (0, 1) and branch.region == 1 and branch.half == 1
    return widths(z, level, arm, caps, branch.third * z, branch.column)


def restrict(grid, k, L, *args, **kwargs):
    (branch,) = (item for item in args if isinstance(item, Mark))
    charge = base.restricted(grid, k, L, *args, **kwargs)

    if branch.column != -1:
        assert 400 in base.unrestricted and branch.column in (-2, *range(8))
        fees = [sum(L[pos, 400] for pos in core.positions(8, r)) for r in range(8)]
        best = max(fees[1::2]) if branch.column == -2 else fees[2 * branch.column % 8]
        charge -= Q(max(fees) - best, core.S)
    assert charge >= 0
    return charge


def evaluate(grid, branch, suffix, path):
    cert = json.load(gzip.open(path))
    jobs = {}
    tests = special = weight = 0
    for row, v in cert:
        if row[0] != "p":
            continue
        tests += 1
        weight += v
        pair = core.request(grid, row, key, physical=branch)
        special += pair[1]
        z = row[1]
        action = branch.method if z == 0 and branch.method.startswith("G") else "plain"
        value = base.price(pair, action)
        assert jobs.setdefault(pair, value) == value
    margin = core.check(
        grid,
        key,
        cert,
        jobs,
        verifier.B,
        keep70=True,
        boost=True,
        parity112="E",
        parity352=suffix[1],
        parity448=suffix[2],
        physical=branch,
        tail_grid=True,
    )
    assert weight and margin > 0
    return tests, special, margin


def cases(grid):
    assert grid == "555T"
    for suffix in base.strings:
        yield suffix, "G150", -1, suffix + "-F"
        for col in (-2, *range(8)):
            for method in ("G270", "H0"):
                s = col - 4 if col > 4 else col
                yield suffix, method, col, suffix + "-" + ("S" if s == -2 else str(s))


def run():
    assert set(sys.argv[4:]) <= {"--fast", "--paired", "--cross"}
    verifier.start(*map(Path, sys.argv[1:3]))
    grid = sys.argv[3]
    base.shapes(grid)
    paths = set()
    results = []
    try:
        core.low = restrict
        core.weights = modified
        for suffix, method, col, name in cases(grid):
            path = here / grid / (name + ".gz")
            paths.add(path)
            row = []
            for third in (0, 1):
                branch = Mark(-1, 1, 1, third, method, col)
                n, d, g = evaluate(grid, branch, suffix, path)
                row.append(g)
                results.append((n, d, g))
            print(grid, suffix, method, col, n, d, *row, flush=True)
    finally:
        core.low = base.original_low
        core.weights = base.ordinary
    assert paths == set((here / grid).glob("*.gz"))
    print(
        "files",
        len(paths),
        "comparisons",
        len(results),
        "tests",
        sum(r[0] for r in results),
        "double events",
        sum(r[1] for r in results),
    )
    print("minimum", min(r[2] for r in results))
    print("PASS")


if __name__ == "__main__":
    run()
