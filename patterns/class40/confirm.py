"""Rebuild the prices and independently cover all allowed prefixes at 30, 42, 22."""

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
    for mode in ("even40", "without28"):
        for b in (34, 3, 6):
            D = domain(10, b)
            keys = [key for key in forest if key.startswith(f"{mode}-{b}-")]
            seen = set()
            for a, j, s in product("0135", "0135", "03"):
                if b != 3 and a == "1":
                    assert D[0] == D[1]
                    a, j = "0", {"0": "1", "1": "0"}.get(j, j)
                path = a + j + s
                chosen = [k for k in keys if path.startswith(k.split("-")[2])]
                assert len(chosen) == 1
                seen.add(chosen[0])
            assert seen == set(keys)
            for key in sorted(keys):
                path = key.split("-")[2]
                cert = forest.pop(key)
                jobs.update(request(k, D) for k, v in cert if k[0] == "p")
                R, S = (0, 1), (3, 5)
                places = (
                    {10: R, 28: R, 40: S}
                    if mode == "even40"
                    else {10: R, 28: (), 40: R}
                )
                if len(path) == 3:
                    places[22] = R if path[2] == "0" else S
                fixed = dict(zip((30, 42), map(int, path)))
                cases.append((key, D, fixed, places, cert))
    assert not forest and len(cases) == 28
    jobs = sorted(jobs, key=lambda t: t[1:])
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    margins = []
    for key, D, fixed, places, cert in cases:
        value = check(D, fixed, cert, B, prices, placements=places)
        margins.append(value)
        print(key, value, flush=True)
    print("PASS", min(margins))


if __name__ == "__main__":
    run()
