"""Enumerate the YX chain and independently recover physical and union widths."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd
import gzip
import json
import check

if not __debug__:
    raise RuntimeError("Enable assertions")
check.install()
stages = list(check.names())
tags = [row[0] for row in stages]
targets = (330, 396, 462, 378)
assert tags == ["270"] + [
    f"{m}-{y}" for m in targets + (112,) for y in range(2)
] + ["H0", "H1"]
regions = (0, 1, 3, 5)
cases = Counter()
for j, a, b, c, d, q in product(range(11), regions, regions, regions, regions, range(9)):
    # j = 9,10 denotes a small location. q = 8 denotes small parity.
    y = int(j % 3 != 0)
    if j >= 9:
        key = "270"
    elif (a, b, c, d) != (1, 1, 1, 1):
        m = next(m for m, z in zip(targets, (a, b, c, d)) if z != 1)
        key = f"{m}-{y}"
    elif q == 8:
        key = f"112-{y}"
    elif q % 2:
        key = f"H{y}"
    else:
        key = "remaining"
    cases[key] += 1
assert set(cases) == set(tags) | {"remaining"}
assert sum(cases.values()) == 25344 and cases["remaining"] == 36


def expected(m, x, i):
    if m == 198:
        return x % 6 == 4
    if m == 420:
        return x % 12 == 4
    if m == 270:
        return x % 6 not in (0, 4) if i == 0 else x % 6 == 4
    if m == 112:
        return i < 5 or (x % 2 == 1 if i == 5 else x % 4 == 2)
    stage = 1 + targets.index(m)
    return i < stage or ((x % 6 == 4) == (i > stage))


@cache
def direct(z, q, j, d, e, f, y):
    active = [10, 22, 70, 88]
    active += [30, 150] if z == 0 else [42, 66, 210]
    if z == 1 and j == y:
        active.append(270)
    if z == 1 and j % 3 == 0:
        active.append(126)
    if q % 2:
        active.append(100)
        if z == 1:
            active.append(60)
    else:
        active.append(28)
    if q % 4 == 1:
        active.append(40)
    active.append(250)
    singles = [m for m in active if m not in (70, 88, 210)]

    def length(p):
        return sum((Q(1, gcd(m, p**3)) for m in singles if m % p == 0), Q())

    def loss(p, cap, length):
        gamma = Q(1000, 1000-cap)
        return 1 - max(gamma / p, min(1, gamma * (1-length)))

    H, U, V = [loss(p, cap, length(p)) for p, cap in zip((5, 7, 11), (d, e, f))]
    removed = len(set(active) & {10, 30, 40, 60})
    outside = Q((4-removed)*200, 1000-d)
    delta = loss(7, e, length(7)+Q(1+z, 7)) - U
    J = max(Q(), 1-H-outside)*delta
    assert (H, U, V, J, Q()) == check.physical(z, q, j, (d, e, f), y)
    return 1 - H


projections = cells = 0
records = Counter()
measurements = {}
for i, (tag, step, y) in enumerate(stages):
    code = (*check.base, y)
    for m in (112, 198, 270, 330, 378, 396, 420, 462):
        g = gcd(m, 144)
        projected = {x % g for x in range(144) if expected(m, x, step)}
        assert projected and projected == {
            r for r in range(g) if check.allowed(m, r, code, step, "555T")
        }
        projections += 1
    with gzip.open(check.here / (tag + ".gz")) as stream:
        file = json.load(stream)
    records.update(k[0] for k, v in file)
    n = u = 0
    for k, v in file:
        if k[0] != "p":
            continue
        _, z, level, r, d, e, f, order = k
        qs = list(range(r, 8, 2 ** (level - 1)))
        union = z == 1 and all(q % 2 == 0 for q in qs)
        _, extra = check.request(k, code, "555T")
        assert (extra is not None) == union
        n += 1
        u += union
        if z >= 3:
            continue
        rows = [[direct(z, q, j, d, e, f, y) for q in qs] for j in range(9)]
        cells += len(qs) * 9
        if union:
            assert all(len(set(row)) == 1 for row in rows)
            v = Q(200, 1000-d)
            pairs = [(min(m, 2*v)-v, m-min(m, 2*v)) for m, *_ in rows]
            for i, seq in enumerate(zip(*pairs)):
                vals = sorted(seq, reverse=True)
                assert vals[0] == vals[2]
                for h, numerator in enumerate((vals[:3], vals[3:])):
                    actual = sum(numerator) / len(numerator)
                    for a in range(level, 5):
                        recorded = extra[i][h][a-1]
                        assert actual == (1-v-recorded if i == 0 else recorded)
    measurements[tag] = n, u

print("file first failure, tests, union tests")
for tag in tags:
    print(tag, cases[tag], *measurements[tag])
print("placements", sum(cases.values()), "remaining", cases["remaining"])
print("records", sorted(records.items()), "union tests", sum(u for n, u in measurements.values()))
print("projections", projections, "cells", cells)
for mode in ("fast", "signed"):
    header, *body = (check.here / (mode + ".txt")).read_text().splitlines()
    rows = [s.split() for s in body]
    assert header == "case tests union margin" and [row[0] for row in rows] == tags
    for tag, n, u, v in rows:
        assert measurements[tag] == (int(n), int(u)) and int(v) > 0
    print(mode, "minimum", min((int(v), tag) for tag, n, u, v in rows))
print("PASS")
