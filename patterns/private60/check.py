"""Restore 60 on two thirds or 30 on eight ninths of its R0 support."""

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from functools import cache
from itertools import product
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent), str(here.parent / "join210")]
from join210.check import files, tables, revised, request, check, compute_price, grid, S

m = 30 if "--30" in sys.argv else 60
rows = 72 if m == 30 else 54
if m == 30:
    here = here.parent / "private30"


@cache
def price(req):
    (shape, caps, order, bands), flag = req
    widths, j = shape
    assert not flag and j == 5 and 77 <= len(widths) <= 81
    assert widths == (widths[0],) * len(widths)
    return compute_price((((widths[:rows], j), caps, order, bands), False))[m]


def paths():
    if "--more" not in sys.argv:
        return files(here / grid)
    from locate210.audit import counts

    grids = counts().keys() - {"333T", "555T"}
    assert len(grids) == 33
    required = {
        f"{cut}-{s}{h}{p}2" for cut in grids for s, h, p in product(range(2), repeat=3)
    }
    entries = sorted((here / "more").glob("*.gz"))
    assert {p.stem for p in entries} == required
    return entries


def run():
    note, update = map(Path, sys.argv[1:3])
    workers = int(sys.argv[3])
    tables(note)
    B = revised(note, update)
    records = [(*path.stem.split("-"), json.load(gzip.open(path))) for path in paths()]
    jobs = sorted(
        {
            request(cut, k, key, shorten=m)
            for cut, key, cert in records
            for k, v in cert
            if k[0] == "p"
        }
    )
    tests = sum(k[0] == "p" for cut, key, cert in records for k, v in cert)
    print("files", len(records), "tests", tests, "jobs", len(jobs), flush=True)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        prices = dict(zip(jobs, pool.map(compute_price, jobs, chunksize=4)))
    margins = []
    for cut, key, cert in records:
        gap = check(cut, key, cert, prices, B, keep70=True, shorten=m)
        weight = total = full = 0
        for k, v in cert:
            if k[0] == "p":
                weight += v
                if k[1] == 0 and (m == 30 or k[2] == 1 or k[3] % 2 == int(key[1])):
                    req = request(cut, k, key, shorten=m)
                    total += v * price(req)
                    full += v * prices[req][m]

        def restored(cost):
            return gap - (cost * 10**15 + weight * S - 1) // (weight * S)

        print(cut + "-" + key, gap, restored(total), restored(full), flush=True)
        margins.append(restored(total))
    assert min(margins) > 0
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    run()
