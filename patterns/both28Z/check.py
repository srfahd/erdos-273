"""Test 112 and 196 separately on the small parity of word 0100000."""

from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from chain270Z.check import run
from chain270Z.audit import frontier


def cases(here=here):
    _, left = frontier()
    for cut, tags in sorted(left.items()):
        for tag in sorted(tags - {"100"}):
            a, b, c = map(int, tag)
            for m in (112, 196):
                yield f"{cut}-{tag}-{m}", cut, b, {198: (a,), 330: (c,), m: (3, 5)}


if __name__ == "__main__":
    run(here, cases)
