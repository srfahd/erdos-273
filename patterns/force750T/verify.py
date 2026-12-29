"""Force 750 into region zero on 333T and 555T in the common digit branch."""

from pathlib import Path
import sys
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from common180T.verify import core, base, widths, restrict, Case, evaluate


def run():
    assert set(sys.argv[4:]) <= {"--fast", "--paired", "--cross"}
    g = sys.argv[3]
    assert g in ("333T", "555T")
    base.verifier.start(*map(Path, sys.argv[1:3]))
    base.shapes(g)
    for z in range(2):
        assert core.geometry(g, z, 1, 0)[0][0] == (128,) * 81
    prev = base.grid, core.weights, core.low
    files = set()
    counts = []
    try:
        base.grid, core.weights, core.low = g, widths, restrict
        for b, c, s in product("LS", "LS", (-2, *range(8))):
            flags = "E" + b + c
            col = "S" if s == -2 else str(s if s <= 4 else s - 4)
            path = here / g / (flags + "-" + col + ".gz")
            files.add(path)
            marks = []
            for q in (0, 2, 4, 6):
                branch = Case(-1, 0, 1, 1, "G", q, "135", s, -1)
                n, d, gap = evaluate(g, branch, flags, path)
                counts.append((n, d, gap))
                marks.append(gap)
            print(g, flags, s, n, d, *marks, flush=True)
    finally:
        base.grid, core.weights, core.low = prev
    assert (
        files == set((here / g).glob("*.gz"))
        and len(files) == 24
        and len(counts) == 144
    )
    print("files", len(files), "comparisons", len(counts))
    print(
        "tests", sum(x[0] for x in counts), "double events", sum(x[1] for x in counts)
    )
    print("minimum", min(x[2] for x in counts))
    print("PASS")


if __name__ == "__main__":
    run()
