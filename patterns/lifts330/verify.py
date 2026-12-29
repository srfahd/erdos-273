"""Private points in three lifts of 330 with at most one missing row."""

from functools import cache
from fractions import Fraction as Q
import gzip
from itertools import product
import json
from math import lcm
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from pair330.thirds import (
    core, verifier, corrected, shapes, decode, audit, mixed, A, J,
    histogram, strips, experiment, paired, reduced, key,
)
from fine70.short import price as short_price

grids = ("330T", "331T", "333T", "335T", "551T", "553T", "555D", "555T")


def direct(req, flag):
    shape, caps, order, bands = req
    den = lcm(*(x.denominator for line in bands for x in line))
    events = []
    for (a, b), (n, _) in histogram(shape, A, J).items():
        active = {m: t[2:] for m, t in mixed.items() if t[0] <= a and t[1] <= b}
        assert b >= 1 and 330 in active
        if b == 1:
            assert n % 53 == 0
            events.append((n // 53 * 26 * den, {m: t for m, t in active.items() if m != 330}))
            n = n // 53 * 27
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
def shorter(req, flag):
    assert len(req[0][0]) == 80 and len(set(req[0][0])) == 1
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
    price = {m: (27 * v + 26 * second[m] + 52) // 53 for m, v in first.items()}
    if "--cross" in sys.argv:
        other = direct(req, flag)
        assert all(0 <= price[m] - other[m] <= 1 for m in price)
    return price


@cache
def direct_pair(req, flag, mode):
    shape, caps, order, bands = req
    den = lcm(*(x.denominator for line in bands for x in line))
    events = []
    for (a, b), (n, _) in histogram(shape, A, J).items():
        active = {m: t[2:] for m, t in mixed.items() if t[0] <= a and t[1] <= b}
        assert b >= 1 and 330 in active and (198 in active) == (b >= 2)
        if (b == 1) == (mode == "single"):
            del active[330]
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
def pair(req, flag, mode):
    assert mode in ("single", "same")
    assert len(req[0][0]) == 81 and len(set(req[0][0])) == 1
    assert mixed[330] == (1, 1, 1, 0, 1) and mixed[198] == (1, 2, 0, 0, 1)
    if ("--paired" if flag else "--fast") not in sys.argv:
        return direct_pair(req, flag, mode)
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
        if mode == "same":
            assert J < 12
            model.mixed = {**mixed, 330: (1, 12, 1, 0, 1)}
            omitted = calc(req)
            assert omitted[330] == 0
    finally:
        model.mixed = original
    if mode == "same":
        first = core.compute_price((req, flag))
        assert first.keys() == second.keys() == omitted.keys()
        result = {m: v + omitted[m] - max(0, second[m] - 1) for m, v in first.items()}
    else:
        result = second
    assert min(result.values()) >= 0
    if "--cross" in sys.argv:
        other = direct_pair(req, flag, mode)
        assert all(0 <= result[m] - other[m] <= 2 for m in result)
    return result


def plans(grid, b, c):
    filename = f"{grid}-{key}-E{b}{c}.gz"
    if grid == "333T" or (grid == "555T" and (b, c) == ("S", "L")):
        for mode in ("single", "same"):
            parent = here / mode if grid == "333T" and (b, c) == ("S", "L") else here
            yield mode, parent / filename
    else:
        yield "triple", here / filename


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    verifier.start(*map(Path, sys.argv[1:3]))
    gaps = []
    widths, files = set(), set()
    tests = special = 0
    for grid, b, c in product(grids, "LS", "LS"):
        shapes(grid)
        for mode, path in plans(grid, b, c):
            files.add(path)
            assert decode(path) == (grid, key, ("E", b, c))
            cert = json.load(gzip.open(path))
            for branch in ("H1", "G270"):
                jobs = {}
                count = weight = 0
                credit = Q()
                for row, v in cert:
                    if row[0] != "p":
                        continue
                    req, flag = job = core.request(grid, row, key)
                    z, l, u = pos = tuple(row[1:4])
                    if z < 2:
                        n = len(req[0][0])
                        assert n == 81 - (str(z) == grid[2])
                        widths.add((z, l, u, key[:4], req[1], n, True))
                    if z == 1:
                        if mode == "triple":
                            price = (shorter if n == 80 else reduced)(req, flag)
                        else:
                            price = pair(req, flag, mode)
                        if l >= 2 and u % 2:
                            price = {**price, 336: 0}
                    else:
                        calc = short_price if grid == "330T" else corrected
                        price = {**calc(req, flag, branch, pos), 336: 0, 378: 0, 396: 0}
                        if z == 0 and branch == "H1" and (l, u) in ((2, 1), (3, 1)):
                            credit += Q(40 * v * (n - 72), 24 * 81 * (1000 - req[1][0]))
                    if job in jobs:
                        assert jobs[job] == price
                    jobs[job] = price
                    count += 1
                    special += flag
                    weight += v
                try:
                    gap = core.check(
                        grid, key, cert, jobs, verifier.B,
                        keep70=True, boost=True, parity112="E", parity352=b, parity448=c,
                        inside330=True, tail_grid=True,
                    )
                except AssertionError as error:
                    ((label, value),) = error.args
                    assert label == key and value <= 0
                    gap = value * 10**15 // weight
                gap += credit * 10**15 // weight
                assert gap > 0 and count
                gaps.append(gap)
                tests += count
                print(grid, mode, branch, path.stem, count, gap, flush=True)
    for job in sorted(widths):
        audit(*job)
    assert files == set(here.rglob("*.gz"))
    print("files", len(files), "comparisons", len(gaps))
    print("tests", tests, "double events", special, "widths", len(widths))
    print("short requests", shorter.cache_info().misses, "minimum", min(gaps))
    print("PASS")


if __name__ == "__main__":
    run()
