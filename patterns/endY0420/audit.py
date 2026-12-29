"""Audit the twelve representatives, their projections and all ninths of 378."""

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
names = {f"N{e}{i}" for e, i in product("02", "a01234")}
assert set(check.names) == names and len(check.names) == 12


def normalize():
    counts = Counter()
    # Eighths of 112 and 336, quarter of 88 and half of 396.
    for a, b, d, h in product(range(0, 8, 2), (0, 2), range(8), range(2)):
        # Normalize the half of 28, leaving the opposite half unchanged.
        perm = [q if q % 2 else q ^ a for q in range(8)]
        e = perm[b] % 4
        i = perm[d]
        if i >= 5:
            perm = [q ^ 4 if q % 4 == i % 4 else q for q in perm]
        assert perm[a] == 0 and perm[b] % 4 == e and perm[1] % 4 == 1
        for x, y, m in product(range(8), range(8), (2, 4, 8)):
            assert ((perm[x]-perm[y]) % m == 0) == ((x-y) % m == 0)
        tag = f"N{e}" + ("a" if h else str(perm[d]))
        # Third of 126, ninth of 270 in region 0, ninth of 378 in region 1.
        for t, j, k in product(range(3), range(9), range(9)):
            shift0 = (-j) % 9
            assert (j + shift0) % 9 == 0
            shift = (t + 3*((k-t)//3)) % 9
            assert (k-shift) % 9 == (k-t) % 3 and (t-shift) % 3 == 0
            counts[tag, (k-t) % 3] += 1
    assert set(counts) == set(product(names, range(3)))
    assert sum(counts.values()) == 31104
    return counts


def addresses(tag, code):
    e = int(tag[1])
    half = int(tag[2] == "a")
    # Binary and ternary projections imposed on the mixed comparison.
    want = {10:(2,0), 22:(2,0), 28:(4,0), 30:(6,0), 40:(8,2), 42:(6,4),
            60:(12,10), 66:(6,4), 70:(2,0), 88:(8,2*e), 100:(4,2),
            112:(16,0), 126:(6,4), 150:(6,0), 198:(6,4), 210:(6,4), 250:(2,0),
            270:(6,0), 330:(6,4), 336:(6,4), 378:(6,4), 396:(12,4+6*half),
            420:(12,4), 462:(6,4)}
    labels = set(check.core.mixed) | set(check.core.domain("555T")[0][1])
    assert want.keys() <= labels
    for m in labels:
        l, r = want.get(m, (1, 0))
        g = gcd(144, m)
        actual = {x for x in range(g) if check.core.allowed(m, x, code, None, "555T")}
        expected = {x for x in range(g) if x % l == r}
        if m == 336 and not half:
            expected = {x for x in expected if x // 2 % 8 == int(tag[2])}
        assert actual == expected, (tag, m, actual, expected)


@cache
def direct(z, q, j, tag, k, caps, union):
    e = int(tag[1])
    # Test the binary and ternary projections of each compulsory singleton.
    columns = {10: 0, 22: 0, 28: 0, 30: 0, 40: 2, 42: 0, 60: 2, 66: 0, 88: 2*e,
               100: 2, 112: 0, 126: 0, 150: 0, 250: 0, 270: 0, 378: 0}
    rows = {42: 1, 60: 1, 66: 1, 126: 1, 270: 0, 378: 1 + 3*k}
    if tag[2] != "a":
        columns[336] = 2*int(tag[2])
        rows[336] = 1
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
    assert check.physical(z, q, j, caps, (tag, k, union)) == (1-M, U, V, J, credit)
    return credit


@cache
def test(z, level, r, caps, code):
    if z >= 3:
        return 0
    tag = code[7]
    qs = list(range(r, 8, 2**(level-1)))
    union = z == 1 and all(q % 2 == 0 for q in qs)
    H, high, pure, credit = check.p.envelope(z, level, r, caps, code)
    ks = range(9) if z else (0,)
    results = []
    for k in ks:
        actual = sum(direct(z, q, j, tag, k, caps, union)
                     for q, j in product(qs, range(9))) / 432
        values = check.p.n.one(z, level, r, caps, (tag, k, union))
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
    code = (*check.p.base[:7], tag)
    addresses(tag, code)
    items = json.load(gzip.open(check.here / (tag + ".gz")))
    tests = unions = cells = active = weight_sum = 0
    savings = Q()
    for key, weight in items:
        records[key[0]] += 1
        if key[0] != "p":
            continue
        _, z, level, r, d, f, g, order = key
        tests += 1
        event = z == 1 and all(q % 2 == 0 for q in range(r, 8, 2**(level-1)))
        assert (check.core.request(key, code, "555T")[1] is not None) == event
        unions += event
        cells += test(z, level, r, (d, f, g), code)
        credit = check.p.envelope(z, level, r, (d, f, g), code)[3]
        active += credit > 0
        weight_sum += weight
        savings += weight*credit
    expected[tag] = (tests, unions, active, savings*10**15//weight_sum)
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
        assert expected[tag] == (int(n), int(u), int(a), int(c))
        assert int(b) + int(c) == int(t) > 0
    print(mode, "minimum", min(int(row[-1]) for row in rows))
print("PASS")
