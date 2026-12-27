"""Price the wide and narrow rows separately for the (11,6) residue pair."""

from pathlib import Path
import gzip, json, sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from halves339 import check as prev
from halves339.check import Check, Pair, rows
from probe116 import split


class Split:
    def __init__(self, U, g, p, s):
        from copy import deepcopy

        self.wide = Pair(U, g, p)
        self.labels = self.wide.labels
        a, b, *_ = self.labels[40]
        assert a == 3 and b == 0
        h = deepcopy(g)
        for group, _ in h:
            if 40 in group:
                group[40] = (3, 2, *group[40][2:])
        self.narrow = Pair(U, h, p)
        assert self.narrow.labels[40] == (3, 2, *self.labels[40][2:])
        assert self.wide.f == self.narrow.f
        p1, p2 = split.profile(rows, self.wide, s)
        self.wide.f = (p1, *self.wide.f[1:])
        self.narrow.f = (p2, *self.narrow.f[1:])

    def prices(self, z, delta, target, order):
        a = self.wide.prices(z, delta, target, order)
        if z != 0:
            return a
        b = self.narrow.prices(z, delta, target, order)
        assert b[40] == 0
        return {m: a[m] + b[m] for m in a}


def domain():
    g = rows.enumerate_labels()
    head = {4: 1, 6: 1, 12: 3, 16: 2, 18: 5, 36: 11, 72: 6, 108: 35}
    for m in (36, 72, 108, 96):
        del g[0][0][m]
    ref = rows.Domain(
        [u for u in range(432) if all(u % m != v for m, v in head.items())], 4, 3
    )
    U = rows.Domain([u for u in range(864) if u % 432 in ref and u % 96 != 42], 5, 3)
    X = Check(U, g)
    B = [Check(rows.Domain([u for u in U if u // 2 % 2 == s], 5, 3), g) for s in (0, 1)]
    X.V = Check(ref, g).V
    for s, D in enumerate(B):
        D.V = Check(rows.Domain([u for u in ref if u // 2 % 2 == s], 4, 3), g).V
    assert X.ms == [105, 126, 126, 0, 0, 16]
    assert [q.ms[:3] for q in B] == [[72] * 3, [33, 54, 54]]
    for s, D in enumerate([*B, X]):
        for p in (5, 7, 11):
            prev.pairs[D, p] = Split(D.U, g, p, s) if s else Pair(D.U, g, p)
    return (X, *B)


def run():
    data = domain()
    cert = json.load(gzip.open(here / "cert.json.gz"))
    fixed = {
        30: 1,
        42: 2,
        60: 1,
        66: 2,
        88: 0,
        100: 0,
        150: 1,
        112: 0,
        180: 0,
        196: 0,
        126: 2,
        198: 2,
        210: 2,
        240: 0,
        330: 2,
    }
    bits = {28: 0, 40: 1, 60: 0, 88: 0, 100: 1, 112: 0, 180: 0, 196: 0, 240: 1}
    v = prev.verify(cert, fixed, bits, data=data, forced=(30, 42, 60))
    print(
        "tests",
        sum(k[0] == "p" for k, t in cert),
        "masks",
        sum(k[0] == "W" for k, t in cert),
        "margin floor at 10^15",
        v * 10**15 // 1,
    )
    assert v > 0
    print("PASS")


if __name__ == "__main__":
    run()
