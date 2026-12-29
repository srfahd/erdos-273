"""Check the assignments and both transcripts."""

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


def assignments():
    counts = Counter()
    for choice in product(*(regions,) * 5, (0, 3)):
        cut = key(*choice)
        if cut is None:
            cut = str(choice[0]) * 3 + ("T" if choice[-1] else "D")
        for _ in product((0, 1), repeat=3):
            counts[cut] += 1
    assert len(counts) == 35 and sum(counts.values()) == 16384
    assert {"F-" + cut for cut in counts} == {p.stem for p in here.glob("*.gz")}
    print("placements", sum(counts.values()))
    return counts


def compare(sizes):
    left, right, total = {}, {}, Counter()
    for filename, scores in (("replay", left), ("confirm", right)):
        lines = (here / (filename + ".txt")).read_text().splitlines()
        assert lines[-1] == "PASS"
        for line in lines[1:-2]:
            if filename == "replay":
                name, size, checks, tests, shapes, bound = line.split()
                assert int(size) == sizes[name]
                cert = json.load(gzip.open(here / f"F-{name}.gz"))
                stats = Counter(k[0] for k, v in cert)
                assert stats == {"p": int(tests), "H": int(shapes)}
                total.update(stats)
                total.update(checks=int(checks))
                for k, mul in cert:
                    if k[0] == "p" and k[1] == 0:
                        total["omission"] += 1
                        assert k[6:8] == [5, 0]
                        assert set((70, 210)) <= set(k[-1])
            else:
                word, name, bound = line.split()
                assert word == "0100000"
            assert name not in scores and int(bound) > 0
            scores[name] = int(bound)
    assert left.keys() == right.keys() == sizes.keys()
    diff = [right[k] - left[k] for k in sizes]
    assert 0 <= min(diff) <= max(diff) <= 5
    print("files checks tests omissions H minimum1 minimum2")
    print(
        len(sizes), total["checks"], total["p"], total["omission"], total["H"],
        min(left.values()), min(right.values()),
    )
    print("difference", min(diff), max(diff))
    print("PASS")


if __name__ == "__main__":
    compare(assignments())
