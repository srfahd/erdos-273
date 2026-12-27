"""Price the 16 whole-region leaves when modulus 40 is missing."""

import gzip
import json
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.check import Replay, core, prices, update
from choice389.lift import original, free, fits


class Missing40(Replay):
    def make(self, *args):
        z, v, w = super().make(*args)
        # Keep the marginal order, use no charge for the absent class.
        prices = v.copy()
        prices[self.obs.index(40)] = 0
        return z, prices, w


def run():
    assert update is not None, "Supply the 27 December update directory"
    core.K, core.E = prices.table(update, core)
    forest = json.load(gzip.open(here / "cert.json.gz"))
    assert set(forest) == {f"{a}-{b}" for a, b in original}
    records = []
    for a, b in original:
        leaves = forest[f"{a}-{b}"]
        r = Missing40(a, b)
        assert r.obs.count(40) == 1
        assert set(leaves) == set("0135" if b % 2 else "035")
        for z in sorted(leaves):
            fixed = {10: 0, 28: 0, 30: int(z)}
            n, m, margin = r.test(leaves[z], fixed)
            assert margin > 0
            records.append((n, m, margin))
            print(a, b, z, n, m, margin, flush=True)
    print(
        "leaves",
        len(records),
        "tests",
        sum(x[0] for x in records),
        "shapes",
        sum(x[1] for x in records),
        "least margin floor at 10^15",
        min(x[2] for x in records),
    )
    misses = {}
    basis = [free(a, b) for a, b in original]
    for a in range(0, 36, 2):
        for b in range(72):
            D = free(a, b)
            if not any(fits(P, D) for P in basis):
                misses.setdefault(a, []).append(b)
    expected = {
        a: [b for b in range(72) if b % 6 in (3, 5) or b % 24 == 22 or a + b == 36]
        for a in (6, 30)
    }
    assert misses == expected
    assert sum(map(len, misses.values())) == 56
    print("pairs outside transfer", misses)
    print("PASS")


if __name__ == "__main__":
    run()
