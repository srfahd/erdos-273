"""Count all assignments at 112 and certify the two physical savings at 5."""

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
from locate210.audit import counts
from strong250.manifest import names


def partition():
    cuts = counts()
    assert set(cuts) == set(names(here))
    keys = {p.stem for p in here.glob("*.gz")}
    totals = Counter()
    for cut, n in cuts.items():
        for code, a in product(("1010", "1110"), range(16)):
            # An odd transformed residue is on the small parity.
            raw = 8 if a % 2 else a // 2
            arm = 8 if raw == 8 else raw % 4 if raw % 2 else 0
            choices = (1, 3) if code == "1110" else (0,)
            for branch in choices:
                matches = []
                for key in keys:
                    if not key.startswith(cut + "-" + code):
                        continue
                    label, side = map(int, key[-2:])
                    if label in (arm, 9) or (label == 7 and arm != 0):
                        if side in (0, branch):
                            matches.append(key)
                assert len(matches) == 1
                totals[matches[0]] += n
    assert keys == totals.keys() and sum(totals.values()) == 2048 * 16 * 3
    print("base tuples", sum(cuts.values()) * 2)
    print("with 112 and the two overlap alternatives for 1110", sum(totals.values()))


def overlaps():
    trials = Counter()
    # Coarse digits for 10,30,40,60,270 and first digits for 100,150.
    for a, b, c, d, e, u, v in product(range(5), repeat=7):

        def bound(*digits):
            # Upper bound on the union of the indicated compulsory cylinders.
            coarse = set(digits)
            return max(
                800, 200 * len(coarse) + 40 * (u not in coarse) + 40 * (v not in coarse)
            )

        if len({a, b, c, d, e}) < 5:
            assert bound(a, b, c, d, e) <= 880
            trials["coarse"] += 1
        elif c in (u, v):
            assert bound(a, b, c, d) <= 840
            for n in range(77, 82):
                assert 40 * (n - 9) >= 120 * (n - 72)
            trials["fine"] += 1
        else:
            assert bound(a, b, d, e) == 800
            trials["other"] += 1
    assert sum(trials.values()) == 5**7
    print("digit assignments", sum(trials.values()), dict(trials))


def records():
    totals = Counter()
    data = {}
    for f in here.glob("*.gz"):
        hist = Counter(k[0] for k, v in json.load(gzip.open(f)))
        assert hist["p"] and set(hist) <= {"p", "D", "H", "eq"}
        totals.update(hist)
        data[f.stem] = hist["p"]
    lines = (here / "replay.txt").read_text().splitlines()
    assert lines[-1] == "PASS"
    assert lines[0].split()[:2] == ["files", str(len(data))]
    margins = {name: int(value) for name, value in map(str.split, lines[1:-2])}
    assert len(lines) == len(data) + 3 and data.keys() == margins.keys()
    assert min(margins.values()) == int(lines[-2].split()[-1]) > 0
    other = (here / "confirm.txt").read_text().splitlines()
    assert other[-1] == "PASS" and len(other) == len(data) + 2
    second = {}
    for name, t, a, c, b, m, v in map(str.split, other[:-2]):
        assert (t, c, m) == ("tests", "terms", "margin")
        assert int(a) == data[name] and int(b) == len(
            json.load(gzip.open(here / (name + ".gz")))
        )
        second[name] = int(v)
    assert second.keys() == margins.keys()
    assert min(second.values()) == int(other[-2].split()[-1]) > 0
    assert all(0 <= margins[name] - second[name] <= 2 for name in data)
    print("files", len(data), dict(totals))
    for label, values in (("replay", margins), ("confirm", second)):
        print(label, "minimum", min(values, key=values.get), min(values.values()))


if __name__ == "__main__":
    partition()
    overlaps()
    records()
    print("PASS")
