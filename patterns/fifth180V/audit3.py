"""Enumerate all column choices and reconstruct every weight of region 3."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

if __package__:
    from . import weighted3 as test
else:
    import weighted3 as test

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
sys.path.insert(0, str(here.parent / "trim162"))
from columns1100.audit import masks, digits
from trim162.confirm import histogram, A, J


def audit_masks():
    rows = masks()[3]
    narrow, wide = sorted(rows, key=int.bit_count)
    assert narrow & wide == narrow and rows[narrow] == rows[wide] == 27
    assert {q % 8 for q in range(256) if ((wide ^ narrow) >> q) & 1} == {7}
    assert {q % 16 for q in range(256) if (narrow >> q) & 1} == {11}
    seen = Counter()
    for a, b, c in product(digits(32), digits(64), digits(256)):
        r = a | b | c
        d = (narrow & ~r).bit_count()
        f = ((wide ^ narrow) & ~r).bit_count()
        assert 3 <= d <= 16 and 32 >= f >= 35 - d >= d
        if d == 3:
            assert a & b == a & c == b & c == 0 and r & narrow == r
        seen[d] += 1
    assert sum(seen.values()) == 72369
    return seen


def audit_ranks():
    # Integrate the surviving large rectangle. In the small rectangle
    # only the common list remains, so put its whole mass at rank 2.
    large = histogram(((32,) * 27, 5), A, J)
    common = histogram(((3,) * 54, 5), A, J)
    events = Counter({k: n for k, (n, _) in large.items()})
    for (a, b), (n, _) in common.items():
        events[2, b] += Q(n, 2)
    assert sum(events.values()) == sum(test.SHAPE[0]) * 2 ** (A - 8) * 3 ** (J - 5)
    assert events == {k: n for k, (n, _) in test.histogram(A, J).items()}
    assert test.SHAPE[1] == 5
    for a, b in product(range(1, A + 1), range(J + 1)):
        width = 2 ** (A - a)
        if a < A:
            width //= 2
        height = 3 ** (J - b)
        if b < J:
            height = height // 3 * 2
        assert Q(events[a, b], width * height) == test.PROFILE[min(a, 4), min(b, 2)]
        cost = sum(v for (i, j), v in events.items() if i >= a and j >= b)
        m = 2**a * 3**b
        assert Q(cost, 2**A * 3**J) == test.pure(m)
    return A * (J + 1)


def run():
    seen = audit_masks()
    print("column masks", sum(seen.values()), sorted(seen.items()))
    print("rank pairs and pure prices", audit_ranks())
    print("PASS")


if __name__ == "__main__":
    run()
