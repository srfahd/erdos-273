"""Recalculate the comparisons on the untransformed grid from the numeric tables."""

from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.confirm import tables, domain, check, request, task
from high389.confirm import revised


def run(b, filename, a=0, partial=False):
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    records = {}
    for path in (filename if isinstance(filename, tuple) else (filename,)):
        data = json.load(gzip.open(here / path))
        assert not records.keys() & data.keys()
        records.update(data)
    D = domain(a, b)
    assert [sum(D[z][0]) // 3 for z in range(6)] == (
        [24, 24, 0, 4, 0, 6]
        if (a, b) == (10, 6)
        else [24, 24, 0, 4, 0, 9] if b == 6 else [24, 22, 0, 6, 0, 9]
    )
    jobs = sorted(
        {request(k, D) for cert in records.values() for k, v in cert if k[0] == "p"},
        key=lambda r: r[1:],
    )
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    margins = []
    eligible = 0
    for path in sorted(records):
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
        margins.append(result)
        print(path, result, flush=True)
    for choices in product(
        "035" if b == 6 else "0135", "0135", "03", "0135", "0135", "03", "03"
    ):
        n = sum("".join(choices).startswith(key) for key in records)
        assert n == 1 or (partial and n == 0)
        if not n:
            assert (
                choices[0] == "0"
                and choices[1] in ("0", "1")
                and choices[3] in ("0", "1")
            )
        eligible += n
    print("covered", eligible, "leaves", len(margins), "minimum", min(margins))


if __name__ == "__main__":
    run(6, "cert.json.gz")
    run(3, "odd.gz")
    print("PASS")
