"""Recompute the designated-region comparisons from exact rank integrals."""

from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from itertools import product
import sys, gzip, json

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.confirm import domain, request, check, revised, task, tables


def run():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    forest = json.load(gzip.open(here / "cert.json.gz"))
    records = []
    for a, b in [(6, 10), (6, 66), (10, 34), (10, 6), (10, 3), (6, 3)]:
        D = domain(a, b)
        sides = [0, 1] if b % 2 else [0]
        if len(sides) == 1:
            assert D[0] == D[1]
        for t in sides:
            tree = forest.pop(f"{a}-{b}-{t}")
            paths = {tuple(map(int, v)): cert for v, cert in tree.items()}
            seen = set()
            for u in product((0, 3), (0, 1, 3, 5), (0, 1, 3, 5)):
                (k,) = [v for v in paths if u[: len(v)] == v]
                seen.add(k)
            assert seen == set(paths)
            for path in sorted(seen):
                cert = paths[path]
                fixed = {30: t, **dict(zip((42, 66), path[1:]))}
                placements = {10: (0, 1), 28: (3, 5), 40: (1 - t,)}
                if path:
                    placements[22] = (0, 1) if path[0] == 0 else (3, 5)
                records.append(((a, b, t, path), D, fixed, cert, placements))
    assert not forest
    jobs = {
        request(k, D) for _, D, _, cert, _ in records for k, v in cert if k[0] == "p"
    }
    jobs = sorted(jobs, key=lambda r: r[1:])
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    margins = []
    for desc, D, fixed, cert, placements in records:
        v = check(D, fixed, cert, B, prices, placements=placements)
        margins.append(v)
        print(*desc, v, flush=True)
    print("leaves", len(margins), "minimum", min(margins))


if __name__ == "__main__":
    run()
