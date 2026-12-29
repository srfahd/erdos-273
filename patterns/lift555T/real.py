"""Recheck both points for all real caps with room for a three-cell debit."""
from fractions import Fraction as Q
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from barrier66 import audit as previous
from barrier66.confirm import read
from barrier66 import continuous


def main():
    note, update = map(Path, sys.argv[1:])
    previous.tables(note)
    K, E = previous.revised(note, update)
    assert E == 64
    print("word region sections rectangles max_depth strict_lower_bound")
    for word in ("0100100", "0101100"):
        loc, X = read(word, here.parent / "barrier66/real" / (word + ".json"), K)
        for z in previous.regions:
            previous.epsilon = Q(1, 10**10) if z < 2 else Q(3, 256 * 243)
            print(word, z, *previous.solve(z, loc, X), previous.epsilon, flush=True)
    print("second calculation")
    for word in ("0100100", "0101100"):
        path = here.parent / "barrier66/real" / (word + ".json")
        for z in previous.regions:
            continuous.epsilon = Q(1, 10**10) if z < 2 else Q(3, 256 * 243)
            print(*continuous.check((word, z, path, K)), continuous.epsilon, flush=True)
    print("PASS")


if __name__ == "__main__":
    main()
