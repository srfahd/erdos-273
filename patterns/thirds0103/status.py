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
    "more210",
    "half70",
    "more70",
    "third420",
    "more420",
    "private40",
    "more40",
    "private60",
    "private30",
    "full331",
    "by112",
    "small96",
    "smallpair",
    "opposite",
    "t355",
    "extend355",
    "oct240",
    "m396",
    "fine70",
    "wide33",
    "large256",
    "large192",
    "zero192",
    "force112",
    "third180",
    "odd180",
    "extra180",
    "double1111",
    "pairs550",
    "lift331",
    "lift1111",
    "lift335",
    "next180",
    "mark336",
    "mark100",
    "g333",
    "all1111",
    "odd333",
    "case000",
    "case555",
    "freeT",
    "bothD",
    "allT",
    "pure576",
    "where180T",
    "inside180T",
    "outside180T",
    "common180T",
    "odd180T",
    "force750T",
    "last240T",
    "locate280T",
    "locate420T",
    "p240T",
    "child280T",
    "hG555T",
    "bands810T",
    "g540T",
    "last810T",
    "away810T",
    "in810T",
    "pair330",
    "marks378",
    "all396",
    "all336",
    "lifts330",
    "why336Y",
    "digit1110Y",
    "parityY",
    "next180Y",
    "end110F",
    "last112F",
    "loc396F",
    "quarter112F",
    "end100F",
    "loc378F",
    "loc330F",
    "where270F",
    "one198F",
    "large100F",
    "large1102",
    "small270F",
    "end555Y",
    "severalY",
    "rest333Y",
    "last333Y",
    "row330Y",
    "quarter001Y",
    "opposite810Y",
    "even240Y",
    "short240Y",
    "out240Y",
    "quarter600Y",
    "odd540Y",
    "move600Y",
    "first600Y",
    "next196Y",
    "away750Y",
    "large600Y",
    "even180Y",
    "G180Y",
    "lifts330Y",
    "G270Y",
    "ninth540",
    "loc1110Y",
    "oddTwins1111",
    "evenTwins333",
    "last555T",
    "odd1111T",
    "even1111T",
    "twins1111",
    "loc1111",
    "finish1011",
    "third1011",
    "one1011",
    "small1011",
    "zero1011",
    "small1111",
    "zero1111",
)


def count(stage):
    paths = sorted((root / stage).rglob("*.gz"))
    # The t records in thirds0103 are auxiliary variables, not test indices.
    tags = ("p", "t") if stage in ("more40", "more70", "more420") else ("p",)
    tests = 0
    for path in paths:
        with gzip.open(path) as f:
            n = sum(key[0] in tags for key, multiplier in json.load(f))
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
