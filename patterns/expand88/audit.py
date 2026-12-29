"""Verify the twelve position tests and independently enumerate their common complement."""

from collections import Counter
from functools import reduce
from itertools import product
from math import prod
from operator import and_
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from expand88.rules import cases, cuts


def assignments():
    assert set(cuts) == {"333D", "555D", "333T", "555T"}
    rules = {c: {} for c in cuts}
    for c, name, mask in cases():
        assert name not in rules[c]
        rules[c][name] = mask
    base = rules["333D"]
    assert len(base) == 12 and all(row == base for row in rules.values())
    labels = (112, 196, 352, 448, 330, 396, 462, 126, 210, 336, 378, 180)
    assert set(labels) == {m for mask in base.values() for m in mask}
    # Each bit records one of the twelve comparisons. Intersect the sets
    # of comparisons compatible with the individual coordinates.
    bits = []
    for m in labels:
        places = (0, 3) if m % 3 else (0, 1, 3, 5)
        bits.append(
            [
                (
                    d,
                    sum(
                        1 << i
                        for i, mask in enumerate(base.values())
                        if d in mask.get(m, places)
                    ),
                )
                for d in places
            ]
        )
    hist = Counter()
    residual = set()
    for row in product(*bits):
        hits = reduce(and_, (b for _, b in row))
        hist[hits.bit_count()] += len(cuts)
        if not hits:
            residual.add(tuple(d for d, _ in row))
    assert sum(hist.values()) == 4194304
    assert residual == {(0,) * 7 + (1,) * 4 + (z,) for z in (0, 1)}
    print("placements", sum(hist.values()), "remaining", hist[0])
    print("multiplicities", *sorted(hist.items()))
    print("moduli", *labels)
    for row in sorted(residual):
        print("remaining per geometry", *row)


def compare():
    stats = Counter()
    inputs = {f"{c}-{name}": mask for c, name, mask in cases()}
    left, right = {}, {}
    for filename, scores in (("replay", left), ("confirm", right)):
        lines = (here / f"{filename}.txt").read_text().splitlines()
        assert lines[-1] == "PASS"
        for line in lines[1:-2]:
            if filename == "replay":
                name, checks, tests, shapes, bound = line.split()
                assert int(checks) == prod(map(len, inputs[name].values()))
                entries = json.load(gzip.open(here / (name + ".gz")))
                counts = Counter(k[0] for k, _ in entries)
                assert counts == {"p": int(tests), "H": int(shapes)}
                for k, _ in entries:
                    if k[0] == "p" and k[1] == 1:
                        stats["region1"] += 1
                        stats["interior"] += k[-1][-1] != 88
                stats.update(counts)
                stats["checks"] += int(checks)
            else:
                word, name, bound = line.split()
                assert word == "0100000"
            assert name not in scores and int(bound) > 0
            scores[name] = int(bound)
        assert lines[-2] == f"minimum {min(scores.values())}"
    assert (
        left.keys()
        == right.keys()
        == inputs.keys()
        == {p.stem for p in here.glob("*.gz")}
    )
    assert all(0 <= right[k] - left[k] <= 4 for k in left)
    print("region1 tests with88beforeanother", stats["region1"], stats["interior"])
    print("files checks tests H minimum1 minimum2")
    print(
        len(inputs),
        stats["checks"],
        stats["p"],
        stats["H"],
        min(left.values()),
        min(right.values()),
    )
    print("PASS")


if __name__ == "__main__":
    assignments()
    compare()
