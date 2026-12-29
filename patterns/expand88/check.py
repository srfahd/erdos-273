"""Enumerate the destinations inside each test of necessity."""

from itertools import product
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from expand88.rules import cases
from col88.check import setup, restrict


def main():
    seen = set()
    floors = []
    print("leaf checks tests H floor")
    last = None
    for cut, label, mask in cases():
        name = f"{cut}-{label}"
        assert name not in seen
        seen.add(name)
        if last != cut:
            last = cut
            R = setup(cut)
            restrict(R, "F", 1)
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
    assert seen == {p.stem for p in here.glob("*.gz")}
    print("minimum", min(floors))
    print("PASS")


if __name__ == "__main__":
    main()
