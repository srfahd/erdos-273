"""Whole-region searches on the original and the one-row reductions."""

import gzip
import json
from pathlib import Path
import sys
from frontier import words

points = sys.argv[5:6] == ["points"]

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
cut = sys.argv[4]
assert cut in ("0", "1", "S", "S0", "S1", "SS")
requests = sys.argv[5:]
if requests == ["probe"]:
    assert cut == "SS"
    requests = [
        w + (":18" if w == "0130103" else ":3") for w in sorted(words, reverse=True)
    ]
if points:
    requests = ["points"]
assert requests

sys.argv = sys.argv[:4]
from force389 import search as ws
from high389 import prices
from trim162.adaptive import separate

ws.screen.K, ws.screen.E = prices.table(ws.update, ws.screen)
head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: 10, 72: 6}
A = {ws.relabel(x) for x in range(144) if all(x % m != r for m, r in head.items())}
J = 2
rm = {}
for i, m in enumerate((162, 486)):
    if i >= len(cut):
        continue
    if cut[i] in "01":
        del ws.g[0][0][m]
        J = 4 + i
        rm[m] = int(cut[i]) * 4
ws.U = ws.rows.Domain(
    [
        u
        for u in range(16 * 3**J)
        if u % 144 in A and all(u % m != v for m, v in rm.items())
    ],
    4,
    J,
)
ws.C = ws.jf.FastCheck(ws.U, ws.g)
a = ws.Full()
a.fix({28: 0, 40: 0})
for m, s in zip((162, 486), cut):
    if s == "S":
        for z in (0, 1):
            a.opt.changeColBounds(a.lv[m][z], 0, 0)


def seed(cert):
    for k, t in cert:
        if k[0] == "p":
            order = ws.np.array([a.ids[v] for v in k[-1]], ws.np.int32)
            a.add(k[1], tuple(k[3:6]), order)


# Reuse orders only. All coefficients are recomputed on the new grid.
for f in sorted(here.rglob("*.gz")):
    seed(json.load(gzip.open(f)))
a.low = lambda z, c: a.lowbase(z, *c)
a.evaluate = lambda z, c, o: a.eval((z, *c, 5, 0), o)
a.opt.setOptionValue("presolve", "on")
a.opt.setOptionValue("solver", "ipm")
if points:
    assert cut == "SS"
    from propose import solve

    solve(a, ws)
    sys.exit(0)
print("cut,word,solves,constraints,objective_in_thousandths")
for req in requests:
    word, n = req.split(":")
    assert (
        len(word) == 7
        and int(n) > 0
        and all(
            c in opts
            for c, opts in zip(word, ("0", "01", "03", "01.", "0135", "0", "03"))
        )
    )
    for m in ws.seq[:7]:
        for z, col in a.lv[m].items():
            if z != 2:
                a.opt.changeColBounds(col, 0.0, 1.0)
    a.fix(ws.fix(word))
    if word[3] == ".":
        for z in (3, 5):
            a.opt.changeColBounds(a.lv[60][z], 0, 0)
    for it in range(int(n)):
        v = a.primal()
        a.opt.setOptionValue("presolve", "off")
        a.opt.setOptionValue("solver", "simplex")
        if v > 5.0e-5 or it + 1 == int(n):
            break
        for z in a.live:
            x = a.x[a.mcols[z]]
            o = ws.np.argsort(-x, kind="stable").astype(ws.np.int32)
            separate(a, z, x, o, a.cap0, True)
    with gzip.open(
        ws.folder / (word + "-" + cut + (".gz" if v > 5.0e-5 else ".tmp.gz")), "wt"
    ) as f:
        json.dump(a.dump(), f, default=int)
    print(cut, word, it + 1, len(a.keys), round(float(v), 9), sep=",", flush=True)
