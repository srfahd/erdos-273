"""Heuristic assignment diagnostics. All optimization uses floating point.
Run screen.py NOTE25 rank [S ...] or screen.py NOTE25 witness 0|1|2|3.
"""

import os, sys, json, math, itertools, time, csv
from pathlib import Path

here = Path(__file__).resolve().parent
src = Path(sys.argv.pop(1)).resolve()
os.chdir(src)
sys.path.insert(0, str(src))
import joint_fast as jf, rows, low, direct_support as ds, savings
from rows import F, SCALE as S, CELLS as T, MASS as mass

W, G = savings.extension()
W = rows.BANK + W[:19]
G = list(map(int, Path("high/credits.txt").read_text().split())) + G[:19]
for name in ["fixed22", "more23", "more24", "more25", "more25b"]:
    W += rows.read_bank(name + ".txt")
    G += [10 * int(x) for x in Path(name + "-gains.txt").read_text().split()[1:]]
for name, n, q in [("jdirect71x", 1, 83), ("jdirect71z", 1, 83), ("set71even", 8, 73)]:
    W += list(map(ds.Direct, rows.read_bank(name + ".txt")))
    G += [v // 10**8 * 10**8 for v in savings.raw(name + ".log", n, q)]
for name in json.loads(Path("lines/jobs.json").read_text())["labels"]:
    w, x = ds.bound(Path("lines") / (name + ".row.txt"))
    W.append(w)
    G.append(x)
assert len(G) == len(W)


def readK(fn):
    (s, _, _, _, E), *t = [
        list(map(int, l.split())) for l in Path(fn).read_text().splitlines()
    ]
    assert s == S and [tuple(l[:5]) for l in t] == T
    return [a - b for *_, a, b in t], E


K0, _ = readK("early/early.txt")
K1, E = readK("outerx/high.txt")
K = [a + b for a, b in zip(K0, K1)]
rem = low.remainders()
os.environ.update(
    OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", VECLIB_MAXIMUM_THREADS="1"
)
import highspy as hi
import numpy as np
from collections import defaultdict, Counter
from itertools import permutations
from functools import lru_cache
from operator import itemgetter


class Opt:
    def var(self, k):
        return self.vars.setdefault(k, len(self.vars))

    def con(self, key, row, lower=-1.0e30, upper=1.0e30):
        self.keys.append(key)
        ind = [i for i in row if row[i]]
        self.opt.addRow(
            lower,
            upper,
            len(ind),
            np.array(ind, dtype=np.int32),
            np.array([row[i] for i in ind], dtype=np.float64),
        )

    def __init__(self, U, g, sym=False, units=1000.0, fixed=None):
        self.sym = sym
        self.Z = [0, 3, 5] if sym else [0, 1, 2, 3, 5]
        self.g = g
        self.U = U
        self.X = jf.FastCheck(self.U, g)
        self.pair = {p: jf.FastPair(self.U, g, p) for p in (5, 7, 11)}
        self.set = sorted(self.pair[5].labels)
        self.units = units
        self.vars = {}
        self.keys = []
        self.mult = {z: 3 if z == 0 and sym else 1 for z in self.Z}
        self.labels = sorted(self.X.labels) + list(rem)
        self.cc = [i for i, (_, b, *_) in enumerate(T) if not b]
        self.ps = [i for i in range(96) if i not in self.cc]
        self.gap = self.var("gap")
        self.ly = {
            m: (self.Z if (m % 3 == 0 if type(m) == int else m[0]) else [0, 3])
            for m in self.labels
        }
        self.lv = {m: {z: self.var((m, z)) for z in zs} for m, zs in self.ly.items()}
        self.index = {
            z: {m: self.lv[m].get(z, self.lv[m][3 * (z // 3)]) for m in self.labels}
            for z in self.Z
        }
        self.ys = {z: {i: self.var(("Y", z, i)) for i in self.ps} for z in self.Z}
        self.cs = {s: {i: self.var(("C", s, i)) for i in self.cc} for s in (0, 1)}
        self.es = {i: self.var(("E", i)) for i in range(96)}
        self.opt = q = hi.Highs()
        for k, v in dict(
            output_flag=False,
            threads=1,
            solver="simplex",
            presolve="off",
            simplex_strategy=1,
            primal_feasibility_tolerance=1e-8,
            dual_feasibility_tolerance=1e-8,
        ).items():
            q.setOptionValue(k, v)
        q.addVars(
            len(self.vars),
            np.zeros(len(self.vars)),
            np.full(len(self.vars), hi.kHighsInf),
        )
        q.changeColBounds(0, -hi.kHighsInf, hi.kHighsInf)
        q.changeColCost(0, 1.0)
        for m in self.labels:
            self.con(
                ("L", m),
                {
                    v: (self.mult[z] if len(self.lv[m]) != 2 else 1.0)
                    for z, v in self.lv[m].items()
                },
                1,
                1,
            )
        self.fix(fixed or {10: 0})
        self.con("E", {v: 1 for v in self.es.values()}, upper=E / S * units)
        self.mu = np.array([float(x) for x in mass])
        self.k = np.array(K) / S * units
        self.z0 = {i: i - 8 * T[i][1] for i in range(96)}
        self.r0 = {i: self.mu[i] / self.mu[self.z0[i]] for i in range(96)}
        for i, t in enumerate(T):
            row = {self.es[i]: -1}
            for h in (0, 1):
                row[self.cs[h][self.z0[i]]] = self.r0[i]
            if i in self.ps:
                for z in self.Z:
                    row[self.ys[z][i]] = self.mult[z]
            self.con(("T", i), row, upper=self.k[i])
        for z in self.Z:
            for j, f in enumerate(self.X.forms):
                row = defaultdict(float)
                if z == 5 and all(i in self.cc for i, _ in f):
                    continue
                for i, sign in f:
                    if i in self.ps:
                        row[self.ys[z][i]] += sign / self.mu[i]
                    row[self.cs[z // 3][self.z0[i]]] += sign / self.mu[self.z0[i]]
                f0 = min(self.mu[i] for i, _ in f)
                self.con(("H", z, j), {k: v * f0 for k, v in row.items()}, lower=0.0)
        self.bank = set()
        self.basevals = np.zeros(len(G))
        self.mats = np.asarray(W, dtype=float)
        self.M = self.mats.max(axis=1)
        self.extra = np.zeros((len(G), 96))
        self.extra[:] = self.M
        for h, w in enumerate(W):
            if isinstance(w, ds.Bound):
                self.extra[h, :] = 0
            elif isinstance(w, ds.Direct):
                for i in self.ps:
                    self.extra[h, self.z0[i]] += self.r0[i] * (
                        max(self.mats[h, :3, i].sum(), self.mats[h, 3:, i].sum())
                        - self.M[h, i]
                    )
        self.basevals = self.extra @ self.k - np.array(G) * units / S
        self.menu = [
            [0, 248, 163, 306, 5, 0],
            [0, 248, 306, 306, 5, 0],
            [0, 248, 306, 286, 5, 0],
            [1, 449, 306, 286, 5, 0],
            [1, 600, 182, 286, 5, 0],
            [1, 449, 306, 273, 5, 0],
            [2, 248, 306, 286, 5, 0],
            [2, 248, 327, 306, 5, 0],
            [2, 248, 163, 286, 5, 0],
            [3, 0, 0, 306, 5, 0],
            [3, 0, 306, 99, 5, 0],
            [3, 0, 182, 99, 5, 0],
            [5, 40, 163, 286, 5, 0],
            [5, 40, 306, 99, 5, 0],
            [5, 40, 163, 286, 5, 1],
        ]
        self.solved = []

    def fix(self, fixed):
        for m, z in fixed.items():
            self.opt.changeColBounds(self.lv[m][z], 1.0, 1.0)

    def high(self, h, perm=tuple(range(6))):
        key = ("W", h, tuple(perm))
        if key in self.bank:
            return False
        self.bank.add(key)
        row = defaultdict(float)
        for j, z in enumerate(perm):
            if z == 4:
                continue
            if self.sym and z < 3:
                z = 0
            for i in self.ps:
                u = self.mats[h, j, i]
                row[self.ys[z][i]] += u
                if isinstance(W[h], ds.Direct):
                    row[self.cs[z // 3][self.z0[i]]] += self.r0[i] * u
        for i in range(96):
            row[self.es[i]] -= self.extra[h, i]
        if not isinstance(W[h], ds.Direct):
            for i in self.ps:
                for s in (0, 1):
                    row[self.cs[s][self.z0[i]]] += self.M[h, i] * self.r0[i]
        self.con(key, row, upper=self.basevals[h])
        return True

    def primal(self):
        self.opt.run()
        status = self.opt.getModelStatus()
        if status != hi.HighsModelStatus.kOptimal:
            self.opt.clearSolver()
            self.opt.setOptionValue("solver", "ipm")
            self.opt.run()
            status = self.opt.getModelStatus()
            self.opt.setOptionValue("solver", "simplex")
        assert status == hi.HighsModelStatus.kOptimal, status
        self.sol = s = self.opt.getSolution()
        self.x = np.array(s.col_value)
        self.dual = np.array(s.row_dual)
        return self.x[0]

    @lru_cache(None)
    def lowbase(self, z, i, j, k):
        row = defaultdict(float)
        w = [float(y) for y in rows.tailweights(self.X.f[z], i, j, k)]
        for t in self.ps:
            row[self.ys[z][t]] += w[t]
            row[self.cs[z // 3][self.z0[t]]] += self.r0[t] * w[t]
        for m, v in self.X.V.items():
            row[self.index[z][m]] = v[z] * self.units / S
        for m, v in rem.items():
            row[self.index[z][m]] = (
                float(v)
                * self.units
                * math.prod(
                    1000 / (1000 - h)
                    for p, h in zip((5, 7, 11), (i, j, k))
                    if m[1] % p == 0
                )
            )
        row[self.gap] = 1.0
        return row, self.units * self.X.ms[z] / self.X.mod

    def order(self, z):
        return sorted(self.set, key=lambda m: -self.x[self.index[z][m]])

    def low(self, z, i, j, k, p, u, o):
        row, minval = self.lowbase(z, i, j, k)
        row = row.copy()
        vals = self.pair[p].prices(z, {5: i, 7: j, 11: k}, u, o)
        for m, v in vals.items():
            row[self.index[z][m]] = v * self.units / S
        return row, minval

    def addlow(self, param, order=None):
        if order is None:
            order = self.order(param[0])
        r, b = self.low(*param, order)
        self.con(("p", *param, tuple(order)), r, lower=b)

    def highsep(self):
        V = np.zeros((6, 96))
        D = np.zeros((6, 96))
        common = np.zeros(96)
        for i in self.ps:
            for s in (0, 1):
                a = self.x[self.cs[s][self.z0[i]]] * self.r0[i]
                common[i] += a
                for t in range(3):
                    z = s * 3 + t
                    if z == 4:
                        continue
                    V[z, i] = self.x[self.ys[0 if self.sym and z < 3 else z][i]]
                    D[z, i] = V[z, i] + a
        e = self.x[list(self.es.values())]
        score = np.maximum(np.zeros(1), 0)
        rhs = self.basevals + self.extra @ e
        tot1 = (self.M @ common) - rhs
        ordinary = np.where([not isinstance(w, ds.Direct) for w in W])[0]
        direct = np.where([isinstance(w, ds.Direct) for w in W])[0]
        left = np.zeros((len(G), 6, 6))
        for r in range(6):
            left[ordinary, r, :] = self.mats[ordinary, r, :] @ V.T
            left[direct, r, :] = self.mats[direct, r, :] @ D.T
        permlist = np.array(
            [
                p
                for p in permutations(range(6))
                if (not self.sym or p.index(0) < p.index(1) < p.index(2))
            ]
        )
        p1 = np.array([p for p in permlist if min(p[:3]) >= 3 or max(p[:3]) < 3])
        candidates = []
        for group, pp, add in [(ordinary, permlist, tot1), (direct, p1, -rhs)]:
            scores = left[group][:, np.arange(6)[None, :], pp].sum(axis=2)
            for h, m, hp in zip(group, scores.max(axis=1), scores.argmax(axis=1)):
                if m + add[h] > 1e-7:
                    candidates.append((m + add[h], h, tuple(pp[hp])))
        for gain, h, pr in sorted(candidates, reverse=True)[:12]:
            self.high(h, pr)
        return len(candidates)


import ctypes as ct

lib = ct.CDLL(str(here / "quick.so"))
lib.price.argtypes = [ct.c_void_p] * 8
lib.price.restype = None


class Fast(Opt):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.ids = {m: i for i, m in enumerate(self.set)}
        self.mcols = {z: np.array([self.index[z][m] for m in self.set]) for z in self.Z}
        self.out = np.zeros(len(self.set))
        self.c = {}
        self.pars = {}
        self.wts = {}
        self.dep = {}
        for p, o in self.pair.items():
            dp = np.asarray([o.labels[m] for m in self.set], np.int32)
            self.dep[p] = dp
            for z in self.Z:
                self.wts[p, z] = np.asarray(o.f[z], float) * self.units / o.area
            for u in (0, 1):
                self.pars[p, u] = np.asarray(
                    [len(self.set), *dp.max(axis=0), u, p], np.int32
                )

    @lru_cache(None)
    def parameter(self, p, delta, single):
        gamma = 1000 / (1000 - delta)
        H = np.zeros(10)
        H[0] = gamma
        H[1] = 1.0
        for i in range(1, 8):
            H[i + 1] = gamma / p**i
        if single:
            C = self.pair[p].powers[0]
            H[1 : C + 1] -= H[2 : C + 2]
        H[9] = gamma - 1.0
        return H

    @lru_cache(None)
    def inp(self, z, i, j, k, p, u):
        vals = {5: i, 7: j, 11: k}
        wh = [self.pars[p, u], self.wts[p, z], self.dep[p]]
        args = [
            self.parameter(y, vals[y], single)
            for y, single in zip(
                (p, self.pair[p].q, self.pair[p].r), (True, False, False)
            )
        ]
        return tuple(x.ctypes.data for x in wh + args + [self.out])

    def eval(self, param, a):
        a1, a2, a3, *b = self.inp(*param)
        lib.price(a1, a2, a3, a.ctypes.data, *b)
        return self.out


class Walk(Fast):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.allparams = {z: [] for z in self.Z}
        for a, i, j, k, p, u in self.menu:
            if a in self.Z:
                self.allparams[a].append((a, i, j, k, p, u))
        self.multiple = 20
        self.acc = np.ones(len(self.vars))
        self.rows = []
        self.cases = {}

    def raw(self, z, N, M, a=None, preferred=None):
        params = self.allparams[z][:N]
        args = (
            np.argsort(-self.x[self.mcols[z]], kind="stable").astype(np.int32)
            if a is None
            else a
        )
        total = self.x[self.mcols[z]]
        cases = []
        for param in params if preferred is None else preferred:
            row, b = self.lowbase(*param[:4])
            s = sum(v * self.x[i] for i, v in row.items()) - b
            v = self.eval(param, args)
            h = s + float(v @ total)
            if h < -1e-5:
                cases.append((h, param, row, b, v.copy()))
        for val, param, row, b, v in sorted(cases)[:M]:
            r = row.copy()
            r.update(zip(self.mcols[z], v))
            self.con(("p", *param, tuple(self.set[k] for k in args)), r, lower=b)
        return len(cases), min((sl for sl, *_ in cases), default=0)


class Root(Walk):
    def __init__(self, row):
        g = rows.enumerate_labels()
        H = (4, 6, 12, 16, 18)
        offset = 1 - row["a6"]
        U = [
            t
            for t in range(144)
            if all((t - offset) % m != row["a" + str(m)] for m in H)
        ]
        super().__init__(U, g, False, 1000.0, {10: 3 * ((row["a10"] + offset) % 2)})
        self.Za = [z for z in self.Z if self.X.ms[z]]
        assert self.X.ms[4] == 0
        for m in self.labels:
            for z, k in self.lv[m].items():
                if len(self.lv[m]) > 2 and not self.X.ms[z]:
                    self.opt.changeColBounds(k, 0.0, 0.0)
        self.opt.setOptionValue("simplex_dual_edge_weight_strategy", 2)
        self.opt.setOptionValue("primal_feasibility_tolerance", 1e-7)
        self.opt.setOptionValue("dual_feasibility_tolerance", 1e-7)
        self.params = {}
        for z in self.Za:
            self.params[z] = [
                (z, *v)
                for v in sorted(
                    set(tuple(p[1:]) for a in self.Z for p in self.allparams[a][:3])
                )
            ]

    def solve(self, iters):
        for z in self.Za:
            for a in self.params[z]:
                self.addlow(a, self.set)
        for j in range(iters + 1):
            val = self.primal()
            if j == iters:
                break
            self.highsep()
            if j == 0:
                self.acc = self.x.copy()
            self.acc = 0.55 * self.acc + 0.45 * self.x
            for z in self.Za:
                self.raw(z, 10, 3, None, self.params[z])
                if j % 3 == 2:
                    a = np.argsort(-self.acc[self.mcols[z]], kind="stable").astype(
                        np.int32
                    )
                    self.raw(z, 10, 3, a, self.params[z])
        return val


def assign(m):
    if type(m) != int:
        return 0
    if m % 3:
        return 0
    if m % 11 == 0:
        return 2
    if m % 7 == 0:
        return 1
    if m % 5 == 0:
        return 0
    if m in (162, 192):
        return 1
    if m in (432,):
        return 5
    return 2


def fixed(reserve):
    ms = {36: 11, 72: 35}
    if reserve:
        for m in (
            (96, 108, 162, 192, 432, 486)
            + ((256,) if reserve >= 2 else ())
            + ((576, 768) if reserve >= 3 else ())
        ):
            I, J = (8, 5) if m in (256, 576, 768) else (6, 5)
            n = 2**I * 3**J
            U = [
                x
                for x in range(n)
                if all(
                    (x - 1) % d != t
                    for d, t in zip((4, 6, 12, 16, 18), (0, 0, 2, 1, 4))
                )
                and all(x % d != t for d, t in ms.items())
            ]
            cnt = Counter(
                x % m
                for x in U
                if (x % 2 == 0 if m == 256 else 3 * (x % 2) + x % 3 == assign(m))
            )
            if m == 96:
                cnt = Counter({x: y for x, y in cnt.items() if x % 4 == 2})
            ms[m] = max(cnt, key=cnt.get)
            print("placing", m, ms[m], cnt[ms[m]], n)
    return ms


class Integral(Fast):
    def __init__(self, reserve):
        ms = fixed(reserve)
        self.ms = ms
        I, J = (8, 5) if reserve >= 2 else ((6, 5) if reserve else (4, 2))
        n = 2**I * 3**J
        g = rows.enumerate_labels()
        for m in ms:
            del g[0][0][m]
        U = rows.Domain(
            [
                x
                for x in range(n)
                if all(
                    (x - 1) % d != t
                    for d, t in zip((4, 6, 12, 16, 18), (0, 0, 2, 1, 4))
                )
                and all(x % d != t for d, t in ms.items())
            ],
            I,
            J,
        )
        super().__init__(U, g, False)
        self.Za = [0, 1, 2, 5]
        self.a = {m: assign(m) for m in self.labels}
        self.fix(self.a)
        self.opt.setOptionValue("presolve", "on")
        self.opt.setOptionValue("simplex_dual_edge_weight_strategy", 2)
        self.opt.setOptionValue("primal_feasibility_tolerance", 1e-8)
        self.opt.setOptionValue("dual_feasibility_tolerance", 1e-8)
        self.orders = {
            z: sorted(self.set, key=lambda m: self.active(z, m), reverse=True)
            for z in self.Za
        }
        self.o = {
            z: np.array([self.ids[m] for m in order], np.int32)
            for z, order in self.orders.items()
        }
        self.nn = {z: sum(self.active(z, m) for m in self.set) for z in self.Za}
        self.base = {
            z: sum(w[z] * 1000.0 / S for m, w in self.X.V.items() if self.active(z, m))
            - 1000.0 * self.X.ms[z] / n
            for z in self.Za
        }
        self.f = {
            z: np.asarray(rows.tailweights(self.X.f[z], 0, 0, 0), float)
            for z in self.Za
        }
        self.banklow = set()
        self.grid = list(
            itertools.product(
                [0, 200, 248, 400, 449, 600],
                [0, 143, 163, 286, 306, 429],
                [0, 91, 99, 182, 190, 273, 286, 364, 380],
            )
        )

    def active(self, z, m):
        return self.a[m] == (z if m % 3 == 0 else 3 * (z // 3))

    @lru_cache(None)
    def lowbase(self, z, i, j, k):
        row, b = super().lowbase(z, i, j, k)
        for m in rem:
            row[self.index[z][m]] = 0
        return row, b

    @lru_cache(None)
    def rate(self, i, j, k):
        from itertools import product

        t = [
            ((p - 1000.0 / (1000 - u)) / (p - 1), 1000.0 / (1000 - u))
            for p, u in zip((5, 7, 11), (i, j, k))
        ]
        return np.array([a * b * c for a, b, c in product(*t)])

    @lru_cache(None)
    def direct(self, z, i, j, k):
        best = (1.0e9, 0, 0)
        for p, t in [(5, 0), (5, 1), (7, 0), (7, 1), (11, 0), (11, 1)]:
            v = self.eval((z, i, j, k, p, t), self.o[z])
            fee = v[self.o[z][: self.nn[z]]].sum()
            best = min(best, (fee, p, t))
        return best

    def add(self, z, caps):
        i, j, k = caps
        fee, p, t = self.direct(z, i, j, k)
        key = (z, i, j, k, p, t)
        if key in self.banklow:
            return 0
        self.banklow.add(key)
        self.addlow(key, self.orders[z])
        return 1

    def sep(self, z, refine=False):
        charge = np.zeros(8)
        for i in self.ps:
            charge[i % 8] += self.f[z][i] * (
                self.x[self.ys[z][i]] + self.r0[i] * self.x[self.cs[z // 3][self.z0[i]]]
            )

        def price(caps):
            return self.direct(z, *caps)[0] + self.base[z] + self.rate(*caps) @ charge

        options = self.grid + [tuple(key[1:4]) for key in self.banklow if key[0] == z]
        best = min(options, key=price)
        if refine:
            for step in (60, 20, 6, 2, 1):
                for axis in (0, 1, 2, 0, 1, 2):
                    to = min((800, 857, 909)[axis], best[axis] + step * 3)
                    options = [
                        best[:axis] + (u,) + best[axis + 1 :]
                        for u in range(max(0, best[axis] - 3 * step), to + 1, step)
                    ]
                    best = min([best] + options, key=price)
        gap = price(best)
        count = self.add(z, best) if gap < -self.x[0] - 1e-7 else 0
        return count, gap, best

    def run(self):
        for z in self.Za:
            self.add(z, (248, 306, 286))
        refine = False
        for i in range(60):
            v = self.primal()
            h = self.highsep()
            opt = [self.sep(z, refine) for z in self.Za]
            print(
                i,
                float(v),
                h,
                [caps for n, g, caps in opt],
                float(min(g for n, g, caps in opt)),
                time.time() - start,
            )
            if not sum(n for n, g, caps in opt):
                if not refine:
                    refine = True
                elif not h:
                    break
        print(
            "high active",
            [
                (k[1], round(float(-d), 5))
                for k, d in zip(self.keys, self.dual)
                if k[0] == "W" and abs(d) > 1e-7
            ],
        )
        dump = {
            "ms": self.ms,
            "base": self.base,
            "caps": sorted(self.banklow),
            "high": [
                float(self.x[i]) for i in range(self.ys[0][self.ps[0]], len(self.x))
            ],
            "gap": float(self.x[0]),
            "x": self.x.tolist(),
        }
        json.dump(dump, open(here / f"integral339-{sys.argv[2]}.json", "w"))


if __name__ == "__main__":
    start = time.time()
    if sys.argv[1] == "rank":
        rows0 = [
            {k: int(v) for k, v in row.items()}
            for row in csv.DictReader(open("cases.csv"))
        ]
        print("S,margin_per_thousand")
        for row in rows0:
            if len(sys.argv) > 2 and row["once"] not in map(int, sys.argv[2:]):
                continue
            t = Root(row)
            val = t.solve(14)
            print(row["once"], round(val, 5), sep=",", flush=True)
    elif sys.argv[1] == "witness":
        t = Integral(int(sys.argv[2]))
        t.run()
    else:
        raise SystemExit("Specify rank [S ...] or witness 0 or witness 1")
