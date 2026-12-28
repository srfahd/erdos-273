"""Regenerate whole-region prefix candidates, in independent runs or with warm starts.
Usage: python search.py NOTE25 UPDATE OUT_DIR RUN [WIDE.gz]
The wide-file seed is required except in the 'extended' run. Run hot, broad,
extended, finder before focus, then run last. Output from finder may have negative
margins at its initial assignments and is intended only for reassignment.
"""

import gzip, json, sys
from pathlib import Path

src = Path(__file__).resolve().parent
sys.path.insert(0, str(src.parent))
run = sys.argv[4]
wide = Path(sys.argv[5]).resolve() if len(sys.argv) > 5 else None
sys.argv = sys.argv[:4]
import force389.search as ws
from high389 import prices

ws.screen.K, ws.screen.E = prices.table(ws.update, ws.screen)
head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: 10, 72: 6}
points = [x for x in range(144) if all(x % m != v for m, v in head.items())]
ws.U = ws.rows.Domain(sorted(map(ws.relabel, points)), 4, 2)
ws.C = ws.jf.FastCheck(ws.U, ws.g)
lp = ws.Full()
lp.fix({28: 0, 40: 0})
ws.seed(lp, True)
early = ("broad", "hot", "extended", "finder")
first = ("A", "B", "C", "near", "0100", "0101", "0130", "0131")
second = ("D", "E", "F", "G", "H")
third = ("I", "J", "K")
if run != "extended":
    seeds = [wide, ws.here / "whole.json.gz"]
    if run in ("focus", "last"):
        seeds.extend(ws.folder / f"small_{s}.gz" for s in early)
    if run == "last":
        seeds.append(ws.folder / "small_focus.gz")
    if run in first + second + third or run in ("smaller", "full"):
        seeds.append(src / "paths.gz")
    if run in second + third:
        seeds.extend(ws.folder / ("small_" + k + ".gz") for k in first)
    if run in third:
        seeds.extend(ws.folder / ("small_" + k + ".gz") for k in second[:4])
    for path in seeds:
        block = json.load(gzip.open(path))
        if path.name == "small_focus.gz":
            block = {k: block[k] for k in ("0103", "030", "050")}
        for cert in block.values():
            for k, v in cert:
                if k[0] == "p":
                    lp.add(
                        k[1],
                        tuple(k[3:6]),
                        ws.np.array([lp.ids[v] for v in k[-1]], ws.np.int32),
                    )
    lp.opt.setOptionValue("presolve", "on")
    lp.opt.setOptionValue("solver", "ipm")

paths = {
    "extended": "- 0 00 000 0000 00000 000000 0000000 0000003 000003 00001 000010 0000100 0000103 000013 00003 000030 0000300 0000303 000033 00005 000050 0000500 0000503 000053",
    "hot": "3 5 03 05 0103 0105 01003 01005 010013 0100103 01000 000 003 013 0101 0100100 01010 01011 01013 01015 0130 0131 0133 0135",
    "broad": "05 03 000 003 013 0103 0105 033 053",
    "finder": "05 03 000 013 0101 003 0103 0105 0100",
    "focus": "030 050 0103",
    "last": "00050 00051 00053 0005",
    "near": "000113 000103 00015 00010 00011",
    "smaller": "00003 00005 00000 00001",
    "full": "0100100 0100103 0030 0130",
    "A": "003003 003013 003033 003053",
    "B": "003103 003113 003133 003153",
    "C": "0000303 0000500 0001303 0001503",
    **{p: " ".join(p + d + "3" for d in "0135") for p in first[4:]},
    "D": "010033 010133",
    "E": "013003 013013",
    "F": "013103 013113",
    "G": "010003 010103",
    "H": "010013 010113",
    "I": "010003",
    "J": "0100133 0100130",
    "K": "0101133 0101130",
}
tree = {}
for raw in paths[run].split():
    path = raw.strip("-")
    n = {
        "extended": 3 if len(path) < 2 else 4,
        "hot": 1 if len(path) < 3 else 2,
        "broad": 5 if len(path) == 2 else 3,
        "finder": 1,
        "focus": 8,
        "last": 5,
        "near": 6,
        "smaller": 6,
        "full": 6,
        **dict.fromkeys(first[:3], 4),
        **dict.fromkeys(first[4:], 3),
        **dict.fromkeys(second, 7),
        "I": 18,
        "J": 7,
        "K": 7,
    }[run]
    assignments = ws.fix(path)
    lp.fix(assignments)
    for it in range(n):
        v = lp.primal()
        if run != "extended":
            lp.opt.setOptionValue("solver", "simplex")
            lp.opt.setOptionValue("presolve", "off")
        if v > 5.0e-5:
            break
        for z in lp.live:
            lp.sep(z)
    print(path, it, len(lp.keys), round(v, 5), flush=True)
    for m, z in assignments.items():
        lp.opt.changeColBounds(lp.lv[m][z], 0, 1)
    if run in ("finder", "focus") or v >= 5.0e-5:
        tree[path] = lp.dump()
with gzip.open(ws.folder / f"small_{run}.gz", "wt") as f:
    json.dump(tree, f, default=int)
