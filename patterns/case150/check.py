"""Replay the surviving placements P and C of 0100103 in the original integer units."""

from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from locate210.check import cuts, fix, setup, install, workers, bounds


def subdivisions(cut):
    # In C only 198 is subdivided. In P apply these restrictions in order
    # to the 4**5 extensions. Each individual comparison frees the labels
    # appearing in earlier splits.
    yield "G", 198, (0,), 1
    first = here.parent / "locate210"
    if any((first / f"{tag}-{cut}.gz").exists() for tag in "NP"):
        return
    for i, (tag, m) in enumerate(zip("XRKZ", (198, 330, 378, 396))):
        yield tag, m, (0, 3, 5), 3 * 4 ** (4 - i)
    yield "H", 270, (3, 5), 2


def verify(cut):
    cases = cuts()[cut]
    R = setup(cut)
    fixes = {fix(cut, case) for case in cases}
    entries = []
    for tag, m, choices, count in subdivisions(cut):
        current = "V" if tag == "G" else "P"
        install(R, bounds=lambda r, d: bounds(current, r, d))
        name = tag + "-" + cut
        cert = json.load(gzip.open(here / (name + ".gz")))
        margins = []
        for t, extra in product(choices, sorted(fixes)):
            f = {
                10: 0, 28: 0, 40: 0, 30: 0, 42: 1, 22: 0, 60: 0,
                66: 1, 70: 0, 88: 3, 100: 0, 126: 1, 210: 1,
                150: 0 if tag == "G" else 1,
                250: 3 if tag == "G" else 0,
                m: t, **dict(extra),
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
