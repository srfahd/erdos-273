"""Private points in every lift of 330 modulo 990."""

from functools import cache
import gzip
from itertools import product
import json
from math import lcm
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "fine70"))
from replay import core, verifier, corrected, shapes, decode, audit, mixed, A, J, histogram, strips, experiment
from join210.double import experiment as paired

key = "1010Y"
grids = ("333D",)


@cache
def direct(req, flag):
    shape, caps, order, bands = req
    den = lcm(*(x.denominator for line in bands for x in line))
    events = []
    for (a, b), (n, _) in histogram(shape, A, J).items():
        active = {m: t[2:] for m, t in mixed.items() if t[0] <= a and t[1] <= b}
        assert b >= 1 and 330 in active
        if b == 1:
            assert n % 2 == 0
            n //= 2
            events.append((n * den, {m: t for m, t in active.items() if m != 330}))
        events.append((n * den, active))
    for b, a, n, active in strips(shape):
        assert 330 not in active
        if bands[b][a]:
            events.append((-n * int(bands[b][a] * den), active))
    calc = paired(caps) if flag else experiment(caps, 5, 0)
    gross = calc(order, events)
    assert all(v >= 0 for v in gross.values())
    return {m: -((-v) // den) for m, v in gross.items()}


@cache
def reduced(req, flag):
    assert len(req[0][0]) == 81 and len(set(req[0][0])) == 1
    assert mixed[330] == (1, 1, 1, 0, 1)
    if ("--paired" if flag else "--fast") not in sys.argv:
        return direct(req, flag)
    if flag:
        from digit210 import speclib as model
        calc = model.shared_price
    else:
        from all270 import signed as model
        calc = model.task
    original = model.mixed
    assert original == mixed
    try:
        model.mixed = {**mixed, 330: (1, 2, 1, 0, 1)}
        second = calc(req)
    finally:
        model.mixed = original
    first = core.compute_price((req, flag))
    assert first.keys() == second.keys()
    price = {m: (v + second[m] + 1) // 2 for m, v in first.items()}
    if "--cross" in sys.argv:
        other = direct(req, flag)
        assert all(0 <= price[m] - other[m] <= 1 for m in price)
    return price


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    verifier.start(*map(Path, sys.argv[1:3]))
    gaps = []
    widths, files = set(), set()
    tests = special = 0
    for grid, branch, b, c in product(grids, ("H1", "G270"), "LS", "LS"):
        shapes(grid)
        path = here / branch / f"{grid}-{key}-E{b}{c}.gz"
        files.add(path)
        assert decode(path) == (grid, key, ("E", b, c))
        cert = json.load(gzip.open(path))
        jobs = {}
        count = 0
        for row, v in cert:
            if row[0] != "p":
                continue
            req, flag = job = core.request(grid, row, key)
            z, l, u = pos = tuple(row[1:4])
            if z < 2:
                n = len(req[0][0])
                assert n == 81
                widths.add((z, l, u, key[:4], req[1], n, True))
            price = reduced(req, flag) if z == 1 else corrected(req, flag, branch, pos)
            if job in jobs:
                assert jobs[job] == price
            jobs[job] = price
            count += 1
            special += flag
        gap = core.check(
            grid, key, cert, jobs, verifier.B,
            keep70=True, boost=True, parity112="E", parity352=b, parity448=c,
            inside330=True, tail_grid=True, ninth=1 if branch == "H1" else None,
        )
        assert gap > 0 and count
        gaps.append(gap)
        tests += count
        print(grid, branch, "E" + b + c, count, gap, flush=True)
    for job in sorted(widths):
        audit(*job)
    assert files == set(here.glob("H1/*.gz")) | set(here.glob("G270/*.gz"))
    print("files", len(files), "tests", tests, "double events", special, "widths", len(widths))
    print("reduced requests", reduced.cache_info().misses, "minimum", min(gaps))
    print("PASS")


if __name__ == "__main__":
    run()
