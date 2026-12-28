"""Whole-region proposals with a local search over the three caps.

Pass NOTE25 UPDATE OUT_DIR WORD STAGE. Stage 1 retains the last proposal
even if inconclusive. Stage 2 starts a fresh model using its orders.
"""

import gzip
import json
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
word, stage = sys.argv[4:]
sys.argv = sys.argv[:4]
from force389 import search as ws
from high389 import prices
from trim162.adaptive import separate

assert stage in ("1", "2")
assert len(word) == 7 and word.startswith("00") and word[5] == "0"
ws.screen.K, ws.screen.E = prices.table(ws.update, ws.screen)
a = ws.init(6)


def seed(cert):
    for k, t in cert:
        if k[0] == "p":
            order = ws.np.array([a.ids[v] for v in k[-1]], ws.np.int32)
            a.add(k[1], tuple(k[3:6]), order)


for filename in ("routes389/extra.gz", "routes389/paths.gz", "whole389/whole.gz"):
    for prefix, cert in json.load(gzip.open(here.parent / filename)).items():
        if prefix.startswith("00"):
            seed(cert)

trial = ws.folder / (word + ".trial.gz")
if stage == "2":
    seed(json.load(gzip.open(trial)))

a.opt.setOptionValue("presolve", "on")
a.opt.setOptionValue("solver", "ipm")
# Expose the whole-region cost functions to the adaptive separator.
a.low = lambda z, c: a.lowbase(z, *c)
a.evaluate = lambda z, c, o: a.eval((z, *c, 5, 0), o)
a.fix(ws.fix(word))
for it in range(90 if stage == "1" else 80):
    v = a.primal()
    a.opt.setOptionValue("presolve", "off")
    a.opt.setOptionValue("solver", "simplex")
    print(word, it, len(a.keys), v, flush=True)
    if v > 5.0e-5:
        break
    for z in a.live:
        x = a.x[a.mcols[z]]
        o = ws.np.argsort(-x, kind="stable").astype(ws.np.int32)
        separate(a, z, x, o, a.cap0, True)

path = (
    ws.folder / (word + ".gz")
    if v > 5.0e-5
    else trial if stage == "1" else ws.folder / (word + ".inconclusive.gz")
)
with gzip.open(path, "wt") as f:
    json.dump(a.dump(), f, default=int)
