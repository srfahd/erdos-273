"""Price the last 333T quarter by splitting on 378. There is no condition on 180."""

from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from lift270.check import replay, prices, update, core, grid_for


if __name__ == "__main__":
    K, E = prices.table(update, core)
    grid = grid_for("333T")
    values = []
    for present in (False, True):
        name = "S378" if present else "N378"
        cert = json.load(gzip.open(here / (name + ".gz")))
        print(name, end=" ", flush=True)
        values.append(replay("333T-111EJ", cert, K, E, grid, row378=present))
    print("minimum", min(values))
    print("PASS")
