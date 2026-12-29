"""Reprice the three simultaneous deletions on each of the eight physical profiles."""

from functools import cache
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pure576.transfer import adjusted, core, here, verifier, compare, shapes, audit
from pure576.triple import combined


def remove_three(grid, records):
    before = adjusted(grid, records)

    @cache
    def geometry(cut, z, l, u):
        shape, prices = before(cut, z, l, u)
        fees = dict(prices)
        for m in (768, 1152, 1296):
            assert m in fees
            fees[m] = 0
        return shape, fees

    return geometry


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    verifier.start(*map(Path, sys.argv[1:3]))
    original = core.geometry
    grid = "333D"
    shapes(grid)
    widths = set()
    results = []
    for name, records in sorted(combined().items()):
        try:
            core.geometry = remove_three(grid, records)
            for branch in ("H1", "G270"):
                marks = []
                for b, c in product("LS", repeat=2):
                    path = here / branch / f"{grid}-1010Y-E{b}{c}.gz"
                    n, d, gap, restored, _, other, _ = compare(
                        grid, path, widths, branch
                    )
                    assert restored == other < 0
                    results.append((n, d, restored))
                    marks.append(restored)
                print(*name, branch, *marks, flush=True)
        finally:
            core.geometry = original
    assert len(results) == 64
    for job in sorted(widths):
        audit(*job)
    print(
        "tests",
        sum(n for n, d, m in results),
        "double events",
        sum(d for n, d, m in results),
        "widths",
        len(widths),
    )
    print("comparisons", len(results), "maximum", max(m for n, d, m in results))
    print("PASS")


if __name__ == "__main__":
    run()
