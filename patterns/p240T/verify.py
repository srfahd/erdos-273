"""The two leaves at depth three share the digit of 150 in 011-G."""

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
    def admitted(self, m, r, z):
        if m == 180:
            return super().admitted(m, r, z)
        assert m == 240
        return z == 0 and (r // 2) % 4 == 3

    def extra(self, z, q, y):
        full = super().extra(z, q, y)
        if z != 0:
            return full
        hit = q % 2 == 0 or q % 4 == 1 or q == self.octant
        active = y == 0 or q % 2 == 1 and y % 3 == 1
        if self.method == "PC":
            return full - 8 * (q % 2 == 1 and not (hit and active))
        return full - 8 * (
            (hit and not active) if self.method == "PH" else (active and not hit)
        )

    @cache
    def loss(self, z, level, arm, cap, n):
        bands, excess = base.Position.loss(self, z, level, arm, cap, n)
        assert n == 81 and not excess and self.region240 == 0 and self.octant == 3
        if z:
            return bands, excess
        qs = [q for q in range(8) if q % 2 ** (level - 1) == arm]
        amount = 8 * sum(
            int(q % 2 == 0) + 4 * int(q % 4 == 1) + 4 * int(q == self.octant)
            for q in qs
        )
        if cap <= 648 and self.method == "PH":
            amount = (
                8 * 9 * sum(q % 2 == 0 or q % 4 == 1 or q == self.octant for q in qs)
            )
        if cap <= 688 and self.method == "PG":
            amount = 8 * sum(4 if q % 2 else 1 for q in qs)
        if self.method == "PC":
            amount = 8 * sum(
                (
                    4 + 5 * (cap <= 688)
                    if q != 7
                    else 4 * (cap <= 688) + 5 * (cap <= 488)
                )
                for q in qs
                if q % 2
            )
        return bands, Q(amount, 9 * len(qs) * (1000 - cap))


def widths(z, level, arm, orient, caps, n, *args, **kwargs):
    branch = kwargs["physical"]
    assert orient == "1010" and n == 81 and kwargs["align112"]
    if z == 0:
        return base.ordinary(z, level, arm, orient, caps, n, *args, **kwargs)
    assert z == 1 and branch.region240 == 0
    return base.new_widths(level, arm, caps, branch.marked, branch.column)


def run(child=False):
    modes = ("PC",) if child else ("PH", "PG")
    assert set(sys.argv[4:]) <= {"--fast", "--paired", "--cross"}
    grid = sys.argv[3]
    assert grid in ("333T", "555T")
    base.verifier.start(*map(Path, sys.argv[1:3]))
    base.shapes(grid)
    original = base.grid, core.weights, core.low
    paths, rows = set(), []
    try:
        base.grid, core.weights, core.low = grid, widths, prior.restrict
        for b, c, s in product("LS", "LS", range(8)):
            f = "E" + b + c
            t = s - 4 if s in (4, 5, 6) else s
            path = here / grid / (f + "-" + str(t) + ".gz")
            paths.add(path)
            line = []
            for mode, q in product(modes, range(0, 8, 2)):
                branch = Case(3, 0, 1, 1, mode, q, "0", s, -1)
                n, d, gap = prior.evaluate(grid, branch, f, path)
                rows.append((n, d, gap))
                line.append(gap)
            print(grid, f, s, n, d, *line, flush=True)
    finally:
        base.grid, core.weights, core.low = original
    assert paths == set((here / grid).glob("*.gz")) and len(paths) == 20
    assert len(rows) == 128 * len(modes)
    print("files", len(paths), "comparisons", len(rows))
    print("tests", sum(x[0] for x in rows), "double events", sum(x[1] for x in rows))
    print("minimum", min(x[2] for x in rows))
    print("PASS")


if __name__ == "__main__":
    run()
