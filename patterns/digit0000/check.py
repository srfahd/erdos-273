"""Price a compulsory union of two distinct digits via a virtual 7 requirement."""

from concurrent.futures import ProcessPoolExecutor
from copy import copy
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import ceil
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from joint0003.check import bounds, cuts, fix, install, setup, workers


def uniform_union(R):
    install(R, bounds=lambda z, d: bounds("F", z, d))
    ordinary = R.make
    virtual = copy(R.pair[5])
    virtual.labels = virtual.labels.copy()
    assert virtual.labels.pop(210) == (1, 1, 1, 1, 0)
    assert virtual.labels[70] == (1, 0, 1, 1, 0)
    virtual.labels[70] = (1, 0, 0, 1, 0)
    virtual.events = {}
    depth = max(t[1] for t in virtual.labels.values())
    bands = []
    for outer in (True, False):
        plain = copy(R.pair[5])
        plain.f = [
            [v if (i <= depth) == outer else 0 for i, v in enumerate(row)]
            for row in plain.f
        ]
        plain.events = {}
        bands.append(plain)

    @cache
    def charge(z, i, j, k, p, t, order):
        _, old, w = ordinary(z, i, j, k, p, t, order)
        if z != 1 or i > 208:
            return z, old, w
        assert (p, t) == (5, 0)
        delta = {5: i, 7: j, 11: k}
        v = Q(200, 1000 - i)
        D = bounds("F", z, i)
        assert 0 <= D[1] <= D[0] <= 1 - 2 * v
        seq = [R.l[u] for u in order]
        first = [70] + [m for m in seq if m not in (70, 210)]
        # In the last two prices read only the increments of the 5-free prefix.
        all_plus = virtual.prices(z, delta, 0, first)
        outside = sorted(seq, key=lambda m: m % 5 == 0)
        inside = sorted(first, key=lambda m: m != 70 and m % 5 == 0)
        zero_plus = virtual.prices(z, delta, 0, inside)
        zero = [band.prices(z, delta, 0, outside) for band in bands]
        vals = old.copy()
        for u, m in enumerate(R.l):
            cost = Q(all_plus.get(m, 0))
            if m == 70 or m % 5:
                # The engine rounds up each price, so subtract a lower bound.
                cost -= (1 - 2 * v) * max(0, zero_plus[m] - 1)
            if m % 5:
                cost += sum((1 - 2 * v - d) * Z[m] for Z, d in zip(zero, D))
            vals[u] = ceil(cost)
            assert vals[u] >= 0
        return z, vals, w

    R.make = charge


def verify(cut):
    tuples = cuts()[cut]
    R = setup(cut)
    fixes = {fix(cut, case) for case in tuples}
    uniform_union(R)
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
