"""Audit 0100103 with 126 in the progression of 42 and the location of 150 fixed."""

from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from locate210.confirm import run


if __name__ == "__main__":
    run(here, second=True)
