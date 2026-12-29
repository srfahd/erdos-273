"""Enumerate the locations of 198 in 0100000 if 250 is absent or even."""

from concurrent.futures import ProcessPoolExecutor
import gzip
from itertools import product
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from joint0003.check import cuts, fix, setup, install, workers, bounds


def verify(cut):
    cases = cuts()[cut]
    R = setup(cut)
    fixes = {fix(cut, case) for case in cases}
    install(R, bounds=lambda z, d: bounds("C", z, d))
    entries = []
    for tag, places in (("C0", (0,)), ("C1", (1,)), ("C35", (3, 5))):
        name = tag + "-" + cut
        cert = json.load(gzip.open(here / (name + ".gz")))
        margins = []
        for v, extra in product(places, sorted(fixes)):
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
                198: v,
                250: 3,
                **dict(extra),
            }
            assert f.keys() <= set(R.obs)
            n, j, margin = R.test(cert, f)
            assert margin > 0
            margins.append(margin)
        entries.append(
            (name, len(places) * len(cases), len(margins), n, j, min(margins))
        )
    R.make.cache_clear()
    del R.make
    return entries


def run():
    print("leaf tuples checks tests H floor")
    records = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for section in pool.map(verify, sorted(cuts())):
            for record in section:
                records.append(record)
                print(*record, flush=True)
    assert sum(r[1] for r in records) == 8192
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
