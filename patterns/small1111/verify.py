"""Price 198 only on the small parity in the remaining 1111 cells."""

from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from small1011.verify import grids, run

if __name__ == "__main__":
    active = tuple(g for g in grids if g.endswith("T"))
    assert len(active) == 7
    run(here, (3, 5), active, "1111")
