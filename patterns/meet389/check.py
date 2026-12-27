"""Price case 389 after suppressing 40 in the region assigned to 30."""

import gzip, json, sys
from itertools import product
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.check import Replay, prices, core, update
from choice389.lift import original, free, fits


class Inside(Replay):
    def __init__(self, a, b, t):
        super().__init__(a, b)
        assert t in (0, 1) and self.obs.count(40) == 1
        self.t = t

    def make(self, *args):
        z, v, w = super().make(*args)
        if z == self.t:
            # One designated region is covered without label 40.
            v = v.copy()
            v[self.obs.index(40)] = 0
        return z, v, w


def test(r, branches):
    # Every full triple of placements has exactly one certified prefix.
    seen = set()
    for x in product("03", "0135", "0135"):
        (path,) = [k for k in branches if "".join(x).startswith(k)]
        seen.add(path)
    assert seen == set(branches)
    results = []
    for path in sorted(branches):
        fixed = {10: 0, 28: 3, 30: r.t, 40: 0}
        fixed.update(zip((22, 42, 66), map(int, path)))
        n, h, m = r.test(branches[path], fixed)
        assert m > 0
        results.append((n, h, m))
    return results


basis = original + [(6, 3)]


def geometry():
    roots = [free(a, b) for a, b in basis]
    left = []
    for a, b in product(range(0, 36, 2), range(72)):
        Q = free(a, b)
        if not any(fits(P, Q) for P in roots):
            left.append((a, b))
    assert left == [
        (a, b) for a in (6, 30) for b in range(72) if b % 24 == 22 or a + b == 36
    ]
    print("matched", 1296 - len(left), "unmatched", left)


def report(a, b, t, out):
    print(
        a,
        b,
        t,
        len(out),
        sum(x for x, y, z in out),
        sum(y for x, y, z in out),
        min(z for x, y, z in out),
        flush=True,
    )


def run():
    assert update is not None
    core.K, core.E = prices.table(update, core)
    forest = json.load(gzip.open(here / "cert.json.gz"))
    records = []
    for a, b in basis:
        for t in range(2) if b % 2 else [0]:
            r = Inside(a, b, t)
            out = test(r, forest.pop(f"{a}-{b}-{t}"))
            report(a, b, t, out)
            records += out
    assert not forest
    report("all", "pairs", "total", records)
    geometry()
    print("PASS")


if __name__ == "__main__":
    run()
