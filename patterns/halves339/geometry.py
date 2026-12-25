"""Audit the (11, 2) branch with 108 removed on the exact 432 grid."""

from pathlib import Path
import sys
from itertools import product
from math import gcd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check as w

head = {4: 1, 6: 1, 12: 3, 16: 2, 18: 5}
free = {x for x in range(432) if all(x % m != v for m, v in head.items())}


def labels(region, net):
    s, j = divmod(region, 3)
    P = [x for x in net if x % 2 == s and x % 3 == j]
    widths = sorted(sum(x % 27 == r for x in P) for r in range(j, 27, 3))
    prices = []
    for m in w.g[0][0]:
        g = gcd(m, 432)
        prices.append(max([sum(x % g == a for x in P) for a in range(g)]))
    return tuple(widths), tuple(prices)


def signature(a, b, c):
    net = {x for x in free if x % 36 != a and x % 72 != b and x % 108 != c}
    domains = [net, [x for x in net if x % 4 == 0], [x for x in net if x % 4 in (2, 3)]]
    assert [len(u) for u in domains] == [194, 108, 86]
    regs = [tuple(labels(z, u) for u in domains) for z in range(6)]
    assert regs[(b + 1) % 3] == regs[(b + 2) % 3]
    assert len(set(regs[:3])) == 2
    return tuple(sorted(regs[:3])), tuple(regs[3:])


target = signature(11, 2, 35)
count = 0
for a, b in product(range(1, 36, 2), range(2, 72, 8)):
    net = {x for x in free if x % 36 != a and x % 72 != b}
    if not any(x % 36 == a for x in free):
        continue
    odd = {x for x in net if x % 2}
    assert len(odd) == 12 and len({x % 36 for x in odd}) == 1
    choices = sorted({x % 108 for x in odd})
    assert len(choices) == 3
    for c in choices:
        assert sum(x % 108 == c for x in odd) == 4
        assert signature(a, b, c) == target
        count += 1
assert count == 54
print("triples", count)
print("PASS")
