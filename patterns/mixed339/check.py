"""Weighted exclusion in the mixed (2,11) signature."""

from functools import lru_cache
import sys, json, math
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from adaptive339 import check as av
from adaptive339.check import prev
from rows import F, SCALE as S, CELLS as T
import rows

HEAD = {4: 1, 6: 1, 12: 3, 16: 2, 18: 5, 36: 2, 72: 11}


class Verify(av.Verify):
    def __init__(self):
        g = rows.enumerate_labels()
        for m in (36, 72):
            del g[0][0][m]
        domain = [x for x in range(144) if all(x % m != b for m, b in HEAD.items())]

        def sig(a, b):
            head = {**HEAD, 36: a, 72: b}
            U = [x for x in range(144) if all(x % m != c for m, c in head.items())]
            tags = list(
                zip(rows.profiles(U, 4, 2), *(rows.third(U, m) for m in g[0][0]))
            )
            return tuple(tuple(sorted(tags[i : i + 3])) for i in (0, 3))

        key = sig(2, 11)
        pairs = [(a, b) for a in range(36) for b in range(72) if sig(a, b) == key]
        assert len(pairs) == 36
        print("Pairs", len(pairs))
        self.X = prev.Check(domain, g)
        assert self.X.ms == [21, 21, 18, 0, 0, 6]
        assert self.X.tags[0] == self.X.tags[1]
        self.pairs = {p: prev.Pair(domain, g, p) for p in (5, 7, 11)}
        self.l = sorted(self.pairs[5].labels)
        self.zms = list(prev.rem)
        self.obs = self.l + list(self.X.V) + self.zms
        self.m3 = [m % 3 == 0 if type(m) == int else bool(m[0]) for m in self.obs]
        # As in the negative branch of case375, the inherited high verifier uses
        # ordinary pure prices.
        self.code = "0"
        self.cap = None

    def q(self, h):
        z, v, w = super().q(h)
        if z == 5:
            v = v.copy()
            for m in (30, 42, 60):
                v[self.obs.index(m)] = 0
        return z, v, w

    def saving(self, f):
        return F(0)

    def tree(self, f, entry):

        if len(entry) == 3:
            return [self.replay(f, entry)]
        m, children = entry
        opts = [0, 1, 2] if m in (30, 42, 60) else [0, 1, 2, 5]
        if all(a % 3 or z > 1 for a, z in f.items()):
            opts.remove(1)
        assert m not in f and m in self.X.labels and not m % 3
        assert sorted(map(int, children)) == opts
        return [v for j in opts for v in self.tree({**f, m: j}, children[str(j)])]


if __name__ == "__main__":
    import gzip

    test = Verify()
    with gzip.open(here / "cert.json.gz", "rt") as fp:
        trees = json.load(fp)
    assert len(trees) == 2
    for z, tree in zip((0, 3), trees):
        test.nrows = test.vary = 0
        f = {10: 0, 22: 0, 28: 0, 40: 0, 88: z}
        values = test.tree(f, tree)
        print(
            "88 parity",
            z // 3,
            "leaves",
            len(values),
            "rows",
            test.nrows,
            "adaptive",
            test.vary,
            "margin floor at 10^15",
            int(min(values) * 10**15),
            flush=True,
        )
    print("PASS")
