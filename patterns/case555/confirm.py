"""Apply the 000 comparison to ELL and ESL in 555D-1111."""

from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from case000.confirm import run

if __name__ == "__main__":
    run("555D", here)
