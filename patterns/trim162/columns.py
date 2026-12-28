"""Translate the certified lower bounds on the last two gaps into column counts."""

from collections import Counter
import gzip
import json
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
M = 256 * 81

# Lower bounds in units of 10^-15 of total test weight.
# Independently reproduced by check.py and confirm.py.
for case, floor, required in [(4, 95103613385, 10), (5, 14062070240, 2)]:
    weights = Counter()
    for k, v in json.load(gzip.open(here / f"fr{case}.gz")):
        if k[0] == "p":
            assert v > 0
            weights[k[1]] += v
    total = sum(weights.values())
    for z in (3, 5):
        # Even the lower bound on the gap pays for required-1 columns.
        assert (required - 1) * weights[z] * 10**15 < M * total * floor
        print(
            "case",
            case,
            "region",
            z,
            "weight",
            weights[z],
            "total",
            total,
            "minimum private columns",
            required,
        )
print("PASS")
