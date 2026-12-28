"""Adaptive partitions of the binary coordinate. Proposal search."""

import math, sys, json, gzip, itertools, time, os, subprocess
from collections import defaultdict
from pathlib import Path
from functools import lru_cache

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))


def discover(note, update, output):
    """Regenerate the candidate multipliers from earlier, distinct problems."""
    output.mkdir(parents=True, exist_ok=False)
    work = output / "trials"
    work.mkdir()

    def run(name, cases, seeds=()):
        # Reuse only test orders and cap triples, never the older prices.
        sources = []
        for stem in seeds:
            paths = sorted(work.glob(stem + ".*.gz")) + sorted(work.glob(stem + ".gz"))
            assert len(paths) == 1, (stem, paths)
            sources.append(paths[0].name)
        subprocess.run(
            [
                sys.executable,
                __file__,
                note,
                update,
                work / name,
                name[1],
                *cases.split(),
            ],
            check=True,
            env={**os.environ, "EXTRA": " ".join(sources)},
        )

    run("b0", "10:4 0e:5")
    for s in ("0", "1"):
        run("x" + s, "11:6 0-:4")
    start = "b00e b010 x011 x111 x00- x10-".split()
    run("r0", "00:5 01:8 11:8 10:6", start)
    run("r1", "11:7 01:8 00:9", start)
    run("t0", "1s:4 0s:4 1e:9 11:12", start)
    extra = start + "r000 r001 r011 r111 t00s t011 t01e t01s".split()
    run("s1", "1s:5 0s:5 0e:8 1e:9", sorted(extra))
    extra.append("r010")
    run("y1", "101:4 001:4 000:4 100:4 00o:4 10o:4", sorted(extra))
    extra.extend(
        "r100 r101 s10e s10s s11e s11s y1000 y1001 y100o y1100 y1101 y110o".split()
    )
    run("p1", "10:11", sorted(extra))
    for leaf in "r000 r001 r010 r011 r100 s10e s10s p110 s11e s11s".split():
        name = leaf + ".gz"
        (output / name).write_bytes((work / name).read_bytes())


if len(sys.argv) == 4:
    discover(sys.argv[1], sys.argv[2], Path(sys.argv[3]).resolve())
    sys.exit()

update = Path(sys.argv[2]).resolve()
out = Path(sys.argv[3]).resolve()
side = int(sys.argv[4])
assert side in (0, 1)

from trim162.adaptive import separate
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
g = rows.enumerate_labels()
for m in (36, 72):
    del g[0][0][m]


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
a.fix({30: 0, 42: 1, 22: 0, 60: 0, 66: 1, 70: 3, 88: 0})
for pos in a.pos:
    o = np.arange(len(a.set), dtype=np.int32)
    for c in common[:2]:
        a.add(pos, c, o)


def seed(file, isquarter=False):
    data = json.load(gzip.open(file))
    for cert in data.values() if isinstance(data, dict) else [data]:
        for k, t in cert:
            if k[0] != "p":
                continue
            if isquarter:
                if len(k) != 8:
                    continue
                _, z, s, u, i, j, k, o = k
            else:
                _, z, s, i, j, k, p, t, o = k
                s, u = (1, 0) if s == 2 else (2, s)
            pos = (z, s, u)
            if pos not in a.pos:
                continue
            a.add(pos, (i, j, k), np.array([a.ids[v] for v in o], np.int32))


for filename in ("split.gz", "extra.gz"):
    seed(here.parent / "routes389" / filename)
for filename in ("fr0", "fr3", "fr5"):
    seed(here.parent / "trim162" / (filename + ".gz"), True)
seed(here.parent / "quarter389" / "cert.json.gz", True)
for file in os.environ.get("EXTRA", "").split():
    seed(out.parent / file, True)


def mask(m, z, allowed):
    for h, c in a.assign[m, z].items():
        a.opt.changeColBounds(c, 0.0, 1.0 if h in allowed else 0.0)


a.opt.setOptionValue("presolve", "on")
a.opt.setOptionValue("solver", "ipm")
start = time.time()
for run in sys.argv[4:]:
    key, cnt = run.split(":")
    h, m88 = key[:2]
    mask(60, 0, [int(h)] if h != "-" else [0, 1])
    mask(
        88,
        0,
        [
            n
            for n in range(4)
            if m88 == "-"
            or m88 == "e"
            and n == 2 + side
            or m88 == "s"
            and n == side
            or m88 in "01"
            and n % 2 == int(m88)
        ],
    )
    if out.name[0] not in "bx":
        for m in (100, 112):
            for z, c in a.lv[m].items():
                a.opt.changeColBounds(c, 0.0, 1.0)
            mask(m, 0, set(range(4)))
        # Restrict 100 only to generate preliminary orders in the y1 run.
        if len(key) == 3:
            code = key[2]
            a.fix({100: 3 if code == "o" else 0})
            if code in "01":
                mask(100, 0, [int(code), int(code) + 2])
    for it in range(int(cnt)):
        v = a.primal()
        a.opt.setOptionValue("presolve", "off")
        a.opt.setOptionValue("solver", "simplex")
        print(
            side,
            key,
            it,
            len(a.keys),
            round(float(v), 7),
            round(time.time() - start, 1),
            flush=True,
        )
        if v > 5.0e-5:
            break
        for pos in a.pos:
            a.sep(pos)
    with gzip.open(str(out) + key + (".gz" if v > 5.0e-5 else ".tmp.gz"), "wt") as f:
        json.dump(a.dump(), f, default=int)
