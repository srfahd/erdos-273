"""Optional floating-point search. Arguments are NOTE25, an output path and the update directory."""

import json, gzip, itertools, math, time, sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
out = Path(sys.argv[2]).resolve()
update = Path(sys.argv[3]).resolve()
from priorities import screen
from choice389 import prices
from priorities.screen import Fast, T, S, rem, np, rows, jf

g = rows.enumerate_labels()
for m in (36, 72):
    del g[0][0][m]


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
                    [0, 200, 248, 400, 449, 600],
                    [0, 143, 163, 286, 306],
                    [0, 91, 99, 182, 196, 273, 286],
                )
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
            if fee > 0:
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
    global C, U
    head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: i, 72: j}
    points = [x for x in range(144) if all(x % m != r for m, r in head.items())]
    U = rows.Domain(sorted(map(relabel, points)), 4, 2)
    C = jf.FastCheck(U, g)
    a = Full()
    a.fix(trial or {28: 3, 40: 3})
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
    if trial:
        for iteration in range(81):
            before = len(a.keys)
            v = a.primal()
            if iteration in (0, 10, 20, 40, 80) or v > 0:
                print(
                    "trial",
                    trial,
                    "iteration",
                    iteration,
                    "rows",
                    before,
                    "objective",
                    v / 1000,
                    flush=True,
                )
            if v > 0 or iteration == 80:
                break
            for z in a.live:
                a.sep(z)
            if before == len(a.keys):
                print("no new row", iteration, "objective", v / 1000, flush=True)
                break
        return
    if (i, j) == (10, 3):
        for k in range(80):
            v = a.primal()
            print(i, j, "free", k, v, flush=True)
            if v > 5e-05:
                return {"all": a.dump()}
            for z in a.live:
                a.sep(z)
        raise RuntimeError("No certificate at (10,3)")
    forest = {}
    t0 = time.time()
    for z in ([0, 1, 3, 5] if j % 2 else [0, 3, 5]):
        col = a.lv[30][z]
        a.opt.changeColBounds(col, 1.0, 1.0)
        for k in range(80):
            before = len(a.keys)
            v = a.primal()
            print(i, j, z, k, v, len(a.keys), round(time.time() - t0, 2), flush=True)
            if v > 5e-05:
                forest[z] = a.dump()
                break
            for r in a.live:
                a.sep(r)
            if before == len(a.keys):
                break
        if z not in forest:
            raise RuntimeError(f"No certificate for {i}, {j}, {z}")
        a.opt.changeColBounds(col, 0.0, 1.0)
    return forest


original = [(6, 10), (6, 66), (10, 34), (10, 6), (10, 3)]
extended = [(6, 3), (6, 22), (6, 30)]
if "--probe" in sys.argv:
    screen.K, screen.E = prices.table(update, screen)
    for x, y in ((0, 0), (3, 0), (0, 3)):
        search(6, 10, {22: 0, 28: x, 40: y, 30: 0, 42: 1})
    sys.exit(0)

trees = {}
for i, j in original + extended:
    if (i, j) == extended[0]:
        screen.K, screen.E = prices.table(update, screen)
    trees[f"{i}-{j}"] = search(i, j)
with gzip.open(out, "wt") as f:
    json.dump(trees, f, separators=(",", ":"), default=int)
