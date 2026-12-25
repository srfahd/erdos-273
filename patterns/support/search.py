"""Optional optimization. Run with NOTE25 OUTDIR and either num or period."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "case339"))
from hunt import *
import screen

sys.argv.insert(1, str(src))
import check
from check import table, cap, rest, root

sys.argv.pop(1)
os.chdir(src)
Z = rows.read_bank(root / "note7" / "walls.txt")
assert Z == W[:13]
screen.W = Z
screen.G = [0] * 13


class Support(Hunt):
    def prep(self):
        super().prep()
        # Active stages whose largest prime is in 13..8200, plus an allowance above.
        q = self.opt
        self.cols = np.arange(
            len(self.vars), len(self.vars) + len(table) + 1, dtype=np.int32
        )
        q.addVars(
            len(self.cols),
            np.zeros(len(self.cols)),
            np.array([1.0] * len(table) + [1000.0]),
        )
        self.gidx = self.cols[-1]
        q.changeColBounds(0, 0.0, 0.0)
        q.changeColCost(0, 0.0)
        q.changeColsCost(len(self.cols), self.cols, np.ones(len(self.cols)))
        self.lower = np.array([k for p, k, e, g in table], dtype=float) * 1000 / S
        self.rebate = (
            np.array([g or [0] * 13 for p, k, e, g in table], dtype=float) * 1000 / S
        )
        for i in range(96):
            a = self.keys.index(("T", i))
            q.changeRowBounds(a, -hi.kHighsInf, 0.0)
            for k, r in zip(self.cols, self.lower[:, i]):
                if r:
                    q.changeCoeff(a, k, -r)
        a = self.keys.index("E")
        q.changeRowBounds(a, -hi.kHighsInf, 1000 * rest / S)
        for k, (_, _, e, _) in zip(self.cols, table):
            if e:
                q.changeCoeff(a, k, -1000 * e / S)
        q.changeCoeff(a, self.gidx, -1000 * cap / S)

    def high(self, h, perm=tuple(range(6))):
        if not super().high(h, perm):
            return False
        a = len(self.keys) - 1
        self.opt.changeRowBounds(a, -hi.kHighsInf, 0.0)
        for k, r in zip(self.cols, -self.lower @ self.extra[h] + self.rebate[:, h]):
            if r:
                self.opt.changeCoeff(a, k, r)
        return True

    def highsep(self):
        inc = self.x[self.cols[:-1]]
        self.basevals = self.extra @ (inc @ self.lower) - inc @ self.rebate
        return super().highsep()

    def run8(self, iters):
        self.prep()
        for j in range(iters + 1):
            self.primal()
            print(
                "pass",
                j,
                "num",
                round(sum(self.x[self.cols]), 5),
                "far",
                round(self.x[self.gidx], 3),
                "sec",
                round(time.time() - start, 1),
                len(self.keys),
                flush=True,
            )
            if j == iters:
                break
            self.highsep()
            if j == 0:
                self.acc = self.x.copy()
            self.acc = 0.55 * self.acc + 0.45 * self.x
            for z in self.Za:
                self.raw(z, 10, 3, None, self.params[z])
                if j % 3 == 2:
                    a = np.argsort(-self.acc[self.mcols[z]], kind="stable").astype(
                        np.int32
                    )
                    self.raw(z, 10, 3, a, self.params[z])
        self.dump("support" + sys.argv[1])


class Goal(Support):
    def prep(self):
        super().prep()
        cost = lambda p: {"period": math.log2(p) / 6, "num": 1}[mode]
        self.opt.changeColsCost(
            len(self.cols),
            self.cols,
            np.array([cost(p) for p, k, e, g in table] + [cost(8201)]),
        )

    def dump(self, name):
        super().dump(mode + "plain")


mode = sys.argv[1]
assert mode in ("num", "period")
case = next(csv.DictReader(open("cases.csv")))
h = Goal({k: int(v) for k, v in case.items()})
h.run8(60)
