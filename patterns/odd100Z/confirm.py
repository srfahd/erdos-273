"""Test 0100000 with 100 on the small parity and 126 unrestricted."""

from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from joint0003.confirm import run


if __name__ == "__main__":
    run(here, "0100000", small100=True)
