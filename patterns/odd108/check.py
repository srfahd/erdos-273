"""Parity of 108 in the (11, 2) signature of configuration 339."""

import sys, gzip, json
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from parity339 import check as parity


class Verify(parity.Verify):
    def __init__(self):
        super().__init__(11, 2)
        assert self.X.ms == [21, 21, 20, 0, 0, 4]
        assert self.X.tags[0] == self.X.tags[1]
        # An even 96 cannot serve region 5. Zero out the price both in
        # individual tests and in the subsequent joint optimization.
        self.X.V[96] = (*self.X.V[96][:5], 0)

    def q(self, h):
        z, v, w = super().q(h)
        if z == 5:
            assert v[self.obs.index(96)] == 0
            for m in (66, 108):
                v[self.obs.index(m)] = 0
        return z, v, w

    def tree(self, f, entry):
        if len(entry) == 3:
            return [self.replay(f, entry)]
        m, children = entry
        assert m in (30, 42, 60, 66, 96, 108) and m not in f
        options = [0, 1, 2]
        if all(a % 3 or z > 1 for a, z in f.items()):
            options.remove(1)
        assert sorted(map(int, children)) == options
        return [v for j in options for v in self.tree({**f, m: j}, children[str(j)])]


if __name__ == "__main__":
    test = Verify()
    with gzip.open(here / "cert.json.gz", "rt") as f:
        trees = json.load(f)
    assert len(trees) == 2
    for z, tree in zip((0, 3), trees):
        test.nrows = test.vary = 0
        values = test.tree({10: 0, 22: 0, 28: 0, 40: 0, 88: z}, tree)
        print(
            "88 parity",
            z // 3,
            "leaves",
            len(values),
            "rows",
            test.nrows,
            "adaptive",
            test.vary,
            "margin floor at 10^15",
            int(min(values) * 10**15),
            flush=True,
        )
    print("PASS")
