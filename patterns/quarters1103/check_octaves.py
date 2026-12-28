"""Independent computation on residues modulo 432 and set partitions of seven labels."""

from itertools import product
from octaves import thirds, eighths, waste


def partitions(i=0, groups=()):
    if i == 7:
        yield groups
        return
    if len(groups) < 5:
        yield from partitions(i + 1, groups + (1 << i,))
    for j in range(len(groups)):
        yield from partitions(i + 1, groups[:j] + (groups[j] | (1 << i),) + groups[j+1:])


colours = list(partitions())
assert len(colours) == 855
domain = {x for x in range(432) if x % 6 in (0, 4)}


def support(period, residue):
    return {x for x in domain if x % period == residue}


def positions(period):
    yield 0, set()
    for r in range(period):
        if r % 6 not in (0, 4):
            continue
        z, q, j = int(r % 6 != 0), (r // 2) % 8, (r // 3) % 3
        i = 6 * z + 3 * (q % 2) + j if period == 36 else 8 * z + q
        yield 1 + i, support(period, r)


def compute(z, a, b):
    broad = [
        domain, support(6, 0), support(12, 10 if z else 6),
        support(8, 2), support(54, 0), a, b,
    ]
    half, region = support(4, 2), support(6, 0)
    gross = sum(map(len, broad)) * 25
    local = sum(
        max(0, 25 * sum(x in m for m in broad) + 5 * (x in half) + 5 * (x in region) + 1 - 125)
        for x in domain
    )
    table = []
    for mask in range(128):
        joint = set().union(*(s for i, s in enumerate(broad) if mask & (1 << i)))
        table.append((25 * len(joint), 5 * len(joint & half), 5 * len(joint & region), len(joint)))
    best = gross
    for blocks in colours:
        used, x, y, w = zip(*(table[i] for i in blocks))
        loss = gross - sum(used)
        if len(blocks) == 5:
            loss += min(x) + min(y) + min(w)
        best = min(loss, best)
    return local, best


for region in (0, 1):
    count = 0
    for (i, a), (j, b) in product(positions(36), positions(48)):
        assert compute(region, a, b) == waste(region, thirds[i], eighths[j])
        count += 1
    assert count == 221
    print("region of 60", region, "placements", count, "partitions", len(colours))


# Verify the saving after truncation, using only the mandatory baseline in R0.
# Use distinct second digits for the three fine labels to minimize overlaps.
def verify_saving():
    counts = [0, 0]
    minima = [[10**6] * 3 for _ in range(2)]
    for c, e, f, g, h in product(range(5), repeat=5):
        distinct = int(len({0, 1, 2, c, e}) == 5)
        counts[distinct] += 1
        totals = [0, 0, 0]
        excess = 0
        for q, j in product(range(8), range(9)):
            broad = [0, 1] + [2] * (q % 2) + [c] * (q % 4 == 1) + [e] * (j == 0)
            fine = [(f, 5)] * (q % 2) + [(g, 5), (h, 1)]
            size = 25 * len(broad) + sum(w for _, w in fine)
            overlap = 25 * (len(broad) - len(set(broad)))
            overlap += sum(w for p, w in fine if p in broad)
            usable = min(overlap, max(0, size - 100))
            excess += max(0, size - 125)
            totals[0] += usable
            totals[1] += usable * (q % 2)
            totals[2] += usable * (q % 4 == 1)
        assert excess == 22
        minima[distinct] = list(map(min, minima[distinct], totals))
    assert minima == [[50, 50, 50], [44, 44, 22]]
    for i, count in enumerate(counts):
        print("distinct", i, "cases", count, "whole half quarter", *minima[i])


verify_saving()
print("PASS")
