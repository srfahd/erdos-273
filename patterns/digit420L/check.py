"""Replace the second digit at 420 by a separate interval at rank zero."""
from concurrent.futures import ProcessPoolExecutor
from copy import copy
from fractions import Fraction as Q
from functools import cache
from math import ceil
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from agree.check import cuts, fix, install, setup, workers


from loc126L.check import bounds


def uniform_union(R):
    install(R, bounds=bounds)
    ordinary = R.make
    virtual = copy(R.pair[5])
    virtual.labels = virtual.labels.copy()
    assert virtual.labels[420] == (2, 1, 1, 1, 0)
    full = copy(R.pair[5])
    full.labels = full.labels.copy()
    del full.labels[420]
    full.events = {}
    virtual.labels[420] = (2, 1, 0, 1, 0)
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
        if z == 3 or z == 5:
            vals = old.copy()
            vals[R.obs.index(270)] = 0
            return z, vals, w
        if z != 0 or i > 448:
            return z, old, w
        assert (p, t) == (5, 0)
        delta = {5: i, 7: j, 11: k}
        v = Q(200, 1000 - i)
        D = Q(544 - i, 1000 - i), Q(448 - i, 1000 - i)
        assert 0 <= D[1] <= D[0] <= 1 - 2 * v
        seq = [R.l[u] for u in order]
        gross = full.prices(z, delta, 0, [m for m in seq if m != 420])
        # Only the initial block of each auxiliary order will be used.
        outside = sorted(seq, key=lambda m: m % 5 == 0)
        inside = sorted(seq, key=lambda m: m != 420 and m % 5 == 0)
        bonus = virtual.prices(z, delta, 0, inside)
        zero = [band.prices(z, delta, 0, outside) for band in bands]
        vals = old.copy()
        for u, m in enumerate(R.l):
            cost = Q(gross.get(m, 0))
            if m == 420 or m % 5:
                cost += v * bonus[m]
            if m % 5:
                cost -= sum((v + d) * max(0, Z[m] - 1) for Z, d in zip(zero, D))
            vals[u] = ceil(cost)
            assert vals[u] >= 0
        return z, vals, w

    R.make = charge


def verify(cut):
    tuples = cuts()[cut]
    R = setup(cut)
    fixes = {fix(cut, case) for case in tuples}
    uniform_union(R)
    cert = json.load(gzip.open(here / f"J-{cut}.gz"))
    margins = []
    for extra in sorted(fixes):
        f = {
            10: 0, 28: 0, 40: 0, 30: 0, 42: 1, 22: 0, 60: 1, 66: 1,
            70: 0, 88: 0, 100: 0, 150: 0, 250: 0,
            210: 0, 126: 1, 198: 1, 330: 1, 396: 1, 420: 0,
            378: 1, 462: 1, **dict(extra),
        }
        assert f.keys() <= set(R.obs)
        n, h, v = R.test(cert, f)
        assert v > 0
        margins.append(v)
    R.make.cache_clear()
    del R.make
    return cut, 2 * len(tuples), len(margins), n, h, min(margins)


def run():
    assert {p.stem for p in here.glob("*.gz")} == {"J-" + cut for cut in cuts()}
    print("geometry tuples checks tests H floor")
    records = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for record in pool.map(verify, sorted(cuts())):
            records.append(record)
            print(*record, flush=True)
    assert sum(r[1] for r in records) == 4096
    print(
        "tests", sum(r[3] for r in records),
        "checks", sum(r[2] for r in records),
        "minimum", min(r[-1] for r in records),
    )
    print("PASS")


if __name__ == "__main__":
    run()
