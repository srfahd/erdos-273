"""Whole-region certificates with one exceptional row modulo 81."""

import gzip
import json
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.check import Replay, Check, Pair, core, update, free, rows, rem
from high389 import prices

core.K, core.E = prices.table(update, core)


class Removed(Replay):
    def __init__(self, z):
        A = set(free(10, 6))
        U = rows.Domain(
            [u for u in range(1296) if u % 144 in A and u % 162 != 4 * z], 4, 4
        )
        g = rows.enumerate_labels()
        for m in (36, 72, 162):
            del g[0][0][m]
        self.X = Check(U, g)
        assert self.X.ms == [216 - 8 * (z == 0), 216 - 8 * (z == 1), 0, 36, 0, 54]
        self.pair = {5: Pair(U, g, 5)}
        self.l = sorted(self.pair[5].labels)
        self.zms = list(rem)
        self.obs = self.l + list(self.X.V) + self.zms
        self.m3 = [m % 3 == 0 if type(m) == int else bool(m[0]) for m in self.obs]
        self.code = "0"
        self.cap = None


def verify():
    mods = (30, 42, 22, 60, 66, 70, 88)
    sets = {"000.103": ("0000103", "0001103"), "0001000": ("0001000",)}
    grids = {"c35": Replay(10, 6), "r0": Removed(0), "r1": Removed(1)}
    paths = {f.stem: f for f in here.glob("*.gz")}
    assert set(paths) == {w + "-" + k for w, k in product(sets, grids)}
    counts = []
    print("file word region162 tests H floor")
    for tag, file in sorted(paths.items()):
        group, key = tag.split("-")
        cert = json.load(gzip.open(file))
        assert all(k[0] == "H" or k[-3:-1] == [5, 0] for k, v in cert)
        for word, z in product(sets[group], key[1:]):
            fixed = {10: 0, 28: 0, 40: 0, **dict(zip(mods, map(int, word)))}
            if key[0] == "c":
                fixed[162] = int(z)
            n, h, v = grids[key].test(cert, fixed)
            print(tag, word, z, n, h, v, flush=True)
            assert v > 0
            counts.append(v)
    print("checks", len(counts), "minimum", min(counts))
    print("PASS")


if __name__ == "__main__":
    verify()
