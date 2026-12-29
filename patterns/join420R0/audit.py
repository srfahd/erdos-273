"""Audit the eligible addresses and the union interval widths from physical lengths."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd
import gzip
import json
import check

if not __debug__:
    raise RuntimeError("Enable assertions")
zone = 0
check.n.physical = check.prev.physical
check.core.factors = lambda z, l, u, caps, code: check.prev.terms(
    z, l, u, caps, code[:-2]
)[:3]
counts = Counter()
stages = Counter()
for z, h in product((0, 1, 3, 5), range(2)):
    tag = "F" + str(h)
    if tag == "F0":
        tag += "Y" if z == 1 else "N"
    stages[tag] += 1
print("nominal", sum(stages.values()), sorted(stages.items()))
assert set(stages) == set(check.names)
tests = {}
cells = 0
for tag in check.names:
    branch = 3
    h = int(tag[1])
    code = (
        1,
        0,
        1,
        1,
        0,
        0,
        0,
        1,
        1,
        1,
        branch,
        1,
        h,
        {"": 0, "Y": 1, "N": 2}[tag[2:]],
    )
    for m in (70, 198, 210, 420):
        g = gcd(m, 144)

        def allow(x):
            if m == 70:
                return x % 2 == 0
            if m == 210:
                return x % 6 == 4
            if m == 420:
                return x % 6 == zone * 4 and x % 4 == 2 * h
            if tag[2:]:
                return (x % 6 == 4) == (tag[2:] == "Y")
            return True

        assert {x % g for x in range(144) if allow(x)} == {
            r for r in range(g) if check.allowed(m, r, code, None, None)
        }
    with gzip.open(check.here / (tag + ".gz")) as stream:
        cert = json.load(stream)
    counts.update(k[0] for k, v in cert)
    regional = unions = 0
    for key, v in cert:
        if key[0] != "p":
            continue
        regional += 1
        _, z, l, r, d, e, f, order = key
        shape, extra = check.key(key, code, "555T")
        if z >= 3:
            assert extra is None
            continue
        qs = [q for q in range(8) if q % (2 ** (l - 1)) == r]
        assert (extra is not None) == (z == zone and all(q % 2 == h for q in qs))
        if extra is None:
            continue
        unions += 1
        delta = Q(200, 1000 - d)
        widths = []
        for q in qs:
            a = (
                200
                + 240 * (z == 0)
                + 8 * (branch == 3)
                + 40 * (q % 2)
                + 200 * (q % 4 == 1)
                + 200 * (z == 1 and q % 2 == 1)
            )
            U = max(delta, min(1, Q(1000 - a, 1000 - d)))
            T = min(U, 2 * delta)
            assert delta <= T <= U
            widths.append((U, T - delta, U - T))
            cells += 9
        widths.sort(reverse=True)
        for k, (a, b) in enumerate(((4, 8), (2, 4), (1, 2), (0, 1))):
            seq = widths[a:b]
            if not seq:
                continue
            plus = sum(x[1] for x in seq) / len(seq)
            plain = sum(x[2] for x in seq) / len(seq)
            assert all(1 - delta - row[k] == plus for row in extra[0])
            assert all(row[k] == plain for row in extra[1])
    tests[tag] = regional, unions
print("records", sorted(counts.items()))
print("union tests", sum(v[1] for v in tests.values()), "cells", cells)
for mode in ("fast", "signed"):
    head, *rows = (check.here / (mode + ".txt")).read_text().splitlines()
    fields = [r.split() for r in rows]
    assert head == "case tests union margin" and [f[0] for f in fields] == list(
        check.names
    )
    assert all(tests[tag] == (int(a), int(b)) and int(m) > 0 for tag, a, b, m in fields)
    print(mode, min((int(m), tag) for tag, a, b, m in fields))
print("PASS")
