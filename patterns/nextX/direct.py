"""Check 270/540 exchanges, binary normalization and physical counts."""
from collections import Counter
from itertools import product
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check


def exchanges():
    # Compute in original coordinates. The two small regions are
    # distinguished by their numbers of free residues modulo 144.
    pairs = {10: (6, 22, 30, 70), 22: (6, 30, 46, 70), 34: (6, 22, 30, 46)}
    period = lcm(144, 540)
    frames = cells = swaps = 0
    for a, choices in pairs.items():
        for b in choices:
            frames += 1
            fixed = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: a, 72: b}
            small = {x for x in range(0, 144, 2)
                     if all((x-r) % m for m, r in fixed.items())}
            count = Counter(x % 6 for x in small)
            assert sorted(count.values()) == [4, 6]
            assert all(x % 4 == 2 for x in small)

            # Transformed addresses modulo 12 of possible private points.
            for x in small:
                z = 3 if count[x % 6] == 4 else 5
                y, = (r for r in range(12) if r % 4 == (x+1) % 4 and r % 6 == z)
                assert y == (3 if z == 3 else 11)
                cells += 1

            def trace(m, r):
                return {x for x in range(r, period, m) if x % 144 in small}

            # A excludes region 3 for 270. Check every possible exchange
            # from region 5 at 270 and region 3 at 540 with nonempty traces.
            left = {x % 270 for x in range(period)
                    if x % 144 in small and count[x % 6] == 6}
            right = {x % 540 for x in range(period)
                     if x % 144 in small and count[x % 6] == 4}
            assert left and right
            for r, s in product(left, right):
                lifted = r + 270 * int(r % 4 != 2)
                assert lifted % 4 == 2 and lifted % 270 == r
                assert trace(540, lifted) == trace(270, r)
                assert trace(270, s % 270) == trace(540, s)
                assert count[(s % 270) % 6] == 4
                swaps += 1
    assert (frames, cells, swaps) == (12, 120, 10800)
    print("frames", frames, "small cells", cells, "exchanges", swaps)


def binary():
    choices = Counter()
    for u28, u40, u88, u112 in product(range(2), range(4), range(4), range(8)):
        if u40 % 2 == u28 or u112 % 2 != u28:
            continue
        # First send 28 to half 0 and 40 to quarter 1. In half 0
        # normalize 88 if present there, then the eighth of 112.
        a = u28
        b = (u40 ^ a) ^ 1
        c = ((u88 if u88 % 2 == u28 else u112) ^ a) % 4
        d = (u112 ^ a ^ c) & 4

        def image(x):
            t = x ^ a
            return t ^ b if t % 2 else t ^ c ^ d

        h = image(u112)
        q = image(u88) % 4
        assert image(u28) % 2 == 0 and image(u40) % 4 == 1
        assert (q == 1) == (u40 == u88)
        for i, j, p in product(range(8), range(8), (2, 4, 8)):
            assert ((i-j) % p == 0) == ((image(i)-image(j)) % p == 0)
        choices[q, h] += 1
    assert choices == {(0, 0): 16, (0, 2): 16, (1, 0): 16, (3, 0): 16}
    print("binary placements", sum(choices.values()), sorted(choices.items()))


def physical():
    check.install()
    total = 0
    for tag, _ in check.weights():
        code = check.code_for(tag)
        q, i, y = map(int, (tag[0], tag[3], tag[5]))
        r198, = (x for x in range(0, 18, 2) if x % 9 == 1 + 3*y)
        # Each residue represents only its projection modulo gcd(m,864).
        individual = {10: 0, 30: 0, 40: 2, 60: 6, 100: 2, 150: 0, 250: 0,
                      28: 0, 42: 4, 112: 2*i, 126: 10,
                      22: 0, 66: 4, 88: 2*q, 198: r198}
        for t, j, z in product(range(16), range(9), range(2)):
            x, = (n for n in range(2*t, 864, 32) if n % 27 == 3*j+z)
            hits = {m: gcd(m, 125*7*11) for m, r in individual.items()
                    if (x-r) % gcd(m, 864) == 0}
            a = sum(1000 // d for d in hits.values() if d % 5 == 0)
            b, c = map(list(hits.values()).count, (7, 11))
            assert 250 in hits and b <= 4 and c <= 4 and (not z or a <= 448)
            # The comparison adds 8 for 250 later, in cell().
            expected = (a-8, b, c, 60 in hits, 0)
            assert check.position(z, t, j, 0, code[14:]) == expected
            total += 1
    assert total == 12096
    print("physical cells", total)


if __name__ == "__main__":
    exchanges()
    binary()
    physical()
    print("PASS")
