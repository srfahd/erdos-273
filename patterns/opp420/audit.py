"""Reconstruct the digit capacities in each physical cell."""

from collections import Counter
from fractions import Fraction as Q
import gzip
from itertools import product
import json
from math import gcd

import check

if not __debug__:
    raise RuntimeError("Enable assertions")


def physical(s, h, z, q, j, caps):
    # Representatives of the actual binary and ternary projections used for
    # lower bounds on individual lengths, including the three targets on G.
    reps = {10: 0, 22: 0, 28: 0, 30: 0, 40: 2, 42: 4, 60: 10, 66: 4,
            70: 0, 100: 2, 126: 10, 150: 0, 210: 4, 250: 0, 420: 4 * s + 6 * h}
    active = {
        m for m, r in reps.items()
        if (2 * q - r) % gcd(m, 16) == 0 and (z + 3 * j - r) % gcd(m, 27) == 0
    }
    targets = active & {70, 210, 420}
    a, b, c = [
        sum((Q(1, gcd(m, p**4)) for m in active - targets if m % p == 0), Q())
        for p in (5, 7, 11)
    ]
    g, p, r = (Q(1000, 1000 - i) for i in caps)
    U, V, W = min(1, (1 - a) * g), min(1, (1 - b) * p), min(1, (1 - c) * r)
    free = 5 - len(active & {10, 30, 40, 60})
    masses = [min(g / 5, max(0, U - k * g / 5)) for k in range(free)]
    assert sum(masses) == U and b + Q(len(targets), 7) <= Q(6, 7)
    last = min(1, (1 - b - Q(len(targets), 7)) * p)
    area = sum(masses[:-1]) * V + masses[-1] * last
    return 1 - U, 1 - V, 1 - W, U * V - area, 0


def addresses(code):
    s, h, tag = code[-3:]
    # Required congruences in the transformed coordinates.
    specs = {
        10: (2, 0), 22: (2, 0), 28: (4, 0), 30: (6, 0), 40: (8, 2), 42: (6, 4),
        60: (12, 10), 66: (6, 4), 70: (2, 0), 88: (2, 0), 100: (4, 2),
        112: (2, 1) if tag == "S" else (4, 2), 126: (6, 4), 150: (6, 0),
        210: (6, 4), 250: (2, 0), 420: (12, 4 * s + 6 * h),
    }
    count = 0
    for m in set(check.core.mixed) | set(check.core.domain("555T")[0][1]):
        d, y = specs.get(m, (1, 0))
        g = gcd(144, m)
        assert not g % d
        for x in range(g):
            assert bool(check.allowed(m, x, code, None, "555T")) == (x % d == y), (m, x)
            count += 1
    return count


records = Counter()
tests = Counter()
projections = cells = 0
for tag in check.names:
    params = (int(tag[0]), int(tag[1]), tag[2])
    projections += addresses((*check.base, *params))
    cert = json.load(gzip.open(check.here / (tag + ".gz")))
    for key, weight in cert:
        records[key[0]] += 1
        if key[0] != "p":
            continue
        tests[tag] += 1
        _, z, level, r, d, e, f, order = key
        if z >= 3:
            continue
        for q, j in product(range(8), range(9)):
            if q % (2 ** (level - 1)) == r:
                caps = (d, e, f)
                expected = physical(*params[:2], z, q, j, caps)
                assert expected == check.physical(z, q, j, caps, params)
                cells += 1
print("records", sorted(records.items()))
print("projections", projections, "cells", cells)
for mode in ("fast", "signed"):
    header, *body = (check.here / (mode + ".txt")).read_text().splitlines()
    assert header == "case tests margin"
    rows = [s.split() for s in body]
    assert [r[0] for r in rows] == list(check.names)
    assert all(tests[tag] == int(n) and int(m) > 0 for tag, n, m in rows)
    print(mode, "minimum", min(int(r[-1]) for r in rows))
print("PASS")
