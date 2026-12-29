"""Exclude the even half of region 1 at 180 in 1110Y."""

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
from loc1110Y.verify import core, verifier, grids, shapes, restrict, original, key
from full331.audit import entry
from join210.audit import mean
from twins1111.verify import fees

ordinary = core.weights


@cache
def region1(l, u, caps, n):
    assert n in (80, 81)
    qs = range(u, 8, 2 ** (l - 1))

    @cache
    def cell(q, at126, at378, at198, at180):
        a = Q(
            208 + 40 * (q % 2) + 200 * (q % 4 == 1) + 200 * (q % 2 == 0 and at180), 1000
        )
        b = Q(1 + (q % 2 == 0) + (q == 0) + at126 + at378, 7)
        c = Q(2 + at198, 11)
        return entry((a, b, c), caps, 1, 1 + (q % 4 == 1) + Q(q % 2, 5))

    @cache
    def bands(at126, at378, at198, at180):
        row = [cell(q, at126, at378, at198, at180) for q in qs]
        values = {}
        for bits in row[0]:
            nums = sorted((r[bits] for r in row), reverse=True)
            for i in range(1 if bits is None else l, 5):
                w = 2 ** (4 - max(i, l))
                left = 0 if bits is None else w // 2
                values[i, bits] = mean(nums[left:w])
        return values

    matrices = set()
    for W, t, T in product(range(9), range(3), range(3)):
        matrices.add(
            tuple(
                sorted((y % 3 == 0, y == W, y % 3 == t, y % 3 == T) for y in range(9))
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


def widths(z, l, u, orientation, caps, n, *args, **kwargs):
    if not z:
        return ordinary(z, l, u, orientation, caps, n, *args, **kwargs)
    assert z == 1 and orientation == "1110" and kwargs["align112"]
    return region1(l, u, caps, n)


def low(g, k, L, *args, **kwargs):
    v = restrict(g, k, L, *args, **kwargs, locations={330: "1", 378: "1", 396: "1"})
    assert 180 in core.mixed
    cost = [sum(L[pos, 180] for pos in core.positions(12, r)) for r in range(12)]
    v -= Q(max(cost) - cost[4], core.S)
    assert v >= 0
    return v


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    assert core.low is original and core.weights is ordinary and key == "1110Y"
    verifier.start(*map(Path, sys.argv[1:3]))
    results = []
    used = set()
    core.low = low
    core.weights = widths
    try:
        for g in grids:
            shapes(g)
            path = here / f"{g}-{key}-E.gz"
            used.add(path)
            cert = json.load(gzip.open(path))
            jobs = {}
            count = double = 0
            for row, v in cert:
                if row[0] != "p":
                    continue
                pair = core.request(g, row, key)
                rates = fees(pair, *row[1:4], "F")
                assert jobs.setdefault(pair, rates) == rates
                count += 1
                double += pair[1]
            margin = core.check(
                g,
                key,
                cert,
                jobs,
                verifier.B,
                keep70=True,
                boost=True,
                parity112="E",
                extra44=g != "330T",
                tail_grid=True,
            )
            assert count > 0 and margin > 0
            print(g, count, double, margin, flush=True)
            results.append((count, double, margin))
    finally:
        core.weights = ordinary
        core.low = original
    assert used == set(here.glob("*.gz")) and len(used) == 9
    print(
        "files",
        len(used),
        "tests",
        sum(v[0] for v in results),
        "double events",
        sum(v[1] for v in results),
    )
    print("minimum", min(v[2] for v in results))
    print("PASS")


if __name__ == "__main__":
    run()
