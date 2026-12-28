"""Check new whole-region comparisons for the grid (10,6)."""

import gzip
import json
import sys
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
extra = "--extra" in sys.argv
if extra:
    sys.argv.remove("--extra")
from choice389.check import Replay, core, update
from high389 import prices

core.K, core.E = prices.table(update, core)
replay = Replay(10, 6)
seq = (30, 42, 22, 60, 66, 70, 88)
records = json.load(gzip.open(here / ("extra.gz" if extra else "whole.gz")))
sources = [s.split()[0] for s in (here / "sources.txt").read_text().splitlines()]
assert sorted(records) == (
    ["0000000", "0001003", "0001300", "0001500"] if extra else sorted(sources)
)
floors = []
tests = shapes = 0
print("word tests H floor")
for word, rows in sorted(records.items()):
    assert len(word) == 7
    assert all(
        c in opts for c, opts in zip(word, ("0", "01", "03", "01", "0135", "0", "03"))
    )
    fixed = {10: 0, 28: 0, 40: 0, **dict(zip(seq, map(int, word)))}
    n, h, v = replay.test(rows, fixed)
    print(word, n, h, v, flush=True)
    assert v > 0
    floors.append(v)
    tests += n
    shapes += h
print("words", len(floors), "tests", tests, "H", shapes, "minimum", min(floors))
print("PASS")
