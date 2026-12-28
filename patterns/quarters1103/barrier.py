"""Two exact all-cap proofs for the whole-region obstruction after charging the overlap."""

from fractions import Fraction as Q
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from barrier66.audit import solve, revised, tables, regions, read, epsilon, scale
from barrier66.continuous import check, epsilon as threshold


def run():
    note, update = map(Path, sys.argv[1:])
    tables(note)
    K, E = revised(note, update)
    assert E == 64 and threshold == epsilon == Q(1, 10**10)
    path = here / "point.json"
    word = "0100103"
    loc, X = read(word, path, K)
    for m in (100, 150, 180, 240, 250, 270):
        assert loc[m] == {0: scale}
    for m in (126, 198, 210):
        assert loc[m] == {1: scale}
    extra = Q(50, 6 * 72 * 125)
    print("extra before multiplying by gamma5", extra)
    print("region sections boxes depth sections boxes depth")
    for z in regions:
        first = check((word, z, path, K), extra_at_zero=extra)
        second = solve(z, loc, X, extra_at_zero=extra)
        print(z, *first[2:], *second, flush=True)
    print("minimum surplus above", epsilon)
    print("PASS")


if __name__ == "__main__":
    run()
