"""Verify the common small regions, row selections and simultaneous column bounds."""

from collections import Counter
from itertools import permutations, product

if not __debug__:
    raise RuntimeError("Enable assertions")


def frames():
    result = []
    for a, b in product(range(36), range(72)):
        if a in (6, 30) or any(t % 6 in (3, 5) for t in (a, b)):
            continue
        if b not in (6, 30) and not (a % 12 == 10 and b % 24 == 22 and (a - b) % 9):
            continue
        fixed = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: a, 72: b}
        points = [x for x in range(144) if all(x % m != r for m, r in fixed.items())]
        assert [x for x in points if x % 2] == [
            x for x in range(144) if x % 6 in (3, 5)
        ]

        def profile(j):
            rows = [
                sorted((x + 1) % 16 for x in points if not x % 2 and x % 9 == r)
                for r in range(j, 9, 3)
            ]
            return sorted(row for row in rows if row)

        j, k = next(
            (j, k)
            for j, k in permutations(range(3), 2)
            if len(profile(j)) >= 2
            and max(map(len, profile(j))) >= 3
            and sum(len(row) >= 3 for row in profile(k)) >= 2
        )
        if len(profile(k)) == 3:
            continue
        assert profile(j) == [[7, 11, 15], [11]]
        assert profile(k) == [[7, 11, 15]] * 2
        result.append((a, b))
    assert len(result) == 12 and (10, 6) in result
    print("frames", result)


def row_audit(side, r162):
    # Rows modulo 81. Use any two of three second digits for the original
    # pair in each small region. The first is broad, the second is thin in 3.
    wide = {3: set(range(0, 27, 3)), 5: {i for i in range(27) if i % 3 != 2}}
    thin = {3: set(range(1, 27, 3)), 5: set()}
    z108 = (5, 3)[side]
    counts = Counter()
    for a, b in product(range(9), range(27)):
        for z in (3, 5):

            def left(v):
                return sum(
                    (z != z108 or x % 9 != a) and (z != r162 or x != b) for x in v
                )

            w, t = map(left, [wide[z], thin[z]])
            n = 18 - 3 * (z == z108) - (z == r162)
            assert w + t >= n and w >= n - 9 * (z == 3)
            if z == 3:
                counts[w, t] += 1
    print("row counts", side, r162, sorted(counts.items()))


def columns():
    # An ineffective address can be charged to either arm. Take its actual
    # arm if visible, and charge it to the second arm otherwise.
    A = {x for x in range(256) if x % 16 == 11}
    B = {x for x in range(256) if x % 8 == 7}

    def arm(x):
        return x % 8 == 3

    for side in (0, 1):
        widths = Counter()
        for a, b, c in product(range(1, 32, 2), range(1, 64, 2), range(1, 256, 2)):
            cuts = {3: (32, a), 5: (64, b)} if side == 0 else {3: (64, b), 5: (32, a)}
            pair = []
            for z, (u, v) in cuts.items():
                killed = set(range(v, 256, u)) | {c}
                x = 16 - 256 // u * arm(v) - arm(c)
                y = 32 - 256 // u * (not arm(v)) - (not arm(c))
                assert len(A - killed) >= x and len(B - killed) >= y
                assert x + y == 47 - 256 // u and (x % 2 == 1) == arm(c)
                if z == 5 and side == 0 and c % 64 == b:
                    assert len((A | B) - killed) >= 44
                pair.append(x)
            widths[tuple(pair)] += 1
        assert len(widths) == 8 and sum(widths.values()) == 65536
        print("common address at 256", side, sorted(widths.items()))


if __name__ == "__main__":
    frames()
    for s, r in ((0, 5), (1, 3), (1, 5)):
        row_audit(s, r)
    columns()
    print("PASS")
