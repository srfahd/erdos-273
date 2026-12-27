"""Optional floating-point search. Inputs NOTE25, output prefix, and twice half28 plus half40."""

from pathlib import Path
import gzip, json, sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from enclosed339 import search as h

rows = h.rows
from mode0 import speed

speed.patch(rows)
import time

for m in (108, 96, 162, 192, 256, 486, 768):
    del h.g[0][0][m]
head = {4: 1, 6: 1, 12: 3, 16: 2, 18: 5, 36: 11, 72: 6, 108: 35}
ref = rows.Domain(
    [u for u in range(432) if all(u % m != v for m, v in head.items())], 4, 3
)


def include(u):
    if u % 2:
        return u % 432 in ref
    z = u % 3
    side = u // 2 % 2
    y = u % 243 // 3
    if not z and y >= 77:
        return False
    k = (64 if side == 0 else 47) if z else ((38 if y < 50 else 6) if side else 60)
    return u % 256 // 4 < k


h.n = 256 * 243
h.U = rows.Domain([u for u in range(h.n) if include(u)], 8, 5)
h.C = h.jf.FastCheck(h.U, h.g)
h.C.V = h.jf.FastCheck(ref, h.g).V


class Child:
    def __init__(self):
        self.U = [
            rows.Domain([u for u in h.U if u // 2 % 2 == s], 8, 5) for s in (0, 1)
        ]
        self.D = [h.jf.FastCheck(A, h.g) for A in self.U]
        for s, a in enumerate(self.D):
            a.V = h.jf.FastCheck(
                rows.Domain([u for u in ref if u // 2 % 2 == s], 4, 3), h.g
            ).V
        self.P = [{p: h.jf.FastPair(A, h.g, p) for p in (5, 7, 11)} for A in self.U]


h.Child = Child
a = h.Full()
side = int(sys.argv[2])

for m, u in ((28, 1 - side // 2), (40, 1 - side % 2)):
    a.opt.changeColBounds(a.os[0][m], u, u)
a.opt.setOptionValue("threads", 1)
a.opt.setOptionValue("presolve", "off")
a.opt.setOptionValue("simplex_dual_edge_weight_strategy", 2)
with gzip.open(h.here / "seeds.json.gz", "rt") as fp:
    seeds = json.load(fp)
caps = sorted(set(tuple(key[3:8]) for key in seeds if key[0] == "p"))
assert len(caps) == 13
a.caps = {q: caps for q in (0, 1, 2, 5)}
a.cheap(False)
for key in seeds:
    if key[0] == "p":
        a.add(*key[1:], False)
    if key[0] == "W":
        a.high(key[1], tuple(key[2]))

for fn in sorted((here.parent / "domain110").glob("region*.json.gz")):
    for key, v in json.load(gzip.open(fn)):
        if key[0] == "p":
            a.add(*key[1:], False)
        if key[0] == "W":
            a.high(key[1], tuple(key[2]))

Z = (0, 1, 2)
assert side in range(4)
a.caps = {
    z: sorted(
        set(
            caps
            + [
                (600, 163, 182, 5, 0),
                (449, 306, 286, 5, 1),
                (200, 163, 182, 5, 0),
                (449, 163, 286, 5, 0),
                (400, 306, 286, 5, 0),
            ]
        )
    )
    for z in (*Z, 5)
}


def branch(path=()):
    for j in range((5, 5, 6, 6, 7, 9)[len(path)]):
        before = len(a.keys)
        v = a.primal()
        print(path, j, v, len(a.keys), time.time() - a.tim, flush=True)
        if v > 0.00005:
            with gzip.open(
                str(h.out) + "".join(map(str, path)) + ".json.gz", "wt"
            ) as f:
                json.dump(a.dump(), f, default=int)
            return
        a.highsep()
        a.cheap(True)
        if before == len(a.keys):
            break
        if j >= 2 and v < -0.6:
            break
    if len(path) == 5:
        print("open", path, v)
        return
    m = (30, 42, 60, 66, 60)[len(path)]
    for z in (
        (0, 1)
        if len(path) == 4
        else tuple(range(3 if 1 in path else 2)) + ((5,) if m == 66 else ())
    ):
        col = a.os[path[2]][60] if len(path) == 4 else a.lv[m][z]
        u = 1 - z if len(path) == 4 else 1
        a.opt.changeColBounds(col, u, u)
        branch(path + (z,))
        a.opt.changeColBounds(col, 0.0, 1.0)


branch()
