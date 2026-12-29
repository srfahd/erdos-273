"""0100100. Remove 100 and pay for at most three gap residues modulo 2100 in total."""

from concurrent.futures import ProcessPoolExecutor
from functools import cache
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


def restrict(R):
    install(R, bounds=lambda z, d: bounds("J", z, d))
    ordinary = R.make
    slot = R.l.index(70)
    other = R.l.index(100)
    # Repurpose this empty slot as a monetary bound on three gaps,
    # maximized over one common region after combining all tests.
    assert R.obs[other] == 100 and not R.m3[other]
    R.m3[other] = True

    @cache
    def charge(z, *args):
        _, old, w = ordinary(z, *args)
        vals = old.copy()
        vals[other] = 0
        if z == 0:
            vals[slot] = 0
        if z in (0, 1):
            d5, d7 = args[:2]
            den = 2100 * (1000 - d5) * (1000 - d7)
            vals[other] = (3 * 10**6 * S + den - 1) // den
        return z, vals, w

    R.make = charge


def verify(cut):
    tuples = cuts()[cut]
    R = setup(cut)
    fixes = {fix(cut, case) for case in tuples}
    restrict(R)
    cert = json.load(gzip.open(here / f"J-{cut}.gz"))
    margins = []
    for extra in sorted(fixes):
        f = {
            10: 0, 28: 0, 40: 0, 30: 0, 42: 1, 22: 0, 60: 0, 66: 1,
            70: 0, 88: 0, 210: 1,
            **dict(extra),
        }
        assert f.keys() <= set(R.obs)
        n, h, v = R.test(cert, f)
        assert v > 0
        margins.append(v)
    R.make.cache_clear()
    del R.make
    return cut, len(tuples), len(margins), n, h, min(margins)


def run():
    assert {p.stem for p in here.glob("*.gz")} == {"J-" + cut for cut in cuts()}
    print("geometry tuples checks tests H floor")
    records = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for record in pool.map(verify, sorted(cuts())):
            records.append(record)
            print(*record, flush=True)
    assert sum(r[1] for r in records) == 2048
    print(
        "tests", sum(r[3] for r in records),
        "checks", sum(r[2] for r in records),
        "minimum", min(r[-1] for r in records),
    )
    print("PASS")


if __name__ == "__main__":
    run()
