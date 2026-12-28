"""Reoptimize the stored orders on one or all grids for 0130103.

Pass NOTE25 UPDATE OUT_DIR and optionally a leaf and a solve limit.
A final word argument tests a separate conjectural placement of three
columns. The proof uses the separate exact replays.
"""

import gc
import gzip
import json
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from confirm import domain, S
from math import gcd, lcm

keys = sorted(path.stem for path in here.glob("*.gz"))
assert len(keys) == 17
choice = sys.argv[4] if len(sys.argv) > 4 else "all"
limit = int(sys.argv[5]) if len(sys.argv) > 5 else 1
assert choice == "all" or choice in keys
assert limit > 0 and Path(sys.argv[3]).resolve() != here
probe = sys.argv[6] if len(sys.argv) > 6 else None
if probe:
    assert probe in ("0131100", "0130100") and choice in ("333", "555")
sys.argv = sys.argv[:4]

from force389 import search as ws
from high389 import prices
from trim162.adaptive import pools, separate
from trim162.refine import refine

ws.screen.K, ws.screen.E = prices.table(ws.update, ws.screen)


def model(cut):
    # Recreate the decreasing diagrams at common resolution 16 x 243.
    # We prescribe the pure prices separately on the original regions.
    grid = domain(cut)
    if probe:
        # Put 96 and 192 opposite all three rows, and 256 in both small regions.
        for z, ((widths, j), fees) in grid.items():
            w = tuple(
                t - (12 if z == 8 - int(cut[0]) else 0) - int(z >= 3) for t in widths
            )
            assert min(w) > 0
            c = {}
            for m in set(fees) - {96, 192, 256}:
                n = sum(min(t, 256 // gcd(m, 256)) for t in w[: 243 // gcd(m, 243)])
                c[m] = -((-n * S) // lcm(m, 256 * 243))
            grid[z] = ((w, j), c)
    g = ws.rows.enumerate_labels()
    for m in set(g[0][0]) - set(grid[0][1]):
        del g[0][0][m]
    assert set(g[0][0]) == set(grid[0][1])
    step = 1 if probe else 16
    points = []
    for z, ((widths, j), fees) in grid.items():
        assert j == 5 and all(w % step == 0 for w in widths)
        for t, w in enumerate(widths):
            x = z % 3 + 3 * t
            if x % 2 != z // 3:
                x += 243
            points.extend(x + 486 * r for r in range(w // step))
    ws.g = g
    ws.U = ws.rows.Domain(sorted(points), 8 if probe else 4, 5)
    ws.C = ws.jf.FastCheck(ws.U, ws.g)
    a = ws.Full()
    for z, ((widths, j), fees) in grid.items():
        assert step * a.X.ms[z] == sum(widths)
        for m, cost in fees.items():
            a.X.V[m] = tuple(cost if r == z else v for r, v in enumerate(a.X.V[m]))
        if cut[0] in "35" and z >= 3:
            a.X.f[z] = refine(ws.rows, a.X, z)
    a.fix({28: 0, 40: 0, **ws.fix(probe or "0130103")})
    if cut == "LSX":
        blocked = {108: (3, 5), 162: (0, 1)}
    elif cut.endswith("S"):
        blocked = {486: (0, 1)}
    else:
        blocked = {}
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
    name = ((probe + "-") if probe else "") + cut + (".gz" if v > 5e-5 else ".tmp.gz")
    with gzip.open(ws.folder / name, "wt") as f:
        json.dump(a.dump(), f, default=int)
    for cached in (a.lowbase, a.inp, a.parameter):
        cached.cache_clear()
    print(probe or "0130103", cut, it + 1, len(a.keys), round(float(v), 9), flush=True)


for cut in keys if choice == "all" else [choice]:
    run(cut)
    gc.collect()
