"""Neither leaf in the fifth digit shares its child with 100 or 150."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from p240T.verify import run

if __name__ == "__main__":
    run(child=True)
