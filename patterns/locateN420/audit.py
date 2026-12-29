"""Enumerate first failures and check the CRT projections and union factors."""

from collections import Counter
from fractions import Fraction as Q
import gzip
from itertools import product
import json
from math import gcd
import check
from row270.sieve import A, J, histogram


if not __debug__:
    raise RuntimeError("Enable assertions")


def first(loc):
    a, b, y, d, e, f, g, h = loc
    for tag, fail in zip(
        check.names,
        (a != 1, b < 2, y % 2, d != 1, e != 1, f != 1, g != 5, b != 5, h != 0, y != 0),
    ):
        if fail:
            return tag
    return "none"


regions = (0, 1, 3, 5)
cases = Counter(
    first(loc)
    for loc in product(
        regions, regions, range(4), regions, regions, regions, (0, 3, 5), (0, 2)
    )
)
assert sum(cases.values()) == 24576
assert set(cases) == set(check.names) | {"none"} and cases["none"] == 1
print("first failures", sorted(cases.items()))


def projections(tag):
    # All columns are indexed by their transformed residue modulo 4.
    # The other coordinates here are regions.
    choices = {
        330: set(regions),
        396: set(regions),
        112: set(range(4)),
        378: set(regions),
        462: set(regions),
        336: set(regions),
        198: {0, 3, 5},
        88: {0, 2},
        270: set(regions),
        180: set(regions),
    }
    for key, good in zip(
        check.names,
        ({1}, {3, 5}, {0, 2}, {1}, {1}, {1}, {5}, {5}, {0}, {0}),
    ):
        m = int(key.rstrip("qb"))
        # The files for 396b and the two binary tests only use the
        # first six exclusions, besides their own address restriction.
        if key in ("198", "396b", "88q", "112q") and key != tag:
            continue
        if key == tag:
            choices[m] -= good
            break
        choices[m] &= good
    count = 0
    for m, opts in choices.items():
        g = gcd(144, m)
        admissible = {
            x % g
            for x in range(144)
            if (x % 4 if m % 3 else 3 * (x % 2) + x % 3) in opts
        }
        assert admissible == {
            r for r in range(g) if check.allowed(m, r, check.code, tag, "555T") and (m % 3 or 3*(r%2)+r%3 in regions)
        }
        count += g
    return count


check.n.physical = check.prev.physical
check.core.factors = lambda z, l, u, caps, code: check.prev.terms(z, l, u, caps, code[:-2])[:3]
check.core.allowed = check.allowed
check.core.request = check.trial.key
counts = Counter()
tests = {}
cells = supports = addresses = 0
for tag in check.names:
    addresses += projections(tag)
    with gzip.open(check.here / (tag + ".gz")) as stream:
        cert = json.load(stream)
    counts.update(k[0] for k, v in cert)
    regional = unions = 0
    for k, v in cert:
        if k[0] != "p":
            continue
        regional += 1
        _, z, level, r, d, e, f, order = k
        request, extra = check.trial.key(k, check.code, "555T")
        qs = [q for q in range(8) if q % (2 ** (level - 1)) == r]
        assert qs and (extra is not None) == (z == 1 and all(q % 2 == 0 for q in qs))
        if extra is None:
            continue
        unions += 1
        cells += 9 * len(qs)
        v5 = Q(200, 1000 - d)
        U = min(Q(1), Q(792, 1000 - d))
        T = min(U, 2 * v5)
        shape, caps, _, _ = request
        for (a, b), (size, _) in histogram(shape, A, J).items():
            if not size:
                continue
            assert a >= 2 and b >= 1
            assert all(row[min(a, 4) - 1] == 1 - T for row in extra[0])
            assert all(row[min(a, 4) - 1] == U - T for row in extra[1])
            supports += 1
    tests[tag] = regional, unions

print("projections", addresses)
print("records", sorted(counts.items()))
print("union tests", sum(t[1] for t in tests.values()), "cells", cells, "occupied ranks", supports)
for mode in ("fast", "signed"):
    header, *body = (check.here / (mode + ".txt")).read_text().splitlines()
    fields = [line.split() for line in body]
    assert [t[0] for t in fields] == list(check.names)
    assert all(tests[tag] == (int(a), int(b)) and int(m) > 0 for tag, a, b, m in fields)
    print(mode, "minimum", min((int(m), tag) for tag, a, b, m in fields))
print("PASS")
