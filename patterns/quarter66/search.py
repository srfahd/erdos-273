"""Fit fresh numerical multipliers to a single list of locations, caps and orders.

Usage: python3 search.py NOTE25 UPDATE OUT_DIR 333D-2223I
Exact verification of a proposed result is separate from this optional search.
"""

import math, sys, json, gzip, itertools
from cases import select
from collections import defaultdict
from pathlib import Path
from functools import lru_cache

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))


update = Path(sys.argv[2]).resolve()
out = Path(sys.argv[3]).resolve()
assert out != here
out.mkdir(parents=True, exist_ok=True)
(name,) = select(here, sys.argv[4:])
cut, key = name.split("-")
side, half, per, sixty_six = map(int, key[:4])
sys.argv = sys.argv[:4]

from high389 import prices
from priorities import screen
from priorities.screen import Fast, T, S, rem, hi, np, lib, rows, jf

screen.K, screen.E = prices.table(update, screen)
head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: 10, 72: 6}


def relabel(x):
    y = (x + 1) % 144
    if y % 2 and y % 3 != 2:
        y = (y + 64 * (1 - 2 * (y % 3))) % 144
    return y


U = rows.Domain(
    sorted(relabel(x) for x in range(144) if all(x % m != r for m, r in head.items())),
    4,
    2,
)
from trim162.refine import refine
from columns1100.confirm import domain

R = domain(cut)
g = rows.enumerate_labels()
for m in set(g[0][0]) - set(R[0][1]):
    del g[0][0][m]
assert set(g[0][0]) == set(R[0][1])

U2 = rows.Domain([], 8, 5)
import joint_exact
from trim162.confirm import histogram

oldprof = rows.profiles


def prof(grid, A, B):
    if grid is not U2:
        return oldprof(grid, A, B)
    result = []
    for z in range(6):
        h = histogram(R[z][0], A, B) if z in R else {}
        result.append(
            tuple(
                h.get((a, b), (0, None))[0]
                for a in range(1, A + 1)
                for b in range(B + 1)
            )
        )
    return tuple(result)


rows.profiles = joint_exact.profiles = prof
X2 = jf.FastCheck(U2, g)
for z, ((widths, j), fees) in R.items():
    assert X2.ms[z] == sum(widths)
    for m, cost in fees.items():
        X2.V[m] = tuple(cost if r == z else v for r, v in enumerate(X2.V[m]))
    if z >= 3:
        X2.f[z] = refine(rows, X2, z)


def slots(level):
    return [0, 1] if level == 2 else [0, 1, 2, 3]


def coords(m):
    return min((m & -m).bit_length() - 1, 3) if type(m) == int else 3


def indices(level, arm, depth):
    modulus = 1 << (min(level, depth, 3) - 1)
    return [u for u in slots(depth) if (u - arm) % modulus == 0]


def base(i):
    return i - 8 * T[i][1]


def subidx(z, i):
    return z if T[i][1] else 0


def new_domain(level, u):
    if level == 1:
        return X2

    def part(X):
        return rows.Domain(
            [x for x in X if (x // 2) % (1 << (level - 1)) == u], X.I, X.J
        )

    return jf.FastCheck(part(U), g)


domains = {(l, u): new_domain(l, u) for l in (1, 2, 3) for u in range(1 << (l - 1))}


def positions():
    for z in (0, 1, 3, 5):
        yield (z, 1, 0)
        if z > 1:
            continue
        for u in [0, 1]:
            yield (z, 2, u)
        for u in range(4):
            yield (z, 3, u)


class Model(Fast):
    @lru_cache(None)
    def harm(self, pos, d):
        z, l, u = pos
        if z > 1:
            return [0.0] * 3

        choices = []
        for s, b, p in itertools.product(
            *(range(2) if v == 2 else [v] for v in (side, half, per))
        ):
            vals = []
            for h in range(4):
                if h % (2 ** (l - 1)) != u:
                    continue
                val = (
                    200 * (2 - z + (not z and h % 2 == b) + (h == s))
                    + 40 * (not z)
                    + 40 * (h % 2 == p)
                    + 8
                )
                vals.append(max(0.0, (min(800, val) - d) / (1000.0 - d)))
            choices.append(sorted(vals))
        inner = min(v[0] for v in choices)
        cap = (800 - d) / (1000 - d)
        mid = min(v[1] for v in choices) if l < 3 else 0
        outer = min(cap, (min(map(sum, choices)) - inner - mid) / 2) if l == 1 else 0
        return [outer, mid, inner]

    @lru_cache(None)
    def altered(self, pos, d):
        t = self.harm(pos, d)
        width = 1 + int(self.pars[5, 0][2])
        return np.array(
            [v * t[min(2, i // width)] for i, v in enumerate(self.ptr[pos])], float
        )

    def __init__(self):
        super().__init__(U, g)
        self.opt.setOptionValue("simplex_dual_edge_weight_strategy", 2)
        for key in ("dual", "primal"):
            self.opt.setOptionValue(key + "_feasibility_tolerance", 1e-7)
        self.pos = list(positions())
        self.no5 = np.array([m % 5 != 0 for m in self.set])
        # Fractions for full-depth assignments, grouping equivalent siblings.
        self.assign = {}
        n = len(self.vars)
        for m, d in self.lv.items():
            if 2 in d:
                self.opt.changeColBounds(d[2], 0.0, 0.0)
            for z in d:
                if z >= 2 or coords(m) == 1:
                    continue
                self.assign[m, z] = {
                    u: self.var(("own", m, z, u)) for u in slots(coords(m))
                }
        self.d = {}
        for i in range(24, 96):
            for z in range(2 if T[i][1] else 1):
                self.d[z, i] = {u: self.var(("share", z, i, u)) for u in slots(T[i][0])}
        self.opt.addVars(
            len(self.vars) - n,
            np.zeros(len(self.vars) - n),
            np.full(len(self.vars) - n, hi.kHighsInf),
        )
        for (m, z), idx in self.assign.items():
            self.con(
                ("sum", m, z),
                {self.lv[m][z]: -1.0, **dict.fromkeys(idx.values(), 1.0)},
                0.0,
                0.0,
            )
        for (z, i), idx in self.d.items():
            row = defaultdict(float)
            self.Xv(row, z, i, -1)
            self.Xv(row, z, i - 24, self.mu[i] / self.mu[i - 24])
            for u, x in idx.items():
                row[x] += 1
                for j in (i - 8, i - 4, i - 2, i - 1):
                    if T[j][0] != T[i][0] or not all(
                        a <= b for a, b in zip(T[j], T[i])
                    ):
                        continue
                    y = self.d[subidx(z, j), j][u]
                    self.con(
                        ("D", z, u, j, i),
                        {x: 1.0, y: -self.mu[i] / self.mu[j]},
                        lower=0.0,
                    )
            self.con(("eq", z, i), row, 0.0, 0.0)
        self.lookup = {}
        self.ptr = {}
        Qmap = {}
        for pos in self.pos:
            z, l, u = pos
            self.lookup[pos] = {m: self.cols(z, l, u, m) for m in self.labels}
            if l not in Qmap:
                Qmap[l] = jf.FastPair(domains[l, u].U, g, 5)
            Q = Qmap[l]
            self.ptr[pos] = np.asarray(Q.f[z], float) * self.units / Q.area

    def cols(self, z, l, u, m):
        if l == 1 or coords(m) == 1:
            return [self.index[z][m]]
        b = z if (m % 3 == 0 if type(m) == int else m[0]) else 0
        return [self.assign[m, b][s] for s in indices(l, u, coords(m))]

    def Xv(self, r, z, i, k):
        if T[i][1]:
            r[self.ys[z][i]] += k
        r[self.cs[z // 3][base(i)]] += self.r0[i] * k

    def addcoef(self, r, pos, m, q):
        for j in self.lookup[pos][m]:
            r[j] += q

    @lru_cache(None)
    def low(self, pos, c):
        z, l, u = pos
        D = domains[l, u]
        w = rows.tailweights(D.f[z], *c)
        t = self.harm(pos, c[0])
        H = t[-1]
        if max(t) > 0.0:
            coeff = [max(0.0, 1.0 - 5 * h / (5.0 - 1000.0 / (1000 - c[0]))) for h in t]
            w = [v if i[2] else v * coeff[min(2, i[0] - 1)] for i, v in zip(T, w)]
        r = defaultdict(float)
        r[0] = 1.0
        for i, v in enumerate(w):
            if not v:
                continue
            if l == 1:
                self.Xv(r, z, i, float(v))
                continue
            assert T[i][0] >= l
            # At lower levels only the ancestor in this part is needed.
            j = i % 24
            self.Xv(r, z, j, float(v) * self.mu[i] / self.mu[j])
            for j in range(i % 24 + 24, i + 1, 24):
                for h in indices(l, u, T[j][0]):
                    r[self.d[subidx(z, j), j][h]] += float(v) * self.mu[i] / self.mu[j]
        for m, t in rem.items():
            q = (
                1000
                * float(t)
                * math.prod(
                    1000 / (1000 - y) for p, y in zip((5, 7, 11), c) if m[1] % p == 0
                )
            )
            self.addcoef(r, pos, m, q if m[1] % 5 == 0 else q * (1 - H))
        t = self.harm(pos, c[0])
        for m, v in D.V.items():
            H = (
                (
                    sum([t[0], t[0], t[1], t[2]]) / 4
                    if l == 1
                    else sum(t[1:]) / 2 if l == 2 else t[2]
                )
                if coords(m) <= l
                else t[-1]
            )
            self.addcoef(r, pos, m, 1000 * v[z] / S * (1.0 - H))
        return r, 1000 * D.ms[z] / D.mod

    def evaluate(self, pos, c, o):
        a, b, d, *rest = self.inp(pos[0], *c, 5, 0)
        lib.price(a, self.ptr[pos].ctypes.data, d, o.ctypes.data, *rest)
        if max(self.harm(pos, c[0])) > 0:
            N = self.pars[5, 0][0]
            vals = self.out.copy()
            no5 = o[:N][self.no5[o[:N]]]
            self.pars[5, 0][0] = len(no5)
            self.out.fill(0.0)
            lib.price(a, self.altered(pos, c[0]).ctypes.data, d, no5.ctypes.data, *rest)
            self.pars[5, 0][0] = N
            self.out[:] = np.maximum(vals - self.out, 0.0)
        return self.out

    def add(self, pos, c, o):
        order = tuple(self.set[k] for k in o)
        key = ("p", *pos, *c, order)
        if key in self.bank:
            return False
        self.bank.add(key)
        r, b = self.low(pos, c)
        r = r.copy()
        q = self.evaluate(pos, c, o)
        for m, v in zip(self.set, q):
            if v:
                self.addcoef(r, pos, m, v)
        self.con(key, r, lower=b)
        return True

    def dump(self):
        ans = []
        for k, v in zip(self.keys, self.dual):
            if k[0] in ("H", "p", "D", "eq") and (v > 0 or k[0] == "eq"):
                if k[0] == "H":
                    v *= min(self.mu[i] for i, t in self.X.forms[k[2]])
                if round(v * 1e14) != 0:
                    ans.append((k, round(v * 1e14)))
        return ans

    def force(self, m, z, h=None):
        self.fix({m: z})
        if h is not None:
            self.opt.changeColBounds(self.assign[m, z][h], 1.0, 1.0)


a = Model()
a.force(28, 0, 0)
a.force(40, 0, side if side < 2 else None)
if side == 2:
    for s in (2, 3):
        a.opt.changeColBounds(a.assign[40, 0][s], 0.0, 0.0)
a.force(60, 0, half if half < 2 else None)
a.force(100, 0, per if per < 2 else None)
a.fix({30: 0, 42: 1, 22: 0, 66: sixty_six, 70: 0, 88: 0, 150: 0, 250: 0})
if cut[-1] == "D":
    a.fix({256: 0})
if key[-1] == "I":
    a.fix({198: 1})
elif key[-1] == "N":
    a.opt.changeColBounds(a.lv[198][1], 0.0, 0.0)

# Each tuple supplies one test. Ignore the stored multipliers and all auxiliary records.
for record, _ in json.load(gzip.open(here / (name + ".gz"))):
    if record[0] != "p":
        continue
    _, z, l, u, i, j, k, order = record
    a.add((z, l, u), (i, j, k), np.asarray([a.ids[v] for v in order], np.int32))
a.opt.setOptionValue("presolve", "on")
a.opt.setOptionValue("solver", "ipm")
v = a.primal()
print(name, len(a.keys), float(v), flush=True)
suffix = ".gz" if v > 5.0e-5 else ".tmp.gz"
with gzip.open(out / (name + suffix), "wt") as file:
    json.dump(a.dump(), file, default=int, separators=(",", ":"))
