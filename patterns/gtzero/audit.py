"""Reconstruct the physical widths and integrate the shortened target intervals."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import ceil, gcd
import gzip
import json

import check

if not __debug__:
    raise RuntimeError("Enable assertions")

core = check.core
code = (*check.prev.prev.code[:7], 0, 0)
check.prev.install()
core.request = check.group.request
core.allowed = check.allowed
check.n.physical = check.physical


def projections():
    specs = {
        10: (2, 0), 22: (2, 0), 28: (4, 0), 30: (6, 0), 40: (8, 2), 42: (6, 4),
        60: (12, 10), 66: (6, 4), 70: (2, 0), 88: (2, 0), 100: (4, 2),
        112: (16, 0), 126: (6, 4), 150: (6, 0), 210: (6, 4), 250: (2, 0),
        270: (6, 0), 420: (12, 0), 198: (6, 4), 330: (6, 4), 396: (6, 4),
    }
    labels = set(core.mixed) | set(core.domain("555T")[0][1])
    assert set(specs) <= labels
    for m in labels:
        d, y = specs.get(m, (1, 0))
        g = gcd(144, m)
        assert not g % d
        actual = {r for r in range(g) if core.allowed(m, r, code, None, "555T")}
        assert actual == set(range(y, g, d)), m
    return len(labels)


def digit_choices():
    # Rename the digits of 10, G and 30 to 0, 1 and 2, respectively.
    count = 0
    for a40, a60, a100 in product(range(5), range(5), range(1, 25, 5)):
        if a40 in (0, 1, 2) or a60 in (0, 1, a40):
            continue
        count += 1
        for z, q in product(range(2), range(8)):
            removed = {0}
            if not z:
                removed.add(2)
            if z and q % 2:
                removed.add(a60)
            if q % 4 == 1:
                removed.add(a40)
            children = {i for i in range(25) if i % 5 not in removed}
            if q % 2:
                children.discard(a100)
            inside = {i for i in children if i % 5 == 1}
            assert len(inside) == 5 - q % 2
            assert len(children - inside) == 5 * (2 + z * (q % 2 == 0) - (q % 4 == 1))
    return count


@cache
def direct(z, q, j, caps):
    # Representatives for the projections onto moduli 16 and 27. Ignore
    # every optional label when computing the lower bound for the reduction.
    reps = {10: 0, 22: 0, 28: 0, 30: 0, 40: 2, 42: 4, 60: 10, 66: 4,
            70: 0, 100: 2, 112: 0, 126: 10, 150: 0, 210: 4, 250: 0, 270: 0, 420: 0}
    active = {
        m for m, r in reps.items()
        if (2 * q - r) % gcd(m, 16) == 0 and (z + 3 * j - r) % gcd(m, 27) == 0
    }
    targets = active & {70, 210, 420}
    a, b, c = [
        sum((Q(1, gcd(m, p**3)) for m in active - targets if m % p == 0), Q())
        for p in (5, 7, 11)
    ]
    d, e, f = (Q(v, 1000) for v in caps)
    g, p, r = (1 / (1 - v) for v in (d, e, f))
    M = max(g / 5, min(1, (1 - a) * g))
    U, V = min(1, (1 - b) * p), min(1, (1 - c) * r)
    free = 5 - len(active & {10, 30, 40, 60})
    masses = [min(g / 5, max(0, M - k * g / 5)) for k in range(free)]
    assert sum(masses) == M and 7 * b + len(targets) <= 6
    last = min(1, (1 - b - Q(len(targets), 7)) * p)
    area = sum(masses[:-1]) * U + masses[-1] * last

    # Integrate the compulsory pair loss at the corners of its grid.
    # All optional conditions are omitted in the difference estimate.
    def integral(children):
        stop = g * children / 25
        assert Q() < stop <= M
        points = sorted({Q(), stop, M})
        value = Q()
        for lo, hi in zip(points, points[1:]):
            x = b + Q(len(targets) if lo < stop else 0, 7)
            loss = max(t * p * (x - e) + s * r * (c - f)
                       for s, t in product(range(2), repeat=2))
            value += (hi - lo) * loss
        return value

    credit = Q()
    if 100 in active:
        assert a >= d
        credit = integral(5) - integral(4)
    assert credit >= 0
    want = (1 - M, 1 - U, 1 - V, M * U - area, credit)
    assert want == check.physical(z, q, j, caps, (0, 0))
    return targets, a == d, credit


def constant(original, group, level):
    # Price the empty optional list, including any fractional part of rank one.
    shape, caps, order, bands = original
    d, e, f = (Q(v, 1000) for v in caps)
    assert len(group) <= 7 * (1 - e)
    mass = (Q(1, 25) + max(0, Q(4, 25) - d)) / (1 - d)
    loss = max(0, (Q(len(group), 7) - e) / (1 - e))
    amount = ceil(core.S * mass * loss / (3 * 2**level))
    prices = check.group.special((shape, caps, group, bands), group)
    assert prices == {m: amount if m == 70 else 0 for m in group}


assert {q.stem for q in check.here.glob("*.gz")} == {"Z"}
cert = json.load(gzip.open(check.here / "Z.gz"))
stats = Counter()
saving = Q()
weight = 0
print("labels", projections(), "digit choices", digit_choices())
for key, mul in cert:
    stats[key[0]] += 1
    if key[0] != "p":
        continue
    _, z, level, r, d, e, f, order = key
    original, group = core.request(key, code, "555T")
    weight += mul
    if z >= 3:
        assert not group
        continue
    mandatory = z == 1 or (level >= 2 and r % 2 == 0)
    assert bool(group) == (mandatory and e <= 714)
    if group:
        constant(original, group, level)
        stats["group_70_" + str(group[1])] += 1
    value = Q()
    for q, j in product(range(r, 8, 2**(level - 1)), range(9)):
        targets, equal, credit = direct(z, q, j, (d, e, f))
        if group:
            assert set(group) == targets
        stats["cells"] += 1
        if credit:
            assert q % 2 and group == (70, 210)
            stats["positive"] += 1
            stats["at_cap"] += equal
        value += credit
    stats["active"] += value > 0
    saving += mul * value / 432
extra = saving * 10**15 // weight
print("records", sorted(stats.items()))
print("credit", extra)
for mode in ("fast", "signed"):
    header, line = (check.here / (mode + ".txt")).read_text().splitlines()
    assert header == "case tests active base credit total"
    tag, count, used, base, gain, total = line.split()
    assert tag == "Z" and int(count) == stats["p"] and int(used) == stats["active"]
    assert int(gain) == extra and int(base) + extra == int(total) > 0
    print(mode, total)
print("PASS")
