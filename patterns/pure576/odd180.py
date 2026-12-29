"""An odd-half 180 in region 1 on profile 333D-3n-5."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pure576.companions import (
    Q, core, verifier, here, grid, key, adjusted, combined, unrestricted,
    entry, lengths, mean, avg, ordinary, shapes,
)
from third180.verify import Position
from fine70.replay import corrected


@cache
def widths(level, arm, caps, third):
    high, pure = Counter(), Counter()
    qs = [q for q in range(8) if q % (2 ** (level - 1)) == arm]

    def cell(q, y, t):
        a, b, c = lengths(1, q % 4, y, 1, 0, 1, 0, 0)
        a += Q(q % 2 == 1 and y % 3 == third, 5)
        b += Q((q == 0) + (y == t), 7)
        excluded = 1 + (q % 4 == 1) + Q(q % 4 == 3, 5)
        return entry((a, b, c), caps, 1, excluded)

    # Evaluate all ninths of 378. Only permutations of the nine rows are discarded.
    matrices = {
        tuple(sorted(tuple(tuple(cell(q, y, t).items()) for q in qs) for y in range(9)))
        for t in range(9)
    }
    assert len(matrices) <= 3
    for data in matrices:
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
    branch = kwargs["physical"]
    assert orient == "1010" and n == 81 and (branch.region, branch.half) == (1, 1)
    if not z:
        return ordinary(z, level, arm, orient, caps, n, *args, **kwargs)
    assert z == 1 and kwargs.get("align112")
    return widths(level, arm, caps, branch.third)


original_low = core.low


def restricted(cut, k, L, *args, **kwargs):
    assert (cut, k) == (grid, key)
    charge = original_low(cut, k, L, *args, **kwargs)
    for m in (330, 336, 378, 396):
        assert m in unrestricted and m % 6 == 0
        t = gcd(24, m)
        prices = [sum(L[pos, m] for pos in core.positions(t, r)) for r in range(t)]
        charge -= Q(max(prices) - max(prices[4::6]), core.S)
    assert charge >= 0
    return charge


class Odd(Position):
    """H1 credit when the ninth of 270 has overlap on quarter 1."""

    H0 = False

    def loss(self, z, level, arm, cap, n):
        bands, excess = super().loss(z, level, arm, cap, n)
        if z == 0:
            assert n == 81 and excess == 0
            if (level, arm) in ((2, 1), (3, 1)):
                excess = Q(40, 9 * (1000 - cap) * (2 if level == 2 else 1))
            if self.H0 and (level, arm) == (2, 0):
                excess = Q(40, 9 * (1000 - cap))
        return bands, excess


class Both(Odd):
    H0 = True


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    verifier.start(*map(Path, sys.argv[1:3]))
    shapes(grid)
    original = core.geometry
    jobs = {}
    counts = []
    try:
        core.geometry = adjusted(grid, combined(3)["3n", "5", 0])
        core.weights = modified
        core.low = restricted
        for b, c in product("LS", repeat=2):
            suffix = "E" + b + c
            path = here / "odd180" / (suffix + ".gz")
            cert = json.load(gzip.open(path))
            for method, cls in (("G270", Position), ("H0", Both), ("G150", Odd)):
                for third in (0, 1):
                    branch = cls(-1, 1, 1, third)
                    prices = {}
                    tests = special = 0
                    for row, _ in cert:
                        if row[0] != "p":
                            continue
                        tests += 1
                        pos = tuple(row[1:4])
                        req, flag = pair = core.request(grid, row, key, physical=branch)
                        special += flag
                        action = method if pos[0] == 0 else "H0"
                        job = (req, flag, action)
                        if job not in jobs:
                            jobs[job] = corrected(req, flag, action, pos, vertical=True)
                        assert prices.setdefault(pair, jobs[job]) == jobs[job]
                    margin = core.check(
                        grid, key, cert, prices, verifier.B,
                        keep70=True, boost=True, parity112="E",
                        parity352=b, parity448=c, physical=branch, tail_grid=True,
                    )
                    assert margin > 0
                    print(suffix, "11" + str(third), method, tests, special, margin, flush=True)
                    counts.append((tests, special, margin))
    finally:
        core.geometry = original
        core.low = original_low
        core.weights = ordinary
    assert len(counts) == 24
    print("comparisons", len(counts), "tests", sum(x[0] for x in counts),
          "double events", sum(x[1] for x in counts), "minimum", min(x[2] for x in counts))
    print("price requests", len(jobs), "sets of refined widths", widths.cache_info().misses)
    print("PASS")


if __name__ == "__main__":
    run()
