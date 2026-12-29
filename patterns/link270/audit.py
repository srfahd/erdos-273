"""Audit the location split, projection and compulsory lengths."""

from collections import Counter
import gzip
from itertools import product
import json
from math import gcd

import check

if not __debug__:
    raise RuntimeError("Enable assertions")


def branch(a, b, d, e, f):
    if a != 1:
        return "N"
    if b % 2:
        return "112-0"
    if b % 4:
        return "112-7"
    if d != 1:
        return "336-1"
    if e != 1:
        return "330-1"
    if f != 1:
        return "396-1"
    return "retained"


# 198, 112, 336, 330, 396
reg = (0, 1, 3, 5)
cases = Counter(branch(*x) for x in product(reg, range(16), reg, reg, reg))
assert sum(cases.values()) == 4096 and cases["retained"] == 4
assert set(cases) - {"retained"} == {f.stem for f in check.here.glob("*.gz")}
print("split", sorted(cases.items()))


def projections(tag):
    S = {0, 1, 3, 5}
    sets = {
        "N": (S-{1}, range(16), S, S, S),
        "112-0": ({1}, range(1,16,2), S, S, S),
        "112-7": ({1}, range(2,16,4), S, S, S),
        "336-1": ({1}, range(0,16,2), S-{1}, S, S),
        "330-1": ({1}, range(0,16,2), {1}, S-{1}, S),
        "396-1": ({1}, range(0,16,2), {1}, {1}, S-{1}),
    }
    for m, opts in zip((198, 112, 336, 330, 396), sets[tag]):
        for r in range(gcd(m,144)):
            c = r if m == 112 else r % 3 + 3*(r % 2)
            if m == 112 or c in S:
                assert check.allowed(m, r, (*check.code, tag, 0), None, "555T") == (c in opts)
    for m, active in ((270, {4,10,16}), (420, {0})):
        assert {r for r in range(gcd(m,144)) if check.allowed(m, r, (*check.code, tag, 0), None, "555T")} == active


records = Counter()
tests = Counter()
cells = 0
for tag in sorted(set(cases) - {"retained"}):
    projections(tag)
    cert = json.load(gzip.open(check.here/(tag+".gz")))
    for k, v in cert:
        records[k[0]] += 1
        if k[0] != "p":
            continue
        tests[tag] += 1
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
            assert (H,U,V,J,Q()) == check.physical(z, q, j, caps, (tag,y))
            cells += 1
print("records", sorted(records.items()))
print("physical cells", cells)
for mode in ("fast", "signed"):
    lines = (check.here / (mode+".txt")).read_text().splitlines()
    result = {}
    for line in lines:
        tag, y, num, margin = line.split()
        assert int(num) == tests[tag] and int(margin) > 0
        result[tag,int(y)] = int(margin)
    assert set(result) == set(product(tests, range(2)))
    print(mode, "minimum", min(result.values()))
print("PASS")
