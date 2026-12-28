"""Numerical proposal search. Arguments are NOTE25, UPDATE, output directory and residue at 72."""

from pathlib import Path
import sys, gzip, json

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
b = int(sys.argv.pop(4))
from force389 import search
from high389 import prices

search.screen.K, search.screen.E = prices.table(search.update, search.screen)
assert b in (3, 6)
head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: 0, 72: b}
points = [x for x in range(144) if all(x % m != r for m, r in head.items())]
search.U = search.rows.Domain(sorted(map(search.relabel, points)), 4, 2)
search.C = search.jf.FastCheck(search.U, search.g)
lp = search.Full()
lp.fix({28: 0, 40: 0})
search.seed(lp, True)
tree = {}
options = ("035" if b == 6 else "0135", "0135", "03", "0135", "0135", "03", "03")


def probe(path):
    fixed = search.fix(path)
    lp.fix(fixed)
    for it in range(3 if len(path) < 2 else 4):
        v = lp.primal()
        if v > 5.0e-5:
            break
        for z in lp.live:
            lp.sep(z)
    print(path, it, len(lp.keys), round(float(v), 6), flush=True)
    for m, z in fixed.items():
        lp.opt.changeColBounds(lp.lv[m][z], 0, 1)
    if v >= 5.0e-5:
        tree[path] = lp.dump()
        return
    if len(path) == len(options):
        raise RuntimeError(f"No proposal for {path}")
    for d in options[len(path)]:
        probe(path + d)


probe("")
with gzip.open(search.folder / ("cert.json.gz" if b == 6 else "odd.gz"), "wt") as f:
    json.dump(tree, f, default=int)
