"""Recompute 28-even branches with the independent rational comparison."""

import gzip
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.confirm import domain, request, check, revised, task, tables


def run():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    forest = json.load(gzip.open(here / "cert.json.gz"))
    jobs, cases = set(), []
    for b in (34, 3):
        D = domain(10, b)
        keys = [key for key in forest if key.startswith(f"{b}-")]
        seen = set()
        for a, j in product("0135", repeat=2):
            if b == 34 and a == "1":
                assert D[0] == D[1]
                a, j = "0", {"0": "1", "1": "0"}.get(j, j)
            chosen = [k for k in keys if (a + j).startswith(k.split("-")[1])]
            assert len(chosen) == 1
            seen.add(chosen[0])
        assert seen == set(keys)
        for key in sorted(keys):
            cert = forest.pop(key)
            jobs.update(request(k, D) for k, v in cert if k[0] == "p")
            fixed = dict(zip((30, 42), map(int, key.split("-")[1])))
            cases.append((key, D, fixed, cert))
    assert not forest and len(cases) == 10
    jobs = sorted(jobs, key=lambda t: t[1:])
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    places = {10: (0, 1), 28: (3, 5), 40: (0, 1)}
    margins = []
    for key, D, fixed, cert in cases:
        value = check(D, fixed, cert, B, prices, placements=places)
        margins.append(value)
        print(key, value, flush=True)
    print("PASS", min(margins))


if __name__ == "__main__":
    run()
