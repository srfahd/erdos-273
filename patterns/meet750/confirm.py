"""Maximize the combined prices for the restricted domains in each file."""

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from functools import cache, partial
from itertools import product
from fractions import Fraction as Q
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from meet750.rules import cases
from col88.confirm import check, domain, tables, revised, task
from columns1100.confirm import request as original_request
from loss0100.occupancy import ZERO


@cache
def saving(d, z, location):
    if z > 1:
        return ZERO
    # Visit actual odd residues modulo eight in original coordinates.
    # By translation 40 can be taken to be 1 modulo eight.
    base = (2 - z) * 200 + 40 * (z == 0) + 8 + 8 * (location == str(z))

    def paid(n):
        return max(0, min(800, n) - d)

    def row(u, v):
        for x in range(1, 8, 2):
            yield paid(
                base
                + 200 * (x == 1)
                + 200 * (z == 0 and x % 4 == u)
                + 40 * (x % 4 == v)
            )

    common = Q(paid(base), 1000 - d)
    total = min(sum(row(u, v)) for u, v in product((1, 3), repeat=2))
    edge = Q(total, 2 * (1000 - d)) - common
    assert common <= edge <= Q(800 - d, 1000 - d)
    return edge, common, common, common


def request(location, row, D, tag):
    assert tag == "F" and location in ("0", "1", "35")
    shape, caps, order = original_request(row, D)
    return shape, caps, order, saving(caps[0], row[1], location)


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
        jobs.update(request(label, k, D, "F") for k, v in cert if k[0] == "p")
        rows[name] = cut, D, cert, mask, label
    assert rows.keys() == {p.stem for p in here.glob("*.gz")}
    jobs = sorted(jobs)
    print("orders", len(jobs), flush=True)
    worker = task
    if "--fast" in sys.argv:
        from loss0100.fast import task as worker
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(worker, jobs, chunksize=4)))
    margins = [
        check(
            cut,
            D,
            cert,
            B,
            prices,
            "F0",
            omit=1,
            extra=mask,
            name=name,
            order_cost=partial(request, label),
        )
        for name, (cut, D, cert, mask, label) in rows.items()
    ]
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    main()
