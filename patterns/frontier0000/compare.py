"""Evaluate the signed margins of eight fixed trials, including negative values."""

from itertools import product
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from joint0003.check import setup, install, bounds


def vector(R, name):
    # Use the same input as choice389.Replay.test but retain the signed value.
    tests, shapes = [], []
    ids = {m: j for j, m in enumerate(R.l)}
    for (tag, *args), v in json.load(gzip.open(here / (name + ".gz"))):
        assert type(v) == int and v > 0
        if tag == "p":
            z, s, i, j, k, p, t, order = args
            assert (s, p, t) == (2, 5, 0) and sorted(order) == R.l
            tests.append(([z, i, j, k, p, t, [ids[m] for m in order]], v))
        else:
            assert tag == "H" and len(args) == 2
            z, d = args
            assert z in (0, 1, 2, 3, 5) and 0 <= d < len(R.X.forms)
            shapes.append((z, d, v))
    assert tests
    return tests, shapes, []


def run():
    names = set()
    print("geometry 198 floor00 floor01 floor10 floor11")
    for cut in ("333D", "333T", "555D", "555T"):
        R = setup(cut)
        install(R, bounds=lambda z, d: bounds("F", z, d))
        fixed = {m: 0 for m in (10, 22, 28, 30, 40, 60, 66, 70, 88, 100, 150, 250)}
        fixed.update({42: 1, 126: 1, 210: 1})
        if cut.endswith("D"):
            fixed[256] = 0
        for z in (0, 1):
            name = f"{cut}-{z}"
            names.add(name)
            trial = vector(R, name)
            floors = []
            for a, b in product((0, 1), repeat=2):
                f = {**fixed, 198: z, 270: a, 330: b}
                assert f.keys() <= set(R.obs)
                floors.append(R.check(f, trial) * 10**15 // 1)
            print(cut, z, *floors, flush=True)
        R.make.cache_clear()
        del R.make
    assert names == {p.stem for p in here.glob("*.gz")}


if __name__ == "__main__":
    run()
