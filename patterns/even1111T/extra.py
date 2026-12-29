"""The last F comparison for 331T ESL with 336 in region 1, even half."""

from dataclasses import dataclass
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


@dataclass(frozen=True)
class Case(Branch):
    # None puts 750 outside region 0, with 400 free.
    # Otherwise 750 is in region 0. Then -1 puts 400 on the small parity.
    column: int | None = None

    def extra(self, z, q, y):
        return (
            super().extra(z, q, y)
            + 8 * (z == 0 and self.column is not None)
            + 40 * (q == self.column)
        )


def widths(z, l, u, orient, caps, n, *args, **kwargs):
    if not z:
        return ordinary(z, l, u, orient, caps, n, *args, **kwargs)
    assert z == 1 and orient == "1111" and kwargs["align112"]
    b = kwargs["physical"]
    return physical(l, u, caps, n, -1, -1, True, -1, b.q336, True, b.column)


def low(g, k, L, *args, **kwargs):
    (b,) = (v for v in args if isinstance(v, Case))
    v = restrict(g, k, L, *args, **kwargs, locations={330: "1", 378: "1", 396: "1"})
    for m in (400, 750):
        assert m in core.mixed
        t = gcd(24, m)
        fees = [sum(L[pos, m] for pos in core.positions(t, r)) for r in range(t)]
        if m == 750:
            assert t == 6
            best = max(fees[r] for r in (3, 4, 5)) if b.column is None else fees[0]
        elif b.column is None:
            continue
        else:
            assert t == 8
            best = max(fees[1::2]) if b.column == -1 else fees[2 * b.column % 8]
        v -= core.Q(max(fees) - best, core.S)
    assert v >= 0
    return v


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    assert core.low is original and core.weights is ordinary
    assert key == "1111Y"
    verifier.start(*map(Path, sys.argv[1:3]))
    shapes("331T")
    results = []
    paths = set()
    root = here / "extra" / "331T"
    core.low = low
    core.weights = widths
    try:
        for q, c in product(range(0, 8, 2), (None, *range(-1, 8))):
            b = Case(-1, 0, 0, 0, q, "F", c)
            ref = "out" if c is None else str(c if c <= 4 else c - 4)
            path = root / f"{2 if q==6 else q}-{ref}.gz"
            paths.add(path)
            print("400", c, end=" ")
            results.append(evaluate("331T", path, "ESL", b, None))
    finally:
        core.low = original
        core.weights = ordinary
    assert paths == set(root.glob("*.gz")) and len(paths) == 21 and len(results) == 40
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
