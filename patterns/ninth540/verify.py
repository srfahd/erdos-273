"""Resolve the remaining octants at 336 and 400 in 333T by locating 540."""

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import cache
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from evenTwins333 import verify as base
from evenTwins333.verify import (
    Case,
    core,
    verifier,
    shapes,
    original,
    ordinary,
    entry,
    lengths,
    mean,
    avg,
    key,
    evaluate,
)


@dataclass(frozen=True)
class Mark(Case):
    half540: int = -1
    ninth: int = -1
    zone540: int = 0

    def extra(self, z, q, y):
        return super().extra(z, q, y) + 200 * (
            z == self.zone540 and q % 2 == self.half540 and y == self.ninth
        )


def low(g, k, L, *args, **kwargs):
    (b,) = (v for v in args if isinstance(v, Mark))
    v = base.low(g, k, L, *args, **kwargs)
    assert 540 in core.mixed
    fees = [sum(L[pos, 540] for pos in core.positions(12, r)) for r in range(12)]
    if b.zone540 == 3:
        best = max(fees[r] for r in (3, 5, 9, 11))
    elif b.zone540 == 1:
        best = fees[4 + 6 * b.half540]
    elif b.half540 == -1:
        best = max(fees[r] for r in (3, 4, 5, 9, 10, 11))
    else:
        best = fees[6 * b.half540]
    v -= Q(max(fees) - best, core.S)
    assert v >= 0
    return v


@cache
def region0(l, u, caps, b):
    qs = range(u, 8, 2 ** (l - 1))

    def cell(q, y):
        a, t, c = lengths(0, q % 4, y, 1, 1, 1, 1, 0)
        a += Q(b.extra(0, q, y), 1000)
        t += Q(q == 0, 7) + Q(q % 2 == b.side, 49)
        k = 2 + (q % 4 == 1) + Q(1 + q % 2, 5)
        if q % 2 == 0 and y % 3 == 0:
            k = 3
        return entry((a, t, c), caps, 0, k)

    values = [[cell(q, y) for q in qs] for y in range(9)]
    high, pure = Counter(), Counter()
    for bits in values[0][0]:
        rows = [sorted((e[bits] for e in row), reverse=True) for row in values]
        for i in range(1 if bits is None else l, 5):
            w = 2 ** (4 - max(i, l))
            lo = 0 if bits is None else w // 2
            sums = sorted(mean(row[lo:w]) for row in rows)
            if bits is None:
                pure[i, False], pure[i, True] = sums[-1], avg(sums)
            else:
                high[i, bits, False], high[i, bits, True] = sums[-1], avg(sums[:6])
    return high, pure


def widths(z, l, u, orient, caps, n, *args, **kwargs):
    b = kwargs["physical"]
    assert n == 81 and orient == "1111" and kwargs["align112"] and b.mode == "F"
    if z == 0:
        return region0(l, u, caps, b)
    if b.zone540 == 1:
        return base.physical(
            l,
            u,
            caps,
            n,
            b.half540,
            b.ninth,
            True,
            b.h396,
            b.q336,
            True,
            b.column,
            b.side,
            ninth=True,
        )
    return base.widths(z, l, u, orient, caps, n, *args, **kwargs)


def mark(q, col, h, y, z=0):
    return Mark(-1, 0, 0, 0, q, "F", 0, col, 0, 1, h, y, z)


def plan():
    for q, col in product(range(0, 8, 2), range(1, 8, 2)):
        r = 2 if q == 6 else q
        if col % 4 == 1:
            yield mark(q, col, -1, -1), f"a-out-{r}"
            yield mark(q, col, 0, 0), f"a-same-{r}"
            yield mark(q, col, 0, 1), f"a-other-{2 if r == 2 else 4}"
        else:
            yield mark(q, col, -1, -1, 3), "b-small"
            for y in (0, 1):
                yield mark(q, col, 0, y), f"b-{y}-{r}"
                yield mark(q, col, 0, y, 1), "b-small"
                yield mark(q, col, 1, y, 1), f"b-r1-{q % 4}"
        for y in (0, 1):
            yield mark(q, col, 1, y), "odd"


def cover(rows):
    # Check all sixteen remaining octant pairs against every address
    # modulo lcm(4,27) for the placement of 540.
    for q, col in product(range(0, 8, 2), range(1, 8, 2)):
        group = [b for b, _ in rows if b.q336 == q and b.column == col]
        assert group
        for r in range(108):
            z = 3 * (r % 2) + (r % 3)
            if z not in (0, 1, 3, 5):
                continue
            h = (r // 2) % 2
            y = (r // 3) % 9
            flag = int(y % 3 != 0) if z == 0 else int(y != 0)
            hits = 0
            for b in group:
                if b.zone540 == 3:
                    hits += z in (3, 5)
                elif b.half540 == -1:
                    hits += z != 0
                else:
                    hits += (z, h, flag) == (b.zone540, b.half540, b.ninth)
            assert hits == 1


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    assert core.low is original and core.weights is ordinary and key == "1111Y"
    verifier.start(*map(Path, sys.argv[1:3]))
    shapes("333T")
    rows = list(plan())
    cover(rows)
    paths = {here / (tag + ".gz") for b, tag in rows}
    assert paths == set(here.glob("*.gz"))
    core.low = low
    core.weights = widths
    results = []
    try:
        for b, tag in rows:
            print("400", b.column, "540", b.zone540, b.half540, b.ninth, end=" ")
            results.append(evaluate("333T", here / (tag + ".gz"), "ESL", b, None))
    finally:
        core.low = original
        core.weights = ordinary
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
