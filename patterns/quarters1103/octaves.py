"""Exact overlap of the selected powers of five on two full 8-by-9 grids."""

from collections import Counter
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")

cells = list(product(range(2), range(8), range(9)))


def mask(predicate):
    return sum(1 << i for i, t in enumerate(cells) if predicate(*t))


all_cells = (1 << len(cells)) - 1
tenth = all_cells
thirty = mask(lambda z, q, j: z == 0)
forty = mask(lambda z, q, j: q % 4 == 1)
hundred = mask(lambda z, q, j: q % 2 == 1)
two_seventy = mask(lambda z, q, j: z == 0 and j == 0)
fine = ((hundred, 5), (thirty, 5), (all_cells, 1))
thirds = [0] + [
    mask(lambda z, q, j: (z, q % 2, j % 3) == (r, h, t))
    for r, h, t in product(range(2), range(2), range(3))
]
eighths = [0] + [
    mask(lambda z, q, j: (z, q) == (r, u))
    for r, u in product(range(2), range(8))
]
assert Counter(m.bit_count() for m in thirds) == {0: 1, 12: 12}
assert Counter(m.bit_count() for m in eighths) == {0: 1, 9: 16}


def waste(region, m180, m240):
    sixty = mask(lambda z, q, j: z == region and q % 2 == 1)
    broad = (tenth, thirty, sixty, forty, two_seventy, m180, m240)
    total = sum(m.bit_count() for m in broad)
    # First three residues are distinct in region 0. In region 1 the
    # class of 60 can also agree with 30. Normalize the remaining colours.
    best = 125 * len(cells)
    for a60 in ((1, 2) if region else (2,)):
        for a40, a270, a180, a240 in product(
            range(1, max(1, a60) + 2), range(5),
            range(5 if m180 else 1), range(5 if m240 else 1),
        ):
            occupied = [0] * 5
            for addr, support in zip((0, 1, a60, a40, a270, a180, a240), broad):
                occupied[addr] |= support
            cost = 25 * (total - sum(x.bit_count() for x in occupied))
            if cost < best:
                # The three finer labels can choose different second digits.
                cost += sum(
                    weight * min((x & support).bit_count() for x in occupied)
                    for support, weight in fine
                )
                best = min(cost, best)
    local = 0
    for i in range(len(cells)):
        size = 25 * sum((m >> i) & 1 for m in broad)
        size += sum(w * ((m >> i) & 1) for m, w in fine)
        local += max(0, size - 125)
    assert best >= local
    return local, best


if __name__ == "__main__":
    print("cells", len(cells), "units per cell", 125)
    for r in (1, 0):
        scores = Counter(waste(r, a, b) for a in thirds for b in eighths)
        assert sum(scores.values()) == 221
        print("word", "0101103" if r else "0100103", "baseline", *waste(r, 0, 0))
        print("improved", sum(n for (x, y), n in scores.items() if y > x))
        print("local joint placements")
        for (x, y), n in sorted(scores.items()):
            print(x, y, n)
    print("PASS")
