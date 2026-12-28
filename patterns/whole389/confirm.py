"""Independent costs for the new whole-region comparisons at (10,6)."""

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.confirm import tables, domain, check, request, task
from high389.confirm import revised


def run():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    records = json.load(
        gzip.open(here / ("extra.gz" if "--extra" in sys.argv else "whole.gz"))
    )
    if "--extra" in sys.argv:
        assert sorted(records) == ["0000000", "0001003", "0001300", "0001500"]
    D = domain(10, 6)
    assert [sum(D[z][0]) // 3 for z in range(6)] == [24, 24, 0, 4, 0, 6]
    jobs = sorted(
        {request(k, D) for cert in records.values() for k, v in cert if k[0] == "p"},
        key=lambda r: r[1:],
    )
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    margins = []
    for path in sorted(records):
        assert len(path) == 7 and path[0] == path[5] == "0"
        placements = {10: (0, 1), 28: (0, 1), 40: (0, 1)}
        specific = {}
        for m, z in zip((30, 42, 22, 60, 66, 70, 88), map(int, path)):
            if m % 3:
                assert z in (0, 3)
                placements[m] = (0, 1) if z == 0 else (3, 5)
            else:
                assert z in (0, 1, 3, 5)
                specific[m] = z
        result = check(D, specific, records[path], B, prices, placements=placements)
        assert result > 0
        margins.append(result)
        print(path, result, flush=True)
    print("words", len(margins), "minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    run()
