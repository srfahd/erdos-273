"""Maximize the combined prices for the restricted domains in each file."""

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from expand88.rules import cases
from col88.confirm import check, domain, tables, revised, request, task


def main():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    jobs = set()
    rows = {}
    for cut, label, mask in cases():
        name = f"{cut}-{label}"
        assert name not in rows
        D = domain(cut)
        cert = json.load(gzip.open(here / (name + ".gz")))
        jobs.update(request(k, D, "F") for k, v in cert if k[0] == "p")
        rows[name] = cut, D, cert, mask
    assert rows.keys() == {p.stem for p in here.glob("*.gz")}
    jobs = sorted(jobs)
    print("orders", len(jobs), flush=True)
    worker = task
    if "--fast" in sys.argv:
        from loss0100.fast import task as worker
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(worker, jobs, chunksize=4)))
    margins = [
        check(cut, D, cert, B, prices, "F0", omit=1, extra=mask, name=name)
        for name, (cut, D, cert, mask) in rows.items()
    ]
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    main()
