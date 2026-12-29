"""Force a private point of 280 in region 0 in the half of 28."""

from pathlib import Path
import sys
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from last240T.verify import Case, prior, base, core, Q


def restrict(grid, key, L, *args, **kwargs):
    charge = prior.restrict(grid, key, L, *args, **kwargs)
    assert 280 in base.unrestricted
    actual = []
    allowed = []
    for r in range(8):
        choices = core.positions(8, r)
        actual.append(sum(L[p, 280] for p in choices))
        allowed.append(
            sum(L[p, 280] for p in core.positions(8, r) if r % 4 != 0 or p[0] != 0)
        )
    return charge - Q(max(actual) - max(allowed), core.S)


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    base.verifier.start(*map(Path, sys.argv[1:3]))
    old = base.grid, core.weights, core.low
    paths = set()
    results = []
    try:
        core.weights, core.low = prior.widths, restrict
        for g in ("333T", "555T"):
            base.grid = g
            base.shapes(g)
            for z in range(2):
                assert core.geometry(g, z, 1, 0)[0][0] == (128,) * 81
            for b, c, s in product("LS", "LS", (3, 7)):
                flags = "E" + b + c
                path = here / (g + "-" + flags + ".gz")
                paths.add(path)
                row = []
                for q in range(0, 8, 2):
                    case = Case(s, 0, 1, 1, "G", q, "0", region240=0)
                    t, d, m = prior.evaluate(g, case, flags, path)
                    results.append((t, d, m))
                    row.append(m)
                print(g, flags, s, t, d, *row, flush=True)
    finally:
        base.grid, core.weights, core.low = old
    assert paths == set(here.glob("*.gz")) and len(results) == 64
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
