"""Replay the remaining 0130103 comparisons on the reduced grids."""

from collections import Counter
import gzip, json, sys
from itertools import product
from math import gcd, lcm
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.check import Replay, Check, Pair, core, update, free, rows, rem
from high389 import prices
from trim162.refine import refine

core.K, core.E = prices.table(update, core)
live = (0, 1, 3, 5)
A = set(free(10, 6))


def key(x, y, z):
    if y < 2:
        return str(y) + (str(z) if z < 2 else "S")
    if x < 2:
        return "LSX"
    return str(x) + str(y) + (str(z) if x == y else "X")


class Grid(Replay):
    def __init__(self, name, columns=None):
        small = len(name) == 3
        J = 4 if name[-1] in "SX" else 5
        B = 256 if columns else 16
        M = B * 3**J
        W = {}
        for z in live:
            n = 3 ** (J - 1)
            W[z] = (
                [8] * n if z < 2 else ([3] * (n // 3) + [3 if z == 5 else 1] * (n // 3))
            )
        g = rows.enumerate_labels()
        for m in (36, 72):
            del g[0][0][m]
        drop = {}
        for m, ch in zip((108, 162, 486), name if small else "X" + name):
            if ch in "SX":
                continue
            z = int(ch)
            del g[0][0][m]
            del W[z][: 3**J // gcd(m, 3**J)]
            if not small:
                drop[m] = 4 * z + 6 * (m == 486 and name[0] == ch)
        if columns:
            assert small and J == 5
            for m, where in columns.items():
                assert (m in (96, 192) and where in (3, 5)) or (m == 256 and where == 3)
                del g[0][0][m]
            for z in live:
                loss = sum(
                    B // gcd(B, m)
                    for m, d in columns.items()
                    if z == d or (m == 256 and z == 5)
                )
                W[z] = [u * (B // 16) - loss for u in W[z]]
                assert min(W[z]) > 0
        if small:
            # Only the decreasing widths enter the compressed prices.
            pts = []
            for z in live:
                for j, w in enumerate(W[z]):
                    x = z % 3 + 3 * j
                    if x % 2 != z // 3:
                        x += 3**J
                    pts.extend(x + 2 * 3**J * h for h in range(w))
        else:
            pts = [
                x
                for x in range(M)
                if x % 144 in A and all(x % m != r for m, r in drop.items())
            ]
        U = rows.Domain(sorted(pts), 8 if columns else 4, J)
        self.X = Check(U, g)
        for z in live:
            w = sorted(
                Counter(x % 3**J for x in U if 3 * (x % 2) + x % 3 == z).values(),
                reverse=True,
            )
            assert w == W[z]
            for m, p in self.X.V.items():
                n = sum(min(t, B // gcd(m, B)) for t in w[: 3**J // gcd(m, 3**J)])
                val = -((-n * core.S) // lcm(m, M))
                assert val >= p[z]
                if small:
                    self.X.V[m] = tuple(c if i != z else val for i, c in enumerate(p))
                elif z < 2:
                    assert val == p[z]
            if small and z >= 3:
                self.X.f[z] = refine(rows, self.X, z)
        self.pair = {5: Pair(U, g, 5)}
        self.l = sorted(self.pair[5].labels)
        self.zms = list(rem)
        self.obs = self.l + list(self.X.V) + self.zms
        self.m3 = [m % 3 == 0 if type(m) == int else bool(m[0]) for m in self.obs]
        self.code = "0"
        self.cap = None


def verify():
    bykey = {}
    for xyz in product(live, repeat=3):
        bykey.setdefault(key(*xyz), []).append(xyz)
    assert len(bykey) == 17 and set(bykey) == {p.stem for p in here.glob("*.gz")}
    print("leaf tuples checks tests H floor")
    total = checks = 0
    margins = []
    for name in sorted(bykey):
        R = Replay(10, 6) if name == "LSX" else Grid(name)
        cert = json.load(gzip.open(here / (name + ".gz")))
        assert all(k[0] == "H" or k[-3:-1] == [5, 0] for k, v in cert)
        # X means the label is charged at its unrestricted maximum.
        code = "X" + name if len(name) == 2 else name
        fixes = {
            tuple((m, z) for m, z, c in zip((108, 162, 486), xyz, code) if c in "LS")
            for xyz in bykey[name]
        }
        L = []
        for fix in sorted(fixes):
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
                88: 3,
                **dict(fix),
            }
            n, h, v = R.test(cert, f)
            assert v > 0
            L.append(v)
        total += n
        checks += len(L)
        margins.extend(L)
        print(name, len(bykey[name]), len(L), n, h, min(L), flush=True)
    print("tests", total, "checks", checks, "minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    verify()
