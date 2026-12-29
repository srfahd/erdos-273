"""Relative positions of 180, 198, 270 and 378 on five T grids."""

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import cache, partial
from itertools import product
from math import lcm
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from loc1111.verify import core, verifier, shapes, original, restrict, key
from double1111 import form
from full331.audit import entry

ordinary = core.weights
grids = ("330T", "331T", "335T", "551T", "553T")


@cache
def structure(
    l,
    u,
    half,
    third,
    extra,
    h396,
    q336=None,
    fractional=False,
    q400=None,
    h196=None,
    ninth=False,
):
    """Deduplicate identical cells, row multisets and matrices in region 1."""
    assert (half, third) == (-1, -1) or (half in (0, 1) and third in (0, 1))
    assert h396 in (-1, 0, 1)
    qs = [q for q in range(8) if q % (2 ** (l - 1)) == u]
    rows, cells, matrices = {}, {}, set()

    @cache
    def cell(q, at270, at126, at378, at198, at_mark, at396):
        a = Q(
            208
            + 40 * (q == q400)
            + 40 * (q % 2)
            + 200 * (q % 4 == 1)
            + 200 * at270
            + 200 * (q % 2 == half and at_mark),
            1000,
        )
        b = Q(1 + (q % 2 == 0) + (q == 0) + at126 + at378 + (q == q336), 7)
        b += Q(q % 2 == h196, 49)
        c = Q(2 + at198 + (q % 2 == h396 and at396), 11)
        forbidden = 1 + (q % 4 == 1) + Q(q % 2, 5) * fractional
        return cells.setdefault(((a, b, c), forbidden), len(cells))

    @cache
    def row(*features):
        line = tuple(sorted(cell(q, *features) for q in qs))
        return rows.setdefault(line, len(rows))

    # When marking 540 instead of 180, T is a ninth and the same flag
    # distinguishes coincidence with X from a different ninth.
    pieces = 9 if ninth else 3
    for X, W, t, T, V in product(
        range(9),
        range(9 if extra else 1),
        range(3),
        range(pieces if half >= 0 else 1),
        range(3 if h396 >= 0 else 1),
    ):
        if half >= 0 and int(T != X % pieces) != third:
            continue
        matrix = tuple(
            sorted(
                row(
                    y == X,
                    y % 3 == 0,
                    extra and y == W,
                    y % 3 == t,
                    y % pieces == T,
                    y % 3 == V,
                )
                for y in range(9)
            )
        )
        matrices.add(matrix)
    return tuple(cells), tuple(rows), tuple(sorted(matrices))


@cache
def physical(
    l,
    u,
    caps,
    n,
    half,
    third,
    extra,
    h396,
    q336=None,
    fractional=False,
    q400=None,
    h196=None,
    ninth=False,
):
    """Rank widths after all placements, with n retained ternary rows."""
    assert n in (80, 81)
    cells, rows, matrices = structure(
        l, u, half, third, extra, h396, q336, fractional, q400, h196, ninth
    )
    high, pure = Counter(), Counter()
    values = [entry(counts, caps, 1, banned) for counts, banned in cells]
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
            # Each physical ninth is repeated nine times. For the upper
            # bound remove an unavailable row at the smallest value.
            count = 9 if bits is None else 6
            total = max(
                9 * sum(sorted(sums[r] for r in m)[:count])
                - (81 - n) * min(sums[r] for r in m)
                for m in matrices
            )
            target = pure if bits is None else high
            index = (a,) if bits is None else (a, bits)
            target[index + (False,)] = Q(max(sums), den)
            target[index + (True,)] = Q(total, den * (n - (9 - count) * 9))
    return high, pure


@dataclass(frozen=True)
class Mark(form.Fixed):
    q336: int | None = None

    def admitted(self, m, r, z):
        if m != 336:
            return super().admitted(m, r, z)
        if self.q336 == -2:
            return z != 1 or r % 4 != 0
        assert self.q336 in (0, 2, 4, 6)
        return z == 1 and r % 8 == 2 * (self.q336 % 4)


def widths(z, l, u, orient, caps, n, *args, **kwargs):
    if not z:
        return ordinary(z, l, u, orient, caps, n, *args, **kwargs)
    assert z == 1 and orient == "1111" and kwargs["align112"]
    branch = kwargs["physical"]
    h, t = (branch.half, branch.third) if branch.region == 1 else (-1, -1)
    return physical(l, u, caps, n, h, t, True, -1, branch.q336)


def paths(grid):
    seen = set()
    for code in ("010", "100", "101", "110", "111", "300"):
        base = here / grid
        choices = sorted(base.glob(code + "-*.gz"))
        if not choices:
            assert code in ("101", "111")
            choices = sorted(base.glob(code[:2] + "0-*.gz"))
        count = Counter()
        for path in choices:
            seen.add(path)
            _, flags = path.stem.split("-")
            assert (
                flags[0] == "E"
                and 1 <= len(flags) <= 3
                and all(c in "LS" for c in flags[1:])
            )
            for b, c in product("LS", repeat=2):
                if ("E" + b + c).startswith(flags):
                    count[b, c] += 1
            split = grid == "331T" and code in ("110", "111") and flags == "ESL"
            for octant in ((-2, 0, 2, 4, 6) if split else (None,)):
                yield code, path, flags, octant
        assert count == Counter(product("LS", repeat=2))
    assert seen == set((here / grid).glob("*.gz"))


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    verifier.start(*map(Path, sys.argv[1:3]))
    assert key == "1111Y" and form.core is core and core.low is original
    core.low = partial(restrict, locations={330: "1", 378: "1", 396: "1"})
    core.weights = widths
    price = cache(core.compute_price)
    checks = set()
    used = set()
    margins = []
    total = double = 0
    try:
        for grid in grids:
            shapes(grid)
            for code, path, flags, octant in paths(grid):
                used.add(path)
                branch = Mark(-1, *map(int, code), octant)
                assert branch.half60 == 1
                cert = json.load(gzip.open(path))
                count = d = 0
                jobs = {}
                for row, v in cert:
                    if row[0] != "p":
                        continue
                    pair = core.request(grid, row, key, physical=branch)
                    if pair not in jobs:
                        jobs[pair] = price(pair)
                    count += 1
                    req, flag = pair
                    d += flag
                    z, l, u = row[1:4]
                    if z < 2:
                        mark = branch if z == branch.region else form.Fixed(-1, 3, 0, 0)
                        checks.add((mark, z, l, u, req[1], len(req[0][0])))
                b, c = flags.ljust(3, "A")[1:]
                margin = core.check(
                    grid,
                    key,
                    cert,
                    jobs,
                    verifier.B,
                    keep70=True,
                    boost=True,
                    parity112="E",
                    parity352=b if b != "A" else None,
                    parity448=c if c != "A" else None,
                    physical=branch,
                    tail_grid=True,
                )
                assert count > 0 and margin > 0
                margins.append(margin)
                total += count
                double += d
                print(
                    grid,
                    code,
                    flags,
                    octant if octant is not None else "all",
                    count,
                    d,
                    margin,
                    flush=True,
                )
    finally:
        core.low = original
        core.weights = ordinary
    for job in checks:
        form.audit(*job)
    print(
        "cells",
        len(grids) * 6 * 4,
        "files",
        len(used),
        "comparisons",
        len(margins),
        "tests",
        total,
        "double events",
        double,
    )
    print(
        "ordinary widths",
        len(checks),
        "adjusted widths",
        physical.cache_info().misses,
        "minimum",
        min(margins),
    )
    print("PASS")


if __name__ == "__main__":
    run()
