"""Conditional exclusions for 540 and 810 using 27 ternary bands."""

from dataclasses import dataclass
from functools import cache
from itertools import product
from math import gcd
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from child280T.verify import core, base, limits, Branch, evaluate, Q
from child280T import verify as parent
from collections import Counter
from math import lcm
from pure576.companions import entry


@cache
def structure(level, arm, h, include810):
    qs = [q for q in range(8) if q % (2 ** (level - 1)) == arm]
    cells, rows = {}, {}

    @cache
    def cell(q, t, u, v, w, p):
        a = Q(
            208
            + 40 * (q % 2)
            + 200 * (q % 4 == 1)
            + 200 * (v and q % 2 == h)
            + 200 * w,
            1000,
        )
        b = Q(1 + (q % 2 == 0) + (q == 0) + (q == p) + t + u, 7)
        c = Q(2, 11)
        outside = 1 + (q % 4 == 1) + Q(q % 4 == 3, 5)
        return cells.setdefault(((a, b, c), outside), len(cells))

    @cache
    def row(t, u, v, w, p):
        r = tuple(sorted(cell(q, t, u, v, w, p) for q in qs))
        return rows.setdefault(r, len(rows))

    matrices = set()
    for x, y, z, p in product(
        range(9), range(9), range(9) if include810 else (-1,), range(0, 8, 2)
    ):
        idx = [row(k % 3 == 0, k % 9 == x, k % 9 == y, k == z, p) for k in range(27)]
        matrices.add(tuple(sorted(idx)))
    return tuple(cells), tuple(rows), tuple(sorted(matrices))


@cache
def widths(l, u, caps, h, include810):
    cells, rows, matrices = structure(l, u, h, include810)
    high, pure = Counter(), Counter()
    values = [entry(counts, caps, 1, forbidden) for counts, forbidden in cells]
    for bits in values[0]:
        nums = [v[bits] for v in values]
        d = lcm(*(x.denominator for x in nums))
        xvals = [x.numerator * (d // x.denominator) for x in nums]
        ranks = [sorted((xvals[k] for k in row), reverse=True) for row in rows]
        for a in range(1 if bits is None else l, 5):
            w = 2 ** (4 - max(a, l))
            lo = 0 if bits is None else w // 2
            sums = [sum(r[lo:w]) for r in ranks]
            den = d * (w - lo)
            if bits is None:
                pure[a, False] = Q(max(sums), den)
                total = max(sum(sums[r] for r in m) for m in matrices)
                pure[a, True] = Q(total, den * 27)
            else:
                high[a, bits, False] = Q(max(sums), den)
                total = max(sum(sorted(sums[r] for r in m)[:18]) for m in matrices)
                high[a, bits, True] = Q(total, den * 18)
    return high, pure


def alt(z, l, u, o, c, n, *args, **kw):
    branch = kw["physical"]
    if z == 0:
        return limits(z, l, u, o, c, n, *args, **kw)
    assert z == 1 and n == 81 and o == "1010" and kw["align112"] and branch.column == -1
    return widths(l, u, c, branch.half540, branch.side810 in (0, 1))


@dataclass(frozen=True)
class Mark(Branch):
    half540: int = 0
    side810: int = -1

    @cache
    def loss(self, z, level, arm, cap, n):
        if z == 0:
            return super().loss(z, level, arm, cap, n)
        assert z == 1 and n == 81
        return labels(level, arm, cap, self.column, self.half540, self.side810)


@cache
def labels(level, arm, i, s, h, side):
    qs = [q for q in range(8) if q % (2 ** (level - 1)) == arm]

    def width(q, r):
        a = 208 + 40 * (q % 2) + 200 * (q % 4 == 1) + 40 * (q == s)
        a += 200 * (q % 2 == h and r % 9 == 0) + 200 * (r == side and side in (0, 1))
        return max(0, min(a, 800) - i)

    rows = [sorted(width(q, r) for q in qs) for r in range(27)]
    inner = []
    outer = []
    for a in range(1, 5):
        if a < level:
            inner.append(Q())
            outer.append(Q())
            continue
        w = 2 ** (4 - a)
        vals = sorted(sum(row[w // 2 : w]) for row in rows)
        den = max(1, w // 2) * (1000 - i)
        inner.append(Q(vals[0], den))
        outer.append(Q(sum(vals[9:]), 18 * den))
    return (tuple(inner), tuple(outer)), Q()


def price_low(g, k, L, *args, **kw):
    (branch,) = (x for x in args if isinstance(x, Mark))
    charge = parent.low(g, k, L, *args, **kw)
    for m, valid in (
        (540, (4 + 6 * branch.half540,)),
        (810, (3, 5) if branch.side810 == 3 else (4,)),
    ):
        if m == 810 and branch.side810 < 0:
            continue
        assert m in base.unrestricted
        t = gcd(24, m)
        fees = [sum(L[pos, m] for pos in core.positions(t, r)) for r in range(t)]
        charge -= Q(max(fees) - max(fees[r] for r in valid), core.S)
    return charge


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    base.verifier.start(*map(Path, sys.argv[1:3]))
    paths = set()
    results = []
    old = base.grid, core.weights, core.low
    try:
        core.weights, core.low = alt, price_low
        for g in ("333T", "555T"):
            base.grid = g
            base.shapes(g)
            for z in range(2):
                assert core.geometry(g, z, 1, 0)[0][0] == (128,) * 81
            for name, h, loc in [("EX", 0, (-1,)), ("OS", 1, (3,)), ("O1", 1, (0, 1))]:
                for b, c in product("LS", repeat=2):
                    flags = "E" + b + c
                    f = here / f"{g}-{name}-{flags}.gz"
                    paths.add(f)
                    values = []
                    for si in loc:
                        branch = Mark(3, 0, 1, 1, "G", None, "0", -1, -1, h, si)
                        n, d, m = evaluate(g, branch, flags, f)
                        results.append((n, d, m))
                        values.append(m)
                    print(g, name, flags, n, d, *values, flush=True)
    finally:
        base.grid, core.weights, core.low = old
    assert paths == set(here.glob("*.gz")) and len(paths) == 24 and len(results) == 32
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
