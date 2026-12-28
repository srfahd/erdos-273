"""Price 70 in just the half opposite 28 in R0."""

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent), str(here.parent / "join210")]
from join210.check import files, tables, revised, request, check, compute_price, S, grid

if grid == "555T":
    here = here / grid


def run():
    note, update = map(Path, sys.argv[1:3])
    workers = int(sys.argv[3])
    tables(note)
    B = revised(note, update)
    records = [(*f.stem.split("-"), json.load(gzip.open(f))) for f in files(here)]
    jobs = sorted(
        {
            request(cut, k, key)
            for cut, key, cert in records
            for k, v in cert
            if k[0] == "p"
        }
    )
    print("files", len(records), "jobs", len(jobs), flush=True)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        prices = dict(zip(jobs, pool.map(compute_price, jobs, chunksize=4)))
    margins = []
    print("case omission lower_half upper_other_half")
    for cut, key, cert in records:
        omitted = check(cut, key, cert, prices, B)
        weight = 0
        costs = [0, 0, 0]
        for k, v in cert:
            if k[0] != "p":
                continue
            weight += v
            if k[1] == 0:
                part = 0 if k[2] == 1 else 1 + k[3] % 2
                costs[part] += v * prices[request(cut, k, key)][70]
        # All full-region tests pay. The other tests pay only on the chosen half.
        den = S * weight
        gap = omitted - ((costs[0] + costs[2]) * 10**15 + den - 1) // den
        other = omitted + 1 - (costs[0] + costs[1]) * 10**15 // den
        print(cut + "-" + key, omitted, gap, other, flush=True)
        margins.append(gap)
    print("minimum", min(margins))
    assert min(margins)>0
    print("PASS")


if __name__ == "__main__":
    run()
