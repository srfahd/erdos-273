"""Audit the two even-72 representations used in the Pérez update."""

from collections import Counter
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def valid(a, b):
    H = {4: 1, 6: 1, 12: 3, 16: 2, 18: 5, 36: a, 72: b}
    return {i for i in range(144) if all(i % m != r for m, r in H.items())}


def stats(a, b):
    U = valid(a, b)
    out = {}
    for z in range(6):
        V = {i for i in U if i % 2 == z // 3 and i % 3 == z % 3}
        out[z, "widths"] = sorted(
            [sum(i % 9 == r for i in V) for r in range(z % 3, 9, 3)]
        )
        for d in range(1, 145):
            if 144 % d == 0:
                out[z, d] = max(Counter(i % d for i in V).values(), default=0)
    return out


def ternary(a, b, x):
    if x % 2 == 0:
        return (x - b) % 9
    return {2: 8, 8: 2}.get(x % 9, x % 9) if a == 35 else x % 9


def binary(a, b, x):
    return (x % 16) ^ 4 if b % 8 == 4 and not x % 4 else x % 16


def action(a, b, x):
    return next(y for y in range(binary(a, b, x), 144, 16) if y % 9 == ternary(a, b, x))


A = stats(11, 0)
B = stats(11, 54)
assert stats(11, 6) == B
assert {k: (A[k], v) for k, v in B.items() if v != A[k]} == {
    (0, 4): (10, 12),
    (0, 12): (10, 12),
}
for k, v in A.items():
    if k[1] == "widths":
        assert v == B[k]
    else:
        assert v <= B[k]
for base in [A, B]:
    for z, d in base:
        assert base[z, d] == base[{1: 2, 2: 1}.get(z, z), d]
counts = Counter()
for a, b in product((11, 35), range(0, 72, 2)):
    if b % 8 == 2:
        continue
    t = 0 if b % 4 == 0 else 54
    counts[t] += 1
    D = stats(a, b)
    for (z, d), entry in D.items():
        f = (z - b) % 3 if z < 3 else z
        assert entry == (A if t == 0 else B)[f, d]
    images = [action(a, b, x) for x in range(144)]
    assert set(images) == set(range(144))
    for m in range(2, 145, 2):
        if 144 % m == 0:
            assert all(images[i] % m == images[i % m] % m for i in range(144))
    assert {images[i] for i in valid(a, b)} == valid(11, t)
    for m, x, y in [
        (4, 1, 1),
        (6, 1, 1),
        (12, 3, 3),
        (16, 2, 2),
        (18, 5, 5),
        (36, a, 11),
        (72, b, t),
    ]:
        assert images[x] % m == y
assert counts == {0: 36, 54: 18}
print("CRT permutations, even 72, grouped by normalized residue", dict(counts))
print(
    "Only slot 0 divisors 4 and 12 differ. Upper counts 12 verified on all geometries."
)
print("PASS")
