"""Integer replay for 0100000 with 100 odd and 150 even or absent."""

from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as Q
from functools import cache
import gzip
from itertools import product
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from odd150Z.routes import vector
from joint0003.check import cuts, fix, setup, install, workers


@cache
def bounds(z, d):
    assert z in (0, 1) and 0 <= d <= 800
    base = 200 * (2 - z)

    def loss(n):
        return Q(max(0, min(800, n) - d), 1000 - d)

    def mean(h, p):
        return (
            sum(
                loss(
                    base
                    + 200 * (q == 0)
                    + 200 * (z == 0 and q % 2 == h)
                    + 40 * (q % 2 == p)
                )
                for q in range(4)
            )
            / 4
        )

    edge = 2 * min(mean(h, p) for h, p in product(range(2), repeat=2)) - loss(base)
    assert loss(base) <= edge <= loss(800)
    return edge, loss(base)


def verify(cut):
    cases = cuts()[cut]
    R = setup(cut)
    fixes = {fix(cut, case) for case in cases}
    install(R, bounds=bounds)
    cert = json.load(gzip.open(vector(cut)))
    margins = []
    for y, z, extra in product((3, 5), (0, 3), sorted(fixes)):
        f = {
            10: 0,
            28: 0,
            40: 0,
            30: 0,
            42: 1,
            22: 0,
            60: 0,
            66: 0,
            70: 0,
            88: 0,
            100: 0,
            150: y,
            250: z,
            **dict(extra),
        }
        assert f.keys() <= set(R.obs)
        n, j, v = R.test(cert, f)
        assert v > 0
        margins.append(v)
    R.make.cache_clear()
    del R.make
    return "Z-" + cut, 4 * len(cases), len(margins), n, j, min(margins)


def run():
    print("leaf tuples checks tests H floor")
    records = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for record in pool.map(verify, sorted(cuts())):
            records.append(record)
            print(*record, flush=True)
    assert sum(r[1] for r in records) == 8192
    print(
        "tests",
        sum(r[3] for r in records),
        "checks",
        sum(r[2] for r in records),
        "minimum",
        min(r[-1] for r in records),
    )
    print("PASS")


if __name__ == "__main__":
    run()
