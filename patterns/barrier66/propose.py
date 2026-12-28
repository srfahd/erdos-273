"""Numerical proposal for the integral 555T relaxation.

Run with NOTE25 UPDATE OUT WORD [--continuous]. The default uses the 919
constraints from barrier0100. The optional pass adds candidate real caps by
coordinate descent. For 0100103, --overlap runs that pass with the extra
charge from quarters1103. Neither procedure is a proof. Verify the resulting point
independently. The destination seed is the largest share in each published
fractional label. All high rows are optimized afresh.
"""

from pathlib import Path
import math, sys, json, time
from collections import defaultdict
from functools import lru_cache

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from barrier0100.menu import caps, here as source
from columns1100.confirm import domain
from trim162.confirm import histogram
from trim162.refine import refine

word = sys.argv[4]
assert word in ("0100100", "0101100", "0100000", "0101000", "0100103", "0101103")
assert sys.argv[5:] in ([], ["--continuous"], ["--overlap"])
overlap = sys.argv[5:] == ["--overlap"]
if overlap:
    assert word == "0100103"
continuous = bool(sys.argv[5:])
assert Path(sys.argv[3]).resolve() != source
sys.argv = sys.argv[:4]
from force389 import search as ws
from high389 import prices
from priorities.screen import lib, T, np, S
import joint_exact

ws.screen.K, ws.screen.E = prices.table(ws.update, ws.screen)
ws.screen.E = 0
grid = domain("555T")
g = ws.rows.enumerate_labels()
for m in set(g[0][0]) - set(grid[0][1]):
    del g[0][0][m]


def prof(U, A, B):
    result = []
    for z in range(6):
        h = histogram(grid[z][0], A, B) if z in grid else {}
        result.append(
            tuple(
                h.get((a, b), (0, None))[0]
                for a in range(1, A + 1)
                for b in range(B + 1)
            )
        )
    return tuple(result)


ws.rows.profiles = joint_exact.profiles = prof
ws.rows.third = lambda U, m: tuple(
    ws.rows.F(grid[z][1][m], S) if z in grid else ws.rows.F() for z in range(6)
)
ws.g = g
ws.U = ws.rows.Domain([], 8, 5)
ws.C = ws.jf.FastCheck(ws.U, g)
a = ws.Full()
for z, ((widths, j), fees) in grid.items():
    assert a.X.ms[z] == sum(widths)
    for m, cost in fees.items():
        a.X.V[m] = tuple(cost if r == z else v for r, v in enumerate(a.X.V[m]))
    if z >= 3:
        a.X.f[z] = refine(ws.rows, a.X, z)
P = 10**11
forms = list(ws.rows.forms())


def point():
    out = [[m, [[s, P]]] for m, s in dest.items()]
    X = [[] for _ in range(6)]
    for z in a.live:
        for i, j in a.z0.items():
            r = a.x[a.cs[z // 3][j]] / a.mu[j]
            if i in a.ps:
                r += a.x[a.ys[z][i]] / a.mu[i]
            p = max(0, round(float(r / a.units) * P * 0.99999))
            for f in forms:
                if f[-1][0] == i:
                    p = max(p, -sum(X[z][j] * s for j, s in f[:-1]))
            X[z].append(p)
    return [out, X]


@lru_cache(None)
def H(z, d):
    if z > 1:
        return 0.0, 0.0

    def h(v):
        return max(0.0, (min(800, v) - d) / (1000.0 - d))

    base = 208 + 240 * (z == 0)
    return (
        h(base),
        sum(h(base + 40 + 200 * (z == int(word[3])) + 200 * (k == 0)) for k in (0, 1))
        / 2,
    )


no5 = np.asarray([m % 5 != 0 for m in a.set])


@lru_cache(None)
def reduced(z, i):
    c, o = H(z, i)
    width = a.pars[5, 0][2] + 1
    w = a.wts[5, z].copy()
    w[:width] *= o
    w[width:] *= c
    return w


def low(z, caps):
    i, j, k = caps
    common, outer = H(z, i)
    if not continuous:
        w = [float(y) for y in ws.rows.tailweights(a.X.f[z], i, j, k)]
    else:
        w = [
            float(a.X.f[z][(x - 1) * 3 + y])
            / ws.rows.size(x, y)
            * math.prod(
                1000.0 / (1000 - t) if bit else (p - 1000.0 / (1000 - t)) / (p - 1)
                for p, t, bit in zip((5, 7, 11), caps, xyz)
            )
            for x, y, *xyz in T
        ]
    gamma = 1000.0 / (1000 - i)
    row = defaultdict(float)
    for t in a.ps:
        if not T[t][2] and outer:
            d = outer if T[t][0] == 1 else common
            w[t] *= max(0.0, 1.0 - 5 * d / (5 - gamma))
        row[a.ys[z][t]] += w[t]
        row[a.cs[z // 3][a.z0[t]]] += a.r0[t] * w[t]
    row[a.gap] = 1.0
    low = {}
    for m, v in a.X.V.items():
        low[m] = v[z] * a.units / S * (1 - ((common + outer) / 2 if m % 4 else common))
    for m, v in ws.rem.items():
        low[m] = (
            float(v)
            * a.units
            * math.prod(
                1000.0 / (1000 - t) for p, t in zip((5, 7, 11), caps) if m[1] % p == 0
            )
            * (1.0 if m[1] % 5 == 0 else 1.0 - common)
        )
    return row, low


def paid(z, caps, order):
    if not len(order):
        return 0.0
    a.pars[5, 0][0] = len(order)
    a.out.fill(0.0)
    args = (z, *caps, 5, 0)
    raw = a.eval(args, order).sum()
    if not H(z, caps[0])[1]:
        return raw
    short = order[no5[order]]
    if not len(short):
        return raw
    a.pars[5, 0][0] = len(short)
    first, _, third, *rest = a.inp(*args)
    a.out.fill(0.0)
    lib.price(first, reduced(z, caps[0]).ctypes.data, third, short.ctypes.data, *rest)
    return raw - a.out.sum()


menu = caps()
start = time.time()
A, X = json.loads((source / (word + ".json")).read_text())
dest = {
    tuple(m) if type(m) == list else m: max(pairs, key=lambda p: p[1])[0]
    for m, pairs in A
}
# A local search changes these destinations after rounding.
if word == "0101103":
    dest.update({2376: 1, 2662: 0, 3168: 3, 8712: 1, 11616: 3, 16632: 3, 79860: 1})
if continuous and word == "0100000":
    dest.update({810: 1, 4356: 1, 7056: 5})
if continuous and word == "0101000":
    dest.update(
        {
            540: 5,
            810: 1,
            1620: 5,
            3528: 1,
            6336: 3,
            8712: 0,
            9000: 5,
            11250: 0,
            11616: 1,
            12096: 5,
            19008: 3,
            21168: 3,
            24696: 1,
            42336: 3,
            77616: 1,
        }
    )
assert all(dest[m] == 0 for m in (100, 150, 250))
assert set(a.lv) == set(dest)


def active(m, z):
    return dest[m] == (z if (m % 3 == 0 if type(m) == int else m[0]) else 3 * (z // 3))


lo = {}
fi = {}
for z in a.live:
    fi[z] = len(a.keys)
    for c in menu[z]:
        r, lo[z, c] = low(z, c)
        a.con(("p", z, *c), r, lower=0.0)
for key in ("dual", "primal"):
    a.opt.setOptionValue(key + "_feasibility_tolerance", 1.0e-9)
a.opt.setOptionValue("presolve", "on")
a.opt.setOptionValue("solver", "ipm")


def demand(z, c):
    mass = a.X.ms[z] / a.X.mod
    if overlap and z == 0:
        mass += 1000 / ((1000 - c[0]) * 1080)
    return a.units * mass


def RHS(z):
    order = np.array([i for i, m in enumerate(a.set) if active(m, z)], np.int32)
    return np.array(
        [
            demand(z, c)
            - sum(v for m, v in lo[z, c].items() if active(m, z))
            - paid(z, c, order)
            for c in menu[z]
        ]
    )


def upd(z, Y):
    n = len(menu[z])
    a.opt.changeRowsBounds(
        n, np.arange(fi[z], fi[z] + n, dtype=np.int32), Y, np.full(n, 1.0e30)
    )


def solve(tag, reg):
    for z in reg:
        upd(z, RHS(z))
    v = a.primal()
    a.opt.setOptionValue("presolve", "off")
    a.opt.setOptionValue("solver", "simplex")
    print(word, tag, float(v), round(time.time() - start, 3), flush=True)
    if not continuous:
        assert v < -0.002
        (ws.folder / (word + ".json")).write_text(
            json.dumps(point(), separators=(",", ":")) + "\n"
        )
        exit()
    return v


v = solve("initial", a.live)

orders = {
    z: np.array([i for i, m in enumerate(a.set) if active(m, z)], np.int32)
    for z in a.live
}
pools = {z: set(menu[z]) for z in a.live}
extra = {z: [] for z in a.live}


@lru_cache(None)
def fee(z, c):
    return paid(z, c, orders[z])


@lru_cache(None)
def fixed(z, c):
    terms, price = low(z, c)
    return terms, demand(z, c) - sum(
        v for m, v in price.items() if active(m, z)
    )


def improve(z, depth):
    # Between consecutive 5-cap thresholds the unmixed part is
    # multiaffine in u/(1000-u). Interpolate it from eight corners.
    # Mixed fees are evaluated directly at each promising candidate.
    from itertools import product

    def at(c):
        r, b = fixed(z, c)
        return sum(a.x[j] * w for j, w in r.items() if j != 0) - b

    knots = (
        sorted(
            set(
                [
                    0,
                    800,
                    208 + 240 * (z == 0),
                    248 + 240 * (z == 0) + 200 * (z == int(word[3])),
                    min(800, 448 + 240 * (z == 0) + 200 * (z == int(word[3]))),
                ]
            )
        )
        if z < 2
        else [0, 800]
    )
    pts = [[at(c) for c in product([i], (0, 500), (0, 500))] for i in knots]
    vals = {}

    def score(c):
        if c in vals:
            return (vals[c], c)
        k = next(i for i, v in enumerate(knots[1:]) if c[0] <= v)
        i, j, l = (u / (1000.0 - u) for u in c)
        lo = knots[k] / (1000.0 - knots[k])
        hi = knots[k + 1] / (1000.0 - knots[k + 1])
        t = (i - lo) / (hi - lo)

        def bil(q):
            a, b, d, e = q
            return ((1.0 - l) * a + l * b) * (1.0 - j) + ((1.0 - l) * d + l * e) * j

        val = (1 - t) * bil(pts[k]) + t * bil(pts[k + 1])
        if val < 20:
            val += fee(z, c)
        vals[c] = val
        return val, c

    ranked = sorted(score(c) for c in pools[z])
    taken = []
    for val, c in ranked:
        if len(taken) >= depth:
            break
        if any(sum(abs(i - j) for i, j in zip(c, c0)) < 45 for c0 in taken):
            continue
        taken.append(c)
        for step in (
            80,
            40,
            20,
            10,
            5,
            2,
            1,
            0.5,
            0.25,
            0.125,
            0.0625,
            0.03125,
            0.015625,
        ):
            for _ in range(6):
                before = c
                val, c = min(
                    [(val, c)]
                    + [
                        score(c[:i] + (u,) + c[i + 1 :])
                        for i, L in enumerate((800, 6000 / 7, 10000 / 11))
                        for u in (max(0, c[i] - step), min(L, c[i] + step))
                    ]
                )
                if before == c:
                    break
    chosen = []
    for c in sorted(vals, key=vals.get):
        if len(chosen) >= 12 or vals[c] >= -v - 0.0001:
            break
        if any(sum(abs(i - j) for i, j in zip(c, c0)) < 5 for c0 in chosen):
            continue
        chosen.append(c)
        r, b = fixed(z, c)
        real = at(c) + fee(z, c)
        assert abs(real - vals[c]) < 1e-5, (real, vals[c], z, c)
        a.con(("p", z, *c), r, lower=b - fee(z, c))
        extra[z].append(c)
    pools[z].update(sorted(vals, key=vals.get)[:50])
    return min((v0, c) for c, v0 in vals.items())


best = 0.0
for it in range(10):
    depth = 6 if it < 3 else 15
    results = [improve(z, depth) for z in a.live]
    floor = min(results)[0]
    print(
        "step",
        it,
        round(float(v), 8),
        round(float(floor), 8),
        [tuple(round(x, 3) for x in c) for cost, c in results],
        [len(k) for k in extra.values()],
        round(time.time() - start, 1),
        flush=True,
    )
    if floor > best:
        best = floor
        (ws.folder / (word + ".json")).write_text(
            json.dumps(point(), separators=(",", ":")) + "\n"
        )

    if floor >= -v - 0.0001 and depth > 8:
        break
    v = a.primal()

assert best > 0, "No positive margin found"
