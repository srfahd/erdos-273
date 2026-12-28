"""Price 70 only on region 0 when it has no private point on region 1."""

from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.check import Replay, core, update
from high389 import prices

core.K, core.E = prices.table(update, core)
replay = Replay(10, 6)
replay.m3[replay.obs.index(70)] = True
records = json.load(gzip.open(here / "whole.gz"))
assert (
    sorted(records) == "0000000 0000103 0001000 0001003 0001103 0001300 0001500".split()
)
for word, cert in sorted(records.items()):
    fixed = {10: 0, 28: 0, 40: 0}
    fixed.update(zip((30, 42, 22, 60, 66, 70, 88), map(int, word)))
    fixed[210] = 0
    print(word, *replay.test(cert, fixed), flush=True)
