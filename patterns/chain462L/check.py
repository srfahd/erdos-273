"""Direct integer prices, with one geometry construction for three alternatives."""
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
from loc126L.check import bounds, cuts, fix, install, setup, workers


labels = (270, 462, 378)
multiplicity = {270: 64, 462: 48, 378: 12}


def verify(cut):
    tuples = cuts()[cut]
    R = setup(cut)
    fixes = {fix(cut, case) for case in tuples}
    install(R, bounds=bounds)
    ordinary = R.make
    assert {270, 462, 378, 420} <= set(R.obs)
    assert all(R.m3[R.obs.index(t)] for t in (270, 462, 378, 420))
    results = []

    for m in labels:
        name = f"{m}-{cut}"
        cert = json.load(gzip.open(here / (name + ".gz")))

        @cache
        def restricted(*args):
            z, vals, high = ordinary(*args)
            vals = vals.copy()
            if z in (3, 5):
                vals[R.obs.index(420)] = 0
            if (z in (0, 1)) == (m == 270):
                vals[R.obs.index(270)] = 0
            if m in (462, 378) and z == 1:
                vals[R.obs.index(m)] = 0
            return z, vals, high

        R.make = restricted
        margins = []
        for extra in sorted(fixes):
            f = {
                10: 0, 28: 0, 40: 0, 30: 0, 42: 1, 22: 0, 60: 1, 66: 1,
                70: 0, 88: 0, 100: 0, 150: 0, 210: 0, 250: 0, 126: 1,
                198: 1, 330: 1, 396: 1, **dict(extra),
            }
            if m == 378:
                f[462] = 1
            assert f.keys() <= set(R.obs)
            assert f.keys().isdisjoint((m, 420, 270))
            n, h, v = R.test(cert, f)
            assert v > 0
            margins.append(v)
        R.make.cache_clear()
        results.append((name, multiplicity[m] * len(tuples), len(margins), n, h, min(margins)))
    ordinary.cache_clear()
    del R.make
    return results


def run():
    print("leaf tuples checks tests H floor")
    records = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for result in pool.map(verify, sorted(cuts())):
            for record in result:
                records.append(record)
                print(*record, flush=True)
    assert {p.stem for p in here.glob("*.gz")} == {r[0] for r in records}
    assert sum(r[1] for r in records) == 253952
    print(
        "tests", sum(r[3] for r in records),
        "checks", sum(r[2] for r in records),
        "minimum", min(r[-1] for r in records),
    )
    print("PASS")


if __name__ == "__main__":
    run()
