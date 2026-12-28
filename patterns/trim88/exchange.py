"""Exhaust the two-region gaps allowed by replacements of 22, 66 and 88."""

from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")

# Four lifts modulo 88 for each residue A, B or C modulo 22.
# The same twelve bits occur in both large regions.
mask = (1 << 12) - 1


def layer(region, column):
    return 15 << (12 * region + 4 * column)


def both(column):
    return layer(0, column) | layer(1, column)


def lift(column, residue):
    return ((1 << 12) + 1) << (4 * column + residue)


def subsets(U):
    H = U
    while True:
        yield H
        if not H:
            break
        H = (H - 1) & U


def size(x):
    return ((x | (x >> 12)) & mask).bit_count()


def audit(c):
    A, B, D = both(0), layer(1, 1), lift(c, 0)
    U = A | B | D
    # Value 3 represents absence. Classes in an unused column can be
    # discarded when refilling gaps in U. Only forbidden replacements
    # are used to reject a pattern.
    forbidden = set()
    for x, y, z, t, h in product(range(4), range(4), range(2), range(4), range(4)):
        if x < 3 and y < 3 and t < 3 and z == 1 and x != y and x != t:
            continue
        a = both(x) if x < 3 else 0
        b = layer(z, y) if y < 3 else 0
        d = lift(t, h) if t < 3 else 0
        forbidden.add((a | b | d) & U)
    seen = 0
    mins = set()
    for H in subsets(U):
        if any(H & ~F == 0 for F in forbidden):
            continue
        seen += 1
        a, b, d = H & A, H & B & ~D, H & D & ~B
        assert a >> 12 and b and d
        p = a | b | d
        assert size(p >> 12) >= 3
        if c == 1:
            assert a & mask and size(a >> 12) >= 2
            assert size(H & B) >= 2 and size(p) >= 4
        elif not (d >> 12):
            assert size(a) >= 2 and size(b) >= 2 and size(p) >= 5
        mins.add((size(H >> 12), size(p >> 12), size(p)))
    print(
        "C",
        "B" if c == 1 else "distinct",
        "patterns",
        seen,
        "minima",
        *(min(x) for x in zip(*mins))
    )


if __name__ == "__main__":
    for c in (1, 2):
        audit(c)
    print("PASS")
