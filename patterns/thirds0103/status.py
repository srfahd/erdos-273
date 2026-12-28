"""Count stored certificates and regional tests, not disjoint configurations."""

import gzip
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
stages = (
    "force126",
    "force100",
    "locate210",
    "case150",
    "close150",
    "close210",
    "case250",
    "quarters250",
    "strong250",
    "thirds0103",
    "digit210",
    "join210",
)


def count(stage):
    paths = sorted((root / stage).glob("*.gz"))
    tests = 0
    for path in paths:
        with gzip.open(path) as f:
            n = sum(key[0] == "p" for key, multiplier in json.load(f))
        if not n:
            raise ValueError(f"No regional tests in {path}")
        tests += n
    return len(paths), tests


if __name__ == "__main__":
    print("stage certificates tests")
    counts = [count(stage) for stage in stages]
    for stage, c in zip(stages, counts):
        print(stage, *c)
    print("after force100", *map(sum, zip(*counts[2:])))
    print("total", *map(sum, zip(*counts)))
