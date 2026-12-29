"""Audit the cases, placement counts and directed rounding."""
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
    for r in (3, 5):
        for a70 in range(1, 70, 2):
            lifts = [x for x in range(420) if x % 6 == r and x % 70 == a70]
            assert len(lifts) == 2 and {x % 4 for x in lifts} == {1, 3}
    print("traces", 2*35)
    counts = Counter()
    for choice in product(*(regions,) * 5, (0, 3)):
        cut = key(*choice)
        if cut is None:
            cut = str(choice[0]) * 3 + ("T" if choice[-1] else "D")
        counts[cut] += 2
    assert len(counts) == 35 and sum(counts.values()) == 4096
    assert {"J-" + cut for cut in counts} == {p.stem for p in here.glob("*.gz")}
    print("placements", sum(counts.values()))
    left, right, total = {}, {}, Counter()
    for filename, scores in (("replay", left), ("confirm", right)):
        lines = (here / (filename + ".txt")).read_text().splitlines()
        assert lines[-1] == "PASS"
        for line in lines[1:-2]:
            if filename == "replay":
                name, size, checks, tests, shapes, bound = line.split()
                assert 2 * int(size) == counts[name]
                cert = json.load(gzip.open(here / f"J-{name}.gz"))
                stats = Counter(k[0] for k, v in cert)
                assert stats == {"p": int(tests), "H": int(shapes)}
                total.update(stats)
                total.update(checks=int(checks))
            else:
                word, name, bound = line.split()
                assert word == "0101100"
            assert name not in scores and int(bound) > 0
            scores[name] = int(bound)
        assert int(lines[-2].split()[-1]) == min(scores.values())
    assert left.keys() == right.keys() == counts.keys()
    diff = [right[k] - left[k] for k in counts]
    assert 0 <= min(diff) <= max(diff) <= 5
    print("files checks tests H minimum1 minimum2")
    print(len(counts), total["checks"], total["p"], total["H"],
          min(left.values()), min(right.values()))
    print("difference", min(diff), max(diff))
    print("PASS")


if __name__ == "__main__":
    run()
