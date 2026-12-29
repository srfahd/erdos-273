"""Physical comparisons for 011-G on the two grids with 486 next to 108."""

from pathlib import Path
from dataclasses import dataclass
from functools import cache
from itertools import product
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from common180T import verify as prior
from common180T.verify import Q, base, core


@dataclass(frozen=True)
class Case(prior.Case):
    region240: int = -1

    def admitted(self, m, r, z):
        if m == 180 or self.region240 < 0:
            return super().admitted(m, r, z)
        assert m == 240
        if self.region240 == 3:
            return z in (3, 5)
        return z == self.region240 and r // 2 % 4 == self.octant % 4

    @cache
    def loss(self, z, level, arm, cap, n):
        bands, excess = super().loss(z, level, arm, cap, n)
        assert n == 81
        if z != 0 or self.method in ("G", "one"):
            return bands, excess
        qs = [q for q in range(8) if q % 2 ** (level - 1) == arm]
        if self.method == "Y0":
            amount = 40 * sum(q % 2 == 0 for q in qs)
        elif self.method == "even":
            assert self.region240 == 0 and self.octant % 2 == 0
            amount = 200 * (self.octant in qs)
        else:
            assert self.method == "odd" and self.region240 == 0 and self.octant % 4 == 3
            amount = 4 * 80 * (self.octant in qs)
        credit = Q(amount, 9 * len(qs) * (1000 - cap))
        assert credit >= excess
        return bands, credit


def plan(grid):
    if grid == "333T":
        for col in range(8):
            yield "Y0" + str(col if col <= 4 else col - 4), Case(
                -1, 0, 1, 1, "Y0", None, "0", col
            )
    else:
        yield "Y0", Case(-1, 0, 1, 1, "Y0", None, "0")
    yield "S400", Case(-1, 0, 1, 1, "G", None, "0", -2)
    yield "small", Case(-1, 0, 1, 1, "G", None, region240=3)
    for q in range(8):
        yield ("A" if q % 2 == 0 else "B" if q % 4 == 1 else "C"), Case(
            q, 0, 1, 1, "G", None, region240=1
        )
        if q % 4 == 1:
            yield "one", Case(q, 0, 1, 1, "one", None, region240=0)
        else:
            m = "odd" if q % 2 else "even"
            yield m, Case(q, 0, 1, 1, m, None, "0", region240=0)


def run():
    from dataclasses import replace

    assert set(sys.argv[4:]) <= {"--fast", "--paired", "--cross"}
    grid = sys.argv[3]
    assert grid in ("333T", "555T")
    base.verifier.start(*map(Path, sys.argv[1:3]))
    base.shapes(grid)
    for z in range(2):
        assert core.geometry(grid, z, 1, 0)[0][0] == (128,) * 81
    old = base.grid, core.weights, core.low
    paths = set()
    results = []
    try:
        base.grid, core.weights, core.low = grid, prior.widths, prior.restrict
        for name, obj in plan(grid):
            for i, j in product("LS", repeat=2):
                flags = "E" + i + j
                path = here / "weights" / (grid + "-" + name + "-" + flags + ".gz")
                paths.add(path)
                row = []
                for q in range(0, 8, 2):
                    case = replace(obj, marked=q)
                    t, d, v = prior.evaluate(grid, case, flags, path)
                    results.append((t, d, v))
                    row.append(v)
                assert len(row) == 4
                print(name, obj.octant, flags, t, d, *row, flush=True)
    finally:
        base.grid, core.weights, core.low = old
    assert paths == set((here / "weights").glob(grid + "-*.gz"))
    assert len(results) == (416 if grid == "333T" else 304)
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
