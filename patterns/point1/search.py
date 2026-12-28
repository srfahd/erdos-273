"""Generate the seven candidate comparisons omitting 70 in region 1."""

import gzip
import json
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
import force389.search as ws
from high389 import prices

src = here.parent / "routes389"
ws.screen.K, ws.screen.E = prices.table(ws.update, ws.screen)
head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: 10, 72: 6}
points = [x for x in range(144) if all(x % m != v for m, v in head.items())]
ws.U = ws.rows.Domain(sorted(map(ws.relabel, points)), 4, 2)
ws.C = ws.jf.FastCheck(ws.U, ws.g)


def run(omit, paths, iterations, seeds=(), specific=False):
    lp = ws.Full()
    lp.fix({28: 0, 40: 0})
    # The column for 30 in empty region 2 is fixed at zero. Use it as a
    # zero placeholder for the part of 70 omitted in this comparison.
    lp.mcols[omit][lp.ids[70]] = lp.lv[30][2]
    lp.index[omit][70] = lp.lv[30][2]
    lp.fix({30: 0, 70: 0})
    if specific:
        lp.fix({210: 0})
    for m in (42, 60, 210):
        for z, col in lp.lv[m].items():
            if z > 1:
                lp.opt.changeColBounds(col, 0.0, 0.0)

    def seed(block):
        for k, v in block:
            if k[0] == "p" and k[2] == 2:
                lp.add(
                    k[1],
                    tuple(k[3:6]),
                    ws.np.array([lp.ids[v] for v in k[-1]], ws.np.int32),
                )

    files = [src / name for name in ("paths.gz", "extra.gz", "split.gz")]
    if omit:
        files.append(here.parent / "whole389" / "whole.gz")
    for filename in files:
        for block in json.load(gzip.open(filename)).values():
            seed(block)
    for block in seeds:
        seed(block)
    lp.opt.setOptionValue("presolve", "on")
    lp.opt.setOptionValue("solver", "ipm")
    result = {}
    for path in paths.split():
        fixed = ws.fix(path)
        lp.fix(fixed)
        for it in range(iterations):
            v = lp.primal()
            lp.opt.setOptionValue("solver", "simplex")
            lp.opt.setOptionValue("presolve", "off")
            print(omit, path, it, len(lp.keys), round(v, 7), flush=True)
            if v > 5.0e-5:
                break
            old = len(lp.keys)
            for z in lp.live:
                lp.sep(z)
            if old == len(lp.keys):
                break
        if v > 5.0e-5:
            result[path] = lp.dump()
        for m, z in fixed.items():
            if m not in (30, 70):
                lp.opt.changeColBounds(lp.lv[m][z], 0, 1)
    return result


# First generate some orders with 70 omitted in region 0. Only their
# caps and permutations are reused. All prices are recomputed.
trials = run(
    0,
    "000 000.0 000.1 000.3 000.5 000...0 000...3 "
    "000.0.0 000.0.3 000.1.0 000.1.3 000.3.0",
    8,
)
data = run(
    1,
    "0000000 0001003 0001300 0001500 0001103 0000103",
    10,
    [trials[key] for key in sorted(trials, key=lambda x: x + ".gz")],
)
last = run(
    1,
    "000.1.0 0001100 0000100 0001000",
    10,
    [trials[key] for key in ("000...0", "000...3")],
    True,
)
data["0001000"] = last["0001000"]
assert len(data) == 7
with gzip.open(ws.folder / "whole.gz", "wt") as stream:
    json.dump(data, stream, default=int, separators=(",", ":"), sort_keys=True)
