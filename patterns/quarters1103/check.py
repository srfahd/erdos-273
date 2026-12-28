"""Replay all residual orientations with 66 and 198 in region one and 88 small."""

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
    names = {
        f"{cut}-{s}{s}{p}"
        for cut in ("330", "333D", "333T", "335T", "550", "553T", "555D", "555T")
        for s in (0, 1)
        for p in (0, 1)
    }
    assert names == {path.stem for path in here.glob("*.gz")}
    values = []
    for name in sorted(names):
        grid = grid_for(name.split("-")[0])
        print(name, end=" ", flush=True)
        cert = json.load(gzip.open(here / (name + ".gz")))
        values.append(replay(name, cert, K, E, grid, small88=True))
    print("minimum", min(values))
    print("PASS")
