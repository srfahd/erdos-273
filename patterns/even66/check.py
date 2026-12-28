"""Verify all destinations of 66, 108, 162, 486, 96, 192, 256 for 0100.03."""

import gzip, json, sys
from itertools import product
from pathlib import Path
from collections import defaultdict

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from loss0100.check import select, setup, install, live, fix


def run():
    groups = defaultdict(list)
    for case in product(live, live, live, live, live, (0, 3)):
        cut, quarter = select(*case)
        if quarter:
            cut += "T" if case[-1] else "D"
        groups[cut].append(case)
    assert len(groups) == 35
    print("leaf tuples checks tests H floor")
    margins = []
    total = leaves = tuples = 0
    names = set()
    for cut in sorted(groups):
        R = setup(cut)
        install(R)
        fixes = {fix(cut, case) for case in groups[cut]}
        for label in ("J" if (here / ("J-" + cut + ".gz")).exists() else "35"):
            name = label + "-" + cut
            names.add(name)
            cert = json.load(gzip.open(here / (name + ".gz")))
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
                    60: 0,
                    66: z,
                    70: 0,
                    88: 3,
                    **dict(extra),
                }
                assert f.keys() <= set(R.obs)
                n, h, v = R.test(cert, f)
                assert v > 0
                L.append(v)
            cnt = len(groups[cut]) * len(region)
            total += n
            tuples += cnt
            margins.extend(L)
            print(name, cnt, len(L), n, h, min(L), flush=True)
        R.make.cache_clear()
        del R.make
    assert {p.stem for p in here.glob("*.gz")} == names
    assert tuples == 4096
    print("tests", total, "checks", len(margins), "minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    run()
