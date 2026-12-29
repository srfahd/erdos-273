"""Rebuild conditional widths and integrate pair credits on physical cells."""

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
bits = list(product(range(2), repeat=3))


def projection(m, x, tag):
    z = x % 3 + 3 * (x % 2)
    if m in (10, 22, 70, 250):
        return x % 2 == 0
    if m in (30, 150):
        return z == 0
    if m in (42, 66, 126, 210):
        return z == 1
    if m == 420:
        return x % 12 == 4
    if m == 60:
        return x % 12 == 10
    if m == 28:
        return x % 4 == 0
    if m == 40:
        return x % 8 == 2
    if m == 100:
        return x % 4 == 2
    if m == 330:
        return (z != 1) if tag == "Xa" else (z == 1)
    if tag.startswith("X"):
        if m == 198:
            return z != 1
        if m == 270:
            return z != 0
        if m == 396 and tag != "Xa":
            return (z != 1) if tag == "Xb" else (z == 1)
        if m == 88:
            return x % 2 == 0
    else:
        if m in (198, 396):
            return z == 5
        if m in (336, 378, 462):
            return z == 1
        if m == 88:
            return x % 8 == int(tag[1]) * 2
        if m == 112:
            return x % 16 == 0
    return True


@cache
def inputs(z, q, j, tag, k):
    binary = {10: 0, 22: 0, 28: 0, 30: 0, 40: 2, 42: 0, 60: 2, 66: 0,
              100: 2, 126: 0, 150: 0, 250: 0}
    ternary = {42: 1, 60: 1, 66: 1, 126: 1}
    if tag.startswith("N"):
        binary.update({88: 2 * int(tag[1]), 112: 0, 378: 0})
        ternary[378] = 1 + 3 * k
    active = [m for m, r in binary.items()
              if (2 * q - r) % gcd(m, 16) == 0
              and (z + 3 * j - ternary.get(m, 0)) % gcd(m, 27) == 0]
    a, b, c = [sum((Q(1, gcd(m, p**3)) for m in active if m % p == 0), Q())
               for p in (5, 7, 11)]
    assert check.lengths(z, q, j, tag, k) == (1000 * a, 7 * b, 11 * c)
    # A full excluded digit for each of 10, 30 or 60, and 40 where present.
    free = 5 - len(set(active) & {10, 30, 40, 60})
    return a, b, c, free


@cache
def integrate(z, even, data, caps, union, at330):
    a, b, c, free = data
    d, e, f = (Q(t, 1000) for t in caps)
    g, p, r = (1 / (1 - t) for t in (d, e, f))
    v, u, w = g / 5, p / 7, r / 11
    M = max(v, min(1, g * (1 - a)))
    W = max(w, min(1, r * (1 - c)))

    def width(t):
        return max(u, min(1, p * (1 - b - Q(t, 7))))

    # In decreasing order of available width at 7, fill the digits at 5.
    levels = [1 + z]
    if z == 1 and even:
        levels.append(1)
    levels += [0] * (free - len(levels))
    widths = sorted((width(i) for i in levels), reverse=True)
    masses = [min(v, max(0, M - i * v)) for i in range(free)]
    assert sum(masses) == M
    area = sum(x * y for x, y in zip(widths, masses))
    J = M * width(0) - area
    U, V = 1 - width(0), 1 - W

    # Integrate the difference of the two pair charges, interval by interval.
    slack = max(Q(), g * (d - a))
    if union:
        lengths = [min(M, 2 * v)]
        ordinary = 1
    else:
        lengths = []
        ordinary = sum((1, z, z * even))
    for _ in range(ordinary):
        removal = min(slack, 4 * v / 5)
        lengths.append(v - removal)
        slack -= removal
    at11 = v if z and at330 else Q()
    ends = sorted(set([Q(), M, at11, *lengths]))
    credit = Q()
    for lo, hi in zip(ends, ends[1:]):
        x = b + Q(sum(lo < t for t in lengths), 7)
        y = c + Q(lo < at11, 11)
        h7 = p * max(Q(), x - e)
        h11 = r * max(Q(), y - f)
        credit += (hi - lo) * (V * h7 + U * h11 - U * V)

    def high(i, j, k):
        a5 = Q(1) if i or v == 1 else (M - v) / (1 - v)
        a7 = Q(1) if j or u == 1 else (width(0) - u) / (1 - u)
        a11 = Q(1) if k or w == 1 else (W - w) / (1 - w)
        if not (i or j) and v != 1 and u != 1:
            inner = area - v * width(0) - (M - v) * u
            return inner / ((1 - v) * (1 - u)) * a11
        return a5 * a7 * a11

    return (1 - M, U, V, J, credit), area * W, tuple(high(*x) for x in bits)


def mean(values):
    return sum(values, Q()) / len(values)


def band(row, a):
    return mean(row[2 ** (3 - a) if a < 4 else 0 : 2 ** (4 - a)])


def rectangle(z, level, qs, caps, tag, k, union):
    cells = []
    for j in range(9):
        row = []
        for q in qs:
            data = inputs(z, q, j, tag, k)
            value = integrate(z, q % 2 == 0, data, caps, union, tag != "Xa")
            assert value[0] == check.physical(z, q, j, caps, (tag, k, union))
            row.append(value)
        cells.append(row)
    credit = sum(sum(x[0][4] for x in row) for row in cells) / 432
    ranks = {}
    for i, key in enumerate(bits):
        rows = [sorted((x[2][i] for x in row), reverse=True) for row in cells]
        for a in range(level, 5):
            ordered = sorted(band(row, a) for row in rows)
            ranks[key, a, False] = ordered[-1]
            ranks[key, a, True] = mean(ordered[:-3])
    pure = {}
    for a in range(1, 5):
        n = 2 ** (4 - max(a, level))
        largest = [mean(sorted(x[1] for x in row)[-n:]) for row in cells]
        pure[a, False] = max(largest)
        pure[a, True] = mean(largest)
    return credit, ranks, pure


@cache
def test(z, level, col, caps, tag):
    code = (*check.base[:7], tag)
    if z >= 3:
        return Q(), 0, 0
    qs = [q for q in range(8) if q % (2 ** (level - 1)) == col]
    union = z == 1 and all(q % 2 == 0 for q in qs)
    assert union == check.refined(z, level, col)
    ks = range(9) if z == 1 and tag.startswith("N") else (0,)
    results = [rectangle(z, level, qs, caps, tag, k, union) for k in ks]
    H, ranks, pure, credit = check.envelope(z, level, col, caps, code)
    assert credit == min(t[0] for t in results)
    assert ranks == {key: max(t[1][key] for t in results) for key in ranks}
    assert pure == {key: max(t[2][key] for t in results) for key in pure}
    return credit, 9 * len(qs) * len(ks), int(union)


labels = set(check.core.mixed) | set(check.core.domain("555T")[0][1])
assert check.names == ("Xa", "Xb", "Xc", "N0q", "N2q")
records = Counter()
expect = {}
print("case tests union active cells credit")
for tag in check.names:
    for m in labels:
        g = gcd(144, m)
        L = {x % g for x in range(144) if projection(m, x, tag)}
        C = {x for x in range(g) if check.allowed(m, x, (*check.base[:7], tag), None, "555T")}
        assert L == C and C
    items = json.load(gzip.open(check.here / (tag + ".gz")))
    weight = active = cells = unions = tests = 0
    total = Q()
    for k, v in items:
        records[k[0]] += 1
        if k[0] != "p":
            continue
        _, z, level, col, d, e, f, order = k
        value, count, event = test(z, level, col, (d, e, f), tag)
        tests += 1
        unions += event
        cells += count
        weight += v
        total += v * value
        active += int(value > 0)
    extra = total * 10**15 // weight
    expect[tag] = (tests, unions, active, extra)
    print(tag, tests, unions, active, cells, extra)
    records["cells"] += cells
    records["unions"] += unions
print("projections", len(labels) * len(check.names), "physical types", integrate.cache_info().currsize)
print("records", sorted(records.items()))
for mode in ("fast", "signed"):
    header, *body = (check.here / (mode + ".txt")).read_text().splitlines()
    assert header == "case tests union active base credit total"
    rows = [x.split() for x in body]
    assert [row[0] for row in rows] == list(check.names)
    for tag, n, u, a, b, c, t in rows:
        assert expect[tag] == (int(n), int(u), int(a), int(c))
        assert int(b) + int(c) == int(t) > 0
    print(mode, "minimum", min(int(row[-1]) for row in rows))
print("PASS")
