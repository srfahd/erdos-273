"""Integer replay for 0101000 and 0101103 with 60 in region 1."""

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


def branch(x, y, z):
    if y != 0:
        return "N"
    if x != 0:
        return "A"
    return "C" if z != 0 else "F"


@cache
def bounds(tag, r, d):
    assert r in (0, 1) and 0 <= d <= 800
    base = 200 * (2 - r) + 40 * (tag in "ACF" and r == 0) + 8 * (tag == "F")

    def H(n):
        return Q(max(0, min(800, n) - d), 1000 - d)

    def mean(h, k):
        return (
            sum(
                H(
                    base
                    + 200 * (q == 0)
                    + 200 * (r == 1 and q % 2 == h)
                    + 40 * (tag in "CF" and q % 2 == k)
                )
                for q in range(4)
            )
            / 4
        )

    minimum = min(mean(h, k) for h, k in product(range(2), repeat=2))
    edge = 2 * minimum - H(base)
    assert H(base) <= edge <= H(800)
    return edge, H(base)


def verify(cut, here=here, word="0101000"):
    assert word in ("0101000", "0101103")
    previous = word == "0101000" and cut == "555T"
    cases = cuts()[cut]
    R = setup(cut)
    fixes = {fix(cut, case) for case in cases}
    entries = []
    groups = {}
    for x, y, z, t in product((0, 3), live, (0, 3), live):
        tag = branch(x, y, z)
        if tag == "F" and not (here / f"F-{cut}.gz").exists():
            if t == 1 or previous:
                continue
            tag = "Z"
        groups.setdefault(tag, []).append((x, y, z, t if tag == "Z" else None))
    sizes = {tag: len(group) for tag, group in groups.items()}
    assert sizes.pop("N") == 48 and sizes.pop("A") == 8 and sizes.pop("C") == 4
    assert sizes == ({} if previous else {"F": 4} if "F" in groups else {"Z": 3})
    for tag, group in sorted(groups.items()):
        install(R, bounds=lambda r, d: bounds("F" if tag == "Z" else tag, r, d))
        name = tag + "-" + cut
        cert = json.load(gzip.open(here / (name + ".gz")))
        margins = []
        for (x, y, z, t), extra in product(sorted(set(group)), sorted(fixes)):
            f = {
                10: 0,
                28: 0,
                40: 0,
                30: 0,
                42: 1,
                22: 0,
                60: 1,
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
            (name, len(cases) * len(group), len(margins), n, j, min(margins))
        )
        R.make.cache_clear()
        del R.make
    return entries


def run(here=here, word="0101000"):
    from functools import partial
    assert word in ("0101000", "0101103")
    print("leaf tuples checks tests H floor")
    records = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for result in pool.map(partial(verify, here=here, word=word), sorted(cuts())):
            for r in result:
                records.append(r)
                print(*r, flush=True)
    assert {p.stem for p in here.glob("*.gz")} == {r[0] for r in records}
    deferred = [c for c in sorted(cuts()) if (here / f"Z-{c}.gz").exists()]
    count = sum(len(cuts()[c]) for c in deferred)
    if word == "0101000":
        count += 4 * len(cuts()["555T"])
    assert sum(r[1] for r in records) + count == 131072
    print("F with 126 in region 1 deferred", len(deferred), *deferred)
    if word == "0101000":
        print("555T F deferred for all four destinations of 126")
    print("checked tuples", 131072 - count, "deferred F tuples", count)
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
