"""Price 70 on just region 1 when it has no private point on region 0."""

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
# Only Verify.check's final placement maximum consults m3. In particular
# this leaves all 517 prices computed at their actual moduli.
replay.m3[replay.obs.index(70)] = True
for z in (0, 3):
    cert = json.load(gzip.open(here / f"000...{z}.gz"))
    fixed = {10: 0, 22: 0, 28: 0, 40: 0, 30: 0, 42: 0, 88: z, 70: 1}
    print(z, *replay.test(cert, fixed), flush=True)
