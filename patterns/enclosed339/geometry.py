"""Audit the (0, 11) branch after removing 36 and 72 on the exact 144 grid."""

from pathlib import Path
import sys
from itertools import product
from math import gcd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check as w

head = {4: 1, 6: 1, 12: 3, 16: 2, 18: 5}
free = {x for x in range(144) if all(x % m != v for m, v in head.items())}


def labels(region, net):
    s, j = divmod(region, 3)
    P = [x for x in net if x % 2 == s and x % 3 == j]
    widths = sorted(sum(x % 9 == r for x in P) for r in range(j, 9, 3))
    prices = []
    for m in w.g[0][0]:
        g = gcd(m, 144)
        prices.append(max([sum(x % g == a for x in P) for a in range(g)]))
    return tuple(widths), tuple(prices)


def signature(a, b):
    net = {x for x in free if x % 36 != a and x % 72 != b}
    domains = [net, [x for x in net if x % 4 == 0], [x for x in net if x % 4 in (2, 3)]]
    assert [len(u) for u in domains] == [65, 32, 33]
    regs = [tuple(labels(z, u) for u in domains) for z in range(6)]
    assert regs[(a + 1) % 3] == regs[(a + 2) % 3]
    assert len(set(regs[:3])) == 2
    return tuple(sorted(regs[:3])), tuple(regs[3:])


target = signature(0, 11)
count = 0
for a, b in product(range(0, 36, 4), range(1, 72, 2)):
    if not any(x % 72 == b for x in free):
        continue
    assert any(x % 36 == a for x in free)
    assert signature(a, b) == target
    count += 1
assert count == 36
print("pairs", count)
print("PASS")
