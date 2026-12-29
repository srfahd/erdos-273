"""Force the two digits at 180 and 270 when their ternary bands are disjoint."""

from dataclasses import dataclass
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pure576 import first as base

core = base.core
folder = base.here / "outside180"


@dataclass(frozen=True)
class Outside(base.Case):
    credit: int | None = None

    def loss(self, z, level, arm, cap, n):
        bands, excess = super().loss(z, level, arm, cap, n)
        if z == 0 and self.credit is not None:
            assert self.credit in (0, 1) and self.method in ("F", "G")
            assert self.third == 1 and excess == 0 and n == 81
            qs = [q for q in range(8) if q % 2 ** (level - 1) == arm]
            count = sum(q % 4 == 1 if self.credit else q % 2 == 0 for q in qs)
            excess = base.Q(40 * count, len(qs) * 9 * (1000 - cap))
        return bands, excess


def plan():
    for h, m in ((0, "T"), (0, "F"), (0, "A"), (1, "T"), (1, "Y")):
        yield f"0{h}1-{m}", Outside(-1, 0, h, 1, m, credit=1 if m == "F" else None)
    for h in (0, 1):
        yield "011-H" + str(h), Outside(-1, 0, 1, 1, "G", credit=h)


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    base.verifier.start(*map(Path, sys.argv[1:3]))
    original = base.grid, core.weights, core.low
    checks = set()
    files = set()
    results = []
    try:
        core.weights, core.low = base.widths, base.restrict
        for grid in ("333D", "555D"):
            base.grid = grid
            base.shapes(grid)
            for name, branch in plan():
                for b, c in product("LS", repeat=2):
                    flags = "E" + b + c
                    path = folder / (grid + "-" + name + "-" + flags + ".gz")
                    files.add(path)
                    row = base.evaluate(branch, flags, path, checks)
                    print(grid, name, flags, *row, flush=True)
                    results.append(row)
    finally:
        base.grid, core.weights, core.low = original
    for check in checks:
        base.audit(*check)
    assert files == set(folder.glob("*.gz")) and len(files) == len(results) == 56
    print(
        "comparisons",
        len(results),
        "tests",
        sum(x[0] for x in results),
        "double events",
        sum(x[1] for x in results),
    )
    print("region 0 checks", len(checks), "minimum", min(x[2] for x in results))
    print("PASS")


if __name__ == "__main__":
    run()
