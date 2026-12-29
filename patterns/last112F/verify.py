"""Exclude the last quarter of 112 for both keys when 40 agrees with 28."""

from itertools import product
from collections import Counter
import gzip
import json
from fractions import Fraction as Q
from functools import cache, partial
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from small270F.verify import core, verifier, shapes, tuples
from full331.audit import entry
from join210.audit import mean

ordinary = core.weights
original = core.low


@cache
def physical(z, l, u, key, caps, n, j):
    assert key in ("0100", "0110") and 0 <= j < 4 and n in (80, 81)
    p = int(key[2])
    qs = range(u, 8, 2 ** (l - 1))

    @cache
    def cell(q, at126, at198, at270, at378):
        a = Q(
            208
            + 240 * (z == 0)
            + 200 * (q % 4 == 0)
            + 200 * (z == 0 and q % 2 == 1)
            + 40 * (q % 2 == p)
            + 200 * at270,
            1000,
        )
        b = Q(z + (q % 2 == 0) + (q == j) + at126 + at378, 7)
        c = Q(1 + z + at198, 11)
        return entry((a, b, c), caps, z, 2 - z + (q % 4 == 0))

    @cache
    def row(at126, at198, at270, at378):
        cells = [cell(q, at126, at198, at270, at378) for q in qs]
        values = {}
        for bits in cells[0]:
            nums = sorted((r[bits] for r in cells), reverse=True)
            for i in range(1 if bits is None else l, 5):
                w = 2 ** (4 - max(i, l))
                left = 0 if bits is None else w // 2
                values[i, bits] = mean(nums[left:w])
        return values

    high, pure = Counter(), Counter()
    for t, w in (product(range(3), range(9)) if z else [(0, 0)]):
        rows = [
            row(
                z == 1 and y % 3 == 0,
                z == 1 and y % 3 == t,
                z == 0 and y == 0,
                z == 1 and y == w,
            )
            for y in range(9)
        ]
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


def widths(z, l, u, k, caps, n, *args, octant, **kwargs):
    return physical(z, l, u, k, caps, n, octant)


def check(g, k, cert, b352=None, b448=None):
    j = 2
    assert k in ("0100Y", "0110Y")
    jobs = {}
    tests = double = 0
    for row, v in cert:
        if row[0] != "p":
            continue
        pair = core.request(g, row, k)
        if pair not in jobs:
            jobs[pair] = core.compute_price(pair)
        tests += 1
        double += pair[1]

    def low(*args, **kwargs):
        v = original(*args, **kwargs)
        L = args[2]
        c = [sum(L[pos, 112] for pos in core.positions(8, 2 * i)) for i in range(4)]
        v -= Q(max(c) - c[j], core.S)
        for label in (330, 378):
            c = [sum(L[pos, label] for pos in core.positions(6, i)) for i in range(6)]
            v -= Q(max(c) - c[4], core.S)
        assert all(
            [*core.mixed, *core.retained(g)].count(m) == 1 for m in (112, 330, 378, 396)
        )
        c = [sum(L[pos, 396] for pos in core.positions(12, i)) for i in range(12)]
        v -= Q(max(c) - max(c[4], c[10]), core.S)
        assert v >= 0
        return v

    assert core.low is original and core.weights is ordinary
    core.low = low
    core.weights = partial(widths, octant=j)
    try:
        m = core.check(
            g,
            k,
            cert,
            jobs,
            verifier.B,
            keep70=True,
            boost=True,
            parity112="L",
            parity352=b352,
            parity448=b448,
            tail_grid=True,
        )
    finally:
        core.low = original
        core.weights = ordinary
    assert tests > 0 and m > 0
    return tests, double, m


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    verifier.start(*map(Path, sys.argv[1:3]))
    paths = set()
    results = []
    for g in tuples:
        shapes(g)
        for k in ("0100Y", "0110Y"):
            split = g == "333T" or (g == "555T" and k == "0110Y")
            for flag in ("LS" if split else "A"):
                path = here / f"{g}-{k}-{flag}.gz"
                paths.add(path)
                cert = json.load(gzip.open(path))
                out = check(g, k, cert, None if flag == "A" else flag)
                results.append(out)
                print(g, k, flag, *out, flush=True)
    assert paths == set(here.glob("*.gz")) and len(paths) == len(results) == 21
    print(
        "files",
        len(paths),
        "comparisons",
        len(results),
        "tests",
        sum(v[0] for v in results),
        "double events",
        sum(v[1] for v in results),
        "minimum",
        min(v[-1] for v in results),
    )
    print("PASS")


if __name__ == "__main__":
    run()
