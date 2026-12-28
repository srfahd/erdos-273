"""Finite audit of the binary rearrangement for the 0130100 comparison."""

from itertools import product
from fractions import Fraction as Q
from occupancy import discounts, cylinder_discount


def main():
    cases = checks = 0
    for d, z, sixty, extra in product(range(801), (0, 1), (0, 1), (False, True)):
        used = discounts(d, z, sixty, extra)
        ceiling = 1 - Q(200, 1000 - d)
        assert all(0 <= v <= ceiling for v in used)
        for side, half in product(range(4), range(2)):
            # Normalized odd progressions at 10 and 30 correspond to even
            # binary addresses here. Let the third digit of 40 be arbitrary.
            t = {
                x: 1
                + (z == 0)
                + (z == sixty and x % 4 == 2 * half)
                + (x % 8 == 2 * side)
                for x in range(0, 16, 2)
            }
            values = {
                x: max(
                    Q(0), Q(min(800, 200 * y + 40 * (extra and z == 0)) - d, 1000 - d)
                )
                for x, y in t.items()
            }
            H = sorted(values.values(), reverse=True)
            sizes = (4, 2, 1, 1)
            total = 0
            for index, n in enumerate(sizes):
                # For every nondecreasing function of the binary rank,
                # a smaller sum on every upper tail gives a smaller saving.
                assert sum(
                    n1 * val for n1, val in zip(sizes[index:], used[index:])
                ) <= sum(H[total:])
                total += n
                checks += 1
            for i in range(1, 5):
                for b in range(0, 2**i, 2):
                    sample = [v for x, v in values.items() if x % (2**i) == b]
                    assert cylinder_discount(d, z, i, sixty, extra) <= sum(
                        sample
                    ) / len(sample)
                    checks += 1
            cases += 1
    print("placements and caps", cases, "tests", checks)
    print("PASS")


if __name__ == "__main__":
    main()
