"""Audit support, discount prefixes and exhaustion of the remaining triples."""
from pathlib import Path
from itertools import product
from fractions import Fraction as Q
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from chain270Z.audit import compare
from lifts396Z.audit import next_frontier
from eighths import split


def prefixes():
    checks = 0
    for z, n, addr, d in product((0, 1), range(77, 82), (0, 1), range(801)):
        first, rest = split(d, z, addr, n)
        for row1, row2 in zip(first, rest):
            assert row1[1:] == row2[1:]
            assert all(0 <= (1000 - d) * v <= 800 - d for v in (*row1, *row2))
        for height in (27, n):
            r = n - 72 if height == n and addr == z else 0
            fr, rt = [[(1000 - d) * (27 * a + (height - 27) * b)
                     for a, b in zip(inner, outer)] for inner, outer in (first, rest)]
            credited = [fr[3], fr[2], fr[1], fr[1], fr[0], rt[0], rt[0], rt[0]]
            for s, h in product(range(2), repeat=2):
                counts = [208 + 240 * (z == 0) + 200 * (q % 4 == 0)
                          + 200 * (z == 0 and q % 2 == s) + 40 * (q % 2 == h)
                          for q in range(8)]
                true = [(height-r)*max(0, min(800, a)-d)
                        + r*max(0, min(800, a+200)-d) for a in sorted(counts)]
                for k in (1, 2, 4, 5, 8):
                    assert sum(credited[:k]) <= sum(true[:k])
                    checks += 1
    print("prefix inequalities", checks)


def run():
    counts, left, _ = next_frontier()
    expected = set()
    total = 0
    for cut, tags in left.items():
        for tag in tags:
            assert tag in ("000", "010", "101")
            addr = tag[1]
            if addr == "1":
                assert tag == "010"
            expected.add(f"{cut}-{addr}")
            total += counts[cut]
    assert total == 2974
    assert {p.stem for p in here.glob("*.gz")} == expected
    print("assignments", total, "files", len(expected))
    pairs = 0
    for a in range(1, 28, 2):
        for b in range(1, 112, 2):
            if (a - b) % 4 == 0:
                continue
            binary = {x for x in range(1, 16, 2) if x % 4 == a % 4}
            assert b % 16 not in binary and len(binary | {b % 16}) == 5
            pairs += 1
    assert pairs == 392
    print("residue pairs", pairs)
    compare(here)
    prefixes()
    print("PASS")


if __name__ == "__main__":
    run()
