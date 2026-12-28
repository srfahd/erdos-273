"""Integer comparison for 0130100, with rank-zero discounts on the whole regions."""

from collections import defaultdict
from copy import copy
from fractions import Fraction as Q
from functools import lru_cache
import gzip, json, sys
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from rows103.check import Replay, Grid, key, live, core


def select(x, y, z, a, b, c):
    k = key(x, y, z)
    if k[:2] not in ("33", "55") or k[-1] == "0":
        return k, ()
    t = 8 - x
    if a != t:
        return k + "B", ()
    if b != t:
        return k + "O", ()
    if x == z:
        return k, ("quarters",)
    return k + ("D" if c == 0 else "T"), ()


def setup(name):
    if name == "LSX":
        return Replay(10, 6)
    if len(name) <= 3:
        return Grid(name)
    t = 8 - int(name[0])
    cuts = {"B": {}, "O": {96: t}, "D": {96: t, 192: t}, "T": {96: t, 192: t, 256: 3}}
    return Grid(name[:3], cuts[name[-1]])


def fix(name, case):
    x, y, z, a, b, c = case
    if name == "LSX":
        return ((108, x), (162, y))
    if name.endswith("S"):
        return ((486, z),)
    if len(name) <= 3:
        return ()
    return {"B": ((96, a),), "O": ((192, b),), "D": ((256, c),), "T": ()}[name[-1]]


def install(R, sixty=0, extra150=False, bounds=None):
    assert sixty in (0, 1)
    # Separate the outer strip a=1 from a>=2.  With the labels prime to
    # five first in relative order, their increments integrate B_0.
    base = R.pair[5]
    depth = max(t[1] for t in base.labels.values())
    bands = []
    for outer in (True, False):
        part = copy(base)
        part.f = [
            [v if (i <= depth) == outer else 0 for i, v in enumerate(row)]
            for row in base.f
        ]
        part.events = {}
        bands.append(part)
    old = R.make

    @lru_cache(None)
    def discount(z, i, j, k, p, t, order):
        assert (p, t) == (5, 0) and z in live
        _, vals, w = old(z, i, j, k, p, t, order)
        if z > 1:
            return z, vals, w
        vals = vals.copy()
        w = w.copy()
        if bounds is not None:
            edge, lo = bounds(z, i)
        else:
            bonus = 40 if extra150 and z == 0 else 0
            lo = Q(max(0, 200 * (2 - z) + bonus - i), 1000 - i)
            hi = Q(max(0, 200 * (3 - z) + bonus - i), 1000 - i)
            edge = lo + (hi - lo) * Q(3 if z == sixty else 1, 2)
            if extra150 and sixty == z == 0:
                edge = min(edge, (hi + Q(800 - i, 1000 - i)) / 2)
        D = edge, lo
        assert 0 <= lo <= D[0] <= 1 - Q(200, 1000 - i)
        if not D[0]:
            return z, vals, w
        perm = sorted((R.l[x] for x in order), key=lambda m: m % 5 == 0)
        for part, d in zip(bands, D):
            if not d:
                continue
            pp = part.prices(z, {5: i, 7: j, 11: k}, 0, perm)
            for u, m in enumerate(R.l):
                if m % 5:
                    vals[u] -= int(d * max(0, pp[m] - 1))
                    assert vals[u] >= 0
        for u, m in enumerate(R.obs[len(R.l) :], len(R.l)):
            if type(m) == int:
                d = sum(D) / 2 if m % 4 == 2 else lo
            else:
                d = lo if m[1] % 5 else Q()
            vals[u] -= int(d * vals[u])
        for r, (a, b, c, _, _) in enumerate(core.T):
            if not c:
                d = D[int(a > 1)]
                ratio = 1 - 5 * d / (5 - Q(1000, 1000 - i))
                assert 0 <= ratio <= 1
                w[r] = -((-w[r] * ratio) // 1)
        return z, vals, w

    R.make = discount


def verify(names=None):
    leaves = defaultdict(list)
    other = defaultdict(int)
    for case in product(live, live, live, live, live, (0, 3)):
        name, where = select(*case)
        if where:
            other[name] += 1
        else:
            leaves[name].append(case)
    assert other == {"333": 2, "555": 2}
    assert sum(map(len, leaves.values())) == 2044 and len(leaves) == 31
    assert set(leaves) == {p.stem for p in here.glob("*.gz")}
    print("leaf tuples checks tests H floor")
    margins = []
    total = 0
    for name in sorted(leaves if names is None else names):
        R = setup(name)
        install(R)
        cert = json.load(gzip.open(here / (name + ".gz")))
        fixes = {fix(name, case) for case in leaves[name]}
        L = []
        for extra in sorted(fixes):
            f = {
                10: 0,
                28: 0,
                40: 0,
                30: 0,
                42: 1,
                22: 3,
                60: 0,
                66: 1,
                70: 0,
                88: 0,
                **dict(extra),
            }
            assert f.keys() <= set(R.obs)
            n, h, v = R.test(cert, f)
            assert v > 0
            L.append(v)
        total += n
        margins.extend(L)
        print(name, len(leaves[name]), len(L), n, h, min(L), flush=True)
        R.make.cache_clear()
        del R.make
    print("tests", total, "checks", len(margins), "minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    verify()
