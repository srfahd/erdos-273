"""Optional search for root certificates. Use a fresh output directory."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "priorities"))
out = Path(sys.argv.pop(2)).resolve()
out.mkdir(exist_ok=True)
from screen import *
from pathlib import Path
import gzip

start = time.time()


class Hunt(Root):
    def prep(self):
        for z in self.Za:
            for a in self.params[z]:
                self.addlow(a, self.set)
        self.used = set()
        self.ts = 0

    def more(self, iters):
        for j in range(iters + 1):
            val = self.primal()
            if j == iters or val > 2e-4:
                break
            n = self.highsep()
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
            self.ts += 1
        return val

    def dump(self, name):
        cert = []
        for k, v in zip(self.keys, self.dual):
            if k[0] not in ["H", "W", "p"] or abs(v) < 1e-10:
                continue
            if k[0] == "H":
                v *= min(self.mu[i] for i, sig in self.X.forms[k[2]])
            cert.append((k, round(v * 10**13)))
        with gzip.open(out / (name + ".json.gz"), "wt") as f:
            json.dump(cert, f, default=int)

    def run(self, check):
        for m, z in check.items():
            self.opt.changeColBounds(self.lv[m][z], 1.0, 1.0)
        val = self.more(8)
        name = "_".join(str(m) + "z" + str(z) for m, z in check.items())
        print(
            name,
            round(val, 6),
            len(self.keys),
            round(time.time() - start, 1),
            flush=True,
        )
        if val > 0:
            self.dump(name)
        for m, z in check.items():
            self.opt.changeColBounds(self.lv[m][z], 0.0, 1.0)
        return val


def run(row):
    h = Hunt(row)
    h.prep()
    for m in [22, 28, 30, 40, 42, 36, 60]:
        h.run({m: 5 if m % 3 == 0 else 3})
    for labels in ([22, 36, 42, 66, 72], [88, 96, 100, 108, 112, 126, 150, 162, 180]):
        h = Hunt(row)
        h.prep()
        for m in labels:
            k = h.keys.index(("L", m))
            h.opt.changeRowBounds(k, 0.0, 0.0)
            v = h.more(10)
            print("absent", m, round(v, 5), flush=True)
            if v > 0:
                h.dump(f"{m}z6")
            h.opt.changeRowBounds(k, 1.0, 1.0)
    h.fix({42: 5})
    if h.more(35) > 0:
        h.dump("42z5")


if __name__ == "__main__":
    row = {k: int(v) for k, v in next(csv.DictReader(open("cases.csv"))).items()}
    assert row["once"] == 339
    run(row)
