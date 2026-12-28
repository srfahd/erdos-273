"""Replay both agreement words with every admissible address at 150."""

import sys, gzip, json
from pathlib import Path
from itertools import product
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


def cuts():
    groups = defaultdict(list)
    for case in product(live, live, live, live, live, (0, 3)):
        cut, quarter = select(*case)
        if quarter:
            cut += "T" if case[-1] else "D"
        groups[cut].append(case)
    assert len(groups) == 35
    return groups


def verify(cut):
    cases = cuts()[cut]
    R = setup(cut)
    fixes = {fix(cut, case) for case in cases}
    entries = []
    for h in (0, 1):
        for label in ("J" if (here / f"{h}-J-{cut}.gz").exists() else "NS"):
            install(R, h, label == "S")
            name = f"{h}-{label}-{cut}"
            cert = json.load(gzip.open(here / (name + ".gz")))
            region = {"J": live, "N": (1, 3, 5), "S": (0,)}[label]
            L = []
            for z, extra in product(region, sorted(fixes)):
                f = {
                    10: 0,
                    28: 0,
                    40: 0,
                    30: 0,
                    42: 0,
                    22: 0,
                    60: h,
                    66: 1,
                    70: 0,
                    88: 0,
                    150: z,
                    **dict(extra),
                }
                assert f.keys() <= set(R.obs)
                n, j, v = R.test(cert, f)
                assert v > 0
                L.append(v)
            entries.append((name, len(cases) * len(region), len(L), n, j, min(L)))
            R.make.cache_clear()
            del R.make
    return entries


def report(rows):
    assert {p.stem for p in here.glob("*.gz")} == {r[0] for r in rows}
    assert sum(r[1] for r in rows) == 16384
    print(
        "tests",
        sum(r[3] for r in rows),
        "checks",
        sum(r[2] for r in rows),
        "minimum",
        min(r[-1] for r in rows),
    )
    print("PASS")


def run():
    print("leaf tuples checks tests H floor")
    records = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for result in pool.map(verify, sorted(cuts())):
            for r in result:
                records.append(r)
                print(*r, flush=True)
    report(records)


if __name__ == "__main__":
    run()
