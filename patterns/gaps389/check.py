"""Replay the comparison with named slots for extra classes modulo 280."""

import sys
from paths389 import paths, changed, here, name

sys.path.insert(0, str(here.parent))
from choice389.check import Replay, Check, Pair, rows, rem, prices, core, update, free
from odd389.check import domain


class Virtual(Replay):
    def __init__(self, a, b, slots):
        U = free(a, b) if b is not None else domain()
        g = rows.enumerate_labels()
        del g[0][0][36]
        if b is not None:
            del g[0][0][72]
        for m in slots:
            del g[1 if m == 40 else 2][0][m]
            g[2][0][m] = g[2][0][280]
        self.X = Check(U, g)
        assert self.X.ms[2] == self.X.ms[4] == 0
        if b is not None and b % 2 == 0:
            assert self.X.tags[0] == self.X.tags[1]
        self.pair = {p: Pair(U, g, p) for p in (5, 7, 11)}
        self.l = sorted(self.pair[5].labels)
        assert len(self.l) == 517
        self.zms = list(rem)
        self.obs = self.l + list(self.X.V) + self.zms
        self.m3 = [m % 3 == 0 if type(m) == int else bool(m[0]) for m in self.obs]
        self.code = "0"
        self.cap = None


def run(mode):
    slots = changed(mode)
    fixed = {10: 0, 28: 3, 40: 3, **dict.fromkeys(slots, 0)}
    prev = None
    records = []
    for a, b, path, assign, cert in paths(mode):
        if (a, b) != prev:
            r = Virtual(a, b, slots)
            prev = a, b
        x, y, v = r.test(cert, {**fixed, **assign})
        print(mode, name(a, b), path or "*", x, y, v, flush=True)
        records.append((x, y, v))
    x, y, v = zip(*records)
    print(
        mode,
        "leaves",
        len(records),
        "tests",
        sum(x),
        "shapes",
        sum(y),
        "minimum",
        min(v),
        flush=True,
    )


if __name__ == "__main__":
    assert update is not None
    core.K, core.E = prices.table(update, core)
    for mode in ("both", "m28", "m40"):
        run(mode)
