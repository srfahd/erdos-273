"""Optional floating-point search for intersections of 40 with 16.
Usage: search.py NOTE25 /path/to/new.json.gz. Results may vary by platform.
"""

import json, gzip, sys
from pathlib import Path
from collections import defaultdict

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from adaptive339.search import Search as Parent, cert, out
from priorities.screen import Walk, T, rows, np


class Search(Parent):
    def __init__(self, mode, limit):

        self.mode = mode
        self.limit = limit
        self.head = {4: 1, 6: 1, 12: 3, 16: 2, 18: 5, 36: mode[0], 72: mode[1]}
        g = rows.enumerate_labels()
        t = g[1][0][40]
        assert t[0] == 3
        g[1][0][40] = (4, *t[1:])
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

    def run(self):
        self.init()
        value = self.more(42)
        print(self.mode, self.limit, value)
        assert value > 0.00005
        return cert(self)


if __name__ == "__main__":
    cases = [(0, 11), (11, 0), (11, 2), (11, 35)]
    data = {str(m): {z: Search(m, z).run() for z in (0, 3)} for m in cases}
    with gzip.open(out, "wt") as stream:
        json.dump(data, stream, separators=(",", ":"))
