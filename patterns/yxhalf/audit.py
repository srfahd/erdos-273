"""Audit the normalization at 112 and the extra individual condition at seven."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd
import gzip
import json
import check

if not __debug__:
    raise RuntimeError("Enable assertions")
check.install()
cases = Counter()
for q112, q88, h396, j in product(range(0, 8, 2), range(4), range(2), range(9)):
    # Exchange the two even quarters, then the eighths of the selected quarter.
    def perm(q):
        t = q ^ (q112 % 4) if q % 2 == 0 else q
        return t ^ (q112 & 4) if t % 4 == 0 else t

    assert perm(q112) == 0 and perm(1) == 1
    assert {perm(q) for q in range(8)} == set(range(8))
    for k in (2, 4):
        for a in range(k):
            assert len({perm(i) % k for i in range(a, 8, k)}) == 1
    y = int(j % 3 != 0)
    if perm(q88) % 2:
        cases[f"88-{y}"] += 1
    elif h396:
        cases[f"396-{y}"] += 1
    else:
        cases["remaining"] += 1
assert sum(cases.values()) == 288 and cases["remaining"] == 72

counts = Counter()
tests = {}
cells = 0
for target, y in product((88, 396), range(2)):
    code = (*check.prev.base, y)
    for m in (88, 112, 396):
        g = gcd(144, m)
        actual = {r for r in range(g) if check.allowed(m, r, code, target, "555T")}
        if m == 112:
            assert actual == {0, 8}
        else:
            assert actual == {
                r for r in range(g)
                if (r % 2 == 0 if m == 88 else r % 6 == 4)
                and (m != target or r % 4 == 2)
            }
    tag = f"{target}-{y}"
    with gzip.open(check.here / (tag + ".gz")) as stream:
        file = json.load(stream)
    counts.update(k[0] for k, v in file)
    n = u = 0
    for k, v in file:
        if k[0] != "p":
            continue
        _, z, level, r, d, e, f, order = k
        n += 1
        u += z == 1 and level > 1 and r % 2 == 0
        if z >= 3:
            continue
        for q, j in product(range(r, 8, 2 ** (level - 1)), range(9)):
            x = 2 * q
            H, U, V, J, credit = check.physical(z, q, j, (d, e, f), y)
            b = sum((x % 4 == 0, x % 16 == 0, z == 1, z == 1 and j in (0, 3, 6)))
            weight = lambda i: min(Q(1), Q(1000 * (7-i), 7 * (1000-e)))
            assert 1-U == weight(b) and b + 1 + z <= 6
            off = 2 + int(z == 1 and q % 2 == 0) - int(q in (1, 5))
            gap = max(Q(), 1-H-Q(200*off, 1000-d))
            assert J == gap * (weight(b)-weight(b+1+z)) and credit == 0
            cells += 1
    tests[tag] = n, u

print("first failure", sorted(cases.items()))
print("records", sorted(counts.items()))
print("cells", cells, "union tests", sum(u for n, u in tests.values()))
for mode in ("fast", "signed"):
    header, *body = (check.here / (mode + ".txt")).read_text().splitlines()
    rows = [s.split() for s in body]
    assert header == "case tests union margin" and [row[0] for row in rows] == list(tests)
    for tag, n, u, v in rows:
        assert tests[tag] == (int(n), int(u)) and int(v) > 0
    print(mode, "minimum", min((int(v), tag) for tag, n, u, v in rows))
print("PASS")
