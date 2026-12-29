"""Reconstruct the physical widths and the support of each compulsory group."""

from collections import Counter
import gzip
from itertools import product
import json
from math import gcd

import check

if not __debug__:
    raise RuntimeError("Enable assertions")

Q = check.Q


def widths(z, q, j, caps):
    # Representatives of binary and ternary projections before compression.
    reps = {10: 0, 22: 0, 28: 0, 30: 0, 40: 2, 42: 4, 60: 10, 66: 4,
            70: 0, 100: 2, 112: 0, 126: 10, 150: 0, 210: 4, 250: 0, 270: 0, 420: 0}
    active = {
        m for m, r in reps.items()
        if (2*q-r) % gcd(m,16) == 0 and (z+3*j-r) % gcd(m,27) == 0
    }
    targets = active & {70, 210, 420}
    a, b, c = [
        sum((Q(1, gcd(m, p**4)) for m in active - targets if m % p == 0), Q())
        for p in (5, 7, 11)
    ]
    g, p, r = (Q(1000, 1000-i) for i in caps)
    U, V, W = max(g/5, min(1,(1-a)*g)), min(1,(1-b)*p), min(1,(1-c)*r)
    free = 5 - len(active & {10, 30, 40, 60})
    masses = [min(g/5, max(0, U-k*g/5)) for k in range(free)]
    assert sum(masses) == U and b + Q(len(targets), 7) <= Q(6,7)
    last = min(1, (1-b-Q(len(targets),7))*p)
    area = sum(masses[:-1])*V + masses[-1]*last
    return (1-U, 1-V, 1-W, U*V-area, Q()), targets


def addresses(code):
    specs = {
        10: (2, 0), 22: (2, 0), 28: (4, 0), 30: (6, 0), 40: (8, 2), 42: (6, 4),
        60: (12, 10), 66: (6, 4), 70: (2, 0), 88: (2, 0), 100: (4, 2),
        112: (16, 0), 126: (6, 4), 150: (6, 0), 210: (6, 4), 250: (2, 0),
        270: (6, 0), 420: (12, 0),
    }
    count = 0
    for m in set(check.core.mixed) | set(check.core.domain("555T")[0][1]):
        d, y = specs.get(m, (1, 0))
        g = gcd(144, m)
        assert not g % d
        for x in range(g):
            expected = x % d == y
            if m == 198:
                expected = (x % 6 == 4) == (code[-1] != "N")
            if m == 330 and code[-1] != "N":
                expected = (x % 6 == 4) == (code[-1] == "C")
            if m == 396 and code[-1] == "C":
                expected = x % 6 != 4
            assert bool(check.allowed(m,x,code,None,"555T")) == expected, (m,x)
            count += 1
    return count


records = Counter()
tests = Counter()
groups = Counter()
projections = cells = 0
check.n.physical = check.physical
check.core.factors = lambda *args: check.prev.terms(*args)[:3]
for tag in ("N", "A", "C"):
    code = (*check.code, tag)
    projections += addresses(code)
    cert = json.load(gzip.open(check.here/(tag+".gz")))
    for key, weight in cert:
        records[key[0]] += 1
        if key[0] != "p":
            continue
        tests[tag] += 1
        _, z, level, r, d, e, f, order = key
        original, group = check.request(key, code, "555T")
        if group:
            assert 2000 <= 7*(1000-e) and tuple(order[:2]) == group
            groups[tag,group] += 1
        if z >= 3:
            assert not group
            continue
        common = {70,210,420}
        for q,j in product(range(r,8,2**(level-1)), range(9)):
            caps = d,e,f
            expected, targets = widths(z,q,j,caps)
            common &= targets
            assert expected == check.physical(z,q,j,caps,code[7:])
            cells += 1
        assert set(group) == (common if len(common) == 2 and e <= 714 else set())
print("records", sorted(records.items()))
print("projections", projections, "cells", cells)
print("groups", sorted(groups.items()))
for mode in ("fast", "signed"):
    rows = (check.here / (mode+".txt")).read_text().splitlines()
    assert len(rows) == 3
    for tag, row in zip(("N", "A", "C"), rows):
        name, _, size, _, double, _, margin = row.split()
        assert name == tag and int(size) == tests[tag] and int(margin) > 0
        assert int(double) == sum(v for (n,g),v in groups.items() if n == tag)
    print(mode, "minimum", min(int(r.split()[-1]) for r in rows))
print("PASS")
