"""Check the location projections and the available widths off the digit G."""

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
labels = set(check.core.mixed) | set(check.core.domain("555T")[0][1])
counts = Counter()
for a, b, r, s, t in product(range(0,8,2), range(4), (0,1,3,5), (0,1,3,5), (0,1,3,5)):
    # Eighth of 112, quarter of 88 and regions of 330, 198 and 396.
    e = str(b if b % 2 else b ^ (a % 4))
    tag = e if r != 1 else e + ("N" if s != 1 else "Y")
    if tag[-1] == "Y" and e != "1" and t != 1:
        tag = e + "C"
    counts[tag if tag in check.names else "open"] += 1
assert set(counts) == {*check.names, "open"}
assert counts["open"] == 12
print("normalized", sorted(counts.items()))


def project(tag):
    parity = 1
    fixed = {10:(2,0), 22:(2,0), 28:(4,0), 30:(6,0), 40:(8,2), 42:(6,4),
             60:(12,10), 66:(6,4), 70:(2,0), 88:(2,0), 100:(4,2), 126:(6,4),
             150:(6,0), 210:(6,4), 250:(2,0), 420:(12,4+6*parity)}
    fixed[270] = (6,0)
    fixed[112] = (16,0)
    fixed[88] = (8,2*int(tag[0]))
    code = (*check.prev.prev.code[:7], tag)
    for m in labels:
        g = gcd(144, m)
        l, r = fixed.get(m, (1,0))
        expected = {a for a in range(g) if a % l == r}
        if m == 330:
            expected = {a for a in range(g) if (a % 6 == 4) == (len(tag) == 2)}
        if m == 198 and len(tag) == 2:
            expected = {a for a in range(g) if (a % 6 == 4) == (tag[-1] != "N")}
        if m == 396 and tag[-1] == "C":
            expected = {a for a in range(g) if a % 6 != 4}
        actual = {a for a in range(g) if check.core.allowed(m, a, code, None, "555T")}
        assert expected == actual, (tag, m, expected, actual)


@cache
def direct(z, q, j, tag, caps):
    # Reconstruct the active classes before projecting to primes 5, 7 and 11.
    col = {10:0, 22:0, 28:0, 30:0, 40:2, 42:0, 60:2, 66:0, 100:2, 126:0, 150:0, 250:0}
    row = {42:1, 60:1, 66:1, 126:1}
    col[270] = 0
    col[88] = 2*int(tag[0])
    col[112] = 0
    active = {m for m in col if (2*q-col[m]) % gcd(16, m) == 0
              and (z+3*j-row.get(m,0)) % gcd(27, m) == 0}
    a, b, c = [sum((Q(1, gcd(p**3, m)) for m in active if m % p == 0), Q())
               for p in (5,7,11)]
    d, e, f = (Q(v, 1000) for v in caps)
    v5, v7 = Q(1,5)/(1-d), Q(1,7)/(1-e)
    M = max(v5, min(1, (1-a)/(1-d)))
    U = min(1, (1-b)/(1-e))
    V = min(1, (1-c)/(1-f))
    n = 1 + z + int(z == 1 and q % 2 == 1)
    free = 5 - len(active & {10, 30, 40, 60})
    widths = [U]*(free-1) + [max(v7, min(1, (1-b-n*Q(1,7))/(1-e)))]
    rest = M
    area = Q()
    for w in sorted(widths, reverse=True):
        x = min(v5, rest)
        area += x*w
        rest -= x
    assert rest == 0
    assert check.physical(z, q, j, caps, (tag,)) == (1-M, 1-U, 1-V, M*U-area, Q())


expected = []
print("tag tests cells")
for tag in check.names:
    project(tag)
    tests = cells = 0
    for key, weight in json.load(gzip.open(check.here / (tag + ".gz"))):
        if key[0] != "p":
            continue
        tests += 1
        _, z, level, r, d, e, f, order = key
        if z < 2:
            for q, j in product(range(r, 8, 2**(level-1)), range(9)):
                direct(z, q, j, tag, (d,e,f))
                cells += 1
    expected.append((tag, tests))
    print(tag, tests, cells)
print("labels", len(labels), "tests", sum(x[1] for x in expected))
for mode in ("fast", "signed"):
    header, *body = (check.here / (mode + ".txt")).read_text().splitlines()
    assert header == "tag tests margin"
    rows = [r.split() for r in body]
    assert [(tag, int(t)) for tag, t, m in rows] == expected
    minimum = min(int(m) for tag, t, m in rows)
    assert minimum > 0
    print(mode, minimum)
print("PASS")
