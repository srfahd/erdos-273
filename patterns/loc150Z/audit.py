"""Enumerate the assignments under the contrary hypothesis at 150."""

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
from loc150Z.routes import groups, vector


def run():
    sizes = Counter()
    paths = {}
    locations = {}
    for choice in product(*(regions,) * 5, (0, 3)):
        cut = key(*choice)
        if cut is None:
            cut = str(choice[0]) * 3 + ("T" if choice[-1] else "D")
        if cut not in locations:
            locations[cut] = list(groups(cut))
        for digit, region in product((0, 3), regions):
            hits = [
                (tag, path)
                for tag, _, _, path in locations[cut]
                if (tag[0] == "O") == (digit == 0)
                and (len(tag) == 1 or str(region) in tag[1:])
            ]
            assert len(hits) == 1
            ((tag, path),) = hits
            name = tag + "-" + cut
            assert path == vector(cut, tag)
            paths[name] = path
            sizes[name] += 1
    assert len(locations) == 35 and sum(sizes.values()) == 16384
    sources = set(paths.values())
    assert sources == set(here.glob("*.gz"))
    print(
        "geometries",
        len(locations),
        "vectors",
        len(sources),
        "tuples",
        sum(sizes.values()),
    )
    print("branches", *sorted(Counter(name.split("-")[0] for name in sizes).items()))
    left, right, total = {}, {}, Counter()
    for filename, scores in (("replay", left), ("confirm", right)):
        lines = (here / (filename + ".txt")).read_text().splitlines()
        assert lines[-1] == "PASS"
        for line in lines[1:-2]:
            if filename == "replay":
                name, size, checks, tests, shapes, bound = line.split()
                assert int(size) == sizes[name]
                cert = json.load(gzip.open(paths[name]))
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
