"""Recompute the ten leaf prices with 72 as a pure label."""

from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import sys, gzip, json
from itertools import product

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.confirm import domain, request, check, revised, task, tables


def run():
    note, update = map(Path, sys.argv[1:3])
    tables(note)  # Check the hashes of the original data, including early.txt.
    B = revised(note, update)
    D = domain(3, None)
    assert [sum(w) // 3 for w, _ in D.values()] == [24, 20, 0, 6, 0, 9]
    forest = json.load(gzip.open(here / "cert.json.gz"))
    used = set()
    for assignment in product("0135", repeat=3):
        path = "".join(assignment)
        matches = [k for k in forest if path.startswith(k)]
        assert len(matches) == 1
        used.add(matches[0])
    assert used == set(forest) and len(used) == 10
    jobs = sorted(
        {request(k, D) for cert in forest.values() for k, v in cert if k[0] == "p"},
        key=lambda t: t[1:],
    )
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    for path in sorted(used):
        fixed = dict(zip((30, 42, 66), map(int, path)))
        print(path, check(D, fixed, forest[path], B, prices), flush=True)


if __name__ == "__main__":
    run()
