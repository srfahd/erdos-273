"""Suppose 88 has no private point in region 1 of 0100000."""

from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from col88.confirm import run

if __name__ == "__main__":
    run(here, omit=1)
