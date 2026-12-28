"""Check the disjoint prefixes of the smaller grid independently."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from wide389.confirm import run

if __name__ == "__main__":
    run(
        6,
        tuple(Path(__file__).resolve().with_name(k) for k in ("paths.gz", "extra.gz")),
        10,
        True,
    )
    print("PASS")
