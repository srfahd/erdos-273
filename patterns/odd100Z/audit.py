"""Test 0100000 with 100 on the small parity and 126 unrestricted."""

from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from force126.audit import check


if __name__ == "__main__":
    check(here, fixed100=True, expected_word="0100000")
