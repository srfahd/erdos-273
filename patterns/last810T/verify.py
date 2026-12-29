"""The small parity at 540 and the 27th of 810 in region 0."""

from collections import Counter
from functools import cache
from itertools import product
from math import gcd, lcm
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from child280T import verify as child
from child280T.verify import core, base, key, Q, prior, price2, mixed
from common180T.verify import entry, lengths

grid = "333T"


class Mark(child.Branch):
    def extra(self, z, q, y):
        return super().extra(z, q, y) + 200 * (
            self.method != "S" and z == 1 and q % 2 and y == 0
        )

    @cache
    def loss(self, z, level, arm, cap, n):
        bands, excess = super().loss(z, level, arm, cap, n)
        assert not excess and n == 81
        if z == 0 and self.method == "C":
            qs = [q for q in range(8) if q % 2 ** (level - 1) == arm]
            units = sum(40 * (q % 2 == 0) + 80 * (q % 4 == 1 or q == 3) for q in qs)
            excess = Q(units, 27 * len(qs) * (1000 - cap))
        return bands, excess


def low(grid, key, L, *args, **kwargs):
    (branch,) = (obj for obj in args if isinstance(obj, Mark))
    charge = child.low(grid, key, L, *args, **kwargs)
    for m in ((540,) if branch.method == "S" else (540, 810)):
        t = gcd(24, m)
        assert m in base.unrestricted and ((m, t) in ((540, 12), (810, 6)))
        fees = [sum(L[p, m] for p in core.positions(t, r)) for r in range(t)]
        # 540 in region 1 with q odd means x = 10 mod 12.
        best = max(fees[1::2]) if branch.method == "S" else fees[10 if m == 540 else 0]
        charge -= Q(max(fees) - best, core.S)
    assert charge >= 0
    return charge


@cache
def structure(level, arm, column):
    qs = [q for q in range(8) if q % (2 ** (level - 1)) == arm]
    z = 1
    cells, rows = {}, {}

    @cache
    def cell(q, y, t, marked, h):
        a, b, c = lengths(z, q % 4, y, 1, 0, 1, 0, 0)
        a += Q(q == column, 25) + Q(q % 2 == 1 and y == h, 5)
        b += Q((q == 0) + z * ((y == t) + (q == marked)), 7)
        outside = (
            2 - z + (q % 4 == 1) + (z == 0 and q % 2 == 0) + Q(z == 1 and q % 4 == 3, 5)
        )
        return cells.setdefault(((a, b, c), outside), len(cells))

    def row(y, t, marked, h):
        r = tuple(sorted(cell(q, y, t, marked, h) for q in qs))
        return rows.setdefault(r, len(rows))

    matrices = {
        tuple(sorted(row(y, t, marked, h) for y in range(9)))
        for h, t in product(range(9), repeat=2)
        for marked in range(0, 8, 2)
    }
    return tuple(cells), tuple(rows), tuple(sorted(matrices))


@cache
def widths(level, arm, caps, column):
    cells, rows, matrices = structure(level, arm, column)
    high, pure = Counter(), Counter()
    z = 1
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


def limits(z, l, u, orient, caps, n, *args, **kwargs):
    branch = kwargs["physical"]
    if branch.method == "S":
        return child.limits(z, l, u, orient, caps, n, *args, **kwargs)
    assert branch.side == -1 and branch.marked is None
    if not z:
        return prior.widths(z, l, u, orient, caps, n, *args, **kwargs)
    assert z == 1 and orient == "1010" and kwargs["align112"] and n == 81
    return widths(l, u, caps, branch.column)


@cache
def combined(pair, deep):
    if not deep:
        return core.compute_price(pair)
    req, flag = pair
    assert not flag and deep in (3, 4, 12)
    full = price2(req, False, "")
    short = price2(req, True, "G")
    return {m: ((18 - deep) * full[m] + deep * short[m] + 17) // 18 for m in mixed}


def evaluate(grid, branch, flags, path):
    cert = json.load(gzip.open(path))
    jobs = {}
    tests = special = w = 0
    for row, v in cert:
        if row[0] != "p":
            continue
        z, l, u = row[1:4]
        pair = core.request(grid, row, key, physical=branch)
        tests += 1
        special += pair[1]
        w += v
        deep = 0 if z else 12 if l >= 2 and u % 2 else 4 if branch.method == "R" else 3
        cost = combined(pair, deep)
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
    assert w > 0 and margin > 0
    return tests, special, margin


def run():
    assert set(sys.argv[4:]) <= {"--fast", "--paired", "--cross"}
    group = sys.argv[3]
    assert group in ("S", "R")
    base.verifier.start(*map(Path, sys.argv[1:3]))
    base.shapes(grid)
    for z in range(2):
        assert core.geometry(grid, z, 1, 0)[0][0] == (128,) * 81
    old = base.grid, core.weights, core.low
    paths = set()
    results = []
    try:
        base.grid, core.weights, core.low = grid, limits, low
        for m, b, c, s in product("S" if group == "S" else "RC", "LS", "LS", range(8)):
            flags = "E" + b + c
            t = s if s <= 4 else s - 4
            path = here / group / f"{m}-{flags}-{t}.gz"
            paths.add(path)
            branch = Mark(3, 0, 1, 1, m, None, "0", s)
            n, d, gap = evaluate(grid, branch, flags, path)
            results.append((n, d, gap))
            print(m, flags, s, n, d, gap, flush=True)
    finally:
        base.grid, core.weights, core.low = old
    assert paths == set((here / group).glob("*.gz"))
    assert len(results) == (32 if group == "S" else 64)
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
