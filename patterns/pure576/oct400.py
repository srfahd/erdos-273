"""The octant of 400 under 011-G with 750 in region 0 of 333D."""

from dataclasses import dataclass
from itertools import product
from math import gcd
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pure576 import first as base

core = base.core
folder = base.here / "oct400"


@dataclass(frozen=True)
class Mark(base.Case):
    at400: int | None = None

    def extra(self, z, q, y):
        return super().extra(z, q, y) + 8 * (z == 0) + 40 * (q == self.at400)


def restrict(grid, key, L, *args, **kwargs):
    (branch,) = (item for item in args if isinstance(item, Mark))
    charge = base.restrict(grid, key, L, *args, **kwargs)
    for m in (400, 750):
        assert m in base.unrestricted
        t = gcd(24, m)
        fees = [sum(L[pos, m] for pos in core.positions(t, r)) for r in range(t)]
        if m == 750:
            assert t == 6
            best = fees[0]
        else:
            assert t == 8
            s = branch.at400
            best = max(fees[1::2]) if s is None else fees[2 * s % 8]
        charge -= base.Q(max(fees) - best, core.S)
    assert charge >= 0
    return charge


def widths(z, level, arm, orient, caps, n, *args, **kwargs):
    branch = kwargs["physical"]
    if z == 0:
        return base.widths(z, level, arm, orient, caps, n, *args, **kwargs)
    assert z == 1 and orient == "1010" and n == 81 and kwargs.get("align112")
    return base.new_widths(level, arm, caps, branch.marked, branch.at400)


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    base.verifier.start(*map(Path, sys.argv[1:3]))
    base.shapes(base.grid)
    checks = set()
    files = set()
    results = []
    try:
        core.weights, core.low = widths, restrict
        for s, q, c in product([None, *range(8)], range(0, 8, 2), "LS"):
            flags = "ES" + c
            branch = Mark(-1, 0, 1, 1, "G", q, s)
            name = "S" if s is None else str(s if s <= 4 else s - 4)
            path = folder / (flags + "-" + name + ".gz")
            files.add(path)
            row = base.evaluate(branch, flags, path, checks)
            print(flags, s, q, *row, flush=True)
            results.append(row)
    finally:
        core.weights, core.low = base.ordinary, base.original_low
    assert files == set(folder.glob("*.gz")) and len(files) == 12 and len(results) == 72
    print(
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
