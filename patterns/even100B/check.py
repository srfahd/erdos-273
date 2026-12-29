"""Price the exceptional placements with 100 on the small parity of 0100100."""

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
    install(R, bounds=lambda z, d: bounds("A", z, d))
    name = f"A-{cut}"
    cert = json.load(gzip.open(here / (name + ".gz")))
    margins = []
    for m, z, extra in product((126, 198, 210, 330, 396), (0, 3, 5), sorted(fixes)):
        f = {
            10: 0, 28: 0, 40: 0, 30: 0, 42: 1, 22: 0, 60: 0, 66: 1,
            70: 0, 88: 0, 100: 3, 150: 0, 250: 0, m: z,
            **dict(extra),
        }
        assert f.keys() <= set(R.obs)
        n, h, v = R.test(cert, f)
        assert v > 0
        margins.append(v)
    R.make.cache_clear()
    del R.make
    return name, len(tuples) * (4**5 - 1), len(margins), n, h, min(margins)


def run():
    assert {p.stem for p in here.glob("*.gz")} == {
        f"A-{cut}" for cut in cuts()
    }
    print("geometry tuples checks tests H floor")
    records = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for record in pool.map(verify, sorted(cuts())):
            records.append(record)
            print(*record, flush=True)
    assert sum(r[1] for r in records) == 1023 * 2048
    print(
        "tests", sum(r[3] for r in records),
        "checks", sum(r[2] for r in records),
        "minimum", min(r[-1] for r in records),
    )
    print("PASS")


if __name__ == "__main__":
    run()
