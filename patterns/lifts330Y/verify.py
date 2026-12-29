"""Conditional lift counts at 330 in the 1110Y frame."""

from fractions import Fraction as Q
from functools import partial
from pathlib import Path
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
from lifts330 import verify as old


def charge(g, k, L, *args, **kwargs):
    v = restrict(g, k, L, *args, **kwargs, locations={330: "1", 378: "1", 396: "1"})
    p = [sum(L[pos, 336] for pos in core.positions(24, r)) for r in range(24)]
    return v - Q(max(p) - max(p[4], p[16]), core.S)


def compare(g, flags, mode, path):
    with gzip.open(path) as src:
        cert = json.load(src)
    jobs = {}
    count = double = 0
    for row, v in cert:
        if row[0] != "p":
            continue
        req, flag = pair = core.request(g, row, key)
        z, l, u = row[1:4]
        if z == 1:
            n = len(req[0][0])
            assert n == 81 - (g[2] == "1") and len(set(req[0][0])) == 1
            if mode == "triple":
                f = (old.shorter if n == 80 else old.reduced)(req, flag)
            else:
                assert mode in ("single", "same")
                f = (old.direct_pair if n == 80 else old.pair)(req, flag, mode)
        else:
            f = fees(pair, z, l, u, "F")
        assert jobs.setdefault(pair, f) == f
        count += 1
        double += flag
    margin = core.check(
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
    assert count > 0 and margin > 0
    return count, double, margin


three = {
    "333D": ("ELS", "ESS"),
    "555D": ("ELL", "ELS", "ESS"),
    "331T": ("ELS",),
    "335T": ("ELS",),
    "551T": ("ELL", "ELS", "ESS"),
    "553T": ("ELS", "ESS"),
}


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    assert old.core is core and key == "1110Y"
    assert core.low is original and core.weights is ordinary
    verifier.start(*map(Path, sys.argv[1:3]))
    results, files = [], set()
    core.low = charge
    core.weights = partial(widths, region=-1, octant=-2)
    try:
        for g in grids:
            shapes(g)
            for flags in ("ELL", "ELS", "ESL", "ESS"):
                modes = ("triple",) if flags in three.get(g, ()) else ("single", "same")
                for mode in modes:
                    name = f"{g}-{key}-{flags}.gz"
                    path = here / mode / name
                    if not path.exists():
                        path = here.parent / "digit1110Y" / name
                    files.add(path)
                    out = compare(g, flags, mode, path)
                    print(g, flags, mode, *out, flush=True)
                    results.append(out)
    finally:
        core.low = original
        core.weights = ordinary
    print(
        "PASS",
        len(results),
        len(files),
        sum(t for t, d, m in results),
        sum(d for t, d, m in results),
        min(m for t, d, m in results),
    )


if __name__ == "__main__":
    run()
