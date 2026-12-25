"""Cross-check the price by splitting the actual compressed rank-2 strip."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cut339 import check as base


class Direct(base.Cut):
    def __init__(self, m):
        super().__init__(m)
        for p, left in self.pairs.items():
            right = self.deep.pairs[p]
            assert left.labels[m][0] == 2 and right.labels[m][0] == 3
            assert left.labels[m][1:] == right.labels[m][1:]
            assert all(t == right.labels[n] for n, t in left.labels.items() if n != m)
            assert left.f == right.f
            B = max(t[1] for t in left.labels.values())
            totals = [list(f) for f in left.f]
            a, b = [], []
            for z, row in enumerate(totals):
                # The cut keeps one of two equal strips of binary rank 2.
                # Use shallow prices on this strip and everywhere outside rank 2.
                # Use deep prices only on the remaining strip. Round each sum up.
                tail = [x // 2 if i // (B + 1) == 1 else 0 for i, x in enumerate(row)]
                assert all(
                    2 * tail[i] == x for i, x in enumerate(row) if i // (B + 1) == 1
                )
                a.append([x - y for x, y in zip(row, tail)])
                b.append(tail)
            left.f, right.f = a, b

    def q(self, h):
        if self.m == 28:
            assert self.data[h][0][7] == 0
        z, v, w = base.Verify.q(self, h)
        self.deep.data = self.data
        zz, vv, ww = self.deep.q(h)
        n = len(self.l)
        assert v[n:] == vv[n:] and z == zz and w == ww
        return z, [a + b for a, b in zip(v[:n], vv[:n])] + v[n:], w


base.Cut = Direct
base.run()
