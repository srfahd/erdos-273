"""Price 810 together with 540 on region zero in 333T."""

from collections import Counter
from dataclasses import dataclass
from functools import cache
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from g540T import verify as parent
from g540T.verify import Q, Case, base, core, key, limits, mixed, price2, grid
from pure576.companions import entry, mean


@dataclass(frozen=True)
class Mark(Case):
    band: int = -1

    def nominal(self, q, y):
        return (
            456
            + 40 * (q % 2)
            + 200 * (q != 7)
            + 200 * (y % 9 == 0 or (q % 2 and (y % 3 == 1 or y % 9 == 2)))
            + 200 * (y == self.band)
            + 40 * (q == self.column)
        )

    @cache
    def loss(self, z, level, arm, cap, n):
        if z:
            return super().loss(z, level, arm, cap, n)
        assert n == 81
        qs = [q for q in range(8) if q % 2 ** (level - 1) == arm]
        counts = [[self.nominal(q, y) for q in qs] for y in range(27)]
        excess = sum(max(0, a - 1000) for row in counts for a in row)
        if self.method == "F":
            assert self.band == 3 and excess == 0
            excess += sum(56 * (q % 2 == 0) + 96 * (q in (1, 3, 5)) for q in qs)
        if self.method == "J":
            assert self.band in (1, 2)
            excess += sum(56 * (q % 2 == 0) for q in qs)
        rows = [sorted(max(0, min(a, 800) - cap) for a in row) for row in counts]
        inner, outer = [], []
        for a in range(1, 5):
            if a < level:
                inner.append(Q())
                outer.append(Q())
                continue
            w = 2 ** (4 - a)
            vals = sorted(sum(row[w // 2 : w]) for row in rows)
            den = max(1, w // 2) * (1000 - cap)
            inner.append(Q(vals[0], den))
            outer.append(Q(sum(vals[9:]), 18 * den))
        return (tuple(inner), tuple(outer)), Q(excess, 27 * len(qs) * (1000 - cap))


@cache
def physical(l, u, caps, branch):
    qs = [q for q in range(8) if q % 2 ** (l - 1) == u]

    def cell(q, y):
        a = Q(branch.nominal(q, y), 1000)
        b = Q((q % 2 == 0) + (q == 0), 7)
        outside = 2 + (q % 4 == 1) + (q % 2 == 0)
        return entry((a, b, Q(1, 11)), caps, 0, outside)

    rows = [[cell(q, y) for q in qs] for y in range(27)]
    high, pure = Counter(), Counter()
    for bits in rows[0][0]:
        ranks = [sorted((e[bits] for e in row), reverse=True) for row in rows]
        for a in range(1 if bits is None else l, 5):
            w = 2 ** (4 - max(a, l))
            lo = 0 if bits is None else w // 2
            vals = sorted(mean(row[lo:w]) for row in ranks)
            if bits is None:
                pure[a, False], pure[a, True] = vals[-1], mean(vals)
            else:
                high[a, bits, False], high[a, bits, True] = vals[-1], mean(vals[:18])
    return high, pure


def widths(z, l, u, o, c, n, *args, **kw):
    if z:
        return limits(z, l, u, o, c, n, *args, **kw)
    assert n == 81 and o == "1010" and kw["align112"]
    return physical(l, u, c, kw["physical"])


def low(g, k, L, *args, **kwargs):
    assert 810 in base.unrestricted
    charge = parent.low(g, k, L, *args, **kwargs)
    fees = [sum(L[pos, 810] for pos in core.positions(6, r)) for r in range(6)]
    return charge - Q(max(fees) - fees[0], core.S)


@cache
def combined(pair, deep):
    if not deep:
        return core.compute_price(pair)
    req, flag = pair
    assert not flag and deep in (3, 4, 15, 16)
    first, second = price2(req, False, ""), price2(req, True, "G")
    return {k: ((18 - deep) * first[k] + deep * second[k] + 17) // 18 for k in mixed}


def evaluate(branch, flags, path):
    cert = json.load(gzip.open(path))
    jobs = {}
    tests = special = 0
    for row, v in cert:
        if row[0] != "p":
            continue
        z, l, u = row[1:4]
        pair = core.request(grid, row, key, physical=branch)
        tests += 1
        special += pair[1]
        deep = 0
        if z == 0:
            deep = (15 if l >= 2 and u % 2 else 3) + int(
                branch.method == "G" or branch.method == "I" and (l == 1 or u % 2 == 0)
            )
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
    assert tests and margin > 0
    return tests, special, margin


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    base.verifier.start(*map(Path, sys.argv[1:3]))
    base.shapes(grid)
    for z in range(2):
        assert core.geometry(grid, z, 1, 0)[0][0] == (128,) * 81
    old = base.grid, core.weights, core.low
    paths = set()
    results = []
    try:
        base.grid, core.weights, core.low = grid, widths, low
        for method, bands, columns in (
            ("Y", (0,), (-1,)),
            ("I", (1, 2), (-1,)),
            ("J", (1, 2), (-1,)),
            ("F", (3,), (-1,)),
            ("G", (3,), range(8)),
        ):
            for b, c in product("LS", repeat=2):
                flags = "E" + b + c
                for s in columns:
                    tag = "I" if method == "J" else method
                    if method == "G":
                        tag += str(s - 4 if s in (5, 6) else s)
                    path = here / f"{tag}-{flags}.gz"
                    paths.add(path)
                    margins = []
                    for t in bands:
                        branch = Mark(3, 0, 1, 1, method, None, "0", s, -1, 1, 2, t)
                        n, d, m = evaluate(branch, flags, path)
                        margins.append(m)
                        results.append((n, d, m))
                    print(grid, method, s, flags, n, d, *margins, flush=True)
    finally:
        base.grid, core.weights, core.low = old
    assert paths == set(here.glob("*.gz")) and len(paths) == 36 and len(results) == 56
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
