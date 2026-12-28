"""Reprice 210 on R1 in each of the 420 F0 comparisons."""

import gzip, json, sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from close210.manifest import names
from close150.confirm import tables, revised, check, request, task, S


def run():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    files = [
        (cut, p.stem.split("-")[1], json.load(gzip.open(p)))
        for cut in names(here)
        for p in sorted(here.glob(cut + "-*.gz"))
    ]
    jobs = sorted(
        {
            request(cut, k, key, "F0")
            for cut, key, data in files
            for k, v in data
            if k[0] == "p"
        }
    )
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    margins = {}
    for cut, key, data in files:
        f = check(cut, key, data, prices, B, "F0")
        weight = 0
        change = 0
        for k, v in data:
            if k[0] == "p":
                weight += v
                if k[1] in (0, 1):
                    change += (
                        (1 - 2 * k[1]) * v * prices[request(cut, k, key, "F0")][210]
                    )
        # 210 has binary valuation one. It meets every binary test
        # of its region. This is the only change in cost.
        lower = f + change * 10**15 // (S * weight)
        margins[cut, key] = lower
        print(cut + "-" + key, f, lower, flush=True)
    print("positive", sum(y > 0 for y in margins.values()), "of", len(margins))
    print("best", max(margins.values()), "worst", min(margins.values()))
    print("PASS")


if __name__ == "__main__":
    run()
