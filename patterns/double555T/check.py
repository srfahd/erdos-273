"""Two simultaneous thinnings in the first word. The old 540 remains separate."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import gzip
import json
import sys
import math

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from pair555T import check as p
from more198Z import check as core

assert core.mixed is p.sieve.mixed
periods = {150: 300, 270: 540}
for m in periods:
    a, b, d, e, f = core.mixed[m]
    assert 2**a * 3**b * 5**d == m and e == f == 0
    core.mixed[m] = a + 1, b, d, e, f
assert core.mixed[270] == core.mixed[540]


def address_gcd(x, y):
    if x == 144:
        y = periods.get(y, y)
    elif y == 144:
        x = periods.get(x, x)
    return math.gcd(x, y)


def lengths(z, q, j):
    length = (
        208
        + 200 * (z == 0)
        + 40 * (z == 0 and q % 2 == 0)
        + 40 * (q % 2 == 1)
        + 200 * (q % 4 == 1)
        + 200 * (z == 0 and q % 2 == 1)
        + 200 * (z == 0 and j == 0 and q % 2 == 0)
    )
    seven = (z == 1) + (q % 2 == 0) + (z == 1 and j % 3 == 0)
    eleven = 1 + (z == 1) + (q % 4 == p.at88)
    return length, seven, eleven


def allowed(m, r, code, unused, cut):
    q = r // 2
    z = r % 3 + 3 * (r % 2)
    if m == 100:
        return r % 2 == 0 and q % 2 == 1
    if m == 60:
        return z == 0 and q % 2 == 1
    if m in periods:
        return z == 0 and q % 2 == 0
    return p.allowed(m, r, code, unused, cut)


# The mass in one large region of the binary/ternary support, and
# the index in p.local of the extra credit (11 or 7 respectively).
labels = {336: (48, 2), 352: (96, 1), 396: (36, 1), 448: (192, 2), 378: (54, 2)}


@cache
def special(z, q, j, y, caps, m):
    _, index = labels[m]
    basic = p.local(z, q, j, y, caps)[index]
    if not refined or m not in (396, 378):
        return basic
    w, g, h = lengths(z, q, j)
    g += q == 0
    if m == 378:
        return basic if g <= 3 else Q()
    h += z == 1 and j % 3 == y
    d, e, f = caps

    def loss(p, count, cap):
        return Q(max(0, 1000 * count - p * cap), p * (1000 - cap))

    second = loss(11, h + 2, f) - 2 * loss(11, h + 1, f) + loss(11, h, f)
    return basic + loss(7, g, e) * Q(200 * z, 1000 - d) * second


def addresses(m):
    return 54 if m == 378 else math.gcd(144, m)


@cache
def extra(z, level, u, caps, m, r):
    assert z in (0, 1)
    if m == 378 and not refined:
        return Q()
    denom = math.lcm(2**level, 3, math.gcd(m, 64 * 27))
    assert denom == math.lcm(2**level, labels[m][0])
    choices = (0, 1) if p.at198 == 3 else (p.at198,)
    qs = [q for q in p.columns(level, u) if (2 * q - r) % math.gcd(16, m) == 0]
    assert qs
    if m == 378:
        rows = [r // 3 % 9]
    elif m == 396:
        rows = range(r % 9 // 3, 9, 3)
    else:
        rows = range(9)
    return min(
        sum(special(z, q, j, y, caps, m) for j in rows for q in qs)
        / (denom * len(rows) * len(qs))
        for y in choices
    )


def adjustment(cert, jobs, code):
    weight = 0
    ordinary = Q()
    before = {m: Counter({r: Q() for r in range(addresses(m))}) for m in labels}
    after = {m: prices.copy() for m, prices in before.items()}
    for k, v in cert:
        if k[0] != "p":
            continue
        _, z, level, u, d, e, f, order = k
        weight += v
        caps = d, e, f
        if z < 2:
            ordinary += v * p.credits(z, level, u, caps)[0]
        fees = jobs[core.request(k, code, "555T")]
        for m in labels:
            price = Q(fees[m], core.S)
            for r in range(addresses(m)):
                g = math.gcd(144, m)
                if r % g not in core.residues(z, level, u, g):
                    continue
                before[m][r] += v * price
                bonus = extra(z, level, u, caps, m, r) if z < 2 else Q()
                after[m][r] += v * (price - bonus)
    savings = [max(before[m].values()) - max(after[m].values()) for m in labels]
    assert min(savings) >= 0
    return tuple(v * 10**15 // weight for v in (ordinary, *savings))


def run(B):
    global refined
    p.lengths = lengths
    core.gcd, core.factors, core.allowed = address_gcd, p.factors, allowed
    code = (1, 0, 1, 1, 0, 0, 0)
    print(
        "case tests old_floor pair_floor extra336 extra352 extra396 extra448 extra378 final_floor"
    )
    for tag in ("s", "00", "01", "1", "20", "21", "3"):
        refined = tag == "21"
        p.small = tag == "s"
        p.at88 = 4 if p.small else int(tag[0])
        p.at198 = 3 if len(tag) == 1 else int(tag[1])
        p.include112 = True
        for fun in (p.local, p.factors, p.credits, special, extra):
            fun.cache_clear()
        with gzip.open(here / (tag + ".gz")) as stream:
            cert = json.load(stream)
        keys = {core.request(k, code, "555T") for k, v in cert if k[0] == "p"}
        assert all(strip == 0 for _, strip, _ in keys)
        jobs = {k: core.evaluate(k) for k in sorted(keys)}
        n, old = core.check(code, "555T", None, cert, B, jobs)
        adjust = adjustment(cert, jobs, code)
        print(tag, n, old, *adjust, old + sum(adjust), flush=True)
        assert old + sum(adjust) > 0


if __name__ == "__main__":
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    run(core.revised(note, update))
