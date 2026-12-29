"""Check the local overlap reserves in region 0, in thousandths of the 5-axis."""

from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def physical(sizes):
    d = sum(sizes)
    f = Q(200 - d, 8 * d)
    left = d - (200 - d) // 8
    assert (d, left) in ((48, 29), (88, 74))
    count = 0
    # Put 40 on digit zero. The first four digits belong to 10, 30, 60 and 270.
    for t, u, v, w in product(range(5), repeat=4):
        coarse = (t, u, 0, v, w)
        for fine in product(range(5), repeat=len(sizes)):
            def overlap(digits):
                return (
                    200 * (len(digits) - len(set(digits)))
                    + sum(c for x, c in zip(fine, sizes) if x in digits)
                )

            if len(set(coarse)) < 5:
                marked, rest, other = 200, 0, 0
            else:
                a = sum(c for x, c in zip(fine, sizes) if x == 0)
                marked, rest, other = d, f * a, d - a
            assert marked <= min(200 + d, overlap(coarse))
            assert rest <= min(d - left, overlap((t, u, 0, v)))
            assert other <= min(d, overlap((t, u, v, w)))
            # The demand bound is linear between these extreme rays.
            for A, B in ((1, 0), (0, 1), (d, 200 - d)):
                assert (marked + 8 * rest) * A + other * B >= (
                    d * A + min((200 - d) * A, d * B)
                )
            count += 1
    return count


def ranks():
    count = 0
    for losses, marked in product(range(5), range(10)):
        n = 81 - losses
        if marked < 9 - losses:
            continue
        for depth in (1, 2, 3):
            quarters = 2 ** (3 - depth)
            for a in range(depth, 4):
                stop = 2 ** (3 - a)
                start = stop // 2
                row = [0] * (quarters - 1) + [1]
                coefficient = Q(sum(row[start:stop]), stop - start)
                expected = Q(1, 2 if depth == 1 else 1) if a == depth else Q()
                assert coefficient == expected
                surviving = [0] * marked + [coefficient] * (n - marked)
                assert surviving[27:] == [expected] * (54 - losses)
                count += 1
    return count


if __name__ == "__main__":
    print("first digits", physical((40, 8)) + physical((40, 8, 40)))
    print("strips", ranks())
    print("PASS")
