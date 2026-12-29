"""Omit the mixed price of 70 in just the region containing 30."""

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


def restrict(R):
    install(R, bounds=lambda z, d: bounds("J", z, d))
    ordinary = R.make
    slot = R.l.index(70)

    @cache
    def charge(z, *args):
        _, old, w = ordinary(z, *args)
        if z != 0:
            return z, old, w
        vals = old.copy()
        vals[slot] = 0
        return z, vals, w

    R.make = charge


def verify(cut):
    tuples = cuts()[cut]
    R = setup(cut)
    fixes = {fix(cut, case) for case in tuples}
    restrict(R)
    cert = json.load(gzip.open(here / f"J-{cut}.gz"))
    margins = []
    for z, extra in product((0, 3, 5), sorted(fixes)):
        f = {
            10: 0, 28: 0, 40: 0, 30: 0, 42: 1, 22: 0, 60: 0, 66: 1,
            70: 0, 88: 0, 100: 0, 210: 1, 126: z,
            **dict(extra),
        }
        assert f.keys() <= set(R.obs)
        n, h, v = R.test(cert, f)
        assert v > 0
        margins.append(v)
    R.make.cache_clear()
    del R.make
    return cut, 3 * len(tuples), len(margins), n, h, min(margins)


def run():
    assert {p.stem for p in here.glob("*.gz")} == {"J-" + cut for cut in cuts()}
    print("geometry tuples checks tests H floor")
    records = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for record in pool.map(verify, sorted(cuts())):
            records.append(record)
            print(*record, flush=True)
    assert sum(r[1] for r in records) == 6144
    print(
        "tests", sum(r[3] for r in records),
        "checks", sum(r[2] for r in records),
        "minimum", min(r[-1] for r in records),
    )
    print("PASS")


if __name__ == "__main__":
    run()
