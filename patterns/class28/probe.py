"""Floating-point half diagnostics for (10,34). Run probe.py NOTE25 UPDATE."""

import math, sys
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
points = [x for x in range(144) if all(x % m != r for m, r in head.items())]
U = rows.Domain(sorted(map(relabel, points)), 4, 2)
C = jf.FastCheck(U, g)
n = C.mod
ze = (0, 1)
zia = [i for i, t in enumerate(T) if t[0] > 1]
parent = lambda i: i % 24
base = lambda i: i - 8 * T[i][1]


class Child:
    def __init__(self):
        self.U = [rows.Domain([u for u in U if u // 2 % 2 == s], 4, 2) for s in (0, 1)]
        self.D = [jf.FastCheck(A, g) for A in self.U]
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


def probe(side):
    print("half of 40", side, "fixed assignments", trial)
    lp = Full()
    lp.fix(trial)
    lp.opt.changeColBounds(lp.os[0][28], 1.0, 1.0)
    lp.opt.changeColBounds(lp.os[0][40], 1.0 - side, 1.0 - side)
    lp.opt.setOptionValue("simplex_dual_edge_weight_strategy", 2)
    lp.caps = {z: [(*c, 5, 0) for c in caps] for z in (0, 1, 3, 5)}
    lp.cheap(False)
    for it in range(41):
        before = len(lp.keys)
        v = lp.primal()
        if it in (0, 5, 10, 20, 30, 40) or v > 0.00005:
            print("iteration", it, "rows", before, "objective", v / 1000, flush=True)
        if v > 0.00005 or it == 40:
            break
        lp.cheap(True)
        if len(lp.keys) == before:
            print("no new row", it, "objective", v / 1000, flush=True)
            break
    for m in (60, 88, 96, 100, 108, 112, 162, 192, 256, 486, 768):
        print(
            m,
            "assignments",
            [round(float(lp.x[col]), 6) for col in lp.lv[m].values()],
            "half 0",
            [round(float(lp.x[col]), 6) for col in lp.own.get(m, {}).values()],
        )


if __name__ == "__main__":
    for side in (0, 1):
        probe(side)
