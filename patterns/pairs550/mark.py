"""Direct physical comparison with the quarter gains in 1110Y."""

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "fine70"))
from replay import core
from oct240.confirm import Physical, entry, mean, avg, lengths


@dataclass(frozen=True)
class Mark(Physical):
    mark: int = 1
    region240: int = -1

    def admitted(self, m, r, z):
        if m == 240:
            if self.region240 < 0:
                return True
            if self.region240 == 3:
                return z >= 3
        return super().admitted(m, r, z)

    @cache
    def loss(self, z, level, arm, cap, n):
        qs = [q for q in range(8) if q % (2 ** (level - 1)) == arm]
        rows = []
        excess = []
        for y in range(9):
            counts = [
                208
                + 240 * (z == 0)
                + 200 * (q % 4 == 1)
                + 200 * (z == 0 and q % 2 == 1)
                + 40 * (q % 2 == 1)
                + 200 * (z == y == 0)
                + self.extra(z, q, y)
                for q in qs
            ]
            rows.append(sorted(max(0, min(a, 800) - cap) for a in counts))
            excess.append(
                sum(
                    max(
                        0,
                        a - 1000,
                        (200 if self.mark == 1 else 80)
                        * int(z == y == 0 and q % 4 == self.mark),
                    )
                    for a, q in zip(counts, qs)
                )
            )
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


def audit(branch, z, level, arm, caps, n):
    assert n in (80, 81)
    mixed, excess = branch.loss(z, level, arm, caps[0], n)
    qs = [q for q in range(8) if q % (2 ** (level - 1)) == arm]
    grid = []
    for y in range(9):
        row = []
        for q in qs:
            a, b, c = lengths(z, q % 4, y, 1, 1, 1, 0, 0)
            b += Q(q == 0, 7)
            if z == branch.region240 and q == branch.octant:
                a += Q(1, 5)
            if z == branch.region and q % 2 == branch.half and y % 3 == branch.third:
                a += Q(1, 5)
            forbidden = 2 - z + (q % 4 == 1)
            row.append((a, entry((a, b, c), caps, z, forbidden)))
        grid.append(row)

    gamma = Q(1000, 1000 - caps[0])

    def saved(a, q, y):
        nominal = max(Q(), a - 1)
        if z != 0 or y != 0 or q % 4 != branch.mark:
            return nominal
        assert a >= Q(1000 if branch.mark == 1 else 880, 1000)
        return max(nominal, Q(1, 5) if branch.mark == 1 else Q(2, 25))

    residual = sorted(
        gamma * mean([saved(a, q, y) for q, (a, _) in zip(qs, row)])
        for y, row in enumerate(grid)
    )
    assert excess == avg(sorted(residual * 9)[:n])

    def discount(a):
        return min(1 - gamma / 5, max(Q(), 1 - gamma * (1 - a)))

    losses = [sorted(discount(a) for a, _ in row) for row in grid]
    for t in range(level, 5):
        width = 2 ** (4 - t)
        bands = [mean(row[width // 2 : width]) for row in losses]
        retained = sorted(bands * 9)[:n]
        assert mixed[0][t - 1] == retained[0]
        assert mixed[1][t - 1] == avg(retained[27:])
        assert 0 <= retained[0] <= avg(retained[27:]) <= 1 - gamma / 5

    high, pure = Counter(), Counter()
    for bits in grid[0][0][1]:
        rows = [sorted((p[bits] for _, p in row), reverse=True) for row in grid]
        for t in range(1 if bits is None else level, 5):
            width = 2 ** (4 - max(t, level))
            left = 0 if bits is None else width // 2
            values = sorted([mean(row[left:width]) for row in rows] * 9)[81 - n :]
            if bits is None:
                pure[t, False] = values[-1]
                pure[t, True] = avg(values)
            else:
                high[t, bits, False] = values[-1]
                high[t, bits, True] = avg(values[:-27])
    assert core.weights(
        z,
        level,
        arm,
        "1110",
        caps,
        n,
        keep70=True,
        boost=True,
        align112=True,
        physical=branch,
    ) == (high, pure)
