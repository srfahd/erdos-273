"""The opposite octants of 400 and 240 in 110, using 540 and 810."""

from collections import Counter
from dataclasses import dataclass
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
    shapes,
    original,
    ordinary,
    key,
    low,
    mean,
    entry,
    Placement,
    fees,
)


@dataclass(frozen=True)
class Mark540(Placement):
    z540: int = 3
    half540: int = 0
    ninth540: int = 0

    def extra(self, z, q, y):
        return super().extra(z, q, y) + 200 * (
            z == self.z540 and q % 2 == self.half540 and y == self.ninth540
        )


@cache
def profiles(Z, Y):
    matrices = set()
    for W, t, T, H, V in product(
        range(9), range(3), range(3), range(3), range(9) if Z == 1 else [-1]
    ):
        if Z == 1 and ((V % 3 != T) != bool(Y)):
            continue
        matrices.add(
            tuple(
                sorted(
                    (y % 3 == 0, y == W, y % 3 == t, y % 3 == T, y % 3 == H, y == V)
                    for y in range(9)
                )
            )
        )
    return sorted(matrices)


@cache
def region1(l, u, caps, j, p, Z, B, Y):
    qs = range(u, 8, 2 ** (l - 1))

    @cache
    def cell(q, at126, at378, at198, at180, at396, at540):
        a = Q(
            208
            + 200 * (q % 2 == B and at540)
            + 40 * (q == p)
            + 40 * (q % 2)
            + 200 * (q % 4 == 1)
            + 200 * (q % 2 == 1 and at180),
            1000,
        )
        b = Q(q % 2 == 0, 49) + Q(
            1 + (q % 2 == 0) + (q == 0) + at126 + at378 + (q == j), 7
        )
        c = Q(2 + at198 + int(at396 and q % 2 == 1), 11)
        return entry((a, b, c), caps, 1, 1 + (q % 4 == 1) + Q(q % 2, 5) + Q(1, 25))

    @cache
    def bands(at126, at378, at198, at180, at396, at540):
        row = [cell(q, at126, at378, at198, at180, at396, at540) for q in qs]
        values = {}
        for bits in row[0]:
            nums = sorted((r[bits] for r in row), reverse=True)
            for i in range(1 if bits is None else l, 5):
                w = 2 ** (4 - max(i, l))
                left = 0 if bits is None else w // 2
                values[i, bits] = mean(nums[left:w])
        return values

    matrices = profiles(Z, Y)
    high, pure = Counter(), Counter()
    for matrix in sorted(matrices):
        rows = [bands(*line) for line in matrix]
        for i, bits in rows[0]:
            vals = sorted(r[i, bits] for r in rows)
            count = 9 if bits is None else 6
            result = mean(vals[:count])
            target = pure if bits is None else high
            index = (i,) if bits is None else (i, bits)
            target[index + (False,)] = max(target[index + (False,)], vals[-1])
            target[index + (True,)] = max(target[index + (True,)], result)
    return high, pure


@cache
def region0(l, u, caps, p, t240, Z, B, Y):
    high, pure = Counter(), Counter()

    def cell(q, y):
        a = Q(
            456
            + 200 * (Z == 0 and q % 2 == B and y == Y)
            + 200 * (t240 == q)
            + 40 * (q == p)
            + 40 * (q % 4 == 2)
            + 240 * (q % 2)
            + 200 * (q % 4 == 1)
            + 200 * (y == 0),
            1000,
        )
        b = Q(q % 2 == 0, 49) + Q((q % 2 == 0) + (q == 0), 7)
        k = 3 if y == 0 else 2 + (q % 4 == 1) + Q(1 + q % 2, 5) + Q(2, 25)
        return entry((a, b, Q(1, 11)), caps, 0, k)

    grid = [[cell(q, y) for q in range(u, 8, 2 ** (l - 1))] for y in range(9)]
    for bits in grid[0][0]:
        rows = [sorted((r[bits] for r in row), reverse=True) for row in grid]
        for i in range(1 if bits is None else l, 5):
            w = 2 ** (4 - max(i, l))
            left = 0 if bits is None else w // 2
            vals = sorted(mean(row[left:w]) for row in rows)
            count = 9 if bits is None else 6
            result = mean(vals[:count])
            target = pure if bits is None else high
            index = (i,) if bits is None else (i, bits)
            target[index + (False,)] = vals[-1]
            target[index + (True,)] = result
    return high, pure


def widths(z, l, u, orientation, caps, n, *args, octant, **kwargs):
    b = kwargs["physical"]
    assert orientation == "1110" and kwargs["align112"] and n == 81
    state = b.z540, b.half540, b.ninth540
    if not z:
        return region0(l, u, caps, b.p, b.octant, *state)
    assert z == 1
    return region1(l, u, caps, octant, b.p, *state)


def compare(cert, j, p, t240, code):
    Z, B, Y = map(int, code)
    assert j in (0, 2, 4, 6) and (p, t240) in ((3, 7), (7, 3))
    assert code == "300" or (Z in (0, 1) and B in (0, 1) and Y in (0, 1))
    branch = Mark540(t240, 1, 1, 0, -1, 0, 0, p, 2, Z, B, Y)
    jobs = {}
    tests = double = 0
    bonus = extra810 = Q()
    for row, v in cert:
        if row[0] != "p":
            continue
        pair = core.request("333T", row, key, physical=branch)
        z, l, u = row[1:4]
        cost = fees(pair, z, l, u, "F")
        assert jobs.setdefault(pair, cost) == cost
        tests += 1
        double += pair[1]
        if z < 2:
            assert len(pair[0][0][0]) == 81
        if z == 0:
            factor = Q(v, 216 * (1000 - row[4]))
            if code != "010":
                bonus += factor * 48 * core.inside(3, l, u)
            if code == "000":
                bonus += factor * 56 * (core.inside(0, l, u) + core.inside(2, l, u))
            extra810 += factor * (32 * core.inside(1, l, u) + 16 * core.inside(3, l, u))

    def limited(*args, **kwargs):
        v = low(*args, **kwargs, region=0, octant=j)
        L = args[2]

        def charges(m, d):
            return [sum(L[pos, m] for pos in core.positions(d, y)) for y in range(d)]

        for m, d, addr in ((400, 8, 2 * p % 8), (600, 24, 12), (196, 4, 0)):
            c = charges(m, d)
            v -= Q(max(c) - c[addr], core.S)
        # 396 is already restricted to addresses 4 and 10.
        c = charges(396, 12)
        v -= Q(max(c[4], c[10]) - c[10], core.S)
        c = charges(540, 12)
        chosen = max(c[1::2]) if Z == 3 else c[4 * Z + 6 * B]
        v -= Q(max(c) - chosen, core.S)
        c = charges(810, 6)
        save810 = min(
            Q(max(c) - max(c[1:]), core.S), Q(max(c) - c[0], core.S) + extra810
        )
        assert v >= bonus + save810 >= 0
        return v - bonus - save810

    assert core.low is original and core.weights is ordinary
    core.low = limited
    core.weights = partial(widths, octant=j)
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


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    assert key == "1110Y"
    verifier.start(*map(Path, sys.argv[1:3]))
    shapes("333T")
    used, results = set(), []
    for code in ("000", "001", "010", "011", "100", "101", "110", "111", "300"):
        name = "zero" if code[0] == "0" else "odd" if code[:2] == "11" else "other"
        path = here / (name + ".gz")
        used.add(path)
        cert = json.load(gzip.open(path))
        for p, j in product((3, 7), (0, 2, 4, 6)):
            out = compare(cert, j, p, 10 - p, code)
            print(code, p, 10 - p, j, *out, flush=True)
            results.append(out)
    assert used == set(here.glob("*.gz")) and len(used) == 3 and len(results) == 72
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
