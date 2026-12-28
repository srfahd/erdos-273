"""Floating-point generation. See README for the four modes."""

import math, sys, json, gzip, itertools
from pathlib import Path
from collections import defaultdict
from functools import lru_cache

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
update = Path(sys.argv[2]).resolve()
from priorities import screen
from choice389 import prices
from priorities.screen import Fast, T, F, S, rem, hi, np, lib, rows, jf

g = rows.enumerate_labels()
for m in (36, 72):
    del g[0][0][m]


def relabel(x):
    y = (x + 1) % 144
    if y % 2 and y % 3 != 2:
        t = 1 - 2 * (y % 3)
        y = (y + 64 * t) % 144
    return y


screen.K, screen.E = prices.table(update, screen)
trial = {28: 0, 40: 0, 30: 0, 42: 1, 22: 0, 60: 0, 66: 1, 70: 0, 88: 0}
head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: 10, 72: 34}
out = Path(sys.argv[2]).resolve()
mode = sys.argv[3]
assert mode in ("full", "probe", "no28", "no28probe")
if mode.startswith("no28"):
    head.update({36: 6, 72: 10})
    del trial[28]
    trial.update({100: 0, 60: int(mode == "no28")})
old = rows.Domain(
    sorted(relabel(x) for x in range(144) if all(x % m != r for m, r in head.items())),
    4,
    2,
)
reserved, stencil = {
    "full": ((96, 108, 192, 256, 768), {3: [47] * 5, 5: [34] * 3 + [18] * 3}),
    "probe": ((96, 108), {3: [48] * 5, 5: [40] * 3 + [24] * 3}),
    "no28": ((96,), {3: [48] * 3, 5: [40] * 6 + [24] * 3}),
}["no28" if mode.startswith("no28") else mode]
for m in reserved:
    del g[0][0][m]
U0 = jf.FastCheck(old, g)


def grid():
    for z, ns in {0: [128] * 9, 1: [128] * 9, **stencil}.items():
        for l, w in enumerate(ns):
            for x in range(w):
                yield (
                    2 * x
                    + z // 3
                    + 256 * ((3 * l + z % 3 - 2 * x - z // 3) * pow(256, -1, 27) % 27)
                )


U = rows.Domain(sorted(grid()), 8, 3)
C = jf.FastCheck(U, g)
C.V = U0.V
n = C.mod
ze = (0, 1)
zia = [i for i, t in enumerate(T) if t[0] > 1]
parent = lambda i: i % 24
base = lambda i: i - 8 * T[i][1]


class Child:
    def __init__(self):
        self.U = [rows.Domain([u for u in U if u // 2 % 2 == s], 8, 3) for s in (0, 1)]
        self.D = [jf.FastCheck(A, g) for A in self.U]
        for i, D in enumerate(self.D):
            D.V = jf.FastCheck(
                rows.Domain([x for x in old if x // 2 % 2 == i], 4, 2), g
            ).V
        self.P = [{p: jf.FastPair(A, g, p) for p in (5, 7, 11)} for A in self.U]


class Full(Fast):
    def __init__(self):
        super().__init__(C.U, g, False)
        self.opt.setOptionValue("primal_feasibility_tolerance", 1e-7)
        self.opt.setOptionValue("dual_feasibility_tolerance", 1e-7)
        self.fix({10: 0})
        for m, d in self.lv.items():
            if 2 in d:
                self.opt.changeColBounds(d[2], 0.0, 0.0)
        self.dat = Child()
        self.wh = {
            (z, s, p): np.asarray(pair[p].f[z], float) * self.units / pair[p].area
            for z in ze
            for s, pair in enumerate(self.dat.P)
            for p in (5, 7, 11)
        }
        print("sizes", [D.ms for D in self.dat.D])
        a = len(self.vars)
        self.own = {
            m: {z: self.var(("own", m, z)) for z in self.lv[m] if z < 3}
            for m in self.labels
            if type(m) != int or m % 4 == 0
        }
        self.di = {
            z: {i: self.var(("delta", z if T[i][1] else 0, i)) for i in zia} for z in ze
        }
        naux = len(self.vars) - a
        self.opt.addVars(naux, np.zeros(naux), np.full(naux, hi.kHighsInf))
        self.os = {z: {m: y.get(z, y[0]) for m, y in self.own.items()} for z in ze}
        for m, dct in self.own.items():
            for l, idx in dct.items():
                self.con(("own", m, l), {idx: 1.0, self.lv[m][l]: -1.0}, upper=0.0)
        for z in ze:
            for j in zia:
                if z and not T[j][1]:
                    continue
                for i in [None] + [
                    i
                    for i in zia
                    if all(t >= u for t, u in zip(T[j], T[i]))
                    and sum(T[j]) - sum(T[i]) == 1
                ]:
                    r = defaultdict(float)
                    r[self.di[z][j]] = 1.0
                    if i is not None:
                        r[self.di[z][i]] = -self.mu[j] / self.mu[i]
                        self.con(("d0", z, i, j), r, lower=0.0)
                        self.Xv(r, z, i, self.mu[j] / self.mu[i])
                        self.Xv(r, z, parent(i), -self.mu[j] / self.mu[parent(i)])
                    self.Xv(r, z, j, -1.0)
                    self.Xv(r, z, parent(j), self.mu[j] / self.mu[parent(j)])
                    self.con(("d1", z, i, j), r, upper=0.0)

    def Xv(self, r, z, j, k):
        if j in self.ps:
            r[self.ys[z][j]] += k
        r[self.cs[z // 3][base(j)]] += self.r0[j] * k

    def prop(self, z, s, m):
        tot = self.x[self.index[z][m]]
        if s == 2 or m % 4:
            return tot
        u = self.x[self.os[z][m]]
        return u if s == 0 else tot - u

    def order(self, z, s, propose):
        if propose:
            return sorted(
                self.set, key=lambda m: (round(-self.prop(z, s, m), 7), m % 4 == 0, m)
            )
        return self.set

    @lru_cache(None)
    def lowb(self, z, s, i, j, k):
        B = C if s == 2 else self.dat.D[s]
        w = rows.tailweights(B.f[z], i, j, k)
        r = defaultdict(float)
        r[0] = 1.0
        for l in self.ps:
            if s == 2:
                self.Xv(r, z, l, float(w[l]))
            elif l in zia:
                r[self.di[z][l]] += (1 - 2 * s) * float(w[l])
                if s:
                    self.Xv(r, z, l, float(w[l]))
                else:
                    self.Xv(
                        r, z, parent(l), float(w[l]) * self.mu[l] / self.mu[parent(l)]
                    )
        for l, y in rem.items():
            v = 1000 * float(
                y
                * math.prod(
                    F(1000, 1000 - h)
                    for q, h in zip((5, 7, 11), (i, j, k))
                    if l[1] % q == 0
                )
            )
            self.Yv(r, z, s, l, v)
        for m, v in B.V.items():
            self.Yv(r, z, s, m, 1000 * v[z] / S)
        return r, 1000 * B.ms[z] / n

    def Yv(self, r, z, s, m, v):
        if s == 2 or type(m) == int and m % 4:
            r[self.index[z][m]] += v
        else:
            if s:
                r[self.index[z][m]] += v
            r[self.os[z][m]] += (1 - 2 * s) * v

    def add(self, z, s, i, j, k, p, t, o, propose):
        pars = (z, s, i, j, k, p, t)
        key = ("p",) + pars + (tuple(o),)
        if key in self.bank:
            return
        self.bank.add(key)
        r0, b0 = self.lowb(z, s, i, j, k)
        r = r0.copy()
        pair = (self.pair if s == 2 else self.dat.P[s])[p]
        a1, a2, a3, *vs = self.inp(z, i, j, k, p, t)
        if s != 2:
            a2 = self.wh[z, s, p].ctypes.data
        args = np.array([self.ids[m] for m in o], np.int32)
        lib.price(a1, a2, a3, args.ctypes.data, *vs)
        V = dict(zip(self.set, self.out))
        for m, v in V.items():
            self.Yv(r, z, s, m, v)
        if propose and sum(v * self.x[i] for i, v in r.items()) - b0 >= -1e-6:
            return
        self.con(key, r, lower=b0)

    def cheap(self, propose):
        for z, vals in self.caps.items():
            for s in (0, 1, 2) if z < 3 else (2,):
                o = self.order(z, s, propose)
                for cap in vals:
                    self.add(z, s, *cap, o, propose)


caps = [
    (0, 0, 0),
    (248, 306, 286),
    (400, 163, 286),
    (200, 143, 182),
    (449, 306, 273),
    (600, 143, 91),
    (0, 143, 91),
    (200, 306, 286),
    (248, 163, 286),
    (400, 306, 182),
    (200, 163, 182),
    (248, 143, 91),
    (248, 306, 182),
    (400, 143, 196),
    (449, 163, 182),
    (400, 143, 182),
    (400, 286, 182),
    (248, 286, 182),
    (200, 143, 91),
    (0, 143, 182),
    (400, 286, 273),
    (600, 286, 182),
    (248, 286, 273),
    (400, 143, 273),
    (400, 143, 91),
    (600, 143, 182),
    (200, 286, 182),
    (200, 286, 273),
    (0, 0, 91),
    (0, 143, 0),
]


def dump(a):
    out = []
    for key, val in zip(a.keys, a.dual):
        if key[0] in ["p", "H", "d0", "d1"] and abs(val) > 1e-13:
            if key[0] == "H":
                val *= min(a.mu[i] for i, _ in a.X.forms[key[2]])
            amt = round(val * 1e14)
            if amt * (1 if key[0] in ("p", "H", "d0") else -1) > 0:
                out.append((key, amt))
    return out


def probe(side, refine=None):
    print("half of 40", side, "fixed assignments", trial)
    lp = Full()
    lp.fix(trial)
    if mode.startswith("no28"):
        lp.opt.changeRowBounds(lp.keys.index(("L", 28)), 0.0, 0.0)
    else:
        lp.opt.changeColBounds(lp.os[0][28], 1.0, 1.0)
    lp.opt.changeColBounds(lp.os[0][40], 1.0 - side, 1.0 - side)
    lp.opt.setOptionValue("simplex_dual_edge_weight_strategy", 2)
    extra = list(
        itertools.product(
            [200, 248, 400, 449], [143, 163, 286, 306], [182, 196, 273, 286]
        )
    )
    if mode.startswith("no28"):
        extra = []
    if refine:
        extra = [
            (248, 163, 273),
            (200, 163, 273),
            (200, 143, 286),
            (248, 286, 286),
            (200, 306, 273),

            (248, 163, 196),
            (200, 163, 196),
            (200, 143, 196),
        ]
    lp.caps = {
        z: [(*c, 5, 0) for c in dict.fromkeys(caps + extra)] for z in (0, 1, 3, 5)
    }
    if refine:
        for m, ch in zip((60, 88, 100, 112), refine):
            if ch == "3":
                lp.fix({m: 3})
                continue
            if m == 112:
                lp.fix({112: 0})
            lp.opt.changeColBounds(lp.os[0][m], 1.0 - int(ch), 1.0 - int(ch))
    lp.cheap(False)
    data = {}

    def walk(path):
        for it in range(57 if refine else 32):
            before = len(lp.keys)
            v = lp.primal()
            if v > 5.0e-5:
                break
            if not refine:
                if mode == "full":
                    if (it >= 12 and v < -0.05) or (it >= 21 and v < -0.02):
                        break
                elif it >= 9 and v < -0.02:
                    break
            lp.cheap(True)
            if len(lp.keys) == before:
                break
        print("branch", side, path, it, v, flush=True)
        if v > 5.0e-5:
            data[path] = dump(lp)
            return
        if (
            refine
            or len(path) == 2
            or (mode.startswith("no28") and len(path) == 1 and v < -0.3)
        ):
            data[path] = []
            return
        m = (60, 88)[len(path)]
        idx = lp.os[trial[m]][m]
        for j in (0, 1):
            lp.opt.changeColBounds(idx, 1.0 - j, 1.0 - j)
            walk(path + str(j))
        lp.opt.changeColBounds(idx, 0.0, 1.0)

    walk("")
    return data


if mode.startswith("no28"):
    forest = {"0": probe(0)}
else:
    forest = {str(side): probe(side) for side in (0, 1)}
    if mode == "full" and "10" in forest["1"]:
        del forest["1"]["10"]
        for code in ("100", "1010", "1011", "1013", "103"):
            forest["1"][code] = probe(1, code)[""]
if mode in ("full", "no28"):
    assert all(all(branch.values()) for branch in forest.values())
with gzip.open(out, "wt") as f:
    json.dump(forest, f, separators=(",", ":"), default=int)
