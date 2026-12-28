"""Enumerate the F0 extensions and recompute every distinct discount from its label list."""

from itertools import product
from collections import Counter
import gzip, json, sys
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Enable assertions")
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from close150 import check as c
from close150.confirm import domain, factors
from close210.manifest import names

here = Path(__file__).resolve().parent
cuts = names(here)
choices = Counter()
for x, y, z, p, q, r in product(*(5 * [(0, 1, 3, 5)] + [(0, 3)])):
    if y < 2:
        cut = str(y) + (str(z) if z < 2 else "S")
    elif x < 2:
        cut = "LSX"
    elif x != y:
        cut = f"{x}{y}X"
    else:
        cut = f"{x}{y}{z}"
        if z != 0:
            cut += "B" if p != 8 - x else "O" if q != 8 - x else "D" if r == 0 else "T"
    choices[cut] += 1
assert set(choices) == set(cuts) and sum(choices.values()) == 2048
rows = set()
for cut in cuts:
    n = [81, 81]
    if cut[0] in "01":
        n[int(cut[0])] -= 3
        if cut[1] in "01":
            n[int(cut[1])] -= 1
    elif cut[0] in "35" and cut[2] in "01":
        n[int(cut[2])] -= 1
    assert n == [len(domain(cut)[i][0][0]) for i in [0, 1]]
    for path in here.glob(cut + "-*.gz"):
        key = path.stem.split("-")[1]
        data = json.load(gzip.open(path))
        for k, m in data:
            if k[0] == "p" and k[1] < 2:
                _, z, l, u, d, *rest = k
                rows.add((n[z], key, z, l, u, d, cut))
print(len(rows), "rows", len(cuts), "grids")
for n, key, z, l, u, d, cut in rows:
    s, h, p, j = map(int, key)
    xs = [a for a in range(4) if a % (1 << (l - 1)) == u]
    widths = []
    for q in xs:
        labels = [10, 250]
        if z == 0:
            labels += [150, 30]
            if q % 2 == h:
                labels += [60]
        if q % 2 == p:
            labels += [100]
        if q == s:
            labels += [40]
        widths.append(
            sum(8 if m == 250 else 40 if m in (100, 150) else 200 for m in labels)
        )
    widths.sort()
    top = n - 72 if z == j else 0
    matrix = [[w + 200 * (i < top) for w in widths] for i in reversed(range(n))]
    A = sum(max(0, w - 1000) for row in matrix for w in row)
    B = [[max(0, min(w, 800) - d) for w in row] for row in matrix]
    D, P, E = c.losses(key, z, l, u, d, n, "F0")
    alt, altern = factors(cut, z, l, u, key, d, "F0")
    assert E == F(A, (1000 - d) * len(xs) * n)
    assert A == (88 * (n - 72) if key == "1110" and z == 0 and 1 in xs else 0)
    for i in range(3):
        length = 2 ** (2 - i)
        for out, seq, total in [(False, B[:27], B[:1]), (True, B[27:], B)]:
            k = min(length, len(xs))
            pure = F(sum(sum(row[:k]) for row in total), (1000 - d) * k * len(total))
            assert P[i, out] == altern[int(out)][i] == pure
            if len(xs) < length:
                value = F()
            else:
                value = F(
                    sum(sum(row[length // 2 : length]) for row in seq),
                    (1000 - d) * (length - length // 2) * len(seq),
                )
            assert D[i, out] == alt[int(out)][i] == value
print("extensions", sum(choices.values()) * 8 * 4)
numbers = Counter(k[0] for f in here.glob("*.gz") for k, v in json.load(gzip.open(f)))
one = {
    line[0]: int(line[-1])
    for line in map(str.split, (here / "replay.txt").read_text().splitlines())
    if len(line) == 7
}
two = {
    line[0]: int(line[-1])
    for line in map(str.split, (here / "confirm.txt").read_text().splitlines())
    if len(line) == 2 and "-" in line[0]
}
assert set(one) == set(two) == {f.stem for f in here.glob("*.gz")}
assert all(0 < one[k] <= two[k] for k in one)
print("records", sorted(numbers.items()))
print("certificates", len(one))
for result in (one, two):
    name = min(result, key=result.get)
    print("minimum", name, result[name])
print("PASS")
