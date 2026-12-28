"""Walk both branches of 0101000 and check the recorded margins, without a solver."""

from collections import Counter
import gzip
from itertools import product
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
from loss0100.confirm import key

regions = (0, 1, 3, 5)
choices = {"0": (0,), "1": (1,), "S": (3, 5), "J": regions, "X": (1, 3, 5)}
stats = Counter()


def certificates(folder):
    path = root / folder
    names = {p.stem for p in path.glob("*.gz")}
    n = 0
    for name in names:
        with gzip.open(path / (name + ".gz")) as stream:
            cert = json.load(stream)
        n += sum(k[0] == "p" for k, v in cert)
    values = []
    for transcript in ("replay", "confirm"):
        lines = (path / (transcript + ".txt")).read_text().splitlines()
        assert lines[-1].startswith("PASS")
        scores = {}
        for line in lines:
            fields = line.split()
            if fields[0] == "0101000":
                if folder == "regions1000":
                    name = fields[1]
                else:
                    _, cut, half, address, fixed, _ = fields
                    tag = fixed + "01-SJX"[int(address)] + "01J"[int(half)]
                    name = ("0101000" if folder == "row270" else cut) + "-" + tag
            elif fields[0] in names:
                name = fields[0]
            else:
                continue
            assert name not in scores and int(fields[-1]) > 0
            scores[name] = int(fields[-1])
        assert scores.keys() == names, names ^ scores.keys()
        values.append(scores)
    assert all(abs(values[1][k] - values[0][k]) <= 4 for k in names)
    print(folder, len(names), n, *(min(x.values()) for x in values))
    stats.update(files=len(names), tests=n)
    return names


def remaining_270(cuts, folder):
    space = {c: set(product(regions, regions, (0, 1))) for c in cuts}
    for name in certificates(folder):
        cut, (x, y, h) = name.split("-")
        if folder == "row270":
            assert cut == "0101000"
            cut = "555T"
        for point in product(choices[x], choices[y], (0, 1) if h == "J" else choices[h]):
            space[cut].remove(point)
    assert all(not left or left == {(0, 0, 0)} for left in space.values())
    return {c for c, left in space.items() if left}


print("stage files tests minimum1 minimum2")
regional = certificates("regions1000")
cuts = Counter()
for t in product(regions, regions, regions, regions, regions, (0, 3)):
    cut = key(*t) or str(t[0]) * 3 + ("T" if t[-1] else "D")
    cuts[cut] += 1
assert len(cuts) == 35 and sum(cuts.values()) == 2048
used = set()
pending = Counter()
for cut in cuts:
    for x, y, z, t in product((0, 3), regions, (0, 3), regions):
        code = "N" if y else "A" if x else "C" if z else "F"
        if code == "F" and f"F-{cut}" not in regional:
            if cut == "555T" or t == 1:
                pending[cut] += cuts[cut]
                continue
            code = "Z"
        used.add(f"{code}-{cut}")
assert regional == used and sum(pending.values()) == 352
assert pending.pop("555T") == 4 and len(pending) == 17

# Four nominal destinations at 126. The first two comparisons leave 126 free.
assert remaining_270(["555T"], "row270") == {"555T"}
previous = set(product((0, 1), (0, 1), range(4), regions))
for s, h, p, fixed, q, j in certificates("row270/quarters"):
    assert s == h and fixed == "0"
    for r in {"J": range(4), "1": (1,), "3": (3,), "E": (0, 2)}[q]:
        for f in (regions if j == "J" else (int(j),)):
            previous.remove((int(s), int(p), r, f))
assert previous == set(product((1,), (1,), (0, 2), (0, 1)))
joint = certificates("rows180")
covered = set()
for _, _, q, f in previous:
    for half, offset, t in product(range(2), range(2 - f), regions):
        leaf = f"{f}{half}{offset}"
        if leaf in ("011", "110"):
            leaf += "-S1" if t == 1 else "-N126"
        covered.add(leaf)
assert joint == covered

# All the remaining tuples have 126 in region 1.
keep = remaining_270(pending, "all270")
assert len(keep) == 11 and sum(pending[c] for c in keep) == 332
quarter = {c: set(product((0, 1), (0, 1), range(4))) for c in keep}
for name in certificates("lift270"):
    cut, (s, h, p, q, j) = name.split("-")
    assert s == h and j == "J"
    for r in {"J": range(4), "1": (1,), "3": (3,), "E": (0, 2)}[q]:
        quarter[cut].remove((int(s), int(p), r))
assert {c: x for c, x in quarter.items() if x} == {"333T": {(1, 1, 0), (1, 1, 2)}}
assert pending["333T"] == 1
todo = set(product(quarter["333T"], regions))
for leaf in certificates("last378"):
    for point in product(quarter["333T"], {"N378": (0, 3, 5), "S378": (1,)}[leaf]):
        todo.remove(point)
assert not todo

words = (root / "force66/audit.txt").read_text().split("remaining 6 ")[1].splitlines()[0].split()
assert len(set(words)) == 6
words.remove("0101000")
print("total", stats["files"], stats["tests"])
print("excluded 0101000")
print("remaining", len(words), *words)
print("PASS")
