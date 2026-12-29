"""Price the two branches with 100 on the small parity of 0100100."""

from concurrent.futures import ProcessPoolExecutor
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


def verify(cut):
    tuples = cuts()[cut]
    R = setup(cut)
    fixes = {fix(cut, case) for case in tuples}
    rows = []
    for tag in "NA":
        install(R, bounds=lambda z, d: bounds(tag, z, d))
        name = f"{tag}-{cut}"
        cert = json.load(gzip.open(here / (name + ".gz")))
        margins = []
        dests = list(product((1, 3, 5), (0, 3))) if tag == "N" else [(0, 3)]
        for (u, w), extra in product(dests, sorted(fixes)):
            f = {
                10: 0, 28: 0, 40: 0, 30: 0, 42: 1, 22: 0, 60: 0, 66: 1,
                70: 0, 88: 0, 100: 3, 150: u, 250: w,
                **dict(extra),
            }
            assert f.keys() <= set(R.obs)
            n, h, v = R.test(cert, f)
            assert v > 0
            margins.append(v)
        R.make.cache_clear()
        del R.make
        rows.append((name, len(tuples) * len(dests), len(margins), n, h, min(margins)))
    return rows


def run():
    assert {p.stem for p in here.glob("*.gz")} == {
        f"{tag}-{cut}" for tag in "NA" for cut in cuts()
    }
    print("geometry tuples checks tests H floor")
    records = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for group in pool.map(verify, sorted(cuts())):
            for record in group:
                records.append(record)
                print(*record, flush=True)
    assert sum(r[1] for r in records) == 7 * 2048
    print(
        "tests", sum(r[3] for r in records),
        "checks", sum(r[2] for r in records),
        "minimum", min(r[-1] for r in records),
    )
    print("PASS")


if __name__ == "__main__":
    run()
