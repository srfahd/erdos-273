"""Force labels and parities by bounding one address at a time in 1110Y."""

from fractions import Fraction as Q
from functools import partial
from pathlib import Path
from math import gcd
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from digit1110Y.verify import (
    core,
    verifier,
    grids,
    shapes,
    restrict,
    original,
    key,
    fees,
    widths,
    ordinary,
)

necessary = (
    180,
    196,
    240,
    280,
    400,
    420,
    432,
    490,
    540,
    576,
    600,
    630,
    640,
    660,
    672,
    700,
    750,
    756,
    768,
    810,
    990,
    1008,
    1050,
    1152,
    1296,
    1320,
)
large = (280, 420, 490, 630, 1050)
small = (432, 576)


def reductions(g, L, target):
    def amounts(m):
        assert (m in core.mixed) != (m in core.retained(g))
        return [
            sum(L[pos, m] for pos in core.positions(gcd(24, m), r))
            for r in range(gcd(24, m))
        ]

    def change(m, parity):
        a = amounts(m)
        return max(a) - max(a[parity::2])

    if target == 0:
        yield from (max(amounts(m)) for m in necessary)
        yield from (change(m, 1) for m in large)
        yield from (change(m, 0) for m in small)
    else:
        assert target in (750, 180)
        a = amounts(336)
        save = max(a) - max(a[4], a[16])
        save += sum(change(m, 0) for m in large)
        save += sum(change(m, 1) for m in small)
        if target == 180:
            save += change(750, 0)
        yield save + change(target, 1)


def compare(g, flags, cert, target):
    jobs = {}
    tests = double = weight = 0
    for row, v in cert:
        if row[0] != "p":
            continue
        pair = core.request(g, row, key)
        cost = fees(pair, *row[1:4], "F")
        assert jobs.setdefault(pair, cost) == cost
        weight += v
        tests += 1
        double += pair[1]
    margins = []

    def limited(grid, k, L, *args, **kwargs):
        v = restrict(
            grid, k, L, *args, **kwargs, locations={330: "1", 378: "1", 396: "1"}
        )
        amounts = list(reductions(g, L, target))
        assert grid == g and len(amounts) == (1 if target else 33)
        margins.extend(amounts)
        assert 0 <= min(amounts) <= max(amounts) <= v * core.S
        return v - Q(min(amounts), core.S)

    assert core.low is original and weight > 0
    core.low = limited
    try:
        m = core.check(
            g,
            key,
            cert,
            jobs,
            verifier.B,
            keep70=True,
            boost=True,
            parity112="E",
            parity352=flags[1],
            parity448=flags[2],
            tail_grid=True,
            extra44=g != "330T",
        )
    finally:
        core.low = original
    assert m > 0
    return tests, double, m, len(margins)


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    assert core.weights is ordinary and key == "1110Y"
    assert len(set(necessary)) == 26 and set(large + small) <= set(necessary)
    verifier.start(*map(Path, sys.argv[1:3]))
    files = set()
    results = []
    core.weights = partial(widths, region=-1, octant=-2)
    try:
        for target in (0, 750, 180):
            block = []
            for g in grids:
                shapes(g)
                for flags in ("ELL", "ELS", "ESL", "ESS"):
                    name = f"{g}-{key}-{flags}.gz"
                    path = here / f"{target}-{name}"
                    if not path.exists():
                        path = here.parent / "digit1110Y" / name
                    files.add(path)
                    cert = json.load(gzip.open(path))
                    r = compare(g, flags, cert, target)
                    block.append(r)
                    print(target, g, flags, *r, flush=True)
            assert len(block) == 36
            print("stage", target, "minimum", min(r[2] for r in block))
            results += block
    finally:
        core.weights = ordinary
    assert set(here.glob("*.gz")) == {p for p in files if p.parent == here}
    assert len(files) == 56
    print(
        "files",
        len(files),
        "vectors evaluated",
        len(results),
        "tests",
        sum(r[0] for r in results),
        "double events",
        sum(r[1] for r in results),
        "bounds",
        sum(r[3] for r in results),
    )
    print("minimum", min(r[2] for r in results))
    print("PASS")


if __name__ == "__main__":
    run()
