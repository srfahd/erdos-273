"""Reject 198 on the small parity subject to the location results of placeFZ."""

from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from odd198Z.rules import cases
from placeFZ.check import run

if __name__ == "__main__":
    run(here, cases, expected=65536)
