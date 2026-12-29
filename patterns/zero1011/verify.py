"""Exclude 198 in the progression of 30 for all nine grids at 1011."""

from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from small1011.verify import run


if __name__ == "__main__":
    run(here, (0,))
