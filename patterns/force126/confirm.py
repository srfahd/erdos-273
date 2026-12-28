"""Replay 0100103 under the assumption that 126 is outside region 1."""

from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from joint0003.confirm import run


if __name__ == "__main__":
    run(here, "0100103")
