from math import gcd, lcm
from collections import Counter
from itertools import combinations


def free(a, b):
    H = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: a, 72: b}
    return tuple(
        tuple(x for x in range(i, 144, 6) if all(x % m != y for m, y in H.items()))
        for i in range(6)
    )


def sig(L):
    widths = sorted(Counter(x % 9 for x in L).values())
    maxima = [
        max(Counter(x % d for x in L).values(), default=0)
        for d in (16, 18, 36, 48, 72, 144)
    ]
    return widths, maxima


T = free(6, 10)
print([sig(x) for x in T])
C = Counter()
bad = set()
for a in (6, 30):
    for b in range(72):
        if b % 6 not in (0, 1, 2, 4) or b % 24 == 22 or (a + b) % 36 == 0:
            continue
        L = free(a, b)
        assert all(sig(x) == sig(T[i]) for i, x in enumerate(L) if i != 4), (a, b, L)
        assert len(L[4]) in (8, 9)
        for r in range(10, 96, 12):
            if r % 16 == 2:
                continue
            compatible = []
            for D in combinations(L[4], 8):
                widths, mx = sig(D)
                assert widths == sig(T[4])[0] and all(
                    x <= y for x, y in zip(mx, sig(T[4])[1])
                ), (a, b, r, D, sig(D))
                compatible.append(sum(x % 144 in D and x % 96 == r for x in range(288)))
            if min(compatible) > 2:
                bad.add((a, b, r))
            C[len(L[4]), min(compatible)] += 1
print(C, sum(C.values()))
print(sorted(bad))
assert bad == {
    (a, b, r) for a in (6, 30) for b in (10, 34, 58) for r in (22, 46, 70, 94)
}
for a, b, r in bad:
    H = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: a, 72: b}
    assert all((r - y) % gcd(m, 96) for m, y in H.items()) and r % 2 == 0
print("PASS")
