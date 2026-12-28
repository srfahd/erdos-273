"""Check the eight grids with physical residues modulo gcd(24,m)."""

from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from lift270.confirm import request, task, check, tables, revised


def main():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    workers = int(sys.argv[3])
    assert workers >= 1 and sys.argv[4:] in ([], ["--fast"])
    cuts = "330 333D 333T 335T 550 553T 555D 555T".split()
    records = []
    for cut, digits in product(cuts, ("000", "001", "110", "111")):
        path = here / f"{cut}-{digits}.gz"
        records.append((cut, digits + "JJ", json.load(gzip.open(path))))
    assert len(records) == len(list(here.glob("*.gz")))
    jobs = sorted(
        {request(cut, k, key) for cut, key, cert in records for k, v in cert if k[0] == "p"}
    )
    print("files", len(records), "jobs", len(jobs), flush=True)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    margins = []
    for cut, key, cert in records:
        v = check(cut, key, cert, prices, B, small88=True)
        print(cut + "-" + key[:3], v, flush=True)
        margins.append(v)
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    main()
