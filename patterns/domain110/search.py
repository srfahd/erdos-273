"""Generate one proposal for a specified region of 66."""

from pathlib import Path
import gzip, json, sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from enclosed339 import search as h

rows = h.rows
for m in (108, 96, 162, 192, 256, 486, 768):
    del h.g[0][0][m]
head = {4: 1, 6: 1, 12: 3, 16: 2, 18: 5, 36: 11, 72: 0, 108: 35}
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
    k = (64 if side == 0 else 47) if z else (38 if side else (60 if y < 50 else 28))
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
z = int(sys.argv[2])
assert z in (0, 1, 2, 5)
side = int(sys.argv[3]) if len(sys.argv) > 3 else 0
assert side in (0, 1)
a.fix({30: 1, 42: 2, 60: 1, 66: z})
for m, k, u in ((28, 0, 1), (40, 0, 0), (60, 1, 1 - side)):
    a.opt.changeColBounds(a.os[k][m], u, u)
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
for j in range(35):
    v = a.primal()
    print(z, j, v, len(a.keys), flush=True)
    if v > 0.00005:
        with gzip.open(h.out, "wt") as f:
            json.dump(a.dump(), f, default=int)
        break
    a.highsep()
    a.cheap(True)
else:
    raise RuntimeError("No certificate")
