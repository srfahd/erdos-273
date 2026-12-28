"""Adaptive partitions of the binary coordinate. Proposal search."""

import math, sys, json, gzip, itertools, time
from collections import defaultdict
from pathlib import Path
from functools import lru_cache

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
update = Path(sys.argv[2]).resolve()
out = Path(sys.argv[3]).resolve()
side = int(sys.argv[4])
assert side in (0, 1)

# Default reproduces the final two leaves of (10,34).
mode = sys.argv[5] if len(sys.argv) > 5 else "pair34"
assert mode in (
    "pair34",
    "even28",
    "probe28",
    "probeodd",
    "trim96",
    "place108",
    "trim108",
    "probeboth",
    "probetight",
    "probe8",
    "witness",
    "integral",
    "adaptive",
)
adaptive = mode == "adaptive"
release = adaptive and "--free768" in sys.argv
opposite = adaptive and "--opposite" in sys.argv
narrow = adaptive and "--small486" in sys.argv
at162 = None
if adaptive:
    if "--at162" in sys.argv:
        at162 = sys.argv[sys.argv.index("--at162") + 1]
        assert release and at162 in ("0", "3", "5", "small")
    from trim162.adaptive import pools, separate

    reserve, fast, fix, sharpen = map(int, sys.argv[7:11])
    assert reserve in (0, 162, 486) and fast in (0, 1) and sharpen in (0, 1)
eighths = adaptive or mode in ("probe8", "witness", "integral")
q112 = 2 * (1 - side)
both = eighths or mode in ("trim108", "probeboth", "probetight")
trim = mode == "trim96" or both
original_even28 = mode in ("even28", "probe28", "place108", "trim96", "trim108")
if original_even28:
    assert side == 0
cold = False
if mode == "place108":
    z108 = int(sys.argv[6])
    assert z108 in (0, 1)
if mode == "trim96":
    r = int(sys.argv[6])
    assert r in (0, 4, 10, 12, 16, 18)
if both:
    r, t108 = map(int, sys.argv[6].split("_"))
    assert r in (27, 11) and t108 in (3, 23)
    # This first proposal used pre-removal prices. Its exact replays
    # both use the sharper bounds on the selected subsets.
    cold = mode == "trim108" and (r, t108) == (27, 3)
if mode == "pair34":
    from choice389 import prices
else:
    from high389 import prices
from priorities import screen
from priorities.screen import Fast, T, S, rem, hi, np, lib, rows, jf

screen.K, screen.E = prices.table(update, screen)
head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: 10, 72: 34 if mode == "pair34" else 6}


if adaptive and "--wide38" in sys.argv:
    assert side == 1 and at162 == "3"
    head[36] = 0


def relabel(x):
    y = (x + 1) % 144
    if y % 2 and y % 3 != 2:
        y = (y + 64 * (1 - 2 * (y % 3))) % 144
    return y


old = rows.Domain(
    sorted(relabel(x) for x in range(144) if all(x % m != r for m, r in head.items())),
    4,
    2,
)
g = rows.enumerate_labels()
for m in (36, 72):
    del g[0][0][m]
U = old
if both:
    for m in (96, 108):
        del g[0][0][m]
    U = rows.Domain(
        [x for x in range(864) if x % 144 in old and x % 96 != r and x % 108 != t108],
        5,
        3,
    )
elif trim:
    del g[0][0][96]
    U = rows.Domain([x for x in range(288) if x % 144 in old and x % 96 != r], 5, 2)


if eighths:
    # Only for diagnostics. Select concrete residues greedily on the
    # transformed grid. This represents one possible extra restriction.
    for m, z in ((192, 5 if side == 0 else 3), (256, 3), (768, 5)):
        if m == 768 and release:
            continue
        choices = (
            range(z // 3, m, 2)
            if m % 3
            else range(next(h for h in range(6) if 3 * (h % 2) + h % 3 == z), m, 6)
        )
        D = rows.Domain([x for x in range(6912) if x % (2**U.I * 3**U.J) in U], 8, 3)
        hits = defaultdict(int)
        for x in D:
            hits[x % m] += 1
        val = max(choices, key=lambda a: hits[a])
        print("reserve", m, val, hits[val])
        del g[0][0][m]
        U = rows.Domain([x for x in D if x % m != val], 8, 3)


if adaptive and reserve:
    # In a large region each of these reservations is a whole ternary row.
    setU = set(U)
    head = {162: 4}
    if at162 is not None:
        assert reserve == 162 and at162 != "small"
        if at162 == "0":
            head[162] = 0
        else:
            from collections import Counter

            hits = Counter(x % 162 for x in setU if 3 * (x % 2) + x % 3 == int(at162))
            head[162] = max(hits, key=hits.get)
            print("chosen", at162, head[162], hits[head[162]])
    if reserve == 486:
        head[486] = 0 if opposite else 58
    J = 4 if reserve == 162 else 5
    for m in head:
        del g[0][0][m]
    U = rows.Domain(
        [
            x
            for x in range(256 * 3**J)
            if x % 6912 in setU and all(x % m != v for m, v in head.items())
        ],
        8,
        J,
    )


def slots(level):
    if eighths and level == 4:
        return [0, 1, 2, 3, q112 + 4]
    if level == 2:
        return [0, 1]
    return [0, 1, 2, 3] if trim else [0, 1, 2 + side]


def coords(m):
    cap = 4 if eighths else 3
    if type(m) != int:
        return cap
    return min((m & -m).bit_length() - 1, cap)


def member(code, level):
    if level == 1:
        return 0
    if eighths and level >= 3:
        return code if level >= 4 and code in slots(4) else code % 4
    return code if level >= 3 and (code in slots(3)) else code % 2


def indices(level, arm, depth):
    return [
        u
        for u in slots(depth)
        if any(
            member(h, level) == arm and member(h, depth) == u
            for h in range(8 if eighths else 4)
        )
    ]


def base(i):
    return i - 8 * T[i][1]


def subidx(z, i):
    return z if T[i][1] else 0


def new_domain(level, u):
    def part(X):
        return rows.Domain(
            [x for x in X if (x // 2) % (1 << (level - 1)) == u], X.I, X.J
        )

    checker = jf.FastCheck(part(U), g)
    if trim and (not both or cold or level > 1):
        checker.V = jf.FastCheck(part(old), g).V
    return checker


domains = {(l, u): new_domain(l, u) for l in (1, 2, 3) for u in range(1 << (l - 1))}


if adaptive and sharpen:
    from trim162.refine import refine

    obj = domains[1, 0]
    for z in [3, 5]:
        obj.f[z] = refine(rows, obj, z)

if eighths:
    for u in (q112, q112 + 4):
        domains[4, u] = new_domain(4, u)


def positions():
    for z in (0, 1, 3, 5):
        yield (z, 1, 0)
        if z > 1:
            continue
        for u in [0, 1]:
            yield (z, 2, u)
        for u in (range(4) if trim else (side, side + 2)):
            yield (z, 3, u)
        if eighths:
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
        if adaptive:
            return separate(self, pos, x, o, caps[pos[0] < 2], fast)
        cand = []
        for c in caps[pos[0] < 2]:
            r, b = self.low(pos, c)
            fee = sum(v * self.x[j] for j, v in r.items()) - b
            if fee > 0:
                continue
            val = fee + x @ self.evaluate(pos, c, o)
            if val < -1e-6:
                cand.append((val, c))
        for val, c in sorted(cand)[:4]:
            self.add(pos, c, o)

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
if mode in ("witness", "integral"):
    for axis in ("primal", "dual"):
        a.opt.setOptionValue(axis + "_feasibility_tolerance", 1e-9)
if original_even28:
    a.force(28, 3)
else:
    a.force(28, 0, 0)
a.force(40, 0, side)
trial = {30: 0, 42: 1, 22: 0, 60: 0, 66: 1, 70: 0, 88: 0}
if mode == "even28":
    trial = {30: 0, 42: 1, 22: 0, 66: 1, 60: 1}
if trim and original_even28:
    trial = {30: 0, 42: 1, 22: 0, 66: 1, 60: 0}
if mode == "place108":
    trial = {30: 0, 42: 1, 22: 0, 66: 1, 60: 0, 108: z108}
a.fix(trial)
if mode == "probetight" or eighths:
    # Follow the largest assignments from the two probeodd runs.
    assert (r, t108) == ((27, 23) if side == 0 else (11, 3))
    a.force(60, 0, 1 - side)
    a.force(88, 0, 2 * (1 - side))
    a.force(100, 0, side)
    a.force(112, 0, 2 * (1 - side))
    if not eighths:
        a.fix({192: 5 if side == 0 else 3, 256: 3, 768: 5})
print("start", side, trial, sum(screen.K), len(a.keys), len(a.vars))
for pos in a.pos:
    o = np.arange(len(a.set), dtype=np.int32)
    for c in common:
        a.add(pos, c, o)
if mode == "place108":
    for k in json.load(gzip.open(here.parent / "trim96" / "orders.json.gz")):
        a.add(
            tuple(k[1:4]),
            tuple(k[4:7]),
            np.array([a.ids[m] for m in k[7]], dtype=np.int32),
        )
if both and not cold and not release:
    seeds = json.load(gzip.open(here.parent / "trim96" / "cert.json.gz"))
    for code in ("0", "4", "10", "12", "16", "18"):
        for k, t in seeds[code]:
            if k[0] == "p":
                a.add(
                    tuple(k[1:4]),
                    tuple(k[4:7]),
                    np.array([a.ids[m] for m in k[7]], dtype=np.int32),
                )
if mode == "integral" or (adaptive and fix):
    points = json.load(gzip.open(here.parent / "barrier389" / "fractional.json.gz"))[
        str(side)
    ][0]
    for m, vs in points:
        if type(m) == list:
            m = tuple(m)
        if adaptive and (type(m) != int or m > fix or m not in a.lv):
            continue
        code = max(vs, key=lambda k: k[1])[0]
        specific = m % 3 == 0 if type(m) == int else bool(m[0])
        z = 3 * (code % 2) + (code % 3 if specific else 0)
        a.force(m, z, member(code // 2 % 8, coords(m)) if (m, z) in a.assign else None)
if narrow:
    assert reserve == 162
    for z in [0, 1]:
        a.opt.changeColBounds(a.lv[486][z], 0.0, 0.0)
if release:
    seeds = ["side0.json.gz", "side1.json.gz"]
    if at162 is not None:
        seeds.extend(f"fr{k}.gz" for k in range(4))
    for seed in seeds:
        for k, t in json.load(gzip.open(here.parent / "trim162" / seed)):
            if k[0] == "p" and tuple(k[1:4]) in a.pos:
                a.add(
                    tuple(k[1:4]),
                    tuple(k[4:7]),
                    np.array([a.ids[m] for m in k[7]], dtype=np.int32),
                )
                pools[tuple(k[1:4])].append(tuple(k[4:7]))
elif adaptive and fast:
    for k, t in json.load(gzip.open(here.parent / "trim162" / f"seed{side}.json.gz")):
        if k[0] == "p":
            a.add(
                tuple(k[1:4]),
                tuple(k[4:7]),
                np.array([a.ids[m] for m in k[7]], dtype=np.int32),
            )
            pools[tuple(k[1:4])].append(tuple(k[4:7]))
if at162 == "small":
    assert not reserve
    for z in [0, 1]:
        a.opt.changeColBounds(a.lv[162][z], 0.0, 0.0)
start = time.time()
limit = {
    "adaptive": 24 if at162 in ("3", "5") and (side, at162) != (0, "3") else 60,
    "probe8": 35,
    "witness": 35,
    "probe28": 90,
    "probeodd": 46,
    "probeboth": 35,
    "probetight": 35,
}.get(mode, 105)
for it in range(limit):
    before = len(a.keys)
    v = a.primal()
    print(it, before, v, round(time.time() - start, 2), flush=True)
    if mode == "witness" and it == 34:
        from barrier389.extract import save

        save(a, out, member, coords, subidx)
        raise SystemExit(0)
    if v > (0.001 if adaptive and fast and not release else 5.0e-5):
        break
    for pos in a.pos:
        a.sep(pos)
    if before == len(a.keys):
        if mode == "integral":
            from barrier389.extract import save

            save(a, out, member, coords, subidx)
            raise SystemExit(0)
        break
if mode == "witness":
    raise SystemExit("Stopped before iteration 34")
if mode.startswith("probe"):
    print("diagnostic", mode, side, it, v)
    for m in (60, 88, 96, 100, 108, 112, 192, 256, 768):
        if m not in a.lv:
            continue
        print(
            m,
            "place",
            [
                (z, round(float(a.x[j]), 6))
                for z, j in a.lv[m].items()
                if a.x[j] > 1.0e-6
            ],
            "binary",
            [
                (h, round(float(a.x[j]), 6))
                for h, j in a.assign.get((m, 0), {}).items()
                if a.x[j] > 1.0e-6
            ],
        )
    raise SystemExit(0)
if v <= 5.0e-5:
    if at162 is not None:
        print("diagnostic", side, at162, it, v)
        raise SystemExit(0)
    raise SystemExit("No positive proposal")
with gzip.open(out, "wt") as f:
    json.dump(a.dump(), f, default=int)
