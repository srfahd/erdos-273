"""Check 0101300 and 0101500 with 60 in region one."""

from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from even66.confirm import run

if __name__ == "__main__":
    run(here, sixty=1, large88=True)
