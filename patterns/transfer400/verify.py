"""Signed comparisons for a fixed choice of octants on four T tuples."""

from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from pure576.oct400 import Mark, widths, restrict, base, core
from pure576.remaining import comparison


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    base.verifier.start(*map(Path, sys.argv[1:3]))
    branch = Mark(-1, 0, 1, 1, "G", 2, 1)
    original = base.grid, core.weights, core.low
    paths = set()
    results = []
    positive = set()
    try:
        core.weights, core.low = widths, restrict
        for grid in ("333T", "335T", "553T", "555T"):
            base.grid = grid
            base.shapes(grid)
            for z in (0, 1):
                assert core.geometry(grid, z, 1, 0)[0][0] == (128,) * 81
            for flags in ("ESL", "ESS"):
                path = here / (grid + "-" + flags + ".gz")
                paths.add(path)
                row = comparison(branch, flags, path, set())
                assert row[2] != 0
                if row[2] > 0:
                    positive.add((grid, flags))
                results.append(row)
                print(grid, flags, *row, flush=True)
    finally:
        base.grid, core.weights, core.low = original
    assert positive == {("335T", "ESL"), ("553T", "ESL"), ("553T", "ESS")}
    assert paths == set(here.glob("*.gz")) and len(results) == 8
    print(
        "tests",
        sum(x[0] for x in results),
        "double events",
        sum(x[1] for x in results),
        "positive",
        sum(x[2] > 0 for x in results),
    )
    print("PASS")


if __name__ == "__main__":
    run()
