"""Reoptimize the stored orders on one or all grids for 0131100.

Pass NOTE25 UPDATE OUT_DIR and optionally a leaf, solve limit and word. The search
uses floating point. The proof uses the separate exact replays.
"""

import gc
import gzip
import json
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from confirm import domain

keys = sorted(path.stem for path in here.glob("*.gz"))
assert len(keys) == 25
choice = sys.argv[4] if len(sys.argv) > 4 else "all"
limit = int(sys.argv[5]) if len(sys.argv) > 5 else 1
assert choice == "all" or choice in keys
assert limit > 0 and Path(sys.argv[3]).resolve() != here
word = sys.argv[6] if len(sys.argv) > 6 else "0131100"
assert word in ("0131100", "0130100")
sys.argv = sys.argv[:4]

from force389 import search as ws
from high389 import prices
from trim162.adaptive import pools, separate
from trim162.refine import refine

ws.screen.K, ws.screen.E = prices.table(ws.update, ws.screen)


def model(cut):
    # Recreate the decreasing diagrams at common resolution 256 x 243.
    # We prescribe the pure prices separately on the original regions.
    grid = domain(cut)
    g = ws.rows.enumerate_labels()
    for m in set(g[0][0]) - set(grid[0][1]):
        del g[0][0][m]
    assert set(g[0][0]) == set(grid[0][1])
    points = []
    for z, ((widths, j), fees) in grid.items():
        assert j == 5
        for t, w in enumerate(widths):
            x = z % 3 + 3 * t
            if x % 2 != z // 3:
                x += 243
            points.extend(x + 486 * r for r in range(w))
    ws.g = g
    ws.U = ws.rows.Domain(sorted(points), 8, 5)
    ws.C = ws.jf.FastCheck(ws.U, ws.g)
    a = ws.Full()
    for z, ((widths, j), fees) in grid.items():
        assert a.X.ms[z] == sum(widths)
        for m, cost in fees.items():
            a.X.V[m] = tuple(cost if r == z else v for r, v in enumerate(a.X.V[m]))
        if cut[0] in "35" and z >= 3:
            a.X.f[z] = refine(ws.rows, a.X, z)
    a.fix({28: 0, 40: 0, **ws.fix(word)})
    if cut == "LSX":
        blocked = {108: (3, 5), 162: (0, 1)}
    elif cut.endswith("S"):
        blocked = {486: (0, 1)}
    else:
        blocked = {}
    if len(cut) == 4:
        if cut[3] == "L":
            blocked[96] = (3, 5)
        if cut[3] == "O":
            blocked[192] = (8 - int(cut[0]),)
        if cut[3] == "D":
            blocked[256] = (3,)
    for m, zones in blocked.items():
        for z in zones:
            a.opt.changeColBounds(a.lv[m][z], 0, 0)
    # Insert no multipliers. Each tuple below only specifies a test.
    for path in sorted(here.glob("*.gz")):
        for record, _ in json.load(gzip.open(path)):
            if record[0] != "p":
                continue
            assert record[6:8] == [5, 0]
            order = ws.np.array([a.ids[v] for v in record[-1]], ws.np.int32)
            a.add(record[1], tuple(record[3:6]), order)
    a.low = lambda z, c: a.lowbase(z, *c)
    a.evaluate = lambda z, c, o: a.eval((z, *c, 5, 0), o)
    a.opt.setOptionValue("presolve", "on")
    a.opt.setOptionValue("solver", "ipm")
    return a


def run(cut):
    pools.clear()
    a = model(cut)
    for it in range(limit):
        v = a.primal()
        a.opt.setOptionValue("presolve", "off")
        a.opt.setOptionValue("solver", "simplex")
        if v > 5e-5 or it + 1 == limit:
            break
        for z in a.live:
            x = a.x[a.mcols[z]]
            order = ws.np.argsort(-x, kind="stable").astype(ws.np.int32)
            separate(a, z, x, order, a.cap0, True)
    name = word + "-" + cut + (".gz" if v > 5e-5 else ".tmp.gz")
    with gzip.open(ws.folder / name, "wt") as f:
        json.dump(a.dump(), f, default=int)
    for cached in (a.lowbase, a.inp, a.parameter):
        cached.cache_clear()
    print(cut, it + 1, len(a.keys), round(float(v), 9), flush=True)


for cut in keys if choice == "all" else [choice]:
    run(cut)
    gc.collect()
