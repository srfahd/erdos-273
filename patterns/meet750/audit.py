"""Audit the remaining tuples, both transcripts and the binary bound at 750."""

from collections import Counter
from fractions import Fraction as Q
import gzip, json, sys
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from meet750.rules import cases
from meet750.confirm import saving


def index():
    expected = set(product(("333D", "333T", "555D", "555T"), (0, 1), (0, 1, 3, 5)))
    marks, sizes = set(), {}
    for cut, suffix, mask in cases():
        name = f"{cut}-{suffix}"
        assert name not in sizes
        assert {m for m, r in mask.items() if r == (0,) and m != 750} == {
            112,
            196,
            330,
            352,
            396,
            448,
            462,
        }
        assert {m for m, r in mask.items() if r == (1,) and m != 750} == {
            126,
            210,
            336,
            378,
        }
        assert len(mask) == 13 and mask[180] == (0, 1)
        assert tuple(map(int, suffix)) == mask[750]
        for x, y in product(mask[180], mask[750]):
            triple = cut, x, y
            assert triple not in marks
            marks.add(triple)
        sizes[name] = len(mask[180]) * len(mask[750])
    assert marks == expected
    assert sizes.keys() == {p.stem for p in here.glob("*.gz")}
    print("files tuples", len(sizes), len(marks))
    return sizes


def transcripts(sizes):
    left, right = {}, {}
    total = Counter()
    for filename, scores in (("replay", left), ("confirm", right)):
        lines = (here / f"{filename}.txt").read_text().splitlines()
        assert lines[-1] == "PASS"
        for line in lines[1:-2]:
            if filename == "replay":
                name, checks, tests, shapes, bound = line.split()
                assert int(checks) == sizes[name]
                cert = json.load(gzip.open(here / (name + ".gz")))
                stats = Counter(k[0] for k, _ in cert)
                assert stats == {"p": int(tests), "H": int(shapes)}
                for k, _ in cert:
                    if k[0] == "p" and k[1] == 1:
                        total["region1"] += 1
                        total["interior"] += k[-1][-1] != 88
                total.update(stats)
            else:
                word, name, bound = line.split()
                assert word == "0100000"
            assert name not in scores and int(bound) > 0
            scores[name] = int(bound)
        assert lines[-2] == f"minimum {min(scores.values())}"
    assert left.keys() == right.keys() == sizes.keys()
    assert all(0 <= right[k] - left[k] <= 4 for k in sizes)
    print("region1 tests with88beforeanother", total["region1"], total["interior"])
    print(
        "tests H minimum1 minimum2",
        total["p"],
        total["H"],
        min(left.values()),
        min(right.values()),
    )


def orientations():
    count = 0
    for z, suffix, d in product((0, 1), ("0", "1", "35"), range(801)):
        outer, lo, a, b = saving(d, z, suffix)
        assert 0 <= lo == a == b <= outer <= Q(800 - d, 1000 - d)
        for t, h, p in product(range(4), range(2), range(2)):
            paid = []
            for q in range(4):
                length = 200 + 8
                if z == 0:
                    length += 200 + 40 + 200 * (q % 2 == h)
                if z in tuple(map(int, suffix)):
                    length += 8
                length += 200 * (q == t) + 40 * (q % 2 == p)
                paid.append(max(0, min(800, length) - d))
            assert min(paid) >= lo * (1000 - d)
            assert sum(paid) >= 2 * (outer + lo) * (1000 - d)
            count += 1
    print("binary orientations with caps", count)


if __name__ == "__main__":
    transcripts(index())
    orientations()
    print("PASS")
