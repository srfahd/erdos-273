"""Simultaneous normalizations of 28, 40, 112, 240 and of 270, 126, 180."""

from collections import Counter
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def check_tree(p, height, permute):
    for k in range(1, height + 1):
        m = p**k
        images = [permute(x) % m for x in range(m)]
        assert len(set(images)) == m
        assert all(permute(x) % m == images[x % m] for x in range(p**height))


def binary():
    counts = Counter()
    for h28, q40, r112, u240 in product(range(2), range(4), range(8), range(8)):
        if h28 != r112 % 2 or h28 == q40 % 2:
            continue

        def shift(q):
            # Put 28 on even q and 40 at q=1 modulo 4.
            return q ^ h28 ^ (q40 & 2)

        def align(q):
            x = shift(q)
            return x ^ shift(r112) if not x % 2 else x

        target = align(u240)

        def octant(q):
            x = align(q)
            return x ^ 4 if target > 4 and x % 4 == target % 4 else x

        # On the large parity x=2q. Fix the small parity pointwise.
        check_tree(2, 8, lambda x: x if x % 2 else 2 * octant(x // 2))
        assert octant(r112) == 0 and octant(q40) % 4 == 1
        assert octant(u240) in range(5)
        for q in range(8):
            assert (octant(q) % 2 == 0) == (q % 2 == h28)
        counts[octant(u240)] += 1
    assert [counts[i] for i in range(5)] == [16, 32, 32, 32, 16]
    print("binary choices", sum(counts.values()))


def ternary():
    count = 0
    for y270, t126, t180, region in product(range(9), range(3), range(3), range(2)):
        mark = (y270, t126)[region]

        def transform(x):
            # Apply only on the large parity. Preserve the region modulo 3.
            d = x % 3
            if d == 2:
                return x
            q = x // 3 - (y270, t126)[d]
            if region == d and (t180 - mark) % 3 == 2:
                q = -q
            return d + 3 * q

        check_tree(3, 5, transform)
        assert transform(3 * y270) % 27 == 0
        assert transform(3 * t126 + 1) % 9 == 1
        assert transform(region + 3 * t180) % 9 == region + 3 * int(
            (t180 - mark) % 3 != 0
        )
        count += 1
    assert count == 162
    print("ternary choices", count)


if __name__ == "__main__":
    binary()
    ternary()
    print("PASS")
