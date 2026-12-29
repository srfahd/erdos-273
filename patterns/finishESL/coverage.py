"""Check the index sets of the positive comparisons after the half restrictions."""

from collections import Counter
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

root = Path(__file__).resolve().parents[1]
stages = {
    "short240Y": 7,
    "out240Y": 7,
    "quarter001Y": 5,
    "opposite810Y": 6,
    "quarter600Y": 5,
    "even240Y": 4,
    "odd540Y": 4,
}
rows = {}
needed = set()

for stage, n in stages.items():
    text = (root / stage / "replay.txt").read_text().splitlines()
    assert text[-1] == "PASS"
    group = []
    for line in text:
        parts = line.split()
        if not parts[0].lstrip("-").isdigit():
            continue
        row = (stage, *parts[:n])
        assert row not in rows
        tests, double, margin = map(int, parts[-3:])
        assert 0 <= double <= tests and tests > 0 and margin > 0
        rows[row] = tests, double, margin
        group.append(margin)
    print(stage, len(group), min(group))


def use(stage, *indices):
    key = (stage, *map(str, indices))
    assert key in rows, key
    needed.add(key)


def route(code, h, j, p, u, v, d, k, a):
    # h is the half at 396, j and p are octants at 336 and 400,
    # u is the quarter at 600, and v the position of 240.
    # Exchanging the octants within an odd quarter preserves all
    # tested bands when it moves 400 and 240 simultaneously.
    if code == "001":
        if v < 0 or v >= 10:
            w = v - 10
            if p >= 4 and w % 4 == p % 4 and v >= 10:
                w ^= 4
            use("out240Y", code, j, p % 4, -2, -1, 10 + w, "X")
        elif v % 2 == 0:
            use("short240Y", code, j, p % 4, -2, -1, v, d)
        elif v % 4 == 1:
            use("quarter001Y", -1, -2, -2, -1, v)
        elif u != 3 and h == 0:
            use("quarter001Y", j, p, u, 0, -2)
        elif u == 1 or (u == 0 and p != v ^ 4):
            use("quarter001Y", j, p, u, 1, v)
        else:
            assert u in (0, 2, 3) and (u != 0 or p == v ^ 4)
            treatment = a if u == 0 else 2 if u == 2 or p == v ^ 4 else -1
            use("opposite810Y", j, p, u, 1 if u == 2 else -1, v, treatment)
        return
    assert code == "110" and h == 1
    if u < 2:
        for i in ((1, 2) if u == 1 and p % 4 == 3 else (0,)):
            use("quarter600Y", u, p, -2, i, j)
    elif v < 0 or v >= 10:
        use("quarter600Y", u, p, -3, 0, j)
    elif v % 2 == 0:
        if p % 4 == 3 and d == "N":
            use("even240Y", u, v, p, j)
        else:
            use("short240Y", code, j, p % 4, u, 1, v, d)
    elif v % 4 == 1 or u == 3 or p % 4 == 1:
        use("quarter600Y", u, p, v, 0, j)
    else:
        assert u == 2 and v % 4 == p % 4 == 3
        use("quarter600Y", u, p, v, 3, j)
        if p == v:
            use("quarter600Y", u, p, v, 4, j)
        else:
            use("odd540Y", k, p, v, j)


places = [(-1, "X")] + [(w, "X") for w in range(10, 18)]
for v in range(8):
    places.extend((v, d) for d in (("G", "N") if v % 2 == 0 else ("X",)))
codes540 = ("300",) + tuple(f"{i:03b}" for i in range(8))
count = Counter()
for (code, h), j, p, u, (v, d), k, a in product(
    (("001", 0), ("001", 1), ("110", 1)),
    range(0, 8, 2),
    range(1, 8, 2),
    range(4),
    places,
    codes540,
    range(2),
):
    route(code, h, j, p, u, v, d, k, a)
    count[code] += 1
assert set(rows) == needed
assert sum(count.values()) == 3 * 4 * 4 * 4 * 21 * 9 * 2
for code in sorted(count):
    print(code, "nominal positions", count[code])
print(
    "comparisons",
    len(rows),
    "tests",
    sum(v[0] for v in rows.values()),
    "grouped",
    sum(v[1] for v in rows.values()),
    "minimum",
    min(v[-1] for v in rows.values()),
)
print("PASS")
