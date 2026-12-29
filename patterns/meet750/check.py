"""Enumerate the destinations inside each test of necessity."""

from itertools import product
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from meet750.rules import cases
from col88.check import setup, restrict


@cache
def bounds(z, d, locations):
    assert z in (0, 1) and 0 <= d <= 800
    base = 200 * (2 - z) + 40 * (z == 0) + 8 + 8 * (z in locations)

    def loss(n):
        return Q(max(0, min(800, n) - d), 1000 - d)

    def mean(h, p):
        return (
            sum(
                loss(
                    base
                    + 200 * (q == 0)
                    + 200 * (z == 0 and q % 2 == h)
                    + 40 * (q % 2 == p)
                )
                for q in range(4)
            )
            / 4
        )

    edge = 2 * min(mean(h, p) for h, p in product(range(2), repeat=2)) - loss(base)
    assert loss(base) <= edge <= loss(800)
    return edge, loss(base)


def main():
    seen = set()
    floors = []
    print("leaf checks tests H floor")
    previous = None
    for cut, label, mask in cases():
        name = f"{cut}-{label}"
        assert name not in seen
        seen.add(name)
        if cut != previous:
            R = setup(cut)
            previous = cut
        restrict(R, "F", 1, loss=lambda z, d: bounds(z, d, mask[750]))
        fixed = {m: 0 for m in (10, 22, 28, 30, 40, 60, 66, 70, 88, 100, 150, 198, 250)}
        fixed[42] = 1
        if cut.endswith("D"):
            fixed[256] = 0
        assert not fixed.keys() & mask.keys()
        cert = json.load(gzip.open(here / (name + ".gz")))
        margins = []
        for dest in product(*mask.values()):
            f = {**fixed, **dict(zip(mask, dest))}
            assert f.keys() <= set(R.obs)
            n, j, v = R.test(cert, f)
            assert v > 0
            margins.append(v)
        floors.append(min(margins))
        print(name, len(margins), n, j, min(margins), flush=True)
        R.make.cache_clear()
        del R.make
    assert seen == {p.stem for p in here.glob("*.gz")}
    print("minimum", min(floors))
    print("PASS")


if __name__ == "__main__":
    main()
