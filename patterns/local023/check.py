"""Finite models for the two local grid tests, without a global cover."""
from itertools import combinations, product
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions")

grid = set(product(range(25), range(7)))


def model(h, z, q, first_third, extra):
    rows = {10: 0}
    columns = {}
    lifts = {}
    cells = {70: (4, 2)}
    if q % 2 == 0:
        columns[28] = 0
    else:
        lifts[100] = 3
    if q == 1:
        rows[40] = 3
    if extra and q == 2:
        cells[280] = (4, 6)
    if z == 0:
        rows[30] = 1
        lifts[150] = 9
        if extra and q == 0:
            lifts[600] = 8
        if q % 2 == h:
            rows[60] = 2
    else:
        columns[42] = 1
        cells[210] = (4, 3)
        if extra and q % 2 == 1:
            cells[420] = (4, 5)
        if first_third:
            columns[126] = 4

    covered = {}
    for m, r in rows.items():
        covered[m] = {(x, y) for x, y in grid if x % 5 == r}
    for m, t in columns.items():
        covered[m] = {(x, y) for x, y in grid if y == t}
    for m, p in lifts.items():
        covered[m] = {(x, y) for x, y in grid if x == p}
    for m, cell in cells.items():
        covered[m] = {(x, y) for x, y in grid if (x % 5, y) == cell}
    V = set.union(*covered.values())

    # Test privacy against all the active positions in this model.
    for m in covered:
        private = covered[m].difference(*(a for n, a in covered.items() if n != m))
        assert bool(private) == (m != 100 or q != 1)
    if q == 1:
        assert covered[100] < covered[40]

    # The minimum occurs at the largest permitted cardinalities.
    r, t, l, k = map(len, (rows, columns, lifts, cells))
    p = l - int(z == 0)
    choices = (combinations(range(b), n) for b, n in ((5, r), (7, t), (25, p)))
    best = 36
    trials = 0
    for S, T, P in product(*choices):
        residual = {(x % 5, y) for x, y in V if x % 5 not in S and y not in T and x not in P}
        best = min(best, len(residual))
        trials += 1
    assert trials == comb(5, r) * comb(7, t) * comb(25, p)
    threshold = k + int(z == 0)
    return best, threshold, trials


def main():
    print("model orientation region 126 minimum_N_by_quarter thresholds witnesses trials")
    for extra, h in product((False, True), (0, 1)):
        for z, active in ((0, False), (1, False), (1, True)):
            values = [model(h, z, q, active, extra) for q in range(4)]
            counts, targets, trials = zip(*values)
            mask = "".join(str(q) for q in range(4) if counts[q] >= targets[q])
            expected = ((2, 2, 3, 2) if z == 0 else (2, 3, 3, 3)) if extra else (2,) * 4
            assert targets == expected
            assert counts == ((6, 1, 6, 7) if z == 0 else expected)
            print("extra" if extra else "initial", f"1{h}1 R{z}", "on" if active else "off",
                  *counts, *targets, mask, sum(trials))
    print("PASS")


if __name__ == "__main__":
    main()
