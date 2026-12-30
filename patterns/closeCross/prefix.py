"""Full support of 210 in the five tables with witnesses in both halves."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from close111.prefix import main


if __name__ == "__main__":
    main(("placeCross", "parityCross", "halvesCross", "cross600", "closeCross"), __file__)
