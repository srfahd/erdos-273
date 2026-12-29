"""Constrain 336, 400, 750 and 196 in 333T position 000."""

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from even1111T.verify import (
    Branch,
    core,
    verifier,
    shapes,
    original,
    ordinary,
    restrict,
    key,
    physical,
    evaluate,
)
from full331.audit import entry, avg
from join210.audit import lengths, mean


@dataclass(frozen=True)
class Case(Branch):
    # zone -2 free, -1 outside, 0 in region 0
    zone: int = -2
    column: int = -2
    side: int = -2
    h396: int = -1

    def extra(self, z, q, y):
        return (
            super().extra(z, q, y) + 8 * (z == 0 == self.zone) + 40 * (q == self.column)
        )


@cache
def region0(l, u, caps, zone, column, side):
    qs = range(u, 8, 2 ** (l - 1))

    def cell(q, y):
        a, b, c = lengths(0, q % 4, y, 1, 1, 1, 1, 0)
        a += Q(
            8 * (zone == 0) + 40 * (q == column) + 200 * (q % 2 == 0 and y == 0), 1000
        )
        b += Q(q == 0, 7) + Q(q % 2 == side, 49)
        k = 2 + (q % 4 == 1) + Q(1 + q % 2, 5)
        if q % 2 == 0 and y == 0:
            k = 3
        return entry((a, b, c), caps, 0, k)

    values = [[cell(q, y) for q in qs] for y in range(3)]
    high, pure = Counter(), Counter()
    for bits in values[0][0]:
        rows = [sorted((e[bits] for e in line), reverse=True) for line in values]
        for i in range(1 if bits is None else l, 5):
            w = 2 ** (4 - max(i, l))
            lo = 0 if bits is None else w // 2
            sums = sorted(mean(x[lo:w]) for x in rows)
            if bits is None:
                pure[i, False], pure[i, True] = sums[-1], avg(sums)
            else:
                high[i, bits, False], high[i, bits, True] = sums[-1], avg(sums[:2])
    return high, pure


def widths(z, l, u, orient, caps, n, *args, **kwargs):
    b = kwargs["physical"]
    assert n == 81 and orient == "1111" and kwargs["align112"] and b.mode == "F"
    if z == 0:
        return region0(l, u, caps, b.zone, b.column, b.side)
    assert z == 1
    return physical(l, u, caps, n, -1, -1, True, b.h396, b.q336, True, b.column, b.side)


def low(g, k, L, *args, **kwargs):
    (b,) = (v for v in args if isinstance(v, Case))
    v = restrict(g, k, L, *args, **kwargs, locations={330: "1", 378: "1", 396: "1"})
    if b.h396 in (0, 1):
        a, both = (sum(L[pos, 396] for pos in core.positions(12, r)) for r in (4, 10))
        v -= Q(max(a, both) - (a, both)[b.h396], core.S)
    for m, s in ((400, b.column), (196, b.side), (750, b.zone)):
        assert m in core.mixed
        if s == -2:
            continue
        t = gcd(24, m)
        fees = [sum(L[pos, m] for pos in core.positions(t, r)) for r in range(t)]
        if s == -3:
            assert m in (400, 196)
            best = max(
                fees[r] for r in range(t) if (r % 4 != 2 if m == 400 else r != 0)
            )
        elif m == 750:
            assert t == 6
            best = max(fees[r] for r in (3, 4, 5)) if s == -1 else fees[0]
        else:
            assert t in (4, 8)
            best = max(fees[1::2]) if s == -1 else fees[2 * s % t]
        v -= Q(max(fees) - best, core.S)
    assert v >= 0
    return v


def plan():
    for f in ("ELL", "ELS", "ESL", "ESS"):
        yield f, Case(-1, 0, 0, 0, -2, "F"), "outer-" + f
        for q in (0, 2, 4, 6):
            r = 2 if q == 6 else q
            yield f, Case(-1, 0, 0, 0, q, "F", -1), f"750-{r}-{f}"
            yield f, Case(-1, 0, 0, 0, q, "F", 0, -3, 0), f"400-{r}-{f}"
            if f == "ESL":
                for col in (1, 3, 5, 7):
                    yield f, Case(-1, 0, 0, 0, q, "F", 0, col, 0, 0), (
                        "one-even" if col % 4 == 1 else "three-even"
                    )
            else:
                for col in (1, 3, 5, 7):
                    yield f, Case(-1, 0, 0, 0, q, "F", 0, col, 0), (
                        "one-" if col % 4 == 1 else "three-"
                    ) + f
    for q in (0, 2, 4, 6):
        r = 2 if q == 6 else q
        yield "E", Case(-1, 0, 0, 0, q, "F", 0, -2, -3), f"196-{r}"


def cover(rows):
    checked = remaining = 0
    assert {here / (tag + ".gz") for _, _, tag in rows} == set(here.glob("*.gz"))
    for b in set(item[1] for item in rows):
        assert b.mode == "F" and (b.region, b.half, b.third) == (0, 0, 0)
        for x in range(48):
            z = 3 * (x % 2) + x % 3
            q = (x // 2) % 8
            if (q if z == 1 and not q % 2 else -2) == b.q336:
                assert b.admitted(336, x % 24, z)
    for f, q, z, c, s, h in product(
        ("ELL", "ELS", "ESL", "ESS"),
        (-2, 0, 2, 4, 6),
        (-1, 0),
        range(-1, 8),
        (-1, 0, 1),
        (0, 1),
    ):
        hits = 0
        for flags, b, tag in rows:
            if not f.startswith(flags) or q != b.q336:
                continue
            if b.zone not in (-2, z):
                continue
            if b.column not in (-2, c) and not (
                b.column == -3 and (c == -1 or not c % 2)
            ):
                continue
            if b.side not in (-2, s) and not (b.side == -3 and s != 0):
                continue
            if b.h396 not in (-1, h):
                continue
            hits += 1
        residual = (
            f == "ESL"
            and q != -2
            and z == 0
            and c in (1, 3, 5, 7)
            and s == 0
            and h == 1
        )
        assert hits == 1 - int(residual), (f, q, z, c, s, h, hits)
        checked += hits
        remaining += residual
    print("cells", checked, "residual", remaining)
    assert remaining == 16 and checked + remaining == 2160


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    assert core.low is original and core.weights is ordinary
    assert key == "1111Y"
    verifier.start(*map(Path, sys.argv[1:3]))
    shapes("333T")
    rows = list(plan())
    cover(rows)
    core.low = low
    core.weights = widths
    results = []
    try:
        for flags, b, tag in rows:
            print("750", b.zone, "400", b.column, "196", b.side, "396", b.h396, end=" ")
            results.append(evaluate("333T", here / (tag + ".gz"), flags, b, None))
    finally:
        core.low = original
        core.weights = ordinary
    print(
        "files",
        len(set(t for _, _, t in rows)),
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
