"""Audit binary and ternary permutations, positions and compulsory lengths."""

from collections import Counter
import gzip
from itertools import product
import json
from math import gcd

import check

if not __debug__:
    raise RuntimeError("Enable assertions")


def normalize(a, b, j):
    # 112 on even eighth a, 88 on quarter b, 270 on ninth j.
    u = b ^ 2 if a % 4 == 2 and b % 2 == 0 else b
    y = int(j % 3 != 0)
    return u, y


split = Counter(normalize(*p) for p in product(range(0,8,2), range(4), range(9)))
assert sum(split.values()) == 144 and set(split) == set(product(range(4), range(2)))
print("normalized", sorted(split.items()))


def projections(u):
    code = (*check.base,u,0)
    for m in (88,112,198,270,330,336,396,420):
        g = gcd(144,m)
        if m == 88:
            expected = {2*u}
        elif m in (112,420):
            expected = {0}
        else:
            expected = set(range(4,g,6))
        assert {r for r in range(g) if check.allowed(m,r,code,None,"555T")} == expected


records = Counter()
tests = Counter()
cells = 0
for u in range(4):
    projections(u)
    cert = json.load(gzip.open(check.here/(str(u)+".gz")))
    for k, v in cert:
        records[k[0]] += 1
        if k[0] != "p":
            continue
        tests[u] += 1
        _, z, level, r, d, e, f, order = k
        if z >= 3:
            continue
        for y, q, j in product(range(2), check.n.columns(level, r), range(9)):
            caps = d, e, f
            pos = {
                10: (0,0), 22: (0,0), 28: (0,0), 30: (0,0),
                40: (2,0), 42: (0,1), 60: (2,1), 66: (0,1),
                100: (2,0), 126: (0,1), 150: (0,0), 250: (0,0),
                270: (0, 1+3*y), 70: (0,0), 210: (0,1), 420: (0,0),
                88: (2*u,0), 112: (0,0),
            }
            active = {
                m for m, (a, b) in pos.items()
                if (2*q-a) % gcd(m,16) == 0 and (z+3*j-b) % gcd(m,27) == 0
            }
            extra = {70,210,420} & active
            plain = active - extra
            L = sum(1000 // gcd(125,m) for m in plain if m % 5 == 0)
            b = sum(m % 7 == 0 for m in plain)
            c = sum(m % 11 == 0 for m in plain)
            Q = check.Q
            H = Q(max(0, min(L,800)-d), 1000-d)
            U = Q(max(0, 1000*b - 7*e), 7*(1000-e))
            V = Q(max(0, 1000*c - 11*f), 11*(1000-f))
            delta = Q(max(0, 1000*(b+len(extra)) - 7*e), 7*(1000-e)) - U
            outside = 4 - len(active & {10,30,40,60})
            J = max(Q(), 1-H-Q(200*outside, 1000-d)) * delta
            assert (H,U,V,J,Q()) == check.physical(z, q, j, caps, (u,y))
            cells += 1
print("records", sorted(records.items()))
print("physical cells", cells)
for mode in ("fast", "signed"):
    header, *lines = (check.here / (mode+".txt")).read_text().splitlines()
    assert header == "quarter ninth tests active base credit total"
    result = {}
    for line in lines:
        u, y, num, active, base, extra, margin = map(int,line.split())
        assert num == tests[u] and base == margin > 0 and extra == active == 0
        result[u,y] = margin
    assert set(result) == set(split)
    print(mode, "minimum", min(result.values()))
print("PASS")
