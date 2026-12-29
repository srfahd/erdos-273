"""Transfer the 1010Y-ESS weights to each physical profile after two deletions."""

from functools import cache
from math import gcd, lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pure576.confirm import core, here, verifier, compare, shapes, N, Q, audit
from pure576.profiles import frames, combined, bounds, caps
from smallpair.domain import up


def adjusted(grid, records):
    small = {z: bounds(trees) for z, trees in zip((3, 5), records)}
    original = core.geometry

    @cache
    def geometry(cut, z, l, u):
        assert cut == grid
        shape, fees = original(cut, z, l, u)
        costs = dict(fees)
        costs[432] = costs[576] = 0
        if z < 2:
            return shape, costs
        w, lim = small[z]
        w = tuple(v for v in w if v)
        assert tuple(sorted(w, reverse=True)) == w
        assert all(a <= b for a, b in zip(w, shape[0])) and len(w) <= len(shape[0])
        for m in fees:
            c = 256 // gcd(256, m)
            n = 243 // gcd(243, m)
            cells = sum(min(v, c) for v in w[:n])
            if n <= 27:
                b = {27: 2, 9: 3, 3: 4, 1: 5}[n]
                cells = min(cells, lim[b][caps.index(c)])
            costs[m] = min(costs[m], up(Q(cells, lcm(m, N))))
        return (w, 5), costs

    return geometry


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    verifier.start(*map(Path, sys.argv[1:3]))
    frames()
    original = core.geometry
    widths = set()
    for x in (3, 5):
        grid = str(x) * 3 + "D"
        shapes(grid)
        path = here / "w" / f"{grid}-1010Y-ESS.gz"
        for name, records in sorted(combined(x).items()):
            try:
                core.geometry = adjusted(grid, records)
                marks = []
                for branch in ("H1", "G270"):
                    n, d, gap, restored, _, other, _ = compare(
                        grid, path, widths, branch
                    )
                    assert restored == other < 0
                    marks.append(restored)
                print(grid, *name, *marks, flush=True)
            finally:
                core.geometry = original
    for job in sorted(widths):
        audit(*job)
    print("widths", len(widths))
    print("PASS")


if __name__ == "__main__":
    run()
