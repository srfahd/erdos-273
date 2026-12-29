"""Recompute the union with an explicit compulsory event and combined region maxima."""

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from col88 import confirm as c

if "--fast" in sys.argv:
    from loss0100.fast import task
    from digit210.speclib import special
else:
    from loss0100.occupancy import task
    from digit210.separate import special


def request(row, D, tag):
    req = c.request(row, D, tag)
    return (*req, row[1] == 1 and req[1][0] <= 208)


def price(job):
    shape, caps, order, H, refine = job
    if not refine:
        return task(job[:-1])
    v = c.Q(200, 1000 - caps[0])
    assert all(0 <= h <= 1 - 2 * v for h in H)
    return special((shape, caps, order, (H, H)))


def run():
    note, update = map(Path, sys.argv[1:3])
    c.tables(note)
    B = c.revised(note, update)
    jobs, rows = set(), {}
    for cut in sorted(c.cuts()):
        D = c.domain(cut)
        cert = json.load(gzip.open(here / f"F-{cut}.gz"))
        jobs.update(request(k, D, "F") for k, v in cert if k[0] == "p")
        rows[cut] = D, cert
    assert {f.stem for f in here.glob("*.gz")} == {"F-" + cut for cut in rows}
    jobs = sorted(jobs)
    print("orders", len(jobs), "unions", sum(job[-1] for job in jobs), flush=True)
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(price, jobs, chunksize=4)))
    allowed = {126: (1,), 210: (1,), 198: (0, 1), 270: (0, 1), 330: (0, 1)}
    margins = [
        c.check(
            cut, D, cert, B, prices, "F", omit=None, extra=allowed,
            name=cut, order_cost=request,
        )
        for cut, (D, cert) in rows.items()
    ]
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    run()
