"""Separate the octant of 240 and shorten 70 on three eighths in 333T-1110Y-ESL."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from next180Y.verify import core, verifier, shapes, low, original, key
from full331.audit import entry
from join210.audit import mean
from twins1111.verify import fees

from functools import partial
from math import gcd

ordinary = core.weights


@cache
def region1(l, u, caps, n, reg, j, p, x, s, h, t240):
    assert n in (80, 81)
    qs = range(u, 8, 2 ** (l - 1))

    @cache
    def cell(q, at126, at378, at198, at180, at396):
        a = Q(
            208
            + 200 * (t240 == q + 10)
            + 40 * (q == p)
            + 40 * (x == 10 + q % 4)
            + 40 * (q % 2)
            + 200 * (q % 4 == 1)
            + 200 * (reg == 1 and q % 2 == 1 and at180),
            1000,
        )
        b = Q(int(q % 2 == s), 49) + Q(
            1 + (q % 2 == 0) + (q == 0) + at126 + at378 + (q == j), 7
        )
        c = Q(2 + at198 + int(at396 and q % 2 == h), 11)
        return entry((a, b, c), caps, 1, 1 + (q % 4 == 1) + Q(q % 2, 5))

    @cache
    def bands(at126, at378, at198, at180, at396):
        row = [cell(q, at126, at378, at198, at180, at396) for q in qs]
        values = {}
        for bits in row[0]:
            nums = sorted((r[bits] for r in row), reverse=True)
            for i in range(1 if bits is None else l, 5):
                w = 2 ** (4 - max(i, l))
                left = 0 if bits is None else w // 2
                values[i, bits] = mean(nums[left:w])
        return values

    matrices = set()
    for W, t, T, H in product(
        range(9), range(3), range(3), range(3) if h >= 0 else [0]
    ):
        matrices.add(
            tuple(
                sorted(
                    (y % 3 == 0, y == W, y % 3 == t, y % 3 == T, y % 3 == H)
                    for y in range(9)
                )
            )
        )
    high, pure = Counter(), Counter()
    for matrix in sorted(matrices):
        rows = [bands(*line) for line in matrix]
        for i, bits in rows[0]:
            vals = sorted(r[i, bits] for r in rows)
            count = 9 if bits is None else 6
            result = (9 * sum(vals[:count]) - (81 - n) * vals[0]) / (
                9 * count - (81 - n)
            )
            target = pure if bits is None else high
            index = (i,) if bits is None else (i, bits)
            target[index + (False,)] = max(target[index + (False,)], vals[-1])
            target[index + (True,)] = max(target[index + (True,)], result)
    return high, pure


@cache
def region0(l, u, caps, n, reg, t, r, p, x, s, t240):
    high, pure = Counter(), Counter()

    def cell(q, y):
        active = reg == 0 and q % 2 == 0 and y % 3 == t
        a = Q(
            448
            + 200 * (t240 == q)
            + 40 * (q == p)
            + 40 * (x == q % 4)
            + 8 * (r == 0)
            + 240 * (q % 2)
            + 200 * (q % 4 == 1)
            + 200 * (y == 0)
            + 200 * active,
            1000,
        )
        b = Q(int(q % 2 == s), 49) + Q((q % 2 == 0) + (q == 0), 7)
        k = 3 if active or y == 0 else 2 + (q % 4 == 1) + Q(1 + q % 2, 5) + Q(1, 25)
        return entry((a, b, Q(1, 11)), caps, 0, k)

    grid = [[cell(q, y) for q in range(u, 8, 2 ** (l - 1))] for y in range(9)]
    for bits in grid[0][0]:
        rows = [sorted((r[bits] for r in row), reverse=True) for row in grid]
        for i in range(1 if bits is None else l, 5):
            w = 2 ** (4 - max(i, l))
            left = 0 if bits is None else w // 2
            vals = sorted(mean(row[left:w]) for row in rows)
            count = 9 if bits is None else 6
            result = (9 * sum(vals[:count]) - (81 - n) * vals[0]) / (
                9 * count - (81 - n)
            )
            target = pure if bits is None else high
            index = (i,) if bits is None else (i, bits)
            target[index + (False,)] = vals[-1]
            target[index + (True,)] = result
    return high, pure


from move600Y.verify import Placement


def widths(z, l, u, orientation, caps, n, *args, octant, s, h, t240, **kwargs):
    b = kwargs["physical"]
    assert (
        orientation == "1110" and kwargs["align112"] and n in ((80, 81) if z else (81,))
    )
    if not z:
        return region0(l, u, caps, n, b.region, b.third, b.r750, b.p, b.x, s, t240)
    return region1(l, u, caps, n, b.region, octant, b.p, b.x, s, h, t240)


from g333.confirm import finish


@cache
def short(req, depth):
    assert depth in (3, 4)
    can = finish.mixed
    assert can[70] == (1, 0, 1, 1, 0)
    labels = {**can, 70: (depth, 0, 1, 1, 0)}
    if "--fast" not in sys.argv:
        return finish.independent(req, labels)
    from all270 import signed

    original = signed.mixed
    assert original == can
    try:
        signed.mixed = labels
        prices = signed.task(req)
    finally:
        signed.mixed = original
    if "--cross" in sys.argv:
        assert prices == finish.independent(req, labels)
    return prices


def compare(code, cert, j, p, x, h, v, dig, a810=-1):
    assert a810 == -1 or (a810 in (0, 1, 2) and v in (3, 7) and dig == "X")
    assert code in ("001", "110")
    assert (
        j in (-1, 0, 2, 4, 6)
        and p in (-2, 1, 3, 5, 7)
        and x in (-2, 0, 1, 2, 3)
        and h in (-1, 0, 1)
    )
    assert v in (-3, -1, *range(8), *range(10, 18))
    assert dig in (
        ("G", "N") if v in (0, 2, 4, 6) else ("X", "B") if v in (3, 7) else ("X",)
    )
    g, flags = "333T", "ESL"
    reg, half, t = map(int, code)
    assert half == reg
    r, s, t240 = 0, 0, v
    branch = Placement(
        t240 % 10 if t240 >= 0 else -1,
        reg,
        reg,
        t,
        -1,
        t240 // 10 if t240 >= 0 else (3 if t240 == -1 else 0),
        r,
        p,
        x,
    )
    jobs = {}
    tests = double = weight = 0
    c1 = c3 = c8 = Q()
    for row, v in cert:
        if row[0] != "p":
            continue
        pair = core.request(g, row, key, physical=branch)
        z, l, u = row[1:4]
        cost = fees(pair, z, l, u, "F")
        if dig == "G" and z == 0 and core.inside(t240 % 4, l, u):
            assert not pair[1]
            alt = short(pair[0], 3 if l < 3 else 4)
            cost = (
                alt if l == 3 else {m: (v + alt[m] + 1) // 2 for m, v in cost.items()}
            )
        assert jobs.setdefault(pair, cost) == cost
        weight += v
        tests += 1
        double += pair[1]
        if z < 2:
            n = len(pair[0][0][0])
            assert n == 81
        if z == 0:
            factor = Q(9 * v, 24 * 81 * (1000 - row[4]))
            c1 += (
                factor
                * (
                    (
                        0
                        if t240 in (1, 5)
                        else 104 - 20 * (p >= 0 and p % 4 == 1) - 40 * (x == 1)
                    )
                )
                * core.inside(1, l, u)
            )
            c3 += (
                factor
                * (
                    (96 if l < 3 else 80)
                    if t240 not in (1, 3, 5, 7)
                    else ((68 if x == 3 else 48) if t240 in (3, 7) else 0)
                )
                * core.inside(3, l, u)
            )

            if a810 >= 0:
                c8 += factor * (32 * core.inside(1, l, u) + 16 * core.inside(3, l, u))
            if dig == "B" and core.inside(3, l, u):
                c1 += factor * (52 - 20 * (p == t240) - 20 * (x == 3))
            if dig == "N" and core.inside(t240 % 4, l, u):
                credit = 24 * (4 if reg == 0 else 1)
                c1 += factor * credit
                c3 += factor * credit

    def limited(*args, **kwargs):
        v = low(*args, **kwargs, region=r, octant=j)
        L = args[2]
        for m, code in ((400, p), (600, x)):
            if code == -2:
                continue
            d = gcd(24, m)
            c = [sum(L[pos, m] for pos in core.positions(d, y)) for y in range(d)]
            if m == 400:
                b = c[2 * code % 8]
            else:
                (y,) = [
                    k
                    for k in range(24)
                    if k % 3 == code // 10 and k % 8 == 2 * (code % 10)
                ]
                b = c[y]
            v -= Q(max(c) - b, core.S)
        c = [sum(L[pos, 196] for pos in core.positions(4, y)) for y in range(4)]
        v -= Q(max(c) - c[0], core.S)
        if h >= 0:
            c = [sum(L[pos, 396] for pos in core.positions(12, y)) for y in (4, 10)]
            v -= Q(max(c) - c[h], core.S)
        if a810 >= 0:
            assert 810 in core.mixed
            c = [sum(L[pos, 810] for pos in core.positions(6, y)) for y in range(6)]
            changes = (Q(max(c) - c[0], core.S) + c8, Q(max(c) - max(c[1:]), core.S))
            v -= min(changes) if a810 == 2 else changes[a810]
        assert v >= min(c1, c3) >= 0
        return v - min(c1, c3)

    assert core.low is original and core.weights is ordinary and weight > 0
    core.low = limited
    core.weights = partial(widths, octant=j, s=s, h=h, t240=t240)
    try:
        m = core.check(
            g,
            key,
            cert,
            jobs,
            verifier.B,
            keep70=True,
            boost=True,
            parity112="E",
            parity352=flags[1],
            parity448=flags[2],
            tail_grid=True,
            physical=branch,
        )
    finally:
        core.low = original
        core.weights = ordinary

    assert m > 0
    return tests, double, m


def cases():
    for code in ("001", "110"):
        for p in (1, 3):
            for x in ((-2,) if code == "001" else (2, 3)):
                for v in (0, 2, 4, 6):
                    for j in (0, 2, 4, 6):
                        for dig in (("G",) if code == "110" and p == 3 else ("G", "N")):
                            yield code, j, p, x, (1 if code == "110" else -1), v, dig


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    verifier.start(*map(Path, sys.argv[1:3]))
    shapes("333T")
    paths = set()
    results = []
    for code, j, p, x, h, v, dig in cases():
        path = here / f"{code}-{p}.gz"
        cert = json.load(gzip.open(path))
        ans = compare(code, cert, j, p, x, h, v, dig)
        print(code, j, p, x, h, v, dig, *ans, flush=True)
        results.append(ans)
        paths.add(path)
    assert paths == set(here.glob("*.gz")) and len(paths) == 4
    assert len(results) == 160
    print(
        "files",
        len(paths),
        "comparisons",
        len(results),
        "tests",
        sum(x[0] for x in results),
        "double events",
        sum(x[1] for x in results),
        "minimum",
        min(x[2] for x in results),
    )
    print("PASS")


if __name__ == "__main__":
    run()
