"""Full support of 210 in the four tables for the witness set 13."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from close111.prefix import main


if __name__ == "__main__":
    main(("place13", "parity13", "halves13", "close13"), __file__)
