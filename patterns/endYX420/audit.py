"""Audit four representatives and the full set of ninths for 378."""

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
assert check.names == ("00", "02", "10", "12")


def normalize():
    counts = Counter()
    for a, b, t, j, k in product(range(0, 8, 2), (0, 2), range(3), range(9), range(9)):
        # Eighth of 112, quarter of 88, third of 126, ninths of 270 and 378.
        e = b ^ (a % 4)
        order = list(dict.fromkeys([t, j % 3, 0, 1, 2]))
        y = order.index(j % 3)
        h = order.index(k % 3)
        representative = y + 3 if h == y and k != j else h
        assert y in (0, 1) and representative in (0, 1, 2, y + 3)
        counts[f"{y}{e}", representative] += 1
    assert len(counts) == 16 and sum(counts.values()) == 1944
    return counts


@cache
def direct(z, q, j, e, y, k, caps, union):
    # Test the binary and ternary projections of each compulsory singleton.
    columns = {10: 0, 22: 0, 28: 0, 30: 0, 40: 2, 42: 0, 60: 2, 66: 0, 88: 2*e,
               100: 2, 112: 0, 126: 0, 150: 0, 250: 0, 270: 0, 378: 0}
    rows = {42: 1, 60: 1, 66: 1, 126: 1, 270: 1 + 3*y, 378: 1 + 3*k}
    active = {m for m in columns if (2*q - columns[m]) % gcd(m, 16) == 0
              and (z + 3*j - rows.get(m, 0)) % gcd(m, 27) == 0}
    a, b, c = [sum((Q(1, gcd(m, p**3)) for m in active if m % p == 0), Q())
               for p in (5, 7, 11)]
    d, f, g = (Q(t, 1000) for t in caps)
    v = Q(1, 5)/(1-d)
    M = max(v, min(1, (1-a)/(1-d)))
    width = lambda i: max(Q(1, 7)/(1-f), min(1, (1-b-Q(i, 7))/(1-f)))
    U = 1 - width(0)
    V = 1 - min(1, (1-c)/(1-g))
    # Fill the available digits at 5 in decreasing order of width at 7.
    free = 5 - len(active & {10, 30, 40, 60})
    levels = [1+z] + ([1] if z and 28 in active else [])
    area = Q()
    mass = M
    for value in sorted([width(i) for i in levels] + [width(0)]*(free-len(levels)), reverse=True):
        area += min(v, mass)*value
        mass -= min(v, mass)
    assert mass == 0
    J = M*width(0) - area
    lengths = [min(M, 2*v)] if union else []
    slack = max(Q(), (d-a)/(1-d))
    for _ in range(1 if union else 1 + z + int(z and 28 in active)):
        cut = min(slack, 4*v/5)
        lengths.append(v-cut)
        slack -= cut
    ends = sorted({Q(), M, z*v, *lengths})
    credit = Q()
    for lo, hi in zip(ends, ends[1:]):
        x = b + Q(sum(lo < t for t in lengths), 7)
        w = c + Q(lo < z*v, 11)
        credit += (hi-lo)*(V*max(0, (x-f)/(1-f)) + U*max(0, (w-g)/(1-g)) - U*V)
    assert check.physical(z, q, j, caps, (e, y, k, union)) == (1-M, U, V, J, credit)
    return credit


@cache
def test(z, level, r, caps, code):
    if z >= 3:
        return 0
    e, y = code[-2:]
    qs = list(range(r, 8, 2**(level-1)))
    union = z == 1 and all(q % 2 == 0 for q in qs)
    H, high, pure, credit = check.envelope(z, level, r, caps, code)
    ks = range(9) if z else (0,)
    results = []
    for k in ks:
        actual = sum(direct(z, q, j, e, y, k, caps, union)
                     for q, j in product(qs, range(9))) / 432
        values = check.n.one(z, level, r, caps, (e, y, k, union))
        assert values[0] == H and values[3] == actual
        results.append(values)
    assert high == {key: max(t[1][key] for t in results) for key in high}
    assert pure == {key: max(t[2][key] for t in results) for key in pure}
    assert credit == min(t[3] for t in results) == 0
    return 9 * len(ks) * len(qs)


counts = normalize()
print("nominal", sum(counts.values()), "representatives", len(counts))
print("case placements tests union cells")
records = Counter()
expected = {}
for tag in check.names:
    y, e = map(int, tag)
    code = (*check.prev.base, e, y)
    items = json.load(gzip.open(check.here / (tag + ".gz")))
    tests = unions = cells = 0
    for key, weight in items:
        records[key[0]] += 1
        if key[0] != "p":
            continue
        _, z, level, r, d, f, g, order = key
        tests += 1
        event = z == 1 and all(q % 2 == 0 for q in range(r, 8, 2**(level-1)))
        assert (check.prev.request(key, code, "555T")[1] is not None) == event
        unions += event
        cells += test(z, level, r, (d, f, g), code)
    expected[tag] = (tests, unions)
    records["cells"] += cells
    records["union"] += unions
    print(tag, sum(n for (name, _), n in counts.items() if name == tag), tests, unions, cells)
print("records", sorted(records.items()))
for mode in ("fast", "signed"):
    header, *body = (check.here / (mode + ".txt")).read_text().splitlines()
    assert header == "case tests union active base credit total"
    rows = [line.split() for line in body]
    assert [row[0] for row in rows] == list(check.names)
    for tag, n, u, a, b, c, t in rows:
        assert expected[tag] == (int(n), int(u))
        assert int(a) == int(c) == 0 and int(b) == int(t) > 0
    print(mode, "minimum", min(int(row[-1]) for row in rows))
print("PASS")
