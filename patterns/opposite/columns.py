"""Brute-force the possible vertical collisions in small regions."""

from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from columns1100.confirm import domain
from trim162.confirm import pure

# The original even residues become transformed small.  After frame
# removals, a nonempty row has binary columns 10 or 6,10,14 modulo 16.
frame = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: 10, 72: 6}
rows = {}
for y in range(9):
    mask = 0
    for x in range(y, 9 * 256, 9):
        if x % 2 == 0 and all(x % m != r for m, r in frame.items()):
            mask |= 1 << (x % 256)
    if mask:
        rows[y] = mask
assert {y: m.bit_count() for y, m in rows.items()} == {3: 48, 4: 48, 6: 16, 7: 48}


def masks(n):
    return [sum(1 << k for k in range(s, 256, n)) for s in range(0, n, 2)]


m96, m192, m256 = map(masks, (32, 64, 256))
trials = 0
for row in set(rows.values()):
    for a, b, c in product(m96, m192, m256):
        assert ((a | b | c) & row).bit_count() <= 13
        assert ((a | c) & row).bit_count() <= 9 and ((b | c) & row).bit_count() <= 5
        trials += 1
print(trials, "vertical configurations")
assert trials == 131072
cases = 0
for a, b, c, flag in product((3, 5), (3, 5), (0, 1, 3, 5), "DTUVW"):
    cut = f"{a}{b}{c}{flag}"
    R = domain(cut)
    for z, ((w, j), fees) in R.items():
        width = (
            [128] * 81
            if z < 2
            else sorted(
                [
                    m.bit_count()
                    for y, m in rows.items()
                    if z == (3 if y % 3 == 0 else 5)
                ]
                * 27,
                reverse=True,
            )
        )
        for t, n in ((a, 9), (b, 3), (c, 1)):
            if z == t:
                del width[:n]
        losses = (
            8 * (z == 8 - a)
            + 4 * (flag != "W") * (z == (8 - a if flag in "DT" else a))
            + (z >= 3 and flag in "TVW")
        )
        assert tuple(u - losses for u in width) == w and j == 5
        assert set(fees) == set(pure) - {162, 486, 96} - (
            {192} if flag != "W" else set()
        ) - ({256} if flag in "TVW" else set())
    cases += 1
print(cases, "grids")
print("PASS")
