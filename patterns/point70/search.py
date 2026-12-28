"""Generate the two candidate comparisons omitting 70 in region zero."""

import gzip
import json
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
import force389.search as ws
from high389 import prices

src = ws.here.parent / "routes389"


ws.screen.K, ws.screen.E = prices.table(ws.update, ws.screen)
head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: 10, 72: 6}
points = [x for x in range(144) if all(x % m != v for m, v in head.items())]
ws.U = ws.rows.Domain(sorted(map(ws.relabel, points)), 4, 2)
ws.C = ws.jf.FastCheck(ws.U, ws.g)
lp = ws.Full()
lp.fix({28: 0, 40: 0})
# The column for 30 in empty region 2 is fixed at zero. Use it as a
# zero placeholder for 70, absent in region 0 for this comparison.
lp.mcols[0][lp.ids[70]] = lp.lv[30][2]
lp.index[0][70] = lp.lv[30][2]
lp.fix({30: 0, 70: 0})
for m in (42, 60, 210):
    for z, col in lp.lv[m].items():
        if z > 1:
            lp.opt.changeColBounds(col, 0.0, 0.0)
for fn in ("paths.gz", "extra.gz", "split.gz"):
    for block in json.load(gzip.open(src / fn)).values():
        for k, v in block:
            if k[0] == "p" and k[2] == 2:
                lp.add(
                    k[1],
                    tuple(k[3:6]),
                    ws.np.array([lp.ids[v] for v in k[-1]], ws.np.int32),
                )
lp.opt.setOptionValue("presolve", "on")
lp.opt.setOptionValue("solver", "ipm")
for path in ("000", "000.0", "000.1", "000.3", "000.5", "000...0", "000...3"):
    fixed = ws.fix(path)
    lp.fix(fixed)
    for it in range(8):
        v = lp.primal()
        lp.opt.setOptionValue("solver", "simplex")
        lp.opt.setOptionValue("presolve", "off")
        print(path, it, len(lp.keys), round(v, 7), flush=True)
        if v > 5.0e-5:
            break
        old = len(lp.keys)
        for z in lp.live:
            lp.sep(z)
        if old == len(lp.keys):
            break
    if path.startswith("000..."):
        assert v >= 5.0e-5
        with gzip.open(ws.folder / (path + ".gz"), "wt") as stream:
            json.dump(lp.dump(), stream, default=int)
    for m, z in fixed.items():
        if m not in (30, 70):
            lp.opt.changeColBounds(lp.lv[m][z], 0, 1)
