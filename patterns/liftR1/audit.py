"""Finite local controls for the grid modulo 25 and 7."""

from itertools import product
from math import gcd, isqrt, lcm

if not __debug__:
    raise RuntimeError("Enable assertions")


def grid():
    # One row, seven columns. Bits denote unprojected points surviving
    # either outside or inside the lifts in question. Project by union.
    lift_cases = single_cases = 0
    masks = range(128)
    for old, added in product(masks, repeat=2):
        new = added & ~old
        n = new.bit_count()
        if not n:
            continue
        for positions in masks:
            if positions & old:
                continue  # only positions outside the reserved cells matter
            w = positions.bit_count()
            private = (new & ~positions).bit_count()
            # n >= e+1 for the omitted lift. Use the largest admissible e.
            e = n - 1
            if w <= e:
                assert private >= 1 + e - w
                if private == 1:
                    assert w == e
                lift_cases += 1
    # On a released singleton row, "added" denotes all projected cells
    # after substitution of arbitrary lifts, with old columns already cut.
    for added, positions in product(masks, repeat=2):
        n = added.bit_count()
        w = positions.bit_count()
        private = (added & ~positions).bit_count()
        for d in range(8):
            for e in range(w, 7):
                if n >= 1 + e + d:
                    assert private >= 1 + e + d - w
                    single_cases += 1
    print("lift and singleton column counts", lift_cases, single_cases)


def concentration():
    # With four singleton rows the first test requires k+1 <= 7.
    count = 0
    for k in range(1, 7):
        for wasted in product(range(k + 1), repeat=4):
            if sum(wasted) <= k:
                assert max(k + 1 - w for w in wasted) >= 1 + (3*k + 3)//4
                count += 1
    print("four singleton rows", count)
    # Private points in one cell of R1, represented by a subset of its
    # five lifts. Test arbitrary replacement by i available positions.
    count = 0
    for mask, i in product(range(1, 32), range(6)):
        can_replace = any(
            x.bit_count() <= i and not mask & ~x for x in range(32)
        )
        assert (not can_replace) == (mask.bit_count() >= i + 1)
        count += 1
    print("cell lift replacements", count)


def orientations():
    for h in range(2):
        possible = both = same = separate = 0
        # The digits of 10 and 30 can be named 0 and 1, in that order.
        for f, g, a, b, same_lift in product(range(5), range(5), range(5),
                                             range(5), (False, True)):
            if same_lift and a != b:
                continue
            usable = set()
            for q in range(4):
                rows = [0, 1] + [f]*(q == 1) + [g]*(q%2 == h)
                if len(set(rows)) != len(rows) or a in rows:
                    continue
                if q%2 and (b in rows or same_lift):
                    continue
                usable.add(q)
                if h == 1 and q == 1:
                    assert len(rows) == 4 and a == b and not same_lift
                if h == 0 and a == g:
                    assert q%2 and b != 1 and not same_lift
                    if f in (a, b):
                        assert q == 3
            if a != g or not usable:
                continue
            possible += 1
            if len(usable) < 2:
                continue
            both += 1
            assert usable == ({0, 2} if h else {1, 3})
            if h == 0:
                assert len({0, 1, f}) == 3 and not {a, b} & {0, 1, f}
                if a == b:
                    same += 1
                else:
                    assert len({0, 1, f, g, b}) == 5
                    separate += 1
        assert possible and both
        print(f"1{h}1", "agreement with 60", possible, "two quarters", both)
        if h == 0:
            assert same and separate
            print("100 and 150 same / distinct row", same, separate)


def supports():
    for m in (150, 210, 280, 420, 600):
        assert all((m + 1) % d for d in range(2, isqrt(m + 1) + 1))
    for m, n, d in ((150, 600, 8), (210, 420, 4), (210, 280, 8)):
        period = lcm(m, n, d)
        assert gcd(m, d) == 2 and period == lcm(m, d)
        odd = even = 0
        for x in range(1, m, 2):
            for q in range(1, d, 2):
                points = [b for b in range(x, period, m) if b%d == q]
                images = {b % n for b in points}
                assert len(images) == 1
                assert len(points) == 1
                odd += 1
        for x in range(0, n, 2):
            residues = list(range(x, period, n))
            if n == 280:
                # The frame covers all even integers 2 mod 6 by 4 and 12.
                for b in residues:
                    if b%6 == 2:
                        assert b%4 == 0 or b%12 == 2
                for z in (0, 4):
                    assert len({b%m for b in residues if b%6 == z}) == 1
                    even += 1
            else:
                assert len({b%m for b in residues}) == 1
                even += 1
        print("exchange", m, n, "odd / even", odd, even)


if __name__ == "__main__":
    grid()
    concentration()
    orientations()
    supports()
    print("PASS")
