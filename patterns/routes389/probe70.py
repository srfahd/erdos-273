"""Probe the last word with 70 originally even, using repriced orders and two halves."""

from pathlib import Path
import sys, gzip, json

bits = sys.argv.pop(4)
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from force389 import search
from high389 import prices

search.screen.K, search.screen.E = prices.table(search.update, search.screen)
search.init(6)
search.probe.U = search.U
search.probe.C = search.C
assert bits in ("00", "01", "10", "11")
model = search.halves(False)
for name in ("paths.gz", "extra.gz", "split.gz"):
    for block in json.load(gzip.open(here / name)).values():
        for k, v in block:
            if k[0] == "p":
                model.add(*k[1:], False)
path = "0100130"
model.fix(search.fix(path))
for m, c in zip((40, 60), bits):
    b = 1 - int(c)
    model.opt.changeColBounds(model.os[0][m], b, b)
model.opt.setOptionValue("presolve", "on")
model.opt.setOptionValue("solver", "ipm")
for it in range(16):
    v = model.primal()
    model.opt.setOptionValue("presolve", "off")
    model.opt.setOptionValue("solver", "simplex")
    print(bits, it, len(model.keys), round(v, 8), flush=True)
    if v > 5.0e-5:
        with gzip.open(search.folder / (bits + ".gz"), "wt") as f:
            json.dump({path + "-" + bits: search.dump(model)}, f, default=int)
        break
    before = len(model.keys)
    model.cheap(True)
    if len(model.keys) == before:
        break
