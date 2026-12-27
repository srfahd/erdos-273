"""Three disjointness conditions, under the 339 hypotheses."""

from pathlib import Path
import gzip, json, sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from meet339.check import Verify as Parent, prev, av, rows, domain, signature


class FinalPrice(prev.Pair):
    def __init__(self, U, g, p, m, r):
        super().__init__(U, g, p)
        self.m, self.region = m, r

    def prices(self, z, delta, target, order):
        if z != self.region:
            return super().prices(z, delta, target, order)
        assert order.count(self.m) == 1
        order = [n for n in order if n != self.m] + [self.m]
        v = super().prices(z, delta, target, order)
        v[self.m] = 0
        return v


class Verify(Parent):
    def __init__(self, mode, m, r):
        g = rows.enumerate_labels()
        for n in (36, 72):
            del g[0][0][n]
        super().__init__(mode, g)
        self.m, self.region = m, r
        self.pairs = {p: FinalPrice(domain(*mode), g, p, m, r) for p in (5, 7, 11)}

    def q(self, h):
        z, v, w = super().q(h)
        if z == self.region:
            if self.m == 28:
                assert self.data[h][0][7] == 0
            assert v[self.obs.index(self.m)] == 0
        return z, v, w


def run():
    data = json.load(gzip.open(here / "cert.json.gz"))
    for b in (35, 0, 6):
        if b == 0:
            assert signature(11, 0) == signature(11, 6)
        for n in (42, 30, 60):
            m = 28 if n == 42 else 40
            done = set()
            for r in [0] if b == 35 else [0, 1]:
                v = Verify((11, b), m, r)
                done.add(v.X.tags[r])
                for s in (0, 3):
                    v.nrows = v.vary = 0
                    f = {10: 0, 22: 0, 28: 0, 40: 0, 88: s, n: r}
                    key = f"{n}_{s}_{0 if b == 6 else b}_{r}"
                    margins = v.tree(f, data[key])
                    print(
                        "pair",
                        (11, b),
                        key,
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
            assert done == set(v.X.tags[:3])
    print("PASS")


if __name__ == "__main__":
    run()
