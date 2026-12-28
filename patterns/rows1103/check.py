"""Use the comparisons at 198 and 270 for 0101103, placement F with 126 in region 1."""

from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from all270.check import run


if __name__ == "__main__":
    run(here, "0101103")
