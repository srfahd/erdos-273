"""Recalculate the joint restriction on the original integer grid."""

from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.confirm import tables, domain, check, request, task
from high389.confirm import revised

note, update = map(Path, sys.argv[1:3])
tables(note)
bounds = revised(note, update)
D = domain(10, 6)
allowed = {m: (0, 1) for m in (10, 22, 28, 40)}
allowed[70] = (1,)
prices = {}
for z in (0, 3):
    cert = json.load(gzip.open(here / f"000...{z}.gz"))
    jobs = {request(k, D) for k, v in cert if k[0] == "p"}
    prices.update({key: task(key) for key in jobs if key not in prices})
    allowed[88] = (0, 1) if z == 0 else (3, 5)
    print(
        z,
        check(D, {30: 0, 42: 0}, cert, bounds, prices, placements=allowed),
        flush=True,
    )
