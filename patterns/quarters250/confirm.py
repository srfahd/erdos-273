"""Exhaust the quarter and row placements of C."""

import sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from close150.confirm import run
from quarters250.manifest import names

if __name__ == "__main__":
    run(here, names(here), "C")
