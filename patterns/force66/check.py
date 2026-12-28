"""Replay both small locations of 66. Enumerate the assignments before pooling."""

from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from joint0003.check import bounds, cuts, fix, setup, live, install, workers

deferred = {"333D", "333T", "555D", "555T"}


def addresses(cut):
    for a, b, c, z, t in product((0, 3), live, (0, 3), (3, 5), live):
        f = {66: z, 150: b}
        if b:
            yield "N", f
            continue
        f[100] = a
        if a:
            yield "A", f
            continue
        f[250] = c
        if c:
            yield "C", f
            continue
        if cut in deferred:
            yield None, f
        elif (here / f"F-{cut}.gz").exists():
            yield "F", f
        elif (here / f"{z}F-{cut}.gz").exists():
            yield f"{z}F", f
        else:
            f[198] = t
            yield str(z) + ("y" if t == 1 else "x"), f


def verify(cut):
    cases = cuts()[cut]
    R = setup(cut)
    fixes = {fix(cut, case) for case in cases}
    entries = []
    groups = defaultdict(list)
    for tag, f in addresses(cut):
        groups[tag].append(tuple(sorted(f.items())))
    assert len(groups.pop(None, [])) == (8 if cut in deferred else 0)
    for tag, group in sorted(groups.items()):
        mode = tag if tag in "NAC" else "F"
        install(R, bounds=lambda r, d: bounds(mode, r, d))
        name = tag + "-" + cut
        cert = json.load(gzip.open(here / (name + ".gz")))
        margins = []
        for branch, extra in product(sorted(set(group)), sorted(fixes)):
            f = {
                10: 0,
                28: 0,
                40: 0,
                30: 0,
                42: 1,
                22: 0,
                60: 0,
                70: 0,
                88: 0,
                **dict(branch),
                **dict(extra),
            }
            assert f.keys() <= set(R.obs)
            n, j, v = R.test(cert, f)
            assert v > 0
            margins.append(v)
        entries.append(
            (name, len(cases) * len(group), len(margins), n, j, min(margins))
        )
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
    assert sum(r[1] for r in records) == 2048 * 16 * 2 * 4 - 32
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
