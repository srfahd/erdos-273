"""Enumerate the conditional locations and reconstruct the physical lengths."""

from collections import Counter
import gzip
from itertools import product
import json
from math import gcd

import check

if not __debug__:
    raise RuntimeError("Enable assertions")


def branch(s, t, u, v, a, b):
    if s != 1:
        return "378"
    if t != 1:
        return "462"
    if b % 4:
        return "N112"
    if u != 0:
        return "outside"
    if v != 1:
        return "N336"
    if a % 4:
        return "N88"
    return "survives"


# Regions of 378, 462, 270, 336, and transformed residues of 88 and 112.
regions = (0, 1, 3, 5)
cases = Counter(
    branch(*loc) for loc in product(*([regions] * 4), range(0, 8, 2), range(0, 16, 2))
)
assert sum(cases.values()) == 8192
assert set(cases) == set(check.names) | {"outside", "survives"}
assert cases["survives"] == 2 * 4 and cases["outside"] == 3 * 4 * 4 * 4
print("first failures", sorted(cases.items()))


def addresses(tag):
    domains = {
        330: {1}, 396: {1}, 198: {1},
        378: set(regions), 462: set(regions), 336: set(regions),
        180: set(regions), 270: set(regions),
        88: set(range(0, 8, 2)), 112: set(range(0, 16, 2)),
    }
    if tag in ("378", "462"):
        domains[int(tag)].remove(1)
    else:
        domains[378] = domains[462] = {1}
        if tag == "N112":
            domains[112] = {2, 6, 10, 14}
        else:
            domains[270] = {0}
            if tag == "N336":
                domains[336].remove(1)
            else:
                domains[336] = {1}
                domains[112] = {0, 4, 8, 12}
                domains[88] = {2, 6}
    count = 0
    for m, opts in domains.items():
        g = gcd(144, m)
        coords = {r: r if m % 3 else 3 * (r % 2) + r % 3 for r in range(g)}
        actual = {
            r for r, x in coords.items()
            if (m % 3 or x in regions)
            and check.allowed(m, r, (*check.base[:7], tag), None, "555T")
        }
        assert actual == {r for r, x in coords.items() if x in opts}, (m, tag)
        count += g
    return count


check.install()
records = Counter()
expected = {}
projections = cells = 0
for tag in check.names:
    projections += addresses(tag)
    code = (*check.base[:7], tag)
    cert = json.load(gzip.open(check.here / (tag + ".gz")))
    tests = unions = 0
    for key, mul in cert:
        records[key[0]] += 1
        if key[0] != "p":
            continue
        tests += 1
        _, z, level, r, d, e, f, order = key
        original, extra = check.p.request(key, code, "555T")
        qs = [q for q in range(8) if q % (2 ** (level - 1)) == r]
        union = z == 1 and all(q % 2 == 0 for q in qs)
        assert qs and union == (extra is not None)
        unions += int(union)
        if z >= 3:
            continue
        # The Y certificates use no extra credit. Verify that even the
        # product before the envelope contributes zero in some ninth choice.
        choices = range(9) if z == 1 and tag.startswith("N") else (0,)
        credits = []
        for k in choices:
            net = 0
            for q, j in product(qs, range(9)):
                address = (2 * q, z + 3 * j)
                positions = {
                    10: (0, 0), 22: (0, 0), 28: (0, 0), 30: (0, 0),
                    40: (2, 0), 42: (0, 1), 60: (2, 1), 66: (0, 1),
                    100: (2, 0), 126: (0, 1), 150: (0, 0), 250: (0, 0),
                }
                if tag.startswith("N"):
                    positions[378] = (0, 1 + 3 * k)
                if tag in ("N336", "N88"):
                    positions[270] = (0, 0)
                active = [
                    m for m, (x, y) in positions.items()
                    if (address[0] - x) % gcd(m, 16) == 0 and (address[1] - y) % gcd(m, 27) == 0
                ]
                L = sum(1000 // gcd(m, 125) for m in active if m % 5 == 0)
                b = sum(m % 7 == 0 for m in active)
                c = sum(m % 11 == 0 for m in active)
                assert check.lengths(z, q, j, tag, k) == (L, b, c)
                net += check.physical(z, q, j, (d, e, f), (tag, k, union))[4]
                cells += 1
            credits.append(net)
        assert min(credits) == 0
    expected[tag] = (tests, unions)
print("records", sorted(records.items()))
print("projections", projections, "cells", cells, "union tests", sum(v[1] for v in expected.values()))
for mode in ("fast", "signed"):
    header, *body = (check.here / (mode + ".txt")).read_text().splitlines()
    assert header == "case tests union active base credit total"
    rows = [s.split() for s in body]
    assert [row[0] for row in rows] == list(check.names)
    for tag, tests, unions, active, base, credit, total in rows:
        assert expected[tag] == (int(tests), int(unions))
        assert int(active) == int(credit) == 0
        assert int(total) == int(base) > 0
    print(mode, "minimum", min(int(row[-1]) for row in rows))
print("PASS")
