"""Standalone geometry checks for cut60 and domain110. Only the standard library."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def narrow():
    head = {4: 1, 6: 1, 12: 3, 16: 2, 18: 5}
    free = [t for t in range(144) if all(t % m != a for m, a in head.items())]
    pairs = 0
    counts = Counter()
    for a, b in product(range(0, 36, 4), range(1, 72, 2)):
        if not any(t % 72 == b for t in free):
            continue
        pairs += 1
        U = [t for t in free if t % 36 != a and t % 72 != b and t % 2 == 0]
        for z in range(3):
            special = z == a % 3
            width = []
            for row in range(z, 9, 3):
                columns = {t % 16 for t in U if t % 9 == row}
                assert {x for x in columns if x % 4 == 2} == {6, 10, 14}
                width.append(len(columns))
            width.sort(reverse=True)
            assert width == ([7, 7, 3] if special else [7, 7, 7])
            # Compressed rank two at 2 has columns 2 and 3.
            # Exact rank one at 3 has rows 1 and 2. Higher ranks subdivide row 0.
            for rows in [(1, 2), (0,)]:
                hits = [x < 3 for y in rows for x in (2, 3) if x < width[y]]
                q = Q(sum(hits), len(hits))
                assert q == (Q(2, 3) if special and len(rows) == 2 else Q(1, 2))
                counts[special, q] += 1
    assert pairs == 36
    print("cut60 pairs", pairs)
    for (special, q), n in sorted(counts.items()):
        print(
            "special" if special else "ordinary", "active fraction", q, "occurrences", n
        )


def rank(x, p, k):
    return sum(x < p**j for j in range(k))


def profile(widths):
    # Enumerate elementary rectangles of the compressed 256 by 243 grid.
    # Each full terminal rank includes all finer ranks without a partial row or column.
    total = Counter()
    used = Counter()
    for x, y in product(range(128), range(243)):
        a, b = rank(x, 2, 8), rank(y, 3, 5)
        total[a, b] += 1
        if y < len(widths) and x < widths[y]:
            used[a, b] += 1
    upper = Counter()
    for (a, b), n in total.items():
        cell = min(4, a), min(2, b)
        upper[cell] = max(upper[cell], Q(used[a, b], n))
    assert sum(used.values()) == sum(widths)
    # Check every refined rank against the chosen upper fraction.
    assert all(
        used[a, b] <= n * upper[min(4, a), min(2, b)] for (a, b), n in total.items()
    )
    return [upper[a, b] for a, b in product(range(1, 5), range(3))]


def domain():
    # Physical columns and rows in even region 0.
    H0 = set(range(0, 256, 4))
    H1 = {x for x in range(2, 256, 4) if x % 16 != 2}
    rows = set(range(0, 243, 3))
    # 192 fixes six binary digits in half 0. Deleting its column class
    # commutes with the additional removal for 72.
    for a in range(0, 64, 4):
        wide = {x for x in H0 if x % 64 != a}
        thin = {x for x in wide if x % 8 != 0}
        assert len(wide) == 60 and len(thin) >= 28
    # The binary restrictions of 96,256,768 in half 1.
    for a, b, c in product(range(2, 32, 4), range(2, 256, 4), range(2, 256, 4)):
        assert len(H1 - {b}) >= 47
        assert len({x for x in H1 - {b, c} if x % 32 != a}) >= 38
    # The ternary restrictions of 162 and 486.
    for a, b in product(range(0, 81, 3), range(0, 243, 3)):
        live = {y for y in rows - {b} if y % 81 != a}
        away = {y for y in live if y % 9 != 0}
        assert len(live) >= 77 and len(away) >= 50
        chosen = set(sorted(away)[:50])
        assert len(live - chosen) >= 27
    head = {4: 1, 6: 1, 12: 3, 16: 2, 18: 5, 36: 11, 72: 0, 108: 35}
    odd = [x for x in range(1, 62208, 2) if all(x % m != r for m, r in head.items())]
    assert len(odd) == 64 * 18 and all(x % 9 == 8 for x in odd)
    assert len({x % 256 for x in odd}) == 64 and len({x % 243 for x in odd}) == 18
    print("domain110 upper fractions by binary rank, then ternary rank")
    for z, first, second in [
        (0, [60] * 50 + [28] * 27, [38] * 77),
        (1, [64] * 81, [47] * 81),
    ]:
        whole = [a + b for a, b in zip(first, second)]
        for label, widths in zip(("whole", "half0", "half1"), (whole, first, second)):
            f = profile(widths)
            if label != "whole":
                assert not any(f[:3])
            print(z, label, sum(widths), *f)
    print(5, "whole", len(odd), *profile([64] * 18))


if __name__ == "__main__":
    narrow()
    domain()
    print("PASS")
