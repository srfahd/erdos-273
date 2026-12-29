"""Whole-region verification of the lower bound on the savings from a collision at 7."""

from concurrent.futures import ProcessPoolExecutor
from functools import cache
from itertools import product
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from joint0003.check import bounds, cuts, fix, install, setup, workers


from case375.check import S
from fractions import Fraction as Q


def gain(i, j):
    def f(t):
        return Q(max(0, 1000 * t - 7 * j), 7000 - 7 * j)

    def g(t):
        k, v = divmod(max(0, 160 * t - max(0, i - 208)), 160)
        return (160 - v) * f(2 + k) + v * f(3 + k)

    D = (40 * (f(4) - f(3)) + g(2) - g(1)) / (1000 - i)
    # The 28/126 collision uses half the area and also saves at rank zero.
    assert 0 <= D <= Q(min(352, 800 - i), 1000 - i) * (f(3) - f(2))
    return Q(23, 77) * D


def restrict(R):
    install(R, bounds=lambda z, d: bounds("F", z, d))
    ordinary = R.make
    slot = R.l.index(210)

    @cache
    def charge(z, *args):
        _, old, w = ordinary(z, *args)
        if z != 1:
            return z, old, w
        vals = old.copy()
        assert args[3:5] == (5, 0)
        # 210 always contributes in R1. Booking the saving here may be signed.
        vals[slot] -= int(S * gain(args[0], args[1]) * R.X.ms[z] / R.X.mod)
        return z, vals, w

    R.make = charge


def verify(cut):
    tuples = cuts()[cut]
    R = setup(cut)
    fixes = {fix(cut, case) for case in tuples}
    restrict(R)
    cert = json.load(gzip.open(here / f"F-{cut}.gz"))
    margins = []
    for (i, j, k), extra in product(product(range(2), repeat=3), sorted(fixes)):
        f = {
            10: 0, 28: 0, 40: 0, 30: 0, 42: 1, 22: 0, 60: 0, 66: 0,
            70: 0, 88: 0, 100: 0, 150: 0, 250: 0,
            126: 1, 210: 1, 198: i, 270: j, 330: k, **dict(extra),
        }
        assert f.keys() <= set(R.obs)
        n, h, v = R.test(cert, f)
        assert v > 0
        margins.append(v)
    R.make.cache_clear()
    del R.make
    return cut, 8 * len(tuples), len(margins), n, h, min(margins)


def run():
    assert {p.stem for p in here.glob("*.gz")} == {"F-" + cut for cut in cuts()}
    print("geometry tuples checks tests H floor")
    records = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for record in pool.map(verify, sorted(cuts())):
            records.append(record)
            print(*record, flush=True)
    assert sum(r[1] for r in records) == 16384
    print(
        "tests", sum(r[3] for r in records),
        "checks", sum(r[2] for r in records),
        "minimum", min(r[-1] for r in records),
    )
    print("PASS")


if __name__ == "__main__":
    run()
