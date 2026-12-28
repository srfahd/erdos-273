"""Whole-region certificates on a grid with at most one deleted row."""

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
    def __init__(self, z, m):
        A = set(free(10, 6))
        h = m // 18
        assert h in (9, 27)
        U = rows.Domain(
            [u for u in range(144 * h) if u % 144 in A and u % m != 4 * z],
            4,
            4 + int(m == 486),
        )
        g = rows.enumerate_labels()
        for b in (36, 72, m):
            del g[0][0][b]
        self.X = Check(U, g)
        assert self.X.ms == [
            24 * h - 8 * (z == 0),
            24 * h - 8 * (z == 1),
            0,
            4 * h,
            0,
            6 * h,
        ]
        self.pair = {5: Pair(U, g, 5)}
        self.l = sorted(self.pair[5].labels)
        self.zms = list(rem)
        self.obs = self.l + list(self.X.V) + self.zms
        self.m3 = [m % 3 == 0 if type(m) == int else bool(m[0]) for m in self.obs]
        self.code = "0"
        self.cap = None


def verify():
    mods = (30, 42, 22, 60, 66, 70, 88)
    full = Replay(10, 6)
    d0, d1 = Removed(0, 162), Removed(1, 162)
    early = {"c35": full, "r0": d0, "r1": d1}
    late = {"SS": full, "0": d0, "1": d1, "S0": Removed(0, 486), "S1": Removed(1, 486)}
    counts = []
    print("file word region162 region486 tests H floor")
    for folder, groups, grids in (
        (here, ("000.103", "0001000"), early),
        (here / "other", ("013.003", "013.300", "013.500"), early),
        (here / "split", ("013.000", "013.303", "013.503", "0131103"), late),
    ):
        paths = {f.stem: f for f in folder.glob("*.gz")}
        assert set(paths) == {w + "-" + k for w, k in product(groups, grids)}
        for tag, file in sorted(paths.items()):
            group, key = tag.split("-")
            cert = json.load(gzip.open(file))
            assert all(k[0] == "H" or k[-3:-1] == [5, 0] for k, v in cert)
            # Early keys stop after the choice for 162.
            code = {"c35": "S", "r0": "0", "r1": "1"}.get(key, key)
            words = sorted({group.replace(".", h) for h in "01"})
            for word, z, t in product(
                words,
                "35" if code[0] == "S" else code[0],
                "35" if code == "SS" else code[1:] or "-",
            ):
                fixed = {10: 0, 28: 0, 40: 0, **dict(zip(mods, map(int, word)))}
                if code[0] == "S":
                    fixed[162] = int(z)
                if code == "SS":
                    fixed[486] = int(t)
                n, b, v = grids[key].test(cert, fixed)
                print(tag, word, z, t, n, b, v, flush=True)
                assert v > 0
                counts.append(v)
    assert len(counts) == 106
    print("checks", len(counts), "minimum", min(counts))
    print("PASS")


if __name__ == "__main__":
    verify()
