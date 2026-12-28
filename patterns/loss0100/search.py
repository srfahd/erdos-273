"""Reoptimize a whole-region certificate from its low test orders and caps.

Pass NOTE25 UPDATE OUT_DIR and optionally one or more filename stems.
The default is all. Stems without a prefix are in loss0100. Prefixes
J-, 3- and 5- select files in the sibling directory even66.
To work in even66b alone, add --even66b before any stems and use
a separate output directory because some filenames are shared.
To reoptimize files in agree, pass --agree before their stems.
To reoptimize files in odd88, pass --odd88 before their stems.
For joint0003 and force66 use --joint0003 and --force66 respectively.
For regions1000 use --regions1000.
No saved weights or high-shape multipliers are reused. The two
independent replays decide whether a numerical proposal succeeds.
"""

from collections import defaultdict
from functools import lru_cache
import gc, gzip, json, math, sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from columns1100.confirm import domain

other = here.parent / "even66"
later = here.parent / "even66b"
agreement = here.parent / "agree"
odd88 = here.parent / "odd88"
families = {
    "--regions1000": here.parent / "regions1000",
    "--joint0003": here.parent / "joint0003",
    "--force66": here.parent / "force66",
    "--agree": agreement,
    "--even66b": later,
    "--odd88": odd88,
}
option = sys.argv[4] if len(sys.argv) > 4 and sys.argv[4] in families else None
use_agreement = option == "--agree"
region60 = int(option in ("--even66b", "--odd88"))
folders = (families[option],) if option else (here, other)
files = {p.stem: p for folder in folders for p in sorted(folder.glob("*.gz"))}
keys = sys.argv[4 + int(bool(option)) :] or ["all"]
if keys == ["all"]:
    keys = sorted(files)
assert keys and set(keys) <= files.keys()
assert Path(sys.argv[3]).resolve() not in (here, other, *families.values())
sys.argv = sys.argv[:4]

from force389 import search as ws
from high389 import prices
from trim162.refine import refine
from priorities.screen import lib, T, np, S

ws.screen.K, ws.screen.E = prices.table(ws.update, ws.screen)


def install(a, h60=region60, use150=False, joint=None):
    oldlow, oldeval = a.lowbase, a.eval
    prime_to_five = np.array([m % 5 != 0 for m in a.set])

    @lru_cache(None)
    def discount(z, i):
        if z > 1:
            return 0.0, 0.0
        if joint:
            if option == "--regions1000":
                from regions1000.confirm import saving
            else:
                from joint0003.confirm import saving

            outer, common, _, _ = saving(i, z, joint)
            return float(common), float(outer)
        bonus = 40 if use150 and z == 0 else 0
        h = [
            max(0.0, (min(800, 200 * t + bonus) - i) / (1000.0 - i))
            for t in (1, 2, 3, 4)
        ]
        lo, hi = h[1 - z], h[2 - z]
        if z == h60:
            # The cap at 800 can make the aligned orientation cheaper.
            return lo, min((3 * hi - lo) / 2, (hi + h[3 - z]) / 2)
        return lo, (lo + hi) / 2

    @lru_cache(None)
    def low(z, i, j, k):
        common, outer = discount(z, i)
        if not outer:
            return oldlow(z, i, j, k)
        gamma = 1000.0 / (1000 - i)
        w = [float(y) for y in ws.rows.tailweights(a.X.f[z], i, j, k)]
        row = defaultdict(float)
        for t in a.ps:
            if not T[t][2]:
                d = outer if T[t][0] == 1 else common
                w[t] *= max(0.0, 1.0 - 5 * d / (5 - gamma))
            row[a.ys[z][t]] += w[t]
            row[a.cs[z // 3][a.z0[t]]] += a.r0[t] * w[t]
        for m, v in a.X.V.items():
            d = (common + outer) / 2 if m % 4 else common
            row[a.index[z][m]] = v[z] * a.units / S * (1 - d)
        for m, v in ws.rem.items():
            ratio = math.prod(
                1000.0 / (1000 - h)
                for p, h in zip((5, 7, 11), (i, j, k))
                if m[1] % p == 0
            )
            d = common if m[1] % 5 else 0
            row[a.index[z][m]] = float(v) * a.units * ratio * (1 - d)
        row[a.gap] = 1.0
        return row, a.units * a.X.ms[z] / a.X.mod

    @lru_cache(None)
    def reduced(z, i):
        common, outer = discount(z, i)
        width = a.pars[5, 0][2] + 1
        w = a.wts[5, z].copy()
        w[:width] *= outer
        w[width:] *= common
        return w

    def evaluate(params, order):
        raw = oldeval(params, order)
        z, i, j, k, p, t = params
        if not discount(z, i)[1]:
            return raw
        assert (p, t) == (5, 0)
        raw = raw.copy()
        # Telescope B_0 on the order restricted to labels prime to 5.
        suborder = order[prime_to_five[order]]
        a.pars[5, 0][0] = len(suborder)
        first, _, third, *rest = a.inp(*params)
        a.out.fill(0.0)
        lib.price(first, reduced(z, i).ctypes.data, third, suborder.ctypes.data, *rest)
        a.out[:] = np.maximum(raw - a.out, 0.0)
        a.pars[5, 0][0] = len(order)
        return a.out

    a.lowbase, a.eval = low, evaluate


def model(stem):
    tag = "J"
    if option == "--joint0003":
        tag, cut = stem.split("-")
        assert tag in ("J", "N", "S", "A", "B", "C", "F")
        word = "0100003"
    elif option == "--regions1000":
        branch, cut = stem.split("-")
        assert branch in ("N", "A", "C", "F", "Z")
        tag = "F" if branch == "Z" else branch
        word = "0101000"
    elif option == "--force66":
        branch, cut = stem.split("-")
        tag = branch if len(branch) == 1 else "F"
        word = "0100.00" if len(branch) == 1 else "0100" + branch[0] + "00"
    elif use_agreement:
        first, tag, cut = stem.split("-")
        assert first in ("0", "1") and tag in ("J", "S", "N")
        word = "000" + first + "100"
    elif "-" in stem:
        prefix, cut = stem.split("-")
        assert prefix in ("3", "5", "J") or (prefix == "0" and option == "--even66b")
        last = "00" if option == "--odd88" else "03"
        word = "010" + str(region60) + ("." if prefix == "J" else prefix) + last
    else:
        assert not region60
        word, cut = "0130100", stem
    # Recreate the decreasing diagrams at common resolution 256 x 243.
    # We prescribe the pure prices separately on the original regions.
    grid = domain(cut)
    g = ws.rows.enumerate_labels()
    for m in set(g[0][0]) - set(grid[0][1]):
        del g[0][0][m]
    assert set(g[0][0]) == set(grid[0][1])
    points = []
    for z, ((widths, j), fees) in grid.items():
        assert j == 5
        for t, w in enumerate(widths):
            x = z % 3 + 3 * t
            if x % 2 != z // 3:
                x += 243
            points.extend(x + 486 * r for r in range(w))
    ws.g = g
    ws.U = ws.rows.Domain(sorted(points), 8, 5)
    ws.C = ws.jf.FastCheck(ws.U, ws.g)
    a = ws.Full()
    for z, ((widths, j), fees) in grid.items():
        assert a.X.ms[z] == sum(widths)
        for m, cost in fees.items():
            a.X.V[m] = tuple(cost if r == z else v for r, v in enumerate(a.X.V[m]))
        if cut[0] in "35" and z >= 3:
            a.X.f[z] = refine(ws.rows, a.X, z)
    a.fix({28: 0, 40: 0, **ws.fix(word)})
    if cut == "LSX":
        blocked = {108: (3, 5), 162: (0, 1)}
    elif cut.endswith("S"):
        blocked = {486: (0, 1)}
    else:
        blocked = {}
    if len(cut) == 4:
        if cut[3] == "B":
            blocked[96] = (8 - int(cut[0]),)
        if cut[3] == "O":
            blocked[192] = (8 - int(cut[0]),)
        if cut[3] == "D":
            blocked[256] = (3,)
    if "." in word:
        blocked[66] = (0, 1)
    if tag in "SABCF":
        a.fix({150: 0})
    elif tag == "N":
        blocked[150] = (0,)
    if tag in "ABCF":
        a.fix({100: 3 if tag == "A" else 0})
    if tag in "CF":
        a.fix({250: 3 if tag == "C" else 0})
    if option == "--force66":
        if branch.endswith("x"):
            blocked[198] = (1,)
        if branch.endswith("y"):
            a.fix({198: 1})
    if option == "--regions1000" and branch == "Z":
        blocked[126] = (1,)
    joint = tag if option in ("--joint0003", "--force66", "--regions1000") else None
    install(a, int(word[3]), tag == "S", joint)
    for m, zones in blocked.items():
        for z in zones:
            a.opt.changeColBounds(a.lv[m][z], 0, 0)
    # Insert no multipliers. Each tuple below only specifies a test.
    with gzip.open(files[stem]) as f:
        for record, _ in json.load(f):
            if record[0] != "p":
                continue
            assert record[6:8] == [5, 0]
            order = ws.np.array([a.ids[v] for v in record[-1]], ws.np.int32)
            a.add(record[1], tuple(record[3:6]), order)
    a.opt.setOptionValue("presolve", "on")
    a.opt.setOptionValue("solver", "ipm")
    return a


def run(stem):
    a = model(stem)
    v = a.primal()
    name = stem + (".gz" if v > 5e-5 else ".tmp.gz")
    with gzip.open(ws.folder / name, "wt") as f:
        json.dump(a.dump(), f, default=int)
    for cached in (a.lowbase, a.inp, a.parameter):
        cached.cache_clear()
    print(stem, len(a.keys), round(float(v), 9), flush=True)


if __name__ == "__main__":
    for stem in keys:
        run(stem)
        gc.collect()
