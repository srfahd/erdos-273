"""Exterior budget for a 137-member family. Requires the prefix through 131."""

from fractions import Fraction

from cut.next.family import verify

if __name__ == "__main__":
    verify(131, (2, 133, 258, 5 * 10**11, 148), Fraction(161060055, 10**12))
