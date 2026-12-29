"""Enumerate the assignments at 198 and 396 under the four known restrictions and check the transcripts."""

from collections import Counter
import gzip
from itertools import product
import json
from math import prod
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from loss0100.confirm import key, regions
from odd198Z.rules import cases


def assignments():
    counts = Counter()
    for choice in product(*(regions,) * 5, (0, 3)):
        cut = key(*choice)
        if cut is None:
            cut = str(choice[0]) * 3 + ("T" if choice[-1] else "D")
        counts[cut] += 1
    assert len(counts) == 35 and sum(counts.values()) == 2048
    sizes = Counter()
    for cut, count in sorted(counts.items()):
        masks = list(cases(cut))
        for name, mask in masks:
            assert mask.keys() == {126, 198, 210, 270, 330, 396}
            assert all(len(set(v)) == len(v) for v in mask.values())
        for a, b, y, t in product((0, 1), (0, 1), (3, 5), regions):
            placement = {126: 1, 210: 1, 270: a, 330: b, 198: y, 396: t}
            hits = [
                name
                for name, mask in masks
                if all(placement[m] in allowed for m, allowed in mask.items())
            ]
            assert len(hits) == 1
            sizes[hits[0]] += count
        for name, mask in masks:
            assert sizes[name] == count * prod(map(len, mask.values()))
    assert sum(sizes.values()) == 65536
    assert sizes.keys() == {p.stem for p in here.glob("*.gz")}
    print("placements", sum(sizes.values()))
    print("files", *sorted(Counter(k.split("-")[0] for k in sizes).items()))
    return sizes


def compare(sizes):
    left, right, total = {}, {}, Counter()
    for filename, scores in (("replay", left), ("confirm", right)):
        lines = (here / (filename + ".txt")).read_text().splitlines()
        assert lines[-1] == "PASS"
        for line in lines[1:-2]:
            if filename == "replay":
                name, size, checks, tests, shapes, bound = line.split()
                assert int(size) == sizes[name]
                cert = json.load(gzip.open(here / (name + ".gz")))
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
    print("files checks tests H minimum1 minimum2")
    print(
        len(sizes),
        total["checks"],
        total["p"],
        total["H"],
        min(left.values()),
        min(right.values()),
    )
    print("PASS")


if __name__ == "__main__":
    compare(assignments())
