"""Parity of 400 and 600 for the two remaining codes with 750 in region 0."""

from fractions import Fraction as Q
from functools import partial
from pathlib import Path
from math import gcd
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from next180Y.verify import (
    core,
    verifier,
    shapes,
    original,
    key,
    widths,
    ordinary,
    fees,
    Placement,
    low,
)


def compare(code, label):
    reg, half, t = map(int, code)
    assert code in ("001", "110") and label in (400, 600)
    branch = Placement(-1, reg, half, t, -1, -1, 0)
    cert = json.load(gzip.open(here / f"{code}-{label}.gz"))
    jobs = {}
    tests = double = 0
    c1 = c3 = Q()
    for row, v in cert:
        if row[0] != "p":
            continue
        pair = core.request("333T", row, key, physical=branch)
        z, l, u = row[1:4]
        cost = fees(pair, z, l, u, "F")
        assert jobs.setdefault(pair, cost) == cost
        tests += 1
        double += pair[1]
        if z == 0:
            factor = Q(v, 216 * (1000 - row[4]))
            c1 += factor * 104 * core.inside(1, l, u)
            c3 += factor * (88 if l < 3 else 80) * core.inside(3, l, u)

    def limited(*args, **kwargs):
        v = low(*args, **kwargs, region=0, octant=-1)
        L = args[2]
        assert label in core.mixed
        d = gcd(24, label)
        a = [sum(L[pos, label] for pos in core.positions(d, i)) for i in range(d)]
        v -= Q(max(a) - max(a[1::2]), core.S)
        assert v >= min(c1, c3) >= 0
        return v - min(c1, c3)

    assert core.low is original and core.weights is ordinary
    core.low = limited
    core.weights = partial(widths, octant=-1)
    try:
        m = core.check(
            "333T",
            key,
            cert,
            jobs,
            verifier.B,
            keep70=True,
            boost=True,
            parity112="E",
            parity352="S",
            parity448="L",
            tail_grid=True,
            physical=branch,
        )
    finally:
        core.low = original
        core.weights = ordinary
    assert tests > 0 and m > 0
    return tests, double, m


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    assert key == "1110Y"
    verifier.start(*map(Path, sys.argv[1:3]))
    shapes("333T")
    rows = []
    for code in ("001", "110"):
        for label in (400, 600):
            out = compare(code, label)
            rows.append(out)
            print(code, label, *out, flush=True)
    print("tests", sum(x[0] for x in rows), "double events", sum(x[1] for x in rows))
    print("minimum", min(x[2] for x in rows))
    print("PASS")


if __name__ == "__main__":
    run()
