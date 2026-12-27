"""Whole-region comparisons for three templates with a36 equal to 10."""

import gzip
import json
import sys
from itertools import product
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.check import Replay, core, prices, update
from choice389.lift import free, fits


class No28(Replay):
    def make(self, *args):
        z, v, w = super().make(*args)
        prices = v.copy()
        prices[self.obs.index(28)] = 0
        return z, prices, w


def paths(b, omit):
    if b == 6:
        return ["00", "010", "013", "03", "05", "3", "5"]
    return list("0135" if b == 3 else "035")


def bases(omit):
    return [34, 3, 6]


def transfer(omit):
    templates = [free(10, b) for b in bases(omit)]
    n = 0
    for a, b in product(range(36), range(72)):
        Q = free(a, b)
        good = any(fits(P, Q) for P in templates)
        expected = a not in (6, 30) and a % 6 not in (3, 5)
        assert good == expected, (a, b)
        n += good
    return n


def run():
    assert update is not None, "Supply the 27 December update directory"
    core.K, core.E = prices.table(update, core)
    forest = json.load(gzip.open(here / "cert.json.gz"))
    for omit in (False, True):
        mode = "without28" if omit else "even40"
        records = []
        for b in bases(omit):
            r = (No28 if omit else Replay)(10, b)
            assert r.obs.count(28) == 1
            for path in paths(b, omit):
                fixed = {10: 0, 40: 0} if omit else {10: 0, 28: 0, 40: 3}
                fixed.update(zip((30, 42, 22), map(int, path)))
                cert = forest.pop(f"{mode}-{b}-{path}")
                n, m, margin = r.test(cert, fixed)
                assert margin > 0
                records.append((n, m, margin))
                print(mode, b, path, n, m, margin, flush=True)
        print(
            mode,
            "leaves",
            len(records),
            "tests",
            sum(x[0] for x in records),
            "shapes",
            sum(x[1] for x in records),
            "least margin floor at 10^15",
            min(x[2] for x in records),
        )
        n = transfer(omit)
        print(mode, "pairs", n)
        assert n == 1584
    assert not forest
    print("PASS")


if __name__ == "__main__":
    run()
