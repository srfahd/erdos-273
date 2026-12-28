"""Recalculate the comparisons on the untransformed grid."""

from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.confirm import tables, domain, check, request, task
from high389.confirm import revised


def run():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    bounds = revised(note, update)
    D = domain(10, 6)
    allowed = {m: (0, 1) for m in (10, 22, 28, 40)}
    allowed[70] = (0,)
    records = json.load(gzip.open(here / "whole.gz"))
    assert (
        sorted(records)
        == "0000000 0000103 0001000 0001003 0001103 0001300 0001500".split()
    )
    jobs = sorted(
        {request(k, D) for cert in records.values() for k, v in cert if k[0] == "p"},
        key=lambda r: r[1:],
    )
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    for word, cert in sorted(records.items()):
        allowed[88] = (0, 1) if word[-1] == "0" else (3, 5)
        spec = {30: 0, 42: 0, 60: int(word[3]), 66: int(word[4])}
        spec[210] = 0
        print(
            word, check(D, spec, cert, bounds, prices, placements=allowed), flush=True
        )


if __name__ == "__main__":
    run()
