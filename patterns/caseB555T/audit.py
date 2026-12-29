"""Audit conditional digit sets and reprice the interval of removed target mass."""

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


def digit_sets():
    # Rename the digits of 10, G, 30 to 0, 1, 2.
    counts = Counter()
    for a40, a60, a100 in product(range(5), range(5), range(25)):
        if a40 in (0, 1, 2) or a60 in (0, 1, a40) or a100 % 5 in (0, 2, a40, a60):
            continue
        match = a100 % 5 == 1
        assert match or a60 == 2
        for z, q in product(range(2), range(8)):
            excluded = {0}
            if z == 0:
                excluded.add(2)
            if z == 1 and q % 2:
                excluded.add(a60)
            if q % 4 == 1:
                excluded.add(a40)
            remain = {i for i in range(25) if i % 5 not in excluded}
            if q % 2:
                remain.discard(a100)
            inside = {i for i in remain if i % 5 == 1}
            assert len(inside) == 5 - int(match and q % 2)
            quota = 5 * (2 + int(z == 1 and q % 2 == 0) - int(q % 4 == 1))
            if not match and q % 4 == 3:
                quota -= 1
            assert len(remain - inside) <= quota
        for small, region, third in product(range(2), (0, 1, 3, 5), range(3)):
            branch = "A" if small else ("F" if region == 1 else "B")
            counts[("GT" if match else "NG") + "-" + branch] += 1
    assert sum(counts.values()) == 720 and set(counts) == set(check.names)
    return counts


@cache
def cell(z, q, j, caps, params):
    s, h, p, branch, match = params
    assert s == h == p == 1
    positions = {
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
    if branch >= 2:
        positions[250] = 0, 0
    if branch == 3:
        positions[126] = 0, 1
    active = [
        m
        for m, (x, y) in positions.items()
        if (2 * q - x) % gcd(m, 16) == 0 and (z + 3 * j - y) % gcd(m, 27) == 0
    ]
    a, b, c = [
        sum((Q(1, gcd(m, t**3)) for m in active if m % t == 0), Q()) for t in (5, 7, 11)
    ]
    ga, gb, gc = [Q(1000, 1000 - d) for d in caps]
    U, V, W = [
        max(g / p, min(1, g * (1 - t)))
        for g, p, t in zip((ga, gb, gc), (5, 7, 11), (a, b, c))
    ]
    n = 2 if z else 1
    vp = min(1, gb * (1 - b - Q(n, 7)))
    # Uniform mass available off G after full digits and possibly one child.
    free = 25 - 10 - 5 * int(30 in active or 60 in active) - 5 * int(40 in active)
    if 100 in active and not match:
        free -= 1
    M = min(U, ga * max(5, free) / 25)
    joint = (U - M) * (V - vp)
    credit = Q()
    if match and 100 in active and 1000 * a >= caps[0]:
        before = max(0, gb * (b + Q(n, 7) - 1) + 1)
        after = max(0, gb * (b - 1) + 1)
        credit = (ga / 5 - 4 * ga / 25) * (before - after)
    assert check.physical(z, q, j, caps, params) == (1 - U, 1 - V, 1 - W, joint, credit)
    return credit


def run():
    print("placements", sorted(digit_sets().items()))
    expected = {}
    groups = {b: Counter() for b in "BAF"}
    for tag in check.names:
        params = (1, 1, 1, " ABF".index(tag[-1]), int(tag.startswith("GT")))
        cert = json.load(gzip.open(check.here / (tag + ".gz")))
        rec = Counter(k[0] for k, v in cert)
        savings = Q()
        weight = 0
        for k, v in cert:
            if k[0] != "p":
                continue
            _, z, l, r, d, e, f, order = k
            weight += v
            if z >= 3:
                continue
            qs = list(range(r, 8, 2 ** (l - 1)))
            rec["cells"] += 9 * len(qs)
            value = sum(
                cell(z, q, j, (d, e, f), params) for q, j in product(qs, range(9))
            )
            rec["active"] += int(value > 0)
            savings += Q(v, 432) * value
        groups[tag[-1]].update(rec)
        expected[tag] = (rec["p"], rec["active"], savings * 10**15 // weight)
    for branch, stats in groups.items():
        print(branch, sorted(stats.items()))
    for mode in ("fast", "signed"):
        header, *body = (check.here / (mode + ".txt")).read_text().splitlines()
        assert header == "case tests active base credit total"
        rows = [line.split() for line in body]
        assert [row[0] for row in rows] == check.names
        for tag, n, t, b, c, m in rows:
            assert (int(n), int(t), int(c)) == expected[tag]
            assert int(b) + int(c) == int(m)
            assert int(m) > 0 if tag.endswith("B") else int(m) < 0
        print(mode, min(int(row[-1]) for row in rows if row[0].endswith("B")))
    print("PASS")


if __name__ == "__main__":
    run()
