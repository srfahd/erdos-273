"""Parity exclusions at 66 and 96 in configuration 339."""

import sys, json
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from adaptive339 import check as av
from adaptive339.check import prev
from rows import F
import rows


L = ((11, 2),)
g = rows.enumerate_labels()
for m in (36, 72):
    del g[0][0][m]


def domain(a, b):
    head = {**av.HEAD, 36: a, 72: b}
    return [x for x in range(144) if all(x % m != r for m, r in head.items())]


def sig(a, b):
    U = domain(a, b)
    tags = list(zip(rows.profiles(U, 4, 2), *(rows.third(U, m) for m in g[0][0])))
    return tuple(tuple(sorted(tags[i : i + 3])) for i in (0, 3))


def census():
    keys = {sig(*pair): pair for pair in L}
    assert len(keys) == len(L)
    totals = {k: 0 for k in L}
    for a in range(36):
        for b in range(72):
            key = sig(a, b)
            if key in keys:
                totals[keys[key]] += 1
    print("Pairs", totals)
    return totals


class Verify(av.Verify):
    def __init__(self, a, b):
        U = domain(a, b)
        self.X = prev.Check(U, g)
        for z in range(3):
            for m in (96, 192, 768, 256, 162, 486):
                price = (
                    F(1, 3 * m)
                    if m == 256
                    else F(7, 8 * m)
                    if m in (162, 486)
                    else F(1, m)
                )
                assert self.X.V[m][z] == prev.upper(price)
        self.pairs = {p: prev.Pair(U, g, p) for p in (5, 7, 11)}
        self.l = sorted(self.pairs[5].labels)
        self.zms = list(prev.rem)
        self.obs = self.l + list(self.X.V) + self.zms
        self.m3 = [m % 3 == 0 if type(m) == int else bool(m[0]) for m in self.obs]
        # As in the negative branch of case375, the inherited high verifier uses
        # ordinary pure prices before the adaptive correction.
        self.code = "0"
        self.cap = None

    def q(self, h):
        z, v, w = super().q(h)
        if z == 5:
            v = v.copy()
            for m in (30, 42, 60):
                v[self.obs.index(m)] = 0
        return z, v, w


if __name__ == "__main__":
    import gzip

    assert census() == {(11, 2): 18}
    with gzip.open(here / "cert.json.gz", "rt") as fp:
        data = json.load(fp)
    certs = {(a, b, p, m): entry for a, b, p, m, entry in data}
    assert len(certs) == len(data)
    for a, b in L:
        h = Verify(a, b)
        assert h.X.ms == [21, 21, 20, 0, 0, 4]
        print((a, b), h.X.ms)
        for m in (66, 96):
            h.nrows = h.vary = 0
            values = []
            for p in (0, 3):
                f = {10: 0, 22: 0, 28: 0, 40: 0, 88: p, m: 5}
                v = h.replay(f, certs.pop((a, b, p, m)))
                values.append(int(v * 10**15))
            print(
                m,
                "rows",
                h.nrows,
                "adaptive",
                h.vary,
                "margin floors at 10^15",
                values,
                flush=True,
            )
    assert not certs
    print("PASS")
