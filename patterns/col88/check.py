"""Integer regional replay for 0100000 omitting 88 in one region."""

import gzip, json, sys
from pathlib import Path
from itertools import product
from functools import cache, partial
from concurrent.futures import ProcessPoolExecutor

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from joint0003.check import cuts, fix, setup, live, install, workers, bounds


def restrict(R, tag, omit, loss=None):
    if loss is None:
        loss = lambda r, d: bounds(tag, r, d)
    install(R, bounds=loss)
    price = R.make
    slot = R.l.index(88)

    @cache
    def calculate(z, *args):
        _, vals, w = price(z, *args)
        if z == omit:
            # Remove 88 only here. In this region other classes already cover every point.
            vals = vals.copy()
            vals[slot] = 0
        return z, vals, w

    R.make = calculate


def verify(cut, here=here, omit=0):
    assert omit in (0, 1)
    cases = cuts()[cut]
    R = setup(cut)
    fixes = {fix(cut, case) for case in cases}
    entries = []
    for path in sorted(here.glob(f"*-{cut}.gz")):
        tag = path.stem.split("-")[0]
        restrict(R, tag[0], omit)
        cert = json.load(gzip.open(path))
        margins = []
        # The odd parity of 100 follows from odd100Z. Positions for
        # labels irrelevant to a file are maximized by the replay.
        if omit == 1:
            assert tag in ("N", "C", "F0", "F1", "F35")
        if tag == "J":
            locations = product(live, (0, 3), (None,))
        elif tag == "N":
            # For the omission in region 1, use odd150Z as well.
            outside = (1,) if omit == 1 else (1, 3, 5)
            locations = product(outside, (0, 3), (None,))
        elif tag == "C":
            locations = [(0, 3, None)]
        else:
            assert tag[0] == "F"
            locations = [(0, 0, u) for u in map(int, tag[1:])] or [(0, 0, None)]
        for (y, z, t), extra in product(locations, sorted(fixes)):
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
                88: 0,
                100: 0,
                150: y,
                250: z,
                **({198: t} if t is not None else {}),
                **dict(extra),
            }
            assert f.keys() <= set(R.obs)
            n, j, v = R.test(cert, f)
            assert v > 0
            margins.append(v)
        count = {"J": 32, "N": 8 if omit == 1 else 24, "C": 4}.get(
            tag, len(tag) - 1 or 4
        )
        entries.append(
            (path.stem, len(cases) * count, len(margins), n, j, min(margins))
        )
        R.make.cache_clear()
        del R.make
    return entries


def run(here=here, omit=0):
    assert omit in (0, 1)
    print("leaf tuples checks tests H floor")
    records = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        worker = partial(verify, here=here, omit=omit)
        for result in pool.map(worker, sorted(cuts())):
            for r in result:
                records.append(r)
                print(*r, flush=True)
    assert {p.stem for p in here.glob("*.gz")} == {r[0] for r in records}
    print(
        "tuples",
        sum(r[1] for r in records),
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
