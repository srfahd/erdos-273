"""Finite digit checks for the relabeling lemma. No external data or optimizer."""

from collections import Counter
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def target(a, b):
    if b % 2:
        assert (a + b - 46) % 36 == 0
        return 35
    assert b % 8 != 2
    return 0 if b % 4 == 0 else 6


def binary(x, b):
    if b % 8 == 4 and x % 4 == 0 or b % 8 == 7 and x % 4 == 3:
        return x ^ 4
    return x


def ternary(y, s, a, b):
    if s == 0 and b % 2 == 0:
        return (y + target(a, b) - b) % 9
    if s == 1 and a == 35 and y in (2, 8):
        return 10 - y
    return y


def preserves(values, p):
    assert set(values) == set(range(len(values)))
    q = 1
    while q <= len(values):
        assert all(v % q == values[x % q] % q for x, v in enumerate(values))
        q *= p


def run():
    pairs = [
        (a, b)
        for a, b in product((11, 35), range(72))
        if (b % 2 == 0 and b % 8 != 2) or (a + b - 46) % 36 == 0
    ]
    totals = Counter()
    for a, b in pairs:
        t = target(a, b)
        X = [binary(x, b) for x in range(16)]
        Y = [[ternary(y, s, a, b) for y in range(9)] for s in range(2)]
        preserves(X, 2)
        for row in Y:
            preserves(row, 3)
        head = {4: 1, 6: 1, 12: 3, 16: 2, 18: 5, 36: a, 72: b}
        dest = {**head, 36: 11, 72: t}
        for m, v in head.items():
            for p, power, table in ((2, 16, X), (3, 9, Y[v % 2])):
                q = 1
                while m % (q * p) == 0:
                    q *= p
                assert q <= power and table[v % power] % q == dest[m] % q
        for c in range(0, 10, 2):
            assert X[c % 16] % 2 == 0
            for d in range(5):
                if d == c % 5:
                    continue
                scale = pow(d - c, -1, 5)
                Z = [((x - c) * scale) % 5 for x in range(5)]
                preserves(Z, 5)
                assert Z[c % 5] == 0 and Z[d] == 1
        totals[11, t] += 1
    assert totals == {(11, 0): 36, (11, 6): 18, (11, 35): 4}
    for p in (7, 11):
        for d in range(p):
            W = [(x - d) % p for x in range(p)]
            preserves(W, p)
            assert W[d] == 0
    print("Pairs", len(pairs), "representatives", sorted(totals.items()))
    print("PASS")


if __name__ == "__main__":
    run()
