"""Audit 0100000 with 100 odd and 150 absent or even."""

from collections import Counter
import gzip
from itertools import product
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from loss0100.confirm import key, regions
from odd150Z.routes import vector


def run():
    sizes = Counter()
    for choice in product(*(regions,) * 5, (0, 3)):
        cut = key(*choice)
        if cut is None:
            cut = str(choice[0]) * 3 + ("T" if choice[-1] else "D")
        for y, z in product((3, 5), (0, 3)):
            sizes["Z-" + cut] += 1
    assert len(sizes) == 35 and sum(sizes.values()) == 8192
    sources = Counter(vector(name[2:]) for name in sizes)
    assert set(sources) == set(here.glob("*.gz")) | {
        path for path in sources if path.parent.name == "odd100Z"
    }
    assert len(sources) == 20
    print(
        "geometries", len(sizes), "vectors", len(sources), "tuples", sum(sizes.values())
    )
    left, right, total = {}, {}, Counter()
    for filename, scores in (("replay", left), ("confirm", right)):
        lines = (here / (filename + ".txt")).read_text().splitlines()
        assert lines[-1] == "PASS"
        for line in lines[1:-2]:
            if filename == "replay":
                name, size, checks, tests, shapes, bound = line.split()
                assert int(size) == sizes[name]
                cert = json.load(gzip.open(vector(name[2:])))
                stats = Counter(k[0] for k, v in cert)
                assert stats == {"p": int(tests), "H": int(shapes)}
                total.update(stats)
                total.update(checks=int(checks))
            else:
                word, name, bound = line.split()
                assert word == "0100000"
            assert name not in scores and int(bound) > 0
            scores[name] = int(bound)
    assert left.keys() == right.keys() == sizes.keys()
    assert all(0 <= right[k] - left[k] <= 4 for k in sizes)
    print("checks tests H minimum1 minimum2")
    print(
        total["checks"], total["p"], total["H"], min(left.values()), min(right.values())
    )
    print("PASS")


if __name__ == "__main__":
    run()
