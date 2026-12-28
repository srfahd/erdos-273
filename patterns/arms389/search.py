"""Adaptive partitions of the binary coordinate. Proposal search."""

import math, sys, json, gzip, itertools, time
from collections import defaultdict, Counter
from pathlib import Path
from functools import lru_cache

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
update = Path(sys.argv[2]).resolve()
out = Path(sys.argv[3]).resolve()
case = Path(sys.argv[4]).stem
warm = [Path(p).resolve() for p in sys.argv[5:]]
manifest = {
    Path(fn).stem: list(map(int, param))
    for fn, *param in (
        line.split() for line in (here / "manifest.txt").read_text().splitlines()
    )
}
side, at, width, w5, cut, *which352 = manifest[case]
split5 = w5 not in (0, 44)
q112 = 2 * (1 - side)
from trim162.adaptive import pools, separate
from trim162.refine import refine
from high389 import prices
from priorities import screen
from priorities.screen import Fast, T, S, rem, hi, np, lib, rows, jf

screen.K, screen.E = prices.table(update, screen)
g = rows.enumerate_labels()
for m in (36, 72):
    del g[0][0][m]
Jcut = 5 if cut in (0, 1) else 4
q3 = 3**Jcut
Mcut = 256 * q3
if Jcut == 5:
    del g[0][0][486]
for m in (96, 108, 162, 192, 256):
    del g[0][0][m]


def take(x):
    z = 3 * (x % 2) + x % 3
    if cut == z and x % q3 // 3 == 0:
        return False
    if z in (0, 1):
        return True
    column = x % 256
    row = x % 81 // 3
    n = 18 - 3 * (z == (5, 3)[side]) - (z == at)
    if z == 5:
        total = 43 - 4 * side + (w5 == 44)
        if not split5:
            return row < n and column // 2 < total
        if x % 8 == 3:
            return row < n and column // 8 < w5
        if x % 8 == 7:
            return row < n and column // 8 < total - w5
    if z == 3:
        if x % 8 == 3:
            return row < n and column // 8 < abs(width)
        if x % 8 == 7:
            return row < n - 9 + (width < 0) and column // 8 < 39 + 4 * side - abs(
                width
            )
    return False


U = rows.Domain([x for x in range(Mcut) if take(x)], 8, Jcut)


def slots(level):
    if level == 4:
        return [0, 1, 2, 3, q112 + 4]
    if level == 2:
        return [0, 1]
    return [0, 1, 2, 3]


def coords(m):
    cap = 4
    if type(m) != int:
        return cap
    return min((m & -m).bit_length() - 1, cap)


def member(code, level):
    if level == 1:
        return 0
    if level >= 3:
        return code if level >= 4 and code in slots(4) else code % 4
    return code % 2


def indices(level, arm, depth):
    return [
        u
        for u in slots(depth)
        if any(member(h, level) == arm and member(h, depth) == u for h in range(8))
    ]


def base(i):
    return i - 8 * T[i][1]


def subidx(z, i):
    return z if T[i][1] else 3 * (z // 3)


def new_domain(level, u):
    def part(X):
        return rows.Domain(
            [x for x in X if (x // 2) % (1 << (level - 1)) == u], X.I, X.J
        )

    checker = jf.FastCheck(part(U), g)
    for z in [0, 1, 3, 5]:
        W = sorted(
            Counter(x % q3 for x in checker.U if 3 * (x % 2) + x % 3 == z).values(),
            reverse=True,
        )
        for m, v in checker.V.items():
            n = sum(min(w, 256 // math.gcd(m, 256)) for w in W[: q3 // math.gcd(m, q3)])
            price = -((-n * S) // math.lcm(m, Mcut))
            assert price >= v[z]
            checker.V[m] = tuple(c if i != z else price for i, c in enumerate(v))
    return checker


domains = {(l, u): new_domain(l, u) for l in (1, 2, 3) for u in range(1 << (l - 1))}


for z in [3, 5]:
    obj = domains[1, 0]
    obj.f[z] = refine(rows, obj, z)
for u in (1, 3):
    part = domains[3, u]
    part.f[3] = refine(rows, part, 3)
    if split5:
        part.f[5] = refine(rows, part, 5)
for u in (q112, q112 + 4):
    domains[4, u] = new_domain(4, u)


def positions():
    for z in (0, 1, 3, 5):
        yield (z, 1, 0)
        if z == 3 or (z == 5 and split5):
            yield (z, 3, 1)
            yield (z, 3, 3)
        if z > 1:
            continue
        for u in [0, 1]:
            yield (z, 2, u)
        for u in range(4):
            yield (z, 3, u)
        for u in (q112, q112 + 4):
            yield (z, 4, u)


class Model(Fast):
    def __init__(self):
        super().__init__(U, g)
        self.opt.setOptionValue("simplex_dual_edge_weight_strategy", 2)
        for key in ("dual", "primal"):
            self.opt.setOptionValue(key + "_feasibility_tolerance", 1e-7)
        self.pos = list(positions())
        # Fractions for full-depth assignments, grouping equivalent siblings.
        self.assign = {}
        n = len(self.vars)
        for m, d in self.lv.items():
            if 2 in d:
                self.opt.changeColBounds(d[2], 0.0, 0.0)
            for z in d:
                if (z == 3 or (z == 5 and split5)) and coords(m) >= 3:
                    self.assign[m, z] = {u: self.var(("own", m, z, u)) for u in [1, 3]}
                if z >= 2 or coords(m) == 1:
                    continue
                self.assign[m, z] = {
                    u: self.var(("own", m, z, u)) for u in slots(coords(m))
                }
        self.d = {}
        for i in range(24, 96):
            for z in range(2 if T[i][1] else 1):
                self.d[z, i] = {u: self.var(("share", z, i, u)) for u in slots(T[i][0])}
        for i in range(48, 96):
            for z in ((3, 5) if split5 and T[i][1] else (3,)):
                self.d[z, i] = {u: self.var(("share", z, i, u)) for u in [1, 3]}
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
        self.MX = {}
        self.mv = {}
        for pos in self.pos:
            z, l, u = pos
            self.lookup[pos] = {m: self.cols(z, l, u, m) for m in self.labels}
            Q = jf.FastPair(domains[l, u].U, g, 5)
            self.ptr[pos] = np.asarray(Q.f[z], float) * self.units / Q.area
            self.MX[pos] = [self.lookup[pos][m] for m in self.set]
            self.mv[pos] = {}

    def cols(self, z, l, u, m):
        if l == 1 or coords(m) == 1:
            return [self.index[z][m]]
        if z in (3, 5):
            if coords(m) < 3:
                return [self.index[z][m]]
            tag = z if (m % 3 == 0 if type(m) == int else m[0]) else 3
            return [self.assign[m, tag][u]]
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
            if z in (3, 5):
                j = 24 + i % 24
                self.Xv(r, z, j, float(v) * self.mu[i] / self.mu[j])
                for j in range(j + 24, i + 1, 24):
                    r[self.d[subidx(z, j), j][u]] += float(v) * self.mu[i] / self.mu[j]
                continue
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
            self.addcoef(r, pos, m, q)
        for m, v in D.V.items():
            self.addcoef(r, pos, m, 1000 * v[z] / S)
        return r, 1000 * D.ms[z] / D.mod

    def evaluate(self, pos, c, o):
        a, b, d, *rest = self.inp(pos[0], *c, 5, 0)
        lib.price(a, self.ptr[pos].ctypes.data, d, o.ctypes.data, *rest)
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

    def sep(self, pos):
        x = np.array([sum(self.x[j] for j in ids) for ids in self.MX[pos]])
        o = np.argsort(-x, kind="stable").astype(np.int32)
        return separate(self, pos, x, o, caps[pos[0] < 2], True)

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


common = [
    (0, 0, 0),
    (248, 306, 286),
    (400, 163, 286),
    (200, 143, 182),
    (449, 306, 273),
    (600, 143, 91),
    (0, 143, 91),
    (248, 163, 286),
    (200, 163, 196),
    (200, 143, 286),
    (200, 286, 286),
    (200, 163, 182),
    (400, 143, 182),
    (200, 143, 273),
]
caps = {
    True: sorted(
        set(
            common
            + list(
                itertools.product(
                    [200, 248, 400, 449], [143, 163, 286, 306], [273, 286]
                )
            )
        )
    ),
    False: sorted(
        set(
            common
            + list(
                itertools.product(
                    [0, 200, 248], [0, 143, 163, 286, 306], [91, 182, 196, 273, 286]
                )
            )
        )
    ),
}
a = Model()
a.force(28, 0, 0)
a.force(40, 0, side)
a.fix({30: 0, 42: 1, 22: 0, 60: 0, 66: 1, 88: 0})
a.force(60, 0, 1 - side)
a.force(88, 0, q112)
a.force(100, 0, side)
a.force(112, 0, q112)
for pos in a.pos:
    o = np.arange(len(a.set), dtype=np.int32)
    for c in common:
        a.add(pos, c, o)
if which352:
    (tag,) = which352
    if tag in (3, 7):
        a.force(352, 3, tag // 2)
    elif tag > 0:
        a.force(352, 0, tag // 2)
    else:
        a.opt.changeColBounds(a.assign[352, 0][-tag // 2], 0.0, 0.0)
if cut == 2:
    for z in [0, 1]:
        a.opt.changeColBounds(a.lv[486][z], 0.0, 0.0)

initial = here.parent / "trim162"
seeds = [initial / f"fr{k}.gz" for k in range(8)]
if case.startswith("w"):
    seeds = [initial / "side0.json.gz", initial / "side1.json.gz"] + seeds
if case == "w44":
    seeds.extend(here / f"w{k}.gz" for k in (8, 15, 16))
if not case.startswith("w"):
    seeds.extend(here / f"w{k}.gz" for k in (8, 15))
    if case not in ("c0", "c1"):
        seeds.extend(here / name for name in ("w44.gz", "c0.gz", "c1.gz"))
# Optional orders for a warm start, independently repriced on the new geometry.
seeds.extend(warm)
for seed in seeds:
    for k, t in json.load(gzip.open(seed)):
        if k[0] == "p" and tuple(k[1:4]) in a.pos:
            a.add(
                tuple(k[1:4]),
                tuple(k[4:7]),
                np.array([a.ids[m] for m in k[7]], dtype=np.int32),
            )
            pools[tuple(k[1:4])].append(tuple(k[4:7]))
start = time.time()
for it in range(75):
    before = len(a.keys)
    v = a.primal()
    print(it, before, v, round(time.time() - start, 2), flush=True)
    if v > 5.0e-5:
        break
    for pos in a.pos:
        a.sep(pos)
    if before == len(a.keys):
        break
if v <= 5.0e-5:
    raise SystemExit("No positive proposal")
with gzip.open(out, "wt") as f:
    json.dump(a.dump(), f, default=int)
