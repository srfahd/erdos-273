"""Independent counts without permutations of children or interchanging the leaves."""

from collections import Counter
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from leaves600Y.verify import profiles

F = {14, 19, 24}
C = set(range(3, 25, 5))


def check():
    # Project every ordered pair of distinct leaves onto its ordered pair of children.
    pairs = Counter(
        (a % 25, b % 25)
        for a, b in product(range(125), repeat=2)
        if a != b and (a % 25 in F or b % 25 in F)
    )
    assert len(pairs) == 141 and sum(pairs.values()) == 3510
    count = 0
    for h, k in product((-1, 1, 3), repeat=2):
        on_C, on_D = Counter(), Counter()
        for x, y in product(range(25), repeat=2):

            def base(q, free):
                # Before counting the two leaves, compute the holes in
                # each of the two octants and the number of repeated points.
                slots = []
                for i in range(2):
                    extra = ([x] if h == q and i == 0 else []) + ([y] if k == q else [])
                    holes = free.difference(extra)
                    # In these cells there are four whole digits and two fixed children.
                    overlap = 110 + 5 * len(extra) - (125 - 5 * len(holes))
                    slots.append((holes, overlap))
                return slots

            left = base(1, F)
            rightC = base(3, F)
            rightD = base(3, C)
            for (a, b), n in pairs.items():

                def repeated(slots):
                    return sum(
                        v + int(a not in holes) + int(b not in holes)
                        for holes, v in slots
                    )

                u = repeated(left)
                # Repeating C adds 25 in each octant. Adding D fills every
                # hole of the two octants, including holes left after the leaves.
                on_C[9 * u + 50, repeated(rightC)] += n
                on_D[8 * u + 24 + 5 * (h == 1) + 10 * (k == 1), repeated(rightD)] += n
        assert on_C == profiles(3, h, k)
        assert on_D == profiles(4, h, k)
        count += sum(on_C.values()) + sum(on_D.values())
    print("leaf projections", len(pairs), "tables", 18, "nominal choices", count)
    print("PASS")


if __name__ == "__main__":
    check()
