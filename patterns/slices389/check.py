"""Private points in the two odd regions of the pair (6,10)."""

import gzip, json, sys
from itertools import product
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.check import Replay, prices, core, update


class Slices(Replay):
    def __init__(self, side):
        super().__init__(6, 10)
        assert self.X.ms == [24, 24, 0, 3, 0, 8]
        assert self.X.tags[0] == self.X.tags[1] and side in (0, 1)
        self.side = side

    def make(self, z, i, j, k, p, t, order):
        z, v, w = super().make(z, i, j, k, p, t, order)
        v = v.copy()
        if z == 0:
            v[self.obs.index(28)] = 0
        if z == self.side:
            v[self.obs.index(40)] = 0
        return z, v, w


def run():
    assert update is not None
    core.K, core.E = prices.table(update, core)
    forest = json.load(gzip.open(here / "cert.json.gz"))
    for side in (0, 1):
        r = Slices(side)
        stats = []
        for a, b in product((0, 1, 3, 5), repeat=2):
            if (a, b) == (0, 1):
                continue
            f = {10: 0, 28: 0, 40: 0, 30: a, 42: b}
            key = f"{side}{a}{b}"
            row = r.test(forest.pop(key), f)
            stats.append(row)
            print(key, *row, flush=True)
        print(
            "side",
            side,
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
    assert not forest
    print("PASS")


if __name__ == "__main__":
    run()
