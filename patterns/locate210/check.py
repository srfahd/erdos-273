"""Integer replay for the positions of 150, 210 and 250 in 0100103."""

from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as Q
from functools import cache
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from agree.check import cuts, fix, setup, live, install, workers


@cache
def bounds(tag, r, d):
    assert tag in "TNMBPUV" and r in (0, 1) and 0 <= d <= 800
    raised = (r == 1 and tag in "BPU") or (r == 0 and tag == "V")
    base = 200 * (2 - r) + 40 * raised + 8 * (tag in "PU")

    def H(n):
        return Q(max(0, min(800, n) - d), 1000 - d)

    def total(h, k):
        return sum(
            H(base + 200 * (q == 0) + 200 * (r == 0 and q % 2 == h)
              + 40 * (q % 2 == k))
            for q in range(4)
        )

    minimum = min(total(h, k) for h, k in product(range(2), repeat=2))
    edge = minimum / 2 - H(base)
    assert H(base) <= edge <= H(800)
    return edge, H(base)


def placement(cut, x, y, z):
    if y in (3, 5):
        return "T", ((210, y),)
    if x and (here / f"N-{cut}.gz").exists():
        return "N", ((150, x),)
    if x in (3, 5):
        return "M", ((150, x),)
    if x == 1 and z:
        return "B", ((150, 1), (250, 3))
    if x == 1 and (here / f"P-{cut}.gz").exists():
        return "P", ((150, 1), (250, 0))
    if x == 1 and not y:
        return "U", ((150, 1), (210, 0), (250, 0))
    if x == 0 and z and not y:
        return "V", ((150, 0), (210, 0), (250, 3))
    assert (x, y, z) in ((0, 1, 3), (0, 0, 0), (0, 1, 0), (1, 1, 0))
    return None, ()


def verify(cut):
    cases = cuts()[cut]
    R = setup(cut)
    fixes = {fix(cut, case) for case in cases}
    entries = []
    groups = {}
    for triple in product(live, live, (0, 3)):
        tag, address = placement(cut, *triple)
        if tag:
            groups.setdefault(tag, []).append(address)
    for tag, group in sorted(groups.items()):
        install(R, bounds=lambda r, d: bounds(tag, r, d))
        name = tag + "-" + cut
        cert = json.load(gzip.open(here / (name + ".gz")))
        margins = []
        for address, extra in product(sorted(set(group)), sorted(fixes)):
            f = {
                10: 0, 28: 0, 40: 0, 30: 0, 42: 1, 22: 0, 60: 0,
                66: 1, 70: 0, 88: 3, 100: 0, 126: 1,
                **dict(address), **dict(extra),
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
    print("checked", sum(r[1] for r in records), "of", 2048 * 32)
    print(
        "tests", sum(r[3] for r in records),
        "checks", sum(r[2] for r in records),
        "minimum", min(r[-1] for r in records),
    )
    print("PASS")


if __name__ == "__main__":
    run()
