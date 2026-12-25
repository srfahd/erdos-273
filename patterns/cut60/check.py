"""Intersections of 60 with 16 in the (0,11) signature."""

from pathlib import Path
import gzip, json, sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from cut339.check import av, Verify, rows, free, signature
from itertools import product


class Cut(Verify):
    def __init__(self):
        g = rows.enumerate_labels()
        for n in (36, 72):
            del g[0][0][n]
        super().__init__((0, 11), g)
        t = g[1][0]
        assert t[60] == (2, 1, 1, 0, 0)
        t[60] = (3, 1, 1, 0, 0)
        self.deep = Verify((0, 11), g)
        assert self.l == self.deep.l and self.obs == self.deep.obs

    def q(self, h):
        z, v, w = super().q(h)
        self.deep.data = self.data
        zz, vv, ww = self.deep.q(h)
        assert z == zz and w == ww
        k = 2 if z == 0 else 1
        return z, [(k * a + b + k) // (k + 1) for a, b in zip(v, vv)], w


def run():
    target = signature(0, 11)
    pairs = []
    for a, b in product(range(36), range(72)):
        if signature(a, b) != target:
            continue
        pairs.append((a, b))
        assert a % 4 == 0 and b % 2 == 1
        U = [x for x in free if x % 36 != a and x % 72 != b and x % 2 == 0]
        widths = [sum(x % 9 == r for x in U) for r in range(9)]
        assert widths[a % 9] == 3 and sorted(widths) == [3] + [7] * 8
        for r in range(9):
            assert sum(x % 9 == r and x % 4 == 2 for x in U) == 3
    assert len(pairs) == 36
    print("Pairs", len(pairs))
    certs = json.load(gzip.open(here / "cert.json.gz"))
    v = Cut()
    for z in (0, 3):
        v.nrows = v.vary = 0
        f = {10: 0, 22: 0, 28: 0, 40: 0, 88: z}
        margins = v.tree(f, certs[str(z)])
        print(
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
    print("PASS")


if __name__ == "__main__":
    run()
