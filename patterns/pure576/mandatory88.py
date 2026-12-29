"""Delete 88 when building the mixed loss in both small regions."""

import gzip
import json
import sys
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
from math import ceil

if not __debug__:
    raise RuntimeError("Enable assertions")

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pure576.transfer import (
    adjusted,
    core,
    here,
    verifier,
    compare,
    shapes,
    audit,
    N,
    Q,
    frames,
    combined,
)
from pure576 import confirm as cn
from replay import independent, mixed
from trim162.confirm import A

from pure576.companions import modified

initial = cn.corrected
grid = "333D"


@cache
def omit(req):
    # The mixed kernel uses binary ranks through A.
    shape, caps, order, bands = req
    assert A == 15 and all(not x for band in bands for x in band)
    assert mixed[88] == (3, 0, 0, 0, 1)
    labels = {m: d for m, d in mixed.items() if m != 88}
    if "--fast" not in sys.argv:
        return independent(req, labels)
    from all270 import signed

    original = signed.mixed
    assert original == mixed
    try:
        # Keep the fixed-size interface. This label is active at no rank.
        signed.mixed = {**labels, 88: (A + 1, 0, 0, 0, 1)}
        price = signed.task(req)
    finally:
        signed.mixed = original
    assert price[88] == 0
    if "--cross" in sys.argv:
        assert price == independent(req, labels)
    return price


def corrected(req, flag, method, pos):
    if pos[0] < 2:
        return initial(req, flag, method, pos)
    assert pos[0] in (3, 5) and not flag
    return omit(req)


def private(path, margin):
    cost = Counter()
    weight = 0
    for row, v in json.load(gzip.open(path)):
        if row[0] != "p":
            continue
        z = row[1]
        weight += v
        if z in (3, 5):
            assert row[2:4] == [1, 0]
            cost[z] += v * Q(1000, 1000 - row[6])
    assert weight > 0 and max(cost.values()) > 0
    return ceil(Q(margin * weight * 11 * N, 10**15) / max(cost.values()))


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    verifier.start(*map(Path, sys.argv[1:3]))
    frames()
    old = core.weights
    original = core.geometry
    shapes(grid)
    widths = set()
    tests = special = 0
    gaps = []
    counts = []
    try:
        core.weights = modified
        core.geometry = adjusted(grid, combined(3)["3n", "5", 0])
        cn.corrected = corrected
        for branch, b, c in product(("H1", "G270"), "LS", "LS"):
            suffix = "E" + b + c
            path = here / "without88" / branch / f"{grid}-1010Y-{suffix}.gz"
            n, d, _, margin, _, other, _ = compare(grid, path, widths, branch)
            assert margin == other and margin > 0
            k = private(path, margin)
            assert k >= 95
            gaps.append(margin)
            counts.append(k)
            tests += n
            special += d
            print(branch, suffix, n, d, margin, k, flush=True)
    finally:
        core.weights = old
        core.geometry = original
        cn.corrected = initial
    for job in sorted(widths):
        audit(*job)
    print(
        "tests",
        tests,
        "double events",
        special,
        "ordinary widths",
        len(widths),
        "omissions",
        omit.cache_info().misses,
    )
    print("minimum margin", min(gaps), "minimum projections", min(counts))
    print("PASS")


if __name__ == "__main__":
    run()
