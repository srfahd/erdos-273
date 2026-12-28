"""Exhaust the three partitions without importing the price or geometry modules."""

from collections import Counter
import gzip
from itertools import product
import json
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

root = Path(__file__).resolve().parents[1]
stages = ("regions1103", "rows1103", "quarters1103")
regions = (0, 1, 3, 5)
parities = (0, 3)
names = [{p.stem for p in (root / f).glob("*.gz")} for f in stages]


def grid(x, y, z, a, b, d):
    """Destinations of 108, 162, 486, 96, 192 and 256 in that order."""
    if y < 2:
        return str(y) + (str(z) if z < 2 else "S")
    if x < 2:
        return "LSX"
    if y != x:
        return f"{x}{y}X"
    s = f"{x}{y}{z}"
    if z == 0:
        return s
    if a + x != 8:
        return s + "B"
    if a != b:
        return s + "O"
    return s + ("D" if d == 0 else "T")


frame = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0}
pairs = {10: (6, 22, 30, 70), 22: (6, 30, 46, 70), 34: (6, 22, 30, 46)}
for a, group in pairs.items():
    for b in group:
        fixed = {**frame, 36: a, 72: b}
        rem = [x for x in range(144) if all(x % m != r for m, r in fixed.items())]
        assert sorted(Counter(x % 6 for x in rem).values()) == [4, 6, 24, 24]
        widths = [Counter(x % 9 for x in rem if x % 6 == z) for z in (0, 2, 4)]
        assert sorted(sorted(w.values()) for w in widths) == [[], [1, 3], [3, 3]]

cuts = Counter(grid(*t) for t in product(*([regions] * 5), parities))
assert len(cuts) == 35 and sum(cuts.values()) == 2048
done, pending = Counter(), Counter()
for cut, count in cuts.items():
    for x, y, z, t in product(parities, regions, parities, regions):
        if y:
            tag = "N"
        elif x:
            tag = "A"
        elif z:
            tag = "C"
        elif f"F-{cut}" in names[0]:
            tag = "F"
        elif t != 1:
            tag = "Z"
        else:
            pending[cut] += count
            continue
        done[f"{tag}-{cut}"] += count
assert done.keys() == names[0] and sum(done.values()) + sum(pending.values()) == 131072
print("regional", sum(done.values()), "deferred", sum(pending.values()), "grids", len(pending))

choices = {"0": (0,), "1": (1,), "S": (3, 5), "J": regions, "X": (1, 3, 5)}
addresses = {c: set(product(regions, regions, (0, 1))) for c in pending}
for name in names[1]:
    cut, (x, y, h) = name.split("-")
    halves = (0, 1) if h == "J" else (int(h),)
    for point in product(choices[x], choices[y], halves):
        addresses[cut].remove(point)
assert all(not s or s == {(1, 0, 0)} for s in addresses.values())
left = {cut: pending[cut] for cut, s in addresses.items() if s}
print("extensions", 32 * sum(pending.values()), "deferred", sum(left.values()), "grids", len(left))

# Work in original odd residues. Fix the binary half of 28 and use the
# next binary digit to fix the quarter of 40 inside its own half.
seen = Counter()
for cut, count in left.items():
    for r, s, h, p in product((1, 3), (1, 3, 5, 7), (1, 3), (1, 3)):
        if (s - h) % 4:
            continue
        digits = "".join(str(int((a - r) % 4 != 0)) for a in (s, h, p))
        seen[f"{cut}-{digits}"] += count
assert seen.keys() == names[2]
assert all(seen[n] == 4 * left[n.split("-")[0]] for n in seen)
print("orientations", sum(seen.values()), "normalized", sum(seen.values()) // 4)


def margins(i, file):
    lines = (root / stages[i] / file).read_text().splitlines()
    assert lines[-1] == "PASS"
    scores = {}
    for line in lines:
        v = line.split()
        if i == 0 and v[0] == "0101103":
            name = v[1]
        elif i == 1 and v[0] == "0101103":
            name = v[1] + "-" + v[4] + "01-SJX"[int(v[3])] + "01J"[int(v[2])]
        elif i != 1 and v[0] in names[i]:
            name = v[0]
        else:
            continue
        assert name not in scores and int(v[-1]) > 0
        scores[name] = int(v[-1])
    assert scores.keys() == names[i]
    return scores


total = Counter()
print("stage files tests minimum1 minimum2")
for i, folder in enumerate(stages):
    kinds = Counter()
    for name in sorted(names[i]):
        with gzip.open(root / folder / (name + ".gz")) as stream:
            for k, v in json.load(stream):
                assert type(v) == int and (k[0] == "eq" or v > 0)
                kinds[k[0]] += 1
    a, b = margins(i, "replay.txt"), margins(i, "confirm.txt")
    assert all(0 <= b[n] - a[n] <= 3 for n in a)
    print(folder, len(a), kinds["p"], min(a.values()), min(b.values()))
    total.update(kinds)
print("total", sum(map(len, names)), total["p"])
previous = (root / "last378/audit.txt").read_text().splitlines()
words = next(s.split()[2:] for s in previous if s.startswith("remaining 5 "))
assert previous[-1] == "PASS" and len(set(words)) == len(words) == 5
words.remove("0101103")
print("excluded 0101103")
print("remaining", len(words), *words)
print("PASS")
