from itertools import product
from math import gcd, lcm
from collections import Counter
import sys
from pathlib import Path

src = Path(__file__).resolve().parent
sys.path.insert(0, str(src))
import check as w
import rows

D = {4: 1, 6: 1, 12: 3, 16: 2, 18: 5}


def free(k, d):
    return all(k % m != t for m, t in d.items())


odd = 0
for t, r in product(range(1, 36, 2), range(1, 72, 2)):
    s = [i for i in range(1, 144, 2) if free(i, {**D, 36: t, 72: r})]
    assert any(all(j in s for j in range(i, 144, 72)) for i in range(1, 72, 2))
    odd += 1
print("odd", odd)
allowed = {
    96: (2, 12),
    192: (10, 12),
    256: (2, 4),
    108: (8, 12),
    162: (4, 6),
    486: (2, 6),
}


def phases(ms):
    return product(*(range(*[allowed[m][0], m, allowed[m][1]]) for m in ms))


binary = 0
mins = [257] * 3
for triple in phases([96, 192, 256]):
    n1, n2, n3 = triple
    for z in range(3):
        cols = [
            i
            for i in range(2, 256, 4)
            if i % 16 != 2
            and i != n3
            and (z != 1 or i % 64 != n2 % 64)
            and (z != 2 or i % 32 != n1 % 32)
        ]
        assert len(cols) >= w.W[1][z]
        mins[z] = min(mins[z], len(cols))
    binary += 1
assert list(w.W[1]) == mins and list(w.W[0]) == [64] * 3
print("binary", binary, mins)
ternary = 0
mins = [[244] * 3, [244] * 3]
for triple in phases([108, 162, 486]):
    n1, n2, n3 = triple
    for z in range(3):
        rows1 = {
            t
            for t in range(z, 243, 3)
            if (z != 1 or t % 81 != n2 % 81) and (z != 2 or t % 243 != n3 % 243)
        }
        rows0 = {t for t in rows1 if z != 2 or t % 27 != n1 % 27}
        assert rows0 <= rows1
        for s, r in enumerate((rows0, rows1)):
            assert len(r) >= w.H[s][z]
            mins[s][z] = min(mins[s][z], len(r))
    ternary += 1
assert list(map(list, w.H)) == mins
print("ternary", ternary, mins)
U = rows.Domain(
    [
        i
        for i in range(62208)
        if free(
            i, {**D, 36: 11, 72: 35, 96: 14, 192: 10, 256: 6, 108: 8, 162: 4, 486: 20}
        )
    ],
    8,
    5,
)
assert len(U) == len(w.U)
for s in (0, 1, 2):
    actual = U if s == 2 else rows.Domain([x for x in U if x % 4 // 2 == s], 8, 5)
    B = w.X if s == 2 else w.halves[s]
    for z in range(6):
        get = lambda V: sorted(
            Counter(v % 243 for v in V if 3 * (v % 2) + v % 3 == z).values()
        )
        assert get(actual) == get(B.U)
    for m in w.g[0][0]:
        p, q = 256 // gcd(256, m), 243 // gcd(243, m)
        denom = lcm(62208, m)
        for z in range(3):
            occ = [
                min(p, w.W[j][z]) * min(q, w.H[j][z])
                for j in ((s,) if s != 2 else (0, 1))
            ]
            u = sum(occ) if m % 4 else max(occ)
            assert B.V[m][z] == (u * w.S + denom - 1) // denom
        assert B.V[m][5] == (min(p, 32) * min(q, 27) * w.S + denom - 1) // denom
        assert all(t >= rows.up(v) for t, v in zip(B.V[m], rows.third(actual, m)))
print("pure", len(w.g[0][0]) * 3)
