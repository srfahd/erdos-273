"""Reprice the two smallest signed comparisons by direct integration."""

from functools import cache
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from unionLossR1 import check as loss
from unionR1L.direct import direct

full = loss.portfolio
core = full.core
note, update = map(Path, sys.argv[1:3])
core.tables(note)
bounds = core.revised(note, update)
full.price = cache(direct)
print("case geometry tests signed direct")
for part, verify in ((full, full.run), (loss, loss.verify)):
    part.install()
    body = (part.here / "signed.txt").read_text().splitlines()[1:]
    margin, tag, cut, count = min(
        (int(row[-1]), row[0], row[1], int(row[-2])) for row in map(str.split, body)
    )
    tests, fresh = verify(tag, cut, bounds)
    print(tag, cut, tests, margin, fresh, flush=True)
    assert tests == count and fresh > 0
    full.price.cache_clear()
print("PASS")
