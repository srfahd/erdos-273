"""Enumerate the propagation cases and audit the physical address restrictions."""

from collections import Counter
from itertools import product
from math import gcd
import gzip
import json
import check

if not __debug__:
    raise RuntimeError("Enable assertions")
check.install()
tags = check.names()
assert tags == [
    "330-1", "462-1", "378-1", "336-1", "270-1",
    "112-0", "448-0", "352-0", "180-0", "88-7", "112-7", "Q0", "Q2"
]
regions = (0, 1, 3, 5)
cases = Counter()
for args in product(
    regions, regions, regions, regions, (1, 3, 5), range(9), range(2), range(2),
    regions, range(4)
):
    *first, q112, large448, large352, z180, q88 = args
    # Slot 8 at 112 denotes small parity. For 448 and 352, 1 means large.
    keep = [z == 1 for z in first] + [
        q112 < 8, large448, large352, z180 == 0, q88 % 2 == 0, q112 % 2 == 0
    ]
    if all(keep):
        # Exchange the two even quarters when the quarter of 112 is 2.
        assert (q112 % 4) in (0, 2)
        q = q88 ^ (q112 % 4)
        assert q in (0, 2)
        cases["Q" + str(q)] += 1
    else:
        cases[tags[keep.index(False)]] += 1
assert set(cases) == set(tags) and sum(cases.values()) == 442368

def expected(m, x, i):
    if m == 198:
        return x % 6 != 4
    if m == 420:
        return x % 12 == 4
    if m == 270 and x % 6 == 0:
        return False
    if m == 88:
        if i < 9 or i == 10:
            return x % 2 == 0
        if i == 9:
            return x % 4 == 2
        return x % 8 == (0 if i == 11 else 4)
    if m == 112:
        if i == 10:
            return x % 4 == 2
        if i >= 11:
            return x % 8 == 0
    step = (330, 462, 378, 336, 270, 112, 448, 352, 180).index(m)
    condition = x % 6 == 4 if step < 5 else (x % 6 == 0 if step == 8 else x % 2 == 0)
    return i < step or (condition == (i > step))

projections = 0
records = Counter()
measurements = {}
for i, tag in enumerate(tags):
    for m in (88, 112, 180, 198, 270, 330, 336, 352, 378, 420, 448, 462):
        g = gcd(m, 144)
        projected = {x % g for x in range(144) if expected(m, x, i)}
        assert projected and projected == {
            r for r in range(g) if check.allowed(m, r, check.code, i, "555T")
        }
        projections += 1
    with gzip.open(check.here / (tag + ".gz")) as stream:
        file = json.load(stream)
    records.update(k[0] for k, v in file)
    n = u = 0
    for k, v in file:
        if k[0] != "p":
            continue
        _, z, level, r, *rest = k
        union = z == 1 and set(range(r, 8, 2 ** (level - 1))) <= {0, 2, 4, 6}
        assert (check.trial.key(k, check.code, "555T")[1] is not None) == union
        n += 1
        u += union
    measurements[tag] = n, u

print("file first failure or final quarter, tests, union tests")
for tag in tags:
    print(tag, cases[tag], *measurements[tag])
print("placements", sum(cases.values()), "projections", projections)
print("records", sorted(records.items()), "union tests", sum(u for n, u in measurements.values()))
for mode in ("fast", "signed"):
    header, *body = (check.here / (mode + ".txt")).read_text().splitlines()
    rows = [s.split() for s in body]
    assert header == "case tests union margin" and [row[0] for row in rows] == tags
    for tag, n, u, v in rows:
        assert measurements[tag] == (int(n), int(u)) and int(v) > 0
    print(mode, "minimum", min((int(v), tag) for tag, n, u, v in rows))
print("PASS")
