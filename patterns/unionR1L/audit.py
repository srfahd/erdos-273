"""Audit the location split, CRT projections, rank widths and record counts."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd
import gzip
import json

import check

if not __debug__:
    raise RuntimeError("Enable assertions")


def cases():
    branches = Counter()
    sites = [(0, None), (3, None), (5, None)] + [(1, j) for j in range(3)]
    for a, b, c, d, e, (f, t), (g, v) in product(
        range(2), range(4), range(2), range(2), range(2), sites, sites
    ):
        shift = next(i for i in range(4) if (a + i) % 2 == 0 and (b + i) % 4 < 2)
        s, h, p = (b + shift) % 4, (c + shift) % 2, (d + shift) % 2
        tag = f"{s}{h}{p}"
        if tag == "111":
            if e:
                tag += "A"
            elif f != 1:
                tag += "B"
            elif g != 1:
                tag += "C"
            else:
                extra = [t, v] + list(range(3))
                perm = list(dict.fromkeys(extra))
                assert perm.index(t) == 0 and perm.index(v) == (t != v)
                tag += "D" if t == v else "E"
        branches[tag] += 1
    assert (
        set(branches) == set(check.names) == {p.stem for p in check.here.glob("*.gz")}
    )
    print("nominal", sum(branches.values()), sorted(branches.items()))


def projections(params):
    s, h, p, branch = params
    binary = {
        10: (2, 0),
        22: (2, 0),
        28: (4, 0),
        40: (8, 2 * s),
        60: (4, 2 * h),
        70: (2, 0),
        88: (2, 0),
        100: (4, 2 * p),
    }
    if branch:
        binary[250] = (2, int(branch == 1))
    by_region = {30: {0}, 150: {0}, 42: {4}, 60: {4}, 66: {4}, 210: {4}}
    if branch >= 2:
        by_region[126] = {4} if branch >= 3 else {0, 1, 2, 3, 5}
    if branch >= 3:
        by_region[198] = {4} if branch >= 4 else {0, 1, 2, 3, 5}
    for m in check.core.mixed:
        step, offset = binary.get(m, (1, 0))
        permitted = by_region.get(m, range(6))
        seen = {x % gcd(m, 144) for x in range(offset, 144, step) if x % 6 in permitted}
        actual = {
            r
            for r in range(gcd(m, 144))
            if check.allowed(m, r, (0,) * 7 + params, None, None)
        }
        assert seen == actual, (m, params, seen, actual)


def direct(z, q, j, caps, params):
    s, h, p, branch = params
    targets = {
        10: (0, 0),
        22: (0, 0),
        28: (0, 0),
        30: (0, 0),
        40: (2 * s, 0),
        42: (0, 1),
        60: (2 * h, 1),
        66: (0, 1),
        100: (2 * p, 0),
        150: (0, 0),
    }
    if branch >= 2:
        targets[250] = (0, 0)
    if branch >= 3:
        targets[126] = (0, 1)
    if branch >= 4:
        targets[198] = (0, 1 if branch == 4 else 4)
    active = [
        m
        for m, (x, y) in targets.items()
        if (2 * q - x) % gcd(m, 16) == 0 and (z + 3 * j - y) % gcd(m, 27) == 0
    ]
    widths = [
        sum((Q(1, gcd(m, t**3)) for m in active if m % t == 0), Q()) for t in (5, 7, 11)
    ]
    gamma = [Q(1000, 1000 - a) for a in caps]
    v, w, r = [a / b for a, b in zip(gamma, (5, 7, 11))]
    U, V, W = [max(t, min(1, g * (1 - b))) for t, g, b in zip((v, w, r), gamma, widths)]
    Vp = min(1, gamma[1] * (1 - widths[1] - Q(1, 7)))
    T = min(U, 2 * v)
    assert 0 <= V - Vp and Vp >= w and v <= T <= U <= 1
    joint = (U - v) * (V - w) - ((U - v) * (Vp - w) + (T - v) * (V - Vp))
    assert check.physical(z, q, j, caps, params) == (1 - U, 1 - V, 1 - W, joint, Q())
    return U, T, v


def strips(z, level, u, caps, params):
    qs = list(range(u, 8, 2 ** (level - 1)))
    rows = [[direct(z, q, j, caps, params) for q in qs] for j in range(9)]
    assert rows.count(rows[0]) == 9
    if z == 1:
        plus, plain = check.bands(level, u, caps, params)
        rank = sorted(rows[0], reverse=True)
        for i, (start, stop) in enumerate(((4, 8), (2, 4), (1, 2), (0, 1))):
            block = rank[start:stop]
            plus_width = sum((1 - T for U, T, v in block), Q()) / (stop - start)
            plain_width = sum((U - T for U, T, v in block), Q()) / (stop - start)
            assert all(a[i] == plus_width for a in plus)
            assert all(a[i] == plain_width for a in plain)
            assert all(
                (1 - v) - (1 - T) == T - v and (U - T) + (T - v) == U - v
                for U, T, v in block
            )
    return 9 * len(qs)


if __name__ == "__main__":
    cases()
    totals = Counter()
    tests = {}
    cells = 0
    for tag in check.names:
        params = (*map(int, tag[:3]), " ABCDE".index(tag[3:] or " "))
        projections(params)
        with gzip.open(check.here / (tag + ".gz")) as stream:
            cert = json.load(stream)
        counts = Counter(k[0] for k, v in cert)
        totals.update(counts)
        tests[tag] = counts["p"]
        for k, v in cert:
            if k[0] == "p" and k[1] in (0, 1):
                _, z, level, u, d, e, f, order = k
                cells += strips(z, level, u, (d, e, f), params)
    print("projections", len(check.core.mixed) * len(tests), "physical cells", cells)
    print("records", sorted(totals.items()))
    for mode in ("fast", "signed"):
        header, *rows = (check.here / (mode + ".txt")).read_text().splitlines()
        assert header == "case tests margin"
        fields = [r.split() for r in rows]
        assert [tag for tag, t, m in fields] == check.names
        assert all(tests[tag] == int(t) and int(m) > 0 for tag, t, m in fields)
        print(mode, min((int(m), tag) for tag, t, m in fields))
    print("PASS")
