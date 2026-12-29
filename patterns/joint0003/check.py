"""Integer comparison with explicit triples of destinations for 100, 150 and 250."""

import gzip, json, sys
from pathlib import Path
from itertools import product
from functools import cache, partial
from fractions import Fraction as Q
from concurrent.futures import ProcessPoolExecutor

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from agree.check import cuts, fix, setup, live, install, workers


def branch(cut, x, y, z, here=here):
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


def verify(cut, here=here, word="0100003", small100=False):
    assert (word, small100) in (("0100003", False), ("0100103", False),
                               ("0100103", True), ("0100000", True))
    addresses = (0, 3, 5) if word == "0100103" else (None,)
    hundreds = (0, 3)
    if small100:
        hundreds = (3,)
        if word == "0100103":
            addresses = (1,)
    cases = cuts()[cut]
    R = setup(cut)
    fixes = {fix(cut, case) for case in cases}
    entries = []
    groups = {}
    for triple in product(hundreds, live, (0, 3)):
        groups.setdefault(branch(cut, *triple, here=here), []).append(triple)
    for tag, group in sorted(groups.items()):
        install(R, bounds=lambda r, d: bounds(tag, r, d))
        name = tag + "-" + cut
        cert = json.load(gzip.open(here / (name + ".gz")))
        margins = []
        for (x, y, z), extra, t in product(group, sorted(fixes), addresses):
            f = {
                10: 0,
                28: 0,
                40: 0,
                30: 0,
                42: 1,
                22: 0,
                60: 0,
                66: int(word[4]),
                70: 0,
                88: int(word[6]),
                100: x,
                150: y,
                250: z,
                **({126: t} if t is not None else {}),
                **dict(extra),
            }
            assert f.keys() <= set(R.obs)
            n, j, v = R.test(cert, f)
            assert v > 0
            margins.append(v)
        entries.append(
            (name, len(cases) * len(group) * len(addresses),
             len(margins), n, j, min(margins))
        )
        R.make.cache_clear()
        del R.make
    return entries


def run(here=here, word="0100003", small100=False):
    assert (word, small100) in (("0100003", False), ("0100103", False),
                               ("0100103", True), ("0100000", True))
    print("leaf tuples checks tests H floor")
    records = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        worker = partial(verify, here=here, word=word, small100=small100)
        for result in pool.map(worker, sorted(cuts())):
            for r in result:
                records.append(r)
                print(*r, flush=True)
    assert {p.stem for p in here.glob("*.gz")} == {r[0] for r in records}
    count = 16384 if small100 else 32768 if word == "0100003" else 98304
    assert sum(r[1] for r in records) == count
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
