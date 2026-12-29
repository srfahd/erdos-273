"""Replay the twelve comparisons using the integer quarter prices."""

from itertools import product
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent), str(here.parent / "quarter66")]
from quarter66 import check as core
from high389 import prices


def price(grid, key, z, *args):
    d, charges, w, r = core.price_quarter(grid, key, z, *args)
    if z == 0:
        assert args[-1][-1] == 88
        charges[88] = 0
    return d, charges, w, r


if __name__ == "__main__":
    K, E = prices.table(core.update, core.core)
    margins = []
    for cut, mask in product(("333T", "555T", "333D", "555D"), ("0", "1", "35")):
        name = f"{cut}-2220J-{mask}"
        print(name, end=" ", flush=True)
        cert = json.load(gzip.open(here / (name + ".gz")))
        # The integer library reserves digit zero for the six-character
        # family with 60 in R1. Use its standard five-character family
        # with 60 in R0 and override the destinations of 66 and 198.
        margin = core.verify(
            cert,
            "2223J",
            K,
            E,
            core.domains(cut),
            pricer=price,
            destinations={66: [0], 198: list(map(int, mask))},
        )
        margins.append(margin)
    print("minimum", min(margins))
    print("PASS")
