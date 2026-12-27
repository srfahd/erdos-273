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


def profile(i, j):
    global C, U
    head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: i, 72: j}
    points = [x for x in range(144) if all(x % m != r for m, r in head.items())]
    U = rows.Domain(sorted(map(relabel, points)), 4, 2)
    C = jf.FastCheck(U, g)


class Meet(Full):
    def __init__(self, f, omit):
        super().__init__()
        self.fix(f)
        self.omit = omit
        for z in self.live:
            o = np.arange(len(self.set), dtype=np.int32)
            for c in [
                (0, 0, 0),
                (248, 306, 286),
                (400, 163, 286),
                (200, 143, 182),
                (449, 306, 273),
                (600, 143, 91),
                (0, 143, 91),
            ]:
                self.add(z, c, o)

    def eval(self, param, o):
        v = super().eval(param, o)
        for m, where in self.omit:
            if param[0] in where:
                v[self.ids[m]] = 0
        return v

    def solve(self, f, loops):
        cols = []
        for m, z in f.items():
            col = self.lv[m][z]
            cols.append(col)
            self.opt.changeColBounds(col, 1.0, 1.0)
        for k in range(loops):
            old = len(self.keys)
            v = self.primal()
            if v > 1e-5:
                break
            for z in self.live:
                self.sep(z)
            if old == len(self.keys):
                break
        print(f, round(v, 8), k, len(self.keys), flush=True)
        cert = self.dump() if v > 0 else None
        for col in cols:
            self.opt.changeColBounds(col, 0.0, 1.0)
        return v, cert


screen.K, screen.E = prices.table(update, screen)


def seed(a, forest, side):
    previous = set()
    for name, leaves in forest.items():
        if not name.endswith("-" + str(side)):
            continue
        for cert in leaves.values():
            for (tag, *args), val in cert:
                if tag == "p":
                    z, b, i, j, k, p, t, o = args
                    previous.add((z, i, j, k, tuple(o)))
    for z, i, j, k, o in sorted(previous):
        a.add(z, (i, j, k), np.array([a.ids[v] for v in o], np.int32))


def propose():
    # Earlier test orders may be reused at another pair. Its coefficients
    # are always recomputed on the new geometry.
    forest = {}
    for i, j, side in [
        (6, 10, 0),
        (6, 66, 0),
        (10, 34, 0),
        (10, 6, 0),
        (6, 3, 1),
        (10, 3, 0),
        (10, 3, 1),
        (6, 3, 0),
    ]:
        key = f"{i}-{j}-{side}"
        print(key, flush=True)
        if (i, j) == (10, 34):
            forest[key] = forest["6-10-0"]
            continue
        profile(i, j)
        a = Meet({28: 3, 40: 0, 30: side}, [(40, [side])])
        if i == 10 or (j == 3 and side == 0):
            seed(a, forest, side)
        leaves = {}

        def solve(path):
            fixed = dict(zip((22, 42, 66), map(int, path)))
            v, c = a.solve(fixed, 24)
            if v > 1e-6:
                leaves[path] = c
                return
            if len(path) == 3:
                raise RuntimeError("No candidate", key, path)
            for z in "03" if not path else "0135":
                solve(path + z)

        solve("")
        forest[key] = leaves
    with gzip.open(out, "wt") as h:
        json.dump(forest, h, separators=(",", ":"), default=int)


if __name__ == "__main__":
    propose()
