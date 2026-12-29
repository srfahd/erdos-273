"""Replace the region-1 correction by the saving on a binary eighth."""
from fractions import Fraction as Q
import gzip
import json
from math import ceil
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from columns1100.confirm import domain


def margins(stem, offset):
    lines = (here / (stem + ".txt")).read_text().splitlines()
    assert lines[-1] == "PASS"
    return {p[offset]: int(p[-1]) for p in (line.split() for line in lines[1:-2])}


def debit(cut):
    widths, e = domain(cut)[1][0]
    assert set(widths) == {128} and e == 5
    n = len(widths)
    assert 77 <= n <= 81
    u = Q(n - 54, n)
    total = 0
    difference = Q()
    cert = json.load(gzip.open(here / f"J-{cut}.gz"))
    for row, mul in cert:
        if row[0] != "p":
            continue
        total += mul
        if row[1] != 1 or row[3] > 208:
            continue
        i, j = row[3:5]

        def f(t):
            return Q(max(0, 1000*t - 7*j), 7000 - 7*j)

        x, y, z = (f(t) - f(t-1) for t in (3, 4, 5))
        assert 0 <= x <= y <= z
        old = Q(50, 1000 - i) * x
        new = (152 * ((1-u)*x + u*y) + 200 * ((1-u)*y + u*z)) / (8 * (1000-i))
        difference += mul * Q(n, 486) * (old - new)
    assert total > 0
    return max(0, ceil(difference * 10**15 / total))


def run():
    left, right = margins("replay", 0), margins("confirm", 1)
    assert set(left) == set(right) == {p.stem[2:] for p in here.glob("J-*.gz")}
    assert len(left) == 35
    print("geometry debit adjusted1 adjusted2")
    for cut in sorted(left):
        d = debit(cut)
        left[cut] -= d
        right[cut] -= d
        assert min(left[cut], right[cut]) > 0
        print(cut, d, left[cut], right[cut])
    print("minimum", min(left.values()), min(right.values()))
    print("PASS")


if __name__ == "__main__":
    run()
