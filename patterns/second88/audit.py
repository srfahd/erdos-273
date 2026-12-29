"""Independent partition for 0100000 if the private points of 88 miss region 1."""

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


def index():
    # Coordinates are 108, 162, 486, 96, 192, 256, then 150, 250 and 198.
    # Both 100 and 150 are odd. No assumption on 126, 210, 270 or 352.
    sizes = Counter()
    residual = set()
    for raw in product(*(regions,) * 5, (0, 3)):
        cut = key(*raw)
        if cut is None:
            cut = str(raw[0]) * 3 + ("T" if raw[-1] else "D")
        for y, z, t in product((0, 1), (0, 3), regions):
            if y:
                tag = "N"
            elif z:
                tag = "C"
            elif t >= 3:
                tag = "F35"
            else:
                tag = "F" + str(t)
            name = tag + "-" + cut
            if (here / (name + ".gz")).is_file():
                sizes[name] += 1
            else:
                residual.add(raw + (y, z, t))
    assert residual == {
        (x, x, x, 8 - x, 8 - x, p, 0, 0, 0) for x, p in product((3, 5), (0, 3))
    }
    assert sizes.keys() == {p.stem for p in here.glob("*.gz")}
    assert len(sizes) == 171 and sum(sizes.values()) == 32764
    print(
        "files", len(sizes), "covered", sum(sizes.values()), "remaining", len(residual)
    )
    print("branches", *sorted(Counter(s.split("-")[0] for s in sizes).items()))
    for t in sorted(residual):
        print("remaining", *t)
    return sizes


def compare(sizes):
    left, right = {}, {}
    total = Counter()
    for filename, scores in (("replay", left), ("confirm", right)):
        lines = (here / f"{filename}.txt").read_text().splitlines()
        assert lines[-1] == "PASS"
        for line in lines[1:-2]:
            if filename == "replay":
                name, size, checks, tests, shapes, bound = line.split()
                assert int(size) == sizes[name]
                cert = json.load(gzip.open(here / (name + ".gz")))
                stats = Counter(k[0] for k, v in cert)
                assert stats == {"p": int(tests), "H": int(shapes)}
                for k, _ in cert:
                    if k[0] == "p" and k[1] == 1:
                        total["region1"] += 1
                        total["interior"] += k[-1][-1] != 88
                total.update(stats)
                total.update(checks=int(checks))
            else:
                word, name, bound = line.split()
                assert word == "0100000"
            assert name not in scores and int(bound) > 0
            scores[name] = int(bound)
    assert left.keys() == right.keys() == sizes.keys()
    assert all(0 <= right[k] - left[k] <= 4 for k in sizes)
    print("region1 tests with88beforeanother", total["region1"], total["interior"])
    print("checks tests H minimum1 minimum2")
    print(
        total["checks"], total["p"], total["H"], min(left.values()), min(right.values())
    )
    print("PASS")


if __name__ == "__main__":
    compare(index())
