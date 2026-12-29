"""Independent check of the credits, row types and ternary support in region 0."""

from collections import Counter
from functools import cache
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")

A, B, H, G, F = range(5)


def mask(m, r):
    return sum(1 << n for n in range(r, 125, m))


digits = tuple(mask(5, d) for d in range(5))


@cache
def cell(q, ninth270, third180, ninth540, band810, d, leaf750):
    # One bit per residue modulo 125. The two leaves may share a child.
    active = [digits[A], digits[B], mask(25, 9), mask(125, 14), mask(125, leaf750)]
    if q % 2:
        active.append(mask(25, 4))
    if q % 2 == 0 or q % 4 == 1 or q == 3:
        active.append(digits[H])
    if ninth270:
        active.append(digits[G])
    if q % 2 and third180:
        active.append(digits[G])
    if q % 2 and ninth540:
        active.append(digits[G])
    if band810:
        active.append(digits[d])
    union = 0
    for bitset in active:
        union |= bitset
    total = sum(v.bit_count() for v in active) * 8
    overlap = total - union.bit_count() * 8
    available = min(overlap, max(0, total - 800))
    return total, available, union & digits[G] == digits[G]


@cache
def rows(w, r, d, leaf):
    return tuple(
        tuple(
            cell(q, j % 9 == 0, j % 3 == 1, j % 9 == w, j == r, d, leaf)
            for q in range(8)
        )
        for j in range(27)
    )


def classify(w, r, d):
    if r % 9 == 0:
        return "Y", 0
    if r % 3 == 1:
        return ("I" if d == G else "J"), 1
    if r % 9 == w:
        return ("I" if d == G else "J"), 2
    return ("G" if d == G else "F"), 3


def run():
    branches = Counter()
    for w, r, d, leaf in product((2, 3, 5, 6, 8), range(27), range(5), (19, 39)):
        tag, band = classify(w, r, d)
        branches[tag] += 1
        data = rows(w, r, d, leaf)
        # Equality here is simultaneous for the full set of eight octants.
        assert sorted(data) == sorted(rows(2, band, d, leaf))
        for q in range(8):
            for j, row in enumerate(data):
                total, available, _ = row[q]
                credit = max(0, total - 1000)
                if j == r:
                    if tag in ("F", "J") and q % 2 == 0:
                        credit += 56
                    if tag == "F" and q in (1, 3, 5):
                        credit += 96
                assert credit <= available
        # The omitted rows are common to every column of each binary test.
        for modulus in (1, 2, 4):
            for arm in range(modulus):
                qs = range(arm, 8, modulus)
                odds = all(q % 2 for q in qs)
                removed = sum(all(row[q][2] for q in qs) for row in data)
                used = (15 if odds else 3) + int(
                    tag == "G" or (tag == "I" and not odds)
                )
                assert used <= removed <= 18
    print("assignments", sum(branches.values()))
    for tag in "YIJFG":
        print(tag, branches[tag])
    print("PASS")


if __name__ == "__main__":
    run()
