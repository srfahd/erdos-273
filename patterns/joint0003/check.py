"""Integer comparison with explicit triples of destinations for 100, 150 and 250."""

import gzip, json, sys
from pathlib import Path
from itertools import product
from functools import cache
from fractions import Fraction as Q
from concurrent.futures import ProcessPoolExecutor

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from agree.check import cuts, fix, setup, live, install, workers


def branch(cut, x, y, z):
    if (here / f"J-{cut}.gz").exists():
        return "J"
    if y != 0:
        return "N"
    if (here / f"S-{cut}.gz").exists():
        return "S"
    if x != 0:
        return "A"
    if (here / f"B-{cut}.gz").exists():
        return "B"
    return "C" if z != 0 else "F"


@cache
def bounds(tag, r, d):
    assert r in (0, 1) and 0 <= d <= 800
    base = 200 * (2 - r) + 40 * (tag in "SABCF" and r == 0) + 8 * (tag == "F")

    def H(n):
        return Q(max(0, min(800, n) - d), 1000 - d)

    def mean(h, k):
        return (
            sum(
                H(
                    base
                    + 200 * (q == 0)
                    + 200 * (r == 0 and q % 2 == h)
                    + 40 * (tag in "BCF" and q % 2 == k)
                )
                for q in range(4)
            )
            / 4
        )

    minimum = min(mean(h, k) for h, k in product(range(2), repeat=2))
    edge = 2 * minimum - H(base)
    assert H(base) <= edge <= H(800)
    return edge, H(base)


def verify(cut):
    cases = cuts()[cut]
    R = setup(cut)
    fixes = {fix(cut, case) for case in cases}
    entries = []
    groups = {}
    for triple in product((0, 3), live, (0, 3)):
        groups.setdefault(branch(cut, *triple), []).append(triple)
    for tag, group in sorted(groups.items()):
        install(R, bounds=lambda r, d: bounds(tag, r, d))
        name = tag + "-" + cut
        cert = json.load(gzip.open(here / (name + ".gz")))
        margins = []
        for (x, y, z), extra in product(group, sorted(fixes)):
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
                88: 3,
                100: x,
                150: y,
                250: z,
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
    assert sum(r[1] for r in records) == 32768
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
