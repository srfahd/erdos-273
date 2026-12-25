"""Optional floating-point search for all three even-even profiles.
Usage: search.py NOTE25 /path/to/new.json.gz. Results may vary by platform.
"""

import json, gzip, sys, time
from pathlib import Path
from collections import defaultdict

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from adaptive339.search import Search as Parent, cert, start, out
from priorities.screen import Walk, T, rows, np


class Search(Parent):
    branch_depth = 5

    def __init__(self, mode, limit):

        self.mode = mode
        self.limit = limit
        self.head = {4: 1, 6: 1, 12: 3, 16: 2, 18: 5, 36: 0, 72: mode}
        g = rows.enumerate_labels()
        for m in (36, 72):
            del g[0][0][m]
        U = [x for x in range(144) if all(x % m != b for m, b in self.head.items())]
        Walk.__init__(self, U, g, False, 1000.0, {10: 0})
        self.Za = [0, 1, 2, 5]
        for m in self.labels:
            if len(self.lv[m]) > 2:
                self.opt.changeColBounds(self.lv[m][3], 0.0, 0.0)
        self.opt.setOptionValue("simplex_dual_edge_weight_strategy", 2)
        A, B, *_ = np.max(self.dep[5], axis=0)
        self.low_idx = np.array([[a, b] for a in range(1, A + 1) for b in range(B + 1)])
        self.hi_idx = np.array([[a, b] for a, b, *_ in T])

        self.f = {10: 0, 22: 0, 28: 0, 40: 0, 88: limit}
        self.fix(self.f)
        for m in (30, 42, 60):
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

    def fastsep(self, z, args, U=2, refine=False):
        # Include the released joint discount in the pricing diagnostic.
        gap = self.x[0]
        if z < 3:
            self.x[0] += self.x[self.st[z]] - self.loss[z]
        try:
            return super().fastsep(z, args, U, refine)
        finally:
            self.x[0] = gap

    def opts(self, m, path):
        zs = [0, 1, 2] if m in (30, 42, 60) else [0, 1, 2, 5]
        for j in zs:
            same = {
                k
                for k in zs
                if k >= 0 and k // 3 == j // 3 and self.X.tags[k] == self.X.tags[j]
            }
            existing = set(path.values())
            if j in existing or j == min(same - existing):
                yield j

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
            "branch",
            self.mode,
            self.limit,
            self.total,
            path,
            round(float(val), 6),
            round(time.time() - start, 1),
            len(self.keys),
            frac[:8] if val < 0 else "",
            flush=True,
        )
        if val > 0.00005:
            return cert(self)
        if len(path) >= self.branch_depth or self.total > 65:
            self.opened += 1
            return "open"
        candidates = [
            m for m in [30, 42, 60, 66, 96, 150, 108, 126, 162, 192] if m not in path
        ]
        m = next((m for m in candidates if any(m == k for k, v in frac)), candidates[0])
        r = {}
        for z in self.opts(m, path):
            self.opt.changeColBounds(self.lv[m][z], 1.0, 1.0)
            r[z] = self.branch({**path, m: z}, 8 if len(path) < 2 else 4)
            self.opt.changeColBounds(self.lv[m][z], 0.0, 1.0)
        return [m, r]


def build(mode, z):
    a = Search(mode, z)
    a.init()
    root = a.branch({}, 36)

    def refine(node, path):
        if node == "open":
            b = Search(mode, z)
            b.init()
            b.fix(path)
            for _ in range(10):
                if b.more(10) > 0.00005:
                    return cert(b)
            raise RuntimeError(f"No certificate for {mode}, {z}, {path}")
        if len(node) == 3:
            return node
        m, ch = node
        return [m, {j: refine(child, {**path, m: j}) for j, child in ch.items()}]

    return refine(root, {})


if __name__ == "__main__":
    data = {m: {z: build(m, z) for z in (0, 3)} for m in (4, 6, 54)}
    with gzip.open(out, "wt") as stream:
        json.dump(data, stream, separators=(",", ":"))
