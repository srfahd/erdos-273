"""Rebuild the physical charges on every eighth and ninth in each comparison."""

from collections import Counter
from itertools import product
from math import gcd
from fractions import Fraction as Q
import check
import gzip
import json

if not __debug__:
    raise RuntimeError("Enable assertions")


def trace(m, z):
    return {
        x
        for x in range(144)
        if x % 3 == z and x % 2 == 0 and x % gcd(144, m) == (2 if m == 100 else 0)
    }


def cell(q, z, missing, m, caps):
    pos = {
        10: (0, 0),
        22: (0, 0),
        28: (0, 0),
        30: (0, 0),
        40: (2, 0),
        42: (0, 1),
        60: (2, 1),
        66: (0, 1),
        100: (2, 0),
        150: (0, 0),
    }
    if z == missing or q % 4 == missing - 2:
        del pos[m]
    active = [
        l
        for l, (x, y) in pos.items()
        if (2 * q - x) % gcd(l, 16) == 0 and (z - y) % gcd(l, 3) == 0
    ]
    aa, bb, cc = [
        sum((Q(1, gcd(l, p**3)) for l in active if l % p == 0), Q()) for p in (5, 7, 11)
    ]
    ga, gb, gc = [Q(1000, 1000 - a) for a in caps]
    U, V, W = [
        max(g / p, min(1, g * (1 - t)))
        for g, p, t in zip((ga, gb, gc), (5, 7, 11), (aa, bb, cc))
    ]
    Y = max(gb / 7, min(1, gb * (1 - bb - Q(1 + z, 7))))
    left = min(
        U,
        (3 - int((30 in active) or (60 in active)) - int(missing >= 2 and 40 in active))
        * ga
        / 5,
    )
    J = (U - ga / 5) * (V - gb / 7) - (
        (U - ga / 5) * (Y - gb / 7) + (left - ga / 5) * (V - Y)
    )
    return (1 - U, 1 - V, 1 - W, J, Q())


total = Counter()
counts = {}
check.core.factors = check.u.factors
check.n.physical = check.physical
for m, mark in [*product((28, 100), range(2)), (100, "Q1"), (100, "Q3")]:
    missing = mark if type(mark) == int else int(mark[1]) + 2
    code = (1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 0, m, missing)
    cert = json.load(gzip.open(check.here / f"{m}-{mark}.gz"))
    counts[f"{m}-{mark}"] = sum(k[0] == "p" for k, v in cert)
    total.update(k[0] for k, v in cert)
    for k, v in cert:
        if k[0] != "p":
            continue
        _, z, l, u, d, e, f, order = k
        req, omit = check.key(k, code, "555T")
        if omit:
            total["omissions"] += 1
        if missing < 2:
            assert omit == (z == missing)
        else:
            assert omit == (
                z < 2 and all(q % 4 == missing - 2 for q in range(u, 8, 2 ** (l - 1)))
            )
        if z >= 3:
            continue
        if omit and any(x // 2 % 2 ** (l - 1) == u for x in trace(m, z)):
            total["active omissions"] += 1
        for q in range(u, 8, 2 ** (l - 1)):
            for j in range(9):
                assert check.physical(z, q, j, (d, e, f), code[7:]) == cell(
                    q, z, missing, m, (d, e, f)
                )
                total["cells"] += 1
print("checks", sorted(total.items()))
for mode in ("fast", "signed"):
    header, *body = (check.here / (mode + ".txt")).read_text().splitlines()
    assert header == "case tests margin"
    rows = [line.split() for line in body]
    assert [row[0] for row in rows] == list(counts)
    assert all(int(n) == counts[tag] and int(gap) > 0 for tag, n, gap in rows)
    print(mode, min((int(gap), tag) for tag, n, gap in rows))
print("PASS")
