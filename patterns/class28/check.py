"""Check 28 on the parity opposite to 40."""

import gzip
import json
import sys
from itertools import product
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.check import Replay, core, prices, update
from choice389.lift import free, fits


def transfer():
    P, Q = free(10, 34), free(10, 3)
    hits = 0
    special = {}
    for a, b in product(range(36), range(72)):
        D = free(a, b)
        good = fits(P, D) or fits(Q, D)
        expected = a not in (6, 30) and a % 6 not in (3, 5)
        if expected and not good:
            special.setdefault(a, []).append(b)
        if b in (6, 30):
            expected = False
        if a in (10, 22, 34) and b % 24 == 22 and (a - b) % 9:
            expected = False
        assert good == expected, (a, b)
        hits += good
    print("pairs", hits)
    print("exceptions for a=10,22,34", {a: special[a] for a in (10, 22, 34)})
    assert hits == 1534


def run():
    assert update is not None, "Supply the 27 December update directory"
    core.K, core.E = prices.table(update, core)
    forest = json.load(gzip.open(here / "cert.json.gz"))
    records = []
    for b in (34, 3):
        r = Replay(10, b)
        paths = ["0", "3", "5"] if b == 34 else ["00", "01", "03", "05", "1", "3", "5"]
        for path in paths:
            fixed = {10: 0, 28: 3, 40: 0}
            fixed.update(zip((30, 42), map(int, path)))
            n, m, margin = r.test(forest.pop(f"{b}-{path}"), fixed)
            assert margin > 0
            records.append((n, m, margin))
            print(b, path, n, m, margin, flush=True)
    assert not forest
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
    transfer()
    print("PASS")


if __name__ == "__main__":
    run()
