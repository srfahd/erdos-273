"""Audit 0100103 with 126 in the progression of 42 and 100 small."""

from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from force126.audit import check


if __name__ == "__main__":
    check(here, fixed100=True)
