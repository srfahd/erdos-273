"""Odd 36 in case 389. The pure label 72 has no prescribed placement."""

from pathlib import Path
import gzip, json, sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.check import Replay, Check, Pair, rows, rem, prices, core, update


def domain():
    head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: 3}

    def relabel(u):
        v = (u + 1) % 144
        if v % 2 and v % 3 != 2:
            v = (v + 64 * (1 - 2 * (v % 3))) % 144
        return v

    V = [u for u in range(144) if all(u % m != r for m, r in head.items())]
    assert len(set(map(relabel, range(144)))) == 144
    return rows.Domain(sorted(map(relabel, V)), 4, 2)


class Odd(Replay):
    def __init__(self):
        U = domain()
        g = rows.enumerate_labels()
        del g[0][0][36]
        assert 72 in g[0][0]
        self.X = Check(U, g)
        assert self.X.ms == [24, 20, 0, 6, 0, 9]
        self.pair = {p: Pair(U, g, p) for p in (5, 7, 11)}
        self.l = sorted(self.pair[5].labels)
        self.zms = list(rem)
        self.obs = self.l + list(self.X.V) + self.zms
        self.m3 = [m % 3 == 0 if type(m) == int else bool(m[0]) for m in self.obs]
        assert 72 in self.X.V and self.obs.count(72) == 1
        self.code = "0"
        self.cap = None


def paths(path=""):
    if path in ("", "0", "01"):
        for z in "0135":
            yield from paths(path + z)
    else:
        yield path


def run():
    assert update is not None, "Supply the 27 December update directory"
    core.K, core.E = prices.table(update, core)
    r = Odd()
    forest = json.load(gzip.open(here / "cert.json.gz"))
    assert sorted(forest) == sorted(paths()) and len(forest) == 10
    for path in paths():
        fixed = {10: 0, 28: 3, 40: 3}
        fixed.update(zip((30, 42, 66), map(int, path)))
        tests, shapes, margin = r.test(forest[path], fixed)
        assert margin > 0
        print(
            "path",
            path,
            "tests",
            tests,
            "shapes",
            shapes,
            "margin floor at 10^15",
            margin,
            flush=True,
        )
    print("PASS")


if __name__ == "__main__":
    run()
