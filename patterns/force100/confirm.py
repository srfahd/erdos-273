"""Replay 0100103 under the assumption that 126 is in region 1 and 100 is small."""

from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from joint0003.confirm import run


if __name__ == "__main__":
    run(here, "0100103", small100=True)
