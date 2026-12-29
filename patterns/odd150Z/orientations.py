"""Check every implemented cap and every binary orientation before compression."""

from collections import Counter
from itertools import product
from fractions import Fraction as Q
import gzip
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from odd150Z.check import cuts, fix, bounds
from odd150Z.confirm import saving, domain
from odd150Z.routes import vector

orientations = list(product((1, 3, 5, 7), (1, 3), (1, 3)))
n = 0
for d, z in product(range(801), (0, 1)):
    e, l = bounds(z, d)
    assert (e, l, l, l) == saving(d, z)
    assert 0 <= l <= e <= Q(800 - d, 1000 - d)
    for a, b, c in orientations:
        means = []
        for x in range(1, 8, 2):
            scalar = 200 * (2 - z + (x == a) + (z == 0 and x % 4 == b)) + 40 * (
                x % 4 == c
            )
            means.append(Q(max(0, min(scalar, 800) - d), 1000 - d))
        means.sort()
        for k in (1, 2, 4):  # rank one is a single band of mass one half
            assert sum(means[:k]) >= sum((l, l, e, e)[:k]), (a, b, c, z, d, e, l, k)
        n += 1
assert n == 25632
print("orientations with caps", n)
assignments = {}
S = Counter()
for cut, cases in cuts().items():
    domains = domain(cut)
    assert all(set(domains[z][0][0]) == {128} for z in (0, 1))
    v = vector(cut)
    assert v.is_file()
    S[v] += 1
    for k, w in json.load(gzip.open(v)):
        assert w > 0
        if k[0] == "p":
            assert k[1] in (0, 1, 3, 5) and k[2] == 2 and k[6:8] == [5, 0]
            assert set(k[-1]) >= {100, 150, 250, 88, 66, 60}
    for case in cases:
        assert case not in assignments
        assignments[case] = cut
        a, b, c, t, u, p = case
        f = dict(fix(cut, case))
        if b in (0, 1):
            assert cut == (str(b) + str(c) if c in (0, 1) else str(b) + "S")
            assert f == ({} if c in (0, 1) else {486: c})
        elif a in (0, 1):
            assert cut == "LSX" and f == {108: a, 162: b}
        elif a != b:
            assert cut == str(a) + str(b) + "X" and not f
        elif c == 0:
            assert cut == str(a) * 2 + "0" and not f
        elif t != 8 - a:
            assert cut == str(a) * 2 + str(c) + "B" and f == {96: t}
        elif u != 8 - a:
            assert cut == str(a) * 2 + str(c) + "O" and f == {192: u}
        elif p == 0:
            assert cut == str(a) * 2 + str(c) + "D" and f == {256: 0}
        else:
            assert cut == str(a) * 2 + str(c) + "T" and not f
assert set(assignments) == set(product(*[(0, 1, 3, 5)] * 5, (0, 3)))
assert len(S) == 20
print("assignments", len(assignments), "vectors", len(S))
print("PASS")
