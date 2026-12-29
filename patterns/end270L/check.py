"""Other binary orientations, with both large-region choices for 270."""

from itertools import product
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from ninth555T import check as n

original = n.allowed


def configure(tag):
    region, side, half, per = map(int, tag)

    def widths(z, q, j, code):
        k = code[-1]
        L = (
            208
            + 240 * (z == 0)
            + 40 * (q % 2 == per)
            + 200 * (q % 4 == side)
            + 200 * (z == 1 and q % 2 == half)
            + 200 * (z == region == 0 and j == 0)
        )
        b = (
            (z == 1)
            + (q % 2 == 0)
            + (z == 1 and j % 3 == 0)
            + (z == 1 and j == k)
        )
        c = 1 + (z == 1)
        return L, b, c

    def outside(z, q):
        return 2 + int(z == 1 and q % 4 != side and q % 2 != half)

    def allowed(m, r, code, unused, cut):
        if m == 112:
            return True
        if m == 40:
            return r % 2 == 0 and r // 2 % 4 == side
        if m == 60:
            return r % 6 == 4 and r // 2 % 2 == half
        if m == 100:
            return r % 2 == 0 and r // 2 % 2 == per
        if m == 270:
            return r % 2 == 0 and r % 3 == region
        return original(m, r, code, unused, cut)

    n.here = here
    n.widths = widths
    n.outside_digits = outside
    n.allowed = allowed


if __name__ == "__main__":
    note, update = map(Path, sys.argv[1:3])
    n.core.tables(note)
    B = n.core.revised(note, update)
    print("case tests base credit total")
    manifest = {"".join(t) for t in product("01", repeat=4) if t[1:] != tuple("111")}
    assert len(manifest) == 14 and {p.stem for p in here.glob("*.gz")} == manifest
    for tag in sorted(manifest):
        configure(tag)
        n.run("48323", B, tag, tag)
