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
for h, r, s, t, j in product(range(2), (0, 1, 3, 5), (0, 1, 3, 5), range(3), range(9)):
    # Half of 420, regions of 270 and 198, third of 126, ninth of 270.
    tag = str(h)
    if r == 1:
        tag += str(int(j % 3 != t)) + ("Y" if s == 1 else "N")
        if h and s == 1:
            tag = "open"
    elif r == 0:
        tag = "open"
    counts[tag] += 1
assert set(counts) == {*check.names, "open"}
print("nominal", sorted(counts.items()))


def project(tag):
    parity = int(tag[0])
    fixed = {10:(2,0), 22:(2,0), 28:(4,0), 30:(6,0), 40:(8,2), 42:(6,4),
             60:(12,10), 66:(6,4), 70:(2,0), 88:(2,0), 100:(4,2), 126:(6,4),
             150:(6,0), 210:(6,4), 250:(2,0), 420:(12,4+6*parity)}
    fixed[270] = (2,1) if len(tag) == 1 else (6,4)
    code = (*check.prev.code[:7], tag)
    for m in labels:
        g = gcd(144, m)
        l, r = fixed.get(m, (1,0))
        expected = {a for a in range(g) if a % l == r}
        if m == 198 and len(tag) == 3:
            expected = {a for a in range(g) if (a % 6 == 4) == (tag[-1] == "Y")}
        actual = {a for a in range(g) if check.core.allowed(m, a, code, None, "555T")}
        assert expected == actual, (tag, m, expected, actual)


@cache
def direct(z, q, j, tag, caps):
    # Reconstruct the active classes before projecting to primes 5, 7 and 11.
    col = {10:0, 22:0, 28:0, 30:0, 40:2, 42:0, 60:2, 66:0, 100:2, 126:0, 150:0, 250:0}
    row = {42:1, 60:1, 66:1, 126:1}
    if len(tag) == 3:
        col[270] = 0
        row[270] = 1 + 3*int(tag[1])
    active = {m for m in col if (2*q-col[m]) % gcd(16, m) == 0
              and (z+3*j-row.get(m,0)) % gcd(27, m) == 0}
    a, b, c = [sum((Q(1, gcd(p**3, m)) for m in active if m % p == 0), Q())
               for p in (5,7,11)]
    d, e, f = (Q(v, 1000) for v in caps)
    v5, v7 = Q(1,5)/(1-d), Q(1,7)/(1-e)
    M = max(v5, min(1, (1-a)/(1-d)))
    U = min(1, (1-b)/(1-e))
    V = min(1, (1-c)/(1-f))
    n = 1 + z + int(z == 1 and q % 2 == int(tag[0]))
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
