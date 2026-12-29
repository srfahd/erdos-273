"""Audit 420 in region 1, keeping 210 as an ordinary input on its own support."""

from collections import Counter
from fractions import Fraction as Q
from math import gcd
import gzip
import json
import check
from row270.sieve import A, J, histogram

if not __debug__:
    raise RuntimeError("Enable assertions")
check.n.physical = check.prev.physical
check.core.factors = lambda z, l, u, caps, code: check.prev.terms(
    z, l, u, caps, code[:-2]
)[:3]
addresses = range(144)
phases = {"E": (0, None), "O": (1, None), "N": (1, False), "Y": (1, True)}
counts = Counter()
tests = {}
cells = supports = 0


for tag in check.names:
    h, status = phases[tag]
    code = (1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 3, 1, h, {"N": 2, "Y": 1}.get(tag, 0))
    for m in (70, 126, 198, 210, 250, 420):
        g = gcd(m, 144)

        def eligible(x):
            if m in (70, 250):
                return x % 2 == 0
            if m in (126, 210):
                return x % 6 == 4
            if m == 420:
                return x % 6 == 4 and x % 4 == 2 * h
            return status is None or (x % 6 == 4) == status

        assert {x % g for x in addresses if eligible(x)} == {
            r for r in range(g) if check.allowed(m, r, code, None, "555T")
        }

    with gzip.open(check.here / (tag + ".gz")) as stream:
        cert = json.load(stream)
    counts.update(k[0] for k, v in cert)
    regional = unions = 0
    for k, v in cert:
        if k[0] != "p":
            continue
        regional += 1
        _, z, level, r, d, e, f, order = k
        request, extra = check.key(k, code, "555T")
        if z != 1:
            assert extra is None
            continue
        qs = [q for q in range(8) if q % (2 ** (level - 1)) == r]
        assert qs and (extra is not None) == all(q % 2 == h for q in qs)
        if extra is None:
            continue
        unions += 1
        delta = Q(200, 1000 - d)
        widths = []
        for q in qs:
            a = 208 + 240 * (q % 2) + 200 * (q % 4 == 1)
            U = min(Q(1), Q(1000 - a, 1000 - d))
            T = min(U, 2 * delta)
            assert delta <= T <= U
            widths.append((U, T - delta, U - T))
            cells += 9
        widths.sort(reverse=True)
        shape, caps, _, _ = request
        for (a, b), (size, _) in histogram(shape, A, J).items():
            if not size:
                continue
            assert a >= 2 and b >= 1
            right = 2 ** max(4 - a, 0)
            seq = widths[right // 2 : right]
            assert len(seq) == right - right // 2
            plus = sum(x[1] for x in seq) / len(seq)
            plain = sum(x[2] for x in seq) / len(seq)
            assert all(1 - delta - row[min(a, 4) - 1] == plus for row in extra[0])
            assert all(row[min(a, 4) - 1] == plain for row in extra[1])
            assert all(
                check.core.mixed[m][0] <= a
                and check.core.mixed[m][1] <= b
                and check.core.mixed[m][2:] == (1, 1, 0)
                for m in (70, 210, 420)
            )
            supports += 1
    tests[tag] = regional, unions

print("420 in even half: E. Odd half: O, split over 198 into N and Y.")
print("records", sorted(counts.items()))
print(
    "union tests",
    sum(v[1] for v in tests.values()),
    "cells",
    cells,
    "occupied ranks",
    supports,
)
for mode in ("fast", "signed"):
    header, *rows = (check.here / (mode + ".txt")).read_text().splitlines()
    fields = [r.split() for r in rows]
    assert header == "case tests union margin" and [f[0] for f in fields] == list(
        check.names
    )
    assert all(
        tests[tag] == (int(a), int(b)) and (int(m) > 0) == (tag in "NY")
        for tag, a, b, m in fields
    )
    print(
        mode,
        "odd split minimum",
        min((int(m), tag) for tag, a, b, m in fields if tag in "NY"),
    )
print("PASS")
