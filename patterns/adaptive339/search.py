"""Optional floating-point search for the opposite-parity 22 certificates.
Requires priorities/quick.so, NumPy, highspy and the external integer accelerator.
Run search.py NOTE25 /absolute/path/to/output.json.gz. The proof uses check.py only.
"""

import csv, math, sys, json, time, gzip
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
out = Path(sys.argv[2]).resolve()
from priorities.screen import Integral, Root, T, rows, rem, S, np, lib

start = time.time()
P = (96, 192, 768, 256)
Q = (162, 486)


class Search(Root):
    rate = Integral.rate

    def __init__(self, mode, limit):
        # 4 starts the tree, 5 restarts with a prescribed 42 and other labels.
        case = next(
            {k: int(v) for k, v in row.items()}
            for row in csv.DictReader(open("cases.csv"))
            if int(row["once"]) == 339
        )
        super().__init__(case)
        A, B, *_ = np.max(self.dep[5], axis=0)
        self.low_idx = np.array([[a, b] for a in range(1, A + 1) for b in range(B + 1)])
        self.hi_idx = np.array([[a, b] for a, b, *_ in T])
        self.f = {10: 0, 22: 3, 28: 0, 30: 0, 40: 0, 88: limit}
        if mode == 5:
            self.f[42] = 1
        self.fix(self.f)
        for m in (60,):
            self.opt.changeColBounds(self.lv[m][5], 0.0, 0.0)
        self.fwt = {
            z: np.array(rows.tailweights(self.X.f[z], 0, 0, 0), float) for z in self.Za
        }

        self.k1 = self.low_idx[:, 0]
        self.k2 = self.hi_idx[:, 0]
        self.two = {}
        for z in self.Za:
            for a in range(1, 4):
                mask = (
                    (self.k1 == a if a < 3 else self.k1 >= a)
                    if z < 3
                    else (self.k1 >= 1)
                )
                self.two[z, a] = self.wts[5, z] * mask
        self.bmark = np.array([0 if m in [28, 40, 88] else 1 for m in self.set])
        self.rates = {}
        self.record = defaultdict(set)
        self.opt.setOptionValue("primal_feasibility_tolerance", 1e-7)
        self.opt.setOptionValue("dual_feasibility_tolerance", 1e-7)

    def veval(self, param, args, wt):
        a1, a2, a3, *b = self.inp(*param)
        lib.price(a1, wt.ctypes.data, a3, args.ctypes.data, *b)
        return self.out

    def params0(self, z):
        a = []
        for i, j, k, p, t in {
            (248, 306, 286, 5, 0),
            (248, 306, 286, 5, 1),
            (449, 306, 286, 5, 0),
            (248, 163, 286, 5, 1),
            (449, 306, 273, 5, 0),
            (456, 329, 274, 5, 0),
            (248, 310, 275, 7, 0),
            (248, 309, 291, 5, 1),
            (0, 0, 0, 5, 0),
            (0, 0, 99, 5, 0),
            (248, 163, 182, 5, 0),
            (248, 306, 182, 5, 0),
        }:
            a.append((z, i, j, k, p, t, 0, 0))
        return sorted(set(a))

    @lru_cache(None)
    def highval(self, z, a, b, c, x, y):
        idx = self.k2
        out = np.array(
            [self.rate(a, b, c), self.rate(a, b + y, c), self.rate(a, b + y, c + x)]
        )
        return self.fwt[z] * out[np.minimum(idx, 3) - 1, np.arange(96) % 8]

    def cost(self, params, args):
        z, a, b, c, p, t, x, y = params
        if not x + y:
            return self.eval(params[:6], args)
        ans = self.veval(params[:6], args, self.two[z, 1]).copy()
        ans += self.veval((z, a, b + y, c, p, t), args, self.two[z, 2])
        ans += self.veval((z, a, b + y, c + x, p, t), args, self.two[z, 3])
        return ans

    @lru_cache(None)
    def twobase(self, z, a, b, c, x, y):
        row, need = self.lowbase(z, a, b + y, c + x)
        rr = row.copy()
        if z < 3:
            rr[self.st[z]] = 1.0
            need += self.loss[z]
        ww = self.highval(z, a, b, c, x, y)
        for h in self.ps:
            rr[self.ys[z][h]] = ww[h]
            rr[self.cs[z // 3][self.z0[h]]] = 0
        for h in self.ps:
            rr[self.cs[z // 3][self.z0[h]]] += self.r0[h] * ww[h]
        return rr, need

    def addtwo(self, params, args):
        z, a, b, c, p, t, x, y = params
        row, need = self.twobase(z, a, b, c, x, y)
        rr = row.copy()
        args = np.array(sorted(args, key=lambda k: self.bmark[k]), dtype=np.int32)
        rr.update(zip(self.mcols[z], self.cost(params, args)))
        self.con(("TWO", *params, tuple(self.set[k] for k in args)), rr, lower=need)
        self.record[z].add(tuple(params))

    def fastsep(self, z, args, U=2, refine=False):
        args = np.array(sorted(args, key=lambda k: self.bmark[k]), dtype=np.int32)
        totals = self.x[self.mcols[z]]
        hcost = np.zeros(96)
        for i in self.ps:
            hcost[i] = (
                self.x[self.ys[z][i]] + self.r0[i] * self.x[self.cs[z // 3][self.z0[i]]]
            )
        base = self.x[0] - self.X.ms[z] * self.units / self.X.mod
        base += sum(
            v[z] * self.units / S * self.x[self.index[z][m]]
            for m, v in self.X.V.items()
        )
        remain = [
            (float(v) * self.units * self.x[self.index[z][m]], m[1])
            for m, v in rem.items()
        ]
        scores = {}

        def price(pt):
            if pt in scores:
                return scores[pt]
            z, a, b, c, p, t, x, y = pt
            if (
                (x + y > 0 and p != 5)
                or x > 90
                or y > 142
                or min(a, b, c, x, y) < 0
                or b + y > 857
                or c + x > 909
                or a > 800
            ):
                return 1e9
            low = self.cost(pt, args) @ totals
            hi = self.highval(z, a, b, c, x, y) @ hcost
            rems = sum(
                v
                * math.prod(
                    1000.0 / (1000 - d)
                    for r, d in zip([5, 7, 11], [a, b + y, c + x])
                    if g % r == 0
                )
                for v, g in remain
            )
            scores[pt] = base + low + hi + rems
            return scores[pt]

        options = list(self.record[z])
        if z < 3:
            for i, j, k, p, t in [
                (248, 306, 286, 5, 0),
                (248, 306, 286, 5, 1),
                (449, 306, 286, 5, 0),
                (248, 163, 286, 5, 1),
                (456, 329, 274, 5, 0),
                (248, 310, 275, 5, 0),
                (248, 309, 291, 5, 1),
                (248, 310, 275, 5, 0),
                (248, 193, 300, 5, 1),
                (248, 163, 380, 5, 1),
                (248, 163, 286, 5, 0),
                (449, 306, 273, 5, 0),
            ]:
                for x, y in (
                    [(0, 0), (90, 0), (0, 142), (90, 142)]
                    if self.f[88] == 0
                    else [(0, 0), (0, 142)]
                ):
                    options.append((z, i, j - y, k - x, p, t, x, y))
        best = min(options, key=price)
        if refine and z < 3:
            for size in [35, 12, 4, 1]:
                for k in (
                    [1, 2, 3, 6, 7, 2, 3] if self.f[88] == 0 else [1, 2, 3, 7, 2, 3]
                ):
                    u = list(best)
                    for mult in [-3, -2, -1, 1, 2, 3]:
                        v = u.copy()
                        v[k] += mult * size
                        if price(tuple(v)) < price(best):
                            best = tuple(v)
        seen = set()
        for p0 in sorted(scores, key=scores.get):
            if scores[p0] >= -1e-5 or len(seen) >= U:
                break
            key = p0[4:]
            if key in seen:
                continue
            self.addtwo(p0, args)
            seen.add(key)
        return float(scores[best]), best

    def init(self):
        self.st = {}
        self.loss = {}
        for z in range(3):
            cost = {
                (m, n): self.units * 6.0 / (m * n * (3 if m == 256 else 1))
                for m in P
                for n in Q
            }
            self.loss[z] = sum(cost.values())
            self.st[z] = self.var(("disc", z))
            self.opt.addVar(0.0, self.loss[z])
            for mask in range(1, 1 << len(cost)):
                rr = defaultdict(float)
                rr[self.st[z]] = 1.0
                rhs = self.loss[z]
                for j, ((m, n), a) in enumerate(cost.items()):
                    if mask >> j & 1:
                        rr[self.index[z][m]] += a
                        rr[self.index[z][n]] += a
                        rhs += a
                self.con(("disc_c", z, mask), rr, upper=rhs)

        order = np.arange(len(self.set), dtype=np.int32)
        for z in self.Za:
            for a in self.params0(z):
                if not a[-1]:
                    self.addtwo(a, order)
        self.total = 0
        self.opened = 0

    def more(self, ite):
        for j in range(ite + 1):
            val = self.primal()
            if val > 0.00005 or j == ite:
                break
            h = self.highsep()
            if j == 0:
                self.acc = self.x.copy()
            self.acc = 0.55 * self.acc + 0.45 * self.x
            metrics = []
            for z in self.Za:
                args = np.argsort(-self.x[self.mcols[z]], kind="stable").astype(
                    np.int32
                )
                opts = self.fastsep(z, args, U=2, refine=(j >= 5 and j % 4 == 1))
                metrics.append(float(opts[0]))
                if j % 3 == 2:
                    args = np.argsort(-self.acc[self.mcols[z]], kind="stable").astype(
                        np.int32
                    )
                    self.fastsep(z, args)
            if j >= 6 and not h and min(metrics) >= -1e-5:
                break
        return val

    def branch(self, path, steps):
        self.total += 1
        val = self.more(steps)
        frac = [
            (
                m,
                {
                    z: round(float(self.x[h]), 3)
                    for z, h in self.lv[m].items()
                    if self.x[h] > 1e-5
                },
            )
            for m in self.labels
            if type(m) == int
            and m < 195
            and max(self.x[h] for h in self.lv[m].values()) < 0.99999
        ]
        print(
            "bran",
            self.total,
            len(self.keys),
            path,
            round(float(val), 6),
            frac if val < 0 else "",
            round(time.time() - start, 1),
            flush=True,
        )
        if val > 0.00005:
            return cert(self)
        if len(path) >= 5 or self.total > 65:
            self.opened += 1
            return "open"
        candidates = [
            m
            for m in [42, 60, 66, 72, 36, 96, 150, 108]
            if m not in path and m not in self.f
        ]
        if not candidates:
            return "open"
        m = (
            candidates[0]
            if not path
            else next(
                (m for m in candidates if any(m == k for k, v in frac)), candidates[0]
            )
        )
        r = {}
        for z in ([0, 1] if m == 42 else [0, 1, 2] if m == 60 else [0, 1, 2, 5]):
            self.opt.changeColBounds(self.lv[m][z], 1.0, 1.0)
            r[z] = self.branch({**path, m: z}, 9 if len(path) < 2 else 4)
            self.opt.changeColBounds(self.lv[m][z], 0.0, 1.0)
        return [m, r]


def cert(a):
    M = 10**14
    rows0 = []
    shape = []
    weights = []
    for k, v in zip(a.keys, a.dual):
        if abs(v) < 1e-10:
            continue
        if k[0] == "TWO":
            rows0.append(
                [
                    [*[int(i) for i in k[1:-1]], [int(a.ids[m]) for m in k[-1]]],
                    round(v * M),
                ]
            )
        if k[0] == "H":
            z, d = k[1:]
            sign = min(a.mu[i] for i, v in a.X.forms[d])
            shape.append([int(z), int(d), round(v * sign * M)])
        if k[0] == "W":
            h, perm = k[1:]
            weights.append([int(h), [int(x) for x in perm], round(-v * M)])
    return [
        [record for record in group if record[-1] > 0]
        for group in (rows0, shape, weights)
    ]


def finish(node, fix, refine):
    if fix.get(66) == 1 and fix.get(60) in (0, 2):
        return refine[fix[60]]
    if node == "open":
        raise RuntimeError(f"No certificate for {fix}")
    if len(node) == 3:
        return node
    m, sub = node
    return [m, {z: finish(v, {**fix, m: int(z)}, refine) for z, v in sub.items()}]


def build(z):
    a = Search(4, z)
    a.init()
    node = a.branch({}, 14)
    refine = {}
    for m in (0, 2):
        b = Search(5, z)
        b.init()
        b.fix({60: m, 66: 1})
        assert b.more(54) > 0
        refine[m] = cert(b)
    return finish(node, {}, refine)


if __name__ == "__main__":
    data = [build(z) for z in (0, 3)]
    with gzip.open(out, "wt") as stream:
        json.dump(data, stream, separators=(",", ":"))
