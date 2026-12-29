"""Compulsory mixed classes and an additional physical length at 378."""

from collections import Counter
from functools import cache
from itertools import product
from math import gcd, ceil
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pure576.next import (
    core,
    verifier,
    here,
    compare,
    shapes,
    audit,
    adjusted,
    combined,
    frames,
    key,
    grid,
    regions,
    labels,
    scale,
    Q,
)
from full331.audit import entry, avg
from join210.audit import lengths, mean

N = 256 * 243
ordinary = core.weights
unrestricted = set(core.mixed) - {
    10,
    22,
    28,
    30,
    40,
    42,
    60,
    66,
    70,
    88,
    100,
    112,
    126,
    150,
    198,
    210,
    250,
    270,
    352,
    448,
}
assert 378 in unrestricted and set(labels) <= set(core.retained(grid))


@cache
def new_widths(level, arm, caps, octant=None, at400=None):
    # The third of 126 is 0 mod 3. Use all nine ninths for 378.
    high, pure = Counter(), Counter()
    qs = [q for q in range(8) if q % (2 ** (level - 1)) == arm]

    def cell(q, y, t):
        a, b, c = lengths(1, q % 4, y, 1, 0, 1, 0, 0)
        a += Q(q == at400, 25)
        b += Q((q == 0) + (y == t) + (q == octant), 7)
        excluded = 1 + (q % 4 == 1) + Q(q % 4 == 3, 5)
        return entry((a, b, c), caps, 1, excluded)

    rows = {
        tuple(sorted(tuple(tuple(cell(q, y, t).items()) for q in qs) for y in range(9)))
        for t in range(9)
    }
    assert len(rows) <= 2
    for data in rows:
        matrix = [[dict(e) for e in row] for row in data]
        for bits in matrix[0][0]:
            ranked = [sorted([v[bits] for v in row], reverse=True) for row in matrix]
            for a in range(1 if bits is None else level, 5):
                w = 2 ** (4 - max(a, level))
                lo = 0 if bits is None else w // 2
                bands = sorted(mean(row[lo:w]) for row in ranked)
                if bits is None:
                    pure[a, False] = max(pure[a, False], bands[-1])
                    pure[a, True] = max(pure[a, True], avg(bands))
                else:
                    high[a, bits, False] = max(high[a, bits, False], bands[-1])
                    high[a, bits, True] = max(high[a, bits, True], avg(bands[:6]))
    return high, pure


def modified(z, level, arm, orient, caps, n, *args, **kwargs):
    assert orient == "1010" and n == 81
    base = ordinary(z, level, arm, orient, caps, n, *args, **kwargs)
    if not z:
        return base
    assert (
        z == 1
        and kwargs.get("align112")
        and kwargs.get("boost", len(args) >= 4 and args[3])
    )
    stronger = new_widths(level, arm, caps)
    assert all(
        v <= prior[k] for prior, new in zip(base, stronger) for k, v in new.items()
    )
    return stronger


def charges(path, branch, checks):
    # Reuse the exact price calculation and retain its per-test low charges.
    old = core.low
    records = []

    def record(cut, k, L, R, *args, **kwargs):
        assert cut == grid and k == key
        records.append(L)
        return old(cut, k, L, R, *args, **kwargs)

    try:
        core.low = record
        count, double, _, base, _, check, _ = compare(grid, path, checks, branch)
    finally:
        core.low = old
    assert base == check < 0
    (L,) = records
    W = Counter()
    for row, v in json.load(gzip.open(path)):
        if row[0] == "p":
            W[row[1]] += v
    total = sum(W.values())
    cost = {z: Q(scale * W[z], N * total) for z in regions}
    p = {}
    for m in unrestricted | set(labels):
        t = gcd(24, m)
        for r in range(t):
            val = Q(
                sum(L[pos, m] for pos in core.positions(t, r)) * scale, core.S * total
            )
            assert val >= 0
            z = 3 * (r % 2) + r % 3 if m % 3 == 0 else "L" if r % 2 == 0 else "S"
            for dest in (None, z, (z, r % 8)):
                p[m, dest] = max(p.get((m, dest), Q()), val)
    return count, double, base, cost, p


def branches():
    for method, a, b in product(("H1", "G270"), "LS", "LS"):
        flag = "E" + a + b
        yield method, flag, here / method / f"{grid}-{key}-{flag}.gz"


def locate():
    margins = []
    for method, flag, path in branches():
        _, _, base, _, p = charges(path, method, set())
        margin = (base + p[378, None] - max(p[378, z] for z in (0, 3, 5))) // 1
        assert margin > 0
        margins.append(margin)
    print("378 outside region 1", *margins)


targets = {
    "01": (180, 240, 420, 630, 660, 750, 810, 990, 1050, 1470),
    "015": (330, 600, 672, 882, 1320),
    "15": (336,),
    "135": (396, 756, 1008),
    "0135": (462, 540, 1200, 1620, 1800, 2016, 2160, 2310),
    "L": (280, 490, 700),
    "LS": (196, 400, 616, 640, 880),
}


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    verifier.start(*map(Path, sys.argv[1:3]))
    frames()
    original = core.geometry
    shapes(grid)
    checks = set()
    counts = paired = 0
    available = {}
    absence = {}
    points = {}
    union = set()
    stronger = {}
    parity = []
    cut180 = []
    cut336 = []
    cases = []
    try:
        core.geometry = adjusted(grid, combined(3)["3n", "5", 0])
        locate()
        core.weights = modified
        for method, flag, path in branches():
            n, d, base, cost, p = charges(path, method, checks)
            counts += n
            paired += d
            for m in unrestricted - {378}:
                absence[m] = min(absence.get(m, 10**18), (base + p[m, None]) // 1)
                for z in (regions if m % 3 == 0 else ("L", "S")):
                    margin = (base + p[m, None] - p[m, z]) // 1
                    stronger[m, z] = min(stronger.get((m, z), 10**18), margin)
                    if margin <= 0:
                        available.setdefault(m, set()).add(z)

            def restricted(m, pred):
                t = gcd(24, m)
                return (
                    base
                    + p[m, None]
                    - max(p[m, (1, r % 8)] for r in range(t) if r % 6 == 4 and pred(r))
                ) // 1

            cut180.append(restricted(180, lambda r: r % 4 == 0))
            cut336.append(restricted(336, lambda r: r % 8 == 2))
            if method != "H1" or flag[1] != "S":
                parity.append(restricted(240, lambda r: r % 4 == 0))
            for m in labels:
                for z in (3, 5):
                    req = ceil((base + p[m, None]) / cost[z])
                    points[m, z] = min(points.get((m, z), N), req)
            left = []
            for xyz in product(regions, repeat=3):
                if (
                    base + sum(p[m, None] - p[m, z] for m, z in zip(labels, xyz)) // 1
                    <= 0
                ):
                    left.append("".join(map(str, xyz)))
            union.update(left)
            cases.append(len(left))
            print(method, flag, base, "remaining", len(left), *left, flush=True)
    finally:
        core.geometry = original
        core.weights = ordinary
    for job in checks:
        audit(*job)
    print(
        "tests",
        counts,
        "double events",
        paired,
        "ordinary widths",
        len(checks),
        "refined widths",
        new_widths.cache_info().misses,
    )
    print("union", len(union), *sorted(union))
    assert all(v > 0 for v in cut180 + cut336 + parity)
    assert len(union) == 13 and sum(cases) == 44
    print("minimum exclusions in region 1", min(cut180), min(cut336), min(parity))
    print("minimum private projections in region 3 or 5")
    for m in labels:
        print(m, points[m, 3], points[m, 5])
        assert min(points[m, z] for z in (3, 5)) >= (22 if m == 1296 else 28)
    expected = {m: t for t, lst in targets.items() for m in lst}
    assert set(expected) == {m for m in absence if absence[m] > 0}
    print(
        "mixed label, possible destinations, minimum margin for excluded placements or absence"
    )
    for m in sorted(absence):
        if absence[m] > 0:
            tag = "".join(map(str, sorted(available[m])))
            assert tag == expected[m]
            margins = [
                v for (k, z), v in stronger.items() if k == m and z not in available[m]
            ]
            print(m, tag, min([absence[m]] + margins))
    print("PASS")


if __name__ == "__main__":
    run()
