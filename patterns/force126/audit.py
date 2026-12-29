"""Audit the 98,304 tuples excluded from 0100103 by the position of 126."""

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


def check(path=here, fixed100=False, expected_word="0100103"):
    assert expected_word == "0100103" or (expected_word == "0100000" and fixed100)
    sizes = Counter()
    for choice in product(*(regions,) * 5, (0, 3)):
        cut = key(*choice)
        if cut is None:
            cut = str(choice[0]) * 3 + ("T" if choice[-1] else "D")
        placements = {p.stem[0] for p in path.glob(f"?-{cut}.gz")}
        menu = ("J", "NS") if fixed100 else ("J", "NS", "NAB", "NACF")
        assert placements in list(map(set, menu)), (cut, placements)
        # When 126 is free, the fixed100 audit indexes only 100, 150 and 250.
        addr = (None,) if expected_word == "0100000" else (1,)
        for x, y, z, t in product((3,) if fixed100 else (0, 3), regions,
                                  (0, 3), addr if fixed100 else (0, 3, 5)):
            if "J" in placements:
                tag = "J"
            elif y:
                tag = "N"
            elif "S" in placements:
                tag = "S"
            elif x:
                tag = "A"
            elif "B" in placements:
                tag = "B"
            else:
                tag = "C" if z else "F"
            sizes[f"{tag}-{cut}"] += 1
    assert sum(sizes.values()) == (16384 if fixed100 else 98304)
    assert sizes.keys() == {p.stem for p in path.glob("*.gz")}
    print("placements", *sorted(Counter(s[0] for s in sizes).items()))
    print("tuples checked", sum(sizes.values()))

    left, right = {}, {}
    total = Counter()
    for filename, scores in (("replay", left), ("confirm", right)):
        lines = (path / f"{filename}.txt").read_text().splitlines()
        assert lines[-1] == "PASS"
        for line in lines[1:-2]:
            if filename == "replay":
                name, size, checks, tests, shapes, bound = line.split()
                assert int(size) == sizes[name]
                cert = json.load(gzip.open(path / (name + ".gz")))
                stats = Counter(k[0] for k, v in cert)
                assert stats == {"p": int(tests), "H": int(shapes)}
                total.update(stats)
                total.update(checks=int(checks))
            else:
                word, name, bound = line.split()
                assert word == expected_word
            assert name not in scores and int(bound) > 0
            scores[name] = int(bound)
    assert left.keys() == right.keys() == sizes.keys()
    assert all(0 <= right[k] - left[k] <= 4 for k in sizes)
    print("files checks tests H minimum1 minimum2")
    print(len(sizes), total["checks"], total["p"], total["H"],
          min(left.values()), min(right.values()))
    print("PASS")


if __name__ == "__main__":
    check()
