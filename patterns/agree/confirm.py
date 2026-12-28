"""Rational replay of the agreement words, maximizing over 150 locations inside each file."""

import sys, gzip, json
from pathlib import Path
from itertools import product
from concurrent.futures import ProcessPoolExecutor

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from loss0100.confirm import check, task, request, tables, revised, regions, domain, key


def cuts():
    result = set()
    for a, b, c, u, v, p in product(
        regions, regions, regions, regions, regions, (0, 3)
    ):
        cut = key(a, b, c, u, v, p)
        if cut is None:
            assert a == b == c and a in (3, 5) and u == v == 8 - a
            cut = str(a) * 3 + ("T" if p else "D")
        result.add(cut)
    assert len(result) == 35
    return result


def records(cut):
    D = domain(cut)
    for h in (0, 1):
        word = "000" + str(h) + "100"
        for branch in ("J" if (here / f"{h}-J-{cut}.gz").exists() else "SN"):
            label = f"{h}-{branch}-{cut}"
            cert = json.load(gzip.open(here / (label + ".gz")))
            requests = {request(k, D, h, branch == "S") for k, v in cert if k[0] == "p"}
            yield label, (word, cut, D, cert), requests, branch


def run():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    jobs, rows, names = set(), [], set()
    for cut in sorted(cuts()):
        for name, row, requirements, branch in records(cut):
            names.add(name)
            jobs.update(requirements)
            rows.append((row, branch))
    assert {p.stem for p in here.glob("*.gz")} == names
    jobs = sorted(jobs)
    print("orders", len(jobs), flush=True)
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    margins = [check(*row, B, prices, branch) for row, branch in rows]
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    run()
