"""Enumerate the projections left by the stated relocation tests alone."""

from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")

# Obtain the masks from actual congruences on a representative of 30.
points = list(range(3, 420, 30))
assert len({(x % 4, x % 7) for x in points}) == len(points) == 14


def masks(m):
    return {
        sum(1 << i for i, x in enumerate(points) if x % m == r)
        for r in {x % m for x in points}
    }


rows, columns, cells = map(masks, (60, 210, 420))
assert list(map(len, (rows, columns, cells))) == [2, 7, 14]
universe = set(range(1 << 14))


def coverable(*choices):
    result = set()
    for selected in product(*choices):
        union = 0
        for mask in selected:
            union |= mask
        x = union
        while x:
            result.add(x)
            x = (x - 1) & union
    return result | {0}


def stats(x):
    sizes = [(x & row).bit_count() for row in rows]
    return x.bit_count(), min(sizes), sum(bool(x & col) for col in columns)


print("A B sets min_cells min_per_row min_columns")
for a, b in product((0, 1), repeat=2):
    possible = universe - coverable(rows) - coverable(columns)
    possible -= coverable(rows if a else {0}, columns, cells if b else {0})
    counts = [stats(x) for x in possible]
    assert all(r >= 1 + a + a * b and c >= 2 for n, r, c in counts)
    assert not b or all(c > 2 or n == 4 for n, r, c in counts)
    assert min(n for n, r, c in counts) == (2 + 2 * a + b * (1 + a))
    print(a, b, len(possible), *map(min, zip(*counts)))
