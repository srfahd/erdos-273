"""The two remaining quarters of 600 and the odd octants of 240 in 333T-ESL."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache, partial
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from move600Y.verify import (
    core,
    verifier,
    key,
    shapes,
    original,
    ordinary,
    entry,
    mean,
    fees,
    Placement as Base,
    compare as joint,
    low,
)


@cache
def region1(l, u, caps, n, j, p, leaves):
    assert n == 81
    qs = range(u, 8, 2 ** (l - 1))

    @cache
    def cell(q, at126, at378, at198, at180, at396):
        a = Q(
            208
            + 40 * (q == p)
            + 40 * (q % 2)
            + 200 * (q % 4 == 1)
            + 200 * (q % 2 == 1 and at180),
            1000,
        )
        b = Q(int(q % 2 == 0), 49) + Q(
            1 + (q % 2 == 0) + (q == 0) + at126 + at378 + (q == j), 7
        )
        c = Q(2 + at198 + int(at396 and q % 2 == 1), 11)
        k = 1 + (q % 4 == 1) + Q(q % 2, 5)
        if leaves in (1, 2, 4):
            k += Q(1, 25)
            if leaves in (2, 4):
                k += Q(q == p, 5)
        return entry((a, b, c), caps, 1, k)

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
    for W, t, T, H in product(range(9), range(3), range(3), range(3)):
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
def region0(l, u, caps, n, p, x, t240, leaves):
    high, pure = Counter(), Counter()

    def cell(q, y):
        a = Q(
            448
            + 200 * (t240 == q)
            + 40 * (q == p)
            + 40 * (x == q % 4)
            + 8
            + 240 * (q % 2)
            + 200 * (q % 4 == 1)
            + 200 * (y == 0),
            1000,
        )
        b = Q(int(q % 2 == 0), 49) + Q((q % 2 == 0) + (q == 0), 7)
        k = 2 + (q % 4 == 1) + Q(1 + q % 2, 5)
        if leaves in (1, 2, 4):
            k = 3 if y == 0 else k + Q(2, 25)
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


class Placement(Base):
    def admitted(self, m, r, z):
        if m == 240 and self.region240 == -3:
            return z != 0
        return super().admitted(m, r, z)


def widths(z, l, u, orientation, caps, n, *args, octant, t240, leaves, **kwargs):
    b = kwargs["physical"]
    assert orientation == "1110" and kwargs["align112"] and n == 81
    if not z:
        return region0(l, u, caps, n, b.p, b.x, t240, leaves)
    return region1(l, u, caps, n, octant, b.p, leaves)


def compare(cert, j, p, x, t240, leaves=0):
    assert j in (0, 2, 4, 6) and p in (1, 3, 5, 7)
    if leaves in (3, 4):
        assert x == 2 and p % 4 == 3 and t240 in (3, 7)
        assert leaves == 3 or p == t240
    elif leaves:
        assert x == 1 and p % 4 == 3 and t240 == -2 and leaves in (1, 2)
    else:
        assert x in (2, 3) and t240 in (-3, 1, 3, 5, 7)
    branch = Placement(
        t240 if t240 >= 0 else -1, 1, 1, 0, -1, 0 if t240 >= 0 else t240, 0, p, x
    )
    jobs = {}
    tests = double = 0
    q1 = q3 = both = Q()
    for row, v in cert:
        if row[0] != "p":
            continue
        pair = core.request("333T", row, key, physical=branch)
        z, l, u = row[1:4]
        cost = fees(pair, z, l, u, "F")
        assert jobs.setdefault(pair, cost) == cost
        tests += 1
        double += pair[1]
        if z == 0:
            factor = Q(v, 216 * (1000 - row[4]))
            q1 += factor * core.inside(1, l, u)
            q3 += factor * core.inside(3, l, u)
            both += factor * (l < 3 and core.inside(3, l, u))
    if leaves == 3:
        # All alternative digits or leaves, plus an overlapping child when
        # 400 and 240 occupy the same octant.
        bonus = min(104 * q1, 320 * q3, 64 * q1 + 44 * q3)
        if p == t240:
            bonus = min(bonus, 80 * q3)
    elif leaves == 4:
        bonus = 48 * q3
    elif leaves:
        bonus = min(64 * q1 + 4 * q3 * (leaves == 1), 96 * q3)
    elif t240 in (1, 5):
        bonus = Q()
    else:
        c1 = (104 - 20 * (p % 4 == 1)) * q1
        if t240 == -3:
            c3 = 80 * q3 + 16 * both
        else:
            c3 = (44 + 20 * (x == 3)) * q3 + 4 * both
        bonus = min(c1, c3)

    def limited(*args, **kwargs):
        v = low(*args, **kwargs, region=0, octant=j)
        L = args[2]
        for m, d, addr in ((196, 4, 0), (400, 8, 2 * p % 8), (600, 24, 18 * x % 24)):
            assert m in core.mixed
            c = [sum(L[pos, m] for pos in core.positions(d, y)) for y in range(d)]
            v -= Q(max(c) - c[addr], core.S)
        # 396 was already limited to region 1.
        c = [sum(L[pos, 396] for pos in core.positions(12, y)) for y in (4, 10)]
        v -= Q(max(c) - c[1], core.S)
        assert v >= bonus >= 0
        return v - bonus

    assert core.low is original and core.weights is ordinary
    core.low = limited
    core.weights = partial(widths, octant=j, t240=t240, leaves=leaves)
    try:
        m = core.check(
            "333T",
            key,
            cert,
            jobs,
            verifier.B,
            keep70=True,
            boost=True,
            parity112="E",
            parity352="S",
            parity448="L",
            tail_grid=True,
            physical=branch,
        )
    finally:
        core.low = original
        core.weights = ordinary
    assert tests > 0 and m > 0
    return tests, double, m


def cases():
    for x, p in product((0, 1), (1, 3, 5, 7)):
        if x == 1 and p % 4 == 3:
            yield x, p, -2, 1, "leaf"
            yield x, p, -2, 2, "child"
        else:
            yield x, p, -2, 0, f"base{p%4}{x}"
    for x, p in product((2, 3), (1, 3, 5, 7)):
        yield x, p, -3, 0, f"outside{p%4}{x}"
        for t in (1, 5):
            yield x, p, t, 0, f"first{p%4}{x}"
        if p % 4 == 1 or x == 3:
            for t in (3, 7):
                yield x, p, t, 0, f"third{p%4}{x}"
        else:
            yield x, p, p, 3, "same"
            yield x, p, p, 4, "same"
            yield x, p, p ^ 4, 3, "opposite"


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    verifier.start(*map(Path, sys.argv[1:3]))
    shapes("333T")
    used = set()
    results = []
    for x, p, t, leaves, name in cases():
        path = here / (name + ".gz")
        used.add(path)
        cert = json.load(gzip.open(path))
        for j in (0, 2, 4, 6):
            if name.startswith("base"):
                out = joint("110", cert, j, p, x, 0)
            else:
                out = compare(cert, j, p, x, t, leaves)
            results.append(out)
            print(x, p, t, leaves, j, *out, flush=True)
    assert used == set(here.glob("*.gz")) and len(used) == 18 and len(results) == 208
    print(
        "files",
        len(used),
        "comparisons",
        len(results),
        "tests",
        sum(v[0] for v in results),
        "double events",
        sum(v[1] for v in results),
    )
    print("minimum", min(v[-1] for v in results))
    print("PASS")


if __name__ == "__main__":
    run()
