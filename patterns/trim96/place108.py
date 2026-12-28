"""Test 108 in regions 0 and 1 while leaving 96 free."""

from pathlib import Path
import sys, gzip, json

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from quarter389.check import verify, domains, update, core
from high389 import prices

if __name__ == "__main__":
    assert update is not None
    data = json.load(gzip.open(here / "place108.json.gz"))
    assert sorted(data) == ["0", "1"]
    grid = domains(6)
    for z, cert in data.items():
        print("108", z, "side", end=" ")
        verify(
            cert,
            0,
            *prices.table(update, core),
            grid=grid,
            even28=True,
            region108=int(z)
        )
