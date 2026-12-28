"""Use the regional confirm for 0101103 with 66 in region 1 and 88 small."""

from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from regions1000.confirm import run


if __name__ == "__main__":
    run(here, "0101103")
