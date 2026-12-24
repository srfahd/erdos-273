"""Construct optimal placements in a single region and check them by CRT."""

from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt


def factor(m):
    i = j = 0
    while m % 2 == 0:
        i += 1
        m //= 2
    while m % 3 == 0:
        j += 1
        m //= 3
    assert m == 1 and i
    return max(0, i - 2), max(0, j - 1)


def choices(limit):
    for i in range(1, limit.bit_length()):
        m = 2**i
        while m <= limit:
            if m > 72 and all((m + 1) % n for n in range(2, isqrt(m + 1) + 1)):
                yield m
            m *= 3


def cylinder(p, d, left):
    """Map successive fractional digits to successive low digits of k."""
    n = p**d
    value = n * left
    assert value.denominator == 1 and 0 <= value < n
    a = 0
    for _ in range(d):
        value, t = divmod(int(value), p)
        a = p * a + t
    return a, n


def pack(moduli):
    blocks = {}
    groups = {}
    for m in moduli:
        d, e = factor(m)
        if not e:
            tag, x, y = "A", F(1, 2), F()
        elif not d:
            tag, x, y = "B", F(), F(1, 3)
        elif d == 1:
            assert e >= 3
            tag, x, y = "C1", F(), F(5, 9)
        elif e == 1:
            assert d >= 3
            tag, x, y = "C2", F(1, 4), F(2, 3)
        else:
            tag, x, y = f"C3-{e}-{d == 2}", F(), 1 - F(3 if d == 2 else 2, 3**e)
        groups.setdefault(tag, []).append((d, e, m, x, y))
    for tag, items in groups.items():
        shift = F()
        for d, e, m, x, y in sorted(items):
            if tag in ("B", "C1"):
                y += shift
                shift += F(1, 3**e)
            else:
                x += shift
                shift += F(1, 2**d)
            a, h = cylinder(2, d, x)
            b, j = cylinder(3, e, y)
            k = a + h * ((b - a) * pow(h, -1, j) % j)
            assert m == h * j * gcd(12, m)
            blocks[m] = k, h * j, tag[0]
    return blocks


def intersects(a, h, b, j):
    return (a - b) % gcd(h, j) == 0


def check(moduli):
    blocks = pack(moduli)
    assert sorted(blocks) == sorted(moduli)
    for k, n, _ in blocks.values():
        assert not intersects(k, n, 0, 6)
    for (a, h, s), (b, j, t) in combinations(blocks.values(), 2):
        assert intersects(a, h, b, j) == ({s, t} == {"A", "B"})
    for z, r in enumerate((6, 10, 2, 9)):
        actual = []
        for x in range(144):
            if x % 2 * 3 + x % 3 == z and all(
                x % m != a
                for m, a in zip((4, 6, 12, 16, 18, 36, 72), (0, 1, 3, 3, 5, 17, 9))
            ):
                actual.append(x)
        assert actual == [x for x in range(r, 144, 12) if z != 3 or x % 72 != 9]
        for m, (k, n, _) in blocks.items():
            phase = (r + 12 * k) % m
            assert ((phase - r) // gcd(12, m) * pow(12 // gcd(12, m), -1, n)) % n == k
    a, b, c = [
        sum((F(1, n) for k, n, t in blocks.values() if t == g), F()) for g in "ABC"
    ]
    print(
        len(moduli),
        "classes",
        "relative areas",
        a,
        b,
        c,
        "optimal density",
        (a + b - a * b + c) / 12,
    )


if __name__ == "__main__":
    check([96, 108])
    check([96, 108, 192])
    check(sorted(choices(10**6)))
    check(
        sorted(
            2**i * 3**j
            for i in range(1, 21)
            for j in range(14)
            if 72 < 2**i * 3**j <= 10**6 and 2**i * 3 ** j not in (144, 216)
        )
    )

    pool = list(choices(10**6))
    assert len(pool) == 33
    gain = sum((F(4, 5) if m % 3 else F(7, 8) if m % 4 else F(1)) / m for m in pool)
    print("fixed eight, remaining density", F(244, 720) - gain)
