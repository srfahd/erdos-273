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


from fractions import Fraction as Q
from columns1100.confirm import domain


def physical():
    for j in range(858):
        values = [Q(max(0, 1000*n-7*j), 7000-7*j) for n in range(5)]
        assert values[4] - values[3] >= values[3] - values[2] >= 0
    for n in range(77, 82):
        portion = Q(n-54, n)
        assert portion > Q(1, 4)
        assert portion * (1 + Q(152, 200)) / 2 > Q(1, 4)
    for s, h, k, q in product(range(4), range(2), range(2), range(4)):
        length = 208 + 200*(q == s) + 200*(q%2 == h) + 40*(q%2 == k)
        assert length <= 648
        if q != s or q%2 != h:
            assert length <= 448 and Q(1, 8)*(1 + Q(800-length, 200)) > Q(1, 4)
    print("caps7 rows quarters", 858, 5, 64)


def run():
    physical()
    counts = Counter()
    for choice in product(*(regions,) * 5, (0, 3)):
        cut = key(*choice)
        if cut is None:
            cut = str(choice[0]) * 3 + ("T" if choice[-1] else "D")
        if cut not in counts:
            for z in range(2):
                widths, e = domain(cut)[z][0]
                assert set(widths) == {128} and 77 <= len(widths)*3**(5-e) <= 81
        counts[cut] += 1
    assert len(counts) == 35 and sum(counts.values()) == 2048
    assert {"J-" + cut for cut in counts} == {p.stem for p in here.glob("*.gz")}
    print("placements", sum(counts.values()))
    left, right, total = {}, {}, Counter()
    for filename, scores in (("replay", left), ("confirm", right)):
        lines = (here / (filename + ".txt")).read_text().splitlines()
        assert lines[-1] == "PASS"
        for line in lines[1:-2]:
            if filename == "replay":
                name, size, checks, tests, shapes, bound = line.split()
                assert int(size) == counts[name]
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
