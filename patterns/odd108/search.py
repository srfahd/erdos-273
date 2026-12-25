"""Optional proposal generator for the parity of 108 in signature (11, 2)."""

import gzip, json, sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from parity339.search import Search, cert, out


def optimizer(p):
    h = Search((11, 2), p)
    for m in (66, 96, 108):
        h.opt.changeColBounds(h.lv[m][5], 0.0, 0.0)
    h.init()
    return h


def proof(h):
    test = cert(h)
    for r, w in test[0]:
        r.pop(8)  # discard heuristic changes of the first cap
    return test


def initial(h, hist):
    v = h.more(6 if hist else 30)
    print("first", hist, v, flush=True)
    if v > 0:
        return proof(h)
    if len(hist) == 2:
        return None
    m = 30 if not hist else 42
    children = {}
    for z in [0, 2] if not hist else [0, 1, 2]:
        h.fix({m: z})
        children[z] = initial(h, {**hist, m: z})
        h.opt.changeColBounds(h.lv[m][z], 0.0, 1.0)
    return [m, children]


def restart(p, z):
    h = optimizer(p)
    h.fix({30: 0, 42: z})
    for n in (10, 10, 10, 5):
        v = h.more(n)
        print("restart", p, z, v, flush=True)
        if v > 0:
            return proof(h)
    children = {}
    for j in [0, 1, 2]:
        h.fix({66: j})
        v = h.more(6)
        print("branch", p, z, j, v, flush=True)
        assert v > 0
        children[j] = proof(h)
        h.opt.changeColBounds(h.lv[66][j], 0.0, 1.0)
    return [66, children]


if __name__ == "__main__":
    trees = []
    for p in (0, 3):
        t = initial(optimizer(p), {})
        for z, child in t[1][0][1].items():
            if child is None:
                t[1][0][1][z] = restart(p, z)
        trees.append(t)
    with gzip.open(out, "wt") as f:
        json.dump(trees, f)
