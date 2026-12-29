"""Reprice the first 44 comparisons on each of the ten remaining D profiles."""

from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pure576 import first as base


def comparison(branch, flags, path, checks):
    try:
        return base.evaluate(branch, flags, path, checks)
    except AssertionError as error:
        # The common checker reports the exact unnormalized margin on failure.
        ((key, value),) = error.args
        assert key == base.key and value <= 0
        cert = json.load(gzip.open(path))
        tests = [(row, w) for row, w in cert if row[0] == "p"]
        weight = sum(w for row, w in tests)
        assert weight > 0
        doubles = sum(
            base.core.request(base.grid, row, key, physical=branch)[1] for row, w in tests
        )
        return len(tests), doubles, value * 10**15 // weight


def run():
    assert set(sys.argv[4:]) <= {"--fast", "--paired", "--cross"}
    grid = sys.argv[3]
    assert grid in ("333D", "555D")
    base.verifier.start(*map(Path, sys.argv[1:3]))
    base.shapes(grid)
    core = base.core
    original = base.grid, core.geometry, core.weights, core.low
    checks, files = set(), set()
    rows = []
    print("grid 432 576 common method octant ELL ELS ESL ESS")
    try:
        base.grid = grid
        core.weights = base.widths
        core.low = base.restrict
        for case, records in sorted(base.combined(int(grid[0])).items()):
            if (grid == "333D" and case == ("3n", "5", 0)) or (
                grid == "555D" and case[1] == "3n"
            ):
                continue
            core.geometry = original[1]
            core.geometry = base.adjusted(grid, records)
            for branch, name in base.plan():
                margins = []
                for b, c in product("LS", repeat=2):
                    flags = "E" + b + c
                    path = base.here / "first" / (flags + "-" + name + ".gz")
                    files.add(path)
                    row = comparison(branch, flags, path, checks)
                    rows.append(row)
                    margins.append(row[2])
                print(grid, *case, name, branch.marked, *margins, flush=True)
    finally:
        base.grid, core.geometry, core.weights, core.low = original
    assert len(rows) == 220 and len(files) == 40
    for job in checks:
        base.audit(*job)
    print("files", len(files), "comparisons", len(rows), "region 0 checks", len(checks))
    print("tests", sum(x[0] for x in rows), "double events", sum(x[1] for x in rows))
    print("positive", sum(x[2] > 0 for x in rows), "minimum", min(x[2] for x in rows))
    print("PASS")


if __name__ == "__main__":
    run()
