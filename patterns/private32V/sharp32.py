"""Sharpness for four isolated first-test grids. No integer cover is asserted."""
from collections import Counter
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Enable assertions")

# Every class uses the same digits on all grids where it is active.
ROWS = {10: 0, 30: 1, 40: 2, 60: 3}
LIFTS = {100: 9, 150: 4}
COLUMN = {28: 2}
CELL = {70: (2, 0)}


def grid(q):
    if q == 1:
        v = {(x+5*i, i) for x in range(4) for i in range(3)}
        v.update(product((4, 9), (0, 1)))
        return v, ROWS, LIFTS, {}
    if q == 3:
        v = {(x+5*i, i) for x in (0, 1, 3) for i in range(2)}
        v.update({(4, 0), (9, 1), (2, 0)})
        return v, {m: ROWS[m] for m in (10, 30, 60)}, LIFTS, {}
    assert q in (0, 2)
    v = set(product((0, 1, 4), (1, 2))) | {(2, 0)}
    return v, {m: ROWS[m] for m in (10, 30)}, {150: LIFTS[150]}, COLUMN


def choices(n, bound):
    for i in range(bound+1):
        yield from combinations(range(n), i)


def verify(q):
    v, rows, lifts, cols = grid(q)
    r, l, t, k = map(len, (rows, lifts, cols, CELL))
    private = Counter()
    for a, b in v:
        labels = {m for m, x in rows.items() if x == a % 5}
        labels.update(m for m, y in lifts.items() if y == a)
        labels.update(m for m, z in cols.items() if z == b)
        labels.update(m for m, u in CELL.items() if u == (a % 5, b))
        assert labels
        if len(labels) == 1 and 28 not in labels:
            private.update(labels)
    n = 0
    low = len(v)
    for s, p, u in product(choices(5, r), choices(25, l-1), choices(7, t)):
        rem = {(a % 5, b) for a, b in v
               if a % 5 not in s and a not in p and b not in u}
        n += 1
        low = min(low, len(rem))
    assert low == k+1
    counts = tuple(private[m] for m in (10, 30, 40, 60, 100, 150, 70))
    print(q, r, l, t, k, len(v), n, low, *counts, sum(counts))
    return n, sum(counts)


if __name__ == "__main__":
    print("q r l t k pairs tests minimum 10 30 40 60 100 150 70 private")
    answers = [verify(q) for q in (1, 3, 0, 2)]
    assert answers == [(806, 15), (676, 9), (128, 4), (128, 4)]
    print("tests", sum(x for x, _ in answers), "private", sum(y for _, y in answers))
    print("PASS")
