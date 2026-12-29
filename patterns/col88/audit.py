"""Enumerate the assignments and compare both regional transcripts."""

from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from loss0100.confirm import key, regions


def index():
    # A branch is indexed by the destinations of 150, 250 and 198.
    # The parity of 100 is known independently.
    options = defaultdict(list)
    for path in here.glob("*.gz"):
        tag, cut = path.stem.split("-")
        assert tag in ("J", "N", "C", "F", "F0", "F1", "F35", "F035")
        for a, b, d in product(regions, (0, 3), regions):
            if tag == "J" or (tag == "N" and a) or (tag == "C" and not a and b):
                options[cut, a, b, d].append(path.stem)
            if tag.startswith("F") and a == b == 0:
                if tag == "F" or str(d) in tag[1:]:
                    options[cut, a, b, d].append(path.stem)

    quarter = here.parent / "quarter0000"
    for path in quarter.glob("*.gz"):
        cut, code, mask = path.stem.split("-")
        assert cut in ("333D", "333T", "555D", "555T")
        assert code == "2220J" and mask in ("0", "1", "35")
        for d in map(int, mask):
            options[cut, 0, 0, d].append(path.stem)

    records = Counter()
    deferred = Counter()
    for choice in product(*(regions,) * 5, (0, 3)):
        cut = key(*choice)
        if cut is None:
            cut = str(choice[0]) * 3 + ("T" if choice[-1] else "D")
        for a, b, d in product(regions, (0, 3), regions):
            hits = options[cut, a, b, d]
            assert len(hits) == 1, (choice, a, b, d, hits)
            group = deferred if "-2220J-" in hits[0] else records
            group[hits[0]] += 1
    assert records.keys() == {p.stem for p in here.glob("*.gz")}
    assert deferred.keys() == {p.stem for p in quarter.glob("*.gz")}
    assert sum(records.values()) == 65520 and sum(deferred.values()) == 16
    print("files regional quarter", len(records), len(deferred))
    print("tuples regional quarter", sum(records.values()), sum(deferred.values()))
    print(
        "regional branches", *sorted(Counter(s.split("-")[0] for s in records).items())
    )
    return records


def compare(sizes):
    left, right = {}, {}
    total = Counter()
    for filename, scores in (("replay", left), ("confirm", right)):
        lines = (here / f"{filename}.txt").read_text().splitlines()
        assert lines[-1] == "PASS"
        for line in lines[1:-2]:
            if filename == "replay":
                name, size, checks, tests, shapes, bound = line.split()
                assert int(size) == sizes[name]
                cert = json.load(gzip.open(here / (name + ".gz")))
                stats = Counter(k[0] for k, v in cert)
                assert stats == {"p": int(tests), "H": int(shapes)}
                for k, _ in cert:
                    if k[0] == "p" and k[1] == 0:
                        total["region0"] += 1
                        total["interior"] += k[-1][-1] != 88
                total.update(stats)
                total.update(checks=int(checks))
            else:
                word, name, bound = line.split()
                assert word == "0100000"
            assert name not in scores and int(bound) > 0
            scores[name] = int(bound)
    assert left.keys() == right.keys() == sizes.keys()
    assert all(0 <= right[k] - left[k] <= 4 for k in sizes)
    print("region0 tests with88beforeanother", total["region0"], total["interior"])
    print("checks tests H minimum1 minimum2")
    print(
        total["checks"], total["p"], total["H"], min(left.values()), min(right.values())
    )
    print("PASS")


if __name__ == "__main__":
    compare(index())
