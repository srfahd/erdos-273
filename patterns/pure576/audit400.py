"""Check one cap triple per represented test position and assignment at 400."""

from collections import Counter
from fractions import Fraction as Q
import gzip
from itertools import product
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pure576.oct400 import Mark, folder, widths
from full331.audit import entry


def physical(z, q, y, t, mark):
    # The ninth of 270 is zero, the third of 180 is one.
    # In region 1 the third of 126 is zero and the ninth of 378 is t.
    fives = 208 + 200 * (q % 4 == 1) + 40 * (q % 2 == 1) + 40 * (q == mark.at400)
    if z == 0:
        fives += 248 + 200 * (q % 2 == 0) + 200 * (y == 0)
        fives += 200 * (q % 2 == 1 and y % 3 == 1)
    sevens = (q % 2 == 0) + (q == 0)
    if z == 1:
        sevens += 1 + (y % 3 == 0) + (y == t) + (q == mark.marked)
    assert fives <= 936
    return Q(fives, 1000), Q(sevens, 7), Q(1 + z, 11)


def coefficients(z, q, y, t, mark, caps):
    forbidden = 2 - z + (q % 4 == 1) + (z == 0 and q % 2 == 0)
    forbidden += Q(z == 1 and q % 4 == 3, 5)
    return entry(physical(z, q, y, t, mark), caps, z, forbidden)


def audit(mark, z, level, arm, caps):
    qs = [q for q in range(8) if q % (2 ** (level - 1)) == arm]
    gamma = Q(1000, 1000 - caps[0])

    def discount(q, y):
        a = physical(z, q, y, 0, mark)[0]
        return min(1 - gamma / 5, max(Q(), 1 - gamma * (1 - a)))

    losses = [sorted(discount(q, y) for q in qs) for y in range(9)]
    bands, excess = mark.loss(z, level, arm, caps[0], 81)
    assert excess == 0
    for a in range(level, 5):
        w = 2 ** (4 - a)
        means = sorted(sum(r[w // 2 : w], Q()) / (w - w // 2) for r in losses)
        assert bands[0][a - 1] == means[0] and bands[1][a - 1] == sum(means[3:]) / 6

    high, pure = Counter(), Counter()
    for t in range(9 if z else 1):
        grid = [[coefficients(z, q, y, t, mark, caps) for q in qs] for y in range(9)]
        for bits in grid[0][0]:
            rows = [sorted([v[bits] for v in row], reverse=True) for row in grid]
            for a in range(1 if bits is None else level, 5):
                w = 2 ** (4 - max(a, level))
                lo = 0 if bits is None else w // 2
                means = sorted(sum(r[lo:w], Q()) / (w - lo) for r in rows)
                if bits is None:
                    pure[a, False] = max(pure[a, False], means[-1])
                    pure[a, True] = max(pure[a, True], sum(means) / 9)
                else:
                    high[a, bits, False] = max(high[a, bits, False], means[-1])
                    high[a, bits, True] = max(high[a, bits, True], sum(means[:6]) / 6)
    assert widths(
        z,
        level,
        arm,
        "1010",
        caps,
        81,
        keep70=True,
        boost=True,
        align112=True,
        physical=mark,
    ) == (high, pure)


def run():
    assert len(sys.argv) == 1
    counts, files = Counter(), set()
    for s, v, last in product([None, *range(8)], range(0, 8, 2), "LS"):
        mark = Mark(-1, 0, 1, 1, "G", v, s)
        name = "S" if s is None else str(s if s <= 4 else s - 4)
        path = folder / ("ES" + last + "-" + name + ".gz")
        files.add(path)
        cert = json.load(gzip.open(path))
        seen = set()
        for row, _ in cert:
            if row[0] != "p" or row[1] > 1:
                continue
            z, level, arm = position = tuple(row[1:4])
            if position in seen:
                continue
            seen.add(position)
            counts[z] += 1
            audit(mark, z, level, arm, tuple(row[4:7]))
        assert {z for z, level, arm in seen} == {0, 1}
    assert files == set(folder.glob("*.gz")) and len(files) == 12
    assert sum(counts.values()) == 376
    print("files", len(files), "assignments", 9 * 4 * 2)
    print("region 0", counts[0], "region 1", counts[1], "total", sum(counts.values()))
    print("PASS")


if __name__ == "__main__":
    run()
