"""Replay six restrictions in placement C of 0100103 in the original integer units."""

from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from locate210.check import cuts, fix, setup, install, workers, bounds


def subdivisions():
    # The counts use first failure, whereas the prices below permit
    # every address in the indicated Cartesian product.
    outside = (0, 3, 5)
    common = {330: (1,), 270: (0, 1), 280: (0,)}
    yield "R", {198: (1, 3, 5), 330: outside}, 1152
    yield "H", {198: (1, 3, 5), 270: (3, 5)}, 192
    yield "L", {198: (1, 3, 5), 280: (3,)}, 96
    yield "X", {**common, 198: (3, 5)}, 64
    yield "K", {**common, 198: (1,), 378: outside}, 24
    yield "Z", {**common, 198: (1,), 396: outside}, 6


def verify(cut):
    cases = cuts()[cut]
    R = setup(cut)
    fixes = {fix(cut, case) for case in cases}
    entries = []
    for tag, choices, count in subdivisions():
        install(R, bounds=lambda r, d: bounds("V", r, d))
        name = tag + "-" + cut
        cert = json.load(gzip.open(here / (name + ".gz")))
        margins = []
        for t, extra in product(product(*choices.values()), sorted(fixes)):
            f = {
                10: 0, 28: 0, 40: 0, 30: 0, 42: 1, 22: 0, 60: 0,
                66: 1, 70: 0, 88: 3, 100: 0, 126: 1, 210: 1,
                150: 0, 250: 3, **dict(zip(choices, t)), **dict(extra),
            }
            assert f.keys() <= set(R.obs)
            n, j, v = R.test(cert, f)
            assert v > 0
            margins.append(v)
        entries.append((name, len(cases) * count, len(margins), n, j, min(margins)))
        R.make.cache_clear()
        del R.make
    return entries


def run():
    print("leaf tuples checks tests H floor")
    records = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for result in pool.map(verify, sorted(cuts())):
            for r in result:
                records.append(r)
                print(*r, flush=True)
    assert {p.stem for p in here.glob("*.gz")} == {r[0] for r in records}
    print("checked", sum(r[1] for r in records), "extensions")
    print(
        "tests", sum(r[3] for r in records),
        "checks", sum(r[2] for r in records),
        "minimum", min(r[-1] for r in records),
    )
    print("PASS")


if __name__ == "__main__":
    run()
