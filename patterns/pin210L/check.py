"""Enumerate both destinations of 150 when 210 shares the progression of 30."""
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as Q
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
from agree.check import cuts, fix, install, setup, workers


@cache
def bounds(region, z, d):
    assert z in (0, 1)
    base = 200 * (2 - z) + 40 * (region == z)

    def loss(n):
        return Q(max(0, min(800, n) - d), 1000 - d)

    total = min(
        sum(
            loss(base + 200 * (q == 0) + 200 * (z == 1 and q % 2 == h) + 40 * (q % 2 == k))
            for q in range(4)
        )
        for h, k in product((0, 1), repeat=2)
    )
    return total / 2 - loss(base), loss(base)


def verify(cut):
    tuples = cuts()[cut]
    R = setup(cut)
    fixes = {fix(cut, case) for case in tuples}
    rows = []
    for region in (0, 1):
        install(R, bounds=lambda z, d: bounds(region, z, d))
        name = f"{region}-{cut}"
        cert = json.load(gzip.open(here / (name + ".gz")))
        margins = []
        dest = (0, 3) if region else (3,)
        for parity, extra in product(dest, sorted(fixes)):
            f = {
                10: 0, 28: 0, 40: 0, 30: 0, 42: 1, 22: 0, 60: 1, 66: 1,
                70: 0, 88: 0, 100: 0, 150: region, 210: 0, 250: parity, **dict(extra),
            }
            assert f.keys() <= set(R.obs)
            n, h, v = R.test(cert, f)
            assert v > 0
            margins.append(v)
        R.make.cache_clear()
        del R.make
        rows.append((name, len(dest) * len(tuples), len(margins), n, h, min(margins)))
    return rows


def run():
    print("branch tuples checks tests H floor")
    records = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for group in pool.map(verify, sorted(cuts())):
            for record in group:
                records.append(record)
                print(*record, flush=True)
    assert {p.stem for p in here.glob("*.gz")} == {r[0] for r in records}
    assert sum(r[1] for r in records) == 6144
    print(
        "tests", sum(r[3] for r in records),
        "checks", sum(r[2] for r in records),
        "minimum", min(r[-1] for r in records),
    )
    print("PASS")


if __name__ == "__main__":
    run()
