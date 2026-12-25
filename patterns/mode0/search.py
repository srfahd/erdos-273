"""Optional search for one of the 16 low-digit masks. Use NOTE25 OUTDIR MASK --fast."""

import os, sys
from pathlib import Path

ref = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ref / "priorities"))
target = Path(sys.argv[2]).resolve()
target.mkdir(exist_ok=True)

import barrier as b
from screen import *
import speed

speed.patch(rows)
g = b.g
import rectangles as geo

mask = int(sys.argv[2])
for m in (36, 72, 96, 108, 162, 192, 256, 486):
    del g[0][0][m]
U = geo.domain(mask, rows)
C = jf.FastCheck(U, g)
d = json.load(open(here / "integral339-3.json"))
d["caps"] += json.load(open(here / "integral339-0.json"))["caps"]

print("root widths", C.ms)
n = C.mod
g = b.g

ze = (0, 1, 2)
ba = (0, 1)
zia = [i for i, t in enumerate(T) if t[0] > 1]
parent = lambda i: i % 24
base = lambda i: i - 8 * T[i][1]


class Child:
    def __init__(self):
        self.U = [
            rows.Domain([u for u in C.U if u // 2 % 2 == s], C.U.I, C.U.J) for s in ba
        ]
        self.D = [jf.FastCheck(U, g) for U in self.U]
        self.P = [{p: jf.FastPair(U, g, p) for p in (5, 7, 11)} for U in self.U]
        self.caps = {
            z: sorted(
                set(tuple(l[1:]) for l in d["caps"] if l[0] == z)
                | set(
                    [
                        (0, 0, 0, 5, 0),
                        (248, 163, 286, 5, 1),
                        (200, 143, 182, 5, 0),
                        (200, 306, 286, 5, 0),
                        (400, 306, 182, 5, 0),
                        (400, 163, 286, 5, 0),
                    ]
                )
            )
            for z in ze
        }
        self.seen = set()


import gzip
from fractions import Fraction as F
import math


class Full(Fast):
    def __init__(self):
        super().__init__(C.U, g, False)
        self.opt.setOptionValue("presolve", "on")
        self.fix({10: 0, 22: 0, 28: 0, 40: 0, 30: 0, 42: 1, 66: 2})
        for m in self.labels:
            if len(self.lv[m]) > 2:
                self.opt.changeColBounds(self.lv[m][3], 0.0, 0.0)
        self.opt.changeColBounds(self.lv[60][5], 0.0, 0.0)
        self.dat = Child()
        geo.bound(mask, rows, g, C, self.dat.D)
        self.wh = {
            (z, s, p): np.asarray(pair[p].f[z], float) * self.units / pair[p].area
            for z in ze
            for s, pair in enumerate(self.dat.P)
            for p in (5, 7, 11)
        }
        print("sizes", [D.ms for D in self.dat.D])
        self.tim = time.time()
        self.caps = {
            **self.dat.caps,
            5: [(0, 0, 0, 5, 0), (0, 0, 99, 5, 1), (200, 143, 91, 5, 1)],
        }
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
            for s in ((0, 1, 2) if z < 3 else (2,)):
                o = self.order(z, s, propose)
                for cap in vals:
                    self.add(z, s, *cap, o, propose)

    def save(self, name):
        out = []
        for key, val in zip(self.keys, self.dual):
            if (
                key[0] in ["p", "W", "H", "d0", "d1"]
                and val * (-1 if key[0] in ("d1", "W") else 1) > 1e-12
            ):
                if key[0] == "H":
                    v0 = min(self.mu[i] for i, _ in self.X.forms[key[2]])
                    val *= v0
                out.append((key, round(val * 1e14)))
        with gzip.open(target / (name + ".gz"), "wt") as f:
            json.dump(out, f, default=int)

    def run(self):
        self.cheap(False)
        for fn in ("cert.json.gz",):
            for key, mult in json.load(gzip.open(ref / "binary339" / fn)):
                if key[0] == "p":
                    _, z, s, i, j, k, p, t, o = key
                    self.add(z, s, i, j, k, p, t, o, False)
        self.more(2, str(mask))

    def more(self, count, name):
        for step in range(count + 1):
            prev = len(self.keys)
            v = self.primal()
            print(
                name,
                step,
                len(self.keys),
                v,
                round(time.time() - self.tim, 3),
                flush=True,
            )
            if v > 0.00005 or step == count:
                break
            self.cheap(True)
            if prev == len(self.keys):
                break
        print(
            "frac",
            [
                (m, round(self.prop(assign(m), 0, m).item(), 3))
                for m in self.set
                if not m % 4 and m < 300
            ],
            flush=True,
        )
        if v > 0.00005:
            self.save(name)
        return v


if __name__ == "__main__":
    Full().run()
