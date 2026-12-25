"""Recompute the low prices on the exact active and inactive strips at 60."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cut60 import check as base


def split(U, pair):
    A, B, *_ = map(max, zip(*pair.labels.values()))
    sx, sy = 2 ** (A - 4), 3 ** (B - 2)
    shallow, deep = [], []
    for z, row in enumerate(pair.f):
        s, j = divmod(z, 3)
        width = sorted(
            [sum(x % 2 == s and x % 9 == r for x in U) for r in range(j, 9, 3)],
            reverse=True,
        )
        tail = [0] * len(row)
        for t in range(B + 1):
            lo = 3 ** (B - t - 1) if t < B else 0
            hi = 3 ** (B - t)
            # Binary rank 2 is the interval [2,4) on the sixteen-column grid.
            # Its first column is active. Only the second needs deep prices.
            i = B + 1 + t
            total = 0
            for k, w in enumerate(width):
                height = max(0, min((k + 1) * sy, hi) - max(k * sy, lo))
                total += sx * height * ((w >= 3) + (w >= 4))
                tail[i] += sx * height * (w >= 4)
            assert total == row[i]
            assert ((3 if z == 0 and t == 1 else 2) * tail[i]) == total
        shallow.append([x - y for x, y in zip(row, tail)])
        deep.append(tail)
    return shallow, deep


class Direct(base.Cut):
    def __init__(self):
        super().__init__()
        for p, left in self.pairs.items():
            right = self.deep.pairs[p]
            assert left.labels[60][0] == 2 and right.labels[60][0] == 3
            assert left.labels[60][1:] == right.labels[60][1:]
            assert all(t == right.labels[n] for n, t in left.labels.items() if n != 60)
            assert left.f == right.f
            left.f, right.f = split(self.X.U, left)

    def q(self, h):
        z, v, w = base.Verify.q(self, h)
        self.deep.data = self.data
        zz, vv, ww = self.deep.q(h)
        n = len(self.l)
        assert v[n:] == vv[n:] and z == zz and w == ww
        return z, [a + b for a, b in zip(v[:n], vv[:n])] + v[n:], w


base.Cut = Direct
base.run()
