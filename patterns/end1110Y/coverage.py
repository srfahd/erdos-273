"""Assemble the nine tuples from disjoint projections of the proofs."""

from collections import Counter
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

root = Path(__file__).resolve().parents[1]
strings = ("ELL", "ELS", "ESL", "ESS")
codes = ("000", "001", "110")
regions = ("0", "1")
octants = ("0", "2", "4", "6")
old = ("333D", "555D", "551T", "553T")
new = ("330T", "331T", "333T", "335T", "555T")
cells = Counter()


def read(name, title="replay"):
    lines = (root / name / (title + ".txt")).read_text().splitlines()
    assert lines[-1] == "PASS"
    return lines[:-1]


def add(g, s, c, r="-1", j="-1"):
    for z in regions if r == "-1" else (r,):
        for i in octants if j == "-1" else (j,):
            cells[g, s, c, z, i] += 1


def positive(line):
    v = line.split()
    assert int(v[-1]) > 0 and int(v[-3]) >= int(v[-2]) >= 0
    return v[:-3]


for line in read("next180Y"):
    if line.split()[0] in old:
        add(*positive(line))
for line in read("row330Y"):
    if line.split()[0] in strings:
        add("330T", *positive(line))
for line in read("severalY"):
    if line.split()[0] in ("331T", "335T", "555T"):
        add(*positive(line))

# The 333T-ESL proof excludes each code for both regions and all octants.
# The transfer gives 000. The linked lemmas and final audit give 001 and 110.
zero = [
    line.split() for line in read("next180Y", "transfer") if line.startswith("000 ")
]
assert {(r[1], r[2]) for r in zero} == set(product(regions, "CD"))
assert all(r[3] == r[4] and r[5] == "0" and int(r[6]) > 0 for r in zero)
for name in ("away750Y", "large600Y", "first600Y", "move600Y", "next196Y"):
    read(name)
assert read("finishESL", "coverage")[-3:] == [
    "001 nominal positions 48384",
    "110 nominal positions 24192",
    "comparisons 762 tests 86698 grouped 26634 minimum 130771994",
]
for c in codes:
    add("333T", "ESL", c)
for line in read("rest333Y"):
    if line.split()[0] in strings:
        add("333T", *positive(line))
marks = Counter()
for line in read("last333Y"):
    if line.split()[0] in strings:
        s, a, h, j = positive(line)
        marks[s, j, a, h] += 1
splits = (("-1", "-1"), ("1", "-1"), ("0", "0"), ("0", "1"))
for s, j in product(("ELL", "ELS", "ESS"), octants):
    for a, h in ((("-2", "-1"),) if s == "ELS" else splits):
        assert marks.pop((s, j, a, h)) == 1
    add("333T", s, "001", "0", j)
assert not marks

final = Counter()
for line in read("end555Y"):
    if line.split()[0] in octants:
        j, a, h, n = positive(line)
        final[j, a, h, n] += 1
for j in octants:
    for (a, h), n in zip(splits[:3], ("small", "odd", "even")):
        assert final.pop((j, a, h, n)) == 1
    for n in ("inside", "away" + str(int(j) % 4)):
        assert final.pop((j, "0", "1", n)) == 1
    add("555T", "ESL", "001", "0", j)
assert not final
assert cells == Counter(product(old + new, strings, codes, regions, octants))
for g in sorted(old + new):
    print(g, sum(x[0] == g for x in cells))
print("tuples", len(old + new), "positions", len(cells))
print("PASS")
