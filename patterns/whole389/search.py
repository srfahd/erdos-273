"""Optional whole-region searches on (10,6). Usage: search.py NOTE25 UPDATE DIR RUN."""

import gzip
import json
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
runs = {
    "D": "0030100:36 0031100:28",
    "W": "0000003:23 0000300:18 0000500:18 0001303:18 0001503:18",
    "B": "0030303:18 0030503:14 0030103:12 0030003:12 0030000:12 0030100:12 0030300:12 0030500:12",
    "C": "0031303:18 0031503:14 0031103:12 0031003:12 0031000:12 0031100:12 0031300:12 0031500:12",
}
# A diagnostic sweep of the 32 cases with 30 and 42 in different regions.
for start in ("010", "013"):
    runs[start] = " ".join(
        start + u + v + "0" + w + ":13" for u in "10" for v in "5310" for w in "30"
    )
batch = sys.argv[4]
sys.argv = sys.argv[:4]

from force389 import search as ws
from high389 import prices

ws.screen.K, ws.screen.E = prices.table(ws.update, ws.screen)
lp = ws.init(6)
for filename in ("extra.gz", "paths.gz"):
    data = json.load(gzip.open(ws.here.parent / "routes389" / filename))
    for word, cert in data.items():
        if word[:2] != ("01" if batch in ("010", "013") else "00"):
            continue
        for k, t in cert:
            if k[0] == "p":
                order = ws.np.array([lp.ids[v] for v in k[-1]], ws.np.int32)
                lp.add(k[1], tuple(k[3:6]), order)

lp.opt.setOptionValue("presolve", "on")
lp.opt.setOptionValue("solver", "ipm")
found = {}
for target in runs[batch].split():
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
        for z in lp.live:
            lp.sep(z)
    print(batch, word, it, len(lp.keys), round(float(v), 8), flush=True)
    for m, z in fixed.items():
        lp.opt.changeColBounds(lp.lv[m][z], 0, 1)
with gzip.open(ws.folder / f"batch_{batch}.gz", "wt") as f:
    json.dump(found, f, default=int)
