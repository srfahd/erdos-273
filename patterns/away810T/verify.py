"""The odd half of 540 in R0 and 810 outside R0."""

from dataclasses import dataclass
from functools import cache
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from bands810T import verify as bands
from child280T import verify as child
from child280T.verify import core, base, Q

grid = "333T"


@dataclass(frozen=True)
class Mark(child.Branch):
    dest: str = "R"

    def extra(self, z, q, y):
        return super().extra(z, q, y) + 200 * (z == 0 and q % 2 and y == 2)

    @cache
    def loss(self, z, level, arm, cap, n):
        if z == 1 and self.dest == "R":
            return bands.labels(level, arm, cap, -1, -1, 0)
        return super().loss(z, level, arm, cap, n)


def low(g, k, L, *args, **kw):
    (branch,) = (obj for obj in args if isinstance(obj, Mark))
    charge = child.low(g, k, L, *args, **kw)
    for m, t, allowed in (
        (540, 12, (6,)),
        (810, 6, (4,) if branch.dest == "R" else (3, 5)),
    ):
        assert m in base.unrestricted
        fees = [sum(L[p, m] for p in core.positions(t, r)) for r in range(t)]
        charge -= Q(max(fees) - max(fees[r] for r in allowed), core.S)
    return charge


def limits(z, l, u, orient, caps, n, *args, **kw):
    branch = kw["physical"]
    if z == 1 and branch.dest == "R":
        assert n == 81 and branch.column == -1 and branch.marked is None
        return bands.widths(l, u, caps, -1, True)
    return child.limits(z, l, u, orient, caps, n, *args, **kw)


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
        base.grid, core.weights, core.low = grid, limits, low
        for dest, b, c in product("SR", "LS", "LS"):
            branch = Mark(3, 0, 1, 1, "G", None, "0", dest=dest)
            flags = "E" + b + c
            path = here / f"{dest}-{flags}.gz"
            paths.add(path)
            row = child.evaluate(grid, branch, flags, path)
            results.append(row)
            print(dest, flags, *row, flush=True)
    finally:
        base.grid, core.weights, core.low = old
    assert paths == set(here.glob("*.gz")) and len(results) == 8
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
