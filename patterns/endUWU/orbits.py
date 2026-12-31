"""Check the joint UWU exclusion from all unnormalized projected addresses."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from quarterUWU import check as first
from armsUWU import check as second
from endUWU import check as third


def verify():
    cases = tuple(set(module.tags) for module in (first, second, third))
    counts = [Counter() for _ in cases]
    # Fix 40 on quarter 1 and 270 on ninth 0 of region 0. In region 1
    # r is the third of 126, h the ninth of 378 and y the third of 198.
    # Record 420 modulo 12 and 396 modulo 36, on the transformed grid.
    for q, i, r, h, y, s, a in product(range(4), range(4), range(3), range(9),
                                      range(3), (0, 2, 3), (0, 4, 6, 10)):
        # Normalize the children of the ternary root at 126. A permutation
        # of the three ninths within its own third places 378 first there.
        h = (h-r) % 3
        y = (y-r) % 3
        reverse = h == 2 or (h == 0 and y == 2)
        if reverse:
            h, y = (-h) % 3, (-y) % 3
        # The same exchange must be made on both 88 and 280.
        if s == 2 or (q == 2 and s == 3):
            q = 2-q if q % 2 == 0 else q
            i = 2-i if i % 2 == 0 else i
            s = 0 if s == 2 else s
        prefix = "".join(map(str, (q, h, y, a % 3, a//2 % 2)))
        one = prefix + str(s)
        two = cases[1] & {prefix + str(i) + str(s), prefix + "9" + str(s)}
        if one in cases[0]:
            assert q != 3 and not two
            counts[0][one] += 36
        elif two:
            assert q == 3 and len(two) == 1
            counts[1][next(iter(two))] += 36
        else:
            assert q == 3 and h == 1 and y in (1, 2) and a == 4 and i % 2 == 0
            for b in range(36):
                if b % 6 == 4:
                    p = (b//3-r) % 3
                    if reverse:
                        p = (-p) % 3
                    arm = str(b//2 % 2) + str(p)
                else:
                    arm = "X9"
                tag = str(y) + str(i) + arm + str(s)
                assert tag in cases[2]
                counts[2][tag] += 1
    total = 0
    for module, group, tally in zip((first, second, third), cases, counts):
        assert len(module.tags) == len(group) and group == set(tally)
        total += sum(tally.values())
        print(module.__package__, len(group), sum(tally.values()))
    assert total == 4*4*3*9*3*3*4*36 == 559872
    print("PASS", total)


if __name__ == "__main__":
    verify()
