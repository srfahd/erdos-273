"""Cross-check both FWF exclusions on a common grid of original addresses."""
from collections import Counter
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

patterns = Path(__file__).resolve().parent.parent


def certified_tags(name, size):
    # Read the two transcripts without importing the pricing extensions.
    # The individual check.py scripts certify the entries themselves.
    tags = {}
    for mode in ("fast", "signed"):
        lines = (patterns/name/(mode+".txt")).read_text().splitlines()
        assert lines[0].split() == ["case", "tests", "base", "credit", "margin"]
        rows = {}
        for line in lines[1:]:
            tag, n, base, credit, margin = line.split()
            assert tag not in rows and int(n) > 0
            assert int(base) + int(credit) == int(margin) > 0
            rows[tag] = int(n)
        assert len(rows) == size
        if tags:
            assert tags == rows
        tags = rows
    return set(tags)


def placements():
    # Keep 40 on quarter 1 and 270 on ninth 0 in region 0. Start before
    # normalizing 88, 126, 378, 198, the omitted quarter, 280 and 336.
    # The addresses of 420, 280 and 336 are modulo 12, 8 and 48.
    for q, r, h, y, s, a, b, c in product(range(4), range(3), range(9), range(3),
                                         (0, 2, 3), (0, 4, 6, 10),
                                         range(0, 8, 2), range(4, 48, 6)):
        # Normalize the third r of 126, the ninth h of 378 and the third
        # y of 198 in region 1. The ninth is moved to the first child of
        # its third. This last move has no effect on the other positions.
        h = (h-r) % 3
        y = (y-r) % 3
        if h == 2 or (h == 0 and y == 2):
            h, y = (-h) % 3, (-y) % 3
        # Carry both finer positions through the same interchange as q,s.
        u, i = b//2, (c//2) % 8
        if s == 2 or (s == 3 and q == 2):
            q, s, u, i = (t ^ 2 if t % 2 == 0 else t for t in (q, s, u, i))
        v = a % 3
        assert s in (0, 3) and h in (0, 1) and v in (0, 1)
        assert a == 4*v + 6*((a//2) % 2)
        yield "".join(map(str, (q, h, v, y))), str(s), str(u), str(i), a


def verify():
    halves = certified_tags("halfFWF", 119)
    quarters = certified_tags("quarterFWF", 50)
    left, right, remaining = Counter(), Counter(), Counter()
    for prefix, s, u, i, a in placements():
        if a in (6, 10):
            # A 9 means the corresponding position is unrestricted.
            hits = {prefix+b+c+s for b, c in product((u, "9"), (i, "9"))} & halves
            assert len(hits) == 1
            left[next(iter(hits))] += 1
        else:
            assert a in (0, 4)
            tag = prefix + s
            if tag in quarters:
                assert tag[0] != "3"
                right[tag] += 1
            else:
                assert tag[0] == "3"
                remaining[tag] += 1
    assert set(left) == halves and set(right) == quarters
    assert set(remaining) == {"3"+h+v+y+s for h, y in ("00", "01", "10", "11", "12")
                              for v in "01" for s in "03"}
    totals = tuple(sum(group.values()) for group in (left, right, remaining))
    assert totals == (62208, 46656, 15552)
    assert sum(totals) == 4*3*9*3*3*4*4*8 == 124416
    for name, group in zip(("halfFWF", "quarterFWF", "remaining"), (left, right, remaining)):
        print(name, "tags", len(group), "placements", sum(group.values()))
    print("qhvys multiplicity")
    for tag in sorted(remaining):
        print(tag, remaining[tag])
    print("PASS", sum(totals))


if __name__ == "__main__":
    verify()
