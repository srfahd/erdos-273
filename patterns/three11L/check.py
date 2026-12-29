"""Direct integer prices with the first exceptional modulus outside region 1."""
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


labels = (198, 330, 396)


def verify(job):
    cut, m = job
    name = f"{m}-{cut}"
    tuples = cuts()[cut]
    R = setup(cut)
    fixes = {fix(cut, case) for case in tuples}
    install(R, bounds=bounds)
    cert = json.load(gzip.open(here / (name + ".gz")))
    ordinary = R.make
    assert {m, 420} <= set(R.obs)
    assert all(R.m3[R.obs.index(t)] for t in (m, 420))

    @cache
    def restricted(*args):
        z, vals, high = ordinary(*args)
        vals = vals.copy()
        if z == 1:
            vals[R.obs.index(m)] = 0
        if z in (3, 5):
            vals[R.obs.index(420)] = 0
        return z, vals, high

    R.make = restricted
    margins = []
    for extra in sorted(fixes):
        f = {
            10: 0, 28: 0, 40: 0, 30: 0, 42: 1, 22: 0, 60: 1, 66: 1,
            70: 0, 88: 0, 100: 0, 150: 0, 210: 0, 250: 0, 126: 1, **dict(extra),
        }
        f.update({t: 1 for t in labels if t < m})
        assert f.keys() <= set(R.obs)
        assert f.keys().isdisjoint((m, 420))
        n, h, v = R.test(cert, f)
        assert v > 0
        margins.append(v)
    R.make.cache_clear()
    ordinary.cache_clear()
    del R.make
    multiplicity = 2 * 3 * 4 ** (2 - labels.index(m))
    return name, multiplicity * len(tuples), len(margins), n, h, min(margins)


def run():
    print("leaf tuples checks tests H floor")
    records = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for record in pool.map(verify, [(c, m) for c in sorted(cuts()) for m in labels]):
            records.append(record)
            print(*record, flush=True)
    assert {p.stem for p in here.glob("*.gz")} == {r[0] for r in records}
    assert sum(r[1] for r in records) == 258048
    print(
        "tests", sum(r[3] for r in records),
        "checks", sum(r[2] for r in records),
        "minimum", min(r[-1] for r in records),
    )
    print("PASS")


if __name__ == "__main__":
    run()
