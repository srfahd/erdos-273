"""Warm starts for quarter210/search.py. The new runs reuse only test orders and caps."""

from pathlib import Path
import gzip
import json
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
mode = sys.argv.pop(4)
from force389 import search as ws
from high389 import prices

ws.screen.K, ws.screen.E = prices.table(ws.update, ws.screen)
ws.init(6)
whole = ws.here.parent / "whole389" / "whole.gz"
routes = ws.here.parent / "routes389"


def coarse(z):
    lp = ws.Full()
    lp.fix({28: 0, 40: 0})
    # Omit 70 in just one region by using the fixed zero column.
    lp.mcols[z][lp.ids[70]] = lp.lv[30][2]
    for filename in (routes / "extra.gz", routes / "paths.gz", whole):
        for word, cert in json.load(gzip.open(filename)).items():
            if word[:2] != "00":
                continue
            for k, t in cert:
                if k[0] == "p":
                    order = ws.np.array([lp.ids[v] for v in k[-1]], ws.np.int32)
                    lp.add(k[1], tuple(k[3:6]), order)

    lp.opt.setOptionValue("presolve", "on")
    lp.opt.setOptionValue("solver", "ipm")
    found = {}
    runs = (
        "0000000:13 0000103:15 0000100:15 0001003:12 0001103:12 "
        "0001100:12 0001000:10 0001300:16 0001500:16"
    )
    for target in runs.split():
        word, count = target.split(":")
        fixed = ws.fix(word)
        lp.fix(fixed)
        for it in range(int(count)):
            v = lp.primal()
            lp.opt.setOptionValue("presolve", "off")
            lp.opt.setOptionValue("solver", "simplex")
            if v > 5.0e-5:
                found[word] = lp.dump()
                break
            for t in lp.live:
                lp.sep(t)
        print(z, word, it, len(lp.keys), round(float(v), 8), flush=True)
        for m, t in fixed.items():
            lp.opt.changeColBounds(lp.lv[m][t], 0, 1)
    with gzip.open(ws.folder / f"coarse{z}.gz", "wt") as f:
        json.dump(found, f, default=int)


def halves():
    ws.probe.U = ws.U
    ws.probe.C = ws.C
    a = ws.probe.Full()
    a.fix({28: 0, 40: 0, 210: 0, **ws.fix("0000100")})
    a.opt.changeColBounds(a.os[0][28], 1.0, 1.0)
    a.index[1][70] = a.lv[30][2]
    a.mcols[1][a.ids[70]] = a.lv[30][2]
    a.opt.setOptionValue("simplex_dual_edge_weight_strategy", 2)
    a.opt.setOptionValue("presolve", "on")
    a.opt.setOptionValue("solver", "ipm")
    a.caps = {z: [(*c, 5, 0) for c in ws.probe.caps] for z in (0, 1, 3, 5)}
    a.cheap(False)
    for base in (
        whole,
        routes / "split.gz",
        ws.folder / "coarse0.gz",
        ws.folder / "coarse1.gz",
    ):
        for block in json.load(gzip.open(base)).values():
            for k, t in block:
                if k[0] == "p":
                    _, z, s, i, j, l, p, r, o = k
                    a.add(z, s, i, j, l, p, r, o, False)
    for bits in ("00", "11", "01", "10"):
        for m, c in zip((40, 60), bits):
            idx = a.os[0][m]
            a.opt.changeColBounds(idx, 1 - int(c), 1 - int(c))
        for it in range(9):
            v = a.primal()
            a.opt.setOptionValue("presolve", "off")
            a.opt.setOptionValue("solver", "simplex")
            if v > 5.0e-5:
                break
            a.cheap(True)
        print("half", bits, it, len(a.keys), round(float(v), 8), flush=True)
        with gzip.open(ws.folder / f"half{bits}.gz", "wt") as f:
            json.dump(ws.dump(a), f, default=int)


if mode == "half":
    halves()
else:
    assert mode in ("0", "1")
    coarse(int(mode))
