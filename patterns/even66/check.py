"""Verify assigned destinations of 66, 108, 162, 486, 96, 192, 256 for 0100.03."""

import gzip, json, sys
from itertools import product
from pathlib import Path
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
cmdline = list(sys.argv)
workers = int(sys.argv.pop(3)) if len(sys.argv) > 3 and sys.argv[3].isdigit() else 1
from loss0100.check import select, setup, install, live, fix

sys.argv[:] = cmdline


def run(folder=here, sixty=0, large88=False):
    assert not large88 or sixty == 1
    assert sixty in (0, 1)
    groups = defaultdict(list)
    for case in product(live, live, live, live, live, (0, 3)):
        cut, quarter = select(*case)
        if quarter:
            cut += "T" if case[-1] else "D"
        groups[cut].append(case)
    assert len(groups) == 35
    print("leaf tuples checks tests H floor")
    margins = []
    total = tuples = 0
    names = set()
    jobs = [(cut, groups[cut], folder, sixty, large88) for cut in sorted(groups)]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for entries in pool.map(verify, jobs):
            for name, cnt, k, n, h, v in entries:
                names.add(name)
                total += n
                tuples += cnt
                margins.extend([v] * k)
                print(name, cnt, k, n, h, v, flush=True)
    assert {p.stem for p in folder.glob("*.gz")} == names
    assert tuples == 2048 * (2 + (sixty and not large88))
    print("tests", total, "checks", len(margins), "minimum", min(margins))
    print("PASS")


def verify(job):
    cut, cases, folder, sixty, large88 = job
    entries = []
    R = setup(cut)
    install(R, sixty)
    fixes = {fix(cut, case) for case in cases}
    small = "J" if (folder / ("J-" + cut + ".gz")).exists() else "35"
    for label in ("0" if sixty and not large88 else "") + small:
        name = label + "-" + cut
        cert = json.load(gzip.open(folder / (name + ".gz")))
        L = []
        region = (3, 5) if label == "J" else (int(label),)
        for z, extra in product(region, sorted(fixes)):
            f = {
                10: 0,
                28: 0,
                40: 0,
                30: 0,
                42: 1,
                22: 0,
                60: sixty,
                66: z,
                70: 0,
                88: 0 if large88 else 3,
                **dict(extra),
            }
            assert f.keys() <= set(R.obs)
            n, h, v = R.test(cert, f)
            assert v > 0
            L.append(v)
        cnt = len(cases) * len(region)
        entries.append((name, cnt, len(L), n, h, min(L)))
    R.make.cache_clear()
    del R.make
    return entries


if __name__ == "__main__":
    run()
