"""Check the remaining placement of 60 with 42 and 66."""

from pathlib import Path
import sys, gzip, json

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from quarter389.check import verify, domains, update, core
from high389 import prices

if __name__ == "__main__":
    assert update is not None
    data = json.load(gzip.open(here / "last.json.gz"))
    verify(data, 0, *prices.table(update, core), grid=domains(6), even28=True)
