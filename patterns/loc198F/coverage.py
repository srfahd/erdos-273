"""Expand all nominal choices of 198, 270, 352 and 448 after end1110Y."""

from collections import Counter
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

root = Path(__file__).resolve().parents[1]
grids = ("330T", "331T", "333D", "333T", "335T", "551T", "553T", "555D", "555T")
prefixes = ("010", "011", "100", "110")
zones = "0135"
all_cases = Counter(product(grids, prefixes, zones, zones, "LS", "LS"))
left = all_cases.copy()


def add(g, k, flags="LAA"):
    a = "1" if k.endswith("Y") else ("035" if k.endswith("N") else zones)
    b = "35" if k[3] == "3" else k[3]
    assert flags[0] == ("E" if k[0] == "1" else "L")
    for x, y, i, j in product(a, b, *("LS" if r == "A" else r for r in flags[1:])):
        cell = (g, k[:3], x, y, i, j)
        assert left.pop(cell) == 1


for name in (
    "small270F",
    "small270E",
    "one198F",
    "large100F",
    "large1102",
    "where270F",
):
    data = (root / name / "replay.txt").read_text().splitlines()
    assert data[-1] == "PASS"
    start = len(left)
    for line in data:
        if line.split()[0] not in grids:
            continue
        g, k, *rest = line.split()
        assert int(rest[-1]) > 0
        if name == "small270F":
            assert len(rest) == 6 and min(map(int, rest[-4:])) > 0
        if name in ("small270E", "large1102"):
            flags = rest[0]
        else:
            flags = "EAA" if name == "large100F" else "LAA"
        add(g, k, flags)
    assert (start - len(left)) % 4 == 0
    print(name, "assignments removed", (start - len(left)) // 4)

assert left == Counter(product(grids, prefixes, "1", "0", "LS", "LS"))
print(
    "initial",
    len(all_cases) // 4,
    "removed",
    (len(all_cases) - len(left)) // 4,
    "remaining",
    len(left) // 4,
)
for g, k in product(grids, prefixes):
    print(g, k + "0Y")
print("PASS")
