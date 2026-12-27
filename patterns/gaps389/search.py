"""Optional floating search for the auxiliary 280 classes. See generate.sh."""

import copy, json, gzip, itertools, math, time, sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
out = Path(sys.argv[2]).resolve()
update = Path(sys.argv[3]).resolve()
from priorities import screen
from choice389 import prices
from priorities.screen import Fast, T, S, rem, np, rows, jf


def relabel(x):
    y = (x + 1) % 144
    if y % 2 and y % 3 != 2:
        t = 1 - 2 * (y % 3)
        y = (y + 64 * t) % 144
    return y


base = lambda i: i - 8 * T[i][1]


class Full(Fast):

    def __init__(self):
        super().__init__(U, g)
        self.live = [0, 1, 3, 5]
        for m, d in self.lv.items():
            if 2 in d:
                self.opt.changeColBounds(d[2], 0.0, 0.0)
        self.opt.setOptionValue("simplex_dual_edge_weight_strategy", 2)
        self.opt.setOptionValue("primal_feasibility_tolerance", 1e-07)
        self.opt.setOptionValue("dual_feasibility_tolerance", 1e-07)
        self.rm = list(rem)
        self.rmidx = {z: [self.index[z][m] for m in self.rm] for z in self.live}
        self.pu = {z: [self.index[z][m] for m in C.V] for z in self.live}
        self.basep = {
            z: np.asarray([1000 * u[z] / S for u in C.V.values()]) for z in self.live
        }
        self.cap0 = sorted(
            set(
                itertools.product(
                    [200, 248, 400, 449],
                    [143, 163, 286, 306],
                    [91, 182, 196, 273, 286],
                )
            )
        )
        if deep:
            self.cap0 = list(
                itertools.product(
                    [0, 200, 248, 400, 449, 600],
                    [0, 143, 163, 286, 306],
                    [0, 91, 99, 182, 196, 273, 286],
                )
            )
        self.rms = {
            c: np.array(
                [
                    1000
                    * float(v)
                    * math.prod(
                        (
                            1000 / (1000 - x)
                            for p, x in zip((5, 7, 11), c)
                            if m[1] % p == 0
                        )
                    )
                    for m, v in rem.items()
                ]
            )
            for c in self.cap0
        }
        self.tbl = np.array(
            [
                [
                    float(
                        rows.ratio(5, i, c) * rows.ratio(7, j, d) * rows.ratio(11, k, e)
                    )
                    for _, _, c, d, e in T
                ]
                for i, j, k in self.cap0
            ]
        )
        self.fs = {
            z: np.array([float(w) for w in rows.tailweights(C.f[z], 0, 0, 0)])
            for z in self.live
        }

    def add(self, z, c, o):
        key = ("p", z, 2, *c, 5, 0, tuple((self.set[k] for k in o)))
        if key in self.bank:
            return False
        self.bank.add(key)
        row, minval = self.lowbase(z, *c)
        r = row.copy()
        q = self.eval((z, *c, 5, 0), o)
        r.update(zip(self.mcols[z], q))
        self.con(key, r, lower=minval)
        return True

    def sep(self, z):
        x = self.x[self.mcols[z]]
        o = np.argsort(-x, kind="stable").astype(np.int32)
        h = np.array(
            [
                self.x[self.cs[z // 3][base(i)]] * self.r0[i]
                + (self.x[self.ys[z][i]] if i in self.ps else 0.0)
                for i in range(96)
            ]
        )
        pv = self.x[self.pu[z]] @ self.basep[z] + self.x[0] - 1000 * C.ms[z] / C.mod
        costs = self.tbl @ (self.fs[z] * h) + pv
        r = self.x[self.rmidx[z]]
        cand = []
        for c, h in zip(self.cap0, costs):
            fee = h + float(r @ self.rms[c])
            if fee > 0 or (not deep and z < 2 and c[-1] < 273):
                continue
            q = self.eval((z, *c, 5, 0), o)
            price = fee + float(x @ q)
            if price < -1e-06:
                cand.append((price, c))
        for cost, c in sorted(cand)[:6]:
            self.add(z, c, o)

    def dump(self):
        ans = []
        for key, v in zip(self.keys, self.dual):
            if key[0] in ("p", "H") and abs(v) > 1e-13:
                if key[0] == "H":
                    v *= min((self.mu[i] for i, sgn in C.forms[key[2]]))
                if round(v * 10**14) > 0:
                    ans.append((key, round(v * 100000000000000.0)))
        return ans


def search(i, j, trial=None):
    global C, U, g
    g = copy.deepcopy(template)
    head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: i, 72: j}
    for m in (36, 72):
        if head[m] is None:
            del head[m]
        else:
            g[0][0].pop(m, None)
    points = [x for x in range(144) if all(x % m != r for m, r in head.items())]
    U = rows.Domain(sorted(map(relabel, points)), 4, 2)
    for m in synthetic:
        g[2][0][m] = g[2][0][label]
    C = jf.FastCheck(U, g)
    a = Full()
    a.fix({28: 3, 40: 3, **dict.fromkeys(synthetic, 0)})
    for m in omit:
        a.opt.changeColBounds(a.lv[m][3], 0.0, 0.0)
        a.opt.changeRowBounds(a.keys.index(("L", m)), 0.0, 0.0)
    for z in a.live:
        o = np.arange(len(a.set), dtype=np.int32)
        for c in [
            (0, 0, 0),
            (248, 306, 286),
            (400, 163, 286),
            (200, 143, 182),
            (449, 306, 273),
            (600, 143, 91),
            (0, 143, 91),
        ]:
            a.add(z, c, o)
    forest = {}
    levels = (30, 42, 22, 66, 60, 70, 88)

    def walk(prefix):
        for k in range(90 if deep else 35):
            before = len(a.keys)
            v = a.primal()
            if v > 5.0e-5:
                break
            if (k >= (28 if deep else 9) and v < -0.55) or (
                k >= (45 if deep else 17) and v < -0.16
            ):
                break
            for z in a.live:
                a.sep(z)
            if before == len(a.keys):
                break
        print(i, j, prefix, k, v, flush=True)
        if v > 5.0e-5:
            forest[prefix] = a.dump()
            return
        if len(prefix) >= maxdepth:
            forest[prefix] = []
            return
        m = levels[len(prefix)]
        options = a.live if m % 3 == 0 else (0, 3)
        if not prefix and i % 2 == 0 and j is not None and j % 2 == 0:
            options = [0, 3, 5]
        for z in options:
            col = a.lv[m][z]
            a.opt.changeColBounds(col, 1.0, 1.0)
            walk(prefix + str(z))
            a.opt.changeColBounds(col, 0.0, 1.0)

    a.fix(dict(zip(levels, map(int, trial))))
    walk(trial)
    return forest


screen.K, screen.E = prices.table(update, screen)
template = rows.enumerate_labels()
deep, n, drop, maxdepth = map(int, sys.argv[3:7])
label = 280
assert n in (1, 2) and drop in (0, 28, 40, 68)
synthetic = [1000001 + 3 * x for x in range(n)]
omit = [drop] if drop else []
if drop == 68:
    omit = [28, 40]
for pair in sys.argv[7:]:
    i, j, *path = pair.split("-")
    i = int(i)
    j = None if j == "x" else int(j)
    data = search(i, j, path[0] if path else "")
    print(
        pair, "leaves", len(data), "empty", [k for k in data if not data[k]], flush=True
    )
    with gzip.open(str(out) + pair + ".gz", "wt") as f:
        json.dump(data, f, default=int, separators=(",", ":"))
