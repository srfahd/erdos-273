"""Audit the index of the last nine tuples, independently of proposal searches.

Use the conditional facts in allT and end1110Y as inputs. Read saved transcripts
for the finer region, quarter and parity tests. This checks coverage only.
"""

from collections import Counter, defaultdict
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

root = Path(__file__).resolve().parents[1]
grids = ("330T", "331T", "333D", "333T", "335T", "551T", "553T", "555D", "555T")
zones = "0135"


def rows(module, title="replay"):
    lines = (root / module / (title + ".txt")).read_text().splitlines()
    assert lines[-1] == "PASS"
    for line in lines[:-1]:
        fields = line.split()
        if fields[0] in grids:
            assert int(fields[-1]) > 0
            yield fields


assert sorted(rows("end1110Y", "coverage")) == [[g, "96"] for g in grids]


def choices(char):
    assert char in "ALS"
    return "LS" if char == "A" else char


# List, for each tuple and pair of parities, the actual regional comparisons.
regional = defaultdict(list)
for name in (
    "small270F",
    "small270E",
    "one198F",
    "where270F",
    "large100F",
    "large1102",
):
    for g, k, *tail in rows(name):
        assert len(k) in (4, 5) and k[3] in "013" and k[4:] in ("", "Y", "N")
        label = "E" if k[0] == "1" else "L"
        flags = tail[0] if name in ("small270E", "large1102") else label + "AA"
        assert len(flags) == 3 and flags[0] == label
        if name == "small270F":
            assert len(tail) == 6 and all(int(v) > 0 for v in tail[-4:])
        for b, c in product(choices(flags[1]), choices(flags[2])):
            regional[g, k[:3], b, c].append((name, k))


# Verify the auxiliary exclusions of all three destinations outside R1.
for name in ("loc330F", "loc378F", "loc396F"):
    keys = ["0100Y", "0110Y", "1100Y"]
    if name == "loc330F":
        keys.append("1000Y")
    masks = Counter((g, k, z) for g, k, mask, *_ in rows(name) for z in mask)
    assert masks == Counter(product(grids, keys, "035"))


# Read the last four comparisons. A branch X is unconditional at 5.
ends = Counter()
for g, k, b, *_ in rows("end100F"):
    assert k == "1000Y"
    for p in choices(b):
        ends[g, k, p, "X"] += 1
for g, k, flags, branch, *_ in rows("end110F"):
    assert k == "1100Y" and flags in ("ELA", "ESA") and branch in ("H", "J", "G", "X")
    for code in ("HJG" if branch == "X" else branch):
        ends[g, k, flags[1], code] += 1
for g, k, j, *_ in rows("quarter112F"):
    assert k in ("0100Y", "0110Y") and j in ("0", "1", "3")
    for b in "LS":
        ends[g, k, b, j] += 1
for g, k, b, *_ in rows("last112F"):
    assert k in ("0100Y", "0110Y")
    for p in choices(b):
        ends[g, k, p, "2"] += 1


def owner(g, quarter40, half60, half100, r112, z198, z270, b, c):
    # Before normalizing 40, take 28 at even q in x=2q. Use all eight
    # transformed addresses of 112 modulo 8, including four on the small parity.
    s = quarter40 % 2
    if r112 % 2 or (s == 1 and r112 % 4 == 2):
        return "allT-112"
    if s == half60 == 0:
        return "allT-60"
    if s == half100 == 1:
        return "end1110Y"
    k = f"{s}{half60}{half100}"
    assert k in ("010", "011", "100", "110")
    found = []
    for module, key in regional[g, k, b, c]:
        match270 = (z270 in "35") if key[3] == "3" else (key[3] == z270)
        match198 = len(key) == 4 or ((key[4] == "Y") == (z198 == "1"))
        if match270 and match198:
            found.append(module)
    if (z198, z270) != ("1", "0"):
        assert len(found) == 1
        return found[0]
    assert not found
    if s == 0:
        # Translating the quarter of 40 to zero preserves both half bits.
        j = (r112 // 2 - quarter40) % 4
        codes = str(j)
        name = "last112F" if j == 2 else "quarter112F"
    elif half60 == 0:
        codes, name = "X", "end100F"
    else:
        codes, name = "HJG", "end110F"
    for code in codes:
        test = (g, k + "0Y", b, code)
        assert ends[test] == 1
        seen.add(test)
    return name


seen = set()
total = Counter()
for g in grids:
    counts = Counter(
        owner(g, *case)
        for case in product(
            range(4), range(2), range(2), range(8), zones, zones, "LS", "LS"
        )
    )
    assert sum(counts.values()) == 8192
    print(g, "addresses", sum(counts.values()))
    total.update(counts)
assert seen == set(ends)
for name in sorted(total):
    print(name, total[name])
assert sum(total.values()) == 73728
print("tuples", len(grids), "addresses", sum(total.values()), "remaining", 0)
print("PASS")
