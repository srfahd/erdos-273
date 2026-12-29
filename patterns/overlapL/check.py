"""Book a uniform region-1 correction after checking both regional totals."""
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
from case375.check import S


@cache
def bounds(z, d):
    assert z in (0, 1)
    base = 208 + 240 * (z == 0)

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
    install(R, bounds=bounds)
    cert = json.load(gzip.open(here / f"J-{cut}.gz"))
    margins = []
    ordinary = R.make
    slot = R.l.index(42)

    def gain(z, i, j):
        if z >= 2 or i > (448 if z == 0 else 208):
            return Q()
        diff = max(0, 3000 - 7*j) - max(0, 2000 - 7*j)
        delta = Q(200*diff, (1000-i)*(7000-7*j))
        return Q(R.X.ms[z], R.X.mod) * delta / (2 if z == 0 else 4)

    totals = [Q(), Q()]
    for row, mul in cert:
        if row[0] == "p" and row[1] < 2:
            totals[row[1]] += mul * gain(row[1], *row[3:5])
    assert totals[0] >= totals[1]

    @cache
    def charge(z, *args):
        _, old, w = ordinary(z, *args)
        if z != 1:
            return z, old, w
        vals = old.copy()
        # The charge at 42 is fixed in region 1. Its adjusted entry can be signed.
        vals[slot] -= int(S * gain(z, *args[:2]))
        return z, vals, w

    R.make = charge
    for extra in sorted(fixes):
        f = {
            10: 0, 28: 0, 40: 0, 30: 0, 42: 1, 22: 0, 60: 1, 66: 1,
            70: 0, 88: 0, 100: 0, 150: 0, 210: 0, 250: 0, 126: 1, **dict(extra),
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
