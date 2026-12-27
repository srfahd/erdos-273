"""Find new weighted tests with marker at 40 restricted to the wide rows."""

from pathlib import Path
import gzip, json, sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from enclosed339 import search as h
from probe116 import split

np = h.np
rows = h.rows
h.head.update({36: 11, 72: 6})
h.head[108] = 35
del h.g[0][0][108], h.g[0][0][96]
ref = rows.Domain(
    [u for u in range(432) if all(u % m != v for m, v in h.head.items())], 4, 3
)
h.n = 864
h.U = rows.Domain([u for u in range(864) if u % 432 in ref and u % 96 != 42], 5, 3)
h.C = h.jf.FastCheck(h.U, h.g)
h.C.V = h.jf.FastCheck(ref, h.g).V


class Child:
    def __init__(self):
        self.U = [
            rows.Domain([u for u in h.U if u // 2 % 2 == s], 5, 3) for s in (0, 1)
        ]
        self.D = [h.jf.FastCheck(A, h.g) for A in self.U]
        for s, t in enumerate(self.D):
            t.V = h.jf.FastCheck(
                rows.Domain([u for u in ref if u // 2 % 2 == s], 4, 3), h.g
            ).V
        self.P = [{p: h.jf.FastPair(A, h.g, p) for p in (5, 7, 11)} for A in self.U]


h.Child = Child


class Full(h.Full):
    def __init__(self):
        super().__init__()
        self.chunks = {}
        for p in (5, 7, 11):
            for s, pair in ((1, self.dat.P[1][p]), (2, self.pair[p])):
                self.chunks[s, p] = (
                    np.asarray(split.profile(rows, pair, s), float)
                    * self.units
                    / pair.area
                )

    def add(self, z, s, i, j, k, p, t, o, propose):
        if z != 0 or s == 0:
            return super().add(z, s, i, j, k, p, t, o, propose)
        key = ("p", z, s, i, j, k, p, t, tuple(o))
        if key in self.bank:
            return
        self.bank.add(key)
        r0, b0 = self.lowb(z, s, i, j, k)
        r = r0.copy()
        a1, a2, a3, *vs = self.inp(z, i, j, k, p, t)
        args = np.array([self.ids[m] for m in o], np.int32)
        wide, narrow = self.chunks[s, p]
        h.lib.price(a1, wide.ctypes.data, a3, args.ctypes.data, *vs)
        vals = self.out.copy()
        idx = self.ids[40]
        assert self.dep[p][idx, 1] == 0
        self.dep[p][idx, 1] = 2
        h.lib.price(a1, narrow.ctypes.data, a3, args.ctypes.data, *vs)
        self.dep[p][idx, 1] = 0
        for m, v in zip(self.set, vals + self.out):
            self.Yv(r, z, s, m, v)
        if propose and sum(v * self.x[i] for i, v in r.items()) - b0 >= -1e-6:
            return
        self.con(key, r, lower=b0)


a = Full()
print(h.C.ms)
fixed = {}
bits = {40: 1}
for arg in sys.argv[2:]:
    if arg == "odd":
        continue
    opt, m, v = arg[0], *map(int, arg[1:].split("="))
    if opt == "z":
        fixed[m] = v
    else:
        bits[m] = v
a.fix(fixed)
for m, s in bits.items():
    a.opt.changeColBounds(a.os[fixed.get(m, 0)][m], 1 - s, 1 - s)
a.opt.setOptionValue("presolve", "off")
a.opt.setOptionValue("simplex_dual_edge_weight_strategy", 2)
with gzip.open(h.here / "seeds.json.gz", "rt") as fp:
    seeds = json.load(fp)
caps = sorted(set(tuple(key[3:8]) for key in seeds if key[0] == "p"))
assert len(caps) == 13
a.caps = {q: caps for q in (0, 1, 2, 5)}
a.cheap(False)
for key in seeds:
    if key[0] == "p":
        a.add(*key[1:], False)
    if key[0] == "W":
        a.high(key[1], tuple(key[2]))
for fn in sorted((here.parent / "domain110").glob("region*.json.gz")):
    for key, v in json.load(gzip.open(fn)):
        if key[0] == "p":
            a.add(*key[1:], False)
        if key[0] == "W":
            a.high(key[1], tuple(key[2]))
import itertools

candidates = sorted(
    set(
        caps
        + list(
            itertools.product(
                (200, 248, 400, 449, 600),
                (0, 143, 163, 286, 306),
                (91, 99, 182, 196, 273, 286),
                (5,),
                (0,),
            )
        )
    )
)
for j in range(22):
    if j == 3:
        a.caps = {q: candidates for q in (0, 1, 2, 5)}
    v = a.primal()
    print(fixed, bits, j, v, len(a.keys), flush=True)
    if v > 0.00005:
        with gzip.open(h.out, "wt") as f:
            json.dump(a.dump(), f, default=int)
        break
    before = len(a.keys)
    a.highsep()
    a.cheap(True)
    if before == len(a.keys):
        break
