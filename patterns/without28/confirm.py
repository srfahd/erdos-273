"""Second calculation for the no-28 implications at (6,10)."""

from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path
import gzip, json, sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.confirm import domain, revised, request, tables, task, check


def decisions():
    live = (0, 1, 3, 5)
    parity = (0, 3)
    records = {}

    def add(key, labels, omit=None):
        records[key] = labels, omit

    for a, b, c, d, e in product((0, 3, 5), live, parity, live, live):
        choice = (a, b, c, d, e)
        if a != 0:
            n = 1
        elif b in (3, 5):
            n = 2
        elif b == 0 or c != 0:
            n = 3
        elif d in (3, 5):
            n = 4
        elif e == 0:
            n = 5
        else:
            continue
        add("".join(map(str, choice[:n])), dict(zip((30, 42, 22, 60, 66), choice[:n])))
    prefix = {30: 0, 42: 1, 22: 0}
    for m, zs, keep in ((66, live, (0, 1)), (70, parity, (0,)), (96, live, (5,))):
        for z in zs:
            if z not in keep:
                add(f"{m}={z}", {**prefix, m: z})
    for m, z in product((88, 100), parity):
        add(f"{m}=3,112={z}", {**prefix, m: 3, 112: z})
    for m, z in ((22, 1), (70, 1), (88, 1), (100, 0)):
        add(f"private{m}={z}", {**prefix, m: 0}, (m, z))
    return records


def run():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    D = domain(6, 10)
    forest = json.load(gzip.open(here / "cert.json.gz"))
    records = decisions()
    assert set(records) == set(forest)
    jobs = sorted(
        {request(k, D) for branch in forest.values() for k, v in branch if k[0] == "p"},
        key=lambda item: item[1:],
    )
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    margins = []
    for key, (fixed, omit) in sorted(records.items()):
        placements = {10: (0, 1), 40: (0, 1), 28: ()}
        if omit:
            m, z = omit
            placements[m] = (1 - z,)
            assert fixed.pop(m) == 0
        for m in tuple(fixed):
            if m % 3:
                z = fixed.pop(m)
                assert z in (0, 3)
                placements[m] = (0, 1) if z == 0 else (3, 5)
        assert all(m % 3 == 0 for m in fixed)
        v = check(D, fixed, forest.pop(key), B, prices, placements=placements)
        margins.append(v)
        print(key, v, flush=True)
    assert not forest
    print("PASS", min(margins))


if __name__ == "__main__":
    run()
