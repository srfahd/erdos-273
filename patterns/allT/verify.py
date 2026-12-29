"""Independent enumeration of the covered orientations for small parity at 256."""

from itertools import product
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from bothD.confirm import run, verifier

grids = ("330T", "331T", "333T", "335T", "551T", "553T", "555T")


direct = {"0002", "0012", "1010N", "1013", "1110N", "1113"}


def partition(grid):
    assert grid in grids
    keys = set(verifier.leaves())
    assert keys == direct | {
        "0102",
        "0112",
        "1002",
        "1010Y",
        "1011",
        "1102",
        "1110Y",
        "1111",
    }
    for k in keys:
        choices = "EFS" if k in direct else "S" if k[0] == "0" else "FS"
        for seq in product(choices, "LS", "LS"):
            yield k, "".join(seq)


if __name__ == "__main__":
    run(here, partition)
