"""Enumerate the assignments at the five labels and check the transcripts."""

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
from placeFZ.rules import cases


def assignments():
    counts = Counter()
    for choice in product(*(regions,) * 5, (0, 3)):
        cut = key(*choice)
        if cut is None:
            cut = str(choice[0]) * 3 + ("T" if choice[-1] else "D")
        counts[cut] += 1
    assert len(counts) == 35 and sum(counts.values()) == 2048
    sizes, totals, histogram = {}, Counter(), Counter()
    labels = (198, 210, 270, 330, 126)
    for cut, count in sorted(counts.items()):
        masks = list(cases(cut))
        for name, mask in masks:
            assert name not in sizes and mask.keys() <= set(labels)
            sizes[name] = count * prod(map(len, mask.values()))
            totals[int(name.split("-")[0])] += sizes[name]
        for values in product(regions, repeat=len(labels)):
            t, u, v, w, x = values
            loc = dict(zip(labels, values))
            hits = [
                int(name.split("-")[0])
                for name, mask in masks
                if all(loc[m] in allowed for m, allowed in mask.items())
            ]
            assert len(hits) == len(set(hits))
            assert (210 in hits) == (u != 1)
            assert (270 in hits) == (v in (3, 5))
            assert (330 in hits) == (w in (3, 5))
            assert (126 in hits) == (u == 1 and v in (0, 1) and x != 1)
            assert (not hits) == (u == x == 1 and v in (0, 1) and w in (0, 1))
            histogram[len(hits)] += count
    assert sizes.keys() == {p.stem for p in here.glob("*.gz")}
    assert sum(histogram.values()) == 2097152 and histogram[0] == 32768
    print("full assignments", sum(histogram.values()), "remaining", histogram[0])
    print("multiplicities", *sorted(histogram.items()))
    print("tuples by test", *sorted(totals.items()))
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
