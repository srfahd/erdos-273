"""Integer comparisons for 210, 270, 330 and 126 in the F branch of 0100000."""

from concurrent.futures import ProcessPoolExecutor
import gzip
from functools import partial
from itertools import product
from math import prod
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from placeFZ.rules import cases
from joint0003.check import cuts, fix, setup, install, workers, bounds


def verify(cut, here, cases):
    tuples = cuts()[cut]
    R = setup(cut)
    fixes = {fix(cut, case) for case in tuples}
    install(R, bounds=lambda z, d: bounds("F", z, d))
    entries = []
    for name, mask in cases(cut):
        cert = json.load(gzip.open(here / (name + ".gz")))
        margins = []
        # R.test maximizes over labels with all four destinations allowed.
        fixed = {m: v for m, v in mask.items() if len(v) < 4}
        for destinations, extra in product(product(*fixed.values()), sorted(fixes)):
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
                150: 0,
                250: 0,
                **dict(zip(fixed, destinations)),
                **dict(extra),
            }
            assert f.keys() <= set(R.obs)
            n, j, margin = R.test(cert, f)
            assert margin > 0
            margins.append(margin)
        size = len(tuples) * prod(map(len, mask.values()))
        entries.append((name, size, len(margins), n, j, min(margins)))
    R.make.cache_clear()
    del R.make
    return entries


def run(here=here, cases=cases, expected=106496):
    print("leaf tuples checks tests H floor")
    records = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for section in pool.map(
            partial(verify, here=here, cases=cases), sorted(cuts())
        ):
            for record in section:
                records.append(record)
                print(*record, flush=True)
    assert sum(r[1] for r in records) == expected
    assert {r[0] for r in records} == {p.stem for p in here.glob("*.gz")}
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
