"""Optional floating-point branch search for the (11, 2) signature.
Run search.py NOTE25 /tmp/branch.json.gz HALF 30=0 42=1 [60=0 66=2].
Any uncovered leaf in a generated tree has the value "open".
"""

import json, gzip, math, time, sys
from pathlib import Path
from collections import defaultdict
from functools import lru_cache

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
out = Path(sys.argv[2]).resolve()
from priorities import barrier as b
from priorities.screen import Fast, T, F, S, rem, hi, np, lib, rows, jf

g = rows.enumerate_labels()
for m in (36, 72, 108):
    del g[0][0][m]
head = {4: 1, 6: 1, 12: 3, 16: 2, 18: 5, 36: 11, 72: 2, 108: 35}
U = rows.Domain(
    [u for u in range(432) if all(u % m != v for m, v in head.items())], 4, 3
)
C = jf.FastCheck(U, g)
n = C.mod
ze = (0, 1, 2)
zia = [i for i, t in enumerate(T) if t[0] > 1]
parent = lambda i: i % 24
base = lambda i: i - 8 * T[i][1]


class Child:
    def __init__(self):
        self.U = [rows.Domain([u for u in U if u // 2 % 2 == s], 4, 3) for s in (0, 1)]
        self.D = [jf.FastCheck(A, g) for A in self.U]
        self.P = [{p: jf.FastPair(A, g, p) for p in (5, 7, 11)} for A in self.U]


class Full(Fast):
    def __init__(self):
        super().__init__(C.U, g, False)
        self.opt.setOptionValue("primal_feasibility_tolerance", 1e-7)
        self.opt.setOptionValue("dual_feasibility_tolerance", 1e-7)
        self.fix({10: 0, 22: 0, 28: 0, 40: 0})
        for m in self.labels:
            if len(self.lv[m]) > 2:
                self.opt.changeColBounds(self.lv[m][3], 0.0, 0.0)
        for m in [30, 42, 60]:
            self.opt.changeColBounds(self.lv[m][5], 0.0, 0.0)
        self.dat = Child()
        self.wh = {
            (z, s, p): np.asarray(pair[p].f[z], float) * self.units / pair[p].area
            for z in ze
            for s, pair in enumerate(self.dat.P)
            for p in (5, 7, 11)
        }
        print("sizes", [D.ms for D in self.dat.D])
        self.tim = time.time()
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
        return sorted(self.set, key=lambda m: (not b.active(z, m), m % 4 == 0, m))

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

    def dump(self):
        out = []
        for key, val in zip(self.keys, self.dual):
            if key[0] in ["p", "W", "H", "d0", "d1"] and abs(val) > 1e-13:
                if key[0] == "H":
                    v0 = min(self.mu[i] for i, _ in self.X.forms[key[2]])
                    val *= v0
                amt = round(val * 1e14)
                if amt * (1 if key[0] in ("p", "H", "d0") else -1) > 0:
                    out.append((key, amt))
        return out

    def setup(self, side, fixed, *, even96=True):
        self.fix(fixed)
        self.opt.changeColBounds(self.lv[66][5], 0.0, 0.0)
        if even96:
            self.opt.changeColBounds(self.lv[96][5], 0.0, 0.0)
        for z in ze:
            self.con(
                ("force60", z), {self.os[z][60]: 1.0, self.lv[60][z]: -1.0}, lower=0.0
            )
        self.opt.changeColBounds(self.os[0][28], 1.0, 1.0)
        self.opt.changeColBounds(self.os[0][40], 1 - side, 1 - side)

        self.opt.setOptionValue("presolve", "off")
        self.opt.setOptionValue("simplex_dual_edge_weight_strategy", 2)
        self.caps = {
            z: sorted(
                set(
                    [
                        (0, 0, 0, 5, 0),
                        (248, 163, 286, 5, 1),
                        (200, 143, 182, 5, 0),
                        (200, 306, 286, 5, 0),
                        (400, 306, 182, 5, 0),
                        (400, 163, 286, 5, 0),
                        (456, 187, 276, 5, 0),
                        (248, 310, 381, 5, 0),
                        (248, 187, 274, 5, 0),
                        (248, 306, 196, 5, 1),
                        (248, 310, 300, 5, 0),
                        (449, 306, 273, 5, 0),
                        (0, 0, 99, 5, 1),
                    ]
                )
            )
            for z in (0, 1, 2, 5)
        }
        self.cheap(False)

        with gzip.open(here / "seed.json.gz", "rt") as fp:
            for key in json.load(fp):
                if key[0] == "p":
                    _, z, s, i, j, k, p, t, o = key
                    self.add(z, s, i, j, k, p, t, o, False)
                if key[0] == "W":
                    self.high(key[1], tuple(key[2]))

    def refine(self, path, steps):
        for j in range(steps + 1):
            before = len(self.keys)
            v = self.primal()
            if v > 0.00005 or j == steps:
                break
            self.highsep()
            self.cheap(True)
            if before == len(self.keys):
                break
        print(path, j, len(self.keys), v, round(time.time() - self.tim, 3), flush=True)
        return v

    def search(self, side, fixed):
        self.setup(side, fixed)

        def branch(path):
            branch_order = (30, 42, 60, 66, 96)
            steps = 22 if 66 in path else 12
            v = self.refine(path, steps)
            if v > 0.00005:
                return self.dump()
            if all(m in path for m in branch_order):
                return "open"
            m = next(m for m in branch_order if m not in path)
            kids = {}
            for z in [0, 2] if all(z > 1 for z in path.values()) else [0, 1, 2]:
                self.fix({m: z})
                kids[z] = branch({**path, m: z})
                self.opt.changeColBounds(self.lv[m][z], 0.0, 1.0)
            return [m, kids]

        return branch(fixed)


if __name__ == "__main__":
    side = int(sys.argv[2])
    assert side in (0, 1)
    path = {int(m): int(z) for m, z in (arg.split("=") for arg in sys.argv[3:])}
    assert all(m in (30, 42, 60, 66, 96) and z in (0, 1, 2) for m, z in path.items())
    result = Full().search(side, path)
    with gzip.open(out, "wt") as f:
        json.dump(result, f, default=int)
