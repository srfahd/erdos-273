"""Separate 396 in the remaining placements 100 and 010."""

from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from chain270Z.check import run
from chain270Z.audit import frontier


def cases(here=here):
    _, left = frontier()
    for cut, tags in sorted(left.items()):
        for tag in sorted(tags & {"010", "100"}):
            a, b, c = map(int, tag)
            for k in ("01S" if tag == "100" else "1S"):
                dest = (3, 5) if k == "S" else (int(k),)
                yield cut + "-" + tag + k, cut, b, {198: (a,), 330: (c,), 396: dest}


if __name__ == "__main__":
    run(here, cases)
