"""Replay the three comparisons for the residue at 40."""

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent), str(here.parent / "join210")]
from join210.check import files, tables, revised, request, check, compute_price, grid


def run():
    note, update = map(Path, sys.argv[1:3])
    workers = int(sys.argv[3])
    tables(note)
    B = revised(note, update)
    cases = {"shared": (None, True), "without0": (0, False), "without1": (1, False)}
    records = []
    for folder, (omit, shared) in cases.items():
        for path in files(here / grid / folder):
            cut, key = path.stem.split("-")
            records.append((cut, key, omit, shared, json.load(gzip.open(path))))
    jobs = sorted(
        {
            request(cut, k, key, omit, shared)
            for cut, key, omit, shared, cert in records
            for k, v in cert
            if k[0] == "p"
        }
    )
    tests = sum(k[0] == "p" for *_, cert in records for k, v in cert)
    print("files", len(records), "tests", tests, "jobs", len(jobs), flush=True)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        prices = dict(zip(jobs, pool.map(compute_price, jobs, chunksize=4)))
    margins = []
    for cut, key, omit, shared, cert in records:
        gap = check(cut, key, cert, prices, B, True, omit, shared)
        print(
            cut + "-" + key,
            "shared" if shared else "without" + str(omit),
            gap,
            flush=True,
        )
        margins.append(gap)
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    run()
