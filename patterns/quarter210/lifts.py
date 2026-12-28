"""Finite checks for the examples of the projection lemma, without price tables."""

from itertools import product
from math import gcd, isqrt, lcm

if not __debug__:
    raise RuntimeError("Enable assertions")


def admissible(m):
    return m >= 4 and all((m + 1) % p for p in range(2, isqrt(m + 1) + 1))


def siblings(radices, labels):
    """Test the construction on every missing descendant of a fixed 210 class.

    Translation gives the same congruences for every other class.
    """
    used = set()
    n = 210
    steps = []
    for d, mods in zip(radices, labels, strict=True):
        assert d >= 2 and len(mods) == d - 1
        parent = n
        n *= d
        for m in mods:
            assert admissible(m) and n % m == 0 and m not in used
            assert m not in {4, 6, 10, 12, 16, 18, 30, 36, 42, 70, 72, 210}
            used.add(m)
        steps.append((parent, n, mods))
    for missing in range(0, n, 210):
        chosen = {}
        for parent, period, mods in steps:
            other = (
                b
                for b in range(missing % parent, period, parent)
                if b != missing % period
            )
            for m, b in zip(mods, other, strict=True):
                chosen[m] = b % m
        assert all(
            any(x % m == b for m, b in chosen.items())
            for x in range(0, n, 210)
            if x != missing
        )
    print("modulus", n, "tested paths", n // 210, "total required", 3 * (n // 210))


def even_210():
    # The classes at 4,12,18,36 are fixed in the physical coordinates.
    for a in (10, 22, 34):
        covered = {4: 0, 12: 2, 18: 0, 36: a}
        for b in range(0, 210, 2):
            # One full child modulo 630 is covered by the fixed classes.
            cut = {0: 0, 2: 2, 4: a % 9}[b % 6]
            (c,) = [x for x in range(b, 630, 210) if x % 9 == cut]
            assert all(
                any(x % m == t for m, t in covered.items())
                for x in range(c, lcm(630, 36), 630)
            )
            assert any(x % 4 == 0 for x in (b, b + 210))
    print("even residues at 210 for each of three choices at 36", 3 * 105)


if __name__ == "__main__":
    assert gcd(210, 40) == gcd(70, 40) == 10 and lcm(210, 40) == 840
    assert all(lcm(210, m) == 420 for m in (4, 28, 60))
    for length in (1, 2, 9):
        labels = (420, 280, 240, 96, 192, 640, 256, 7680, 15360)[:length]
        siblings([2] * length, [[m] for m in labels])
    siblings([3], [[126, 630]])
    even_210()
    print("PASS")
