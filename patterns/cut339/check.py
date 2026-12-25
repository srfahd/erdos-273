"""Intersections of 28 or 60 with 16 in the (11,2) signature."""

from pathlib import Path
import gzip, json, sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from meet339.check import av, Verify, rows, free, signature
from itertools import product


class Cut(Verify):
    def __init__(self, m):
        self.m = m
        g = rows.enumerate_labels()
        for n in (36, 72):
            del g[0][0][n]
        super().__init__((11, 2), g)
        t = g[2 if m == 28 else 1][0]
        assert t[m][0] == 2
        t[m] = (3, *t[m][1:])
        self.deep = Verify((11, 2), g)
        assert self.l == self.deep.l and self.obs == self.deep.obs

    def q(self, h):
        if self.m == 28:
            assert self.data[h][0][7] == 0
        z, v, w = super().q(h)
        self.deep.data = self.data
        zz, vv, ww = self.deep.q(h)
        assert z == zz and w == ww
        return z, [(a + b + 1) // 2 for a, b in zip(v, vv)], w


def run():
    target = signature(11, 2)
    pairs = []
    for a, b in product(range(36), range(72)):
        if signature(a, b) != target:
            continue
        pairs.append((a, b))
        U = [x for x in free if x % 36 != a and x % 72 != b and x % 2 == 0]
        widths = [sum(x % 9 == r for x in U) for r in range(9)]
        assert sorted(widths) == [6] + [7] * 8
    assert len(pairs) == 18
    print("Pairs", len(pairs))
    certs = json.load(gzip.open(here / "cert.json.gz"))
    for m in (28, 60):
        v = Cut(m)
        for z in (0, 3):
            v.nrows = v.vary = 0
            f = {10: 0, 22: 0, 28: 0, 40: 0, 88: z}
            margins = v.tree(f, certs[str(m)][str(z)])
            print(
                m,
                "88 parity",
                z // 3,
                "leaves",
                len(margins),
                "rows",
                v.nrows,
                "adaptive",
                v.vary,
                "margin floor at 10^15",
                min(margins) * 10**15 // 1,
                flush=True,
            )
        av.Verify.compute.cache_clear()
    print("PASS")


if __name__ == "__main__":
    run()
