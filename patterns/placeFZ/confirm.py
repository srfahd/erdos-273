"""Price the four violations by maxima of the combined regional charges."""

from concurrent.futures import ProcessPoolExecutor
import gzip
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from placeFZ.rules import cases
from col88.confirm import check, cuts, domain, tables, revised, request, task


def run(here=here, cases=cases):
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    jobs, rows = set(), {}
    for cut in sorted(cuts()):
        D = domain(cut)
        for name, mask in cases(cut):
            assert name not in rows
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
        check(cut, D, cert, B, prices, "F", omit=None, extra=mask, name=name)
        for name, (cut, D, cert, mask) in rows.items()
    ]
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    run()
