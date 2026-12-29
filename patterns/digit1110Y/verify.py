"""The three possible digit patterns in the odd half of 1110Y."""

from fractions import Fraction as Q
from functools import partial
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from loc1110Y.verify import core, verifier, grids, shapes, restrict, original, key
from twins1111.verify import fees, digits
from why336Y.verify import widths, ordinary


def compare(g, flags, cert, mode):
    jobs = {}
    tests = double = weight = 0
    bonus = Q()
    for row, v in cert:
        if row[0] != "p":
            continue
        pair = core.request(g, row, key)
        z, l, u = row[1:4]
        cost = fees(pair, z, l, u, mode)
        assert jobs.setdefault(pair, cost) == cost
        weight += v
        tests += 1
        double += pair[1]
        if mode == "H" and not z and core.inside(1, l, u):
            n = len(pair[0][0][0])
            assert n == 81 - int(g == "330T")
            bonus += v * Q(40 * (n - 9), 24 * 81 * (1000 - row[4]))

    def limited(*args, **kwargs):
        # Deduct the credit from the total charge once, after address selection.
        v = restrict(*args, **kwargs, locations={330: "1", 378: "1", 396: "1"})
        assert 0 <= bonus <= v
        return v - bonus

    assert core.low is original and weight > 0
    core.low = limited
    try:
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
            extra44=g != "330T" and mode != "H",
        )
    except AssertionError as err:
        ((label, gap),) = err.args
        assert mode == "F" and label == key and gap < 0
        margin = gap * 10**15 // weight
    finally:
        core.low = original
    assert margin < 0 if mode == "F" else margin > 0
    return tests, double, margin


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    assert core.weights is ordinary and key == "1110Y"
    verifier.start(*map(Path, sys.argv[1:3]))
    digits()
    seen = set()
    results = []
    core.weights = partial(widths, region=-1, octant=-2)
    try:
        for g in grids:
            shapes(g)
            for flags in ("ELL", "ELS", "ESL", "ESS"):
                path = here / f"{g}-{key}-{flags}.gz"
                seen.add(path)
                cert = json.load(gzip.open(path))
                for mode in "HJF":
                    r = compare(g, flags, cert, mode)
                    results.append(r)
                    print(g, flags, mode, *r, flush=True)
    finally:
        core.weights = ordinary
    assert seen == set(here.glob("*.gz")) and len(seen) == 36
    wins = [m for t, d, m in results if m > 0]
    assert len(wins) == 72
    print(
        "files",
        len(seen),
        "comparisons",
        len(results),
        "tests",
        sum(t for t, d, m in results),
        "double events",
        sum(d for t, d, m in results),
    )
    print(
        "positive",
        len(wins),
        "minimum positive",
        min(wins),
        "maximum negative",
        max(m for t, d, m in results if m < 0),
    )
    print("PASS")


if __name__ == "__main__":
    run()
