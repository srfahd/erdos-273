"""Weighted exclusions for intersections of 40 with 16 in 339."""

from collections import Counter
import gzip, json, sys
from itertools import product
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from adaptive339 import check as av
from adaptive339.check import prev, F, S, rows

free = {x for x in range(144) if all(x % m != b for m, b in av.HEAD.items())}
g = rows.enumerate_labels()
for m in (36, 72):
    del g[0][0][m]


assert g[1][0][40] == (3, 0, 1, 0, 0)
g[1][0][40] = (4, 0, 1, 0, 0)


def domain(a, b):
    return sorted(x for x in free if x % 36 != a and x % 72 != b)


def signature(a, b):
    U = domain(a, b)
    tags = list(zip(rows.profiles(U, 4, 2), *(rows.third(U, m) for m in g[0][0])))
    return tuple(tuple(sorted(tags[i : i + 3])) for i in (0, 3))


cases = [(0, 11), (11, 0), (11, 2), (11, 35)]


def classify():
    signatures = {signature(*pair): pair for pair in cases}
    count = Counter()
    for a, b in product(range(36), range(72)):
        A = {x for x in free if x % 36 == a}
        B = {x for x in free if x % 72 == b}
        if not (A - B and B - A):
            continue
        if a % 2 == b % 2 == 0 or (a % 4 == 2 and b % 2 == 1):
            continue
        count[signatures[signature(a, b)]] += 1
    assert count == dict(zip(cases, [36, 54, 18, 4]))
    print("Pairs", sorted(count.items()), "total", sum(count.values()))


class Verify(av.Verify):
    def __init__(self, mode, groups=g):
        U = domain(*mode)
        self.X = prev.Check(U, groups)
        for z in range(3):
            for m in (96, 192, 768, 256, 162, 486):
                # The joint price uses the larger free domain of adaptive339.
                # All six individual prices must be unchanged in every even region.
                price = (
                    F(1, 3 * m)
                    if m == 256
                    else F(7, 8 * m) if m in (162, 486) else F(1, m)
                )
                assert self.X.V[m][z] == prev.upper(price)
        self.pairs = {p: prev.Pair(U, groups, p) for p in (5, 7, 11)}
        self.l = sorted(self.pairs[5].labels)
        self.zms = list(prev.rem)
        self.obs = self.l + list(self.X.V) + self.zms
        self.m3 = [m % 3 == 0 if type(m) == int else bool(m[0]) for m in self.obs]
        self.code = "0"
        self.cap = None

    def q(self, h):
        z, v, w = super().q(h)
        if z == 5:
            v = v.copy()
            for m in (30, 42, 60):
                v[self.obs.index(m)] = 0
        return z, v, w

    def tree(self, f, entry):
        if len(entry) == 3:
            return [self.replay(f, entry)]
        m, children = entry
        assert m not in f and m in self.X.labels and not m % 3
        opts = [0, 1, 2] if m in (30, 42, 60) else [0, 1, 2, 5]
        used = {z for n, z in f.items() if not n % 3}
        key = lambda z: z if z in used else (z // 3, self.X.tags[z])
        assert all(int(z) in opts for z in children)
        assert set(map(key, opts)) == {key(int(z)) for z in children}
        return [
            v
            for j, child in children.items()
            for v in self.tree({**f, m: int(j)}, child)
        ]


def run():
    classify()
    with gzip.open(here / "cert.json.gz", "rt") as f:
        trees = json.load(f)
    for mode in cases:
        test = Verify(mode)
        for z in (0, 3):
            test.nrows = test.vary = 0
            fixed = {10: 0, 22: 0, 28: 0, 40: 0, 88: z}
            margins = test.tree(fixed, trees[str(mode)][str(z)])
            print(
                "pair",
                mode,
                "88 parity",
                z // 3,
                "leaves",
                len(margins),
                "rows",
                test.nrows,
                "adaptive",
                test.vary,
                "margin floor at 10^15",
                min(margins) * 10**15 // 1,
                flush=True,
            )
        av.Verify.compute.cache_clear()
    print("PASS")


if __name__ == "__main__":
    run()
