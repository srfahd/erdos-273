"""Optional floating-point search. Arguments are NOTE25, UPDATE and the output directory."""

import json, gzip, itertools, math, sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
folder = Path(sys.argv[3]).resolve()
folder.mkdir(parents=True, exist_ok=True)
update = Path(sys.argv[2]).resolve()
# The half model takes NOTE25 and UPDATE from the argument list.
from class28 import probe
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


def init(b=34):
    global C, U
    head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: 10, 72: b}
    points = [x for x in range(144) if all(x % m != r for m, r in head.items())]
    U = rows.Domain(sorted(map(relabel, points)), 4, 2)
    C = jf.FastCheck(U, g)
    lp = Full()
    lp.fix({28: 0, 40: 0})
    for z in lp.live:
        order = np.arange(len(lp.set), dtype=np.int32)
        for c in [
            (0, 0, 0),
            (248, 306, 286),
            (400, 163, 286),
            (200, 143, 182),
            (449, 306, 273),
            (600, 143, 91),
            (0, 143, 91),
        ]:
            lp.add(z, c, order)
    return lp


screen.K, screen.E = prices.table(update, screen)


def seed(lp, first):
    if first:
        paths = [
            Path(screen.__file__).resolve().parents[1] / name / "cert.json.gz"
            for name in ("class28", "slices389", "without28")
        ]
    else:
        paths = [folder / "one.gz", folder / "two.gz"]
    for path in paths:
        for key, cert in json.load(gzip.open(path)).items():
            # The original whole pass started before this optional half probe
            # had finished. It is only a seed for the final half pass.
            if not first and key == "01000-0":
                continue
            for record, v in cert:
                if record[0] != "p":
                    continue
                _, z, s, i, j, k, p, t, o = record
                if s != 2:
                    continue
                assert p == 5 and t == 0
                lp.add(z, (i, j, k), np.array([lp.ids[v] for v in o], np.int32))


def dump(a):
    out = []
    for key, val in zip(a.keys, a.dual):
        if key[0] in ["p", "H", "d0", "d1"] and abs(val) > 1e-13:
            if key[0] == "H":
                val *= min(a.mu[i] for i, _ in a.X.forms[key[2]])
            amt = round(val * 1e14)
            if amt * (1 if key[0] in ("p", "H", "d0") else -1) > 0:
                out.append((key, amt))
    return out


seq = (30, 42, 22, 60, 66, 70, 88, 100, 112)


def fix(path):
    return {m: int(k) for m, k in zip(seq, path) if k != "."}


def halves(later):
    a = probe.Full()
    a.fix({28: 0, 40: 0})
    a.opt.changeColBounds(a.os[0][28], 1.0, 1.0)
    a.opt.setOptionValue("simplex_dual_edge_weight_strategy", 2)
    a.caps = {z: [(*c, 5, 0) for c in probe.caps] for z in (0, 1, 3, 5)}
    a.cheap(False)
    data = json.load(
        gzip.open(
            Path(screen.__file__).resolve().parents[1] / "mix389" / "cert.json.gz"
        )
    )
    for d in data.values():
        for cert in d.values():
            for record, v in cert:
                if record[0] != "p":
                    continue
                _, z, s, i, j, k, p, t, o = record
                a.add(z, s, i, j, k, p, t, o, False)
    for file in ("one", "two", "three") if later else ():
        for cert in json.load(gzip.open(folder / (file + ".gz"))).values():
            for record, v in cert:
                if record[0] != "p":
                    continue
                _, z, s, i, j, k, p, t, o = record
                a.add(z, s, i, j, k, p, t, o, False)
    return a


def run(stage, commands):
    half = stage in ("two", "four")
    if half:
        lp = halves(stage == "four")
    else:
        lp = init()
        seed(lp, stage == "one")
    data = {}
    for arg in commands.split():
        name, limit = arg.split(":")
        path, _, bits = name.partition("-")
        f = fix(path)
        lp.fix(f)
        free = [lp.lv[m][z] for m, z in f.items()]
        for m, c in zip((40, 60), bits):
            idx = lp.os[f.get(m, 0)][m]
            lp.opt.changeColBounds(idx, 1.0 - int(c), 1.0 - int(c))
            free.append(idx)
        for it in range(int(limit)):
            v = lp.primal()
            if v > 5.0e-5:
                break
            before = len(lp.keys)
            if half:
                lp.cheap(True)
            else:
                for z in lp.live:
                    lp.sep(z)
            if len(lp.keys) == before:
                break
        print(name, it, len(lp.keys), round(float(v), 6), flush=True)
        if v >= 5.0e-5:
            data[name] = dump(lp) if half else lp.dump()
        for col in free:
            lp.opt.changeColBounds(col, 0.0, 1.0)
    with gzip.open(folder / (stage + ".gz"), "wt") as f:
        json.dump(data, f, default=int, separators=(",", ":"))
    return data


if __name__ == "__main__":
    whole = run(
        "one",
        "3:10 5:10 03:10 05:10 00:17 013:14 0103:9 0105:9 0101:13 01000:12 01003:12 01005:12 010013:12 0100103:14",
    )
    half = run(
        "two", "0101-0:10 0101-1:10 0101-00:6 0101-01:6 0101-10:6 0101-11:6 01000-0:10"
    )
    whole.update(
        run(
            "three",
            "000:10 003:10 013:26 013.0:5 013.1:5 013.3:5 013.5:5 000.0:7 000.1:8 000.3:6 000.5:6",
        )
    )
    half.update(run("four", "01010-11:11 01011-11:11 01013-11:11 01015-11:11"))
    for name, data, keys in [
        (
            "whole",
            whole,
            "3 5 03 05 000 003 013 0103 0105 01000 01003 01005 010013 0100103",
        ),
        ("half", half, "0101-00 0101-01 0101-10 01010-11 01011-11 01013-11 01015-11"),
    ]:
        out = {k: data[k] for k in keys.split()}
        with gzip.open(folder / (name + ".json.gz"), "wt") as f:
            json.dump(out, f, default=int, separators=(",", ":"))
