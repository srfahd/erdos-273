"""Physical widths for a marked third of 180 relative to 270 in the region of 42."""

from pathlib import Path
from functools import cache
from fractions import Fraction as Q
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from third180.verify import Position, verifier, core
from full331.audit import entry, avg
from join210.audit import lengths, mean
from collections import Counter


class Fixed(Position):
    half60 = 1

    @cache
    def loss(self, z, level, arm, cap, n):
        assert z in (0, 1) and n in (81 - 3 * z, 80, 81)
        qs = [q for q in range(8) if q % (2 ** (level - 1)) == arm]
        rows = []
        excess = []
        for y in range(9):
            counts = [
                208
                + 240 * (z == 0)
                + 200 * (q % 4 == 1)
                + 200 * (z == 0 and q % 2 == self.half60)
                + 40 * (q % 2 == 1)
                + 200 * (z == 1 and y == 0)
                + self.extra(z, q, y)
                for q in qs
            ]
            rows.append(sorted(max(0, min(a, 800) - cap) for a in counts))
            excess.append(sum(max(0, a - 1000) for a in counts))
        inside, outer = [], []
        for rank in range(1, 5):
            if rank < level:
                inside.append(Q())
                outer.append(Q())
                continue
            width = 2 ** (4 - rank)
            x = sorted(sum(row[width // 2 : width]) for row in rows)
            unit = max(1, width // 2) * (1000 - cap)
            inside.append(Q(x[0], unit))
            outer.append(Q(9 * sum(x[3:]) - (81 - n) * x[-1], (n - 27) * unit))
        extra = Q(9 * sum(excess) - (81 - n) * max(excess), n * len(qs) * (1000 - cap))
        return (tuple(inside), tuple(outer)), extra


@cache
def physical_grids(branch, z, level, arm):
    qs = [q for q in range(8) if q % (2 ** (level - 1)) == arm]
    grids = set()
    for X in range(9 if z else 1):
        for T in range(3):
            if z == branch.region == 1 and (T != X % 3) != bool(branch.third):
                continue
            grid = []
            for y in range(9):
                row = []
                for q in qs:
                    a, b, c = lengths(z, q % 4, y, 1, branch.half60, 1, 1, X)
                    b += Q(q == 0, 7)
                    if z == 1 and q == getattr(branch, "q336", None):
                        b += Q(1, 7)
                    if z == branch.region and q % 2 == branch.half and y % 3 == T:
                        a += Q(1, 5)
                    blocked = 2 - z + (q % 4 == 1) + (z == branch.half60 == q % 2 == 0)
                    if getattr(branch, "fractional", False):
                        # Count forbidden children modulo 25 outside G.
                        children = 5 * blocked + (q % 2) + (z == 0)
                        if z == 0 and q % 2 == 0 and y % 3 == T:
                            children = 15
                        blocked = Q(children, 5)
                    row.append((a, b, c, blocked))
                grid.append(tuple(row))
            grids.add(tuple(sorted(grid)))
    return grids


def audit(branch, z, level, arm, caps, n):
    mixed, excess = branch.loss(z, level, arm, caps[0], n)
    gamma = Q(1000, 1000 - caps[0])

    def discount(a):
        return min(1 - gamma / 5, max(Q(), 1 - gamma * (1 - a)))

    high, pure = Counter(), Counter()
    for raw in physical_grids(branch, z, level, arm):
        grid = [
            [(a, entry((a, b, c), caps, z, f)) for a, b, c, f in row] for row in raw
        ]
        residual = [gamma * mean([max(Q(), a - 1) for a, _ in row]) for row in grid]
        assert excess == avg(sorted(residual * 9)[:n])
        losses = [sorted(discount(a) for a, _ in row) for row in grid]
        for t in range(level, 5):
            w = 2 ** (4 - t)
            bands = [mean(row[w // 2 : w]) for row in losses]
            values = sorted(bands * 9)[:n]
            assert mixed[0][t - 1] == values[0]
            assert mixed[1][t - 1] == avg(values[27:])
        for bits in grid[0][0][1]:
            rows = [sorted((p[bits] for _, p in row), reverse=True) for row in grid]
            for t in range(1 if bits is None else level, 5):
                w = 2 ** (4 - max(t, level))
                left = 0 if bits is None else w // 2
                vals = sorted([mean(row[left:w]) for row in rows] * 9)[81 - n :]
                if bits is None:
                    pure[t, False] = max(pure[t, False], vals[-1])
                    pure[t, True] = max(pure[t, True], avg(vals))
                else:
                    high[t, bits, False] = max(high[t, bits, False], vals[-1])
                    high[t, bits, True] = max(high[t, bits, True], avg(vals[:-27]))
    assert core.weights(
        z,
        level,
        arm,
        f"1{branch.half60}11",
        caps,
        n,
        keep70=True,
        boost=True,
        align112=True,
        physical=branch,
    ) == (high, pure)
