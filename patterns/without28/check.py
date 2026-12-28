"""Restrictions in a hypothetical cover without 28 on the (6,10) domain."""

import gzip, json, sys
from itertools import product
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.check import Replay, prices, core, update
from choice389.lift import free, fits


class Without(Replay):
    def __init__(self):
        super().__init__(6, 10)
        assert self.X.ms == [24, 24, 0, 3, 0, 8]
        assert self.X.tags[0] == self.X.tags[1]
        self.skip = None

    def make(self, *args):
        z, v, w = super().make(*args)
        v = v.copy()
        v[self.obs.index(28)] = 0
        if self.skip and z == self.skip[1]:
            v[self.obs.index(self.skip[0])] = 0
        return z, v, w


def records():
    for path in (
        "3",
        "5",
        "03",
        "05",
        "000",
        "003",
        "013",
        "0103",
        "0105",
        "01000",
        "01010",
    ):
        yield path, dict(zip((30, 42, 22, 60, 66), map(int, path))), None
    base = {30: 0, 42: 1, 22: 0}
    for m, zs in ((70, (3,)), (66, (3, 5)), (96, (0, 1, 3))):
        for z in zs:
            yield f"{m}={z}", {**base, m: z}, None
    for m, z in product((88, 100), (0, 3)):
        yield f"{m}=3,112={z}", {**base, m: 3, 112: z}, None
    for m, z in ((22, 1), (70, 1), (88, 1), (100, 0)):
        yield f"private{m}={z}", {**base, m: 0}, (m, z)


def run():
    assert update is not None
    core.K, core.E = prices.table(update, core)
    forest = json.load(gzip.open(here / "cert.json.gz"))
    r = Without()
    stats = []
    for key, f, skip in records():
        r.skip = skip
        result = r.test(forest.pop(key), {10: 0, 40: 0, **f})
        stats.append(result)
        print(key, *result, flush=True)
    assert not forest
    print(
        "leaves",
        len(stats),
        "tests",
        sum(n for n, _, _ in stats),
        "shapes",
        sum(h for _, h, _ in stats),
        "margin floor at 10^15",
        min(m for _, _, m in stats),
        flush=True,
    )
    P = free(6, 10)
    hits = 0
    for a, b in product((6, 30), range(72)):
        Q = free(a, b)
        good = b % 6 in (0, 1, 2, 4) and b % 24 != 22 and (a + b) % 36 != 0
        assert fits(P, Q) == bool(good)
        if good:
            hits += 1
            assert Q[3:] == P[3:]
            assert sum(map(len, Q[0])) < 8 and sum(map(len, Q[2])) == 0
    assert hits == 86
    print("pairs", hits)
    print("PASS")


if __name__ == "__main__":
    run()
