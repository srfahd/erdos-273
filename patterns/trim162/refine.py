"""Sharpen a whole-region profile by separating increments of the last ranks."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import product


def refine(rows, D, z):
    I, J, M = rows.geom(D.U)
    data = rows.profiles(D.U, I, J)[z]
    cells = defaultdict(list)
    for a, (x, y) in enumerate(rows.ranges(2, I, 1), start=1):
        for b, (u, v) in enumerate(rows.ranges(3, J)):
            cells[min(a, 4), min(b, 2)].append(
                (a, b, data[(a - 1) * (J + 1) + b], (y - x) * (v - u))
            )
    new = defaultdict(Q)
    for (a, b), block in cells.items():
        total = sum(v for _, _, u, v in block)
        assert Q(total * 144, M) == rows.size(a, b)
        assert (
            max(Q(u, v) for _, _, u, v in block) * rows.size(a, b)
            == D.f[z][(a - 1) * 3 + b]
        )
        for x, y in product(range(1 + (a == 4)), range(1 + (b == 2))):
            used = defaultdict(int)
            area = defaultdict(int)
            for i, j, u, v in block:
                key = i * x, j * y
                used[key] += u
                area[key] += v
            coef = Q(total * 144, M) * max(Q(used[k], w) for k, w in area.items())
            for i, j in product(range(x + 1), range(y + 1)):
                new[min(a, 3) + i, min(b, 1) + j] += coef * (-1) ** (x + y - i - j)
    return [new[a, b] for a in range(1, 5) for b in range(3)]
