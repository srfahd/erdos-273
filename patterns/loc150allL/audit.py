"""Verify normalizations, coverage and directed rounding."""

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


def run():
    counts = Counter()
    for choice in product(*(regions,) * 5, (0, 3)):
        cut = key(*choice)
        if cut is None:
            cut = str(choice[0]) * 3 + ("T" if choice[-1] else "D")
        for a28, a40, a60, a100 in product(range(2), range(4), range(2), range(2)):
            s, h, k = (a40 - a28) % 2, (a60 - a28) % 2, (a100 - a28) % 2
            shift = (s - a40) % 4
            assert not (a28 + shift) % 2 and (a60 + shift) % 2 == h
            assert (a100 + shift) % 2 == k
            for z126, z250 in product((0, 1, 3, 5), (0, 3)):
                branch = "X" if z250 else ("F" if z126 == 1 else "Y")
                counts[f"{cut}-{branch}{s}{h}{k}"] += 1
    assert len(counts) == 840 and sum(counts.values()) == 524288
    files = {}
    for name in counts:
        common = name[:-4] + "B" if name[-4] != "F" else name[:-3]
        files[name] = common if (here / (common + ".gz")).exists() else name
    assert set(files.values()) == {p.stem for p in here.glob("*.gz")}
    print("placements", sum(counts.values()))
    left, right, total = {}, {}, Counter()
    for filename, scores in (("replay", left), ("confirm", right)):
        lines = (here / (filename + ".txt")).read_text().splitlines()
        if filename == "replay":
            for line in lines[1:-1]:
                name, tests, bound = line.split()
                cert = json.load(gzip.open(here / f"{files[name]}.gz"))
                stats = Counter(k[0] for k, v in cert)
                assert stats["p"] == int(tests)
                total.update(stats)
                assert name not in scores and int(bound) > 0
                scores[name] = int(bound)
            assert (
                lines[-1] == f'PASS {len(scores)} {total["p"]} {min(scores.values())}'
            )
        else:
            assert lines[-1] == "PASS"
            for line in lines[1:-2]:
                name, bound = line.split()
                assert name not in scores and int(bound) > 0
                scores[name] = int(bound)
            assert lines[-2] == f"minimum {min(scores.values())}"
    assert left.keys() == right.keys() == counts.keys()
    diff = [right[k] - left[k] for k in counts]
    assert 0 <= min(diff) <= max(diff) <= 10
    unique = Counter()
    for name in set(files.values()):
        cert = json.load(gzip.open(here / f"{name}.gz"))
        if len(name.split("-")[1]) == 1:
            assert all(k[2:4] == [1, 0] for k, v in cert if k[0] == "p")
        unique.update(k[0] for k, v in cert)
    print("files tests H D eq")
    print(len(set(files.values())), unique["p"], unique["H"], unique["D"], unique["eq"])
    print("comparisons tests H D eq minimum1 minimum2")
    print(
        len(counts),
        total["p"],
        total["H"],
        total["D"],
        total["eq"],
        min(left.values()),
        min(right.values()),
    )
    print("difference", min(diff), max(diff))
    print("PASS")


if __name__ == "__main__":
    run()
